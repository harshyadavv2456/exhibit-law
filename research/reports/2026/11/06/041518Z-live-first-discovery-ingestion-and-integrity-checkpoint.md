# Live-first discovery, ingestion and integrity checkpoint — 6 November 2026, 09:45 IST (04:15 UTC)

## Executive result

- Newly verified current statutory instruments: **0**.
- Newly verified substantive tax judgments: **0**.
- New queue candidates: **0**.
- New PDF binaries verified and archived: **0**.
- Actual new LFS bytes uploaded: **0**.
- Latest ingestion workflow: [Actions #753](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42160765372), conclusion **success**.
- Validation workflow: [run #134](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42160765354), conclusion **success**.

A successful workflow conclusion is not treated as new ingestion. Actions #753 made zero download attempts and added zero media. It did, however, verify 31 existing priority LFS objects totalling 35,470,260 actual payload bytes, with zero priority-media failures.

## 1. Live repository state

Fresh `main` was fetched before research and before each repository update. The recursive tree was not truncated.

- Main SHA before this report: `6ee5f9701cec07fc16b207ba29f844989ef1ffb7`.
- Tree entries: 4,155.
- PDF paths: 2,715.
- Paths under `documents/official/`: 2,428.
- Queue blob: `026d7e9fe116c0e42959c8ca6f4f448e54ce0919`.
- Manifest blob: `baff1cfcbbe0c658152844849dd017f95a21b854`.
- Source registry blob after this checkpoint: `0d5310d1e70438b2462a5883d8d2e7b80135e00f`.

### Queue

The raw live queue contains **438 records and 438 unique IDs**, with zero duplicate IDs:

| Measure | Live value |
|---|---:|
| Candidates with PDF URLs | 291 |
| Metadata-only candidates | 147 |
| UTF-8 bytes | 1,676,839 |
| Unicode code points | 1,675,265 |

The earlier stale nested `queue_records=414` alias is now synchronized to 438. The queue audit's byte and code-point fields match the live serialized file. The ITR-7 FAQ identity metadata correction did not add or remove a candidate.

### Manifest

| Measure | Live value |
|---|---:|
| Manifest records | 2,706 |
| Downloaded records | 2,705 |
| Pending records | 1 |
| Total declared bytes | 1,815,976,514 |
| Downloaded declared bytes | 1,815,154,646 |
| Pending declared bytes | 821,868 |

The one pending manifest record remains Titanium Dioxide Gazette 277401, awaiting first-page identity verification. These are manifest-declared payload bytes, not Git LFS pointer sizes.

## 2. Official-release discovery

The runner checked 50 official pages: 35 responded and 15 failed. The Supreme Court crosswalk examined 16 listing candidates, resolving zero new IDs and zero direct official PDF URLs.

### Income Tax

- The latest dated Income Tax e-Filing statutory update remains 3 November 2026, Notification 139/2026, already archived.
- The 27 October portal entry labelled “proposed” links to a final notification, **Notification 137/2026, G.S.R. 901(E)**. The linked PDF is dated 19 October 2026 and makes the Income-tax (Seventh Amendment) Rules, 2026, inserting Rule 281A and Form 173A. Its operative text says the rules commence on publication in the Official Gazette.
- This is **already archived**, not a new candidate: Gazette ID `CG-DL-E-19102026-277288`, actual PDF payload 2,070,763 bytes, SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`, with a matching 131-byte Git LFS pointer. The payload was included in the successful priority LFS audits in Actions #751 and #753. It was not requeued.
- The Income Tax portal's “proposed” description conflicts with the operative final PDF. The archive classification correctly follows the PDF, not the portal summary.
- Alternate official copy located: [Income Tax e-Filing PDF — Notification 137/2026](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-no-137-2026.pdf). The first-page identity matches. Its binary byte count and SHA-256 have **not** been compared with the canonical eGazette payload; it is recorded as an alternate source lead, not as a replacement or second archived binary.

### CBIC, GST Council and DGTR

- CBIC Tax Information Portal's latest identified rate-notification batch remains 28 October 2026. CBIC-GST sitemap/home and CBIC Courier advisory/news pages responded but yielded zero new candidates.
- GST Council's latest press release remains the 57th-meeting recommendations dated 8 October 2026. These are recommendations, not operative law without implementing instruments.
- DGTR's 5 November T-shaped guide-rails, CPVC and PTOP notices are already queued. The PTY oral-hearing rescheduling notice identifies 23 October as its notice date. The 6 November Aluminium Wire item is a hearing scheduled for 15:30 IST, not a new publication.
- The 5 November Supreme Court tax/customs/GST listing candidates, including PowSol Advisors, already had queue IDs. No direct order PDF URL was resolved in the 16-candidate crosswalk.
- ITAT 5 November cause/pronouncement lists are schedules, not substantive judgments.

No title, listing date, hearing date or Gazette index entry was treated as a verified PDF or as proof of legal status.

## 3. Actions and media verification

### Actions #753

[Workflow run #753](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42160765372) completed successfully.

| Metric | Result |
|---|---:|
| Source pages checked | 50 |
| Index failures | 15 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Existing priority LFS objects verified | 31 |
| Existing priority payload bytes verified | 35,470,260 |
| Priority LFS failures | 0 |
| Permission skips | 349 |
| Source cooldown skips | 8 |
| Per-item retry cooldown skips | 1 |

The manifest's 04:13:38 UTC run summary records zero attempts, zero failures and the same 438 queued candidates. Actions #753's own post-run log at 04:15:14 UTC independently reports zero attempts, zero failures, zero new files and zero new bytes.

Protected records were not requeued:

- Notification 121/2026: 421,278 actual PDF bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3/2026: 929,515 actual PDF bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.
- Notification 139/2026 remains previously archived.
- Notification 137/2026 remains archived and its LFS payload was included in the priority-media verification.

### Previous failure and correction

[Actions #752](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42157451096) failed after one attempt and one validation failure for the historical ITR-7 FAQ. The PDF's first page prints “FAQs on ITR-7” and “POST PROCESSING QUERIES”; the queue had no explicit identity groups, so title-token matching produced a false negative.

The queue now carries those exact identity groups. A regression test, `test_income_tax_itr7_faq_first_page_identity_groups_pass`, was added and passed in validation run #134. Actions #753 respected the per-item retry cooldown and did not retry the FAQ. It remains pending; no PDF archive is claimed.

## 4. Runner reachability and exact blockers

### Pages that responded

The runner successfully fetched pages on:

- `www.incometax.gov.in` — latest news, ITR-7 FAQ page, downloads, forms, FADS and contact pages.
- `indiacode.gov.in` — homepage responded but exposed zero links in this crawl.
- `cbic-gst.gov.in` and `courier.cbic.gov.in`.
- `gstcouncil.gov.in` and `www.gstcouncil.gov.in`.
- `dgtr.gov.in` — homepage and several case pages; the host is only partially reachable.
- `www.setu.dgtr.gov.in` and `setu.dgtr.gov.in`.
- `www.sci.gov.in` — Latest Orders listing.

### Failures and skips

- GSTAT: four endpoints (`/announcements`, `/Whats-new`, `/explore-service`, `/orders`) failed with strict-TLS `CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate`.
- DGTR: eleven individual `/en/node/...` pages timed out; other pages on the same host responded.
- eGazette: not retried under manual cooldown through 6 November 07:05:12 UTC, following repeated certificate failures and a direct retrieval timeout.
- `www.incometaxindia.gov.in`: not retried under manual cooldown through 7 November 01:47:53 UTC after eleven HTTP 403 failures.
- `www.incometax.gov.in`: one per-item retry cooldown remained active for the ITR-7 FAQ; other index pages responded.
- CESTAT final-order search remains CAPTCHA-gated; no CAPTCHA was bypassed.
- NAC web pages were accessible in browser research, but runner reachability was not tested. Its direct-link policy is not treated as blanket permission to reproduce PDFs; the CAAR/AAAR media candidates remain under item-level rights review.

No TLS verification was disabled, no cooldown was bypassed and no third-party mirror was substituted.

## 5. Historical priorities

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including all amendments and corrigenda.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC GST, customs and central-excise notifications, circulars and orders.
6. DTAA/TIEA texts, protocols and effective-date histories.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.
9. NAC CAAR/AAAR historical corpus and item-level reproduction-rights review.
10. Full LFS payload/hash/path reconciliation; pointer-shaped Git blobs alone do not prove retrievable payloads.

No subject/year catalogue is declared complete.

## 6. Scheduling

The separate hourly automation was independently confirmed enabled with no end date. The repository workflow YAML still declares `21 * * * *` UTC. The latest observed scheduled Actions event remains #744; #751 and #753 were push-triggered and #752 was a manual dispatch. The repository workflow's separate enabled-state API flag was not directly verified. No automation or workflow was paused or cancelled.

## Repository updates in this checkpoint

- Corrected the ITR-7 FAQ identity groups in `research/download-queue.json`.
- Added the regression test in `tests/test_official_collector_identity.py`.
- Recorded current runner reachability, source failures, the Notification 137 alternate-source lead and archive snapshot in `research/source-registry.json`.
- Updated `research/LATEST.md`, `research/COVERAGE.md` and `research/backfill-plan.md`.
- The manifest's existing canonical source, byte count, SHA-256 and LFS pointer for Notification 137 remain unchanged; the alternate PDF has not been hash-compared and is not promoted to canonical.
- No PDF binaries or LFS objects were added or removed in this checkpoint.
