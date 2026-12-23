# mihomo-config

English · [Русский](README.ru.md)

An AI assistant skill for writing, editing, migrating, and troubleshooting **mihomo / Clash.Meta** configurations. Its structure follows `singbox-config`; syntax and compatibility are checked against mihomo itself.

The baseline is **official mihomo v1.19.35**. The documentation was reviewed on December 23, 2026. If you use a GUI, check its bundled core version before relying on version-specific options.

The v1.19.35 update covers fake-IP real-address mapping control, XHTTP HTTP/2 receive windows, GOST relay WebSocket, Snell v6 `userkey`, Hysteria2 URI fixes and TUIC ECH wiring. Version boundaries and parser-versus-runtime limits remain explicit. File-validation commands clear inherited `CLASH_CONFIG_STRING`.

## Installation

Copy the **entire** `mihomo-config` directory, including `references`, `scripts`, `evals`, and `requirements.txt`, to your assistant's skills directory. For clients that support the shared Agent Skills directory, use `~/.agents/skills/mihomo-config/`. Copying `SKILL.md` alone leaves out the references and examples.

Example requests:

- "Write a mihomo config for Russia that proxies selected blocked domains and sends everything else directly."
- "Find the DNS loop and explain why TUN misses this app."
- "Migrate these sing-box nodes without losing Reality or XHTTP settings."
- "Check whether this MRS provider and these fields work with my core version."

## References

- [SKILL.md](SKILL.md): entry point and reference guide.
- [Documentation map](references/documentation-map.md): field index and links for all 79 official configuration pages, including the untranslated SUB-RULE page.
- [General settings](references/config-schema.md), [DNS](references/dns-routing.md), and [TUN and network modes](references/network-modes.md).
- [Protocols](references/protocols.md), [TLS, Reality, ECH, and XHTTP](references/transports-tls.md), [node conversion](references/node-conversion.md), and [listeners](references/listeners.md).
- [Routing](references/routing.md), [groups and subscriptions](references/providers-groups.md), and [rule providers and MRS](references/rule-sets.md).
- [Russia-specific troubleshooting](references/russia-dpi.md), [migration](references/migration.md), [CLI and API diagnostics](references/cookbook.md), and [configuration workflow](references/workflow.md).
- [December 2026 IP/SNI evidence](references/russia-sni-evidence.md): checked archive statistics, measurement limits, and links to the conditional recovery strategy.
- [Sources and verification scope](references/sources.md), including source licenses and update policy.

The skill and references are in English. The assistant responds in the user's language.

## Routing for Russia

The default policy sends selected domains through a proxy and leaves unmatched traffic `DIRECT`. The examples use ItDog Russia Inside, a curated list whose MRS format has been verified. It is not a comprehensive blocklist. China-specific routing presets, AliDNS, DNSPod, and geography-based DNS fallback are not defaults.

Full-tunnel routing is documented separately. Selective routing does not conceal all traffic or guarantee access on mobile networks that use allowlists. The skill does not recommend disabling TLS verification, blocking QUIC globally, or excluding banking apps by default.

The Russia guidance was updated on December 11, 2026 after checking the Red Atlas data behind SecurityLab's SNI-filtering report. It distinguishes TCP reachability, a TLS response, authenticated proxy negotiation and application success. Recovery choices depend on the failure stage; the skill does not maintain a list of supposedly safe SNI names or promise that ECH, Reality or XHTTP defeats every filter. The official stable core remained v1.19.34 at this check.

Remnawave and Xray/Caddy server configuration are out of scope. The listener reference covers mihomo's own inbound protocols and their security constraints.

## Examples

| File | Purpose |
|---|---|
| [local-proxy.yaml](references/templates/local-proxy.yaml) | Local HTTP/SOCKS proxy with redir-host and no OS traffic capture |
| [tun-redir-host.yaml](references/templates/tun-redir-host.yaml) | TUN with real IP addresses in DNS responses |
| [tun-fake-ip.yaml](references/templates/tun-fake-ip.yaml) | TUN with fake IPs for selected domains only |

Replace the entire demo node with your server's settings before use. The examples use a reserved TEST-NET address and do not provide working credentials. Adapt TUN settings to your platform; on Linux, extra DNS hijacking requires `auto-redirect`. Check that DNS upstreams and rule downloads are reachable on your network.

## Validation

Requires Python 3 and PyYAML:

```bash
python -m pip install -r requirements.txt
python scripts/validate.py
python -m unittest discover -s evals -p 'test_*.py'
python scripts/validate.py --mihomo /path/to/mihomo
```

Windows:

```powershell
python scripts/validate.py --mihomo 'C:\tools\mihomo.exe'
$env:MIHOMO_TEST_BINARY = 'C:\tools\mihomo.exe'
python -m unittest discover -s evals -p 'test_*.py'
```

The validator checks frontmatter, local links, duplicate YAML keys, block-style YAML examples, group and provider references, rule provider formats, and template invariants. It checks that selected domains target the proxy and that each template uses its advertised capture mode.

`--mihomo` requires v1.19.35 and runs `-t` in separate temporary directories. It prevents `CLASH_CONFIG_STRING` from overriding the tested profile, and does not start TUN or change the system proxy. Pass a downloaded `russia_inside_domain.mrs` with `--rules-cache` to verify separately that the file decodes as a nonempty domain MRS; `-t` does not inspect that payload.

`MIHOMO_TEST_BINARY` enables two integration tests: one checks that an inherited config cannot replace the test input, and the other checks rejection of empty, invalid, or incorrectly typed MRS files. Without the variable, those tests are skipped.

A successful config check does not establish server reachability, fresh subscription downloads, or live TUN, DNS, or application behavior. The [assistant scenarios](evals/scenarios.json) exercise reference use separately from YAML validation.
