# Live-first tax-law sweep — 14 November 2026, 18:16:28 UTC

## Executive delta

Discovery window: **2026-11-14T17:09:25Z to 2026-11-14T18:16:28Z UTC**. The official-source checks produced **0 new in-scope publications, 0 new queue IDs, 0 new verified PDFs and 0 actual LFS payload bytes uploaded**. No new source item was promoted from an index title to an instrument classification.

The three 13-Nov Ministry of Finance eGazette leads — Gazette IDs **CG-DL-E-13112026-277892, 277893 and 277899** — remain in the live queue as metadata-only candidates. Their official listing rows are present, but direct official PDF media, first-page identity and effective-date verification remain unresolved. They were not requeued or reclassified. The 14-Nov weekly Gazette issue **CG-DL-W-14112026-277904** is a Part I Section 1 recruitment-rules issue, not a tax-law release.

No signed substantive tax judgment/order body was verified in the checked Supreme Court or ITAT surfaces. ITAT's 13-Nov uploads are pronouncement lists, cause lists and administrative notices, not individual signed decisions.

## Official source checks

| Official host / catalogue | Result in this pass |
|---|---|
| [Income Tax e-Filing — Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Responded. Latest dated statutory items remain Notification 141/2026 (04-Nov; listed 06-Nov; effective 01-Apr-2026) and Notification 139/2026 (30-Oct; listed 03-Nov). The 27-Oct Seventh Amendment Rules item remains a proposal. |
| [CBIC-GST](https://cbic-gst.gov.in/) | Responded. Existing HSNS notifications/advisories only; no new in-scope GST instrument verified. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Search surface shows 10/2026-Central Tax (Rate), dated 28-Oct-2026. Direct page retrieval timed out in web access; no runner test. |
| [GST Council press releases](https://www.gstcouncil.gov.in/press-release) | Responded. Latest substantive release remains recommendations of the 57th GST Council meeting, 08-Oct-2026; recommendations are nonbinding until implemented by operative instruments. |
| [eGazette](https://egazette.gov.in/) | Official index visible through search. Direct PDF retrieval was unavailable in web access; prior Actions runner certificate-verification failure remains unresolved. The three 13-Nov Ministry of Finance candidates remain queued metadata-only. |
| [DGTR](https://dgtr.gov.in/en) | Responded. Latest visible initiation is dated 09-Nov-2026; no new tax instrument verified. |
| [Supreme Court — Latest Orders](https://www.sci.gov.in/latest-orders/) | Responded. Latest listed order is RITA TIKKU v. State of Haryana, dated 05-Nov and uploaded 12-Nov; not a tax matter. |
| [ITAT Notice Board](https://itat.gov.in/judicial/notice_board) and [What's New](https://itat.gov.in/page/whatsnew) | Responded. 13-Nov uploads are pronouncement/cause lists and administrative notices; no signed individual tax decision body verified. |
| [GSTAT](https://www.gstat.gov.in/) | Direct homepage timed out in web access. Prior portal refresh recorded four TLS handshake failures; no bypass and no runner probe this pass. |
| [India Code — Income-tax Act, 1961](https://www.indiacode.nic.in/handle/123456789/2435) | Search surface confirms Act 43/1961, enacted 13-Sep-1961 and enforced 01-Apr-1962. The linked PDF is a consolidated/annotated text, not the original as-enacted Gazette text; exact amendment cutoff remains unresolved. |
| www.incometaxindia.gov.in | Manual HTTP 403 cooldown remains active until **2026-11-15 04:20:21 UTC** after 11 prior failures. Cooldown respected; no retry. |
| CESTAT / MEA | Prior observations remain: CESTAT final-order search CAPTCHA-gated; MEA treaty database HTTP 403. Neither was bypassed. |

**Runner versus web distinction:** web accessibility above is not evidence of runner accessibility. The latest Actions job allocated no runner, so **no official host was tested from the runner in this pass**. The known eGazette certificate failure and GSTAT handshake failures remain prior runner observations, not fresh probes.

## Live repository state at start

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main SHA: `5fa83f874c48458be50de1845ab73b0a18154d39`.
- Recursive tree SHA: `aa7b23d3f627e7efe09a71f397a62b8a75020347`; **4381 entries**, not truncated.
- Queue: **934 records / 934 unique IDs**; 360 direct PDF URLs, 79 candidate URLs (74 candidate-only), 500 with no direct/candidate URL.
- Manifest: **2714 records / 2712 unique IDs** (2 duplicate IDs); 2713 downloaded-status and 1 pending-identity records; 2703 PDF paths and 11 non-PDF/schema records.
- Manifest-declared bytes: **1,819,848,171** (1,819,026,303 downloaded-status; 821,868 pending). These are manifest declarations, not a fresh byte-for-byte LFS rehash.
- Stored manifest run summary at 2026-11-14T17:22:47Z: 0 attempts, 0 new files, 0 bytes downloaded, 0 bytes archived, 0 collector failures, 816 permission skips and 9 item retry-cooldown skips.

## PDF / LFS crosswalk

- Git tree PDF paths: **2724**.
- LFS pointer text files: **2457** (322,010 bytes of pointer text).
- Manifest-matched LFS pointers: **2436**, declaring **1,556,439,188 payload bytes**.
- Ordinary Git PDF blobs: **267**, totaling **258,143,183 bytes**.
- Unmatched pointer paths: **21**. One official-looking Finance Act 2025 alias path, `documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf`, has an LFS pointer whose OID and size match the manifest's canonical Finance Act 2025 record (1,280,178 bytes; SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`). It is a duplicate path alias, not a second unverified document. The other 20 unmatched pointer paths are sample/fixture paths.
- All 2703 manifest PDF paths exist in the current tree. A full LFS payload rehash was **not** performed.

### Protected notifications

- `income-tax-notification-121-2026-fifth-amendment-rules`: status `downloaded`, 421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, media verification `verified` (recorded 2026-11-01T23:17:11Z).
- `dgit-systems-notification-3-2026-form-98-registration`: status `downloaded`, 929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, media verification `verified` (recorded 2026-11-01T23:17:11Z).

Both remain downloaded and their live LFS pointer OIDs/sizes match the manifest. Neither was requeued. This pass did not rematerialize their LFS payloads.

## Actions / ingestion status

[Actions run #944, attempt 3](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43603825248) ended in failure before visible steps. Its only job started at **16:11:28 UTC** and completed at **16:11:30 UTC** with **0 visible steps and no runner allocation**. Job-log retrieval returned **404 BlobNotFound**. The collector did not execute: **0 collector attempts, 0 collector failures, 0 new verified PDFs and 0 LFS payload bytes added**. The stored 17:22:47 UTC manifest summary is a separate snapshot, not proof that this failed job ran.

The workflow file still declares hourly cron `21 * * * *` UTC and discovery before ingestion. Workflow enabled-state was not independently queried in this pass; no workflow or automation was paused, disabled or cancelled.

## Historical backfill workstream

No new historical candidate or verified historical PDF was added in this pass. The official India Code catalogue adds useful **inventory leads** for subject/year reconciliation, not yet queued or archived: Voluntary Surrender of Salaries (Exemption from Taxation) Act, 1961 (Act 46/1961); Manipur (Sales of Motor Spirit and Lubricants) Taxation Act, 1962 (Act 55/1962); Customs Act, 1962 (Act 52/1962); Companies (Profits) Surtax Act, 1964 (Act 7/1964); and Taxation Laws (Continuation and Validation of Recovery Proceedings) Act, 1964 (Act 11/1964). Source catalogue: [India Code — Ministry of Finance / 1960s legislation](https://www.indiacode.nic.in/handle/123456789/1362/simple-search).

Priority blockers remain:

1. Original as-enacted Income-tax Act, 1961 and complete amendment/commencement history. The current India Code consolidated copy is not the original text and has an uncertain cutoff.
2. Year-wise enacted Finance Acts, Bills and memoranda, especially 2009–2014 and the complete enacted Finance Act, 2010. CBDT Circular 01/2011 is explanatory notes, not the Act; 21 Finance Bill 2010 components remain terms-pending.
3. Income-tax Rules, 1962 original/consolidated versions, amending notifications, corrigenda, forms and validation versions; the existing official PDF candidate remains version- and rights-pending.
4. CGST/IGST/UTGST/Compensation Acts and Rules amendment chains.
5. DTAA/TIEA/MoU/protocol texts and their signature, notification, commencement and effective dates.
6. Signed substantive SC/HC/ITAT/CESTAT/GSTAT decisions; do not substitute cause lists or display boards.
7. Full LFS payload rehash and pointer-path reconciliation.

No subject/year catalogue is marked complete.

## Current-run outcome

- New official releases verified: **0**.
- New queue IDs: **0**.
- New verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- Collector download attempts / failures: **0 / 0**.
- Actions infrastructure failure: **1 job failure before visible steps**, with no runner allocated and log retrieval 404.
- Queue and manifest were not changed; no PDF/LFS object was added or altered.
