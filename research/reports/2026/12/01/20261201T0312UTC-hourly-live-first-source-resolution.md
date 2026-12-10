# Hourly live-first source-resolution report — 1 December 2026, 03:12 UTC / 08:42 IST

## Delta and source verification

- Newly published tax-law publications confirmed since the immediately preceding checkpoint: **0**. This is a source-resolution/backlog catch-up pass, not a claim that no publications appeared on every official source.
- Two already-staged Gazette candidates were resolved to exact official PDFs and their document identities/effective dates verified from the official PDF text:
  1. **Notification No. 08/2026–Central Tax**, G.S.R. 1006(E), Gazette ID **CG-DL-E-25112026-278173**, dated 25-Nov-2026; Central Goods and Services Tax (Second Amendment) Rules, 2026; effective **1-Dec-2026**. Amends CGST Rule 20: compliant cancellation applications are cancelled electronically and communicated in FORM GST REG-38; deficient returns/CMP-08 or unpaid liabilities are forwarded for officer examination. Official PDF: https://egazette.gov.in/WriteReadData/2026/278173.pdf
  2. **Corrigendum G.S.R. 1005(E)**, Gazette ID **CG-DL-E-25112026-278172**, dated 25-Nov-2026; corrects the English text of Notification No. 05/2026–Central Tax (G.S.R. 919(E), 26-Oct-2026) by correcting the cancellation/suspension grounds in the relevant page. Official PDF: https://egazette.gov.in/WriteReadData/2026/278172.pdf
- Both Gazette IDs had appeared as index/metadata candidates in prior run notes. This pass resolves official document text and direct source URLs; it does **not** represent new queue insertion or binary archival.
- The revised FORM GST RFD-01 effective 1-Dec-2026 remains covered by Notification 05/2026–Central Tax, Gazette **277451** (26-Oct-2026), already identified in earlier source work. Do not treat the form’s effective date as a newly published 1-Dec instrument.

## Media and repository state

- New verified PDF binaries: **0**.
- New manifest records: **0**.
- Actual LFS payload bytes added: **0**.
- No PDF was downloaded/parsed locally in this run; no %PDF- signature, SHA-256, byte count, LFS OID or pointer/payload match is claimed.
- Live main branch file blob SHAs re-fetched:
  - research/download-queue.json: b9a1c4519618373d9d3a99e660603f16ebf1cdde
  - research/download-manifest.json: 5a430f0357cffd7fc773a3e4df1f08ffd103b866
  - research/source-registry.json: 7b164880eb5a55d87ef77d8dd49fad4a789867f4
  - research/COVERAGE.md: dd73f8a26900e456cd21ad3bdcfb0f85008f667d
  - research/backfill-plan.md: b6e901f7ab5351679c10bf9ed6ac0a96f5d616d9
  - research/LATEST.md: b86d2911c80c7cd6c22b094cf1885e983dd1dbe
  - .github/workflows/ingest-official-pdfs.yml: 0739c35bcdef02cc511fc8e47218dba91e8b0df8
- The authenticated file-read connector returned empty bodies for the large queue and manifest, so their current counts and queue size could not be freshly parsed. Last reconciled snapshots in repository notes are queue **1,038**, manifest **2,716 records / 2,714 unique IDs**, declared bytes **1,820,669,294**; these are explicitly **carried-forward**, not current verified counts or actual LFS bytes.
- No canonical queue/manifest writes were attempted because a safe idempotent merge could not be performed without the live contents. Notification 121/2026 and DGIT(Systems) Notification 3/2026 were not requeued.

## Official listing checks

- eGazette official recent Extraordinary listing exposes Gazette 278173 (Finance/CBIC) and 278172 (Finance/CBIC), both dated 25-Nov; official PDF text confirms the identifiers above.
- CBIC Tax Information Portal latest indexed updates remain dated **28-Oct-2026** (latest displayed: 10/2026-Central Tax (Rate), related IGST/UTGST Rate notifications and 09/2026-Central Tax (Rate)).
- GST Council press-release index shows **57th Meeting recommendations dated 08-Oct-2026**; no later press release surfaced in the official listing checked.
- Income Tax Department/official indexed news remains through **06-Nov-2026** in prior verified source checks; no later direct official tax notification was confirmed in this pass.
- Supreme Court Latest Orders currently lists tax/revenue-related entries uploaded **30-Nov-2026**, including Commissioner of Income Tax v. Sangri La International Hotel Management Pte. Ltd. (Diary 60433/2026) and Spherion Solutions Pvt. Ltd. v. Additional Commissioner, CGST Delhi North (Diary 70664/2026). These are listing leads only: signed order bodies/dispositions and binary PDF identities are not verified here. They were uploaded before the previous checkpoint and are not counted as new since it.
- eGazette web-index access to the official PDF succeeded. Prior runner evidence still records egazette.gov.in TLS certificate verification failure; this run did not execute on GitHub Actions, so runner host reachability is **not re-tested**. TLS verification remains enabled.
- Latest Actions run/logs could not be independently enumerated through the connected GitHub Actions functions in this pass. The latest repository checkpoint records run **#1037** failed before steps; that is carried-forward evidence, not a newly inspected run conclusion. No new Actions URL or SHA is asserted.

## Backfill status

Catalogue families reconciled: **0**. Historical PDFs verified: **0**. Highest-value gaps remain original Income-tax Act 1961 and amendment/commencement chain; Income-tax Act 2025 and Rules 2026 transition/forms/schema; Income-tax Rules 1962 amendment history; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts/CBIC instruments and corrigenda; treaty/protocol versions; signed substantive tax judgments; and manifest-to-LFS object reconciliation.

Coverage remains incomplete. Continue new-release discovery first and historical catalogue reconciliation second. Source: official eGazette PDF texts (links above); CBIC portal https://taxinformation.cbic.gov.in/; GST Council https://www.gstcouncil.gov.in/press-release; Supreme Court https://www.sci.gov.in/latest-orders/.
