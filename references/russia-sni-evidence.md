# Russia IP/SNI measurements: December 2026 evidence

Reviewed **2026-12-11**. This note distinguishes published measurements, an offline check of the author's archive, and operational recommendations. It does not report new measurements from Russian access networks. Use the [conditional recovery strategy](russia-dpi.md#conditional-recovery-strategy) rather than treating observed names or providers as a bypass list.

## Sources and reproducibility

- Secondary report: [SecurityLab, December 9, 2026](https://www.securitylab.ru/news/585294.php).
- Primary report: [redlinedeveloper / Red Atlas, December 8, 2026](https://habr.com/ru/companies/redatlas/articles/1117596/), covering December 6 and 8 measurements.
- [Author's data and scripts](https://redline.ac/media/habr/sni0812/sni0812_data.zip): 1,748,115 bytes when retrieved; SHA-256 `2a2050b4b3ba021292c5c77ec52f4b86b717c6306811ab3d6c0e25d474047576`.

The archive was read as data. Its network probes were not executed. Counts below were recomputed from its CSV/JSONL files; all 28 daytime hoster rows and both persistence cohorts were also reproduced from the per-probe JSONL and sample lists. The hash identifies this download, not the authenticity of the underlying measurements. The archive's classifications and hoster attribution have not been independently established from packet captures or a fresh network experiment.

## What the archive supports

| Claim | Recomputed evidence | Interpretation limit |
|---|---|---|
| Initial scan covered about 6.3 million addresses | `raw/fp_hosters.csv` and `raw/fp_nets.csv`: 158 hoster labels, 60,497 /24 entries, 6,072,549 Europe-responsive plus 219,187 nonresponsive addresses = 6,291,736 | The initial scan is available here as aggregate tables, not a fresh independent census. |
| About 1.6% were classified as IP-blocked | 96,559 / 6,072,549 = 1.59%, conditional on the Europe-responsive population | Author's reachability classification, not the proportion of all Russian users or all VPN servers blocked. |
| Blocking was mostly partial within /24s | Among 57,386 /24s with at least five responsive addresses, 21,995 contain an `ipblock` address; only 17 have every responsive address classified `ipblock` | Entire-subnet figures refer to tested responsive addresses, not all 256 possible addresses. |
| More than 90% of classified blocked addresses have relatively few blocked neighbors | 87,387 / 96,439 = 90.61% within the eligible /24 population have an `ipblock/alive` share below 25%; 669 blocked addresses lie in the 17 fully classified-blocked /24s | Using all 96,559 classified-blocked addresses gives 90.50%, not 90.61%. Keep the denominator. This supports a point-selective pattern, not proof of a particular enforcement system. |
| Initial SNI contrast depends on the destination hoster | Six addresses per hoster, two Russian sources, 12 probes per hoster/name cell. `www.google.com`, `www.microsoft.com`, `www.apple.com`, `www.amazon.com`, `github.com`, and `vk.com` give 0/12 reply outcomes on sampled Hetzner, DigitalOcean, OVH and Vultr addresses, while `example.com` and no SNI give 12/12. Those listed popular names also give 12/12 on sampled Contabo and Selectel addresses. | This is not a classification of every address in those providers or ordinary visits to those websites. Preserve exact names: apex and `www` are different inputs. |
| Wider matrix split 65 SNI variants into 38/24/3 | Eight addresses, four Hetzner and four DigitalOcean, two Russian sources: 1,040 probes, 16 per SNI variant. 38 variants have zero `P`, 24 have 16/16 `P`, and three have 8/16 `P`. | `twitter.com` and `bbc.com` each include one reset and 15 timeouts, so not every failed probe was a timeout. |
| Mixed names differ by hoster | `ya.ru`, `icloud.com`, and `yahoo.com` have responses on the sampled DigitalOcean addresses and none on sampled Hetzner addresses | Not a stable provider recommendation or a universal allowlist. |
| European control did not reproduce the silence | `sni_eu.jsonl` + `sniwide_eu.jsonl`: 1,275 `P`, 13 `C`, zero `S` out of 1,288 target probes, excluding SSH canaries | Supports path-dependent behavior. Does not locate the filter, identify its operator, or demonstrate authenticated TLS/VPN success. |
| Some initially unreachable addresses became responsive | Eligible formerly `ipblock` cohort: 2,819; 1,731 `noTCP` (61.4%), 830 `ok` (29.4%), 247 `silent` (8.8%), 11 `mixed` (0.4%). Another 194 were excluded as not Europe-responsive. | `ok` means a probe got a reply, not that a complete VPN or application session works. Two snapshots do not establish an IP's lifetime or an unblock schedule. |
| Some formerly open addresses became unreachable | Eligible formerly open cohort: 3,768; 55 `noTCP` (1.46%). Another 102 were excluded as not Europe-responsive. | Same sampling and probe limitations. |
| Datacenter and home classifications often agreed | `atlas_home_vs_dc.txt`: 119 both open + 89 both blocked = 208/227 (91.6%); 15 blocked only at home, four blocked only in the datacenter | This is an author's aggregate for a disputed-address sample, not a representative household survey. It does not establish a rigorous nationwide lower bound. |

### Daytime hoster percentages

`chart_rank.py` combines **SSH and no-SNI TLS** samples: `k = ssh_noTCP + nosni_noTCP`, `n = ssh_n + nosni_n`. Its comment mentions TLS-with-SNI, but its executable expression uses `nosni`; retain the actual denominator. The samples contain distinct IPs per row, assigned to ports 22 or 443. Do not present this as a dedicated port-443 VPN-success ranking.

| Hoster | `noTCP` / eligible samples | Rounded share |
|---|---:|---:|
| Hetzner | 4 / 485 | 0.8% |
| DigitalOcean | 3 / 493 | 0.6% |
| OVH | 5 / 471 | 1.1% |
| Vultr | 1 / 478 | 0.2% |
| Contabo | 1 / 477 | 0.2% |
| 4VPS | 54 / 446 | 12.1% |
| Xorek | 56 / 465 | 12.0% |
| Servhost | 53 / 464 | 11.4% |
| Veesp | 47 / 465 | 10.1% |
| Gcore | 44 / 454 | 9.7% |

These are dated, vantage-dependent samples. They do not justify banning an ASN, buying an allegedly immune provider, rotating addresses on a timer, or promising that a fresh IP will work. Initial high-concurrency results and daytime samples are different measurements; do not merge their percentages.

## What the probes actually measure

Read `scripts/snimatrix.py` before interpreting its labels:

- It opens TCP port 443 with a five-second connection deadline, writes a raw ClientHello constructed with a 517-byte target size, then waits up to six seconds for `read(5)`.
- `P` means **any nonempty reply**. It could be a TLS alert or part of a handshake; the script does not authenticate a certificate, finish TLS, log in to a proxy, or fetch a website.
- `S` is a post-connect read timeout; `C` is EOF, `R` a reset, and `N` failure to open TCP. Connection exceptions are collapsed, so `N` alone does not prove a packet capture showed unanswered SYNs or deliberate IP blocking.
- The ClientHello construction is held constant while SNI varies, but random/session/key-share bytes and padding also vary. It is not literally a byte-identical packet with only the SNI bytes changed, and it is not a real browser or Reality handshake.
- The initial matrix uses 48 addresses across eight hoster labels and 16 SNI variants per source (768 probes); the wider matrix uses eight addresses and 65 variants (520 per source). The script uses three workers, a one-second per-worker pause, randomized job order and SSH canaries every 40 target probes.
- The two Russian sources' SSH canaries return `P` in 38/38 initial and 26/26 wider checks. This controls for broad source failure, not every TLS-specific or destination-specific artifact.

The author reports that all four repeat-measurement locations use LandVPS (AS216334); the initial scan also included Selectel. Two Russian locations with the same provider do not separate access-provider filtering from datacenter filtering and do not represent every residential or mobile network.

## Findings versus hypotheses

**Supported within the supplied records:** a strong SNI-associated difference on particular destination/source paths, despite successful TCP connection establishment. Direct IP reachability and post-ClientHello reachability are different measurements. Some name pairs differ: `telegram.org` versus `t.me`, `x.com` versus `twitter.com`, and bare versus `www` forms of Nvidia and Samsung. These are historical observations, not recommended disguise names.

**Consistent with the observations, but not established:** destination-IP/hoster-sensitive SNI filtering. The experiment does not identify a filtering appliance, operator, national deployment scope, exact matching rule, or whether the rule was intended to detect VPNs. A paired external control strengthens a path-interference explanation but cannot by itself attribute it to a particular middlebox.

The second Russian point completed only about a quarter of the broad repeat list. In `analyze_t2.py`, classifications use the available records: a `noTCP` row does not necessarily mean both Russian points tested that address. The paired SNI matrices are separate runs with their own per-cell counts.

**Not tested:** a working mihomo/Reality session, authenticated TLS success for every `P`, a safe replacement SNI, ECH effectiveness, QUIC or XHTTP resistance, a universal browser-fingerprint fix, or guaranteed mobile-allowlist bypass. Popular-SNI failure is not proof that ordinary access to Google or those other services is blocked through the same mechanism.

The author discarded `raw/run1_conc300_invalid` and describes prolonged-load artifacts even at concurrency 40: idle retests recovered, and some SSH silence also affected the European vantage points. Do not use those silence percentages as DPI rates. The proposed threshold of more than three parallel TLS connections and browser-fingerprint effects were not established by this study; an SSH concurrency sweep does not test a TLS-specific threshold.

## How to apply this evidence

1. Keep the date, destination IP/port, address family, exact SNI, source network and measurement stage attached to any claim.
2. Reproduce only small, authorized checks on the user's own or explicitly permitted endpoints, with an independent control path. Do not execute the archived mass scanners or copy their third-party target IPs into a test plan.
3. Require a completed, authenticated proxy session and a representative application request before calling an alternative usable. An SNI probe, healthy TCP port, group delay result, or `mihomo -t` is insufficient.
4. Use the [recovery decision table](russia-dpi.md#conditional-recovery-strategy) to choose between fixing a profile, a server-supported identity/transport change, a separately reachable entry, and correcting DNS/capture. Keep the agreed selective/direct policy and TLS authentication intact.
5. Recheck on the actual operator and after a material route/profile change. No name or provider is permanently classified by this snapshot.
