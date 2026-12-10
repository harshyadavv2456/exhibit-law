# Live-first official-release and archive-integrity checkpoint — 5 November 2026, 04:40 IST

## Executive result

- New primary-verified tax-law instruments: **0**.
- New individually verified substantive tax judgments: **0**.
- New queue IDs: **0**.
- New verified PDFs: **0**.
- Actual new LFS payload bytes: **0**.
- Latest live queue-side portal discovery record: 40 pages checked at 2026-11-04 22:37:42 UTC; zero new candidates; 7 index failures (4 GSTAT TLS failures and 3 DGTR timeouts).
- Latest inspectable Actions execution remains scheduled run [#699](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41920856483). Its job log was independently fetched and confirms zero download attempts, zero failures, zero new PDFs and zero new LFS bytes.
- Separate hourly automation was privately checked and remains enabled, hourly, with no end date.

## 1. Live repository state

Repository default branch: `main`. Latest visible repository commit from the authenticated recent-commit search: `783c391b068d1806062c86f9b9383a7c9bfba392` (created 2026-11-04 22:38:16 UTC; queue metadata update). The target files were fetched from `main` and their current blob SHAs are:

| Path | Blob SHA |
|---|---|
| `research/download-queue.json` | `7634630ded04e05a80bef1e69ca24dbcbed6264d` |
| `research/download-manifest.json` | `ab8c609b5516a6d844ce8cea2196b07f755fa0ed` |
| `research/source-registry.json` | `1e7a33963606c7cac952e698fea6e944c21cb342` |
| `research/LATEST.md` | `ea004c4b11b70730c2670a9dc0e444221db39a9b` |
| `research/COVERAGE.md` | `063432cc505114c89bb73270adcd533cd8d05ff4` |
| `research/backfill-plan.md` | `82e1bb83c49a01f7bc87fc3bbd239a572789341a` |
| `.github/workflows/ingest-official-pdfs.yml` | `a22d9ce90950876d916e6e5de9695d65ccb3a2fa` |

The current connector exposes file/blob/commit operations but no recursive tree-list operation or direct branch-ref lookup. The last full recursive tree enumeration in the 03:34 IST checkpoint had 4,123 entries and was untruncated. The latest visible commit changes the existing queue file only; a new tree enumeration was not possible in this run. Do not treat the older tree count as a fresh enumeration.

## 2. Current official-release discovery

No new primary-verified tax-law instrument or substantive tax judgment was identified since the previous successful check.

- **Income Tax Department:** the official Latest News page still shows 03-Nov-2026 as the latest dated item: CBDT Notification 139/2026, G.S.R. 961(E), dated 30-Oct-2026. No 05-Nov release appears. [Official Latest News](https://www.incometax.gov.in/iec/foportal/latest-news)
- **CBIC:** the Tax Information Portal search result still shows 28-Oct-2026 as the latest dated batch, including Notification 10/2026-Central Tax (Rate). Direct page open returned HTTP 502 in this web check. [Official portal](https://taxinformation.cbic.gov.in/)
- **GST Council:** the press-release index still lists only the 57th-meeting recommendations dated 08-Oct-2026. Those recommendations are nonbinding until implemented through operative instruments. [Official press releases](https://www.gstcouncil.gov.in/press-release)
- **DGTR SETU:** the current official Notifications table confirms existing 04-Nov rows for Caprolactam AD/OI/052/2026, Soda Ash QR/OI/001/2026 final findings, Pentaerythritol AD/OI/062/2026 and Copper Tubes/Pipes CVD/SSR/001/2026; Copolymer Polyol AD/OI/067/2026 is dated 02-Nov. All are already queued. Future-dated 06–08 Nov rows were not treated as already published. These remain procedural/finding documents, not operative customs-duty imposition notifications. [Official SETU Notifications](https://www.setu.dgtr.gov.in/Notifications)
- **ITAT:** current visible updates are cause lists, revised cause lists and pronouncement schedules; no new individually verified substantive order was found. [ITAT What's New](https://itat.gov.in/page/whatsnew)
- **Delhi High Court:** the official Latest Judgments table still shows CUSAA 92/2025 (Commissioner of Customs (Export) v. G.D. Manglam Exim/Welldone Exim) dated 04-Nov-2026. This is the previously identified metadata-only watchlist item, not a new item since the last check. No PDF was fetched because the Court's stated terms restrict systematic downloading/storage for database creation and require prior written permission. [Official Latest Judgments](https://delhihighcourt.nic.in/web/hi/judgement/fetch-data)
- **Supreme Court:** no new substantive tax judgment was individually identity-verified.
- **eGazette:** direct homepage open timed out; Gazette 277657 and 277668 remain unresolved metadata leads, not verified instruments or media.
- **GSTAT:** current web open returned HTTP 502; Actions runner history records strict-TLS certificate failures. No TLS bypass.
- **CESTAT:** case-law search remains CAPTCHA-gated; no bypass.

## 3. Latest queue-side discovery record

The live queue's `portal_discovery_summary` was updated at **2026-11-04 22:37:42 UTC**:

- Pages checked: 40.
- New candidates queued: 0.
- Index failures: 7.
- GSTAT strict-TLS failures (4): `/announcements`, `/Whats-new`, `/explore-service`, `/orders`; error: `CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate`.
- DGTR timeouts (3): nodes 1832, 1834 and 908.
- Headless API checked; no failure sample was recorded in this queue-side summary.

This later queue-side observation has no exposed Actions run ID or job log in the available connector. It is not attributed to Actions #699.

Current queue:
- **380 records / 380 unique IDs**.
- 251 candidates with `pdf_url`.
- 129 candidates without `pdf_url`.
- Zero duplicate IDs and zero missing IDs.
- Queue blob SHA: `7634630ded04e05a80bef1e69ca24dbcbed6264d`.
- Queue updated at 2026-11-04 22:37:42 UTC.

## 4. Actions #699 — independently inspected job log

[GitHub Actions #699](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41920856483) was a scheduled execution, created 2026-11-04 21:57:22 UTC and completed 22:04:11 UTC. The job was successful, but it made no download attempts.

| Metric | Actual result |
|---|---:|
| Portal pages checked | 40 |
| Index failures | 8 |
| GSTAT strict-TLS failures | 4 |
| DGTR catalogue timeouts | 4 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 309 |
| Per-item retry-cooldown skips | 9 |
| Source-cooldown skips | 0 |
| Existing priority PDFs verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media/first-page failures | 0 |
| Constituent-instrument mappings pending | 2 |
| Explicit identity rechecks pending | 1 |

The 34,807,855 bytes are existing LFS payloads reverified, not new uploads. The log's post-run summary reports 380 queue entries still pending. A successful workflow conclusion is not ingestion progress when there are zero attempts.

## 5. Live archive and protected records

Manifest:
- Records: **2,704**.
- Downloaded: **2,703**.
- Pending: **1**.
- Manifest-declared bytes: **1,814,974,366**.
- Downloaded-record declared bytes: **1,814,152,498**.
- The sole pending manifest record is Titanium Dioxide Gazette 277401, 821,868 declared bytes, status `pending_identity_verification`.
- Manifest blob SHA: `ab8c609b5516a6d844ce8cea2196b07f755fa0ed`; manifest updated at 2026-11-04 15:20:55 UTC. Its embedded run summary is stale and still reports 373 queue entries. No timestamp-only manifest update was made.

Protected Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 were checked against the live manifest and their actual LFS pointer files, and both were among the payloads reverified by Actions #699:

| Document | Payload bytes | SHA-256 | Pointer blob SHA |
|---|---:|---|---|
| Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | `cd61e18ad863141661ab7238091f61e42a061fd5` |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | `3bc7db17bcd420a878545d2899ceeaee2df54d09` |

Both pointer files are 131 bytes and their `oid`/size match the manifest. Neither was requeued.

CBDT Notification 139/2026 remains queued, status `pending_lfs_ingestion_and_pointer_validation`, with its official PDF URL resolved. Its previous sandbox verification recorded 320,031 bytes and SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`; that is not an archive claim. Last attempt: 04-Nov 10:33:31 UTC. Next eligible retry: **05-Nov 10:33:31 UTC (16:03:31 IST)**. The cooldown is not yet expired at this checkpoint.

## 6. Historical backfill

No new historical candidates or PDF media were added in this interval. The six Finance Bill/direct-tax chapter candidates from 2009–2013 remain queued as Bill-stage/explanatory components, not enacted Acts. Each has `candidate_pdf_url` only, blank `pdf_url`, `permission_granted=false`, and `terms_review_pending`:

1. Finance (No. 2) Bill, 2009 — Chapter III, Direct Taxes.
2. Explanatory Memorandum to Finance (No. 2) Bill, 2009 — Part 1, Direct Taxes.
3. Finance Bill, 2010 — Chapter III, Direct Taxes.
4. Finance Bill, 2011 — Chapter III, Direct Taxes.
5. Finance Bill, 2012 — Chapter III, Direct Taxes.
6. Finance Bill, 2013 — Chapter III, Direct Taxes.

No binaries were downloaded. Rights/terms remain unresolved for the official Budget archive.

Highest-value remaining gaps:
1. Original/as-enacted Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Year-wise enacted Finance Acts, Bills and memoranda.
4. Original CGST, IGST, UTGST and GST Compensation Acts and post-2017 amendments.
5. CBIC GST/customs/central-excise notifications, circulars, instructions and orders.
6. DTAA/TIEA/MoU treaty texts and protocols.
7. Annual forms, schemas, validation rules and filing instructions.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders, subject to source permissions.
9. Full LFS pointer/payload SHA-256/path-to-manifest crosswalk and legacy raw Git PDF reconciliation.

Historical coverage is not complete.

## 7. Scheduling and limitations

- Separate NeuroTrom automation was privately checked: `is_enabled=true`, hourly schedule, no end date; current run is in progress. No schedule changes.
- Repository workflow YAML still declares `21 * * * *` UTC. Latest inspectable scheduled Actions run is #699. The workflow's enabled-state API flag and a newer Actions run listing are not exposed by the available connector.
- The latest full tree enumeration available is the prior 03:34 IST checkpoint (4,123 entries, untruncated). The current connector does not expose a tree-list or direct ref endpoint, so no new tree SHA/count is claimed.
- No repository write was blocked in this checkpoint.

**Media delta: 0 newly verified PDFs; 0 actual new LFS bytes.** No queue or manifest changes were needed; the queue's own latest discovery summary already records the current 22:37:42 UTC check.
