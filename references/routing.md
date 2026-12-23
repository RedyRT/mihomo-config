# Routing rules and sub-rules

In `mode: rule`, Mihomo evaluates `rules` from top to bottom. A normal entry is `'TYPE,value,policy'`; `MATCH` is `'MATCH,policy'`. A policy names a configured outbound or group, or a built-in such as `DIRECT` or `REJECT`. `PROXY` is a conventional **user-defined group name**, not a built-in. `RULE-SET` takes a provider **name**, not a URL or path. Names must resolve exactly. `mode: global` selects `GLOBAL`; `mode: direct` selects `DIRECT`. A listener with a fixed `proxy` can bypass the ordinary rules, and a listener selecting a `rule` uses that named sub-rule list.

First **usable** match wins. If the matching outbound reports no UDP support, the core may keep scanning for an eligible rule. A dial failure after selection is not the same thing and does not normally continue to the next rule. `PASS` explicitly continues policy matching; `PASS-RULE` can continue within a sub-rule. If nothing supplies an eligible target, the core falls back to `DIRECT`. Inspect the actual match and outbound chain rather than inferring them from the order alone. Proxy-only policies should account for UDP fall-through; `empty-fallback: REJECT` controls empty **membership**, not every route failure.

## Matchers (official v1.19.35)

| Type | Payload and matching behavior |
| --- | --- |
| `DOMAIN` | Exact hostname. `DOMAIN,api.example.org,PROXY` does not match `www.api.example.org`. |
| `DOMAIN-SUFFIX` | Apex plus its subdomains on a label boundary. Use `example.org`, not `*.example.org`. |
| `DOMAIN-KEYWORD` | Substring anywhere in the domain; can be much broader than a suffix. |
| `DOMAIN-WILDCARD` | `*` = zero or more characters, `?` = exactly one. This is not the [Clash domain-set wildcard syntax](rule-sets.md#choose-behavior-and-format-from-the-payload). |
| `DOMAIN-REGEX` | A domain regex. Anchor it if the whole host must match, e.g. `'^api[0-9]+\.example\.org$'` as a regex payload. |
| `GEOSITE` | A domain category from the loaded `geosite.dat`, not a country decision or a rule-provider reference. Verify the category exists in that build of the dataset. |
| `IP-CIDR`, `IP-CIDR6` | Target address in a prefix; `IP-CIDR6` is an alias, and both accept IPv4 or IPv6. |
| `IP-SUFFIX` | Match low-order address bits using address/bit-count notation, not a CIDR network prefix. |
| `IP-ASN` | Target IP's numeric ASN from the ASN data. A CDN ASN often includes unrelated destinations. |
| `GEOIP` | Target IP's dataset classification (commonly a country code), not a mobile ISP allowlist or a blocked-domain test. |
| `SRC-IP-CIDR`, `SRC-IP-SUFFIX`, `SRC-IP-ASN`, `SRC-GEOIP` | Corresponding matches on the client/source IP, not the proxy server IP. |
| `DST-PORT`, `SRC-PORT`, `IN-PORT` | Target port, client source port and local inbound listener port respectively. Use `/` between individual ports/ranges and `-` for a range, e.g. `80/443/8000-8100`. `/` avoids collisions with rule comma delimiters. |
| `IN-TYPE` | Match connection inbound type; `/` joins alternatives. `SOCKS` covers SOCKS4 and SOCKS5. Example: `IN-TYPE,SOCKS/HTTP,PROXY`. |
| `IN-USER` | Authenticated inbound username, not OS user or provider-account name. `/` joins alternatives. |
| `IN-NAME` | Inbound metadata name; useful for named listeners. |
| `REMATCH-NAME` | Match the label set by a `type: rematch` outbound's `target-rematch-name`. Put the consuming rule before the rule triggering the rematch to avoid cycles. A `target-sub-rule` can instead restart matching in a named list; if that list exists, give it an explicit catch-all when needed. This is distinct from a `SUB-RULE` branch that can return to its caller. |
| `PROCESS-NAME`, `PROCESS-PATH` | Process executable name or full path, respectively. On Android the name can be the package name. |
| `PROCESS-NAME-WILDCARD`, `PROCESS-PATH-WILDCARD` | Process name/path matched with the rule `*`/`?` wildcards. |
| `PROCESS-NAME-REGEX`, `PROCESS-PATH-REGEX` | Process name/path regex. Prefer single-quoted YAML rule strings for Windows paths and backslashes. |
| `UID` | Linux/Android numeric process UID, not `IN-USER`. Requires a nonzero discovered UID: `UID,0` does not match root; missing metadata does not establish root ownership. |
| `NETWORK` | TCP or UDP. This is a transport match; UDP port 443 is not proof of QUIC. |
| `DSCP` | DSCP tag; populated for UDP TProxy ingress. |
| `RULE-SET` | Applies a named [rule provider](rule-sets.md). It takes the target policy from the referring rule, not from downloaded lines. |
| `AND`, `OR`, `NOT` | Composite conditions. Only the outer rule has a target. |
| `SUB-RULE` | Guard condition and named `sub-rules` list to try. |
| `MATCH` | No condition. Put an explicit catch-all last. |

Process metadata depends on the platform, permissions and `find-process-mode` (`strict` searches when a rule needs it; `always` also gathers it proactively; `off` disables discovery). A proxy handling another machine's traffic generally cannot identify that machine's local process. Domain matchers need a hostname from the inbound protocol, a DNS mapping or successful sniffing. An IP-only connection, a missed DNS mapping or encrypted ClientHello can leave no usable domain; don't assume the rule is broken.

v1.19.35 lowercases the observed hostname before domain-rule matching; policy, group and provider names remain exact identifiers. This is not a claim that every earlier domain matcher was case-sensitive. On Linux, process lookup now continues when an unrelated `/proc` entry disappears or its metadata cannot be read; earlier versions could miss process rules under process churn. Permissions and capture location still matter.

### IP flags and lookup order

`no-resolve` on a destination-IP matcher prevents that matcher from initiating DNS lookup, not from using an IP already present or resolved by a preceding rule. `src` on a destination-IP matcher converts it to a source-IP test and avoids destination resolution. `RULE-SET,...,no-resolve` can suppress new lookups for the referenced set; `src` on `RULE-SET` swaps source/destination metadata for the whole evaluation, so use it with a deliberate IP set rather than a mixed classical set. These are not global DNS switches. Put narrowly scoped domain rules ahead of broad IP rules when domain intent should win and to avoid unnecessary lookups. A domain-based proxy rule below a matching GEOIP direct rule cannot recover that connection.

## Logic and sub-rules

Illustrative fragment; assumes a `PROXY` group exists and the example domains are replaced for live use:

```yaml
sub-rules:
  office:
    - 'DOMAIN-SUFFIX,internal.example.org,DIRECT'
    - 'AND,((DOMAIN-SUFFIX,service.example.org),(NETWORK,TCP)),PROXY'

rules:
  - 'SUB-RULE,(SRC-IP-CIDR,192.168.10.0/24),office'
  - 'OR,((DOMAIN,help.example.org),(DOMAIN-SUFFIX,docs.example.org)),PROXY'
  - 'NOT,((NETWORK,UDP)),PROXY'
  - 'MATCH,DIRECT'
```

`AND`/`OR` take a parenthesized list of individually parenthesized conditions, evaluated left to right with short-circuiting; `NOT` requires exactly one condition in that same syntax. Nest logic, e.g. `AND,((NETWORK,TCP),(NOT,((DST-PORT,25)))),PROXY`. `SUB-RULE` takes one parenthesized guard (which can itself be `AND`/`OR`/`NOT`). A false guard, or an entered branch that finds no policy, leaves the caller free to try the next rule. A `MATCH` inside a branch makes its policy explicit; don't add one if the caller should decide unmatched branch traffic. Named lists can branch to other lists but cannot be cyclic. `MATCH` and `SUB-RULE` are not valid logic operands. In an IP operand put flags on that operand, e.g. `(IP-CIDR,192.0.2.0/24,no-resolve)`; logical outer rules do not accept trailing parameters. These are comma-delimited rule strings, not CSV with a second layer of quoting.

A nested `SUB-RULE` whose guard fails or whose child finds no policy allows later siblings to run. Once a branch returns a policy, UDP eligibility is checked by the outer routing loop: if that policy reports no UDP support, matching resumes at the next outer rule, **not** at a later rule inside the branch. Put any required scoped rejection guard in the outer list before its catch-all. A dial failure after selection is not this fall-through mechanism.

`PASS-RULE` is built in and continues within the current sub-rule list, including when a group selects it. It is not a top-level continuation target; use `PASS` there. Groups also differ: `load-balance` can advertise UDP support even when its chosen member lacks it, causing packet setup to fail after selection rather than resuming rules. See [group boundaries](providers-groups.md).

## Diagnose one unexpected decision

1. Check the effective merged profile, current controller mode, ingress, listener overrides and active group selection. YAML defaults can diverge from GUI state or a persisted selection.
2. In connection metadata and logs, look at destination hostname/IP, transport, selected rule and entire proxy chain. Check TCP and UDP separately. Confirm referenced rule providers loaded and have nonzero relevant entries, then check for higher-priority exceptions.
3. If fields are missing, distinguish app capture, local DNS mapping, sniffing and unsupported UDP before changing the rules. Compare a known match with a known nonmatch. For Russia-specific policy and network tests, see [Russia/DPI](russia-dpi.md).

Sources: [Official rules](https://wiki.metacubex.one/en/config/rules/), [sub-rules](https://wiki.metacubex.one/en/config/sub-rule/), [rematch](https://wiki.metacubex.one/en/config/proxies/rematch/), [tagged rule parser](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/rules/parser.go), [rule string parsing](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/rules/common/base.go), [logic implementation](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/rules/logic/logic.go), [runtime selection](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/tunnel/tunnel.go).
