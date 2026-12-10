# Live-first discovery and queue reconciliation — 6 November 2026, 19:11 UTC

## Executive result

- New primary statutory tax-law publications confirmed since the prior LATEST checkpoint (2026-11-06 18:12:12 UTC): **0**.
- New substantive tax judgment/order bodies verified: **0**.
- New historical/recent-procedural candidate restored to the live queue: **1** — DGTR Polyester Textured Yarn (PTY) hearing-rescheduling notice dated 23 October 2026.
- New verified PDF media: **0**.
- New LFS payload bytes: **0**.
- The PTY candidate had been reported as added in a 5-Nov checkpoint, but a fresh parse of the live queue showed no matching record. It was restored once with a unique ID and a documented reproduction-rights hold.

## Live repository state at start

- Main SHA: `0a595fb78114d2d57fc39f2cc0664c2585e0b01e`
- Recursive tree: 4,180 entries; 2,715 PDF paths; response not truncated.
- Important live blob SHAs:
  - `research/download-queue.json`: `e4b9b97eb734f6f52bccf2a807faf39eee94f636`
  - `research/download-manifest.json`: `25d94fabd73c78341c917261bab483906bc1aaf7`
  - `research/source-registry.json`: `267ffa3d86e1a799d443a3b265369af88911fee1`
  - `research/LATEST.md`: `83f1098d3d29d7c10ab222f09efa49467a408847`
  - `research/COVERAGE.md`: `97c0e096818199e7345a8c92cf5025fc77c7052f`
  - `research/backfill-plan.md`: `985a0d1547d17ee79c4c6a2f46f7007b20286956`
  - `.github/workflows/ingest-official-pdfs.yml`: `af2cc2dcef11e9cbecd332df238a211e47ec56ac`

## Official release discovery

### No new unrepresented primary release

The official Income Tax e-Filing Latest Updates page shows Notification 141/2026 published 6-Nov-2026 (instrument dated 4-Nov-2026), already queued. Notification 139/2026 dated 30-Oct-2026 remains archived. The 141/2026 official two-page PDF identifies S.O. 6016(E) and the Income-tax Act, 2025 on page 1; Notification No. 141/2026 and Form No. 1(N) are on page 2. Its runner-side binary/LFS validation remains pending until the existing cooldown expires at 2026-11-07 08:46:29 UTC.

Official sources:
- Income Tax latest updates: https://www.incometax.gov.in/iec/foportal/latest-news
- Notification 141/2026 PDF: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf

The Supreme Court Latest Orders page currently shows latest visible uploads at 6-Nov-2026 19:20:34 IST, earlier than the previous 23:42 IST checkpoint. Sixteen tax-related listing candidates are already in the queue. The sampled viewer is an HTML loading shell, not an order PDF; no holding was inferred from titles.

- Supreme Court latest orders: https://www.sci.gov.in/latest-orders/

The DGTR homepage lists 6-Nov findings/procedural documents for Untreated Fumed Silica, Medical Examination Rubber Gloves, Pentaerythritol, Isopropyl Alcohol and Ceramic Tablewares, plus 5-Nov CPVC/PTOP items. These are already represented in the queue. Final findings/recommendations are not treated as duty-imposition notifications.

### Historical candidate restored: DGTR PTY hearing notice

- New queue ID: `dgtr-pty-reschedule-oral-hearing-2026-10-23`
- File No.: `6/57/2025-DGTR`
- Product: Polyester Textured Yarn (PTY), China PR
- PDF date: 23-Oct-2026
- Hearing moved from 23-Oct-2026 15:30 IST to 5-Nov-2026 15:00 IST.
- Official case page: https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-polyester-textured-yarn-pty?blink=9370
- Official one-page PDF: https://dgtr.gov.in/sites/default/files/2026-10/Reschedule%20OH%20Notice%2023.10.2026.pdf
- Classification: procedural hearing-rescheduling notice; it does not impose or change a duty.
- Media status: metadata-only; no runner binary downloaded, no SHA-256 or LFS pointer, not archived.

DGTR Website Policy section 1 requires prior email permission before reproducing material; direct links are permitted. The queue therefore retains `permission_required`, `permission_granted=false`. No PDF bytes were copied.

- DGTR website policy: https://dgtr.gov.in/en/website-policy

The prior 5-Nov `latest_official_release_check` claimed that a PTY historical candidate had been added, but a fresh search of the live `documents` array found zero matches for Polyester Textured Yarn, PTY or the direct PDF URL. The missing candidate was restored under a unique ID; the discrepancy is explicitly recorded in the queue.

## Live queue after reconciliation

- Records: **478**
- Unique IDs: **478**
- Duplicate IDs: **0**
- Blank IDs: **0**
- UTF-8 bytes: **1,809,363**
- Unicode code points: **1,807,681**
- Populated `pdf_url` fields: 313
- Candidate-only PDF URLs: 10
- Records without a populated `pdf_url`: 165
- HTML viewer routes recorded separately: 41
- Listing-page-only records: 114
- No direct/candidate PDF URL: 155

These URL categories overlap; they are not a count of verified PDF binaries. HTML viewer URLs and listing links are not PDF media.

Queue update commit: `8a6b9c14253fc260d818c36624dbf815c0b5dbb2`.

## Live manifest

The manifest blob was unchanged at `25d94fabd73c78341c917261bab483906bc1aaf7`.

- Records: **2,706**
- Downloaded-status records: **2,705**
- Pending: **1**
- Total manifest-declared bytes: **1,815,976,514**
- Downloaded-record declared bytes: **1,815,154,646**
- Pending Titanium Dioxide Gazette 277401 record: **821,868** declared bytes; first-page identity unresolved.

Latest manifest summary timestamp: 2026-11-06 18:49:04 UTC. It records 0 attempts, 0 failures, 0 new files, 0 bytes downloaded/archived, 371 permission skips and 10 per-item cooldown skips. This summary predates the PTY queue restoration and is not the current queue count.

Protected records rechecked:
- CBDT Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; LFS OID/size match.
- DGIT(Systems) Notification 3 of 2026 / Form 98: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; LFS OID/size match.
- Notification 139/2026: 320,031 bytes; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`; remains archived.
- Notification 141/2026: not in the manifest; remains queued.

## Actions and actual media validation

Latest completed Actions run:
- [Run #791](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42272035497)
- Event: `workflow_dispatch` (manual)
- Conclusion: success
- Job ID: `128078779140`

Actual ingestion results:
- Download attempts: **0**
- Download failures: **0**
- New verified PDFs: **0**
- New LFS payload bytes: **0**
- Permission skips: **371**
- Per-item retry cooldown skips: **10**

The priority LFS audit verified **31 existing PDFs**, totaling **35,470,260 existing payload bytes reverified**, with zero media/first-page failures. This is not new ingestion. Two constituent-instrument mappings remain pending (S.O. 5611(E), India–Mauritius DTAA Protocol; Gazette 277559 / Central Excise Notifications 55/2026 and 56/2026). One explicit Titanium Dioxide Gazette 277401 recheck remains pending.

Latest persisted portal sweep: 2026-11-06 18:48:48 UTC — 50 pages checked, 36 responded, 14 index failures (four GSTAT strict-TLS certificate-chain failures; ten DGTR individual-node timeouts). One legacy Income Tax headless-API cooldown skip was recorded in discovery. No TLS verification was disabled.

## Source health and blockers

Responding in the latest runner observations or official web checks: Income Tax e-Filing, CBIC-GST/HSNS, CBIC Courier, GST Council, DGTR general/case pages, SETU, Supreme Court listing and India Code homepage. India Code returned zero parseable links. The eGazette runner's last recorded strict-TLS listing success was 17:24:55 UTC on 6-Nov (seven rows, three relevant, all already queued); the current web open returned 502, which is not treated as a new runner-side TLS result.

Blockers:
- GSTAT: four official endpoints failed strict TLS with `CERTIFICATE_VERIFY_FAILED — unable to get local issuer certificate`.
- DGTR: ten individual `/en/node` catalogue pages timed out; general pages responded. DGTR reproduction permission remains required.
- `www.incometaxindia.gov.in`: 11 prior HTTP 403 responses; source cooldown until 7-Nov 01:47:53 UTC.
- Notification 141/2026: per-item retry cooldown until 7-Nov 08:46:29 UTC.
- Tax Information Portal `taxinformation.cbic.gov.in`: current runner access not confirmed; prior 502/TLS issues remain.
- CESTAT: CAPTCHA-gated; no bypass attempted.
- ITAT: visible material through 5-Nov is procedural cause/pronouncement schedules; no substantive judgment PDF verified.
- MEA treaty catalogue: not retrieved in this window; no new treaty/protocol verified.

## Historical coverage

No subject/year catalogue is complete. Highest-value gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules, 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2013.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC GST, customs and central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. Full LFS payload/hash/path-to-manifest reconciliation.

One historical procedural candidate was restored; no historical PDF was archived.

## Scheduling

- Separate NeuroTrom automation: directly verified enabled, hourly, no end date; current execution in progress.
- Repository workflow YAML still declares `21 * * * *` UTC and `workflow_dispatch`.
- Latest recorded scheduled Actions run: #783, success. Latest completed run #791 was manual.
- The connected GitHub reader did not expose a fresh workflow enabled-state API flag in this pass; no claim is made that the repository workflow's enabled flag was independently verified.

No automation was paused or cancelled. No TLS or access-control bypass was used.
