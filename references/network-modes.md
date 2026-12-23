# Network modes and platform boundaries

Sources: [ports](https://wiki.metacubex.one/en/config/inbound/port/), [TUN](https://wiki.metacubex.one/en/config/inbound/tun/), [general](https://wiki.metacubex.one/en/config/general/), [listener common fields](https://wiki.metacubex.one/en/config/inbound/listeners/). See [listeners](listeners.md) for all protocol servers.

## Capture is not outbound policy

`mode: rule` applies ordered rules to traffic the core receives. A TUN default route captures traffic but can still send most of it DIRECT. `mode: global` uses the runtime `GLOBAL` group; it does not create TUN routes. `mode: direct` bypasses normal proxy decisions. A system proxy only affects applications that honor that setting.

| Mode | Entry | Typical coverage | Required external work |
|---|---|---|---|
| Manual HTTP | `port` or `mixed-port` | HTTP proxy/CONNECT clients | App proxy setting |
| Manual SOCKS | `socks-port` or `mixed-port` | SOCKS clients; UDP only when client/protocol supports it | App setting; use remote hostname resolution when intended |
| System proxy | Same ports | Proxy-aware applications, not every socket | GUI/OS setting; restore on exit |
| TUN | `tun.enable` | OS-routed TCP/UDP and DNS | Privilege/service, route and DNS integration |
| Redirect | `redir-port` | Transparent TCP | Linux/Android/macOS firewall routing |
| TProxy | `tproxy-port` | Transparent TCP and UDP | Linux/Android policy routing/firewall |
| Named listeners | `listeners[]` | Per-listener routing, authentication and protocol | Explicit bind/firewall rules |

Do not start a system service or change firewall/DHCP settings merely to validate YAML.

**Linux legacy TProxy automation:** the core also has a top-level `iptables` block (`enable`, `inbound-interface`, `bypass`, `dns-redirect`). This is separate from `tun.auto-redirect`. Do not preserve `iptables.enable: true` when enabling TUN: v1.19.35 exits at runtime on that combination even if `-t` passed. The iptables path requires a nonzero `tproxy-port`; `dns-redirect: true` also requires enabled DNS and a valid listener address. Inspect existing firewall ownership and recovery access before changing it. [Tagged runtime checks](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/hub/executor/executor.go).

## Local and shared ports

`allow-lan: false` is the local default. When LAN sharing is requested, choose a specific `bind-address`, restrict `lan-allowed-ips`, use `lan-disallowed-ips` for deny overrides and configure `authentication`. Allow/deny controls do not replace the host firewall. `skip-auth-prefixes` deliberately bypasses authentication for its source networks.

HTTP/SOCKS/mixed `authentication` is distinct from API `secret`. Ordinary local proxy authentication is not transport encryption. Bind explicit protocol listeners to loopback unless remote use is intentional; listener security settings are not necessarily inherited from global proxy ports.

SOCKS UDP is a separate exposure: in v1.19.35 its packet listener does not use TCP username/password or TLS authentication. For shared named `socks`/`mixed` listeners, use `udp: false` unless UDP access is independently restricted. For global proxy ports, verify/block the UDP socket at the firewall rather than assuming `authentication` protects it.

Do not bind DNS `0.0.0.0:53`, public proxy ports or controller `0.0.0.0:9090` without a stated reason and access controls. Router DNS sharing also requires preserving local DHCP/search-domain resolution.

### Local applications can bypass capture exclusions through a proxy port

An app excluded from TUN can still explicitly connect to a reachable local HTTP/SOCKS proxy. `allow-lan: false` limits LAN access to global proxy ports; it does not authenticate local applications. Exclusion from transparent capture is not a prohibition on using another inbound. Traffic entering that proxy is evaluated using its inbound configuration and the core's effective routing mode.

If restricting local use is required:

- Disable unused proxy listeners where the client permits it. Keep any GUI-required management channel separate from proxy ports.
- For retained HTTP/SOCKS TCP access, configure credentials and verify the actual GUI-generated profile. Do not leave a loopback `skip-auth-prefixes` exemption while claiming all local clients must authenticate.
- Check `127.0.0.1` and `::1` independently where bound. Explicit named listeners have their own bind and authentication settings.
- Do not treat credentials as application isolation: processes able to read the same configuration may obtain them. Stronger isolation requires platform-supported access controls.
- Assess SOCKS UDP independently; TCP credentials do not authenticate the UDP socket on this baseline. Disable it on supported named listeners or restrict it through an appropriate OS boundary if needed.
- Do not import Happ subscription headers such as `socks-auth-mode` or `http-auth-mode` as mihomo YAML fields. GUI-specific controls require that client's documentation.

In an authorized local test, retain the app's TUN exclusion and attempt an explicit proxy request. For TCP, compare absent, incorrect and correct credentials, with applicable auth bypasses removed. Check matched policy for one selected and one deliberately direct destination. A SOCKS client refusing to send UDP after failed TCP authentication does **not** prove that the UDP socket is protected. Report untested UDP and address families separately.

## TUN key reference

| Field | Meaning / constraint |
|---|---|
| `enable` | Create/use TUN; administrative integration is needed |
| `stack` | `system`, `gvisor`, `mixed`, `mips`; mips is mihomo's IP stack, added in v1.19.31, not a CPU label |
| `device` | Interface name; macOS custom names begin with `utun` |
| `auto-route` | Install traffic capture routes |
| `auto-detect-interface` | Detect underlying egress to avoid loops; multi-uplink setups may need explicit `interface-name` |
| `auto-redirect` | Linux TCP redirection via iptables/nftables; requires auto-route |
| `dns-mode` | OS DNS setup; v1.19.33+, see below |
| `dns-hijack` | Match DNS traffic into internal resolver; include both UDP and TCP |
| `strict-route` | Enforce routing; Linux makes unsupported paths unreachable, Windows adds DNS leak protections |
| `mtu` | Leave default unless path/fragmentation evidence warrants tuning; not a universal speed knob |
| `gso`, `gso-max-size` | Linux segmentation offload; platform-dependent |
| `inet6-address` | IPv6 interface addresses; requires top-level IPv6 enabled |
| `udp-timeout` | NAT lifetime in seconds (documented default 300) |
| `endpoint-independent-nat` | NAT behavior choice with possible cost; not a blanket game fix |
| `iproute2-table-index`, `iproute2-rule-index` | Linux route table/rule indices; avoid collisions (documented defaults 2022/9000) |
| `congestion-controller` | mips-specific `cubic`, `reno`, `bbr`, `bbr3`; verify actual target core before adopting rolling-doc options |

`system` uses the OS stack; `gvisor` uses a userspace stack; `mixed` uses system TCP and gVisor UDP. Stack choice affects compatibility and performance; keep an existing working choice. The rolling wiki recommends mips; examples use explicit mixed for a conservative, familiar configuration, not because mips is unsupported. Firewall permissions must be tested rather than disabling the firewall globally.

### DNS mode is not fake-IP mode

```yaml
tun:
  enable: true
  stack: mixed
  auto-route: true
  auto-detect-interface: true
  dns-mode: hijack
  dns-hijack:
    - any:53
    - tcp://any:53
  strict-route: true
```

This is a **fragment**, not a universal deploy command:

- `disabled`: leave OS DNS unchanged.
- `native`: set OS DNS to the TUN address.
- `hijack`: native plus interception of other interfaces' port-53 traffic. Windows requires `strict-route`; Linux requires `auto-redirect`.
- Empty keeps legacy behavior: with auto-route, Windows/Linux default to hijack; macOS defaults disabled.

In v1.19.35, any other `dns-mode` value logs a warning and resets to empty/legacy behavior when the TUN listener is created. It is not a config-parser rejection and not a supported custom mode. Validate spelling explicitly; a successful `-t` does not exercise OS DNS setup. See the [tagged TUN constructor](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/listener/sing_tun/server.go).

`any:53` defaults to UDP. Add `tcp://any:53` explicitly. OS/version caveats remain: port-53 interception is not arbitrary DoH/DoT interception, and LAN DNS/Android Private DNS require actual testing. On Linux set `auto-redirect: true` when relying on the additional DNS-mode interception; the provided portable examples leave Linux firewall changes to explicit platform adaptation.

`strict-route` can interfere with VMs or other VPNs; verify VirtualBox/container/WSL and local network access where relevant. It is not proof of a kill switch for all processes or address families.

## Scope and bypass fields

| Fields | Use |
|---|---|
| `route-address` | Custom captured CIDRs instead of default routes |
| `route-exclude-address` | CIDRs excluded from capture; these bypass the core, not just its proxy |
| `route-address-set`, `route-exclude-address-set` | Destination CIDRs from providers into firewall; Linux nftables + auto-route + auto-redirect required; conflict with routing-mark |
| `include-interface`, `exclude-interface` | Interface capture scope; mutually exclusive |
| `include-uid`, `include-uid-range`, `exclude-uid`, `exclude-uid-range` | Linux user scope with auto-route |
| `include-mac-address`, `exclude-mac-address` | LAN source MAC scope; Linux + auto-route + auto-redirect |
| `include-android-user` | Android user profiles |
| `include-package`, `exclude-package` | Android package capture scope, requiring platform integration/auto-route |

Do not translate process `DIRECT` rules into package exclusions: excluded apps bypass the core's DNS, filtering and routing. Do not populate Russian bank or government app names without the user's explicit intent. Legacy `inet4-route-address`, `inet6-route-address`, `inet4-route-exclude-address`, `inet6-route-exclude-address` should migrate to unified route-address/exclude lists.

Android auto-redirect is local IPv4 oriented; hotspot/tethered clients do not automatically inherit VPN capture. Per-app VPN selection may be owned by the GUI rather than raw core YAML.

## IPv6 and local DNS

For IPv4-only core behavior set top-level `ipv6: false` and `dns.ipv6: false`. Apps may still use hardcoded/cached IPv6 outside the core. To claim no bypass, inspect OS routes/firewall and test an explicit IPv6 destination.

For dual stack: enable both settings; add valid `tun.inet6-address`, ensure network/interface IPv6, matching capture routes and server support. Use `fake-ip-range6` only when fake IPv6 is intentional. The core can disable TUN IPv6 if no IPv6 exists on other interfaces; `SKIP_SYSTEM_IPV6_CHECK=1` is an explicit advanced override, not a default fix.

mDNS `.local`, DHCP DNS, search suffixes, enterprise split DNS and VPN DNS are different mechanisms. Forwarding `.local` to a public resolver does not restore mDNS. Preserve actual private-zone resolver policy before capturing DNS.

## Verification by platform

- **Windows:** inspect `Get-NetRoute`, `Get-DnsClientServerAddress`, active adapters and service privilege; verify WSL/VM interaction. Use `curl.exe`, not the old PowerShell curl alias.
- **Linux:** `ip rule`, `ip route get <destination>`, `resolvectl status` where systemd-resolved is used; inspect the active nftables/iptables rules before modifying anything.
- **macOS:** inspect `scutil --dns`, routes and utun selection; distinguish the GUI Network Extension from a standalone core process.
- **Android:** record client/core versions, VPN permission, app allow/exclude list, Private DNS and always-on/block-without-VPN settings.

Tests: one explicit proxy request; one no-proxy request visible through TUN; one LAN/private target; UDP and TCP DNS; matched/unmatched destinations; IPv6 if claimed; recovery after core exit. Report which were actually observed.
