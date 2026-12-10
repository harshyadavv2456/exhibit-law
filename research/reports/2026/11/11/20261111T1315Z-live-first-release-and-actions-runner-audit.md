# Live-first release discovery and Actions runner audit — 11 November 2026, 13:15 UTC

## Executive delta

- Discovery window: **12:36–13:15 UTC**. New binding tax instruments: **0**. New substantive tax judgment/order bodies: **0**. Independently verifiable new official guidance versions: **0**. New queue IDs: **0**. New verified PDFs: **0**. Actual new LFS payload bytes: **0**.
- One newly visible CESTAT procedural item was identified: a Service Tax weekly dispatch report covering 09–13 November, uploaded 11-Nov. It is a dispatch/listing document, not a substantive adjudicatory order, and was not queued as tax-law media.
- No repository media or metadata was changed by this run. Notifications 121/2026 and DGIT(Systems) Notification 3 of 2026 were not requeued.
- Coverage remains incomplete.

## Live repository state at check start

- Main commit: `89bbf956b137585e27e2d0632660f640b80c0bca`; tree: `c8bca95b05cfbfb62b020909a28f1447d827637c`; 4,322 entries, not truncated.
- Live blob SHAs:
  - `research/download-queue.json`: `cb00f32d64c42027ee2d121ae9bc30b48baed5fe` (3,992,659 bytes)
  - `research/download-manifest.json`: `adf350176bdc2ac02d48887046e56580573b84aa` (5,257,815 bytes)
  - `research/source-registry.json`: `a56fc7a59ade7882047879b9fad28bd40e9d45e5` (3,481,918 bytes)
  - `research/LATEST.md`: `fb30ddbf39552bb6230035b13b9746a8f46065a0` (6,251 bytes)
- The connector returned empty file bodies for the multi-megabyte queue and manifest; their live blob SHAs were confirmed from the current recursive tree. The last full parse remains the 12:05Z checkpoint, and the subsequent compare through this main SHA shows no queue or manifest changes. Counts below are therefore carried forward, not newly reparsed.
- Queue: **893 records / 893 unique IDs / 0 duplicates**; 343 direct PDF URLs; 58 candidate URL records (53 candidate-only); 497 records without direct or candidate PDF URLs.
- Manifest: **2,708 records** (2,707 downloaded-status; 1 pending identity); 2,697 PDF paths; **1,816,515,074 declared bytes** overall and **1,811,249,274 declared bytes** across PDF paths. Structured media-verification records: 33 / 36,369,157 recorded actual bytes.
- Latest full tree/LFS crosswalk: 2,718 PDF paths; 2,451 LFS pointer-text files / 321,223 pointer-text bytes; 2,430 manifest-tracked pointers / 1,553,106,091 declared payload bytes; 267 ordinary-Git PDFs / 258,143,183 bytes; 21 unmanifested LFS pointer paths. All manifest PDF paths existed in that crosswalk. No full LFS payload rehash was performed.
- These are manifest declarations, structured verification records and pointer-text metadata—not a fresh verification of every remote LFS payload.

## Official release discovery

| Official source | Current observation | Triage |
|---|---|---|
| [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Latest dated statutory item remains Notification 141/2026 (notification date 04-Nov; portal entry 06-Nov; effective 01-Apr-2026). Next is Notification 139/2026 (30-Oct; portal entry 03-Nov). The 27-Oct Seventh Amendment Rules item is a proposal. | All represented; no new instrument. Proposal remains separate from enacted law. |
| [Income Tax legal-heir help page](https://www.incometax.gov.in/iec/foportal/hi/help/all-topics/e-filing-services/register-legal-heir) and linked manual | Current pages are operational HTML guidance. The page's displayed review-date field is dynamic/ambiguous; PDF icons resolve to SVG assets and the manual destination is HTML. | No verifiable new version or PDF candidate; not queued. |
| [CBIC-GST](https://cbic-gst.gov.in/) | Visible What's New items remain HSNS Notification 03/2026, Advisory 09/2026, Notifications 02/2026 and 01/2026, and HSNS Act 35/2025. | No new 11-Nov instrument. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Direct notification-index open timed out. | No new primary PDF verified; do not infer source content from timeout. |
| [GST Council press releases](https://www.gstcouncil.gov.in/press-release) | Latest substantive release remains the 57th Meeting recommendations dated 08-Oct-2026. | Already represented; recommendations remain nonbinding until implemented by competent instruments. |
| [eGazette](https://egazette.gov.in/) | Current web open timed out. Prior strict-TLS issuer failure remains documented. | No new Gazette candidate verified. No TLS bypass used in this run. |
| [Supreme Court judgments/orders](https://www.sci.gov.in/) | Latest visible judgments remain dated 06-Nov; latest visible orders are dated 05-Nov and uploaded 10-Nov. Court holiday period is 09–14 Nov. | No new substantive tax judgment/order body surfaced. |
| [ITAT What's New](https://itat.gov.in/page/whatsnew) | 10-Nov uploads include a pronouncement list for 11-Nov and cause/constitution lists. | Lists are not individual signed orders; no new decision body verified. |
| [CESTAT notices/circulars](https://cestat.gov.in/noticestatus) | Service Tax weekly dispatch report (09–13 Nov) uploaded 11-Nov. Order No. 155 of 2026 is listed as uploaded 09-Nov in the administrative notice/order register. | Dispatch report and administrative register item are not verified substantive case-law bodies; neither was queued as a new judgment. |
| India Code / MEA treaty sources / sampled High Court pages | Targeted searches surfaced no new dated tax Act, treaty/protocol or substantive tax judgment body in this window. Allahabad High Court court-view pages showed no court session/information unavailable. | Negative finding is limited to the inspected indexes; not an exhaustive court/year census. |

## Actions / ingestion status

- [Workflow run #923](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43013133226), run ID `43013133226`, workflow `.github/workflows/ingest-official-pdfs.yml`.
- Two authorized job retries were made in this run. Attempts 3 and 4 both failed before any visible step. Attempt 4 job ID: `130545771128`; job step list is empty and log retrieval returned HTTP 404 `BlobNotFound`.
- No runner was allocated; the collector did not execute. Runner-side source reachability was not tested. Collector attempts/failures: **0 / 0**. New verified PDFs: **0**. Actual LFS bytes added: **0**.
- The failure is a pre-step Actions/platform allocation problem; its exact cause is not exposed by GitHub's job metadata. It is not evidence that the source hosts failed on a runner.
- The workflow YAML still declares hourly cron `21 * * * *` UTC. No workflow or repository settings were changed.

## Provenance and integrity holds

- The 12:36Z predecessor report records that its eGazette binary re-fetch used `curl -k`. That transport did not verify TLS. Matching PDF signatures, hashes and LFS pointer sizes do **not** repair source-transport provenance. Finance Act 2025, Notification 16/2025-Central Tax and the original Income-tax Act 2025 remain provenance-held pending strict-TLS retrieval or an exact alternate official binary. This run did not repeat that method.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded with structured media-verification records and matching pointer OIDs/sizes. Neither was requeued.
- LFS pointer sizes are not actual payload transfer counts; the full remote payload set was not re-downloaded or rehashed.

## Highest-value historical gaps

1. Original as-enacted Income-tax Act, 1961 text and complete amendment/commencement history; India Code consolidated text is not a substitute for the original Gazette.
2. Income-tax Act, 2025 as-enacted text, strict-TLS provenance, commencement notifications and version history.
3. Finance Acts, Bills and explanatory memoranda year by year, especially 2009–2014 and the complete Finance Act 2010.
4. Complete Income-tax Rules 1962 and 2026, amendments, corrigenda and annual forms/instructions/FAQs/schemas/validation rules.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU texts and protocols, plus a substantive searchable SC/HC/ITAT/CESTAT/GSTAT corpus.
7. Reconcile the 21 unmanifested LFS pointer paths and perform a lawful full payload integrity audit.

**Coverage is incomplete.** No subject/year catalogue family is marked complete. Queue, manifest and source-registry blobs were left unchanged because no new item passed the evidence threshold for queue insertion and no new PDF binary was verified.
