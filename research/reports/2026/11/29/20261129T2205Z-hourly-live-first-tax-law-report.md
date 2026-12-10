# Hourly live-first tax-law collector report — 30 November 2026, 03:35 IST / 29 November 2026, 22:05 UTC

## Live repository state

- Fetched current main files before the metadata write. Queue blob SHA: b9a1c4519618373d9d3a99e660603f16ebf1cdde; manifest blob SHA: 5a430f0357cffd7fc773a3e4df1f08ffd103b866. Both large JSON bodies again returned empty through the authorized GitHub connector, so full queue/manifest membership could not be parsed.
- Last reconciled snapshot carried forward (not fresh): queue **1,038 records**; manifest **2,716 records / 2,714 unique / 2 duplicates**, 2,715 downloaded-status, 33 with explicit media_verification.status=verified; declared bytes **1,820,669,294** (deduplicated snapshot 1,820,170,606). These are manifest claims, not actual current LFS payload totals.
- Added metadata-only discovery shard: [2026-11-29T2205Z](../download-queue-addenda/2026-11-29T2205Z-sci-tax-judgment-and-customs-source-leads.json), commit **4b2609d5ad64647de5531752cb1a7ac40e09843b**. Re-fetched the file from main and confirmed blob SHA **9cf01fc7127a38d8a13d269232378a1b4f09695b**.
- Canonical queue and manifest were not modified; no LFS object was uploaded.

## New-release discovery

- **One newly verified official substantive tax judgment candidate:** *CGST and Central Excise Commissioner, Indore v. Indore Treasure Market City Pvt. Ltd.*, decided/uploaded **28-Nov-2026**, Civil Appeal No. 14942/2026 (arising from SLP (C) No. 576/2025; Diary No. 55662/2024). The Supreme Court's official latest-judgments listing identifies the case and upload date; its official view-pdf page is keyed to the diary number and order date: https://www.sci.gov.in/view-pdf/?diary_no=556622024&from=latest_judgements_order&order_date=2026-11-28&type=j. Indexed judgment text gives neutral citation **2026 INSC 1292**; the official binary PDF has not been downloaded or validated.
- Subject: Central Excise Act, 1944 sections 11B, 11BB and 35; Finance Act, 1994 section 69; interest on CENVAT credit refund. The judgment allows the Revenue's appeal and denies interest where the refund was made within three months of the refund application. This summary is discovery metadata, not an archived judgment.
- Two recent Customs notification leads were found in nonofficial trackers: **97/2026-Customs (N.T.) dated 26-Nov-2026** (tariff values; reported effective 27-Nov) and **98/2026-Customs (N.T.) dated 27-Nov-2026** (common adjudicating authority). Exact official CBIC/eGazette listing/PDF URLs were not located in this pass. They are recorded as source leads only—not verified official candidates and not archived.
- Notification 08/2026-Central Tax (Gazette 278173, effective 1-Dec-2026) and the corrigendum to Notification 05/2026-Central Tax (Gazette 278172) were already surfaced in the 29-Nov checkpoint; they were not double-counted. Official Gazette PDF text for 278173 confirms the amendment to CGST Rule 20 and commencement on 1-Dec-2026: https://egazette.gov.in/WriteReadData/2026/278173.pdf.

## Media and workflow evidence

- Newly verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- Newly confirmed manifest records: **0**.
- Collector download/identity attempts in this pass: **0**; therefore no attempt-failure count is available for this pass.
- Last specific Actions evidence in the repository report remains run [#1032](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46253025381), attempt 3, failed before runner steps; authorized log retrieval had returned Azure BlobNotFound (404). The Actions connector in this run did not expose a workflow-run listing/dispatch action, so the latest run since that evidence could not be independently confirmed. Do not treat #1032 as proven latest.
- Workflow source re-read: .github/workflows/ingest-official-pdfs.yml schedules hourly at minute 21 UTC, discovers official releases before ingestion, and keeps TLS verification enabled. Its schedule remains present in the live workflow file.

## Source reachability and blockers

- Supreme Court official latest-judgments listing and official view-pdf page: web index/open succeeded; direct binary fetch and runner probe not performed.
- Official eGazette PDF text for Gazette 278173 and Gazette 278266: indexed/opened successfully; this does not prove runner connectivity or raw binary validation.
- CBIC official direct source for Customs notifications 97/2026 and 98/2026: exact source URL unresolved; retain as secondary leads pending official corroboration.
- GitHub Actions runner-side host probes: **none** this pass. Historical eGazette TLS certificate-verification failure remains unresolved; TLS was not weakened.
- Reproduction permission: not applicable to the Supreme Court official judgment and CBIC official Gazette materials; DGTR item 278266 remains under the prior permission hold.

## Historical backfill

Catalogue families reconciled this run: **0**; historical PDFs verified / actual LFS bytes: **0 / 0**. Highest-value gaps remain original Income-tax Act 1961 and Rules 1962 with amendment/commencement chain; annual Finance Acts/Bills/memoranda; Income-tax Act 2025 / Rules 2026 transition, forms and validation versions; post-2017 GST Acts/CBIC instruments; treaties/protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and full manifest-to-LFS reconciliation. No coverage-completion claim.


## Metadata integrity correction

The initial metadata shard commit contained a malformed JSON property in one source-lead record. It was corrected in commit **84a5eac3a8103ee974e9ac1d5181002953497291**. The corrected shard was parsed with JSON.parse and contains 1 official judgment candidate plus 2 explicitly unverified source leads. Final shard blob SHA: **c91b30ccee57fdee25bf737704f3f41fa4e4beee**. No media or canonical queue changes were made.
