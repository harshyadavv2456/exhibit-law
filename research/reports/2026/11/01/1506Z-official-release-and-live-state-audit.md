# Official-release and live-state audit — 1 November 2026, 15:06 UTC (20:36 IST)

## Executive result

- Newly published, unrepresented, primary-verified tax-law publications: **0**.
- New queue candidates added: **0**; the live queue remains **306 unique candidates**.
- The latest scheduled ingestion workflow, **run #610**, archived **one** official Gazette PDF: Gazette CG-DL-E-31102026-277559, 31 October 2026.
- Actual new PDF bytes uploaded by run #610 to Git LFS: **1,294,625 bytes**.
- Run #610 download attempts: **1**; failures: **0**; priority LFS audit: **27 PDFs verified, 0 failures, 1 explicit recheck pending**.
- This audit itself did not trigger a new ingestion workflow or add media. The #610 archive delta is reported separately from the current manifest's later 14:37 UTC zero-activity summary.

## Live main and blob checkpoint

- Main SHA at start: `da1b58f9a08b6dabef243ab5ccf462cb154ca11e`
- Main root tree SHA: `82fa3f4bbb96116c5f9022684006298cbefea542`
- Recursive tree entries: **4033**, truncated: **false**
- PDF paths in tree: **2711**
- Manifest paths missing from tree: **0**
- Extra PDF paths: **20**, all sample/fixture PDFs
- Unmanifested non-sample PDF paths: **0**

Live blob SHAs at the start of this audit:

| File | Blob SHA |
|---|---|
| `research/download-manifest.json` | `355f61d27e1d825014f1640b92ebdc93299f3337` |
| `research/download-queue.json` | `e482e4245c5f06b8dae8809aa9164a7d5b26598a` |
| `research/source-registry.json` | `8a26103874ebc0444ac949996f18e94fccfd90aa` |
| `research/LATEST.md` | `efe15761d10a08e9973a55e96b67ac60bb79a317` |
| `research/COVERAGE.md` | `085e889b807db6e6253a30adeb971e57d22a61af` |
| `research/backfill-plan.md` | `3edf9dd60b8fa5958f25e5b4ed6fde32d835315e` |
| `eval/results/integrity.json` | `6370b993ba0eb3e5406c0ff8d77fd70f0bbff3d0` |

## Current manifest and queue

| Metric | Live value |
|---|---:|
| Manifest records | 2,702 |
| Downloaded records | 2,701 |
| Pending records | 1 |
| PDF records | 2,691 |
| Downloaded PDF records | 2,690 |
| Declared PDF-path bytes | 1,808,315,434 |
| Downloaded PDF-path bytes | 1,807,493,566 |
| Total declared bytes | 1,813,581,234 |
| Queue candidates | 306 |
| Unique queue IDs | 306 |

Queue priorities:

- `recent-official-release`: 63
- `new-release-triage`: 3
- `historical-backfill-high-value`: 23
- `unset`: 42
- `secondary-case-law-review`: 7
- `recent-official-release-primary-source-retrieval`: 2
- `secondary-source-review`: 3
- `secondary-source-primary-resolution`: 1
- `historical-backfill`: 162

The sole pending manifest record is Gazette 277401, Titanium Dioxide, with 821,868 declared bytes and SHA-256 `0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84`. It remains `pending_identity_verification`; it is not counted as downloaded or legally classified.

## New-release discovery

### Official runner discovery in Actions #610

[Actions run #610](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41311572343) completed successfully at 13:32:34 UTC.

- eGazette strict-TLS discovery parsed four rows; new candidates: **0**.
- Official portal crawler checked **30 pages** across Income Tax e-Filing, CBIC-GST, CBIC courier advisories, GST Council, DGTR and SETU; HTML index failures: **0**; new candidates: **0**.
- Supreme Court tax-order discovery examined **0** listing candidates and resolved **0** direct PDF URLs in that runner pass.
- Historical eGazette backfill added **0** candidates; its pre-download queue had 307 entries.
- No new official candidate was added in the run.

### Additional official case-law cross-check

The indexed official Supreme Court latest-orders listing shows two tax-related orders dated 29 October 2026:

1. **Commissioner Commercial Tax, UP v. Dhampur Sugar Mills Ltd.**, C.A. No. 11168/2011, Diary No. 1423/2011.
2. **Gujarat State Cooperative Marketing Federation Ltd. v. C.I.T., Gujarat**, C.A. No. 1620/2012, Diary No. 2891/2011.

Both candidates are already present in the live queue. No duplicate was added. Their queue records have no direct PDF URL; the official viewer URLs could not be retrieved as binary PDFs in this audit. They remain unarchived until case-specific official PDF retrieval and first-page identity verification.

Official listing: https://www.sci.gov.in/latest-orders/

ITAT's official notice board shows 30 October cause and pronouncement lists. These are procedural/listing documents, not themselves individual substantive judgments. No new case-specific judgment PDF was verified.

Official listing: https://itat.gov.in/judicial/notice_board

### Other official listings

- CBIC Tax Information Portal's visible latest circulars remain 256/02/2026-GST (25 July 2026) and 255/01/2026-GST (25 June 2026). The 257–266 circular leads remain unverified against primary binary media.
- GST Council's press-release index still lists the 57th-meeting recommendations dated 8 October 2026. These remain recommendations/nonbinding material, not independently operative legislation.
- CBIC-GST's public What's New list shows Notification 03/2026-HSNS CESS and related older advisories; no new item was added.
- Income Tax Department latest-news/download pages were checked by the runner; no new direct PDF candidate was found.

Official sources:
- https://taxinformation.cbic.gov.in/
- https://cbic-gst.gov.in/
- https://www.gstcouncil.gov.in/press-release
- https://www.incometax.gov.in/iec/foportal/latest-news
- https://www.incometax.gov.in/iec/foportal/downloads

## Actual archive delta — Actions #610

The job log records:

- Download attempts: **1**
- New verified PDF: **1**
- Actual bytes downloaded: **1,294,625**
- Actual LFS bytes uploaded: **1,294,625**
- Failed attempts: **0**
- Permission skips: **238**
- Per-item retry-cooldown skips: **11**
- Priority LFS media: **27 verified**, **0 failed**, **1 pending recheck**

New archive:
- Gazette ID: CG-DL-E-31102026-277559
- Official source/final URL: https://egazette.gov.in/WriteReadData/2026/277559.pdf
- Path: `documents/official/official-law/2026/egazette-cg-dl-e-31102026-277559-central-excise-notifications-candidate-71b19ae6e81b.pdf`
- Actual bytes: **1,294,625**
- SHA-256: `71b19ae6e81b2f077d3b89ebdd40c8be45be7d69eac0bc8fa7a46c2675024572`
- LFS pointer OID: same SHA-256
- LFS pointer size: **1,294,625**

Archive commit: [1c08676076889e9c2329eecb0147075402cdce99](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/1c08676076889e9c2329eecb0147075402cdce99)

**Identity scope:** the manifest says the Gazette issue first page was verified. This does not separately establish the identities, page ranges, operative provisions or effective dates of the reported constituent Notifications 55/2026 and 56/2026. Keep the constituent instrument mapping pending.

The manifest title/document_type still say the primary PDF identity is pending even though the record is downloaded and `first_page_identity_verified=true`. This is a metadata wording inconsistency; the legal classification is not changed on the basis of the catalogue title.

## Current manifest summary is a separate checkpoint

The live manifest's `last_run_summary` is timestamped **14:37:10 UTC** and reports:

- attempts: 0
- new files: 0
- bytes downloaded/archived: 0
- failures: 0
- permission skips: 238
- manual cooldown hosts: `incometaxindia.gov.in`, `taxinformation.cbic.gov.in`, `www.incometaxindia.gov.in`

This later stored zero-activity summary is not the run #610 summary. The #610 log is the source for the 1,294,625-byte archive delta. Neither set of metrics is substituted for the other.

## Priority notification and LFS verification

Actions #610 materialized and independently verified 27 priority PDF payloads, checking PDF identity and SHA-256. Both required notifications were among the verified payloads:

- CBDT Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Their LFS pointer OIDs and sizes match the manifest. Neither was requeued.

## Source connectivity and blockers

Runner-accessible in Actions #610:

- `egazette.gov.in` — strict-TLS listing discovery; direct Gazette 277559 PDF download succeeded.
- `www.incometax.gov.in` — latest-news and download pages.
- `cbic-gst.gov.in` — sitemap, homepage and FAQ pages.
- `courier.cbic.gov.in` — advisory/news pages.
- `gstcouncil.gov.in` — press-release and homepage pages.
- `dgtr.gov.in` and `setu.dgtr.gov.in` — public listing/case pages.

Known blockers:

- `taxinformation.cbic.gov.in`: strict-TLS failure, missing local issuer certificate; cooldown through **2 November 2026, 01:17:20 UTC**. Do not disable TLS or retry before expiry.
- `www.incometaxindia.gov.in` and `incometaxindia.gov.in`: prior HTTP 403 cooldown ended at **1 November 2026, 14:49 UTC**. The expiry has passed, but no post-expiry runner probe was made in this audit.
- `egazette.gov.in`: 11 per-item retry-cooldown skips in #610, affecting eGazette/MEA items. The listing worked; do not force retries for the same items.
- CESTAT final-order search: CAPTCHA-gated; no bypass.
- GSTAT order endpoint: prior 502/timeout; no new case-specific binary.
- Supreme Court viewer URLs for the two 29 October orders: official listing signals are present, but direct viewer retrieval failed in web research; candidates remain queued.

## Historical coverage and integrity

Latest integrity report: 14:37:38 UTC.

- LFS objects tracked: **2,487**
- Files materialized: **2,435**
- Files hash-checked: **80**
- Full LFS hash audit: **false**
- Search index records: **2,426**
- Archived but unindexed: **278**
- Stale index records: **0**

Highest-value remaining gaps:
1. Original/as-enacted Income-tax Act 1961 and full amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, with all amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda.
4. Post-2017 CGST, IGST, UTGST and Compensation Acts, Rules and CBIC notifications/circulars/orders.
5. DTAA/TIEA treaties and protocols, including version/effective-date histories.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgment corpus.
8. Reconciliation of 278 archived-but-unindexed documents.
9. Full LFS payload hashing and reconciliation.

No subject/year catalogue family is declared complete.

## Automation and workflow health

- The separate NeuroTrom Tax-Law Hourly Updates automation was directly checked and is **enabled**, hourly, with no end date.
- The repository workflow file still declares cron `21 * * * *` UTC.
- Latest observed scheduled Actions run: **#610**, successful, created 13:30:22 UTC.
- No later scheduled run appeared in the latest 20-run listing at the time of this audit. The workflow's enabled/disabled setting was not directly exposed by the available interface; do not claim a fresh API verification of that setting.

## Changes made in this audit

- No manifest or queue mutation.
- No PDF/LFS upload.
- The report and research checkpoint documents are updated from the fetched live evidence.
- The Gazette 277559 title/document_type inconsistency is documented, but its legal classification is left unchanged pending a collector-supported metadata reconciliation.
