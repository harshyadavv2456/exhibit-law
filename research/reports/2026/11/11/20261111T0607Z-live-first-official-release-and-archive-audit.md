# Live-first official-release and archive audit — 11 November 2026, 06:07 UTC

## Window and result

- Discovery window: **2026-11-11T05:06:48Z–2026-11-11T06:07:30Z**.
- Live `main` at start: `6ac35eb8620f05abc601dd8e9cd161d2c133189e`; tree SHA: `a5f3f70a3a5cc6b78ad3a76c716b5a1403b411ef`.
- New binding tax instruments: **0**; new official guidance/form candidates: **0**; new substantive tax judgment/order bodies: **0**; new queue IDs: **0**.
- Historical candidates added: **0**; new alternate official historical PDF URLs resolved: **0**.
- New verified PDFs: **0**; actual LFS payload bytes uploaded: **0**. No PDF binary was downloaded or added in this pass.
- No third-party mirror was used, no TLS verification was disabled, and no eGazette/legacy Income Tax cooldown was bypassed.

## Official new-release discovery

- **Income Tax e-Filing:** the official Latest News listing still shows 06-Nov Notification 141/2026, 03-Nov Notification 139/2026, and the 27-Oct Seventh Amendment Rules proposal. Notification 141/2026 is dated 04-Nov and states effect from 01-Apr-2026; Notification 139/2026 is dated 30-Oct. Both notified instruments are already represented. The 27-Oct item remains a proposal, not enacted Rules. [Official listing](https://www.incometax.gov.in/iec/foportal/latest-news).
- **CBIC:** the latest visible indexed batch remains the 28-Oct-2026 rate-notification group. The direct Tax Information Portal open failed in the web reader; this is not a runner-side reachability result. The relevant items are already queued. [Official portal](https://taxinformation.cbic.gov.in/).
- **GST Council:** the press-release catalogue still lists the 57th Meeting recommendations dated 08-Oct-2026 as its latest substantive release. Recommendations are nonbinding until implemented by operative instruments. [Official catalogue](https://gstcouncil.gov.in/press-release).
- **ITAT:** 10-Nov uploads remain pronouncement/cause lists and administrative notices, not individual signed tax orders. The direct notice-board open returned 502. [Official notice board](https://itat.gov.in/judicial/notice_board).
- **Supreme Court:** the Latest Orders page shows 05-Nov orders uploaded on 10-Nov; no tax-relevant decision body was identified among the visible latest entries. [Official Latest Orders](https://www.sci.gov.in/latest-orders/).
- **eGazette:** not retried because existing per-item cooldowns and prior strict-TLS certificate failures remain active. The previous 05:06Z check had no verified tax identity among the visible 10-Nov generic rows. [Official Gazette](https://egazette.gov.in/).
- **DGTR/SETU:** the 09–10 Nov procedural/investigation items remain already queued and permission-required. No new dated item was verified in this window.
- **Treaties:** no new dated tax treaty/protocol was identified. The MEA Indian Treaties Database is searchable, but its page reports last update 10-Mar-2025 and its reproduction policy remains a rights/permission blocker. [MEA treaty database](https://www.mea.gov.in/treaty.htm).

## Live queue and manifest

- Queue blob SHA: `9790671870e654e9e7a24aafa3cca0cb7669721e`; updated **2026-11-11T05:17:43Z**.
- Queue: **890 records / 890 unique IDs / 0 duplicates**; **340** direct PDF URLs; **62** candidate/alternate URL records; **497** without a direct or candidate URL. Recent-release priority: **145**; historical-backfill tags: **655**.
- Manifest blob SHA: `0fac04c5d4320d8c74fa35cf62527c32856f4922`; updated **2026-11-11T05:18:10Z**.
- Manifest: **2708 records**, **2697 PDF paths**, **2696 PDF paths with downloaded status**, **1 pending PDF path**; **1,816,515,074 declared bytes overall**, **1,811,249,274 declared PDF-path bytes**, and **1,810,427,406 declared bytes across downloaded-status PDF paths**.
- Structured `media_verification.status=verified`: **33 records / 36,369,157 recorded actual bytes**. These are manifest claims backed by the recorded structured audits, not a fresh full-payload rehash.
- The manifest's 05:18:10Z `last_run_summary` records **0 attempts, 0 new files, 0 bytes downloaded/archived, 0 downloader failures, 766 permission skips, and 15 per-item cooldown skips**. This is a manifest summary, **not** a successful GitHub Actions execution result.

## Current tree / LFS crosswalk

- Tree: **4312 entries**; **2718 PDF paths**.
- LFS pointer-text files: **2451 / 321,223 pointer-text bytes**.
- Manifest-tracked LFS pointers: **2430**, declaring **1,553,106,091 payload bytes**.
- Ordinary Git PDFs: **267 / 258,143,183 bytes**.
- All manifest PDF paths exist in the live tree (**0 missing**); **21 pointer paths** remain unmanifested. Pointer-text size is not payload size. No full LFS payload rehash was performed.

## Protected notifications

- **Notification 121/2026:** current manifest status downloaded; structured audit records `%PDF-`, first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)”, **421,278 bytes**, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The live LFS pointer OID and size match.
- **DGIT(Systems) Notification 3 of 2026:** current manifest status downloaded; structured audit records `%PDF-`, first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98”, **929,515 bytes**, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The live LFS pointer OID and size match.
- Neither notification was requeued or freshly downloaded.

## Actions / runner status

- Workflow file SHA: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`; its scheduled trigger remains `21 * * * *` UTC and it retains `workflow_dispatch`.
- Latest observed ingestion run is [#921](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42960174878), a manual dispatch that failed before runner allocation. Job **130324581763** has **zero steps**; log retrieval returns **404 `BlobNotFound`**. No collector code or runner-side source probes executed; the exact platform startup cause is not exposed.
- Latest scheduled event visible in the recent Actions listing remains [#919](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42937790514), created 01:16:52Z and failed before visible steps. The later #920 push and #921 manual runs also failed before visible steps. No later scheduled event appeared in the 50 most recent runs at this check time.
- Web/listing responses are not runner reachability. **No official host was tested from a runner in this pass.**

## Highest-value historical gaps

1. Original as-enacted Income-tax Act, 1961 Gazette text and its amendment history; the queued India Code text is consolidated/amended, not the original enactment.
2. Original Income-tax Act, 2025 Gazette media and commencement/version history; the 2025 Gazette records remain pending strict-TLS provenance because the earlier report documented TLS verification disabled, and no exact alternate official binary has been found.
3. Enacted Finance Act 2010 (Act 14 of 2010) full text and Finance Acts 2009–2014 year-series.
4. Complete Income-tax Rules 1962/2026 texts, amending notifications and corrigenda.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC notification/circular/order series.
6. DTAA/TIEA/treaty protocols, subject to MEA reproduction permission.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT tax decisions; GSTAT strict-TLS catalogue failures and CESTAT CAPTCHA remain blockers.
8. Annual forms, instructions, schema and validation-rule history.
9. Full LFS payload rehash and reconciliation of **21** unmanifested pointer paths.

**Coverage remains incomplete.** No subject/year catalogue family is marked complete. No historical candidate or alternate URL was added in this pass.

## Live identifiers

- Main SHA: `6ac35eb8620f05abc601dd8e9cd161d2c133189e`
- Queue SHA: `9790671870e654e9e7a24aafa3cca0cb7669721e`
- Manifest SHA: `0fac04c5d4320d8c74fa35cf62527c32856f4922`
- Source registry SHA at read: `9964f70b2fd50e6a5fa3f0f2344edd6b386d7dbb`
- LATEST SHA at read: `98f50dca63b45eeaf697edf50a391c341f20257e`
- COVERAGE SHA at read: `c8af374aca3f69b2960264d826129efa78af21e8`
- Backfill plan SHA at read: `9d52144bb957af45049485b1f85aa3fde157a1ef`
