# Hourly live-first tax-law collector report — 30 November 2026, 21:10 IST

## New-release discovery

- **0 newly published statutory or administrative tax instruments dated 30-Nov-2026** were confirmed in this pass.
- The official Supreme Court of India [Latest Orders](https://www.sci.gov.in/latest-orders/) page was reachable and current through uploads at 20:08 IST. The newest visible 20:08 entries were not tax matters. A catch-up scan surfaced **12 recent tax/revenue order-listing candidates** with upload timestamps from 16:53 to 18:56 IST and displayed order dates of 27 or 30 November. These timestamps predate the previous automation check; they are late-discovered candidates, not publications newly uploaded since 19:46 IST.
- The candidates are: **Nik Cool v Assistant Commissioner CGST**, **Adani Wilmar v Commissioner of Customs**, **Commissioner of Customs v IBM India**, a distinct 30-Nov order-date listing for **Deputy Commissioner of State Tax v Avanti Feeds**, **Commissioner of Central GST v Lanxess India**, **Deputy Director of Income Tax v Vodafone Idea**, **Income Tax Officer v Amalgam Nutrients and Feeds**, **CIT v Tangi Facility Solutions**, **PCIT v Vallabh Pittie South West Industries**, **Prism Johnson v Commissioner CGST**, **Commissioner CGST v R.R. Thulasi Builders**, and **PCIT Mumbai v Samir N. Bhojwani**. One additional Jindal Steel and Power listing is retained only as a low-confidence public-revenue watch item; tax nexus is unverified.
- For seven candidates, the official `view-pdf` pages returned generic HTML/loading shells. No signed order body, direct PDF binary, first-page identity or holding was established. All remain metadata-only candidates. **None is classified as a substantive judgment or archived.**
- Existing candidates from the previous checkpoint (Happy Telecom, UK Grid Solutions, Sangri La International Hotel Management and Spherion Solutions) were not duplicated.

Official legislative-source checks:
- The Income Tax Department [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) index still surfaces through 06-Nov-2026; no 30-Nov CBDT item appeared.
- The CBIC [Tax Information Portal](https://taxinformation.cbic.gov.in/) currently shows latest notification updates dated 28-Oct-2026, including 09/2026-Central Tax (Rate) and 10/2026-Central Tax/Integrated Tax/UTGST (Rate); no later update appeared.
- The official ITAT [site](https://itat.gov.in/) shows 25-Nov and 30-Nov pronouncement-list entries and routine cause/constitution lists. No signed substantive tax order was independently verified.
- The prior partial eGazette scan found 30-Nov entries with displayed non-tax subjects. This run had no runner-side Gazette probe.

## Verified ingestion and LFS

- New verified PDF binaries: **0**
- New manifest records: **0**
- Actual LFS payload bytes added: **0**
- Runner-side download attempts: **unknown** — the collector job failed before any workflow step began, so it is not safe to report zero attempts or a count of per-item failures.
- No document was marked archived.

Current tree audit:
- **2,439** PDF paths exist under `documents/official/`.
- Their Git blob texts total **319,680 bytes**, with individual blob sizes from 129 to 133 bytes, consistent with Git LFS pointer files. This is pointer-text size, not underlying LFS payload size.
- Re-fetched the current pointer text for protected Notification 121/2026: LFS OID `sha256:068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, pointer-declared size **421,278 bytes**.
- Re-fetched the current pointer text for protected DGIT(Systems) Notification 3/2026: LFS OID `sha256:309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, pointer-declared size **929,515 bytes**.
- Both pointers remain unchanged and match the previously recorded manifest metadata. The large live manifest body was not readable in this run, and no fresh payload download, PDF-signature check or first-page re-parse occurred. Neither protected record was requeued.

## Live repository and workflow state

- Main at run start: `29d40f2f646c94cf744cceccc460127ecbcf21c8`
- Main tree: `890723611035a2ff321e247803352c28840ae85d`
- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes)
- Manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes)
- The full queue and manifest bodies again returned empty through the authorized connector. Last reconciled snapshots only—not fresh parses—remain **1,038 queue records**, **2,716 manifest records / 2,714 unique**, and **1,820,669,294 manifest-declared bytes**. Current queue size, manifest count and actual LFS payload totals therefore remain unverified.
- Collector [Actions run #1036](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46412438396) failed on attempt 1 and on authorized attempt 2 before any step began. The job had no runner assignment/steps; the log endpoint returned Azure `BlobNotFound` (404). The exact platform cause and any download attempts remain unknown.
- The workflow file still declares hourly cron `21 * * * *`, performs live discovery before queue processing, and keeps TLS verification enabled. No runner-side host was newly verified. The previously recorded eGazette certificate-verification failure remains unresolved; TLS was not bypassed.

## Historical coverage

- Subject/year catalogue families reconciled this run: **0**.
- No historical backfill batch ran because the runner did not start and the canonical queue could not be parsed.
- Highest-value gaps remain: Income-tax Act 1961 original text and amendment/commencement chain; Income-tax Rules 1962 and amendments; Income-tax Act 2025 / Rules 2026 transition; year-wise Finance Acts, Bills and memoranda; post-2017 GST/CBIC Acts, Rules, notifications, circulars and corrigenda; treaty/protocol versions and effective dates; annual forms, schemas and validation rules; signed SC/HC/ITAT/CESTAT/GSTAT tax decisions; and manifest-to-LFS payload reconciliation.
- Coverage remains incomplete. The source registry and backfill plan were not altered because no runner-side host results or catalogue-family reconciliation were available.

## Repository changes in this run

- Added a metadata-only Supreme Court order-discovery shard. It is explicitly not the canonical queue and does not claim deduplicated membership.
- Added this run report and refreshed the live-first/coverage checkpoint.
- No queue, manifest, LFS media or source-registry mutation was made.
