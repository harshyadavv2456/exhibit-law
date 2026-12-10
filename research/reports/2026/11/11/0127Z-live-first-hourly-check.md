# Live-first hourly discovery and archive audit — 11 November 2026, 01:27 UTC

## Executive result

- Discovery window: **2026-11-10 23:05:14 UTC to 2026-11-11 01:22:05 UTC**, with official web/listing rechecks through 01:27 UTC.
- **New in-scope binding tax instruments: 0. New substantive tax judgment bodies: 0. New current-release queue IDs: 0.**
- Two already-queued 10-Nov DGTR procedural releases were reconfirmed; they remain subject to the DGTR prior-permission condition and were not downloaded. One existing candidate's source metadata was enriched; no new ID was created.
- **New verified PDFs: 0. Actual LFS payload bytes uploaded: 0.**
- Coverage remains incomplete. No historical catalogue family/year sweep is complete.

## Live repository state

- Main SHA at the start of this check: `71e954f4a82ad666cbf90cf2c76dd5ce439ef087`.
- Source-registry checkpoint commit: `de0e22f90a92cfadde66a2d419e00712d22fd180`.
- Tree snapshot: 4,305 entries; not truncated.
- Live blob SHAs at the start of the check:
  - `research/download-queue.json`: `e72ca2948e7b33092acbbddc1171a70989c49c1d`
  - `research/download-manifest.json`: `bb869251ed265d774d2eeda76f59bb3c6d908123`
  - `research/source-registry.json`: `2b376071c1f3feca59ada087b32054b63b50ac63`
  - `research/COVERAGE.md`: `1b79caf7433b58bcf618f65f27b7145106be1797`
  - `research/backfill-plan.md`: `292df032b0461a7d1c2b7e0d591ba71465032cfd`
  - `research/LATEST.md`: `54f3138182178a5c96ad7ca8db20e21c34625d11`
  - `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`

### Queue

- **890** records; 890 unique IDs; 0 duplicate IDs.
- 340 direct PDF URLs; 62 records with candidate/alternate PDF URL metadata; 53 candidate-only records; 497 records without either a direct or candidate PDF URL.
- No new candidate was added. Existing DGTR items remained permission-gated; no permission status was relaxed.

### Manifest and media

- **2,708** records: 2,707 with `downloaded` status and 1 `pending_identity_verification`.
- 2,697 PDF paths; **1,816,515,074 declared bytes** overall, including **1,811,249,274 declared bytes** across PDF paths.
- Structured media verification is present on 33 records and records 36,369,157 actual bytes. This is not a full archive-wide payload rehash.
- Tree crosswalk: 2,451 LFS pointer-text files (321,223 bytes of pointer text); 2,430 manifest-tracked LFS pointers declaring 1,553,106,091 payload bytes; 267 ordinary-Git PDFs (258,143,183 bytes); 21 unmanifested PDF pointer paths. All 2,697 manifest PDF paths exist in the live tree.
- Pointer text size is not LFS payload size. The 1,553,106,091 figure is manifest/pointer-declared payload size, not a fresh download or full rehash of all LFS objects.
- No LFS object was uploaded in this check.

### Protected records rechecked

- CBDT Notification 121/2026 remains `downloaded`, with `%PDF-` signature, first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)”, actual byte count 421,278, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, and matching LFS pointer OID/size.
- DGIT(Systems) Notification 3 of 2026 remains `downloaded`, with `%PDF-` signature, first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98”, actual byte count 929,515, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, and matching LFS pointer OID/size.
- These two payloads were not freshly re-downloaded in this check. Neither was requeued.

## New-release discovery

- **Income Tax e-Filing** (`https://www.incometax.gov.in/iec/foportal/latest-news`): latest dated items remain Notification 141/2026 (portal entry 06-Nov; notification date 04-Nov) and Notification 139/2026 (portal entry 03-Nov; notification date 30-Oct), both already represented. The 27-Oct Seventh Amendment Rules entry is a proposal, not enacted law.
- **CBIC Tax Information Portal** (`https://taxinformation.cbic.gov.in/`): official search surfaces still show the 28-Oct Notification 10/2026-Central Tax (Rate) batch. Direct portal retrieval timed out; no 09–11 Nov primary PDF or instrument was verified.
- **GST Council** (`https://www.gstcouncil.gov.in/`): latest substantive material remains the 57th Meeting press release/FAQs dated 08-Oct. Recommendations remain nonbinding until implemented by operative instruments.
- **eGazette** (`https://egazette.gov.in/`): direct homepage retrieval timed out. The 10-Nov Ministry of Finance index row remains generic/index-only and was not classified as tax law. Prior GitHub Actions strict-TLS certificate-verification failure remains; TLS was not weakened.
- **Supreme Court** (`https://www.sci.gov.in/`): latest visible judgment uploads remain dated 06-Nov. The Preeti Bansal order uploaded 10-Nov is dated 29-Oct; no tax nexus was established. No new substantive tax judgment body was verified.
- **ITAT** (`https://itat.gov.in/page/whatsnew`): 10-Nov uploads are pronouncement/cause lists and bench notices, not individual substantive order bodies.
- **CESTAT** (`https://cis.cestat.gov.in/noticestatus`): the latest visible 09-Nov item is a weekly dispatch report. Order No. 155 of 2026 appears in the administrative order list, not as a substantive judicial final order. Final-order search remains CAPTCHA-gated; no bypass was attempted.
- **DGTR / SETU** (`https://setu.dgtr.gov.in/Notifications`): the 10-Nov AD/OI/067/2026 Copolymer Polyol extension and CVD/SSR/001/2026 Copper Tubes/Pipes PUC/PCN notice are already queued and permission-required. The AD/OI/063/2026 item displays 12-Nov and remains future-dated. No duplicate candidate was added.
- **India Code / Legislative Department**: catalogue evidence confirms Income-tax Act 1961 is Act 43 of 1961, enacted 13-Sep-1961, with general commencement 01-Apr-1962. The accessible India Code PDF is a later amended/consolidated text, not the original as-enacted Act; the direct catalogue open timed out. The Legislative Department repeal table is not the original Act.

The last recorded portal-discovery summary reports 50 pages checked, 4 index failures (all on GSTAT paths), 0 new candidates, and 1 existing metadata enrichment. The legacy `www.incometaxindia.gov.in` headless API was not checked under its active HTTP 403 cooldown through **2026-11-11 18:43:38 UTC**. These portal/web observations are not evidence of GitHub Actions runner reachability.

## Actions execution status

- Scheduled workflow [run #919](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42937790514), run ID `42937790514`, was created at 01:16:52 UTC and failed at 01:16:56 UTC before visible steps.
- Job `130252041330` had runner ID 0 and zero steps. Log retrieval returned HTTP 404 `BlobNotFound`.
- No runner was allocated; the workflow did not execute discovery, downloader, PDF validation, LFS upload or commit steps. Exact infrastructure cause is not exposed by the available Actions metadata.
- The workflow file still declares hourly cron `21 * * * *` UTC and its step order remains live-first: official eGazette discovery, current portal discovery, Supreme Court order discovery, historical catalogue expansion, metadata reconciliation, priority LFS verification, then PDF ingestion.
- The manifest's separate collector summary at 01:22:33 UTC reports 0 attempts, 0 failures, 0 new files and 0 archived bytes, with 766 permission skips and 15 item retry-cooldown skips. This is not an Actions #919 execution summary.

## Hosts and exact limitations

- Web/search surfaces responded: `www.incometax.gov.in`, `gstcouncil.gov.in`, `sci.gov.in`, `itat.gov.in` (listings only), `cis.cestat.gov.in` (administrative listing only), `dgtr.gov.in`, `setu.dgtr.gov.in`, `legislative.gov.in`, and `indiacode.nic.in` (catalogue search only).
- Limited or blocked: `egazette.gov.in` (direct timeout; prior runner `SSL: CERTIFICATE_VERIFY_FAILED`), `taxinformation.cbic.gov.in` (direct timeout/502; prior issuer-chain failure), `gstat.gov.in` (four strict-TLS handshake failures in the last recorded portal pass), `www.incometaxindia.gov.in` (11 prior HTTP 403s; cooldown), `www.mea.gov.in` (prior 403), and CESTAT final-order search (CAPTCHA).
- No CAPTCHA, TLS-verification, site-policy or permission control was bypassed. No third-party mirror was used for official archival.

## Highest-value historical gaps

1. Original as-enacted Income-tax Act, 1961 Gazette text. India Code's available PDF is consolidated/amended; exact cutoff is unknown and reproduction terms remain under review.
2. Enacted Finance Act 2010 official binary and Finance Acts 2009–2014 year-series.
3. Complete Income-tax Rules 1962 and Rules 2026, amendment notifications and corrigenda.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments, plus CBIC notification/circular/order series.
5. DTAA/TIEA/protocol corpus; MEA direct access remains blocked.
6. Substantive SC/HC/ITAT/CESTAT/GSTAT tax decisions; GSTAT strict-TLS and CESTAT CAPTCHA remain blockers.
7. Full LFS payload rehash and reconciliation of 21 unmanifested pointer paths.

The original Income-tax Act, 2025 Gazette PDF (Act 30 of 2025) is already present in the manifest; it was not a new download in this check. **Coverage remains incomplete.**
