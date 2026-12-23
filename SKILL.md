---
name: mihomo-config
description: "Use when generating, editing, migrating, reviewing, or troubleshooting mihomo (Clash.Meta) YAML configurations, including Russia split routing, DNS/fake-IP, TUN, proxy nodes and subscriptions, rule providers/MRS, groups, VLESS/Reality/XHTTP, TLS/ECH, listeners, chains, GUI overrides, or controller API failures."
---

# Mihomo Configuration

Configure **mihomo**, not sing-box or Xray with renamed keys. Match the user's actual core, server profile, platform and routing intent. Reference baseline: official **v1.19.35**; rolling documentation checked **2026-12-23**. See [sources and version policy](references/sources.md).

Default Russia policy: **explicit selected domains → proxy; unmatched traffic → DIRECT**. This is selective routing, not full-tunnel privacy. Do not equate Russian location, `.ru`, `GEOIP,RU`, or a community list with a complete censorship list.

## Reference map

Read the task-specific reference, not the entire directory:

| Task | Reference |
|---|---|
| New config, missing inputs, delivery | [Workflow](references/workflow.md) |
| Global fields, YAML, security, NTP, experiments | [Configuration schema](references/config-schema.md) |
| DNS bootstrap, redir-host, fake-IP, leaks | [DNS and routing](references/dns-routing.md) |
| TUN, system proxy, LAN, router/platform differences | [Network modes](references/network-modes.md) |
| Every outbound protocol and its keys | [Protocols](references/protocols.md) |
| TLS, Reality, ECH, multiplexing, XHTTP | [Transports and TLS](references/transports-tls.md) |
| Share links, subscriptions, sing-box/Xray conversion | [Node conversion](references/node-conversion.md) |
| Groups, proxy providers, health checks | [Providers and groups](references/providers-groups.md) |
| Rule order, logical rules, sub-rules | [Routing](references/routing.md) |
| Russia lists, domain/classical/ipcidr, MRS | [Rule sets](references/rule-sets.md) |
| DPI, mobile allowlists, entry/exit separation | [Russia diagnostics](references/russia-dpi.md) |
| December 2026 IP/SNI evidence, sampling limits, recovery choices | [Measured evidence](references/russia-sni-evidence.md) and [conditional strategy](references/russia-dpi.md#conditional-recovery-strategy) |
| Legacy keys, version gates, forks | [Migration](references/migration.md) |
| All listener types, protocol-specific inbound fields | [Listeners](references/listeners.md) |
| API, commands, symptom-driven troubleshooting | [Cookbook](references/cookbook.md) |
| Complete official config-page/field lookup | [Documentation map](references/documentation-map.md) |

## Operating contract

1. Identify the **embedded core/version**, not just the GUI version. For existing profiles inspect effective YAML, application overrides, mode and current selections. Preserve unrelated settings.
2. State operating mode, DNS mode, proxy scope, direct fallback, IPv6 policy and unresolved inputs. Ask only for information that changes correctness. Never invent node credentials or server transport parameters.
3. Use explicit DNS bootstrap independent of the proxy: `default-nameserver` bootstraps DNS-server hostnames; `proxy-server-nameserver` resolves node hostnames. A provider cannot obtain its only nodes through those same not-yet-loaded nodes.
4. Couple domain routing to DNS policy. A fake-IP filter changes DNS answers, **not** traffic routing. A DNS `#PROXY` suffix selects a real named outbound/group. `respect-rules` needs independent node resolution.
5. Keep LAN proxy/DNS/controller bindings local unless sharing is requested. Controller `secret` does not authenticate proxy ports, Unix sockets, named pipes, `external-doh-server`, debug `/debug` routes, or static `/ui` files. Treat `/configs` output as sensitive; redact credentials and keys.
6. Preserve certificate verification, SNI, Reality public key/short ID and protocol-specific TLS fields. No global QUIC/STUN blocking, bank-app exclusions, random SNI, or fragmentation prescriptions by default.
7. Deliver the YAML/change, assumptions, validation result, and remaining runtime checks. Examples contain reserved documentation addresses, not working accounts.
8. Output readable **multiline block-style YAML** in files and chat. Use two spaces per indentation level, one mapping entry or list item per line, and blank lines between top-level sections. Expand nested node objects and lists; never minify a config into one long line or use flow-style collections (`{...}`, `[...]`) in generated configuration. Keep scalar values such as URLs, credentials and comma-separated routing rules intact. Follow the [formatting example](references/workflow.md#yaml-formatting).
9. For censorship reports, separate dated observations, hypotheses and untested remedies. TCP reachability and a reply to ClientHello do not prove authenticated TLS or VPN success. Suspected IP/SNI filtering calls for controlled comparisons and a server-supported profile or reachable entry, not a hardcoded list of "safe" SNI names. Russia evidence last reviewed **2026-12-11**.

**Before claiming no direct fallback:** routing selects the first usable match; a proxy without UDP support can be skipped. Add a rejection guard for the protected scope where required, and test TCP/UDP separately. `empty-fallback: REJECT` handles empty groups only. Provider `proxy:` is not a complete fail-closed boundary: the HTTP helper has a direct path on synchronous internal-connection setup failure, not on every later proxy failure. See [routing](references/routing.md) and [provider bootstrap](references/rule-sets.md).

## Version traps

- Official v1.19.35 supports **XHTTP**, including HTTP/2 `max-receive-buffer-per-stream`; read its actual `xhttp-opts`. Do not inherit sing-box's unsupported-XHTTP claim.
- v1.19.35 adds GOST relay WebSocket and optional Snell v6 `userkey`; use the [protocol guide](references/protocols.md), not another adapter's fields.
- `tun.dns-mode` configures OS DNS (v1.19.33+); `dns.enhanced-mode` selects fake-IP/redir-host. Invalid `tun.dns-mode` warns and falls back to legacy behavior when TUN is created in v1.19.35; `-t` is not that runtime check.
- `dns.fake-ip-disable-mapping` (v1.19.35+) defaults false. Leave it off for selective routing unless losing real-IP hostname recovery is intentional; it neither disables fake-IP allocation nor changes persistence.
- `tun.stack: mips` is a mihomo IP stack (v1.19.31+), not a MIPS-CPU restriction.
- `hash-key: in-user` works with supported hashing strategies (v1.19.32+), not `round-robin`.
- Replace removed `relay` with the exit node's `dialer-proxy`; replace removed `global-client-fingerprint` with per-node `client-fingerprint`.
- MRS supports `domain` and `ipcidr`, **not** `classical`. `type: smart` is fork-specific.
- `profile.store-fake-ip` persists mappings, not the full upstream DNS answer cache. Do not import sing-box `cache_file`, `http_clients` or DNS route actions.

## Examples and verification

Start with [local proxy](references/templates/local-proxy.yaml), [TUN redir-host](references/templates/tun-redir-host.yaml), or [selective TUN fake-IP](references/templates/tun-fake-ip.yaml). Replace the demonstration node before deployment.

```bash
python -m pip install -r requirements.txt
python scripts/validate.py
python scripts/validate.py --mihomo /path/to/mihomo
mihomo -v
test -f /absolute/path/config.yaml &&
  mihomo -t -config= -d /path/to/isolated-data -f /absolute/path/config.yaml
```

`-config=` clears inherited `CLASH_CONFIG_STRING` so the requested file is actually checked. Read warnings/errors even with exit code zero: unknown or removed keys can be ignored. Config acceptance proves neither provider downloads, effective GUI settings, TUN capture, proxy connectivity nor success against an ISP's blocking. Validate those separately; report only observed results.
