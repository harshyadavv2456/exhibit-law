# Live-first official publication sweep and queue integrity — 4 November 2026

**Checkpoint:** 2026-11-04 19:38:26 IST (14:08:26 UTC)  
**Discovery window:** 2026-11-04 13:12:49–14:08:26 UTC  
**Repository:** `harshyadavv2456/NeuroTrom-legal`

## Executive result

- New primary-verified tax-law instruments: **0**
- New substantive tax judgments/orders: **0**
- New current-release candidate identified after the previous sweep: **1** — DGTR Caprolactam PUC/PCN methodology, already added to the live queue by the intervening main-branch update.
- New candidates added by this orchestration: **0**
- New historical candidates added: **0**
- New verified PDFs: **0**
- Actual new Git LFS payload bytes: **0**
- Queue integrity correction: removed one out-of-scope DGTR recruitment result and reconciled the queue's unique count to **372**.

No document is described as archived merely because an official index or PDF text view exists.

## Live repository state at run start

- Main commit: `03850407994b7756885615299aef375bed83507f`
- Main tree: `9f292389bdb35a8c000256968f1db90c287c9960`
- Recursive tree: 4,114 entries, not truncated.
- PDF-named paths in tree: 2,713.
- Key blob SHAs at run start:

| Path | Blob SHA |
|---|---|
| `.github/workflows/ingest-official-pdfs.yml` | `a22d9ce90950876d916e6e5de9695d65ccb3a2fa` |
| `research/download-queue.json` | `6e886df982ae1b594b53c4c52fddb88aa5425763` |
| `research/download-manifest.json` | `415befb9cff2ddf17c76ac32c937606861636967` |
| `research/source-registry.json` | `706a8952c11285627e80d81ce62a5dd06377fe9b` |
| `research/LATEST.md` | `ea243f8c5e484496a134e4f031c5b7647e4f1355` |
| `research/COVERAGE.md` | `ce9acc1b8925c1d6ba11036866d3abd0f294e23f` |
| `research/backfill-plan.md` | `a47450fe1f8bef4d872a32358f9e0c6dfebec8b2` |

The source-registry and queue files were re-read from live main before updating. The manifest was read but not modified.

## Official publication discovery

### Income Tax Department

Official [e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) remains dated 3 November for the latest visible batch. The latest substantive item found remains **Notification 139/2026, G.S.R. 961(E), dated 30 October 2026**. It is already queued and remains pending; no new binary was archived.

The [FADS 2026 official guidance landing page](https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%20assets%20of%20small%20taxpayers) exposes FAQ text and two user-manual pages as HTML. The visible PDF icons resolve to SVG icon assets, not PDF attachments. The existing metadata-only FADS candidate remains appropriate; no PDF URL, bytes, hash or LFS pointer was fabricated.

The legacy headless document API cooldown remains active until **2026-11-04 20:29:16 UTC**, following 11 HTTP 403 responses. No cooldown bypass or retry was attempted.

### CBIC and HSNS Cess

The [CBIC sitemap](https://cbic-gst.gov.in/sitemap.html) exposes HSNS Cess Notifications 01/2026, 02/2026 and 03/2026. All three are already present as downloaded records in the live manifest:

- Notification 01/2026-HSNS Cess, G.S.R. 2(E), 1 January 2026 — principal Rules, effective 1 February 2026.
- Notification 02/2026-HSNS Cess, G.S.R. 78(E), 30 January 2026 — First Amendment Rules, effective 1 February 2026.
- Notification 03/2026-HSNS Cess, G.S.R. 381(E), 20 May 2026 — Second Amendment Rules, effective on Gazette publication, 20 May 2026.

Notification 03/2026 was independently matched to its live manifest record and LFS pointer: **578,866 bytes**, SHA-256 `062a8542511a587b2c778af42ac3955591b83365c5834da095273375edb90cd7`. Its 131-byte pointer contains the matching OID and size. No duplicate was queued.

The CBIC Tax Information Portal's latest dated batch found remains 28 October 2026. Direct portal retrieval has previously timed out; the CBIC sitemap and the HSNS notification PDF text views were accessible in web research. CBIC's [terms](https://cbic-gst.gov.in/terms.html) permit direct links but do not grant a general reproduction licence; permission holds remain in force where applicable.

### eGazette

The 4 November weekly issue candidates remain in the queue:

- `CG-DL-W-04112026-277634`
- `CG-DL-W-04112026-277635` (issue date shown as 31 October)

The index entries do not resolve a direct PDF binary or establish tax relevance. The current web open of [Recent Uploads](https://egazette.gov.in/RecentUploads.aspx?Category=5) was unavailable. No title-only classification was made.

Eight previously attempted eGazette candidates remain under per-item cooldown until **5 November 2026, 06:19:04–06:19:23 UTC**. The earlier strict-TLS listing discovery in Actions #676 is not evidence that current direct binary retrieval works.

### DGTR — 4 November proceedings

The official [DGTR listing](https://dgtr.gov.in/en) now shows seven 4 November records already present in the live queue. Six direct PDF text views were accessible and identity-checked at the document-text level; one Montelukast PDF text view remained inaccessible. These are not raw binary or LFS verifications. All seven remain permission-held under DGTR website policy; no PDF bytes were ingested.

| Candidate | First-page/text-view identity | Legal character |
|---|---|---|
| Soda Ash final findings, F. No. 22/01/2026-DGTR, Case QR(OI)-001/2026 | 66-page non-confidential final findings; PDF says “Dated: November, 2026”; listing date 4 November | Substantive safeguard QR finding/recommendation, not an operative Central Government QR notification. The document itself says the recommendation may be given effect by the Central Government under section 9A(1) read with Rule 10. |
| Caprolactam, F. No. 6/52/2026-DGTR, SETU AD/OI/052/2026 | Dated 4 November; PUC/PCN methodology; questionnaire deadline 25 November | Procedural anti-dumping investigation document; no duty imposed. |
| 6-Amino Penicillanic Acid (6-APA), F. No. 6/58/2026-DGTR | Dated 4 November; scope/PCN clarification; questionnaire deadline extended to 22 November | Procedural investigation communication. |
| Penicillin G, F. No. 6/56/2026-DGTR | Dated 4 November; scope/PCN clarification; questionnaire deadline extended to 22 November | Procedural investigation communication. |
| Plain Copper Tubes and Pipes, F. No. 7/27/2026-DGTR, Case CVD (SSR) 001/2026 | Dated 4 November; questionnaire deadline extended to 29 November | Procedural sunset-review communication. |
| Pentaerythritol, F. No. 6/61/2026-DGTR, SETU AD/OI/062/2026 | Dated 4 November; PUC/PCN methodology | Procedural anti-dumping investigation communication. |
| Montelukast Sodium | Listed 4 November; direct PDF text view inaccessible in this check | Procedural clarification/extension candidate; first-page identity still pending. |

Official PDF text views checked:

- [Soda Ash final findings](https://dgtr.gov.in/sites/default/files/2026-11/NCV_English_Soda%20Ash%20FF.pdf)
- [Caprolactam PUC/PCN](https://dgtr.gov.in/sites/default/files/2026-11/PUC%20PCN%20Caprolactam.pdf)
- [6-APA clarification](https://dgtr.gov.in/sites/default/files/2026-11/Letter%20regarding%20clarification%20of%20PUC_PCN%20and%20extension%20of%20time%20for%20QR%20filing_6APA.pdf)
- [Penicillin G clarification](https://dgtr.gov.in/sites/default/files/2026-11/Letter%20regarding%20clarification%20of%20PUC_PCN%20and%20extension%20of%20time%20for%20QR%20filing_PENG.pdf)
- [Copper Tubes extension](https://dgtr.gov.in/sites/default/files/2026-11/Extension_Copper%20Tubes_Plain.pdf)
- [Pentaerythritol PUC/PCN notice](https://dgtr.gov.in/sites/default/files/2026-11/Pentaerythritol_PUC_PCN_Notice.pdf)

The Caprolactam candidate was added to main by the intervening repository update and was already queued at this checkpoint. The separate DGTR interview result for Young Professional/Associate was excluded from the tax-law queue as out of scope.

### GST Council and courts/tribunals

- GST Council: 57th-meeting recommendations/FAQ remain the latest visible materials. Recommendations are nonbinding until implemented by operative instruments. The [copyright policy](https://www.gstcouncil.gov.in/copyright-policy) remains relevant to reproduction holds.
- GSTAT: four runner-side strict-TLS failures affected `/announcements`, `/Whats-new`, `/explore-service` and `/orders`. BharatKosh circular listing/detail dates remain inconsistent (4 November vs 3 November); attachment unresolved.
- Supreme Court: no new substantive tax judgment verified; current 4 November homepage material was procedural.
- ITAT: current updates are cause/revised cause lists and pronouncement schedules; no individual judgment body verified.
- CESTAT: case-law search remains CAPTCHA-gated; no bypass attempted.

## Actions #679 — actual workflow result

[Actions #679](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41839788983) was a **manual dispatch**, not a scheduled run. Its workflow conclusion was success, but it made no download attempts.

| Metric | Actual result |
|---|---:|
| Attempts | 0 |
| Failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 303 |
| Per-item retry cooldown skips | 9 |
| Source cooldown skips | 0 |
| Priority LFS verification step | Success |
| Pending queue at workflow summary | 373 |

Runner errors recorded in the job log:

- Four strict-TLS certificate failures on GSTAT: `gstat.gov.in/announcements`, `/Whats-new`, `/explore-service`, `/orders`.
- Four DGTR catalogue-node timeouts: `/en/node/810?blink=9322`, `/en/node/1832?blink=9316`, `/en/node/1834?blink=9326`, `/en/node/908?blink=9320`.

The manifest's last workflow summary is timestamped **13:45:46 UTC** and accurately reports 373 queued entries at that run, zero attempts, zero new files, zero bytes and zero failures. The live queue was subsequently corrected to 372; the manifest summary remains a historical snapshot of Actions #679 and was not rewritten as though the workflow had run again.

## Queue integrity correction

The live queue had 373 unique candidate IDs but its stored `unique_candidate_count` was 371. One record was an interview result for a DGTR legal-discipline recruitment exercise, not a tax-law instrument, trade-remedy determination or substantive adjudication. It was removed from the ingestion queue.

Post-update verification:

- Queue records: **372**
- Unique non-empty IDs: **372**
- Duplicate IDs: **0**
- Missing IDs: **0**
- Candidates with PDF URLs: **251**
- Candidates without PDF URLs: **121**
- UTF-8 queue size: **1,343,628 bytes**
- Stored unique count: **372**

Queue update commit: `ff245218eee6a6cda0aff733b66f8e993625430a`.

## Live archive and LFS reconciliation

| Metric | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| Manifest-declared bytes | 1,814,974,366 |
| PDF manifest records | 2,693 |
| Downloaded PDF records | 2,692 |
| PDF-named paths in Git tree | 2,713 |

There are 20 more PDF-named tree paths than PDF manifest records. The full path/payload reconciliation is not complete.

The tree's aggregate Git LFS pointer-file sizes are **258,463,750 bytes**; this is not the actual LFS payload total. The last full LFS audit recorded 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed records. Full payload-hash reconciliation remains incomplete.

Protected notifications were rechecked against their live manifest records and pointer files:

- Notification 121/2026: 421,278-byte payload declaration; pointer OID and size match.
- DGIT(Systems) Notification 3/2026: 929,515-byte payload declaration; pointer OID and size match.

The pointers match the manifest. The underlying LFS payloads were not freshly downloaded in this checkpoint.

Notification 139/2026 remains pending. Its next eligible retry is **5 November 2026, 10:33:31 UTC**. The eGazette item retry window remains **5 November 06:19:04–06:19:23 UTC**. No retry cooldown was shortened or bypassed.

## Historical gaps still open

1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 version history.
3. Finance Acts, Bills and memoranda by year, especially 2010–2014.
4. Original CGST, IGST, UTGST and Compensation Acts, separately from consolidated texts.
5. CBIC notifications, circulars, instructions, customs and central-excise instruments.
6. DTAA/TIEA/protocol primary Gazette instruments.
7. Annual forms, schemas, validation rules and filing instructions.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

No historical catalogue family is declared complete.

## Scheduling and operational status

- The separate hourly NeuroTrom automation remains enabled with no end date.
- The repository workflow YAML declares `21 * * * *` UTC.
- Latest observed scheduled run remains #675 at 06:36:34 UTC.
- #679 was manual. Scheduled slots 07:21 through 13:21 UTC were not present in the observed run list at this checkpoint.
- Next expected repository cron slot: 14:21 UTC.
- The GitHub Actions workflow enabled-state API flag was not directly verified; the cron declaration alone does not prove uninterrupted scheduling.

## Repository changes in this checkpoint

- Queue count correction and out-of-scope recruitment exclusion: commit `ff245218eee6a6cda0aff733b66f8e993625430a`.
- Source registry live-first reconciliation: commit `193a523e43cf5a0c8dd8b37a118a6212ef1a4145`.

No manifest, workflow, PDF binary or LFS object was modified. Historical coverage remains incomplete.
