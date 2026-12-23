# Global configuration and YAML reference

This is a field-oriented companion to the [complete documentation map](documentation-map.md), not a claim that every rolling-doc field exists in every GUI. Baseline: official v1.19.35. Sources: [general configuration](https://wiki.metacubex.one/en/config/general/), [syntax](https://wiki.metacubex.one/en/handbook/syntax/), [pinned example](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/docs/config.yaml).

## YAML structure

Case-sensitive keys, spaces for indentation, no duplicate mapping keys. Quote wildcard strings, UUIDs, short IDs, passwords and URLs containing syntax characters. YAML anchors `&name`, aliases `*name`, merge `<<` are supported; merge is shallow. Replacing a nested `override` or `health-check` map does not recursively merge its members. An explicit key may override an anchored default; duplicate explicit keys are an error in the bundled checker.

Use top-level `proxies`, `proxy-groups`, `proxy-providers`, `rule-providers`, `rules`, `sub-rules`, `dns`, `hosts`, `sniffer`, `tun`, `listeners`, `tunnels`, `profile`, `ntp`, `experimental`, `tls` as applicable. Geo settings are **flat top-level keys**, not `geodata: { ... }`. Anchor helper keys may be ignored by the core, which is why successful `-t` is not a full unknown-key audit.

## Global fields

| Field | Meaning and safe use |
|---|---|
| `mixed-port` | HTTP and SOCKS on one port; local example 7890 |
| `port`, `socks-port` | Separate HTTP and SOCKS ports; avoid conflicts |
| `redir-port`, `tproxy-port` | Transparent entries with platform prerequisites; see network modes |
| `allow-lan`, `bind-address` | LAN exposure and bind scope; local-only by default |
| `lan-allowed-ips`, `lan-disallowed-ips` | Source allow/deny lists when allow-lan is true; deny wins |
| `authentication` | `user:password` list for HTTP/SOCKS/mixed proxy authentication |
| `skip-auth-prefixes` | Source ranges deliberately exempted from proxy authentication |
| `mode` | `rule` (normal), `global` (GLOBAL selection), `direct` |
| `log-level` | `silent`, `error`, `warning`, `info`, `debug`; debug may reveal destinations |
| `ipv6` | Core IPv6 behavior, separate from DNS AAAA and OS firewall |
| `find-process-mode` | `strict` default, `always`, `off`; routers usually do not own LAN client processes |
| `interface-name` | Bind outbound egress to an actual physical interface when needed |
| `routing-mark` | Linux default outbound mark; avoid conflicts with automatic TUN sets |
| `tcp-concurrent` | Try resolved destination addresses concurrently; resource/reachability tradeoff |
| `unified-delay` | Normalize latency comparison by excluding differing handshake cost; not throughput |
| `keep-alive-interval`, `keep-alive-idle` | TCP keepalive timings in seconds; balance NAT survival and battery |
| `disable-keep-alive` | Disables TCP keepalive; Android defaults differ, verify platform |
| `global-ua` | Download User-Agent; not browser TLS fingerprinting |
| `etag-support` | Conditional external-resource downloads, enabled by default |

`profile.store-selected` retains controller selections across restarts. `profile.store-fake-ip` retains fake-IP mappings. Data lives under `-d`; changing the directory changes cached state. A saved selection can override a newly edited initial group preference.

## Controller and dashboard security

| Field | Meaning |
|---|---|
| `external-controller` | REST HTTP address, prefer `127.0.0.1:9090` |
| `secret` | HTTP API bearer secret, distinct from proxy credentials |
| `external-controller-cors.allow-origins` | Explicit browser origin allowlist; not authorization |
| `external-controller-cors.allow-private-network` | Browser private-network CORS behavior; not a firewall |
| `external-controller-tls` | HTTPS API address; configure top-level TLS certificate/private key. HTTP and HTTPS listeners are independent in v1.19.35: leave `external-controller` unset for HTTPS-only use. |
| `external-controller-routing-mark` | Linux listening-socket mark |
| `external-controller-unix` | Unix socket, **does not validate secret**; secure filesystem permissions |
| `external-controller-pipe` | Windows named pipe, **does not validate secret**; secure ACLs |
| `external-doh-server` | Expose DoH on API port/path, **does not validate API secret** |
| `external-ui` | Static dashboard directory under `/ui`, served without API bearer authentication. Never point it at configs, credentials or subscriptions. |
| `external-ui-name`, `external-ui-url` | Dashboard update subdirectory/source; trust the downloaded code |

No controller is enabled in the example templates. When requested, bind loopback, generate a unique strong secret locally, and avoid returning it in diagnostic logs. Use an authenticated secure tunnel for remote management rather than exposing cleartext API to the internet. TLS alone does not provide authorization.

Top-level `tls.certificate`, `tls.private-key`, `tls.ech-key` belong to controller HTTPS configuration. PEM content or supported file paths can be used; local TLS files support reload from v1.19.18. For controller mTLS, v1.19.35 also accepts `tls.client-auth-type` and `tls.client-auth-cert`; use `require-and-verify` with trusted client CA data when verified client authentication is required. They are **not** per-proxy `tls`, `reality-opts` or listener TLS settings.

In v1.19.35, enabling debug logging mounts `/debug` outside bearer authentication. A strong `secret` does not protect profiles or the debug GC action. Restrict controller reachability or independently block `/debug` before enabling debug on a shared controller. `/configs` is also sensitive: shortcut server settings may include tokens, passwords or inline private keys; extract and redact only necessary fields.

`external-ui` and other resource paths outside `-d` may require `SAFE_PATHS`, with OS PATH separators (`;` Windows, `:` Unix). Scope it to the exact required directory, not the whole disk. Review effective startup flags: `-secret`, `-ext-ctl*`, `-ext-ui` and GUI overlays can override YAML.

## Geo databases

| Key | Role |
|---|---|
| `geodata-mode` | Select DAT GeoIP when true; default false uses database mode documented as MMDB |
| `geodata-loader` | `standard` or memory-conservative `memconservative` |
| `geo-auto-update` | Automatic database refresh |
| `geo-update-interval` | Hours, unlike provider intervals in seconds |
| `geox-url.geoip` | GeoIP DAT source |
| `geox-url.geosite` | Domain category DAT source |
| `geox-url.mmdb` | IP country database source compatible with target core |
| `geox-url.asn` | ASN database source |

GEOSITE/GEOIP/IP-ASN rules can require first-run database downloads. Custom database categories differ by publisher. Do not assume a `ru-blocked` category exists merely because another repository has a similarly named file. Preserve trusted sources and inspect fetched format. A mirror is a separate trust/availability choice, not a default requirement for Russia.

The provided templates use a standalone MRS domain provider and explicit private CIDRs, avoiding a mandatory Geo database download at startup. See [rule sets](rule-sets.md).

## NTP

```yaml
ntp:
  enable: false
  write-to-system: false
  server: time.apple.com
  port: 123
  interval: 30
  dialer-proxy: DIRECT
```

This optional fragment leaves NTP disabled. `interval` is **minutes**. Enabling `write-to-system` requires root/administrator and changes the system clock; do not enable silently. Default NTP goes directly and does not follow normal routing rules; choose `dialer-proxy` explicitly if proxy transport is required. Correct system time can affect TLS, but NTP through a broken TLS proxy can itself create a bootstrap dependency.

Source: [NTP](https://wiki.metacubex.one/en/config/ntp/).

## Fixed traffic tunnels

`tunnels` is a TCP/UDP port-forwarder, **not TUN**. Fragment using an existing `PROXY`:

```yaml
tunnels:
  - network:
      - tcp
      - udp
    address: 127.0.0.1:6553
    target: 1.1.1.1:53
    proxy: PROXY
```

Compact syntax is `tcp/udp,127.0.0.1:6553,1.1.1.1:53,PROXY`. The optional proxy names a node/group. Bind loopback unless intentionally serving others. UDP needs support along the selected path. Named `type: tunnel` listeners are covered separately in [listeners](listeners.md).

Source: [tunnels](https://wiki.metacubex.one/en/config/tunnels/).

## Experimental fields

`experimental.quic-go-disable-gso` disables QUIC GSO; `quic-go-disable-ecn` disables ECN. Use only for an observed offload/compatibility issue and compare the same traffic. These affect quic-go, not universal censorship resistance. `dialer-ip4p-convert` enables IP4P address conversion for an appropriate deployment; it is not generic IPv4/IPv6 leak prevention.

Source: [experimental](https://wiki.metacubex.one/en/config/experimental/).

## Common errors

- A removed `global-client-fingerprint` is not repaired by adding it to a group. Use supported per-node `client-fingerprint`.
- `fingerprint` is certificate pinning, not uTLS client emulation.
- `mode: global` plus `MATCH,DIRECT` does not mean rule mode is active.
- Changing controller `secret` does not secure public proxy/DNS ports.
- Short IDs parsed as integers lose leading zeros: quote them.
- Suppressing AAAA does not block cached/hardcoded IPv6 outside the core.
- A valid YAML document can still contain ignored, obsolete or fork-specific keys.
