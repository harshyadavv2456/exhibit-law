# Live-first official-release sweep and scheduled-run reconciliation

**Checked:** 4 November 2026, 01:49:35 IST (`2026-11-03T20:19:35Z`)  
**Discovery window:** `2026-11-03T19:10:51Z`–`2026-11-03T20:19:35Z`  
**Live main at start:** `91ebcf02b845b9b269379bf59e12317c0f8547a8`  
**Live tree at start:** `11d9df944113f8453d939c4504747aace00afdbc`

## 1. Executive result

No new primary-verified Indian tax-law instrument, substantive tax judgment or historical candidate was identified in this discovery window. No new queue ID was required. No new PDF binary was verified and no new LFS bytes were uploaded.

The current official-source checks revalidated the already-queued CBDT Notification 139/2026, the already-archived Notification 137/2026, the CBIC latest-updates index, the GST Council press-release index and the Supreme Court All Updates page.

## 2. Official-source discovery

- **Income Tax e-Filing:** The [official Latest News page](https://www.incometax.gov.in/iec/foportal/latest-news) directly shows the 03-Nov-2026 entry for CBDT Notification 139/2026, dated 30-Oct-2026. Its linked four-page PDF identifies G.S.R. 961(E), the Income-tax (Eighth Amendment) Rules, 2026, Rule 189A and Form 112A; Rule 1(2) commences the Rules on Gazette publication, 30-Oct-2026. This candidate is already in the queue, not in the manifest. Its prior separately verified 320,031-byte binary and SHA-256 are not an LFS archive. The next eligible retry remains 04-Nov-2026 09:23:34Z.
- **Income Tax e-Filing index discrepancy:** The 27-Oct row describes the Seventh Amendment Rules as proposed, but its click-through PDF identifies Notification 137/2026 and Rule 281A/Form 173A. The live manifest already contains the final Gazette 277288 record dated 19-Oct-2026, G.S.R. 901(E), effective 19-Oct, 2,070,763 bytes, SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`. No separate proposal PDF was exposed. Do not create a duplicate or change the archived Gazette classification based only on the index wording.
- **CBIC:** The [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) search result still shows 28-Oct-2026 as the latest dated update. Direct root retrieval timed out. The [CBIC-GST homepage](https://cbic-gst.gov.in/index.html) remains accessible and shows the existing HSNS Cess materials; no new instrument was verified.
- **eGazette:** Scheduled Actions #666 reached the official live listing with strict TLS and found no new eligible PDF. Direct web retrieval of Gazette 277288 timed out; listing access is not media verification.
- **GST Council:** The [official press-release index](https://www.gstcouncil.gov.in/press-release) still lists only the 57th-meeting recommendations dated 08-Oct-2026. The recommendations remain nonbinding until implemented through operative instruments. The related FAQs are already queued.
- **Supreme Court:** The [official All Updates page](https://www.sci.gov.in/all-updates/) lists 04-Nov court/listing notices and oral-mentioning material, not substantive tax judgments. No new tax judgment was verified.
- **Treaties:** No new tax treaty/protocol surfaced. The official [MEA Indian Treaties Database](https://www.mea.gov.in/treaty.htm) landing page surfaced with last-updated metadata of 10-Mar-2025; this is a catalogue-freshness limitation, not proof that no later treaty exists.
- **India Code and High Courts:** No new central tax Act or substantive tax judgment was surfaced in this search. The original/as-enacted Income-tax Act 1961 remains an unresolved historical source gap. Search indexing and stale court catalogues are not treated as proof of comprehensive absence.

## 3. Scheduled Actions audit

[Scheduled Actions run #666](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41694125196) was discovered in the live run list. It was a scheduled event, not a manual dispatch, and completed successfully.

| Metric | Actual result |
|---|---:|
| Download attempts | 0 |
| Failed attempts | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 258 |
| Per-item retry-cooldown skips | 9 |
| Existing priority PDFs reverified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |

The 34,807,855 bytes are existing payloads reverified, not new uploads. The nine per-item cooldown skips affected `egazette.gov.in` and `www.incometax.gov.in`. The 258 permission skips reflect missing or explicitly required reproduction permission; they are not download failures.

The runner's eGazette live-listing step completed with strict TLS and reached the official session URL. It found no new eligible PDF. The scheduled run's final queue count was 328.

**Scheduler observation:** Run #666 started at 18:28:18Z, 7m18s after the 18:21Z cron slot. The previous observed scheduled run was #660 at 11:00:48Z, a 7h27m30s gap between observed scheduled starts. The workflow file still declares `21 * * * *` UTC, but the repository workflow enabled-state API flag was not directly verified. Exact hourly Actions cadence is therefore not established. The separate hourly automation remains enabled with no end date.

## 4. Live repository and archive integrity

The live recursive `main` tree was fetched at the start of this run and was not truncated:

- Tree entries: **4,087**.
- PDF paths in the tree: **2,713**.
- Manifest PDF paths: **2,693**.
- Missing manifest PDF paths: **0**.
- Queue: **328** records, **328** unique IDs, **0** duplicates.
- Queue with PDF URLs: **216**; without PDF URLs: **112**.
- Queue serialized UTF-8 bytes: **1,139,859**, matching the Git tree entry size.

Manifest state:

- **2,704** records.
- **2,703** downloaded.
- **1** pending identity verification.
- **1,814,974,366** manifest-declared total bytes.
- **1,814,152,498** downloaded-record declared bytes.

The manifest's `updated_at_utc` is 19:25:34Z. That timestamp was refreshed by a later metadata/model-results commit; it does not indicate new legal media. The manifest was not changed in this run.

**Protected notifications:** Notification 121/2026 (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`) and DGIT(Systems) Notification 3/2026 (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`) remain downloaded. Their live LFS pointer OIDs and sizes match the manifest, and Actions #666 reverified the actual payloads and first pages. Neither was requeued.

**Notification 139/2026 remains queued, not archived.** Its prior separate-sandbox binary verification (320,031 bytes; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`) has no repository LFS pointer or manifest archive record. Respect its next eligible retry time, 04-Nov-2026 09:23:34Z.

The last recorded full LFS audit remains 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed documents. Full payload hash reconciliation is incomplete.

## 5. Source blockers

- CBIC Tax Information Portal: direct root timed out; search-indexed latest dated update remains 28-Oct.
- eGazette: strict-TLS live listing succeeded in Actions #666; individual direct PDF retrieval remains unresolved/cooldown-gated.
- GSTAT: four strict-TLS handshake failures in Actions #665.
- DGTR: three catalogue timeouts in Actions #665.
- CESTAT: CAPTCHA-gated search; no bypass.
- MEA treaty database: surfaced with stale last-updated metadata (10-Mar-2025); no new treaty text verified.
- Supreme Court: current 04-Nov updates are procedural listings; Chetan Sabharwal v. ACIT remains queued pending an official judgment PDF.

No TLS verification was disabled, no CAPTCHA was bypassed and no third-party PDF was archived.

## 6. Historical priorities

No new historical candidate or PDF was added in this window. The highest-value gaps remain:

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Rules 1962 and 2026, including amendment notifications and corrigenda.
3. Year-wise Finance Acts, Bills and explanatory memoranda, especially original 2010–2014 texts.
4. CGST, IGST, UTGST and Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols with commencement/effective-date reconciliation.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

No subject/year catalogue family is declared complete. `research/COVERAGE.md` and `research/backfill-plan.md` were reviewed; no substantive coverage delta justified a cosmetic edit in this run.

## 7. Repository write outcome

No queue, manifest, workflow, PDF or LFS object was changed. This checkpoint updates only the research run record and source/scheduler observations. The report and updated research files were committed together and read back from live `main`.

