"""Consumer-visible error cases for the skill's structural validator."""
import importlib.util
import base64
from contextlib import redirect_stdout
import io
import os
from pathlib import Path
import unittest
import subprocess
import tempfile
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location(
    "skill_validator", Path(__file__).resolve().parents[1] / "scripts" / "validate.py"
)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class ValidatorTests(unittest.TestCase):
    def test_duplicate_keys_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            validator.load_yaml("dns:\n  ipv6: true\n  ipv6: false\n")

    def test_duplicate_keys_inside_flow_mapping_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            validator.load_yaml("dns: {ipv6: true, ipv6: false}\n")

    def test_anchor_override_is_valid_yaml_merge(self):
        data = validator.load_yaml(
            "defaults: &d {type: http, interval: 60}\nprovider: {<<: *d, interval: 120}\n"
        )
        self.assertEqual(data["provider"], {"type": "http", "interval": 120})

    def test_mrs_classical_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "MRS"):
            validator.check_config({"rule-providers": {
                "mixed": {"type": "http", "format": "mrs", "behavior": "classical"}
            }})

    def test_pass_rule_is_a_valid_builtin_policy(self):
        validator.check_config({
            "proxy-groups": [{"name": "CONTINUE", "type": "select", "proxies": ["PASS-RULE"]}],
            "sub-rules": {"branch": ["DOMAIN,example.com,CONTINUE"]},
            "rules": ["SUB-RULE,(NETWORK,TCP),branch", "MATCH,DIRECT"],
        })

    def test_generated_examples_reject_flow_collections(self):
        for text in ("dns:\n  nameserver: [1.1.1.1]\n",
                     "dns:\n  hosts: {example.com: 192.0.2.1}\n"):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ValueError, "block-style YAML"):
                    validator.check_yaml_style(text)

    def test_block_examples_preserve_scalar_brackets(self):
        text = 'dns:\n  nameserver:\n    - "https://[::1]/dns-query"\nrules:\n  - DOMAIN-REGEX,^test[0-9]+$,DIRECT\n'
        validator.check_yaml_style(text)
        self.assertEqual(validator.load_yaml(text)["dns"]["nameserver"], ["https://[::1]/dns-query"])

    def test_missing_group_member_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Missing"):
            validator.check_config({"proxy-groups": [
                {"name": "PROXY", "type": "select", "proxies": ["Missing"]}
            ]})

    def test_missing_provider_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "missing provider"):
            validator.check_config({"proxy-groups": [
                {"name": "PROXY", "type": "select", "use": ["absent"]}
            ]})

    def test_group_cycle_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "cycle"):
            validator.check_config({"proxy-groups": [
                {"name": "A", "type": "select", "proxies": ["B"]},
                {"name": "B", "type": "select", "proxies": ["A"]}
            ]})

    def test_missing_rule_provider_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "missing rule provider"):
            validator.check_config({"rules": ["RULE-SET,absent,DIRECT", "MATCH,DIRECT"]})

    def test_dns_policy_missing_provider_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "missing rule provider"):
            validator.check_config({"dns": {"nameserver-policy": {"rule-set:absent": ["1.1.1.1"]}}})

    def test_duplicate_node_name_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate policy name"):
            validator.check_config({"proxies": [{"name": "A"}, {"name": "A"}]})

    def test_non_mapping_config_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "mapping"):
            validator.check_config(["not", "a", "config"])

    def test_classical_text_and_inline_domain_are_distinct_valid_formats(self):
        config = {"rule-providers": {
            "mixed": {"type": "http", "behavior": "classical", "format": "text"},
            "domains": {"type": "inline", "behavior": "domain", "payload": ["+.example.com"]}
        }, "rules": ["RULE-SET,mixed,DIRECT", "RULE-SET,domains,REJECT", "MATCH,DIRECT"]}
        validator.check_config(config)


class TemplateInvariantTests(unittest.TestCase):
    def template(self, name):
        path = validator.ROOT / "references" / "templates" / name
        return path, validator.load_yaml(path.read_text(encoding="utf-8"))

    def test_duplicate_merge_keys_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            validator.load_yaml("a: &a {x: 1}\nb: &b {y: 2}\nc:\n  <<: *a\n  <<: *b\n")

    def test_merge_sequence_preserves_explicit_override(self):
        data = validator.load_yaml("a: &a {x: 1}\nb: &b {y: 2}\nc: {<<: [*a, *b], x: 3}\n")
        self.assertEqual(data["c"], {"x": 3, "y": 2})

    def test_selected_domains_cannot_silently_go_direct(self):
        for replacement in (None, "RULE-SET,ru-selected,DIRECT"):
            with self.subTest(replacement=replacement):
                path, config = self.template("local-proxy.yaml")
                index = config["rules"].index("RULE-SET,ru-selected,PROXY")
                if replacement is None:
                    config["rules"].pop(index)
                else:
                    config["rules"][index] = replacement
                with self.assertRaisesRegex(ValueError, "selected-domain proxy rule"):
                    validator.check_template(path, config)

    def test_selected_rule_after_catchall_is_rejected(self):
        path, config = self.template("local-proxy.yaml")
        config["rules"].insert(0, "MATCH,DIRECT")
        with self.assertRaisesRegex(ValueError, "unreachable"):
            validator.check_template(path, config)

    def test_actual_proxy_group_cannot_hide_behind_first_group(self):
        path, config = self.template("local-proxy.yaml")
        config["proxy-groups"].insert(0, {"name": "OTHER", "type": "select", "proxies": ["EXAMPLE-REPLACE"]})
        config["proxy-groups"][1]["proxies"] = ["DIRECT"]
        with self.assertRaisesRegex(ValueError, "direct fallback"):
            validator.check_template(path, config)

    def test_local_proxy_must_not_enable_tun(self):
        path, config = self.template("local-proxy.yaml")
        _, tun_config = self.template("tun-redir-host.yaml")
        config["tun"] = tun_config["tun"]
        with self.assertRaisesRegex(ValueError, "capture mode"):
            validator.check_template(path, config)

    def test_tun_templates_require_capture(self):
        for name in ("tun-redir-host.yaml", "tun-fake-ip.yaml"):
            with self.subTest(name=name):
                path, config = self.template(name)
                del config["tun"]
                with self.assertRaisesRegex(ValueError, "capture mode"):
                    validator.check_template(path, config)

    def test_fake_ip_template_cannot_become_redir_host(self):
        path, config = self.template("tun-fake-ip.yaml")
        config["dns"]["enhanced-mode"] = "redir-host"
        with self.assertRaisesRegex(ValueError, "wrong DNS mode"):
            validator.check_template(path, config)

    def test_dns_and_auto_route_must_remain_enabled(self):
        for section, key in (("dns", "enable"), ("tun", "auto-route")):
            with self.subTest(section=section):
                path, config = self.template("tun-redir-host.yaml")
                config[section][key] = False
                with self.assertRaisesRegex(ValueError, "must be enabled"):
                    validator.check_template(path, config)

    def test_all_controller_transports_are_rejected(self):
        for field in ("external-controller", "external-controller-tls",
                      "external-controller-unix", "external-controller-pipe"):
            with self.subTest(field=field):
                path, config = self.template("local-proxy.yaml")
                config[field] = "unexpected-endpoint"
                with self.assertRaisesRegex(ValueError, "controller exposure"):
                    validator.check_template(path, config)

    def test_iptables_and_tun_conflict_is_rejected(self):
        path, config = self.template("tun-redir-host.yaml")
        config["iptables"] = {"enable": True}
        with self.assertRaisesRegex(ValueError, "conflicts with TUN"):
            validator.check_template(path, config)


@unittest.skipUnless(os.environ.get("MIHOMO_TEST_BINARY"), "set MIHOMO_TEST_BINARY for real-core edge cases")
class CoreIsolationTests(unittest.TestCase):
    def test_inherited_config_cannot_hide_a_broken_template(self):
        binary = os.environ["MIHOMO_TEST_BINARY"]
        unrelated = base64.b64encode(b'rules: ["MATCH,DIRECT"]\n').decode()
        with tempfile.TemporaryDirectory() as temp:
            bad = Path(temp) / "invalid.yaml"
            bad.write_text("proxies: [}\n", encoding="utf-8")
            with patch.dict(os.environ, {"CLASH_CONFIG_STRING": unrelated}), redirect_stdout(io.StringIO()):
                with self.assertRaisesRegex(ValueError, "core rejected"):
                    validator.core_check(binary, [bad], None)

    def test_invalid_or_wrong_type_mrs_cache_is_rejected(self):
        binary = os.environ["MIHOMO_TEST_BINARY"]
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            source = temp / "cidrs.txt"
            source.write_text("192.0.2.0/24\n", encoding="utf-8")
            ip_mrs = temp / "ip.mrs"
            subprocess.run([binary, "convert-ruleset", "ipcidr", "text", str(source), str(ip_mrs)],
                           check=True, capture_output=True, timeout=10)
            for name, contents in (("empty.mrs", b""), ("html.mrs", b"<html>not MRS</html>"),
                                   ("wrong-type.mrs", ip_mrs.read_bytes())):
                with self.subTest(name=name):
                    cache = temp / name
                    cache.write_bytes(contents)
                    with redirect_stdout(io.StringIO()):
                        with self.assertRaisesRegex(ValueError, "invalid domain MRS"):
                            validator.core_check(binary, [], cache)


if __name__ == "__main__":
    unittest.main()
