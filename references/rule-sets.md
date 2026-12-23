# Rule providers, MRS and geodata

A rule provider supplies conditions. Its name is used by `RULE-SET,name,policy` under `rules` or `sub-rules`. Unlike a [proxy provider](providers-groups.md), it does not supply exit nodes. The same domain provider can also be consumed by `dns.nameserver-policy` and `dns.fake-ip-filter` using `rule-set:name`; those uses do not set a route. Domain/classical sets can be used in a domain-only context, but only conditions that can match with the available DNS metadata are useful there. Prefer `domain` if those consumers need the same list. IP-only contexts require IP matching, not `domain`.

## Choose behavior and format from the payload

| `behavior` | Item examples | `format` |
| --- | --- | --- |
| `domain` | `api.example.org`, `+.example.org`, `*.svc.example.org` (not `DOMAIN-SUFFIX,example.org`) | `yaml`, `text`, `mrs` |
| `ipcidr` | `192.0.2.0/24`, `2001:db8::/32` (not `IP-CIDR,192.0.2.0/24`) | `yaml`, `text`, `mrs` |
| `classical` | `DOMAIN-SUFFIX,example.org`, `DST-PORT,8443`, `IP-CIDR,192.0.2.0/24,no-resolve`, `AND,((NETWORK,TCP),(DST-PORT,8443))` | `yaml`, `text` only |

A `.txt`/`.lst` extension says nothing about `behavior`. `format: yaml` is the format default; use a block `payload:` list with one item per line. `format: text` uses one item per line without YAML bullets or enclosing YAML quotes. A text line starting with `#` or `//` is a comment in the tagged core. Don't put policy names on provider lines. `classical` excludes `MATCH`, `RULE-SET` and `SUB-RULE`; the rolling content wiki omits the `MATCH` restriction. Invalid individual entries can be skipped with warnings; check rule count and representative matches after load, not only “download succeeded.”

In domain payloads, `example.org` matches exactly; `+.example.org` matches apex and any subdomain; `.example.org` matches subdomains only; `*.example.org` consumes one label, not arbitrary depth. Quote patterns beginning with `*` in YAML to prevent alias parsing. These are Clash-style wildcards, not the routing rule `DOMAIN-WILDCARD` regex-like glob. A keyword, regex, ASN, port or mixed logical condition does not become an MRS domain/CIDR entry simply by stripping its prefix.

### Provider fields

| Field | Role |
| --- | --- |
| Map key; `type` | Unique provider identity; `http`, `file` or `inline`. |
| `url`, `path` | For `http` provide the source URL and optionally a unique cache path; otherwise its URL MD5 is used under the data directory's `rules` folder. For `file` set the actual local path. Paths resolve under HomeDir (`-d`) by default; `SAFE_PATHS` can opt in additional roots using the OS path separator (`;` on Windows, `:` on Unix). Use distinct paths across feeds. |
| `interval` | HTTP refresh interval in seconds; separate from GEO updates in hours. Local `file` providers use filesystem watching, not interval polling: edits can apply immediately even with a long or zero interval. |
| `proxy`, `header`, `size-limit` | HTTP download policy name, custom request headers (string keys with lists of strings), byte limit (`0` means unlimited). Use HTTPS and preserve validation. Size limits must accommodate the real feed; a truncated text feed might parse only part of the list. |
| `payload` | For `inline`, a YAML sequence of conditions using the chosen `behavior`; omit `format`. The v1.19.35 implementation also initializes an HTTP/file provider's fallback strategy from `payload` until a source loads, even though the rolling field summary calls it inline-only. This is a fallback, not an overlay that remains after the download succeeds. |
| `path-in-bundle` | Path **inside** a local `BundleMRS.7z` under HomeDir. On startup the fetcher tries the cache first, then the bundle if configured and the cache did not load, then the vehicle. It is not a URL and does not download the archive for you. [MetaCubeX meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) publishes bundles. |

### Compiling and inspecting binary sets

Use the official CLI for the targeted core. It takes the input behavior and format followed by source and destination; `mrs` input exports text. Example filenames refer to your own local inputs:

```sh
mihomo convert-ruleset domain yaml domains.yaml domains.mrs
mihomo convert-ruleset domain mrs domains.mrs decoded-domains.txt
mihomo convert-ruleset ipcidr text networks.txt networks.mrs
mihomo convert-ruleset ipcidr mrs networks.mrs decoded-networks.txt
```

Convert into a new temporary output: the CLI truncates an existing destination before validating source contents. Inspect the result before replacing a working ruleset. Compare decoded semantics, not raw row order: compression can combine equivalent entries or merge prefixes. `classical` cannot be compiled to MRS. If a mixed list has simple exact/suffix domains or CIDR prefixes, split those into `domain`/`ipcidr` while retaining keyword/regex/port/etc. as YAML/text classical conditions. Only split combinations if the original logic survives: placing two sets on adjacent rules is OR-like, not an AND. A sing-box `.srs`, geodata `.dat`, MaxMind `.mmdb`, AdGuard URL list, or browser/proxy subscription is not an MRS file.

`mihomo -t` can accept an HTTP provider declared `format: mrs` with `behavior: classical` because it does not decode that remote payload during the configuration test. The pairing is still invalid when data is read. Check the pairing structurally and decode real MRS with the correct behavior; passing `-t` is not evidence that a provider can load.

## Public Russia-domain feed and cold-start behavior

[ITDog's Russia Inside](https://github.com/itdoginfo/allow-domains#russia-inside) includes selected restricted services and some sites that reject Russian source IPs. It is broader than a government blacklist and does not prove a block on a specific ISP. Its [native domain MRS](https://github.com/itdoginfo/allow-domains/releases/latest/download/russia_inside_domain.mrs) was downloaded and decoded with official v1.19.34; the snapshot yielded 1,183 text rows, including `+.4pda.to`. The [`inside-clashx.lst` variant](https://raw.githubusercontent.com/itdoginfo/allow-domains/main/Russia/inside-clashx.lst) is actual target-free `DOMAIN-SUFFIX,...` text and needs `classical`/`text` instead. For narrower routing, review category membership or use a maintained local list. Pin a reviewed release or keep a local snapshot when reproducibility matters.

Partial config: assumes an existing proxy-only `PROXY` group. `DIRECT` here is an explicit choice **for the download**, not for matched traffic. It assumes the origin and redirected asset hostname are reachable directly:

```yaml
rule-providers:
  ru-selected:
    type: http
    behavior: domain
    format: mrs
    url: https://github.com/itdoginfo/allow-domains/releases/latest/download/russia_inside_domain.mrs
    path: ./rules/ru-selected.mrs
    interval: 86400
    proxy: DIRECT

rules:
  - 'RULE-SET,ru-selected,PROXY'
  - 'MATCH,DIRECT'
```

Remote source access is a separate dependency. `proxy` selects the named downloader in the normal path. The HTTP helper uses a plain dial only if internal connection setup fails synchronously (for example, an uninitialized tunnel). Normal provider initialization sets up the inner tunnel first; a later proxy dial, TLS or HTTP failure is not itself a direct-retry trigger. This is not a fail-closed guarantee: also inspect group membership, empty fallback and bootstrap. Check the first uncached load, including the source's DNS, TLS and redirect destinations, and verify fetches go over the intended path. If direct access is unusable, seed a trusted local file/cache or choose an independently reachable, already-defined bootstrap node. Avoid depending on the just-downloaded rule list to reach its host or on the subscription that supplies the bootstrap node. Don't treat `MATCH,DIRECT` as private when an empty, failed or stale provider can miss a domain. Check `GET /providers/rules` on the authenticated controller and the load/refresh logs; keep a last-known-good local alternative if needed.

## Geodata is a separate family of inputs

| Router condition | Data dependency |
| --- | --- |
| `GEOSITE,category,...` (or `geosite:category` in domain consumers) | Category data in `geosite.dat`, configured with `geox-url.geosite`. |
| `GEOIP` / `SRC-GEOIP` | IP data selected by `geodata-mode`: `false` uses the MMDB/MetaDB path (`geox-url.mmdb`); `true` uses `geoip.dat` (`geox-url.geoip`). |
| `IP-ASN` / `SRC-IP-ASN` | ASN MMDB configured with `geox-url.asn`. |
| `RULE-SET` with MRS | This provider's `path`/`url`; changing `geox-url` does not replace it. |

`geodata-loader` supports `memconservative` (default) and `standard` for geodata loading. `geo-auto-update` defaults off; `geo-update-interval` defaults to 24 **hours**. References to absent geodata can require a network fetch as part of parsing or initialization, unlike a fully local provider setup. Stage matching files under HomeDir and check category availability for offline use. Avoid importing broad geographic datasets when the policy only needs a small domain list. A geolocation label neither identifies a blocked domain nor proves a destination can be dialed on the current access network.

Sources: [Official rule-provider fields](https://wiki.metacubex.one/en/config/rule-providers/), [content](https://wiki.metacubex.one/en/config/rule-providers/content/), [wildcards](https://wiki.metacubex.one/en/handbook/syntax/#domain-wildcards), [general GEO configuration](https://wiki.metacubex.one/en/config/general/), [tagged provider parser](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/rules/provider/parse.go), [payload/fallback implementation](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/rules/provider/provider.go), [classical parser](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/rules/provider/classical_strategy.go), [MRS converter](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/rules/provider/mrs_converter.go), [fetcher](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/component/resource/fetcher.go) and [HTTP helper](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/component/http/http.go).
