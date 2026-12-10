# NeuroTrom live-first audit — 7 November 2026, 17:33 IST

## Run-start repository state

- Main: `54461e12065d40f4d4fd197236ffe1850b4f81fb`
- Recursive tree: `fdc7effcff88425dfb7822d265ba45b895b927ea` — 4,200 entries, not truncated.
- Queue blob before update: `fd7e3ab2899dc1377f0c1cc3c7b8d4b043c0a3db`; reconciled queue blob: `c22d873b46d97bbef08aee02dd8a140556ca566d`.
- Manifest blob: `a7093d21f10a3b32c9e818f370167351cecd05bf`.
- Source-registry blob before update: `6d449f69e0ca4081c210b2257dcbbba7207cdb8e`.

## Official release discovery

**No new, previously unrepresented statutory tax instrument, rule, circular, notification or substantive tax judgment body was confirmed in the 11:12–12:03 UTC discovery window. No new queue IDs were added.**

- [Income Tax Department Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) lists Notification 141/2026 (instrument dated 4-Nov, published 6-Nov, effective 1-Apr-2026), Notification 139/2026 (published 3-Nov), and the proposed Seventh Amendment Rules (27-Oct). The proposal remains a proposal, not enacted law. Notification 141/2026 is already archived.
- [Official Form 3 FADS 2026 user manual](https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um) is already represented by queue item `incometax-fads-2026-form3-user-manual-html-pdf-unresolved`. The manual describes Form 3 as the Rule 7 intimation of payment under the FADS Rules, 2026 (Chapter IV, Finance Act 2026), and Form 4 under Rule 8. The official page displays PDF icons, but no direct PDF attachment URL was resolved. No publication date is displayed. It remains HTML guidance, not an enacted instrument or archived PDF.
- [CBIC-GST homepage](https://cbic-gst.gov.in/) shows HSNS Notification 03/2026, Advisory 09/2026, HSNS Notifications 02/2026 and 01/2026, and HSNS Act 35/2025. These are already represented.
- [GST Council press releases](https://www.gstcouncil.gov.in/press-release) still list the 57th-meeting recommendations dated 8-Oct-2026 as the latest substantive release. Recommendations are nonbinding until implemented through operative instruments.
- [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) shows 7-Nov uploads through 14:47:25 IST. Income Tax Officer, Ward 1 Nalgonda v. Veeravelly Srinivas (Diary 48662/2026) and Commissioner of Income Tax v. City Managers Association Orissa (Diary 7607/2019) are already in the queue. Other identified tax/customs cases are also already represented. The viewer pages remain HTML shells; no substantive order body or direct PDF was resolved.
- ITAT notice-board retrieval timed out; visible pronouncement lists remain indexes, not individual judgments.
- No new tax instrument surfaced in the current Gazette search. Weekly issues 277773, 277774 and 277776 remain queued for scope review, not classified as tax law or archived.

**Discovery delta:** 0 new statutory instruments; 0 new substantive judgment bodies; 0 new guidance candidates; 0 new historical candidates; 0 queue IDs added; 0 new verified PDFs; 0 new LFS payload bytes.

## Live queue and manifest

| Metric | Verified value |
|---|---:|
| Queue records | 498 |
| Unique queue IDs | 498 |
| Duplicate queue IDs | 0 |
| Records with direct `pdf_url` | 310 |
| Records with `candidate_pdf_url` | 10 |
| Records with neither | 178 |
| Manifest records | 2708 |
| Downloaded-status records | 2707 |
| Pending manifest records | 1 |
| Manifest-declared bytes | 1,816,515,074 |

The raw queue parse found 310 non-empty `pdf_url` fields, 10 `candidate_pdf_url` fields and 178 records with neither. Four populated `url` aliases and one `official_pdf_url` duplicate an existing `pdf_url` on their respective records; `source_page_url` is not a direct PDF. Older cached counters of 313 direct URLs and 164 without either URL were inconsistent. The queue integrity counters were corrected.

The one pending manifest item is ADD on Titanium Dioxide — official Gazette candidate (identity pending PDF verification) (`egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate`), declaring 821,868 bytes; first-page identity remains unresolved. It is not counted as verified.

The manifest was last updated at `2026-11-07T11:20:59Z`. Its persisted downloader summary at `2026-11-07T11:20:59Z` records 0 attempts, 0 new files, 0 bytes, 0 failures, 382 permission skips and 8 per-item cooldown skips. This persisted summary predates the latest failed dispatches, which returned no steps.

## Ingestion and Actions

**Latest dispatch:** [Actions #833](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42368805765) — manual dispatch, failed at 11:35:17 UTC. The job endpoint returned no step list and no usable job logs; the exact failure cause is not exposed. Preceding manual dispatch #832 also failed within seconds without steps. No new downloader attempt is attributed to either run.

**Latest scheduled event observed:** [Actions #828](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42357391715), created 08:53:42 UTC, conclusion failure. No later scheduled event appears in the latest 20 workflow runs. The workflow YAML still declares `21 * * * *` UTC; the workflow-enabled-state API flag is not directly verified.

**Latest collector execution that reached a runner:** [Actions #825](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42351899842).

| Metric | #825 result |
|---|---:|
| Download attempts | 4 |
| Download failures | 4 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 382 |
| Per-item retry cooldown skips | 5 |
| Existing priority LFS objects reverified | 33 |
| Existing payload bytes reverified | 36,369,157 |
| Priority LFS failures | 0 |

The runner checked 50 source pages: 36 responded and 14 failed. One explicit retrieval diagnostic was `ITD-HEADLESS FAIL notification p1: ValueError: empty response from headless API`. The four failures are aggregated; the log does not identify distinct causes for all four. The 36,369,157 bytes are existing payloads, not new uploads.

The #825 eGazette discovery step completed with strict TLS and reported no new eligible PDFs. The portal sweep then skipped the legacy Income Tax headless API under manual cooldown until 2026-11-08T02:36:15Z after eleven prior HTTP 403 responses.

## Protected notification pointers

The live tree contains these LFS pointers, and their OIDs/sizes match their manifest records:

- Notification 121/2026: 421,278 bytes; OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.
- Notification 141/2026: 323,675 bytes; OID `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061`.

The 121/2026 and DGIT(Systems) Notification 3/2026 records have nested media-verification metadata from the 1-Nov materialized-binary audit. Notification 141/2026 has top-level first-page verification and matching LFS pointer metadata. Its binary was not independently rematerialized during this run. None of these protected documents was requeued.

## Source health and blockers

**Runner-side observations are from #825, not from the current web search:**

- Responding in the runner sweep: Income Tax e-Filing, CBIC-GST, CBIC Courier, general DGTR/SETU pages, Supreme Court and eGazette strict-TLS listing.
- GSTAT: four strict-TLS certificate-chain failures (`CERTIFICATE_VERIFY_FAILED`).
- DGTR: ten individual catalogue-node timeouts; general pages responded.
- India Code: zero parseable links in the last runner sweep.
- Legacy Income Tax headless API: manual cooldown until 2026-11-08T02:36:15Z after eleven HTTP 403 responses.
- CESTAT: last recorded CAPTCHA gate; no bypass.
- Reproduction/terms holds: 382 candidates skipped in #825; no rights restrictions bypassed.

The current web-side checks confirmed Income Tax e-Filing, CBIC-GST, GST Council and Supreme Court listing accessibility. They do not establish fresh runner reachability.

## Historical coverage

No historical PDF was added in this run. The last full legacy audit identified 267 PDFs without modern per-file media verification metadata: 187 exact SHA matches with current official archive PDFs and 80 distinct hashes requiring source, rights, identity, byte-count, SHA-256 and LFS review.

Highest-priority gaps remain:
1. Original/as-enacted Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Act 2025 and Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2013.
4. Original GST Acts and post-2017 amendments.
5. CBIC notifications, circulars and orders.
6. DTAA/TIEA/MoU texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC, HC, ITAT, CESTAT and GSTAT judgments/orders.

No subject/year catalogue was reconciled in this run; `research/COVERAGE.md` and `research/backfill-plan.md` remain unchanged. No completeness claim is made.

## Automation

The separate NeuroTrom automation was directly rechecked: enabled `true`, hourly recurrence, no end date; the current execution is recorded in progress. No pause or cancellation was made.

## Final delta

- New official tax-law candidates: 0.
- New queue IDs: 0.
- New verified PDFs: 0.
- Actual new LFS bytes: 0.
- Queue: 498 unique records.
- Manifest: 2708 records / 1,816,515,074 declared bytes.
- Latest runner-reaching collector: #825, 4 attempts / 4 failures, 0 new media.
- Latest dispatch #833: failed without step/log detail.
- Historical coverage: incomplete.
