"""Validate this skill's links, metadata and example configs; optionally use mihomo -t.

This is deliberately not a replacement for the complete mihomo schema or runtime
network tests. No proxy service is started and no system routes are changed.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "1.19.35"
BUILTINS = {"DIRECT", "REJECT", "REJECT-DROP", "PASS", "PASS-RULE", "COMPATIBLE", "GLOBAL"}


class UniqueLoader(yaml.SafeLoader):
    """Reject explicit duplicate keys, while allowing YAML merge overrides."""

    def construct_mapping(self, node, deep=False):
        explicit = set()
        for key_node, _ in node.value:
            key = ("<<" if key_node.tag == "tag:yaml.org,2002:merge"
                   else self.construct_object(key_node, deep=False))
            if key in explicit:
                raise ValueError(f"duplicate key {key!r} at line {key_node.start_mark.line + 1}")
            explicit.add(key)
        self.flatten_mapping(node)
        return super().construct_mapping(node, deep=deep)


def load_yaml(text: str):
    return yaml.load(text, Loader=UniqueLoader)


def require(condition, message: str):
    if not condition:
        raise ValueError(message)


def check_config(config):
    """Check static references/formats used by bundled examples, not all rule syntax."""
    require(isinstance(config, dict), "configuration must be a mapping")
    nodes = config.get("proxies", [])
    groups = config.get("proxy-groups", [])
    names = [entry["name"] for entry in nodes + groups]
    require(len(names) == len(set(names)), "duplicate policy name")
    known = set(names) | BUILTINS
    providers = config.get("proxy-providers", {})
    rulesets = config.get("rule-providers", {})
    edges = {}

    def policy(name):
        require(name in known, f"unknown policy {name}")

    for node in nodes:
        target = node.get("dialer-proxy")
        if target:
            policy(target)
            edges[node["name"]] = [target]
    for group in groups:
        members = group.get("proxies", [])
        for member in members:
            policy(member)
        for provider in group.get("use", []):
            require(provider in providers, f"missing provider {provider}")
        if group.get("empty-fallback"):
            policy(group["empty-fallback"])
        edges[group["name"]] = members

    visiting, visited = set(), set()

    def visit(name):
        require(name not in visiting, f"policy reference cycle at {name}")
        if name in visited:
            return
        visiting.add(name)
        for target in edges.get(name, []):
            visit(target)
        visiting.remove(name)
        visited.add(name)

    for name in edges:
        visit(name)

    paths = []
    for provider in list(providers.values()) + list(rulesets.values()):
        if provider.get("proxy"):
            policy(provider["proxy"])
        if provider.get("path"):
            paths.append(provider["path"])
    require(len(paths) == len(set(paths)), "providers share a cache path")
    for name, provider in rulesets.items():
        behavior = provider.get("behavior")
        require(behavior in {"domain", "ipcidr", "classical"}, f"invalid behavior for {name}")
        fmt = provider.get("format", "yaml")
        require(fmt in {"yaml", "text", "mrs"}, f"invalid format for {name}")
        require(fmt != "mrs" or behavior in {"domain", "ipcidr"}, f"MRS cannot encode {behavior}")

    def ruleset(name):
        require(name in rulesets, f"missing rule provider {name}")

    for rule in config.get("rules", []):
        require(isinstance(rule, str), "routing rule must be a string")
        parts = rule.split(",")
        if parts[0] in {"AND", "OR", "NOT", "SUB-RULE"}:
            continue  # Complex grammar is checked by the core, not guessed here.
        if parts[0] == "RULE-SET":
            ruleset(parts[1])
        target = parts[-2] if parts[-1] in {"no-resolve", "src"} else parts[-1]
        policy(target)
    dns = config.get("dns", {})
    for key in dns.get("nameserver-policy", {}):
        if key.startswith("rule-set:"):
            for name in key.removeprefix("rule-set:").split(","):
                ruleset(name)
    if dns.get("fake-ip-filter-mode") == "rule":
        for rule in dns.get("fake-ip-filter", []):
            parts = rule.split(",")
            if parts[0] == "RULE-SET":
                ruleset(parts[1])


def check_yaml_style(text: str):
    """Enforce block collections in generated examples, not arbitrary input YAML."""
    for token in yaml.scan(text):
        require(not isinstance(token, (yaml.tokens.FlowMappingStartToken,
                                       yaml.tokens.FlowSequenceStartToken)),
                f"use block-style YAML at line {token.start_mark.line + 1}")


def check_template(path: Path, config):
    check_config(config)
    require(config.get("allow-lan") is False, f"{path.name}: LAN must stay closed")
    require(config.get("mode") == "rule", f"{path.name}: expected rule mode")
    require(config["rules"][-1] == "MATCH,DIRECT", f"{path.name}: selective fallback changed")
    controller_fields = {"external-controller", "external-controller-tls",
                         "external-controller-unix", "external-controller-pipe"}
    require(not controller_fields.intersection(config), f"{path.name}: unexpected controller exposure")
    rules = config["rules"]
    selected_rule = "RULE-SET,ru-selected,PROXY"
    require(selected_rule in rules, f"{path.name}: missing selected-domain proxy rule")
    first_match = next(i for i, rule in enumerate(rules) if rule.startswith("MATCH,"))
    require(rules.index(selected_rule) < first_match, f"{path.name}: selected rule is unreachable")
    require(config["dns"]["proxy-server-nameserver"], f"{path.name}: missing node bootstrap")
    require(config["dns"]["default-nameserver"], f"{path.name}: missing resolver bootstrap")
    require(config["dns"]["nameserver-policy"]["rule-set:ru-selected"] ==
            ["https://1.1.1.1/dns-query#PROXY"], f"{path.name}: selected DNS policy differs")
    proxy_group = next((group for group in config["proxy-groups"] if group["name"] == "PROXY"), None)
    require(proxy_group is not None and proxy_group.get("proxies") == ["EXAMPLE-REPLACE"],
            f"{path.name}: unexpected direct fallback or demo node reference")
    require("global-client-fingerprint" not in config, "removed fingerprint field")
    expected_modes = {
        "local-proxy.yaml": (False, "redir-host"),
        "tun-redir-host.yaml": (True, "redir-host"),
        "tun-fake-ip.yaml": (True, "fake-ip"),
    }
    expected_tun, expected_dns = expected_modes[path.name]
    tun = config.get("tun", {})
    require(tun.get("enable", False) is expected_tun, f"{path.name}: unexpected TUN capture mode")
    require(config["dns"].get("enable") is True, f"{path.name}: DNS must be enabled")
    require(config["dns"].get("enhanced-mode") == expected_dns, f"{path.name}: wrong DNS mode")
    if expected_tun:
        require(tun.get("auto-route") is True, f"{path.name}: TUN auto-route must be enabled")
        require(not config.get("iptables", {}).get("enable"), "iptables automation conflicts with TUN")
        require(set(tun["dns-hijack"]) == {"any:53", "tcp://any:53"}, "both DNS transports required")
        require(tun["dns-mode"] == "hijack", "explicit OS DNS mode required")
    if expected_dns == "fake-ip":
        require(config["profile"]["store-fake-ip"] is True, "persist fake-IP mappings")
        require(config["dns"]["fake-ip-filter"][-2:] ==
                ["RULE-SET,ru-selected,fake-ip", "MATCH,real-ip"], "selective fake-IP scope changed")


def check_documents(root: Path):
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", skill, re.S)
    require(match is not None, "SKILL.md needs YAML frontmatter")
    metadata = load_yaml(match.group(1))
    require(set(metadata) == {"name", "description"}, "unexpected/missing skill metadata")
    require(metadata["name"] == "mihomo-config", "incorrect skill name")
    require(metadata["description"].startswith("Use when"), "description must contain use triggers")
    require(len(match.group(1)) <= 1024, "frontmatter exceeds 1024 characters")
    checked = 0
    for path in root.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for block in re.findall(r"^```ya?ml[^\n]*\n(.*?)^```", text, re.M | re.S):
            check_yaml_style(block)
        for target in re.findall(r"\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)", text):
            if re.match(r"(?:[a-z][a-z0-9+.-]*:|#)", target, re.I):
                continue
            local = unquote(target.split("#", 1)[0])
            if local:
                require((path.parent / local).exists(), f"broken link: {path.relative_to(root)} -> {target}")
                checked += 1
    return checked


def core_check(binary: str, templates: list[Path], rules_cache: Path | None):
    executable = shutil.which(binary) or str(Path(binary).resolve())
    version = subprocess.run([executable, "-v"], capture_output=True, text=True, timeout=10)
    require(version.returncode == 0, "mihomo -v failed")
    output = version.stdout + version.stderr
    require(re.search(r"\bv?" + re.escape(BASELINE) + r"\b", output) is not None,
            f"expected mihomo v{BASELINE}, received {output.strip()}")
    print(output.strip())
    if rules_cache:
        with tempfile.TemporaryDirectory(prefix="mihomo-mrs-check-") as temp:
            decoded = Path(temp) / "domains.txt"
            result = subprocess.run(
                [executable, "convert-ruleset", "domain", "mrs", str(rules_cache.resolve()), str(decoded)],
                capture_output=True, text=True, timeout=30,
            )
            require(result.returncode == 0, f"invalid domain MRS cache\n{result.stdout}{result.stderr}")
            require(decoded.is_file() and decoded.stat().st_size > 0, "domain MRS cache is empty")
            print("PASS domain MRS cache decoding")
    for template in templates:
        with tempfile.TemporaryDirectory(prefix="mihomo-skill-check-") as temp:
            data = Path(temp)
            copy = data / "config.yaml"
            shutil.copyfile(template, copy)
            result = subprocess.run([executable, "-t", "-config=", "-d", str(data), "-f", str(copy)],
                                    capture_output=True, text=True, timeout=30)
            log = result.stdout + result.stderr
            require(result.returncode == 0, f"{template.name}: core rejected config\n{log}")
            require(not re.search(r"level=(?:error|fatal)|\bERR\b|\bFTL\b", log, re.I),
                    f"{template.name}: core logged an error despite successful exit\n{log}")
            print(f"PASS core {template.name}\n{log.strip()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mihomo", help=f"optional official v{BASELINE} binary")
    parser.add_argument("--rules-cache", type=Path, help="optional real Russia-inside domain MRS cache")
    args = parser.parse_args()
    try:
        links = check_documents(ROOT)
        templates = sorted((ROOT / "references" / "templates").glob("*.yaml"))
        require(len(templates) == 3, "expected three example templates")
        for path in templates:
            text = path.read_text(encoding="utf-8")
            check_yaml_style(text)
            check_template(path, load_yaml(text))
            print(f"PASS structure {path.name}")
        print(f"PASS frontmatter and {links} local Markdown links")
        if args.rules_cache:
            require(args.mihomo is not None, "--rules-cache requires --mihomo")
            require(args.rules_cache.is_file(), "rules cache file does not exist")
        if args.mihomo:
            core_check(args.mihomo, templates, args.rules_cache)
        else:
            print("NOT RUN: core validation (supply --mihomo); no network/runtime claims")
        return 0
    except (ValueError, KeyError, TypeError, IndexError, OSError, yaml.YAMLError,
            subprocess.TimeoutExpired) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
