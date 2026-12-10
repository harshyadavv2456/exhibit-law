# Live-first GSTN advisory catch-up — 7 November 2026, 05:37 IST

- Checked at: 2026-11-07T00:07:42Z
- Previous live-first checkpoint: 2026-11-06T23:03:05Z
- Main at start: `d5516751b47de6b02e1ec63ed57ac28f75002fe8`
- Main tree at start: `a2f496577b801937148931d7acc55103af68b6e2` (4,184 entries; recursive tree not truncated)
- Queue blob at start: `69047f6018109e9fc1618018d3b645650d6e08d4`
- Manifest blob at start: `16b742ede75b522169d43d488f0cc4fb90cfbe0c`
- Source-registry blob at start: `6d95bf7c9efffaa3ee26c040d45c5b2042f5be2d`
- Manifest was not modified; no PDF or LFS media was added.

## Executive result

No newly published, previously unrepresented official Indian tax-law instrument or substantive judgment was confirmed after the previous checkpoint. A late-discovered cluster of seven recent GSTN advisories (reported dated 1 November and 4 November 2026) was absent from the live queue. They have been added as **metadata-only official-guidance candidates** because exact official GST Portal detail URLs were identified from explicit links, but the official pages could not be retrieved in web research.

These are not newly published since the previous check. They are recent publications missed by earlier discovery. The secondary articles were used only to resolve official URLs and identify the leads; no third-party text or media was archived.

All seven candidates have:
- blank `pdf_url`;
- blank verified `issue_date`, `publication_date` and `effective_date`;
- `primary_source_verified=false`;
- `instrument_identity_verified=false`;
- `direct_pdf_binary_verified=false`;
- `media_archived=false`;
- reproduction/terms status `terms_review_pending`;
- runner probe status `not_tested`.

## GSTN advisories added

| Advisory | Reported date | Official detail URL | Web retrieval result |
|---|---|---|---|
| 681 — FORM GST REG-01 changes | 1-Nov-2026 | https://services.gst.gov.in/services/advisoryandreleases/read/681 | HTTP 400 timeout |
| 682 — Rule 14B simplified registration | 1-Nov-2026 | https://services.gst.gov.in/services/advisoryandreleases/read/682 | HTTP 403 |
| 683 — REG-16 cancellation approval process | 1-Nov-2026 | https://services.gst.gov.in/services/advisoryandreleases/read/683 | HTTP 503 |
| 684 — TDS registration for scrap/notified goods | 1-Nov-2026 | https://services.gst.gov.in/services/advisoryandreleases/read/684 | HTTP 400 timeout |
| 685 — Composition Levy portal functionality | 1-Nov-2026 | https://services.gst.gov.in/services/advisoryandreleases/read/685 | HTTP 503 |
| 686 — GST registration amendment process | 1-Nov-2026 | https://services.gst.gov.in/services/advisoryandreleases/read/686 | HTTP 403 |
| 687 — E-Way Bill numbering formats | 4-Nov-2026 | https://www.gst.gov.in/newsandupdates/read/687 | HTTP 403 |

Secondary link-resolution evidence:
- [Advisory 681](https://a2ztaxcorp.net/gstn-issued-advisory-on-important-changes-in-form-gst-reg-01-for-gst-registration/)
- [Advisory 682](https://a2ztaxcorp.net/gstn-issued-advisory-on-simplified-registration-scheme-under-rule-14b-of-the-cgst-rules-2017/)
- [Advisory 683](https://a2ztaxcorp.net/gstn-issued-advisory-on-the-revised-process-for-approval-of-registration-cancellation-application-under-form-gst-reg-16/)
- [Advisory 684](https://a2ztaxcorp.net/gstn-issued-advisory-on-tds-registration-advisory-for-dealers-in-scrap-and-other-notified-goods/)
- [Advisory 685](https://a2ztaxcorp.net/gstn-issued-advisory-on-enhancements-related-to-composition-levy-functionality-under-gst/)
- [Advisory 686](https://a2ztaxcorp.net/gstn-issued-advisory-on-key-changes-in-the-gst-registration-amendment-process/)
- [Advisory 687](https://a2ztaxcorp.net/gstns-advisory-revision-in-e-way-bill-and-consolidated-e-way-bill-numbering-formats-w-e-f-january-01-2027/)

Advisories 681–686 are reported as operational registration/composition/TDS guidance. Advisory 687 is reported as a technical numbering-format change proposed for 1 January 2027; that date is recorded only as a reported target, not a verified statutory effective date. None is classified as an amendment or binding rule.

Related CBIC candidates already in the queue include Notification 05/2026-Central Tax, Notification 07/2026-Central Tax and Circular 257/03/2026-GST. No duplicate legal-instrument records were added.

## Official-release sweep

- Income Tax: Notification 141/2026 (instrument date 4-Nov; portal publication 6-Nov) remains queued. Notification 139/2026 remains archived.
- CBIC: Notifications 05/2026-Central Tax and 10/2026 Central/Integrated/UT Tax (Rate), and Circulars 265/11 and 266/12, were already represented. The Tax Information Portal direct route remains unresolved.
- eGazette: 7-Nov search results surfaced Road Transport Ministry items; no tax instrument was identified. The last persisted runner strict-TLS listing success was at 17:24:55Z on 6-Nov; no fresh runner probe was made.
- GST Council: latest visible 57th-meeting press-release material remains 8-Oct-2026; recommendations and FAQs are nonbinding until implemented by operative instruments.
- Supreme Court: recent tax/customs listing candidates remain represented; no new substantive order body or direct PDF was verified.
- DGTR: 6-Nov findings/procedural notices remain represented; no new candidate.
- GSTAT: BharatKosh and Reconstitution listing-date/attachment discrepancies remain unresolved.
- ITAT: visible pronouncement/cause lists are indexes, not substantive order PDFs.
- India Code: homepage returned zero parseable links.
- MEA: no new DTAA/TIEA/protocol text verified.
- CESTAT: CAPTCHA-gated; no bypass attempted.

## Latest Actions run and actual media

[Actions #807 — manual workflow dispatch](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42312896238)

- Event: `workflow_dispatch`
- Created: 6-Nov-2026 23:35:11Z
- Completed: 6-Nov-2026 23:41:01Z
- Job: `download-and-commit`, conclusion success
- Main workflow steps: all completed successfully
- Download attempts: 0
- Download failures: 0
- New verified PDFs: 0
- Actual new LFS payload bytes: 0
- Permission skips: 371
- Per-item retry-cooldown skips: 10 (eGazette and Income Tax hosts)
- Existing priority LFS objects reverified: 31
- Existing payload bytes reverified: 35,470,260 (not new uploads)
- Priority LFS verification failures: 0

The log explicitly states that no eligible download attempts were made and this was a no-progress status, not a retrieval failure. The successful workflow conclusion is not represented as new ingestion.

## Live archive snapshot

Before adding the seven metadata-only guidance candidates:
- Manifest: 2,706 records; 2,705 downloaded-status; 1 pending.
- Manifest-declared bytes: 1,815,976,514.
- Manifest last-run summary timestamp: 6-Nov-2026 23:50:32Z; it records 478 queued, 0 attempts, 0 new files, 0 failures.
- Queue: 478 unique IDs, 0 duplicates.
- Recursive Git tree: 4,184 entries, 2,715 PDF paths, not truncated.

After this queue-only update:
- Queue: 485 records; 485 unique IDs; 0 duplicates.
- Queue UTF-8 bytes: 1864131; Unicode code points: 1862413 (after the live integrity-counter correction).
- New entries have no PDF URL and add no media.
- Manifest remains unchanged at 2,706 records and 1,815,976,514 declared bytes.

Latest integrity artifact (`eval/results/integrity.json`, timestamp 23:50:57Z):
- LFS tracked objects: 2,495.
- Pointer-only documents: 0.
- Archive files on disk: 2,439.
- Payload hashes checked: 80; full hash audit: false.
- Search index: 2,430 indexed; 278 not indexed; 0 stale.
- One pending manifest file remains on disk: Titanium Dioxide Gazette 277401, whose first-page identity is unresolved.

Protected notification checks:
- Notification 121/2026: downloaded; 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: downloaded; 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.
- Notification 139/2026: archived.
- Notification 141/2026: queued only; not archived.

## Runner source health and cooldowns

Latest persisted runner portal sweep: 6-Nov-2026 23:50:16Z.
- Pages checked: 50.
- Pages responding: 36.
- Index failures: 14.
- GSTAT: 4 strict-TLS handshake failures (`SSLV3_ALERT_HANDSHAKE_FAILURE`).
- DGTR: 10 individual catalogue-node timeouts; general pages responded.
- Legacy Income Tax API: skipped under HTTP 403 cooldown until 7-Nov-2026 01:47:53Z.
- Notification 141/2026: per-item retry cooldown until 7-Nov-2026 08:46:29Z.
- The 10 item-level cooldown skips in Actions #807 included eGazette and Income Tax candidates.

The GSTN 681–687 HTTP 400/403/503 observations above are web-retrieval results only, not GitHub Actions runner tests. No TLS verification was disabled, no CAPTCHA was bypassed, and no reproduction restriction was overridden.

## Repository workflow schedule

The live workflow file still declares `21 * * * *` UTC. The latest run list shows:
- Last scheduled run: #801, created 6-Nov-2026 21:34:41Z, completed 21:40:23Z, success.
- Latest overall run: #807, manual dispatch, success.
- No scheduled run appears for the expected 22:21Z or 23:21Z slots.
- Next expected cron slot at this checkpoint: 7-Nov-2026 00:21Z.

The workflow-enabled-state API endpoint was not available through the connected reader. The successful scheduled #801 proves that the schedule executed at 21:34Z, but the missing later slots remain an operational watch item. The separate hourly automation was directly verified enabled with no end date.

## Historical gaps

Historical coverage remains incomplete:
1. Income-tax Act, 1961 original text and amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules 1962/2026.
3. Finance Acts, Bills and memoranda by year, especially 2009–2013.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC notifications, circulars, customs and central-excise instruments.
6. DTAA/TIEA/MoU texts and protocols.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments.
9. Full LFS payload/hash/path reconciliation and indexing of 278 archived documents.

No historical subject/year catalogue is declared complete.

## Write scope

This commit changes only:
- `research/download-queue.json` (seven metadata-only GSTN advisory candidates and integrity counters);
- `research/source-registry.json` (new GSTN detail-page source set and separated web/runner observations);
- `research/LATEST.md`;
- this run report.

`research/download-manifest.json`, the workflow, all PDF binaries and all LFS objects are unchanged.


## Post-write integrity reconciliation — 7 November 2026, 00:29:26 UTC

A post-commit read of the live queue found that the nested `latest_queue_integrity_check` byte/code-point counters were 91 lower than the verified blob, although the top-level queue counters and Git blob size matched. The counters were corrected and re-read in commit [a69fdd0](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/a69fdd093c5fab0e65980ca9ed025240745eb859).

Final live queue:
- Blob SHA: `291ddbf1315a5953a80aff2d6f77bfebde4bb484`
- UTF-8 bytes: 1,864,131
- Unicode code points: 1,862,413
- Records / unique IDs: 485 / 485
- Duplicate IDs: 0

The manifest blob remained unchanged (`16b742ede75b522169d43d488f0cc4fb90cfbe0c`). No PDF binary or LFS object was changed.
