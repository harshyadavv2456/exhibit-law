# NeuroTrom live-first tax-law collector — 14 November 2026, 22:10:50 UTC

## Discovery window and result

Previous successful source checkpoint: **2026-11-14 21:12:04 UTC**. This pass checked official publication surfaces through **22:10:50 UTC**.

- Newly verified binding tax-law instruments: **0**.
- New dated statutory guidance versions: **0**.
- New signed substantive tax-decision/order bodies: **0**.
- New official index leads: **3** — weekly Gazette issues **CG-DL-W-14112026-277905**, **277906** and **277907**, all listed on 14-Nov-2026.
- New queue IDs: **3**, added idempotently as **unclassified issue-level scope-review candidates only**. The official homepage describes the weekly issues as containing multiple ministries and subjects. Their constituent instruments are not identified in the accessible listing; they are not classified as tax law.
- New verified PDF binaries: **0**.
- Actual LFS payload bytes added this run: **0**.
- Collector download attempts/failures: **0 / 0** because no Actions runner was allocated.

The three issue candidates retain blank `pdf_url`, no guessed Gazette-ID-derived path, `official_pdf_url_resolved=false`, `instrument_identity_verified=false`, `direct_pdf_binary_verified=false`, and `collection_permission=terms_review_pending`. Catalogue size labels (0.81 MB, 2.58 MB and 1.38 MB) are not actual PDF byte counts. Any tax or treaty instrument found inside an issue must be queued separately after the issue is lawfully accessible and inspected.

Visible 14-Nov extraordinary Gazette rows were road/rail, BIS and TRAI matters; no tax-law instrument was identified from the displayed subjects. The 13-Nov Ministry of Finance candidates 277892, 277893 and 277899 remain existing metadata-only queue items; none was promoted to media.

## Official-source checks

- **Income Tax Department e-Filing:** the latest dated statutory entries remain Notification 141/2026 (instrument date 04-Nov-2026; listed 06-Nov-2026; effective 01-Apr-2026) and Notification 139/2026 (instrument date 30-Oct-2026; listed 03-Nov-2026). The 27-Oct Seventh Amendment Rules item remains a proposal, not notified Rules. [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news)
- **CBIC-GST:** the visible “What's New” list remains HSNS Notifications 03/2026, 02/2026 and 01/2026, Advisory 09/2026 and HSNS Act No. 35 of 2025; these are already represented in the manifest/queue. [CBIC-GST](https://cbic-gst.gov.in/)
- **CBIC Tax Information Portal:** the visible latest rate-notification entries remain dated 28-Oct-2026, including 10/2026-Central Tax (Rate), 10/2026-Integrated Tax (Rate), 10/2026-UT Tax (Rate) and 09/2026-Central Tax (Rate). The search surface responded, but direct page/binary retrieval was not verified; earlier direct retrieval timed out/returned 502. [Tax Information Portal](https://taxinformation.cbic.gov.in/)
- **GST Council:** the Press Release page lists only the 57th Meeting recommendations dated 08-Oct-2026. Those recommendations are nonbinding until implemented through operative instruments. [Press releases](https://www.gstcouncil.gov.in/press-release)
- **eGazette:** the official homepage lists the three new weekly issues above. No constituent tax instrument or direct PDF URL was exposed. Direct PDF access remains unavailable; the prior GitHub Actions runner certificate-verification failure is unresolved. [Official eGazette](https://egazette.gov.in/)
- **Supreme Court:** the latest-orders page timed out in this pass. The preceding official listing check showed the latest visible order dated 05-Nov-2026, without an established tax nexus; no new signed tax-order body was verified. [Latest orders](https://www.sci.gov.in/latest-orders/)
- **ITAT:** the direct notice-board page timed out. Search surfaces show pronouncement/cause lists and administrative notices, not signed individual substantive decision bodies. [Notice board](https://itat.gov.in/judicial/notice_board)
- **CESTAT:** the official final-order detail/search page responded but requires a CAPTCHA. No CAPTCHA bypass was attempted and no new order body was verified. [Final-order search](https://cestat.gov.in/final-order-status)
- **GSTAT:** the Delhi page timed out; search surfaces show statistics/navigation rather than an individual signed decision body. [GSTAT](https://www.gstat.gov.in/delhi)
- **Legacy Income Tax Department host:** the existing manual cooldown for `www.incometaxindia.gov.in` remains active until **2026-11-15 04:20:21 UTC** after 11 HTTP 403 responses. It was not retried.

Web research reached the e-Filing, CBIC-GST, GST Council and CESTAT surfaces; eGazette and the CBIC Tax Information Portal were visible only as listing/search surfaces for this purpose; Supreme Court, ITAT and GSTAT direct opens timed out or were unavailable as described. **No runner-side host test occurred**, so none of these web observations is evidence of GitHub Actions runner reachability.

## Live repository state and integrity crosswalk

Main at run start: `151b8eed7d92b572b5f1b4d7b25b3394be368511`; root tree SHA: `e0f793f25f75ddfedf670dcb7c2ec638315eb49f`; 4,385 tree entries.

### Queue

- **937 records / 937 unique IDs / 0 duplicate IDs** after adding the three issue-level candidates.
- 360 direct PDF URLs; 79 candidate PDF URLs (74 candidate-only); 503 records without either URL.
- The queue update is commit `9148eae326552bd0ad6ff7d1288f85ae3fd84fe7`; resulting queue blob SHA `46680756f13769a2b9d3da3065834b5b1043b668`.
- The JSON was compactly reserialized after a large-payload transport error; parsed records were preserved, and the UTF-8 byte-count fields were recalculated. Current queue UTF-8 size: **3,580,659 bytes**.

### Manifest

- **2,714 records / 2,712 unique document IDs**.
- 2,713 records have status `downloaded`; 1 remains `pending_identity_verification`.
- 2,703 PDF paths and 11 non-PDF schema records.
- Total manifest-declared bytes: **1,819,848,171**. This is a manifest claim, not a fresh download or full hash audit. The last manifest collector summary is timestamped 20:17:38 UTC: 934 queued, 0 attempted, 0 new files, 0 bytes, 0 collector failures, 816 permission skips and 9 item-retry-cooldown skips; it predates this discovery pass.

### PDF tree and LFS pointer crosswalk

- 2,724 PDF paths in the tree.
- 2,457 LFS pointer text files occupying **322,010 Git-tree bytes** (pointer text, not payload).
- 2,436 pointer paths match manifest records; the sum of those matched records' declared payload sizes is **1,556,439,188 bytes**. This is a manifest/pointer declaration, not a fresh LFS payload download.
- 267 ordinary-Git PDF paths occupy **258,143,183 Git bytes**.
- 21 pointer paths are not manifest-matched: one Finance Act 2025 alias and 20 sample fixtures.
- The 11 non-PDF schema records declare **5,265,800 bytes**. The prior report's 1,561,704,988-byte “LFS payload” figure included these non-PDF schema bytes; the corrected pointer-matched figure is 1,556,439,188 bytes.
- Only **33** manifest records have structured `media_verification.status=verified`, totalling **36,369,157 recorded bytes**. This is not a full LFS rehash. No full payload rehash was performed this run.

### Protected records — checked, not requeued

- **CBDT Notification 121/2026:** manifest status `downloaded`; structured media status `verified`; source and final URL are the official e-Filing PDF `https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-09/Notification-no-121-2026.pdf`; actual byte count **421,278**; first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)”; PDF signature `%PDF-`; SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The live LFS pointer text has the same OID and size.
- **DGIT(Systems) Notification No. 3 of 2026:** manifest status `downloaded`; structured media status `verified`; source and final URL are the official e-Filing PDF `https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-09/Notification-3-of-2026.pdf`; actual byte count **929,515**; first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98”; PDF signature `%PDF-`; SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The live LFS pointer text has the same OID and size.

Neither protected record was requeued. Their existing verified manifest records and pointer texts were checked; the binaries were not freshly rematerialized in this pass.

## Actions execution

- Latest observed scheduled workflow: [run #946](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43630890109), **attempt 3**.
- Attempt 3 concluded failure before visible steps; job ID **132605585622**; step list **0 steps**; job-log retrieval returned HTTP 404 `BlobNotFound`.
- No runner was allocated, the collector did not execute, and no runner-side source probes occurred. Collector attempts/failures therefore remain **0 / 0**, distinct from the three failed workflow attempts for run #946.
- The workflow file still declares hourly cron `21 * * * *` UTC and discovery-first ordering. The available GitHub reader does not expose a reliable workflow-enabled-state flag; no pause, disable or cancellation was made. The separate hourly automation remains active without an end date.

## Historical backfill — secondary workstream

No historical candidate met the binary/provenance/rights threshold in this pass. The highest-value unresolved gaps remain:

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Original Income-tax Act, 2025 text and verified version/provenance history.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2014 and the complete Finance Act, 2010 binary.
4. Income-tax Rules, 1962 and 2026, amending notifications/corrigenda, annual forms, schemas and validation versions.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU/protocol texts with signature, notification, commencement and effective dates.
7. Signed substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies, excluding cause lists, pronouncement lists and dispatch reports.
8. Full LFS payload rehash and reconciliation of the 21 unmatched pointer paths.

The Finance Act 2010 Assam-government-hosted PDF remains a source lead only: the direct open timed out in this pass; no raw binary, byte count, SHA-256 or reproduction basis was verified. Keep it pending. Coverage remains incomplete by subject and year; no catalogue family is marked complete.

## Run delta

- Queue: **+3** issue-level Gazette scope-review candidates; no tax-law classification.
- Manifest: unchanged.
- New verified PDFs: **0**.
- Actual LFS payload bytes added: **0**.
- Collector attempts/failures: **0 / 0** (no runner); Actions workflow attempts for #946: **3 failures before visible steps**.
- Repository writes in this pass: queue metadata, this report, LATEST, COVERAGE, source-registry reconciliation and correction of the prior LFS crosswalk figure; no manifest, PDF or LFS media was written.
