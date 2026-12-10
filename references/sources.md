# Sources, scope and maintenance

## Baseline

- Research date: **2026-12-10**.
- Official stable core: **mihomo v1.19.34**, returned by GitHub's latest-release API during research; [release](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.34), [fixed complete example](https://github.com/MetaCubeX/mihomo/blob/v1.19.34/docs/config.yaml), [fixed source](https://github.com/MetaCubeX/mihomo/tree/v1.19.34).
- Official rolling configuration site: [wiki.metacubex.one/en/config](https://wiki.metacubex.one/en/config/).
- Documentation source snapshot: [Meta-Docs commit 0ec4dad4496d905b42db3794c49b2ce690a13a5b](https://github.com/MetaCubeX/Meta-Docs/tree/0ec4dad4496d905b42db3794c49b2ce690a13a5b). The [documentation map](documentation-map.md) covers 78 English configuration pages and one untranslated SUB-RULE fallback page.
- [API reference](https://wiki.metacubex.one/en/api/), [syntax](https://wiki.metacubex.one/en/handbook/syntax/), [official clients](https://wiki.metacubex.one/en/startup/client/client/).

The baseline is a reproducibility target, not a requirement to upgrade or downgrade a user's working GUI. Identify the installed embedded core and preserve its constraints. For newer/older builds, check the feature in that exact source and binary; do not assume rolling docs imply stable support.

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

## Refresh procedure

1. Record new stable tag and actual app/core targets; inspect release notes.
2. Compare relevant parser/types and fixed example for changed fields and defaults.
3. Re-enumerate official config pages, including untranslated fallback pages; update the documentation map and affected semantic guides.
4. Inspect real remote feed contents and internal MRS type, not just filenames.
5. Update examples and migrations together; preserve explicit Russia routing intent.
6. Run the bundled structural checks, validator regression cases, matching binary config tests and skill application scenarios.
7. Report untested protocol/server/platform behavior separately from config acceptance.

Validation details and commands live in [README](../README.md) and [cookbook](cookbook.md). Do not label every indexed option runtime-tested merely because the example templates pass.
