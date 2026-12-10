# NeuroTrom Tax-Law Collector — hourly live-first report

**Run time:** 2 December 2026, 00:36 IST  
**Repository:** [NeuroTrom-legal](https://github.com/harshyadavv2456/NeuroTrom-legal)  
**Starting main:** `30335800741fe92ebe5a8a62d964bce076c5fea6`

## Executive result

No newly verified statutory tax instrument or signed substantive tax judgment was added in this run. The most recent successful collector workflow, run [#1046](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46716464031), completed successfully but made **zero eligible download attempts**. Its successful conclusion must not be interpreted as ingestion progress.

The current web recheck found no newer CBDT, CBIC or GST Council statutory update than the latest entries visible on their official portals. The official Income Tax Department page still shows 6 November 2026 as its latest dated update; CBIC Tax Information Portal shows 28 October 2026; GST Council press-release listing shows the 57th-meeting recommendations dated 8 October 2026. DGTR does list two 1 December publications, and the Supreme Court Latest Orders page shows 1 December tax/revenue listings. These are treated below according to their actual legal status, not as automatically enacted law or archived judgments.

## New-release discovery captured by workflow run #1046

Run #1046 was a **manual `workflow_dispatch`**, started 1 December 2026 18:35:07Z and completed 18:39:50Z (00:05–00:09 IST on 2 December). It fetched live main before discovery and committed queue changes.

### Official DGTR publications

Two 1 December 2026 items were discovered from the official DGTR site and added to the queue:

1. **Sublimation Paper anti-dumping investigation — Final Findings.** This is a DGTR final finding/recommendation, not itself the Customs duty-imposition notification.
2. **Isopropyl Alcohol anti-dumping investigation — letter regarding a meeting to discuss PUC and PCNs.** This is a procedural proceeding document, not a duty notification.

Both records mark the official source as verified, but both also explicitly require prior written permission for reproduction under the DGTR website policy. Direct linking is permitted. Their PDFs were not archived; they remain pending permission or an exact separately verified Official Gazette copy.

Official source: https://www.dgtr.gov.in/en

### Supreme Court listing candidates

The official Supreme Court homepage and Latest Orders index were checked. The discovery script examined 15 tax/revenue listing candidates and added 14 metadata-only candidates. **Zero direct official PDF URLs were resolved and zero judgments/orders were archived by that discovery step.**

Higher-priority examples include:

- Commissioner of Income Tax-2 v. Punjabi Co-operative House Building Society Ltd. — C.A. 3266/2016; Diary 1977/2016; order listing dated 1 December 2026.
- Deputy Commissioner of Income Tax, Circle 1(4) v. Sunil Kumar Sharma — Diary 25123/2024.
- Narayan Rao Hebri v. Assistant Commissioner of Income Tax — SLP(C) 23138/2026; Diary 30618/2026.
- Directorate General of GST Intelligence v. Jai Kumar Aggarwal — SLP(Crl) 15400/2026; Diary 41408/2026.
- Principal Commissioner/Commissioner of Customs (Export) v. Mahajan Fabrics Pvt. Ltd. — C.A. 12696/2025; Diary 43191/2025.
- Nagaur Mukundgarh Highways Pvt. Ltd. v. CBIC — SLP(C) 33242/2026; Diary 52716/2026.
- Ernst & Young U.S. LLP v. Commissioner of Income Tax — SLP(C) 36320/2026; Diary 56993/2026.

These are **listing metadata only**. The queue correctly leaves `pdf_url` empty and substantive classification pending; the court-specific reproduction terms review is also pending. A listing entry is not proof of a signed order, its disposition, or a merits judgment.

Official source: https://www.sci.gov.in/latest-orders/

### eGazette issue-level candidates

The runner's strict-TLS eGazette discovery added two weekly issue-level scope-review candidates:

- CG-DL-W-01122026-278336
- CG-DL-W-01122026-278337

The homepage identified them as multi-ministry/multi-subject weekly issues. They are **not tax-law instruments** until their contents are inspected and constituent tax/treaty items, if any, are separately identified. Their records remain scope-review candidates with no PDF URL or inferred effective date.

The eGazette listing check reported `strict_verified_tls`. This establishes that the listing host responded with verified TLS during this runner pass; it does not establish that every direct Gazette PDF endpoint is currently retrievable or identity-valid.

Official source: https://egazette.gov.in/

## Latest Actions run — actual workflow evidence

[Actions run #1046](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46716464031)

- Event: `workflow_dispatch` (manual), not `schedule`
- Workflow conclusion: `success`
- All 19 listed job steps completed successfully.
- Official portal discovery: 60 pages checked; 2 new direct-document candidates queued; 2 existing candidates enriched; 6 index failures.
- Supreme Court discovery: 15 candidates examined; 14 new metadata-only candidates added; 0 direct PDF URLs resolved.
- eGazette discovery: 2 new issue candidates queued; 1 already-queued item skipped; strict TLS verified.
- Priority LFS audit: 33 existing objects fetched and verified; **36,369,157 actual bytes read and hash/identity checked**; 0 media/first-page failures; 2 constituent-instrument mappings pending; 1 explicit identity recheck pending and not counted as verified.
- Ingestion summary: **0 attempted, 0 new PDFs, 0 new bytes, 0 failures, 937 permission skips, 4 per-item retry-cooldown skips, 1,072 remaining queue entries.**
- The 4 per-item cooldown hosts were `egazette.gov.in`, `www.naa.gov.in`, and `www.sci.gov.in`. The 937 permission skips were retained; no permission guard was bypassed.
- Because no eligible candidate was attempted, the successful workflow conclusion represents a completed no-progress run, not a successful ingestion batch.

The run's queue update was committed as `30335800741fe92ebe5a8a62d964bce076c5fea6` (message: “Update official-source queue and verified archive metadata”; one file changed: `research/download-queue.json`).

## Live repository and queue/manifest cross-check

**Current main:** `30335800741fe92ebe5a8a62d964bce076c5fea6`

Current live blob SHAs:

- `research/download-queue.json`: `56f6a93ba0ff7afc4e7c11031f144927ef7d43db`
- `research/download-manifest.json`: `112f004e24afe797c43fa0ffde008b11fba70928`
- `research/source-registry.json`: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`
- `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

### Queue

- Live queue blob timestamp: 1 December 2026 18:39:43Z.
- Pending entries: **1,072**.
- The queue contains the two DGTR items, 14 new Supreme Court metadata candidates and two eGazette issue-level scope-review candidates described above.
- The canonical queue was already updated by run #1046; this report does not rewrite it.

### Manifest

The live manifest blob is **stale relative to run #1046**: `updated_at_utc` and `last_run_summary.time_utc` are both 1 December 2026 04:20:05Z. Its embedded summary is from the earlier #1045 attempt, not #1046. Do not use that stale summary as the latest run result.

Current manifest contents parse to:

- 2,716 records
- 2,714 unique document IDs (two duplicate-ID groups remain)
- 2,715 records with status `downloaded`
- 1 record with status `pending_identity_verification`
- Sum of `bytes` across downloaded records: **1,819,847,426**
- Including the pending identity record's declared 821,868 bytes: **1,820,669,294 manifest-declared bytes**

The downloaded records comprise 2,448 `documents/official` records (2,437 PDFs and 11 JSON schemas) and 267 legacy `archive/colab-v2.2` records.

### Git tree / LFS pointer reconciliation

The live recursive tree contains 2,439 PDF paths under `documents/official`. Their Git blobs are LFS pointer text files (129–133 Git-blob bytes each), totalling **319,680 Git-tree pointer bytes**. This is not the size of the underlying PDF payloads.

The pointer/path crosswalk explains the 2-path difference against the 2,437 downloaded official PDF manifest records:

- 2,437 official PDF manifest records have 2,436 distinct SHA-256 values (one duplicate-content record).
- One additional pointer path is a duplicate alias for the already manifest-listed Finance Act, 2025 object: OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`, declared size 1,280,178 bytes.
- One additional pointer path is the already-known Titanium Dioxide Gazette candidate: OID `0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84`, declared size 821,868 bytes. It remains `pending_identity_verification` because first-page identity checks previously failed. Do not count it as archived/verified.
- All 2,715 downloaded manifest paths exist in the current Git tree. The pending Titanium Dioxide path also exists. This path-presence check does not independently fetch every LFS object.

The 33 priority objects verified by run #1046 are the only LFS payloads independently fetched and verified in that run (36,369,157 bytes). **Actual total LFS payload bytes have not been fully reconciled.** Manifest bytes and pointer-declared sizes must not be reported as a complete LFS media audit.

## Source-host observations from the runner

Responded during the #1046 runner pass:

- `egazette.gov.in` — listing fetched with strict TLS verification.
- `www.incometax.gov.in` — latest news, downloads and related portal pages responded.
- `cbic-gst.gov.in`, `courier.cbic.gov.in`, `jawaharcustoms.gov.in` — responded.
- `gstcouncil.gov.in` and `www.gstcouncil.gov.in` — responded.
- `dgtr.gov.in`, `www.dgtr.gov.in`, `www.setu.dgtr.gov.in` — responded; `www.dgtr.gov.in/contact-us` timed out.
- `www.sci.gov.in` — homepage and Latest Orders index responded.
- `indiacode.gov.in` — homepage responded but exposed zero links in that crawl.

Failures/cooldowns:

- `gstat.gov.in`: four listing endpoints failed with `SSL: CERTIFICATE_VERIFY_FAILED` / unable to get local issuer certificate. TLS verification was not disabled.
- `wm.incometaxindia.gov.in` RSS: HTTP 403.
- `www.incometaxindia.gov.in` headless API: skipped under manual source cooldown until `2026-12-02T04:18:36Z`.
- Specific eGazette, NAA and SCI items were skipped under per-item retry cooldown; no repeated retry was made during the active cooldown.
- `www.naa.gov.in` was not retried in this run; earlier attempts had returned non-PDF content.

## Historical backfill and remaining gaps

No subject/year catalogue family was fully reconciled in this run. The Gazette historical backfill script queued zero new candidates; no historical PDF was newly verified or added.

Highest-value gaps remain:

1. Income-tax Act, 1961 as-enacted text and full amendment/commencement chain.
2. Income-tax Act, 2025 and Income-tax Rules, 2026, with amendments, corrigenda and commencement history.
3. Income-tax Rules, 1962 and year-wise amending notifications.
4. Finance Acts, Bills and memoranda by year, with Bills/explanatory materials kept separate from enacted law.
5. CGST, IGST, UTGST and Compensation Acts as enacted and amended; CBIC Rules, notifications, circulars, orders and corrigenda from 2017 onward.
6. Treaties, DTAA/TIEA texts, protocols and MoUs, preserving signature, entry-into-force and effective dates.
7. Annual forms, instructions, FAQs, schemas and validation rules with version/effective dates.
8. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders; metadata-only case listings are not a substitute.
9. Full manifest-to-LFS object/hash reconciliation and resolution of duplicate IDs/content and orphan/alias pointer paths.

No catalogue completeness claim is made.

## Schedule and next execution

The workflow file still contains the hourly cron `21 * * * *` (UTC). The latest observed scheduled Actions event is run #1039, created 1 December 2026 02:26:39Z. Unlike the earlier checkpoint note, this run **did allocate a runner and execute setup/tests**: checkout, Python setup and dependency installation passed, then `test_queue_official_portal_backfill.py` failed with one error and two failures:
- `test_current_official_income_tax_pdfs_are_identity_matched_but_rights_held`: `KeyError: 'official_gazette_id_source_note'`.
- `test_permission_cooldown_and_recent_retry_items_do_not_pause_history`: `AssertionError: 0 != 1`.
- `test_existing_gazette_277953_metadata_candidate_is_enriched_without_duplicate`: expected `https://egazette.gov.in/` in the candidate's source URLs, but only the Income Tax Department URL was present.

The test failure stopped the later eGazette/current-release discovery, Supreme Court discovery, historical queueing, LFS verification and ingestion steps in #1039. The later run #1046 was a manual `workflow_dispatch`, not a scheduled event. The latest 10 scheduled-run records still show #1039 as the most recent scheduled event; observed schedule events are irregular despite the hourly cron declaration. The separate hourly monitoring automation is currently executing and remains enabled; no automation was disabled. The repository workflow's enabled-state API flag was not directly verified.

## Official source links

- Income Tax Department: https://www.incometax.gov.in/iec/foportal/
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/
- GST Council press releases: https://www.gstcouncil.gov.in/press-release
- DGTR: https://www.dgtr.gov.in/en
- Supreme Court Latest Orders: https://www.sci.gov.in/latest-orders/
- eGazette: https://egazette.gov.in/
