# Live-first official Indian tax-law check — 20 November 2026

**Discovery window:** 2026-11-19T23:36:40Z to 2026-11-20T01:04:19Z (20-Nov-2026 05:06–06:34 IST)  
**Main SHA at start:** `39b106069522e5d40ea775d58974e5723524722b`  
**Main tree SHA from branch object:** `f5d76d3025ffc6d37acef05c6b057dde57b58d93`

## Executive delta

- **New official releases verified in this window: 0.** No new candidate was added to the queue. This is a verified-zero result only for sources that could be inspected; the eGazette direct host and several specialist portals remain inaccessible, and no Actions runner was allocated.
- **New verified PDF binaries: 0. Actual LFS payload bytes added: 0.** No PDF download, first-page validation, SHA-256 computation or LFS upload occurred in this run.
- **Collector attempts: 0; document-level retrieval/validation failures: 0.** The collector did not start.
- The latest scheduled Actions run, **#982**, failed twice before runner allocation. Both attempts had `runner_id=0`, no runner name and zero workflow steps. This is an execution-capacity failure, not a PDF retrieval result.

## Live main state fetched at run start

| File | Live blob SHA |
|---|---|
| `.github/workflows/ingest-official-pdfs.yml` | `0739c35bcdef02cc511fc8e47218dba91e8b0df8` |
| `research/download-queue.json` | `d0fe32559793b7cde75752f102705a79a7269a34` |
| `research/download-manifest.json` | `7514a261c564016a93eb286f0a3d6be5cd2b01a5` |
| `research/source-registry.json` | `e31f6e207f5636cdde82376f8b139c5f5766ab60` |
| `research/COVERAGE.md` | `52e3dde1836cd1123595608c4a6f8e0121756c9d` |
| `research/backfill-plan.md` | `1b8cd7e8670d48332a269b75f1d1b3bcdc913900` |
| `research/LATEST.md` | `e9b035de3d89b270c22050f759b4a8870a5b721e` |

Queue and manifest timestamps at start were 2026-11-19T23:36:40Z and 2026-11-19T23:37:11Z respectively. Neither file nor any PDF/LFS media was changed in this check.

## Official-source discovery

| Official source | Result in this check |
|---|---|
| [Income Tax e-Filing — Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Page responded. Latest dated statutory entries visible remain Notification 141/2026 (dated 04-Nov, displayed 06-Nov) and Notification 139/2026 (dated 30-Oct, displayed 03-Nov). No newer dated release surfaced. |
| [CBIC GST portal](https://cbic-gst.gov.in/) | Homepage responded. Its visible “What’s New” items are HSNS/Central Excise advisories and notices; no newer broad GST instrument was verified. The [CBIC Tax Information notification surface](https://taxinformation.cbic.gov.in/content-page/explore-notification) timed out in the web reader. |
| [GST Council](https://gstcouncil.gov.in/) | Homepage responded. Latest substantive material visible remains the 57th Meeting recommendations and related FAQs (meeting dated 08-Oct-2026). Recommendations are nonbinding until implemented through operative legal instruments. |
| [Supreme Court — Latest Orders](https://www.sci.gov.in/latest-orders/) | Page responded. Latest visible uploads inspected were dated 19-Nov-2026, with the most recent shown at 19:49:36 IST. Existing tax/customs order listings are already represented in the queue; no 20-Nov substantive tax order body was identified. 20-Nov cause lists are not judgments. |
| [ITAT Notice Board](https://itat.gov.in/judicial/notice_board) | Page responded with 19-Nov uploads for 20-Nov pronouncement/cause lists. These are lists, not signed individual orders; no new substantive order body was verified. |
| [eGazette](https://egazette.gov.in/) | Direct open timed out. The exact [Notification 148/2026 PDF URL](https://egazette.gov.in/WriteReadData/2026/278064.pdf) was not retrievable as a raw binary. Prior Actions-side `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved. No TLS verification was weakened. |
| [MEA treaty page](https://www.mea.gov.in/indian-treaties.htm) | Direct page was not accessible in the web reader. No new DTAA/TIEA/MoU protocol surfaced in targeted search; no runner-side check occurred. |

Additional blockers carried forward: `www.incometaxindia.gov.in` remains on an active HTTP 403 cooldown until **2026-11-20T19:43:12Z** after 11 prior 403 responses and was not retried; prior `gstat.gov.in` TLS handshake failures, `jawaharcustoms.gov.in`/`dgtr.gov.in` timeouts and CESTAT CAPTCHA gating remain unresolved. No access-control bypass was attempted.

**None of the above web-reader observations is a GitHub Actions runner connectivity test.** No official host can be labelled runner-working from this run.

## Outstanding 19-Nov Gazette leads — not new in this window

- **CBDT Notification No. 148/2026, S.O. 6290(E), Gazette ID CG-DL-E-19112026-278064:** official PDF text extraction identifies the instrument, issue date 19-Nov-2026 and deemed effective date 01-Apr-2023 (AY 2023-24 onward). The exact official URL is recorded in the queue, but raw PDF bytes, `%PDF-` signature, parsed first-page identity, actual byte count, SHA-256 and LFS pointer are not verified. Reproduction-rights review remains pending. **Not archived.**
- Gazette IDs **278059** and **278062** remain official-index-only candidates with no verified exact instrument identity or direct PDF binary; keep unclassified.
- Gazette ID **278058** (“Tariff Value Notification”) and Gazette ID **278035** (CGST Amendment Rules corrigendum) remain metadata-only; no new identity or media evidence was established in this window.

## Live inventory and media crosswalk

### Queue

- **1,015 records; 1,015 unique IDs; 0 duplicate IDs.**
- Direct PDF URLs: **370**.
- Candidate PDF URLs: **103** (98 candidate-only).
- No direct or candidate PDF URL: **547**.

### Manifest

- **2,716 records; 2,714 unique document IDs; 2 duplicate IDs.**
- Status `downloaded`: **2,715**; pending identity verification: **1**.
- Manifest-declared bytes: **1,820,669,294** (downloaded-status bytes **1,819,847,426**; pending record bytes **821,868**). These are manifest claims, not a fresh archive-wide payload re-hash.

### Live tree and LFS pointer crosswalk

- PDF paths: **2,726**.
- LFS pointer-text paths: **2,459**, occupying **322,272 Git-tree bytes** (pointer text, not PDF payload).
- Ordinary Git PDF files: **267**, occupying **258,143,183 bytes**.
- Manifest-declared bytes associated with pointer paths: **1,557,260,311**; not freshly re-downloaded or re-hashed.
- Unmatched LFS pointer paths: **21**. Manifest paths missing from the live tree: **0**. Manifest PDF paths missing from the tree: **0**.
- **No full LFS payload re-hash was performed.**

### Protected notifications

The live manifest still contains Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 as downloaded. Their current LFS pointer text matches the manifest OID and size exactly:

| Record | SHA-256 / LFS OID | Declared payload size |
|---|---|---:|
| Notification 121/2026 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | 421,278 bytes |
| DGIT(Systems) Notification 3 of 2026 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | 929,515 bytes |

Neither was requeued or re-downloaded. Pointer agreement is not a fresh payload download or first-page revalidation.

## GitHub Actions execution

Workflow file still declares hourly cron `21 * * * *` UTC and runs official-source discovery before ingestion.

- Run: [#982](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44626585143) — run ID `44626585143`, scheduled event, head SHA `d6d0494b609e4b4d4a0d2690380550b3236ec07c`.
- Attempt 1: job `135921917381`, failed 2026-11-19T22:13:46Z–22:13:49Z; `runner_id=0`, blank runner name, zero steps.
- Attempt 2: job `135954230540`, failed 2026-11-19T23:14:18Z–23:14:21Z; `runner_id=0`, blank runner name, zero steps.
- Authorized log retrieval returned no log content. No checkout, source probe, collector, PDF validation, LFS transfer or commit step ran.
- **Two workflow attempts failed before runner allocation; zero collector attempts and zero document-level failures.**

No workflow schedule or automation setting was changed.

## Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act, 1961 and complete amendment, commencement and savings history.
2. Income-tax Act, 2025 as-enacted text and section-wise commencement/amendment history.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014 and the original Finance Act 2010; keep Bills/memoranda separate from enacted Acts.
4. Income-tax Rules, 1962 and 2026, including original S.O. 969(E), amending notifications, corrigenda, forms, schemas and validation rules.
5. CGST/IGST/UTGST and Compensation Acts, amendments, Rules and CBIC notifications/circulars/orders from 2017 onward.
6. DTAA/TIEA/MoU texts and protocols, with signature, entry-into-force and effective dates kept distinct.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; listings/cause lists are not judgment bodies.
8. Reconcile the 21 unmatched LFS pointers and complete an archive-wide payload re-download/re-hash.

**Historical coverage remains incomplete.** This run made no historical media progress because no Actions runner was allocated. The next runner-backed pass must first repeat live-release discovery, then resume high-value historical batches while preserving all rights and identity gates.
