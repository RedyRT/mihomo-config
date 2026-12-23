# Sources, scope and maintenance

## Baseline

- Research date: **2026-12-23**.
- Official stable core: **mihomo v1.19.35**, released December 12 and returned by GitHub's latest-release API during research; [release](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.35), [fixed complete example](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/docs/config.yaml), [fixed source](https://github.com/MetaCubeX/mihomo/tree/v1.19.35), [changes since v1.19.34](https://github.com/MetaCubeX/mihomo/compare/v1.19.34...v1.19.35).
- Official rolling configuration site: [wiki.metacubex.one/en/config](https://wiki.metacubex.one/en/config/).
- Documentation source snapshot: [Meta-Docs commit ae1be0ea31418552f79529cd54d3f7333b3cf7bf](https://github.com/MetaCubeX/Meta-Docs/tree/ae1be0ea31418552f79529cd54d3f7333b3cf7bf). The [documentation map](documentation-map.md) covers 78 English configuration pages and one untranslated SUB-RULE fallback page.
- Targeted Russia IP/SNI evidence refresh: **2026-12-11**; [evidence and archive verification](russia-sni-evidence.md). GitHub's [latest-release API](https://api.github.com/repos/MetaCubeX/mihomo/releases/latest) still returned **v1.19.34** on this date. That dated regional evidence remains separate from the December 23 core/wiki compatibility review; no new access-network measurements are claimed.
- [API reference](https://wiki.metacubex.one/en/api/), [syntax](https://wiki.metacubex.one/en/handbook/syntax/), [official clients](https://wiki.metacubex.one/en/startup/client/client/).

The baseline is a reproducibility target, not a requirement to upgrade or downgrade a user's working GUI. Identify the installed embedded core and preserve its constraints. For newer/older builds, check the feature in that exact source and binary; do not assume rolling docs imply stable support.

### Changes from v1.19.34

- `dns.fake-ip-disable-mapping`: optional fake-IP-mode control of real-address DNS mappings; default false. See [DNS](dns-routing.md).
- XHTTP HTTP/2 `max-receive-buffer-per-stream`, GOST relay WebSocket and Snell v6 optional outbound `userkey`. See [transports](transports-tls.md) and [protocols](protocols.md).
- Hysteria2 URI percent-decoding/IPv6 hopping and TUIC ECH dial wiring fixes. See [conversion](node-conversion.md).
- Linux process-rule lookup survives unrelated `/proc` entries disappearing; domain names are normalized to lowercase before routing. XHTTP connection reuse/clock handling, DIRECT UDP self-loop detection, TUN IPv6 and ECH/WSS outer-ALPN handling also changed. These are upgrade considerations, not proof of network success.
- Invalid `tun.dns-mode` now warns and returns to legacy behavior at TUN creation. Do not rely on `-t` to catch it.
- The wiki snapshot retains 79 configuration pages; its transport page adds the HTTP/2 window option. Tagged source establishes new fields that rolling pages have not yet described.

The Windows compatible v1.19.35 release ZIP used for offline checks has SHA-256 `ef7dd4dfd66a3c0f89325b6a69a946ca0962f5419c2e35df70d64647cde5dc6a` (archive hash, not the extracted executable). Checks are limited to structural validation, isolated `-t`, MRS decoding and assistant scenarios, not live protocol/TUN sessions.

## Source precedence

1. Exact target core's parser/types/implementation and runtime observations.
2. Matching release notes and pinned complete config example.
3. Current official wiki, with version/build caveats.
4. Community recipes, used as leads and independently checked.

Unknown YAML keys may be ignored. A parser accepting a file does not prove an optional key takes effect. When source and prose disagree, identify the disagreement rather than silently combining them. Known differences are recorded in [migration](migration.md), [protocols](protocols.md), [transports](transports-tls.md) and [listeners](listeners.md).

## User-supplied prior work

- Local `singbox-config`: structural model for a compact entrypoint, focused DNS/network/rule/node references, templates and verification. Its sing-box fields, 1.14.4 target, DNS persistence mechanisms and unsupported-XHTTP assumptions are **not** mihomo facts.
- [TYBLHQY/mihomo-skill](https://github.com/TYBLHQY/mihomo-skill) (MIT): research leads for stable version migration, provider typing, DNS roles, safe-path handling and operations. No CN routing, AliDNS/DNSPod defaults, `geolocation-!cn`, or CN fallback preset is adopted.
- [Case211/skill-remnawave-xray](https://github.com/Case211/skill-remnawave-xray) (AGPL-3.0): only its mihomo-specific material was considered as research leads. No Remnawave panel expansion, Xray server deployment, Caddy/selfsteal, subscription response template, source code or prose is incorporated. Technical explanations here are independently written against official mihomo references.

The wiki's source repository did not expose a clear redistribution license in the retrieved root. This skill therefore provides independently authored summaries, literal configuration field names and original examples, plus upstream links; it does **not** bundle a full copied wiki or third-party skill. No license for third-party material is reassigned by this package.

## Region-specific sources

[ItDog allow-domains](https://github.com/itdoginfo/allow-domains) supplies a public curated Russia-inside domain selection. [Native domain MRS](https://github.com/itdoginfo/allow-domains/releases/latest/download/russia_inside_domain.mrs) was fetched and decoded as a domain MRS with the stable core during research. The list includes accessibility and service choices, including some reverse geo-blocking; it is not an authoritative or exhaustive government block registry. Entries change independently of this skill. See [rule sets](rule-sets.md) for precise formats, trust and refresh considerations.

No ISP-specific success, censorship bypass guarantee, endpoint uptime, or universal DNS reachability is inferred from documentation. Mobile allowlists, dropped endpoint IPs, TLS/transport interference and UDP restrictions are separate failure classes.

[SecurityLab 585294](https://www.securitylab.ru/news/585294.php) is a secondary account of [Red Atlas's December 6/8 measurements](https://habr.com/ru/companies/redatlas/articles/1117596/). Its [published archive](https://redline.ac/media/habr/sni0812/sni0812_data.zip) was checked offline, including SNI matrices, probe success criteria, sampled hoster rates, subnet aggregates and persistence cohorts. The [evidence note](russia-sni-evidence.md) records the hash, denominators, limitations and the distinction between an arbitrary TLS reply and a working VPN. These are author's measurements, not independently reproduced access-network observations.

For regional incidents, preserve source dates and distinguish primary records from commentary. A convenient sample of datacenter or disputed residential addresses does not establish a nationwide prevalence, a statistically valid lower bound, a responsible operator, or a permanent SNI/provider allowlist. Attach observations to the actual path and verify any proposed remedy separately.

### Archived November architecture advice

The [November 8 archive of mureevms's November 7 VPN article](https://web.archive.org/web/20261108060346/https://habr.com/ru/articles/1103460/) was reviewed on **2026-12-13**. It is an anecdotal four-server case report, not independent evidence that applications caused address blocking or that particular transports, concurrency thresholds or topologies guarantee survival. Adopt the useful threat-model questions and failure-state checks in [Russia architecture guidance](russia-dpi.md#architectural-safeguards-from-the-november-case-report) and [local proxy access](network-modes.md#local-applications-can-bypass-capture-exclusions-through-a-proxy-port), without copying server-side Xray configuration or changing the default selective policy. This targeted review does not change the pinned core/wiki baseline.

## Refresh procedure

1. Record new stable tag and actual app/core targets; inspect release notes.
2. Compare relevant parser/types and fixed example for changed fields and defaults.
3. Re-enumerate official config pages, including untranslated fallback pages; update the documentation map and affected semantic guides.
4. Inspect real remote feed contents and internal MRS type, not just filenames.
5. Update examples and migrations together; preserve explicit Russia routing intent.
6. Run the bundled structural checks, validator regression cases, matching binary config tests and skill application scenarios.
7. Report untested protocol/server/platform behavior separately from config acceptance.

Validation details and commands live in [README](../README.md) and [cookbook](cookbook.md). Do not label every indexed option runtime-tested merely because the example templates pass.
