# NeuroTrom AI Tax-Law Collector — live-first queue persistence and source reconciliation

**Checked:** 22 November 2026, 22:20 IST (2026-11-22T16:50:09Z)  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main SHA at start:** `866a6bc62dbf85c81efdabdfdf94ad795a237982`  
**Queue persistence commit:** `5e1017dd1d01af030071450bbf6e4b66647ae30c`  
**Queue blob after write:** `55bbfe9a57a72e90191f09f8208aa02da95f9ea4`

## Executive delta

- **New official publications after the previous check at 2026-11-22T15:16:10Z:** 0 newly dated releases verified.
- **Previously discovered but unpersisted candidates now added:** 15 (2 eGazette records, 12 explicit tax/revenue Supreme Court order listings, and 1 Supreme Court scope-review lead).
- **Queue:** 1,022 → **1,037 records**, 1,037 unique IDs, 0 duplicate IDs, 0 blank IDs. Serialized UTF-8 size recorded in the queue integrity audit: **3,975,939 bytes**.
- **New verified PDF binaries:** 0. **Actual LFS payload bytes added:** 0. No PDF was downloaded, no LFS object was created, and the manifest was not modified.
- **Live manifest:** 2,716 records; 2,714 unique IDs; 2 duplicate IDs; 2,715 marked downloaded; 1 pending identity verification; **1,820,669,294 manifest-declared bytes**. These are manifest claims, not a fresh archive-wide payload rehash.
- The queue update succeeded through the normal authenticated GitHub Contents API after re-fetching live main, queue and manifest state. No alternate write route was used.

## Newly persisted Gazette candidates

1. **CBIC Notification No. 37/2026-Customs, S.O. 6337(E), Gazette ID CG-DL-E-20112026-278098, dated 20-Nov-2026.** The official eGazette PDF text extraction identifies the instrument, its section 25(1) Customs Act basis, the Diamond Imprest Authorisation subject and commencement on publication (20-Nov-2026). Canonical URL: https://egazette.gov.in/WriteReadData/2026/278098.pdf. The raw PDF binary, final redirect, `%PDF-` signature, binary first page, byte count and SHA-256 remain unverified; it is **not archived**. The item-specific Copyright Act, 1957, section 52(1)(q)(i) exception was checked against the official IP India text: https://ipindia.gov.in/acts/copyright-act-1957/section-52-2. That provision covers matter published in an Official Gazette except an Act of a Legislature; this executive notification is not an Act. The eGazette About Us page timed out in this check, and its copyright notice remains recorded. This is not a blanket public-domain claim.
2. **Gazette ID CG-DL-E-20112026-278085, dated 20-Nov-2026.** The official index describes a CBIC Customs Wing / Chharchhum motorable-bridge notification under section 7 of the Customs Act. No exact instrument number, operative text, effective date or direct PDF URL was resolved. It remains unclassified and unarchived; no PDF URL was invented.

## Supreme Court listing candidates persisted

The official Latest Orders index is https://www.sci.gov.in/latest-orders/. Twelve entries explicitly identify tax, customs or excise parties; the official index provides the case title, diary number, order date and upload timestamp, but the individual viewer pages exposed HTML/loading shells rather than signed order bodies or direct PDF binaries. All remain metadata-only:

| Case | Diary / case number | Order date |
|---|---|---|
| Commissioner of Customs v. Subhash Iyyappan | 58919/2026 | 20-Nov-2026 |
| Principal Commissioner of Customs (Port) v. J.R.D. Industries | 62513/2026 | 20-Nov-2026 |
| Commissioner of Customs, Port Kolkata v. R.K. Impex and Co India | 63242/2026 | 20-Nov-2026 |
| Commissioner of Customs v. HMD Exim Pvt Ltd | 65713/2026 | 20-Nov-2026 |
| Jajodia Finance Ltd v. Principal Commissioner of Income Tax (Central)-2, Kolkata | 59503/2026 | 18-Nov-2026 |
| Om Siddhakala Associates v. Deputy Commissioner of Income Tax, CPC | 59688/2026 | 18-Nov-2026 |
| Mantola Co-operative Thrift and Credit Society Ltd v. Commissioner of Income Tax 21 | 42815/2015; C.A. 666/2016 | 20-Nov-2026 |
| Chief General Manager, BSNL v. Collector of Central Excise, Bhopal | 39091/2026 | 17-Nov-2026 |
| Principal Commissioner of Income Tax 25 v. Sunil Babulal Doshi | 62229/2026 | 20-Nov-2026 |
| Principal Commissioner of Income Tax 3 v. Spice Island Apparel Ltd | 32159/2026 | 20-Nov-2026 |
| Rakesh Dhamir v. Commissioner of Customs (Export) | 60217/2026 | 20-Nov-2026 |
| Dr Smitas Herbal Laboratories v. Commissioner of Central Excise | 25788/2022; C.A. 7937/2022 | 20-Nov-2026 |

The 20-Nov-2026 Dr Smitas listing is a distinct order-date candidate from the already queued 16-Nov-2026 record with the same diary number. The official listing shows the 12 entries were uploaded on 21-Nov-2026. No holding, legal proposition or substantive classification is inferred from the titles.

**Scope-review only:** Appropriate Authority v. Sasmita Investments Ltd (C.A. 14706/2025; Diary 59348/2025; order date 19-Nov-2026) was also persisted as a scope-review lead, not as a classified tax order. The official order body must establish the tax-law nexus before classification.

## Other official catalogues checked

- **Income Tax e-Filing:** latest dated statutory item surfaced remains Notification 141/2026 (dated 04-Nov, posted 06-Nov); no later item was verified.
- **CBIC Tax Information Portal:** latest indexed dated item surfaced remains 28-Oct-2026; no later notification/circular was verified.
- **GST Council:** 57th-meeting recommendations dated 08-Oct-2026 remain the latest identified substantive Council material; recommendations are nonbinding until implemented.
- **ITAT:** 20-Nov pronouncement/notice-board listings surfaced, but no individual signed tax-order body was verified. Lists were not treated as judgments.
- **MEA:** no new official DTAA/TIEA/MoU protocol surfaced.
- **India Code:** the official text extraction for Income-tax Act 43 of 1961 identifies the Act date as 13-Sep-1961 and general commencement as 01-Apr-1962. The accessible text is consolidated/annotated, not the original as-enacted text. Separate original-text and consolidated-text candidates already exist in the queue; no duplicate historical candidate was added and no binary was verified.

## Live repository state and protected records

At the pre-write re-fetch, the live main ref was `866a6bc62dbf85c81efdabdfdf94ad795a237982`. Relevant blob SHAs:

| Path | SHA |
|---|---|
| `research/download-queue.json` before write | `5182bb000bbb5fd08c61481227bd74959fdf5817` |
| `research/download-queue.json` after write | `55bbfe9a57a72e90191f09f8208aa02da95f9ea4` |
| `research/download-manifest.json` | `5a430f0357cffd7fc773a3e4df1f08ffd103b866` |
| `research/source-registry.json` | `e31f6e207f5636cdde82376f8b139c5f5766ab60` |
| `research/COVERAGE.md` | `42cb3afcefa3d1a0b43dc4060371383ff74ef7a4` |
| `research/backfill-plan.md` | `70799b9abc59587262f5a8d998b43d22ef8e0f26` |
| `research/LATEST.md` before this report update | `bcd80788c85c518e652ca97e75bb8af11fbdcecc` |
| `.github/workflows/ingest-official-pdfs.yml` | `0739c35bcdef02cc511fc8e47218dba91e8b0df8` |

Two protected manifest records were rechecked and **not requeued**:
- Notification 121/2026: status `downloaded`, 421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; live LFS pointer OID and size match.
- DGIT(Systems) Notification 3 of 2026: status `downloaded`, 929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; live LFS pointer OID and size match.

The pointer checks above do not rehash the underlying LFS payloads. No archive-wide LFS verification was performed. Git LFS pointer-text size is not the payload size.

## Actions and runner blocker

Scheduled run [#1004](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45038291084) was re-run once (attempt 2). It again concluded failure before any job step. Job `137277590197` returned `steps: null` / an empty steps list; authorized log retrieval returned 404 `BlobNotFound`. The available job response does not expose the underlying pre-step failure cause or a runner ID. Therefore no runner execution is evidenced; **collector attempts: 0; collector failures: 0**.

The live workflow still contains the hourly cron `21 * * * *` UTC and discovery-before-ingestion ordering. The scheduled trigger for run #1004 did fire at 15:26:05Z. No later scheduled run was visible in the run-list response by 16:50Z; this is not evidence that the workflow is disabled. The workflow enabled-state endpoint was not independently available. No workflow or recurring-task disable/pause/cancel action was taken.

Web research observations are not runner tests. The prior GitHub Actions eGazette `SSL: CERTIFICATE_VERIFY_FAILED` blocker remains untested in this run because no job step ran. TLS verification was not weakened and no cooldown was bypassed.

## Historical coverage status

No historical catalogue family was reconciled in this run. The existing India Code Act 1961 candidates were re-confirmed but not duplicated. Coverage remains incomplete. Highest-value gaps remain:

- original as-enacted Income-tax Act, 1961 and full amendment/commencement chain;
- original Income-tax Rules, 1962 promulgation (S.O. 969(E), 26-Mar-1962) and subsequent amendments/corrigenda;
- year-wise Finance Acts, Bills and memoranda, especially 2009–2014;
- Income-tax Act, 2025 as-enacted text and section-wise commencement, plus Income-tax Rules, 2026;
- post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC circulars/orders;
- treaty/protocol versions and effective dates;
- signed substantive SC/HC/ITAT/CESTAT/GSTAT decisions;
- annual forms, instructions, FAQs, schemas and validation rules;
- reconciliation of the last-known unmatched LFS pointer paths, unmanifested Finance Act 2025 media, pending Titanium Dioxide Gazette identity and unindexed archived documents.

No subject/year family is complete. No completeness claim is made.
