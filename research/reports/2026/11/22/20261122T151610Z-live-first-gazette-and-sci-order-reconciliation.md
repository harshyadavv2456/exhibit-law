# NeuroTrom AI Tax-Law Collector — live-first discovery checkpoint

**Checked:** 22 November 2026, 20:46 IST (2026-11-22T15:16:10Z)  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main at start:** `62d0a909a2097b948c50c34314f20fb3702c5404`  
**Git tree:** `913acad23bf8779d6f58eb9ab64d492eb08f98aa`

## Live official-release discovery

Two official eGazette records were identified that were not represented in the live queue:

1. **Gazette ID CG-DL-E-20112026-278098 — CBIC Notification No. 37/2026-Customs, S.O. 6337(E), dated 20-Nov-2026.** The official PDF text reader exposed the first-page identity and operative text. The notification concerns the Diamond Imprest Authorisation scheme and qualifying natural cut and polished diamonds; it states commencement on publication, 20-Nov-2026. Canonical official PDF URL observed: https://egazette.gov.in/WriteReadData/2026/278098.pdf. This is a text-extraction discovery only: no raw binary was downloaded, no `%PDF-` signature or final redirect was checked, and no byte count/SHA-256/LFS pointer exists. It is **not archived**.
   - Reproduction basis recorded for future ingestion: Copyright Act, 1957, section 52(1)(q)(i) permits reproduction/publication of matter published in an Official Gazette, except an Act of a Legislature. This is an executive CBIC notification, not an Act. The official IP India text is at https://ipindia.gov.in/acts/copyright-act-1957/section-52-2. The Gazette site’s own copyright notice remains noted; the statutory exception is not a claim that all Gazette content is public domain.
2. **Gazette ID CG-DL-E-20112026-278085 — Customs Wing CBIC index-only record, dated 20-Nov-2026.** The official Recent Uploads index describes a Chharchhum motorable-bridge notification under section 7 of the Customs Act, 1962. No direct official PDF, instrument number, first-page text, operative wording or effective date was verified. It remains **unclassified and unarchived**; the displayed index size is not treated as actual bytes.

No newer dated CBDT e-Filing item, general CBIC Tax Information Portal item, substantive GST Council release, or treaty protocol was verified in the targeted official-source checks. GST Council recommendations remain nonbinding until implemented.

## Supreme Court order-listing reconciliation

Eight tax/revenue-related entries on the official Supreme Court Latest Orders page were identified as metadata-only candidates. Their upload timestamps are 21-Nov-2026; the individual order dates are 17, 18 or 20-Nov-2026:

- Commissioner of Customs v. Subhash Iyyappan — Diary 58919/2026, order 20-Nov
- Principal Commissioner of Customs (Port) v. J.R.D. Industries — Diary 62513/2026, order 20-Nov
- Commissioner of Customs, Port Kolkata v. R.K. Impex and Co India — Diary 63242/2026, order 20-Nov
- Commissioner of Customs v. HMD Exim Pvt Ltd — Diary 65713/2026, order 20-Nov
- Jajodia Finance Ltd v. Principal Commissioner of Income Tax (Central)-2, Kolkata — Diary 59503/2026, order 18-Nov
- Om Siddhakala Associates v. Deputy Commissioner of Income Tax, CPC — Diary 59688/2026, order 18-Nov
- Mantola Co-operative Thrift and Credit Society Ltd v. Commissioner of Income Tax 21 — Diary 42815/2015, C.A. No. 666/2016, order 20-Nov
- Chief General Manager, BSNL v. Collector of Central Excise, Bhopal — Diary 39091/2026, order 17-Nov

The official listing confirms titles, diary numbers, dates and upload times. Individual viewer pages returned an HTML loading shell; no signed order body or direct PDF was resolved. These entries must not be treated as substantive tax precedents or assigned holdings from their titles alone. Court-specific reproduction restrictions remain to be checked before media collection.

## Repository state and write result

The live tree and current files were re-fetched before the write attempt. At run start:

- `research/download-queue.json`: blob `5182bb000bbb5fd08c61481227bd74959fdf5817`; **1,022** records (1,018 queued, 3 pending, 1 pending source resolution).
- `research/download-manifest.json`: blob `5a430f0357cffd7fc773a3e4df1f08ffd103b866`; **2,716** records, 2,714 unique IDs, 2 duplicate IDs; 2,715 marked downloaded and 1 pending identity verification; manifest-declared payload bytes **1,820,669,294**.
- Other live blob SHAs: source registry `e31f6e207f5636cdde82376f8b139c5f5766ab60`; coverage `15689391ad84e167c9943e6bc485019380880c5f`; backfill plan `70799b9abc59587262f5a8d998b43d22ef8e0f26`; latest `a174475066fb229066fdfbd3c601c8f32aadfb7e`; workflow `0739c35bcdef02cc511fc8e47218dba91e8b0df8`.
- The live Git tree has 4,465 entries, 2,726 PDF paths, 2,459 LFS pointer-text blobs and 267 ordinary Git PDF blobs. LFS pointer-text Git bytes are 322,272; ordinary Git PDF blob bytes are 258,143,183. These are repository blob sizes, not the full LFS payload total. The last full crosswalk reported 21 unmatched pointer paths; that count was not recomputed in this checkpoint. No full LFS payload rehash was performed.
- The two protected records remain unchanged: Notification 121/2026 is marked downloaded with SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278; Notification 3/2026 is marked downloaded with SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515. Their live LFS pointer OIDs and sizes match those manifest entries. Neither was requeued.

**Queue persistence did not succeed in this run.** The authenticated GitHub `update_file` call for the 4.5 MB queue returned an HTTP/2 transport error. A fresh read immediately afterward confirmed the main SHA and queue blob SHA were unchanged and none of the ten candidate IDs had been persisted. No alternate write route was used. The intended additions are the two Gazette candidates and the eight Supreme Court order-listing candidates above. No manifest write, PDF upload or LFS mutation was attempted.

## Actions and source blockers

The workflow file on main contains `workflow_dispatch` and an hourly cron of `21 * * * *` UTC; its discovery steps precede ingestion. The workflow enabled-state API was not directly verified.

The latest known recorded scheduled run (#999, attempt 5; https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44996193190) and push run (#1003, attempt 2; https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45033030141) both concluded failure before the first step. Their latest-attempt jobs returned zero steps; the authorized log endpoint returned 404 `BlobNotFound`. No runner was allocated, so **collector attempts: 0; collector failures: 0; verified PDFs: 0; actual LFS payload bytes added: 0**.

Web research reached the official eGazette PDF and index, the Supreme Court listing, and the IP India section 52 page. This is not a runner-side connectivity test. The previously observed GitHub Actions eGazette `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; TLS verification was not disabled and no cooldown-bypassing retry was made. Supreme Court viewer pages exposed no order body. No other runner hosts were tested in this checkpoint.

## Historical workstream

No historical candidates were added and no historical catalogue family was reconciled in this checkpoint. Coverage remains incomplete. Highest-value gaps remain:

- original as-enacted Income-tax Act, 1961 and its complete amendment/commencement chain;
- Income-tax Act, 2025 as-enacted text and section-wise commencement history;
- Finance Acts, Bills and memoranda by year, especially 2009–2014 and the original Finance Act 2010;
- original Income-tax Rules, 1962 promulgation (S.O. 969(E), 26-Mar-1962), later amendments/corrigenda, and the 2026 Rules;
- post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC circulars/orders;
- treaty/protocol versions and effective dates;
- signed, substantive SC/HC/ITAT/CESTAT/GSTAT decisions;
- annual forms, instructions, FAQs, schemas and validation rules;
- reconciliation of the 21 last-known unmatched LFS pointer paths.

**No completeness claim is made.** The next scheduled collector run should repeat live-state discovery first, persist candidates idempotently, then attempt verified ingestion only where source cooldowns and rights checks permit.


## Actions follow-up — 2026-11-22T15:24:39Z

A fresh authenticated repository Actions run-list query returned 1,198 total runs. The latest runs for `.github/workflows/ingest-official-pdfs.yml` remain #1003 (push, attempt 2), #1002, #1001 and #1000 (push), followed by #999 (scheduled, attempt 5). All four push jobs and the scheduled #999 job concluded failure; the job-steps endpoint returned **zero steps** for each inspected job. No runner-side source check or collector attempt occurred. No scheduled run for the 15:21Z cron slot was visible by 15:24:39Z; this is recorded as a missing/delayed run observation, **not** proof that the workflow is disabled. The workflow-state endpoint was not exposed by the connected reader, so the enabled-state flag remains unverified. The schedule remains present in the live workflow file.

Current main SHA before this follow-up: `f974b4448a1374c6ab5618ac0a1104676bec201e`; current tree SHA: `40b065d6890d39b182a701ad3dc84f99a9162b10`. The queue remains at 1,022 records and its last-updated timestamp remains 2026-11-21T09:34:44Z. The earlier queue-write HTTP/2 transport failure was not retried through an alternate route.


## Scheduled run #1004 follow-up — 2026-11-22T15:26:44Z

The hourly scheduled trigger did fire: run **#1004**, ID `45038291084`, was created at 15:26:05Z against main `f218de0b90a5d875cfbd904cf7bd8723b8af7f63` and concluded failure at 15:26:09Z. Its only job (`137256814329`) returned zero steps; the authorized log endpoint returned 404 `BlobNotFound`. No runner was allocated. This confirms the scheduled trigger is firing, but the collector still cannot start. The queue and manifest were re-fetched after the run and remain unchanged: queue 1,022 records (blob `5182bb000bbb5fd08c61481227bd74959fdf5817`); manifest 2,716 records / 1,820,669,294 declared bytes (blob `5a430f0357cffd7fc773a3e4df1f08ffd103b866`). No PDF, manifest or LFS change occurred.


## Runner-allocation evidence correction — 2026-11-22T15:28:02Z

The connected job wrapper did not expose a `runner_id` field, so runner allocation itself was not independently observed. For the six inspected collector workflow runs (#999 and #1000–#1004), the job-steps endpoint returned zero steps (or `steps: null` for #1004), and the authorized log endpoint returned 404 `BlobNotFound` for all six jobs. The precise finding is: **no job step or runner execution is evidenced; the underlying pre-step failure reason is not exposed by the available job/log responses.** Collector attempts remain 0; collector failures remain 0 because the collector never began.


## Alternate official-host search — 2026-11-22T15:29Z

Exact-identifier searches were run against official CBIC, CBIC-GST and Tax Information Portal domains for Notification No. 37/2026-Customs, S.O. 6337(E), Gazette ID CG-DL-E-20112026-278098 and the Diamond Imprest Authorisation subject. No alternate official binary URL for this same instrument surfaced. A Tax Information Portal result for Notification No. 42/2026-Customs (N.T.) is a different instrument and was not substituted. The eGazette PDF remains the only verified official media URL currently identified. The 278085 index-only candidate also has no resolved alternate official PDF. No third-party mirror was used for verification or archival. Since the scheduled job did not execute any steps, no runner-side alternate-host test was possible.
