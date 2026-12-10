# Live-first tax-law collector — 14 November 2026, 20:03:41 UTC

## Discovery window and new official releases

Previous successful source checkpoint: **2026-11-14 19:03:57 UTC**. This pass checked through **20:03:41 UTC**.

- **New in-scope official publications verified: 0.**
- **New queue IDs: 0.**
- **New dated guidance versions: 0.**
- **New substantive signed tax judgment/order bodies: 0.**
- **New verified PDFs: 0.**
- **Actual LFS payload bytes added: 0.**

Official-source observations:

- **Income Tax Department e-Filing** responded. Its latest dated statutory entries remain Notification 141/2026 (instrument dated 04-Nov-2026; listed 06-Nov; stated effective date 01-Apr-2026) and Notification 139/2026 (instrument dated 30-Oct; listed 03-Nov). The 27-Oct Seventh Amendment Rules entry remains a proposal, not notified Rules. [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news)
- **CBIC-GST** responded. The visible HSNS items remain Notifications 01/2026–03/2026, HSNS Act No. 35 of 2025 and Advisory 09/2026; the Act and three notifications are already represented in the manifest, while the advisory is already queued with rights review pending. [CBIC-GST](https://cbic-gst.gov.in/)
- **CBIC Tax Information Portal** search surfaces still expose Notification 10/2026-Central Tax (Rate), dated 28-Oct-2026. Direct opening timed out with HTTP 400; no newer instrument or binary was verified. [Tax Information Portal](https://taxinformation.cbic.gov.in/)
- **GST Council** responded. The latest substantive press-release entry remains the 57th Meeting recommendations dated 08-Oct-2026. These recommendations remain nonbinding until implemented through operative instruments. [Press releases](https://www.gstcouncil.gov.in/press-release)
- **eGazette** search-index results show the already-queued 13-Nov Ministry of Finance candidates 277892, 277893 and 277899, all still metadata-only. Visible 14-Nov extraordinary rows concern BIS, Railways, MoRTH, TRAI, Chemicals and Fertilizers and parliamentary/administrative matters. Weekly issues 277905–277907 remain multi-ministry/multi-subject; no tax instrument identity was established from the available index. Adjacent commodity-trading row 277891 was not promoted from title alone. Direct eGazette opening timed out; no Gazette-ID-to-PDF URL was guessed. [Official eGazette](https://egazette.gov.in/)
- **Supreme Court** Latest Orders responded; the visible item is Rita Tikku v. State of Haryana, dated 05-Nov-2026 and uploaded 12-Nov-2026, with no tax nexus established. [Latest Orders](https://www.sci.gov.in/latest-orders/)
- **ITAT** search surfaces showed 13-Nov pronouncement/cause lists and administrative notices, not signed individual decision bodies; direct notice-board opening timed out. [ITAT notice board](https://itat.gov.in/judicial/notice_board)
- **CESTAT** final-order page responded but requires a CAPTCHA; no bypass was attempted and no new decision body was retrieved. [Final Order Search](https://cestat.gov.in/final-order-status)
- **GSTAT** announcements timed out. Four earlier strict-TLS handshake failures remain recorded; no current runner test was possible.

A historical Delhi High Court tax-judgment lead dated 20-Mar-2026 was identified from an official-host PDF text view. It is **not queued or archived**: the Court's terms prohibit systematic downloading/storage and inclusion in a retrieval system without prior written permission. No binary, local `%PDF-` signature, byte count, SHA-256 or LFS pointer was obtained. [Delhi High Court terms](https://delhihighcourt.nic.in/web/term-conditions)

## Live main state

- Main commit: `e1344be35d3ec689ce3e037cf45533f5ebf3ef17`
- Recursive tree SHA: `9aeb6c18cdbf8083a3fb2f2292263f2baa822338`; **4,383 entries**, not truncated.
- Live blob SHAs at start:
  - `research/download-queue.json`: `b1eeea2d47df4a0e146caf9c916579111f6e4e77`
  - `research/download-manifest.json`: `b9504ca9dadd0746daa357bd3ebd3496a756d5ed`
  - `research/source-registry.json`: `a94f01cc950655295dd71e73362c739939d3be71`
  - `research/LATEST.md`: `aca690529ed6785501b36b7eaa2e8ebd52cca559`
  - `research/COVERAGE.md`: `dde10a7de10c0438b66b7379b371b0a294c03398`
  - `research/backfill-plan.md`: `921ec157fa6561d8e43abd28c60aaa177b4571c3`
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

## Queue and manifest

- Queue: **934 records / 934 unique IDs / 0 duplicate IDs**; 360 direct PDF URLs, 79 candidate PDF URLs (74 candidate-only), and 500 with neither direct nor candidate PDF URL. Queue blob size: 4,117,803 bytes.
- Manifest: **2,714 records / 2,712 unique document IDs**; 2,713 downloaded-status records and 1 pending-identity record; **1,819,848,171 declared bytes**. Manifest blob size: 5,288,202 bytes.
- The two duplicate manifest IDs are legacy duplicate copies of Notification 120/2026 and Circular 07/2026; each pair has identical SHA-256 and byte count, not separate legal instruments.
- The one pending-identity record remains the 24-Oct Titanium Dioxide ADD Gazette candidate (821,868 declared bytes); it is not promoted to verified archive status.
- Latest manifest summary is timestamped 19:17:39 UTC and records 0 attempted entries, 0 failures, 0 new files and 0 bytes archived; it also records 816 permission skips and 9 item retry-cooldown skips. This is not ingestion success.

## Current PDF/LFS crosswalk

- PDF paths in live tree: **2,724**.
- LFS pointer texts: **2,457**, occupying **322,010 Git-tree bytes** (pointer text, not PDF payload).
- Manifest-tracked LFS pointers: **2,436**, with **1,561,704,988 manifest-declared payload bytes**.
- Ordinary Git PDFs: **267**, occupying **258,143,183 bytes**.
- Unmanifested LFS pointer paths: **21** — one duplicate Finance Act 2025 alias and 20 sample-fixture PDFs.
- All 2,714 manifest paths exist in the live tree; 11 manifest paths are non-PDF records.
- The 1,561,704,988 declared LFS bytes plus 258,143,183 ordinary-Git PDF bytes equal the 1,819,848,171 manifest-declared total. These are pointer/manifest crosswalk figures, **not a fresh full LFS payload rehash**.
- Only 33 manifest records carry structured `media_verification.status=verified`, totalling 36,369,157 recorded actual bytes. The remaining downloaded-status entries are not freshly revalidated in this pass.

**Protected records:** Notification 121/2026 remains downloaded with SHA-256/OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278 bytes. DGIT(Systems) Notification 3 of 2026 remains downloaded with SHA-256/OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515 bytes. The live pointer text for each matches the manifest OID and size; the manifest retains prior `%PDF-` and first-page identity verification. Neither was requeued or freshly rematerialized.

## Actions and runner status

- Latest scheduled run: [#946](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43630890109), event `schedule`, created 19:13:11 UTC, head SHA `0a313945ed73509d5796c314df02285f68a4454d`.
- Job `download-and-commit` (ID `132556995762`) failed before visible steps: **0 steps**; job-log retrieval returned HTTP 404 `BlobNotFound`. No runner was allocated and no collector code ran.
- Collector attempts/failures: **0 / 0**. New PDFs and LFS payload bytes from this pass: **0 / 0**.
- The workflow YAML retains discovery-first ordering, strict TLS, non-cancelling concurrency and hourly cron `21 * * * *` UTC. A scheduled event was observed, but the workflow enabled-state flag is not directly exposed by the available read endpoint.
- No current runner-side host reachability results exist for this pass.

## Host blockers and cooldowns

- `egazette.gov.in`: direct open timeout; prior runner `SSL: CERTIFICATE_VERIFY_FAILED`; strict TLS retained.
- `taxinformation.cbic.gov.in`: direct open HTTP 400 timeout; prior runner issuer-chain TLS/502 issue remains unresolved.
- `gstat.gov.in`: direct timeout; prior TLS handshake failures remain unresolved.
- `www.incometaxindia.gov.in`: active HTTP 403 cooldown until **2026-11-15 04:20:21 UTC**, following 11 prior HTTP 403 failures; not retried.
- `itat.gov.in`: direct notice-board timeout; index-only evidence.
- `cestat.gov.in`: CAPTCHA-gated; no bypass.
- No host was tested from a GitHub Actions runner because run #946 failed before steps.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Original Income-tax Act, 2025 and strict-TLS provenance/version history.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014 and the complete Finance Act, 2010 binary.
4. Income-tax Rules, 1962 and 2026, including amendment notifications, corrigenda, annual forms, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU texts and protocols with signature, notification, commencement and effective dates.
7. Signed substantive SC/HC/ITAT/CESTAT/GSTAT decisions, not cause lists or pronouncement lists.
8. Full LFS payload rehash and reconciliation of legacy duplicate/sample pointer paths.

**Coverage remains incomplete.** No catalogue-by-subject/year sweep is declared complete. Queue and manifest were not modified because this pass produced no new legally classifiable candidate and no verified media.
