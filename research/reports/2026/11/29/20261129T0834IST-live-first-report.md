# NeuroTrom live-first collector report — 29 November 2026, 08:34 IST

**Run checkpoint:** 2026-11-29T03:04:49Z  
**Live main at start:** `61c349f05247302f612fd9f08adc5e4913c8f982`

## New-release discovery first

- **New distinct official tax-law publication confirmed since the prior successful repository checkpoint:** 0. No new Gazette instrument issued after the already surfaced 26–27 November releases was confirmed in this interval.
- Official eGazette's current recent-extraordinary listing still identifies Gazette IDs **278237** (Income-tax Ninth Amendment Rules), **278238** (Common Adjudicating Authority), and the 27-Nov tax/customs items **278212** and **278190**. The four candidate records already existed in the staged 27-Nov shard; this run strengthened their identity evidence rather than adding duplicate document IDs.
- Official PDF text index now confirms:
  - **278190 — CBIC Notification No. 97/2026-Customs (N.T.), S.O. 6393(E), dated 26-Nov-2026**, published 27-Nov. It substitutes tariff-value Tables 1–3 in Customs Notification 36/2001-Customs (N.T.). Effective clause not confirmed from the indexed excerpt.
  - **278212 — CBDT Notification No. 154/2026, S.O. 6394(E), dated 26-Nov-2026**, published 27-Nov. Approves ONGC Energy Centre Trust, Delhi for scientific research under Income-tax Act, 2025 s.45(3)(a)(i) read with s.45(4)(b), effective Tax Years 2026–27 through 2030–31, subject to stated conditions.
  - **278237 — Income-tax (Ninth Amendment) Rules, 2026, G.S.R. 1011(E), CBDT Notification No. 155/2026**, dated/published 27-Nov. Inserts Rule 288A and Form 180A for New Development Bank reporting; effective on Gazette publication.
  - **278238 — CBIC Notification No. 98/2026-Customs (N.T.), S.O. 6428(E), dated/published 27-Nov**, appointing a common adjudicating authority for specified Customs show-cause notices.
- The eGazette weekly issues dated 28-Nov (278254, 278242, 278241, 278240) remain subject-level review candidates. The official listing identifies them as multi-ministry/multi-subject weekly gazettes, but their direct PDFs could not be retrieved in this research pass; no tax item was inferred from the index alone.
- The DGTR remand final findings in Gazette 278266 were already staged in the prior checkpoint and remain pending exact Gazette attachment match and permission review.

## Verified media and queue

- Newly verified PDF binaries: **0**
- Actual LFS payload bytes added: **0**
- New manifest records: **0**
- Canonical queue additions confirmed: **0**
- Historical catalogue families reconciled: **0**
- Download attempts/failures in this research pass: **0 / 0**

The staged 27-Nov candidate shard was updated through the normal authenticated GitHub Contents API to record official PDF text identity for the four Gazette items above. This is **not** a binary-media archive claim: actual PDF bytes, `%PDF-` signature, locally parsed first page, byte count, SHA-256, LFS OID and reproduction permission remain unverified. The candidate shard still declares `canonical_queue_updated: false`.

## Live repository state

- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`
- Manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`
- The large queue and manifest were re-fetched via the authorized GitHub connection but returned empty content; current membership/totals could not be freshly parsed.
- Carried-forward snapshot only: queue **1,038 unique candidates**; manifest **2,716 records / 2,714 unique**; manifest-declared bytes **1,820,669,294**. These are not a current payload audit.
- Notification 121/2026 and Notification 3 of 2026 were not requeued. Their live manifest media status could not be revalidated because the manifest content was unavailable.

## GitHub Actions

Latest run: [#1031, attempt 2](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46214713486) — failed immediately with no workflow steps and no runner ID. Job logs returned Azure `BlobNotFound` (404). I requested a rerun of the failed job through the authorized GitHub API; the rerun also failed before any steps, so no discovery/ingestion script or LFS transfer ran. This is a runner/provisioning/log-retention blocker, not evidence of a collector retrieval failure.

## Source reachability and blockers

- eGazette official listing and indexed PDF text: accessible for discovery/identity cross-check. Direct PDF fetch in this web reader failed for several IDs; runner TLS was not tested.
- Income Tax Department official news and CBIC Tax Information Portal: listings accessible; latest visible portal entries were older than the 27-Nov Gazette items.
- eGazette's known GitHub Actions `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved. Keep affected candidates pending/cooldown and use exact official alternate hosts where verified; do not disable TLS.
- The 28-Nov weekly Gazette PDF contents and official reproduction permission for staged media remain blockers.

## Highest-value historical gaps

No subject/year catalogue family was reconciled. Continue prioritizing the Income-tax Act, 1961 and full amendment/commencement chain; Income-tax Rules, 1962 and S.O. 969(E); year-wise Finance Acts/Bills/memoranda (especially 2009–2014); Income-tax Act, 2025/Rules, 2026 transitions; post-2017 GST Acts/Rules/CBIC instruments; treaty/protocol versions; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and manifest-to-LFS hash/size reconciliation.

## Commit and main verification

- Candidate identity metadata commit: `0a06c5a3839d003a6213789c22f980a51d3e3ebf`
- This report is a checkpoint of discovery and metadata only; no new PDF media or LFS payload was added.

## Final remote verification

- Main SHA verified after the checkpoint documentation updates: `ebb2890b0eefccff1a4cdb1d67d392b3ee9d88ae`.
- Candidate identity metadata commit: `49215819ba6c34fa40776638939c5d3cdfebabc4`.
- Candidate verification timestamp correction commit: `0a06c5a3839d003a6213789c22f980a51d3e3ebf`.
- Initial report commit: `5212049ab4b63e4793b38bb7f9121f32d2b6cfed`.
- Latest checkpoint refresh commit: `9f3c406c16a5d56764059bc6737a730278fc7470`.
- Coverage checkpoint commit: `ebc8ebb4e7b07e944807c1e2ef2277beeba69cee`.
- Backfill-plan checkpoint commit: `ebb2890b0eefccff1a4cdb1d67d392b3ee9d88ae`.
- Remote re-fetch confirmed the candidate shard and report are present on main. Queue/manifest blob SHAs remain unchanged and their large contents still return empty.

- Main SHA observed before this final report correction: `5d0623d17a691f43251546f8c23e69a5b3d4d98f`.
