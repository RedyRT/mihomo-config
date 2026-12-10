# Configuration workflow

## Entry points

| Input | Action |
|---|---|
| Existing config and a precise change | Inspect relevant blocks and references; change only affected policy; no setup questionnaire |
| Node YAML/share links plus routing intent | Preserve server parameters, select matching template, produce config |
| Subscription URL | Treat URL/token as secret; obtain only with user-authorized tools; inspect actual format locally, never upload to a public converter |
| New config without node information | Ask for a supported node/profile or offer an explicitly non-operational example |
| Troubleshooting | Collect app/OS, actual core/version, effective profile, exact failure stage and redacted relevant logs |
| Unsupported/ambiguous protocol fields | Identify the unresolved field; verify target implementation; request the server profile rather than silently deleting it |

Do not ask questions answered by existing config or platform context. Reply in the user's language. Keep code keys and protocol names literal.

## Choose the actual traffic capture model

- **Local/system proxy:** `mixed-port`, `allow-lan: false`, no automatic system changes. Applications must use it. A GUI system-proxy switch does not imply TUN or full UDP capture.
- **Desktop TUN:** only when requested or established by the client environment. Requires privilege/service integration and platform-aware DNS/routing. Do not enable a second competing VPN.
- **Android VPN:** the GUI owns VPN service, app exclusions and sometimes DNS. Core YAML fields do not override OS restrictions by themselves.
- **Router/LAN gateway:** explicitly determine LAN subnet, DHCP/DNS ownership, firewall backend and recovery access. Reference support is not permission to change the router.

If the user simply provides nodes, preserve an existing mode; otherwise state a conservative **local proxy + redir-host** default rather than silently taking over the OS. This intentionally differs from the original sing-box skill's automatic TUN choice.

## Policy decisions

Default selective policy mirrors the source skill's intent, not its syntax:

1. Explicit local/user exceptions.
2. Private destinations that should remain local.
3. Explicit service/domain rules requiring proxy.
4. An inspected Russia community domain feed, if desired.
5. `MATCH,DIRECT`.

No advertisements are blocked automatically; add a separate inspected ad provider when requested. A failed ad block can break login/CDN dependencies. Avoid broad `.ru`, bank package lists, `GEOIP,RU,DIRECT`, CN/geolocation-!cn rules and geolocation DNS heuristics as implicit policy.

For **proxy-all**, keep only agreed local exceptions, route ordinary public DNS through PROXY, and ensure the group has no direct members. End with `MATCH,PROXY` followed by `MATCH,REJECT` to catch traffic skipped because PROXY lacks the required UDP capability; verify this behavior on the target build. For selective proxy-only domains, place an equivalent narrowly scoped rejection guard after their proxy rule if unsupported UDP must not fall through to DIRECT. These guards are not a blanket QUIC ban. They protect only captured traffic; DNS bootstrap, internal provider download retries and deliberate exceptions have separate paths. Fail-closed at the OS requires separate firewall/capture enforcement and testing.

IPv4-only examples set both top-level `ipv6: false` and `dns.ipv6: false`. State that these settings are not an OS IPv6 kill switch. Dual stack requires working IPv6 capture, proxy/server support, DNS and TUN addresses; see [network modes](network-modes.md).

## Summary before YAML

Use a short factual summary; do not require a second confirmation after an explicit generation request:

```text
Core: official mihomo v1.19.34 (or identified embedded version)
Capture: local proxy / TUN / client-managed VPN
Routing: selected domains PROXY; all other traffic DIRECT
DNS: redir-host / selective fake-IP; independent node bootstrap
IPv6: disabled in core/DNS, not disabled on the OS
Nodes: supplied parameters retained; missing fields listed explicitly
```

For client GUI imports, identify its profile overlay/merge behavior. It may replace `dns`, `tun`, ports, controller, rules or providers. Export/read the **effective** config after import. A separately validated YAML file does not prove that the GUI uses it.

## Materialize a final config

- Replace the demonstration node as a whole; update group members, `dialer-proxy`, DNS suffixes, provider `proxy` references and rules consistently.
- Give nodes/groups/listeners/providers stable distinct names. Quote credentials, UUIDs, numeric-looking short IDs, DNS URLs and wildcard strings.
- Make provider paths unique and relative to the intended `-d` directory. Explain network/list availability and first-start bootstrap.
- Choose real reachable resolvers for the user's network. Template resolver IPs are examples of public services, not promises of reachability or privacy.
- Do not silently use placeholder subscriptions, credentials or missing provider files in a purported working result.
- Do not import panel-side `remnawave:` expansion directives into a standalone core config.

## YAML formatting

Generated profiles and configuration fragments must use readable multiline block-style YAML, both in saved files and fenced `yaml` blocks in chat:

- Use two spaces per indentation level, never tabs.
- Put each mapping entry on its own line. Expand nested mappings, including proxy nodes, instead of writing inline `{...}` objects.
- Write lists with one `-` item per line, including single-item lists. Do not use inline `[...]` collections.
- Separate top-level settings or sections with blank lines.
- Keep each scalar value intact. Long URLs, keys, credentials and comma-separated routing rules may remain on one line; do not insert line breaks into their values to meet a width limit.
- A screenshot supplied as a formatting example defines layout only. Do not copy its DNS, routing, security or logging choices unless requested.

Example formatting fragment, not a complete profile:

```yaml
mode: rule

log-level: info

allow-lan: false

dns:
  enable: true
  enhanced-mode: redir-host
  nameserver:
    - "1.1.1.1"

rules:
  - "MATCH,DIRECT"
```

Expand compact examples from reference material into this format before delivering a configuration. Preserve values and policy when reformatting an existing profile.

## Verification and delivery

1. Duplicate-key-safe YAML parse and reference checks.
2. Matching binary `mihomo -v` then `mihomo -t` in an isolated data directory with required local resources. Keep all diagnostics.
3. If runtime access is authorized: provider loaded/count correct; selected proxy current; representative direct and proxy requests route as intended; DNS bootstrap works without warm cache; UDP/IPv6 tested if claimed.
4. For TUN: issue a request with explicit proxy disabled and observe it in core logs/API. A successful explicit HTTP proxy request is not a TUN test.
5. For chains/fail-closed claims: test a **new** connection when the entry is unavailable and check no direct/entry-only fallback.

Deliver actual YAML or requested files, changed policy, measured checks and known limits. Do not expose subscription tokens, controller secrets, private keys or unrelated connection metadata in logs/screenshots.

Sources: [configuration](https://wiki.metacubex.one/en/config/), [supported clients](https://wiki.metacubex.one/en/startup/client/client/), [CLI source v1.19.34](https://github.com/MetaCubeX/mihomo/blob/v1.19.34/main.go).
