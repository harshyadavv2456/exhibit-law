# Live-first official tax-law release sweep — 23 November 2026, 02:39 IST

**Checkpoint:** 2026-11-22T21:09:22Z  
**Previous successful discovery checkpoint:** 2026-11-22T20:06:45Z  
**Discovery window:** 20:06:45Z–21:09:22Z on 22-Nov-2026

## Executive result

- **New verified official tax-law publications in the discovery window:** 0.
- **New queue IDs:** 0.
- **New substantive tax judgment/order bodies:** 0.
- **New verified PDF binaries:** 0.
- **Actual LFS payload bytes added:** 0.
- **Collector attempts / document failures:** 0 / 0. The Actions jobs failed before any workflow step; zero attempts is not a successful ingestion run.
- **Historical catalogue families reconciled:** 0. Coverage remains incomplete.

A recent missed CBIC item was identified as a **secondary discovery lead only**: Circular No. 48/2026-Customs, dated 20-Nov-2026, concerning implementation of the Diamond Imprest Authorisation scheme. A secondary index links to the official CBIC Tax Information Portal URL, `https://taxinformation.cbic.gov.in/view-pdf/1003360/ENG/Circulars`, but direct opening of that official target timed out. Its date predates this discovery window. It was not added to the official queue, is not treated as independently verified, and no mirror media or text was archived. It remains a lead for a later direct official-source check.

## Official-source sweep

| Source | Result |
|---|---|
| [Income Tax Department — Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Page accessible. Latest dated statutory entries remain Notification 141/2026 (dated 04-Nov, listed 06-Nov) and Notification 139/2026 (dated 30-Oct, listed 03-Nov). The 27-Oct Seventh Amendment Rules item remains a proposal. No new dated instrument in this window. |
| [Income Tax Department — Notifications](https://www.incometaxindia.gov.in/en/notifications) | Notification 143/2026, S.O. 6240(E), dated 16-Nov, surfaced as official Department-hosted PDF text and is already queued. Rights and raw-binary validation remain pending. |
| [eGazette](https://egazette.gov.in/) | Direct open timed out. No new Gazette instrument verified. Prior Actions-side `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; TLS was not weakened. Gazette 278085 remains unclassified pending exact official document identity; 278058 and 278098 remain text-extraction-only media candidates. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Root returned 502; exact official Circular 48/2026-Customs target timed out. No runner-side probe occurred. |
| [CBIC](https://www.cbic.gov.in/) / [CBIC-GST](https://cbic-gst.gov.in/) | CBIC root timed out; tested legacy circular/notification paths were inaccessible. The tested legacy CBIC-GST central-tax path returned 404; this does not establish whole-host unavailability. |
| [GST Council — Press Releases](https://gstcouncil.gov.in/press-release) | Accessible; only the 57th GST Council recommendations dated 08-Oct-2026 are listed. They remain nonbinding pending operative instruments. |
| [Supreme Court — Latest Orders](https://www.sci.gov.in/latest-orders/) | Accessible. Tax/customs order listings are dated 20-Nov-2026 and uploaded 21-Nov; corresponding candidates are already queued. [Latest Judgements](https://www.sci.gov.in/latest-judgements/) reports no documents found. No newer substantive tax decision body identified. |
| [Delhi High Court — 23-Nov pronouncement schedule](https://delhihighcourt.nic.in/files/2026-11/announcements/j_23112026.pdf) | Official 11-page schedule parsed. It is a schedule, not a judgment body; no tax-law matter identified. |
| [ITAT — What's New](https://itat.gov.in/page/whatsnew) | Latest visible items are 21-Nov WebEx details and 20-Nov pronouncement/cause-list PDFs. No signed individual order body verified; lists were not classified as judgments. |
| [CESTAT](https://cestat.gov.in/) | Home page accessible; it reports last updated 14-Oct-2026. Daily/interim and final-order search pages require CAPTCHA. No bypass attempted. |
| [GSTAT](https://gstat.gov.in/announcements) | Announcements endpoint timed out. Prior official E-Journal observation still reports judgments through 31-Aug-2026. No new signed judgment body verified. |
| [DGTR SETU](https://setu.dgtr.gov.in/) | Official listing accessible; page reports last updated 20-Nov-2026 13:47 IST. No post-checkpoint release verified. |
| [MEA — Indian Treaties Database](https://www.mea.gov.in/treaty.htm) | No new DTAA, TIEA, tax treaty or protocol surfaced in targeted official-domain searches. |

Web-reader accessibility is not evidence of GitHub Actions runner connectivity. No runner-side DNS, TLS or HTTP probe was possible.

## Live repository state

Fetched from the live `main` tree at start of this check:

- Main commit: `079d4ca52bd738d0512a2e6bdfca11bd0c315f14`
- Tree SHA: `a32828060d2e8d60ecf67dd443bcbbd2ba8eece2`
- Tree entries: 4,473
- Queue: **1,037 records / 1,037 unique IDs**, blob `880b90f12d6b012efac0a3b7ab075131d27ee766`; 379 direct PDF URLs, 103 candidate-PDF URLs, 560 with no PDF URL.
- Manifest: **2,716 records / 2,714 unique IDs / 2 duplicate IDs**, 2,715 downloaded-status records and 1 pending identity-verification record; blob `5a430f0357cffd7fc773a3e4df1f08ffd103b866`.
- Manifest-declared bytes: **1,820,669,294**. This is a manifest claim, not a fresh rehash of all LFS payloads.
- PDF paths: 2,726; LFS pointer files: 2,459 (322,272 Git pointer-text bytes); ordinary Git PDF blobs: 267 (258,143,183 Git bytes). Pointer text size is not LFS payload size.

The two duplicate manifest IDs remain `tree-5a319ea84870e380` and `tree-62e34ef5e8c82fcd`. The single pending manifest identity remains the Titanium Dioxide Gazette 277401 candidate.

### Protected records

Notification 121/2026 and Notification 3/2026 were checked against the live manifest and pointer blobs. Their LFS pointer OIDs and declared sizes match their manifest SHA-256/byte-count fields:

- Notification 121/2026: SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278 bytes.
- Notification 3/2026: SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515 bytes.

Neither was requeued. The raw LFS payloads were not fetched and rehashed in this check.

## Actions and ingestion

- [Scheduled run #1004](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45038291084), attempt 4: failed before the first workflow step; job 137338726486; 0 steps; log retrieval returned `404 BlobNotFound`.
- [Manual run #1005](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45055914272), attempt 2: failed before the first workflow step; job 137312698748; 0 steps; log retrieval returned `404 BlobNotFound`.
- Exact infrastructure cause is not exposed. No runner allocation, source-host probe, collector attempt, document failure, PDF verification or LFS upload is evidenced.

The authoritative workflow remains configured for hourly execution at UTC minute 21 (`21 * * * *`) and retains `workflow_dispatch`. Its current order discovers eGazette and official portal releases before historical queue expansion and media ingestion. No workflow schedule was changed or disabled.

## Historical backfill priorities

No subject/year catalogue family was closed in this run. The highest-value gaps remain:

1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Original Income-tax Rules, 1962 — S.O. 969(E), 26-Mar-1962 — and complete amendment/corrigendum chain.
3. Finance Acts, Finance Bills and memoranda by year, especially 2009–2014.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 transition/version history.
5. CGST, IGST, UTGST and Compensation Acts; post-2017 CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty and protocol texts with effective/entry-into-force dates.
7. Substantive signed SC, HC, ITAT, CESTAT and GSTAT decisions.
8. Annual forms, instructions, schemas and validation rules.
9. Unmatched LFS pointers and legacy PDF paths without verified manifest identity.

## Integrity and safety

- Queue and manifest were read from live `main`; neither was modified.
- No PDF binary or LFS payload was added.
- No third-party mirror media was archived; the Circular 48 lead is explicitly separate from the official archive.
- TLS verification remained enabled. No alternate write route, CAPTCHA bypass or access-control bypass was used.
- Coverage remains incomplete.
