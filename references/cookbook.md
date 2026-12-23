# Operations, API and troubleshooting

Sources: [API](https://wiki.metacubex.one/en/api/), [stable CLI](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/main.go), [stable controller routes](https://github.com/MetaCubeX/mihomo/tree/v1.19.35/hub/route), [configuration](https://wiki.metacubex.one/en/config/).

## Validate the actual binary and configuration

```bash
mihomo -v
mihomo -h
test -f /absolute/path/config.yaml &&
  mihomo -t -config= -d /path/to/isolated-data -f /absolute/path/config.yaml
```

On Windows use the executable path with PowerShell's call operator when needed:

```powershell
& 'C:\tools\mihomo.exe' -v
if (-not (Test-Path -LiteralPath 'C:\profiles\config.yaml' -PathType Leaf)) { throw 'Config file not found' }
& 'C:\tools\mihomo.exe' -t -config= -d 'C:\temp\mihomo-check' -f 'C:\profiles\config.yaml'
```

`-d` owns provider caches, Geo databases and persistent selections/mappings. `-f` chooses the profile only when no inline config overrides it. `-config=` clears the default inherited from `CLASH_CONFIG_STRING`; without it, `-t -f` can report success for unrelated inline content while the file is invalid. Relative `-f` paths resolve against the process working directory, not `-d`; use absolute config paths for diagnostics. A GUI/service may run another binary and generated YAML. Inspect actual command line/loaded profile before changing files.

Verify the file already exists: file-mode initialization can create a missing config containing only `mixed-port: 7890` and then report success. Parsing can also initialize/download required geodata; stage required assets before claiming an offline check.

`-t` parses the config and exits; it does not prove listeners can bind, privilege is sufficient, proxy credentials work, a provider refresh succeeds, or TUN captures traffic. Unknown/obsolete keys may be ignored, and some removed fields emit error logs without a failing exit status. Inspect the complete diagnostics.

Do not treat YAML parsing or a passing bundled validator as a complete upstream schema validator. The bundled script checks this skill's files and template invariants; rare protocol semantics belong to the matching core/source and live server.

Start only when authorized and prepared for network changes:

```bash
mihomo -config= -d /path/to/data -f /absolute/path/config.yaml
```

On Linux inspect `systemctl cat <actual-unit>` and `journalctl -u <actual-unit>` if service-managed. Do not invent a service name. Windows GUI service mode and macOS/Android VPN integration are client responsibilities.

## Evidence ladder

1. YAML shape and no duplicate keys.
2. References resolve and protocol/field exists in this build.
3. Matching core accepts config without relevant diagnostics.
4. Runtime ports/TUN/DNS start and provider content loads.
5. A new connection matches the intended rule, group, node and chain.
6. Application login/content/voice succeeds; successful latency probes are narrower.
7. Failure behavior meets the user's scope when nodes, DNS or providers are unavailable.

Record the highest observed level, not the level inferred from a green button.

## Read-only controller evidence

Authenticate HTTP API with `Authorization: Bearer <secret>`. Encode node/group/provider names in URL paths. A command in a shell history can reveal secrets; use a local environment variable rather than a pasted token.

```bash
curl --fail --silent --show-error \
  -H "Authorization: Bearer ${MIHOMO_SECRET}" \
  http://127.0.0.1:9090/proxies
```

PowerShell equivalent:

```powershell
$headers = @{ Authorization = "Bearer $env:MIHOMO_SECRET" }
Invoke-RestMethod 'http://127.0.0.1:9090/proxies' -Headers $headers
```

| GET endpoint | Evidence |
|---|---|
| `/version` | Actual core version and Meta identity |
| `/configs` | Sensitive runtime config subset, not complete effective YAML; shortcut server settings can expose credentials and inline private keys. Extract only necessary diagnostic fields and redact them. |
| `/proxies`, `/proxies/<name>` | Members, current `now`, capabilities and delay history |
| `/group`, `/group/<name>` | Group state |
| `/providers/proxies` | Subscription providers and parsed nodes |
| `/providers/rules` | Loaded rule providers and counts |
| `/rules` | Active order and targets; available hit metadata depends on build |
| `/connections` | Active metadata, matched rule, `rulePayload`, `chains`; short-lived flows may disappear |
| `/traffic`, `/memory` | Traffic/memory streams, not throughput benchmark proof |
| `/logs?level=debug` | Streaming log evidence; redact unrelated destinations and tokens |
| `/storage/<key>` | Controller storage value; not a place to expose secrets |

`/logs`, `/traffic`, `/memory`, `/connections` also support streaming/WebSocket variants documented by the target API. Rolling docs describe extra response fields and structured log format; verify target routes before scripting against optional fields.

## APIs with side effects

These are **not** passive inspection:

| Request | Effect / caution |
|---|---|
| `PUT /proxies/<group>` with `{"name":"node"}` | Changes current selection; record and restore old value |
| `DELETE /proxies/<group>` | Clears an automatic group's fixed selection; not selector removal |
| `GET /dns/query?name=example.com&type=A` | May answer from cache or send an upstream DNS request; not passive or guaranteed fresh. Bypasses listener middleware, so it does not prove fake-IP, hosts or listener-side AAAA behavior. Use an authorized test name. |
| `GET /proxies/<node>/delay?url=...&timeout=5000` | Sends a probe; milliseconds, measures that URL only |
| `GET /group/<group>/delay?...` | Probes members and can clear a pinned automatic-group selection |
| `PUT /providers/proxies/<name>` | Downloads/refreshes a subscription |
| `GET /providers/proxies/<name>/healthcheck` | Sends provider probes |
| `GET /providers/proxies/<provider>/<node>/healthcheck?...` | Tests one provider node |
| `PUT /providers/rules/<name>` | Refreshes rules, possibly changing policy |
| `PATCH /configs` | Changes runtime settings; may not survive restart |
| `PUT /configs?force=true` | Reloads config from path/payload; safe-path restrictions apply |
| `PATCH /rules/disable` | Temporary index-based disabling; indices change when rules change |
| `DELETE /connections/<id>` or `/connections` | Closes one/all active connections |
| `POST /cache/dns/flush` | Clears resolver cache |
| `POST /cache/fakeip/flush` | Clears mappings; existing fake-address clients may break |
| `POST /configs/geo` / `/upgrade/geo` | Updates databases and writes local data |
| `POST /restart` | Restarts the core |
| `POST /upgrade`, `/upgrade/ui` | Updates binary/dashboard; supply-chain and service impact |
| `PUT` / `DELETE /storage/<key>` | Changes persistent controller data |
| `PUT /debug/gc`, `/debug/pprof/*` | Debug actions/profiling; debug level required. In v1.19.35 these routes bypass bearer-secret authentication; restrict controller reachability or independently block `/debug`. Dumps can contain sensitive state. |

Check exact supported endpoint/method against the running version. Do not promise every rolling API response shape on old embedded cores. HTTP API secrets do not protect Unix sockets, named pipes, external DoH, debug routes or static `/ui` files. Keep the UI directory separate from configs, credentials and subscriptions; see [schema](config-schema.md). Test fake-IP, hosts and AAAA suppression through the actual DNS listener/captured client, not `/dns/query`.

## Direct, proxy and TUN tests

From the actual proxy port, with environment bypass disabled:

```bash
curl --noproxy '' --proxy http://127.0.0.1:7890 \
  --connect-timeout 5 --max-time 15 -I https://example.com/
curl --noproxy '' --proxy socks5h://127.0.0.1:7890 \
  --connect-timeout 5 --max-time 15 -I https://example.com/
```

`socks5h` passes the hostname to the proxy; `socks5` may resolve locally. On Windows call `curl.exe`. An explicit proxy request bypasses a system-proxy misconfiguration and does not prove TUN works.

For TUN, use a request without explicit proxy and verify it appears in the core. Compare a selected domain, an unselected domain and a LAN destination. Check **new connections**, since already-open sockets do not necessarily switch policy. HTTP 403 can mean the remote application rejected an otherwise working transport; a 204 health probe does not establish access to a service's login/media API.

DNS tests need UDP and TCP to the real listener (`dig @127.0.0.1 -p 1053 example.com A` and `+tcp` where dig is available), AAAA policy, the app's own resolver and cold bootstrap. Do not send private corporate names to public resolvers as a diagnostic shortcut.

## Symptom → next discriminating check

| Symptom | Check before proposing a fix |
|---|---|
| `-t` succeeds, startup fails | First runtime error; bind conflicts, unavailable address/interface, TUN privilege |
| Subscription loads, group empty | Provider node names, `use`/include fields, regex and exclude-type; explicit empty-fallback |
| Provider download stalls | DNS bootstrap, direct/download path, initial node source, cache path and permissions |
| Domain uses DIRECT unexpectedly | Effective mode/YAML, listener forced `proxy`, rule order, recovered domain, real loaded list, current group selection |
| Wrong behavior only after restart | Persisted selections/fake-IP, changed `-d`, GUI overwrite or stale app DNS |
| Only UDP/voice/games fail | Actual UDP support through all hops, capture, NAT timeout, packet encoding, ISP UDP restriction |
| TLS/certificate error | Clock, SNI/certificate name, chain trust, key/short ID, protocol/server settings; keep verification enabled |
| Fake IP appears outside the client | DNS provided to a device/app whose traffic does not return to same core |
| Some apps bypass TUN | Include/exclude scope, app DoH/Private DNS, IPv6, alternate adapters, client VPN implementation |
| Mobile works on Wi-Fi but not cellular | Endpoint IP/port, UDP/TCP, SNI/handshake and access-network allowlist; not just DNS |
| Higher battery/CPU use | Health-check frequency, active/idle connections, log volume, keepalive, stack, Geo loader; compare identical traffic |
| Download stalls after handshake | Packet path/MTU/UDP/DPI or server issue; isolate by transfer size and network, not random fragmentation presets |

See [Russia diagnostics](russia-dpi.md) before attributing these symptoms to censorship.

## Maintenance commands

MRS conversion works for domain/ipcidr only:

```bash
mihomo convert-ruleset domain text domains.txt domains.mrs
mihomo convert-ruleset domain mrs domains.mrs decoded.txt
```

Use a new temporary destination: `convert-ruleset` truncates an existing output before validating input contents, even if conversion fails. Inspect decoded contents and type before replacing a working file. For CIDRs substitute `ipcidr`. A `.mrs` extension does not establish its internal type. Classical mixed rules must remain text/YAML or be intentionally split.

The stable core exposes key generation under `mihomo generate`; inspect its usage before selecting key sizes/types. v1.19.34 adds `ss-password` with 128/256/512-bit choices; the correct size depends on the Shadowsocks cipher. Never publish generated private keys.

`mihomo age keygen` and supported `keygen-pq` create encryption identities; `age encrypt <recipient> <input> <output>` and `age decrypt <identity> <input> <output>` handle encrypted config/provider material. Provider `age-secret-key` and CLI `-age-secret-key` are separate scopes. Command-line secrets can appear in process listings/history. See [providers](providers-groups.md) and [stable age implementation](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/component/age/age.go).

Before updating a core or feed, back up only the necessary configuration/cache with secret-safe storage. Run the exact target version's config test, then verify actual client behavior. Do not automatically delete the user's working data directory to fix a stale mapping.
