# Live-first Supreme Court order discovery and Actions retry — 17 November 2026, 07:18 UTC

## New official case-law listings

Two new tax-relevant entries appeared on the Supreme Court of India Latest Orders page after the prior successful check at 04:16:34 UTC:

1. **M/S Jindal India Thermal Power Limited v. Commissioner of Commercial Taxes** — C.A. No. 5656/2024, Diary No. 22639/2023; order date 16-Nov-2026; listed as uploaded 17-Nov-2026 11:55:56 (portal display time, treated as IST for normalization). [Official listing](https://www.sci.gov.in/latest-orders/) · [Official viewer](https://www.sci.gov.in/view-pdf/?diary_no=226392023&from=latest_judgements_order&order_date=2026-11-16&type=o).
2. **Dr Smitas Herbal Laboratories v. Commissioner of Central Excise** — C.A. No. 7937/2022, Diary No. 25788/2022; order date 16-Nov-2026; listed as uploaded 17-Nov-2026 10:32:16 (portal display time, treated as IST for normalization). [Official listing](https://www.sci.gov.in/latest-orders/) · [Official viewer](https://www.sci.gov.in/view-pdf/?diary_no=257882022&from=latest_judgements_order&order_date=2026-11-16&type=o).

Both were added idempotently to the live queue as recent Supreme Court order candidates. Their PDF URL fields are intentionally empty: the individual official viewer pages are HTML, and no direct PDF binary, parsed first page or substantive holding was verified. The case titles establish tax relevance for discovery only; final legal classification remains pending the order bodies.

## Release sweep

- New binding tax instruments: **0**.
- New nonbinding GST Council items in this window: **0** (the 03-Nov-2026 Office Memorandum was already discovered in the previous check and remains under the Council's prior-written-permission hold).
- New substantive tax judgment bodies: **0**; two new official order listings were queued as metadata-only candidates.
- New queue IDs: **2**; queue now **944 records / 944 unique IDs / 0 duplicate IDs**.
- New verified PDFs: **0**; actual LFS payload bytes added: **0**; downloader attempts: **0**.

Other official source checks:

- [Income Tax Department Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) responded. Its latest dated statutory entries remain Notification 141/2026 (listed 06-Nov; instrument dated 04-Nov) and Notification 139/2026 (listed 03-Nov; instrument dated 30-Oct). No newer tax instrument appeared.
- [GST Council press releases](https://www.gstcouncil.gov.in/press-release) responded; the latest listed press release remains the 08-Oct-2026 57th-meeting recommendations. Those recommendations remain nonbinding until implemented by operative instruments.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) surfaced the 28-Oct-2026 Notification 10/2026-Central Tax (Rate) in search, but direct page opening timed out. No runner-side test occurred.
- [eGazette](https://egazette.gov.in/) direct opening timed out. The 16-Nov Gazette IDs 277958/277959 remain listing-only; the prior GitHub Actions SSL certificate-verification problem remains unresolved. TLS was not bypassed.
- [ITAT](https://itat.gov.in/) search/homepage results showed 13–16 Nov cause and pronouncement lists, not signed individual decision bodies; the notice-board page returned HTTP 502 to the research reader.
- [CESTAT](https://cestat.gov.in/) homepage responded and exposed Final Orders navigation; the final-order search remains CAPTCHA-gated. No CAPTCHA bypass was attempted.
- [GSTAT](https://www.gstat.gov.in/) search/homepage results expose the E-Journal through 31-Aug-2026; no newer decision body was verified.
- The [Supreme Court Latest Orders page](https://www.sci.gov.in/latest-orders/) responded and supplied the two case listings above. Its individual viewer pages did not expose a PDF binary to the research reader.

These are research-reader observations only. **No GitHub Actions runner was allocated, so no source host was tested from the runner during this run.**

## Queue, manifest and LFS

- Queue: **944 / 944 unique**; 366 records have a PDF URL, 79 have a candidate PDF URL, and 504 have neither a direct nor candidate PDF URL.
- Manifest unchanged: **2,714 records / 2,712 unique document IDs / 2,713 downloaded / 1 pending identity**, with **1,819,848,171 declared bytes**.
- Live tree: **2,724 PDF paths**, **2,457 LFS pointer files**, and **267 ordinary Git PDF blobs**. The last documented crosswalk matched 2,436 manifest pointers and left 21 unmatched; matched pointer-declared payload size was 1,556,439,188 bytes. No archive-wide LFS payload rehash was performed in this run.
- Notification 121/2026 remains downloaded: 421,278 bytes; SHA-256 and live LFS pointer OID both equal 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f; pointer size matches. Its manifest media-verification record contains the %PDF- signature and parsed first-page identity.
- DGIT(Systems) Notification 3 of 2026 remains downloaded: 929,515 bytes; SHA-256 and live LFS pointer OID both equal 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15; pointer size matches. Its manifest media-verification record contains the %PDF- signature and parsed first-page identity.
- Neither protected notification was requeued. The pointer checks above validate the committed LFS pointer text and manifest metadata; no fresh full-payload re-download or rehash was performed.

## Actions and workflow

[Scheduled workflow run #965](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44018057682) failed before runner allocation on attempt 1. Attempt 2 was requested and also failed before runner allocation: job 133884333436, runner_id 0, zero visible steps; log retrieval returned 404 BlobNotFound. The collector did not execute, so there were no downloader attempts or host probes. This is an Actions startup failure, not a successful zero-result ingestion.

The workflow YAML still declares the hourly cron 21 * * * * UTC. The separate hourly automation remains enabled with no end date. No schedule was disabled or paused.

## Historical backfill and remaining gaps

No historical candidates or media were added in this run. Coverage remains **incomplete**; subject/year catalogues are not reconciled. Highest-value open gaps remain:

- Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
- Income-tax Act 2025 commencement and amendment/version history.
- Year-wise Finance Acts, Bills and explanatory memoranda, especially 2009–2014 and the complete official Finance Act 2010 source.
- Income-tax Rules 1962/2026 with amending notifications, corrigenda, forms, schemas and validation rules.
- CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC notifications, circulars and orders.
- DTAA/TIEA/MoU/protocol texts and effective-date/version reconciliation.
- Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions and orders.
- Reconcile the 21 unmatched LFS pointer paths and complete an archive-wide payload hash audit.

## Live state used

- main at start: e44dd2ce8886c9381c417ffbaa7e9693908e875b
- root tree at start: aecdc26890f5733acf3b471d29eb491fa2b686ef
- queue blob after candidate update: 92070f3b2d5d0ca640d9b9d35bf63760b387b4d7
- manifest blob unchanged: f887388d78c92e88edf6e2515435dd77c30c5dec
- no PDF binary, manifest entry or LFS object was added.