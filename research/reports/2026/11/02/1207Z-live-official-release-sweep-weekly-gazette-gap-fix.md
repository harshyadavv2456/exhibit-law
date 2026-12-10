# Live official release sweep, weekly Gazette scope review and eGazette discovery fix

**Run time:** 2 November 2026, 17:37 IST (12:07 UTC)  
**Main SHA at run start:** `4a5ece7ceba02fb500309838c81acab2f7331f37`  
**Root tree SHA at run start:** `ec74b224b14db628fc3691d279af960c3c1554e6`  
**Manifest blob SHA:** `65eb14f00e95fa8a3443f5bf722edbbb7b524ccf`  
**Queue blob SHA before update:** `59d2a6e9e804ed9aa06e51435f6ca35127706ffc`

## Executive result

- New primary-verified tax-law publications: **0**.
- New tax-instrument candidates: **0**.
- New issue-level official Gazette scope-review candidates: **2**.
- New verified PDF binaries: **0**.
- Actual new Git LFS bytes: **0**.
- Download attempts/failures in latest inspected scheduled run #638: **0 / 0**.
- Queue: **314 → 316 unique candidates**, zero duplicate IDs.
- Manifest: **2,703 records**, 2,702 downloaded, 1 pending; total declared bytes **1,814,315,486**.
- The manifest was not modified because no new PDF media passed verification.

## 1. Official releases and catalogue sweep

### eGazette

The official eGazette Recent Uploads listing exposes two weekly issue containers relevant for scope review:

| Gazette ID | Issue date | Publication date | Part/section | Catalogue size label |
|---|---|---|---|---:|
| CG-DL-W-02112026-277581 | 24-Oct-2026 | 02-Nov-2026 | Weekly Part II, Section 3, Sub-section (i) | 1.82 MB |
| CG-DL-W-31102026-277551 | 31-Oct-2026 | 31-Oct-2026 | Weekly Part I, Section 1 | 0.76 MB |

Official listing source: https://egazette.gov.in/

Both rows identify multiple ministries/departments/offices and multiple subjects. They are issue-level containers, **not tax-law instruments**. They have been added as unclassified scope-review candidates. No direct PDF URL was resolved; the catalogue size labels are not actual byte counts. No PDF path was guessed and no media is claimed.

Other latest eGazette extraordinary entries dated 2-Nov include a draft Drugs Rules amendment, Social Justice notification, railway notice and highway land-acquisition notice. No tax instrument was identified from the official listing titles. Finance Ministry Gazette 277574 (Sea Cargo Manifest and Transshipment) remains an existing queued candidate; its exact instrument identity/PDF remains unresolved.

### Income Tax Department

Official Latest News: https://www.incometax.gov.in/iec/foportal/latest-news

The current index shows 12-Oct-2026 entries for Notifications 133/2026 and 134/2026 and a 27-Oct-2026 proposed-rules card. No newer dated statutory instrument was identified. The 27-Oct proposal is not treated as enacted law. Notification 137/2026 remains in the manifest as an already-downloaded final notification; it was not requeued.

### CBIC

Official Tax Information Portal: https://taxinformation.cbic.gov.in/

The official search/index results continue to show 28-Oct-2026 Notifications 09/2026 and 10/2026 rate series, already queued. Direct portal retrieval timed out; no new PDF or effective-date claim was made.

### GST Council

Official FAQ index: https://gstcouncil.gov.in/faq  
Official What's New: https://gstcouncil.gov.in/what-s-new

The FAQ index lists “FAQs on recommendations of GST Council made in its 57th meeting on 08.10.2026” and a 550.63 KB catalogue size, but does not display a separate publication date. The queue record was corrected: 08-Oct-2026 is the meeting date, not a verified publication date. The FAQ/recommendations remain nonbinding unless implemented by an operative Act, Rule, notification or other competent instrument. Reproduction permission remains pending.

### Courts and tribunals

- Supreme Court official published case list for 02-Nov-2026: cause-list material only; no new substantive tax-order PDF verified. https://www.sci.gov.in/hi/प्रकाशित-वाद-सूची/
- ITAT official What's New search result: 02-Nov constitution/cause lists; no individual substantive order PDF verified. https://itat.gov.in/page/whatsnew
- CESTAT official display-board search result: procedural board only; no final-order PDF verified. https://cestat.gov.in/displayboard/119315

## 2. Pipeline gap corrected

The existing `scripts/refresh_egazette_live_discovery.py` selected only rows whose subject text matched tax keywords. That excluded weekly Gazette rows labelled “This Gazette may contains Multiple Ministries” / “This Gazette may contains Multiple Subjects”, even though such issues can contain tax notifications or treaty material.

The script now:
- recognizes `CG-DL-W-` weekly issue rows with multiple ministries and subjects;
- queues them as `official-weekly-gazette-issue-candidate-pending-scope-review`;
- assigns category `unclassified` and priority `scope-review`;
- leaves instrument identity and direct PDF binary verification false;
- sets reproduction status to `terms_review_pending`;
- does not synthesize a PDF URL or infer tax-law status from the index;
- retains strict TLS and existing source cooldown handling.

Two tests were added:
1. weekly multi-subject issue remains unclassified and media-pending;
2. repeated weekly issue discovery deduplicates by Gazette ID.

The two issue candidates were added manually from official listing evidence while the eGazette runner cooldown remained active. The updated script will discover later weekly rows on a subsequent eligible run.

## 3. Queue and date metadata

Two issue-level candidates added:
- `egazette-weekly-issue-cgdlw02112026277581-scope-review`
- `egazette-weekly-issue-cgdlw31102026277551-scope-review`

GST Council FAQ candidate `gstcouncil-faqs-on-recommendations-made-in-57th-gst-council-meeting-0-bc61175a` corrected:
- `meeting_date = 2026-10-08`
- `publication_date = blank`
- `publication_date_verified = false`

No statutory classification or media status was changed.

## 4. Actual Actions evidence

Latest inspected scheduled run: [Actions #638](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41435570511)

- Portal pages checked: 40.
- Portal index failures: 7 (4 GSTAT TLS issuer failures; 3 DGTR timeouts).
- Portal-discovery manual cooldown skip: 1 for `www.incometaxindia.gov.in`; headless API not checked due HTTP 403 cooldown.
- Ingestion POST-RUN: 0 attempts, 0 failures, 0 verified new PDFs, 0 actual new LFS bytes.
- Permission skips: 245.
- Source/manual cooldown skips: 9 across eGazette, www.eGazette, legacy Income Tax India and MEA.
- Per-item retry cooldown skips: 0.
- Priority LFS objects verified: 30; failures: 0; pending: 1 (Gazette 277401).
- Existing LFS payload bytes materialized: 34,807,855. These are existing bytes, not new uploads.

The portal-discovery skip count (1) and ingestion POST-RUN skip count (9) are separate stage counters. The manifest's stored collector summary predates #638; the Actions job log is authoritative for #638.

## 5. Live archive state

| Metric | Current value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending manifest records | 1 |
| PDF records | 2,692 |
| Downloaded PDF records | 2,691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total declared bytes | 1,814,315,486 |
| Queue candidates | 316 |
| Duplicate queue IDs | 0 |

The pending manifest item remains Gazette 277401, Titanium Dioxide, with unresolved first-page identity. The manifest was left unchanged.

### Protected notifications

- CBDT Notification 121/2026: manifest status downloaded; 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. Its LFS pointer OID and size match.
- DGIT(Systems) Notification 3 of 2026: manifest status downloaded; 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Its LFS pointer OID and size match.

Neither was requeued. Underlying LFS payloads were not rematerialized during this run.

### Historical indexing and integrity gaps

- 278 archived documents remain unindexed.
- 2,488 LFS objects tracked.
- 80 objects hash-checked; full hash audit remains incomplete.
- No subject/year catalogue family is declared complete.

## 6. Source blockers

- eGazette: manual source cooldown through 2026-11-02 12:35:55 UTC after a read timeout; strict TLS remains enabled.
- Legacy Income Tax India headless API: HTTP 403 cooldown through 19:42:39 UTC.
- MEA: HTTP 403 cooldown through 23:30:05 UTC.
- GSTAT: four strict-TLS issuer-chain failures.
- DGTR: three specific timeouts; other official listing pages were accessible.
- CBIC Tax Information Portal: direct retrieval and reproduction permission remain unresolved.
- CESTAT: final-order search CAPTCHA-gated; commercial reproduction permission unresolved.
- No TLS bypass, CAPTCHA bypass or third-party media used.

## 7. Automation and repository status

The separate NeuroTrom Tax-Law Updates automation was directly observed enabled, hourly and without an end date. Repository workflow YAML still declares `21 * * * *` UTC. Latest observed scheduled repository run is #638; the workflow's independent enabled-state API flag was not directly queried.

No full recursive tree audit was repeated this run. The prior full audit at 11:36 UTC reported 4,051 entries, 2,712 PDF paths, zero missing manifest paths and zero unmanifested non-sample PDFs.

The manifest was not changed. Queue, source registry, latest checkpoint, coverage and backfill plan were reconciled. No repository write was blocked.


## Follow-up — Actions #639 and Notification 138/2026 verification (2 November 2026)

[Push-triggered ingestion run #639](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41443264035) completed successfully. It made **no new archive media**: 0 download attempts, 0 failures, 0 new verified PDFs and 0 new LFS bytes. It retained 316 queued candidates, skipped 247 candidates for source-reproduction permission and skipped 9 under active source cooldowns. Priority LFS audit verified 30 existing PDF payloads (0 media/first-page failures), materializing 34,807,855 existing bytes; 2 constituent-instrument mappings and 1 explicit recheck remain pending. These materialized bytes are not new uploads.

**Important correction — Notification 138/2026 is fully verified in the existing Gazette 277478 archive record.** Actions #639 re-materialized and parsed the actual PDF, confirmed the first-page Gazette 277478 identity and full-document text groups for Notification 138/2026, S.O. 5855(E) and the International Rice Research Institute. The official source and final URL are both `https://egazette.gov.in/WriteReadData/2026/277478.pdf`; actual bytes 393,005; SHA-256 `9d49656929fb871622d797b865620afe98b3ba2506bada2c54bcb6546a0db9c6`. The current LFS pointer OID and size match. This is revalidation of existing media, not a new download. The stale source blocker and pending-scope entry were corrected; Gazette 277477 remains unresolved. Reproduction/reuse terms were not independently re-reviewed.

The two protected records were also verified again in the priority LFS audit:
- CBDT Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

The run #639 source sweep found no new official tax-law candidates: Income Tax e-Filing, CBIC-GST, Courier CBIC and GST Council pages were accessible and yielded zero new candidates; eGazette discovery was skipped under its active cooldown; GSTAT had four strict-TLS issuer failures; DGTR had three timeouts; India Code's root page yielded zero extractable links; Supreme Court latest-orders discovery examined zero listing candidates. The final portal summary recorded 40 pages, 7 index failures, one portal-discovery cooldown skip and the legacy Income Tax headless API skipped under its HTTP 403 cooldown. An earlier headless probe separately logged an empty response.

The workflow's first push attempt encountered a concurrent-main conflict; it fetched live main and recovered. The resulting workflow commit `7d517a5b4d627ea32ad480ebada7adda48ef70b0` changed only `research/download-queue.json` (run timestamp/summary); it did not change the manifest or add media. The current queue remains 316 unique candidates, zero duplicates. The manifest remains 2,703 records and 1,814,315,486 declared bytes.

The eGazette discovery parser fix compiled successfully in #639. Separate validation workflow [#114](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41443264094) was still building its temporary search index at the time of this checkpoint; controller unit tests had not yet started, so no unit-test pass is claimed.


## Final verification — unit tests and full recursive tree audit (2 November 2026)

Validation workflow [#114](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41443264094) completed successfully. **All 237 controller unit tests passed**, including both new weekly-Gazette scope-review and Gazette-ID deduplication tests. Python compilation, the temporary searchable index build, shell syntax checks, SQLite FTS5 smoke tests and `git diff --check` also passed.

A fresh full recursive Git tree audit was completed at main `c22bf40c6a96b84ea4325c52a3b8f095d37e18e9` (tree `593d2515e44f66da000d4ef3f0d11d04c24b95d5`): **4,053 entries**, **2,712 PDF paths**, no truncation. All **2,692 manifest PDF paths** are present; zero manifest paths are missing. The 20 additional PDF paths are sample/fixture files; there are zero unmanifested non-sample PDFs.

The audit does not change the media totals: 0 new PDFs and 0 new LFS bytes. The live manifest remains 2,703 records and 1,814,315,486 declared bytes; the queue remains 316 unique candidates. Full LFS hash verification is still incomplete (80 of 2,488 tracked objects checked), and 278 archived documents remain unindexed. The source/year coverage audit remains open.
