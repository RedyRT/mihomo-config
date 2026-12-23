# DNS, fake-IP and routing

Sources: [DNS fields](https://wiki.metacubex.one/en/config/dns/), [types](https://wiki.metacubex.one/en/config/dns/type/), [hosts](https://wiki.metacubex.one/en/config/dns/hosts/), [resolution flow](https://wiki.metacubex.one/en/config/dns/diagram/), [sniffer](https://wiki.metacubex.one/en/config/sniff/). Baseline: v1.19.35; DNS and route decisions are separate.

## Resolver roles: do not collapse them

| Field | Role | Bootstrap constraint |
|---|---|---|
| `default-nameserver` | Resolves the hostname of a DNS upstream | IP-address-based endpoint; encrypted IP-addressed DNS is allowed, not only bare UDP IPs |
| `proxy-server-nameserver` | Resolves proxy node hostnames | Reachable before the proxy is established; do not detour through that same node |
| `proxy-server-nameserver-policy` | Per-node-domain resolution policy | Effective only with a nonempty `proxy-server-nameserver` |
| `nameserver-policy` | Chooses resolver(s) for matching queried domains | Domain wildcard, `geosite:...`, or `rule-set:...`; inspect actual set domain content |
| `nameserver` | Default domain queries | Explicitly choose direct or proxy transport as appropriate |
| `fallback` + `fallback-filter` | Alternative DNS response selection | Not proxy failover; its implicit CN geographic filtering is inappropriate for this skill's defaults |
| `direct-nameserver` | Re-resolution for direct outbound | Optional; defaults to ordinary policy/servers when empty |
| `direct-nameserver-follow-policy` | Lets direct resolver follow domain policy | Default false; matters only when direct-nameserver is configured |

DNS `enable: false` uses the global system resolver. In v1.19.35, if that resolver discovers no system servers, it falls back to **114.114.114.114 and 8.8.8.8**. For an explicit Russia resolver policy keep DNS enabled with deliberate upstreams rather than relying on this fallback. This fallback belongs to the global system resolver; do not assume every explicit `system://` entry has it. `listen` serves both UDP and TCP; bind `127.0.0.1:1053` for local use. Top-level `hosts` is distinct from `dns`; `use-hosts` and `use-system-hosts` default true.

A secure resolver reachable **through a working proxy** does not bootstrap that proxy. Resolve `edge.example.net` with independent direct DNS or use the supplied endpoint IP while retaining the correct TLS SNI. Avoid `system` when system DNS points back to mihomo.

## Russia selective DNS pattern

Fragment; `PROXY` and domain-containing `ru-selected` must already exist:

```yaml
dns:
  enable: true
  listen: 127.0.0.1:1053
  ipv6: false
  enhanced-mode: redir-host
  default-nameserver:
    - 1.1.1.1
  proxy-server-nameserver:
    - 1.1.1.1
  nameserver:
    - 1.1.1.1
  nameserver-policy:
    'rule-set:ru-selected':
      - 'https://1.1.1.1/dns-query#PROXY'
  respect-rules: false
```

The plain resolver is an explicit direct bootstrap/default example; substitute a reachable ISP/local resolver when appropriate. The selected-domain DoH connection is explicitly proxied by the `#PROXY` suffix. Plain DNS discloses queried names to its resolver and network. Choosing encrypted direct DNS improves transport privacy, not guaranteed anti-blocking.

Use the **same domain intent** in `RULE-SET,ru-selected,PROXY` before `MATCH,DIRECT`. Explicit service additions need corresponding `nameserver-policy` entries. If a `direct-nameserver` is added, decide whether it should honor these policies; a selector change to DIRECT does not automatically rewrite DNS.

For proxy-all DNS, use proxied `nameserver` rather than only list-scoped policies, while retaining direct node bootstrap. For private zones, configure a policy to the actual LAN resolver and ensure it is not intercepted back into the same resolver.

### Routing DNS connections

`respect-rules: true` makes DNS upstream connections follow traffic rules, requiring independent `proxy-server-nameserver`. Explicit URL `#RULES` requests this behavior. An explicit `#PROXY` chooses that named outbound/group; if no matching name exists, the suffix can be interpreted as an interface. Verify names exactly.

Do not combine `respect-rules` with `prefer-h3` as a default; the documentation discourages it. DNS connections over UDP/QUIC need a usable UDP path.

## Real addresses versus fake addresses

| Choice | Behavior | Main constraint |
|---|---|---|
| `enhanced-mode: redir-host` | Return real IPs; maintain domain mapping for routing | Shared IPs, app DNS, cache or direct-IP connections can limit domain recovery |
| `enhanced-mode: fake-ip` | Return synthetic IPs mapped by mihomo | Connections to those IPs must return to the same core holding the mapping |

`fake-ip-range` commonly uses `198.18.0.1/16`; check real routes for collision with benchmark networks. `fake-ip-range6` is optional and requires deliberate IPv6 design. `profile.store-fake-ip: true` persists mappings in the data directory. It does **not** persist normal DNS answers. Do not invent sing-box cache fields or `dns.optimistic`.

`fake-ip-filter-mode`:

- `blacklist` (default): matching domains receive real IPs.
- `whitelist`: only matching domains receive fake IPs.
- `rule`: evaluate ordered rules with `real-ip` / `fake-ip` targets, supporting domain rules, GEOSITE, domain-bearing RULE-SET and MATCH.

Selective fake-IP fragment:

```yaml
dns:
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  fake-ip-filter-mode: rule
  fake-ip-filter:
    - DOMAIN-SUFFIX,lan,real-ip
    - DOMAIN-SUFFIX,local,real-ip
    - RULE-SET,ru-selected,fake-ip
    - MATCH,real-ip

profile:
  store-fake-ip: true
```

These are **DNS** rules. They neither bypass TUN nor imply DIRECT. Add ordinary route exceptions separately if desired. A domain filtered to real IP can still go through the proxy.

Preserve only necessary local/captive-portal/NTP/game exceptions. Test broken applications individually rather than importing a giant China-specific filter list. Redir-host is the safer local-proxy default if DNS clients can escape proxy capture. Fake-IP DNS cannot be shared with clients that send resulting connections outside mihomo.

Clear stale OS/app DNS cache when switching modes; fake-IP flush also invalidates existing mappings, so treat it as a disruptive operation. Do not tune `fake-ip-ttl` without a measured requirement.

### Real-IP mapping control (v1.19.35+)

`dns.fake-ip-disable-mapping` defaults **false** and is effective only with `enhanced-mode: fake-ip`. Setting it true skips learning **real IP → queried hostname** from ordinary DNS answers. It does not disable fake-IP allocation, the fake-IP pool, or `profile.store-fake-ip`; it has no effect in `redir-host`.

Real-IP exceptions still receive real addresses, but later IP-only connections may no longer recover their hostname for domain rules. Explicit proxy-request names or sniffing may supply it; otherwise a selective profile can fall through to an IP rule or `MATCH,DIRECT`. Leave the option unset/false unless that loss is intentional.

This is not a complete cache wipe: hosts processing can still add mappings, and reload can retain existing mappings. Do not promise immediate memory reclamation or that all real-IP hostname mappings disappear. The default fake-IP filter also corrects the `msftncsi` connectivity-check spelling in this release; it does not replace a profile's explicit filter policy.

Sources: [tagged DNS parsing](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/config/config.go), [middleware](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/dns/middleware.go), [reload state](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/dns/enhancer.go).

## Resolver transports and modifiers

| Value | Meaning |
|---|---|
| `1.1.1.1`, `udp://1.1.1.1` | Ordinary DNS over UDP |
| `tcp://1.1.1.1` | Ordinary DNS over TCP |
| `tls://1.1.1.1` | DNS over TLS |
| `https://1.1.1.1/dns-query` | DNS over HTTPS |
| `quic://resolver.example:853` | DoQ; actual endpoint/port must be supported |
| `system`, `system://` | OS resolver; inspect recursion risk |
| `dhcp://interface` | Obtain resolver for interface. In v1.19.35 `dhcp://system` is a compatibility alias for `system`, without a CMFA-only platform check; the rolling wiki's restriction is stale. |
| `ts://tailscale` | DNS of a named Tailscale outbound |
| `et://easytier` | Named EasyTier overlay A/PTR; use narrowly in policy |
| `rcode://success` | Empty successful DNS response |
| `rcode://name_error`, `refused`, `server_failure`, `format_error`, `not_implemented` | Synthetic response codes, not transport failures |

Quote URLs with `#`/`&`. A bare fragment selects a proxy/interface or `RULES`; option modifiers need explicit `key=value`, joined with `&`. Examples: `#h3=true`, `#PROXY&h3=true`, `#PROXY&disable-ipv6=true`. Supported keys include `h3`, `skip-cert-verify`, `name-cert-verify`, `ecs`, `ecs-override`, `disable-ipv4`, `disable-ipv6`, `disable-qtype-<number>`. Preserve certificate verification. `name-cert-verify` changes certificate verification name, **not SNI**. ECS exposes a subnet; do not add it by default. TYPE65 filtering changes HTTPS/ECH discovery and is not an innocent universal optimization.

`cache-algorithm`: `lru` default or `arc`. `prefer-h3` prefers HTTP/3; URL `#h3=true` forces it and requires server/UDP support. Bare `#h3` is parsed as a proxy/interface name and does not enable HTTP/3. Do not infer low latency from a DNS provider's country.

## Fallback, hosts and matching

With `fallback`, regular/fallback queries can run concurrently; `fallback-filter` decides which answer to use. `fallback-lazy-query: true` evaluates ordinary answers before querying fallback. An implicit `geoip-code: CN` exists: omit fallback in the default Russia design rather than merely replacing CN with RU.

`fallback-filter.geoip`, `.geoip-code`, `.ipcidr`, `.domain` control selection. Deprecated `.geosite` should move to `nameserver-policy`. An IP hosted outside Russia is not thereby polluted.

`hosts` values may be a single IP, list of IPs, or a redirect hostname; hostname redirects cannot be arrays. Exact names take precedence over wildcard entries. `*.example.org` matches one subdomain level, `+.example.org` includes apex and all subdomains, `.example.org` excludes apex. These are not interchangeable with routing `DOMAIN-WILDCARD` semantics.

The documented direct re-resolution behavior includes UDP since v1.19.10, but TUN UDP re-resolution is limited to fake-IP mode. Do not promise that `direct-nameserver` fixes every redir-host UDP connection.

## Sniffing and bypasses

`sniffer.enable`; `sniff.HTTP/TLS/QUIC.ports` choose protocol/ports. `force-dns-mapping` sniffs redir-host-mapped traffic; `parse-pure-ip` handles connections lacking a recovered name. `override-destination` defaults true upstream; this skill's examples explicitly set false to avoid unexpectedly replacing destinations. Per-protocol values override it.

`force-domain`, `skip-domain`, `skip-src-address`, `skip-dst-address` narrow scope. Sniffing may recover visible HTTP Host/TLS SNI/QUIC information; it cannot guarantee recovery through encrypted names, ECH, custom protocols or missing packets. It is not HTTPS decryption.

`dns.ipv6: false` produces empty AAAA responses; it is not an OS firewall. Port-53 hijacking does not catch arbitrary application DoH/DoT, Android Private DNS or HTTPDNS. Diagnose the actual resolver, connection family and recovered name before changing censorship settings.

## Test matrix

Check selected and unselected domains, local zones, A and AAAA, DNS over UDP and TCP, cold node bootstrap, provider first download and app-owned encrypted DNS. Use the actual DNS listener/captured client for fake-IP, hosts and AAAA-suppression tests: `/dns/query` bypasses that middleware and only inspects the upstream resolver. Compare route/provider state, new connections and logs. A real returned IP does not by itself prove DIRECT; a fake IP does not prove the remote proxy works.
