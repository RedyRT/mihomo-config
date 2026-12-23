# Proxy providers and groups

A proxy provider loads nodes; a group chooses among nodes and other groups; a rule points to a group or outbound. For a failed connection follow the references in that order. `proxies` at the root defines outbounds; `proxies` inside a group references their names or other groups; `use` references `proxy-providers` keys. Give configured providers, groups and static nodes distinct names, and avoid reusing built-ins. An unreferenced provider or a regex alone does not populate a group.

## Group behavior (v1.19.35)

| `type` | Selection |
| --- | --- |
| `select` | Manual. `default-selected` is the YAML starting choice, and the first member wins if that name is omitted or unavailable. `profile.store-selected` and a dashboard/controller can restore or set a different selection; inspect `now` at runtime. |
| `url-test` | Favors the healthy node with the best latency to the configured probe URL; `tolerance` (ms) provides hysteresis. This is not a speed test or a test of every destination/transport. |
| `fallback` | Favors the first healthy member in list order when not overridden by a healthy manual selection. Put primary before secondary. This is not a retry of the same request over every member. |
| `load-balance` | `strategy: consistent-hashing` (default), `round-robin`, or `sticky-sessions`. See below. |

`round-robin` rotates among healthy candidates rather than hashing. `consistent-hashing` uses destination IP, or the effective registrable domain (eTLD+1) when available, not an individual full URL. `sticky-sessions` adds the source IP to the default key and caches the chosen member for about 10 minutes. With either hashing strategy, `hash-key: in-user` pins authenticated requests by inbound username instead of the address-derived key, and falls back to the original key for unauthenticated traffic. Use from v1.19.32; specifying it with `round-robin` is an error. Consistency does not survive every member-list, ordering or health change. The official parser does not accept a `smart` type; it rejects the old `relay` group too ([migration](migration.md)). Use outbound `dialer-proxy` for a chain, not nesting of selection groups alone.

For `fallback`, inspect `fixed` after restoring selections or refreshing a subscription. If a pinned name disappears, this release can return the first member even when another member is healthy. Deliberately clear the stale pin before evaluating automatic failover.

Unlike `select`, `fallback` and `url-test`, `load-balance` reports UDP support whenever group-level UDP is enabled, regardless of the chosen member. That member can fail during packet setup without rule fall-through. Use UDP-capable members throughout a group intended to carry UDP.

`GLOBAL` is a predefined selector used by global mode. By default it fills from configured outbounds/groups and includes built-in direct/reject choices; it does not mean “always proxy.” You may define your own group named `GLOBAL`, listing the intended groups in the desired order. Some clients use this order for their UI. `hidden` and `icon` are API metadata; the client decides whether to render them.

### Membership and filtering

- `proxies` explicitly includes named members. `include-all-proxies` appends configured static outbounds in name order, not other groups. `include-all-providers` imports every provider in name order and replaces `use`; `include-all` enables both flags. Prefer explicit names for privacy-sensitive routes.
- `filter` applies to provider members and static nodes auto-added via `include-all-proxies`, not to ordinary explicitly named `proxies`. `exclude-filter` is a name exclusion after inclusion. Both use regexes; separate multiple expressions with a backtick. Ordered inclusion patterns can change member order. Use `(?i)` explicitly for case-insensitive name matching. Group `exclude-type` is a case-insensitive pipe-separated list of runtime adapter type names (e.g. `Shadowsocks|Http`), not regex; stable `GroupBase` applies it to the resulting member list, including imported members. This differs from the proxy-provider setting with the same spelling.
- `empty-fallback` is an outbound name (never another group). If membership becomes empty, the default `COMPATIBLE` dials directly. For a group that must not silently go direct, use `empty-fallback: REJECT` and don't include direct adapters indirectly. A group still needs a source (`proxies`/`use` or a suitable inclusion option). Nonempty members that all fail probes do **not** make this an empty group. For example, `fallback` uses its first member when none are healthy; use real traffic to verify service availability.
- `disable-udp` makes a group ineligible for UDP in rule matching; it is not a block rule, and it can cause a later policy to win. Match or reject intentionally scoped unsupported UDP if it must not go direct. For `interface-name`, `routing-mark`, and `dialer-proxy`, set them on the outbound rather than on the group. The wiki calls the first two deprecated at group level; the v1.19.35 group parser logs them as removed and does not apply them there. `dialer-proxy` is never a group-level setting, although an outbound may reference a group as its dialer.

## Proxy-provider inputs

| `type` | Required input and role of `path` |
| --- | --- |
| `http` | `url` for a subscription; optional unique cache `path`. Without a path, the cache name derives from the URL's MD5 under HomeDir's `proxies` directory. |
| `file` | `path` to an existing local provider file. For offline use this avoids any subscription fetch. |
| `inline` | `payload` is a YAML sequence of node mappings, in the same schema as root `proxies`. No external file. |

HTTP/file contents can be YAML with top-level `proxies:`, newline-separated supported share URIs or a Base64 encoding of a URI list. Do not mix those formats in one feed or assume a complete YAML profile gets merged: the node list is the relevant part. Check content negotiation or the provider's documented URL variant if it returns HTML, a panel stub, a different platform format, or zero usable nodes. Treat URLs, node payload, cache files and headers as potentially credential-bearing.

`interval` refreshes the source (seconds); `health-check.interval` measures nodes, independently. `proxy` is the named policy **for downloads**, not a chain applied to each node; see [bootstrap and HTTP fallback](rule-sets.md#public-russia-domain-feed-and-cold-start-behavior). `header` maps request header names to lists of values; preserve secret authorization locally. `size-limit` caps bytes read; `0` is unlimited. Provider files and cache paths should be distinct and inside `-d` HomeDir unless an explicit `SAFE_PATHS` root permits them. HTTP/file `payload` can supply fallback nodes until the real source loads; it is not appended to fetched nodes. Choose fallback nodes deliberately; missing cache plus no usable payload can leave a provider empty.

The refresh timer applies to HTTP sources. Local `file` providers use a filesystem watcher; changing the file can reload it without waiting for `interval`, including when the interval is zero.

### Provider filters and overrides

Provider `filter`/`exclude-filter` use incoming node names **before** renaming, with the same backtick-separated regex syntax. Provider `exclude-type` compares the original YAML `type` values, e.g. `ss|http`, case-insensitively, with no regex. A zero-node result can be a provider parse error; on refresh the failing result does not replace a prior working list. Group filters see the final node names and adapter types after overrides. Check which stage actually removed the node.

`override` applies fixed node settings, then sequential `proxy-name` replacements (`pattern`, `target`, including regex groups), then `additional-prefix`/`additional-suffix`, then sequential `override-expr`. Fixed fields are `tfo`, `mptcp`, `udp`, `udp-over-tcp`, `up`, `down`, `dialer-proxy`, `interface-name`, `routing-mark`, `ip-version`, `skip-cert-verify`, and `name-cert-verify`. Keep TLS checks enabled. Don't turn on UDP, bandwidth, interface or transport options for unrelated protocols en masse. v1.19.35 also parses provider-level `dialer-proxy` as an initial default; fixed `override.dialer-proxy` and then expressions can override it. Prefer the explicit `override.dialer-proxy` form. Never point it at a group that could select these same nodes. When using YAML anchors, overriding `override` or `health-check` as a whole replaces that mapping; merges are not recursive.

`override-expr` (since v1.19.29) uses a built-in yq-style subset; it does not invoke `yq`. It can assign or delete fields, transform lists/maps using pipes and functions, and conditionally edit selected objects. Each item must yield exactly one mapping. Use parentheses around a pipeline or boolean expression on the right of an assignment; variables, dynamic paths, recursive descent, file/environment access and yq CLI options are not supported. Use fixed fields or `proxy-name` for simple changes; only add expressions when the intended structured edit needs them. For the operator/function list see the [official override reference](https://wiki.metacubex.one/en/config/proxy-providers/#overrideoverride-expr).

### Encrypted subscriptions (age)

Set `age-secret-key` on the provider if the server responds with encrypted ASCII-armored age v1 data. v1.19.35 accepts x25519 and hybrid mlkem768-x25519 identities. The core will not automatically send a public key: register it with the provider or send an agreed `X-Age-Public-Key` header yourself. Never use the secret key as that header. For main config decryption use `-age-secret-key` or `CLASH_AGE_SECRET_KEY`, not the per-provider setting. The official CLI provides `mihomo age keygen`, `age keygen-pq`, `age convert`, `age encrypt`, and `age decrypt`; use private files, not shared chat or logs, for generated secrets. Armor encryption is an additional content envelope, not a reason to disable HTTPS validation.

### Health-check boundaries

Set provider `health-check.enable`, `url`, `interval` (seconds), `timeout` (ms), `lazy` (default `true`), and optionally `expected-status` (default any; use `"204"`, `"200/204"` or ranges like `"200-299"`). A provider check enabled with nonempty URL and omitted interval gets 300 seconds in v1.19.35; omitted timeout uses 5000 ms. Choose a stable, reachable probe with the expected HTTP status, not a regional default assumed to work everywhere.

Groups have their own `url`, `interval`, `timeout`, `lazy`, `expected-status`, and `max-failed-times` (default five; failures can trigger an additional check). An automatic group with explicit static members defaults to a 300-second check interval when unspecified. Set provider checks explicitly for imported nodes. The rolling groups wiki describes the group's URL as checking only `proxies`; the tagged parser also registers an explicitly configured group URL as an extra probe on imported providers when applicable. When no group URL is set, the core can inherit the first nonempty provider probe URL. Use consistent URL and status criteria for nodes compared in the same group; don't assume the group's check overrides the provider's check settings. A healthy probe is not proof of subscription availability, destination reachability, game/voice UDP, DNS correctness or resistance to local restrictions.

Illustrative fragment, **not runnable**: replace both `example.invalid` endpoints. `PROXY` has no direct member; `DIRECT` here is only the download path.

```yaml
proxy-providers:
  my-subscription:
    type: http
    url: 'https://subscription.example.invalid/mihomo'
    path: ./proxies/my-subscription.yaml
    interval: 21600
    proxy: DIRECT
    health-check:
      enable: true
      url: 'https://probe.example.invalid/204'
      interval: 300
      expected-status: '204'
proxy-groups:
  - name: PROXY
    type: url-test
    use:
      - my-subscription
    tolerance: 50
    empty-fallback: REJECT
```

When diagnosing, compare authenticated controller `GET /providers/proxies` (provider members, source status) with `GET /proxies` (group members and selection). Check the first uncached provider fetch, then verify the fetched content, filter string, translated node settings, probe response code and a real target connection in order. Don't publish the controller or dump subscription secrets to troubleshoot.

Sources: [Official proxy groups](https://wiki.metacubex.one/en/config/proxy-groups/), [load balance](https://wiki.metacubex.one/en/config/proxy-groups/load-balance/), [proxy providers](https://wiki.metacubex.one/en/config/proxy-providers/), [provider content](https://wiki.metacubex.one/en/config/proxy-providers/content/), [tagged group parser](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/adapter/outboundgroup/parser.go), [membership](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/adapter/outboundgroup/groupbase.go), [load balancing](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/adapter/outboundgroup/loadbalance.go), [provider parser](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/adapter/provider/parser.go), [overrides](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/adapter/provider/override.go) and [health checks](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/adapter/provider/healthcheck.go).
