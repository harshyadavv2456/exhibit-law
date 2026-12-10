# Collector checkpoint — 2 December 2026, 20:40 IST

Latest live-first report: [20:40 IST](reports/2026/12/02/20261202T2040IST-live-first-tax-law-report.md).

- New PDF since last documented scheduled checkpoint #1047: **1** (Income Tax Notification 153/2026), **219,317 actual bytes** recorded by the strict-TLS collector commit and LFS pointer. This check added **0** new PDFs/0 LFS bytes.
- Latest live manifest summary (2026-12-02T13:59:49Z): 0 attempts, 0 new files, 0 bytes archived, 0 failures; 958 permission skips, 5 item cooldown skips, 1 source cooldown skip, 1 manual cooldown skip. Queue 1,095.
- Live manifest: 2,717 records / 2,715 unique IDs / 2 duplicate IDs; 2,716 downloaded-status / 1 pending. Declared bytes 1,820,888,611; unique-content SHA sum 1,729,373,330. Manifest claims, not full LFS payload audit.
- Six 1-Dec Gazette tax/customs candidates reverified but not in canonical queue; one SCI Suncraft GST order listing uploaded 2-Dec staged metadata-only. Canonical queue additions 0. Candidate shard: [20:40 triage](download-queue-addenda/2026-12-02/20261202T2040IST-tax-law-new-release-triage.json).
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded; do not requeue.
- Subject/year catalogue families reconciled: **0**. No completeness claim.

# Collector checkpoint — 2026-12-02 03:40 IST

Latest scheduled run #1047 completed discovery, queue reconciliation, and priority LFS verification but archived 0 new PDFs and uploaded 0 new LFS bytes. Queue remains 1,072. No subject/year catalogue family was reconciled in this checkpoint. Historical coverage is explicitly incomplete; see [run report](reports/2026/12/02/20261202T0340IST-hourly-live-first-tax-law-report.md).

Current highest-priority coverage gaps: Income-tax Acts 1961/2025 as-enacted text and amendment/effective-date chains; Income-tax Rules 1962/2026 and corrigenda; year-wise Finance Acts/Bills/memoranda; post-2017 GST/CBIC Acts/Rules/notifications/circulars/orders; treaties and protocols; annual forms/instructions/FAQs/schemas/validation rules; signed substantive SC/HC/ITAT/CESTAT/GSTAT decisions; complete LFS object/hash and duplicate-ID reconciliation.

Run #1047 source blockers: 937 candidates permission-gated; 4 per-item cooldown skips; Income Tax headless discovery under manual cooldown until 2026-12-02 04:18:36 UTC. eGazette strict-TLS listing succeeded, but no new direct PDFs; Supreme Court 15 tax/revenue listing leads produced no direct PDF URLs. No TLS bypass was used.

---

# Coverage audit checkpoint — 2 December 2026, 00:36 IST

This is a live repository/LFS-pointer cross-check, **not** a subject/year catalogue reconciliation. This run reconciled **0 subject/year catalogue families**, verified **0 new PDF binaries**, and added **0 new LFS payload bytes**. The latest collector run #1046 discovered new DGTR and Supreme Court listing metadata plus two issue-level Gazette candidates; none is counted as a newly archived tax instrument or signed judgment.

The live manifest has 2,716 records / 2,714 unique document IDs (2,715 downloaded, 1 pending identity verification). Its declared bytes including the pending item total 1,820,669,294. All 2,715 downloaded manifest paths exist in the current Git tree. The tree contains 2,439 `documents/official/*.pdf` LFS pointer paths: 2,437 downloaded official PDF manifest records, one pending Titanium Dioxide identity pointer, and one duplicate Finance Act 2025 alias. The 2,437 downloaded official PDF records have 2,436 distinct SHA-256 values. Git-tree pointer-text bytes (319,680) are not underlying PDF payload bytes; only 33 existing LFS objects (36,369,157 bytes) were independently fetched and verified in run #1046. Total LFS payload reconciliation remains open.

The manifest's embedded last-run summary is stale (2026-12-01T04:20:05Z, from run #1045); use run #1046's Actions log for the latest run metrics. No completeness claim is made. Full details and exact source blockers: [2 December run report](reports/2026/12/02/20261202T0036IST-hourly-live-first-tax-law-report.md).

---

# Coverage audit checkpoint — 1 December 2026, 02:37 IST

This is a live-source checkpoint, not a catalogue reconciliation. **Zero subject/year catalogue families were newly reconciled in this run.** No historical PDF binary was verified or added. The official India Code CGST Act consolidated text as on 11-Jun-2026 (Act 12 of 2017) is already an existing historical candidate; its original as-enacted text remains a separate gap. GSTAT's E-Journal announcement (judgments through 31-Aug-2026) remains a known case-law source lead; case-level inventory and binary reconciliation are still outstanding.

Live update sources checked: eGazette, Income Tax Department/e-Filing, CBIC Tax Information Portal, GST Council, Supreme Court, ITAT and GSTAT. No new official tax-law instrument or substantive tax judgment was confirmed since 01:39 IST. Two GSTAT procedural listing dates now display 30-Nov, but the same official site shows conflicting older homepage/archive dates; no new version is inferred. See full run report: https://github.com/harshyadavv2456/NeuroTrom-legal/blob/main/research/reports/2026/12/01/20261201T0237IST-hourly-live-first-tax-law-report.md

The canonical queue, manifest and source registry were not freshly parsed because their live blobs are multi-megabyte and the authenticated file-read connector returned empty bodies. Carried-forward manifest/queue figures are not treated as verified current coverage counts. **No completeness claim is made.**

# Coverage audit update — 30 November 2026, 21:10 IST

- This run reconciled **0 subject/year catalogue families** and verified **0 new PDF binaries**. No completeness claim.
- Twelve recent Supreme Court tax/revenue order-listing candidates were added to a metadata-only shard, with one additional low-confidence revenue watch item. Signed bodies, dispositions and PDF identities remain unverified; none is counted as an archived judgment.
- Canonical queue and manifest blobs remain unchanged and their full bodies again returned empty through the authorized connector. Carried-forward snapshots only: queue 1,038; manifest 2,716 records / 2,714 unique; declared bytes 1,820,669,294. These are not fresh counts or actual LFS payload totals.
- The current tree has 2,439 PDF paths and 319,680 bytes of Git blob pointer text. Protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 pointers still match their previously recorded OIDs/sizes; this run did not re-download the underlying payloads.
- Actions run #1036 attempt 2 failed before any workflow step; no runner-side source checks or ingestion occurred. Historical catalogue work did not run.
- Highest-value gaps remain the Income-tax Acts 1961/2025 and Rules 1962/2026 amendment chains; year-wise Finance Acts/Bills/memoranda; post-2017 GST/CBIC Acts and instruments; treaty/protocol versions; annual forms/schema/validation rules; signed tax judgments; and LFS pointer/payload reconciliation.
- Coverage remains incomplete. Details: [21:10 IST run report](reports/2026/11/30/20261130T2110IST-hourly-live-first-tax-law-report.md).

---

# Coverage audit update — 29 November 2026, 20:40 IST

- This run reconciled **0 subject/year catalogue families** and verified **0 new PDF binaries**. No completeness claim.
- One official DGTR remand final-findings item (Semi-Finished Ophthalmic Lenses; DGTR dated 20-Nov, Gazette 278266 dated 28-Nov) was newly surfaced and recorded as a metadata-only candidate. DGTR reproduction permission is pending; no binary, hash, or LFS object exists.
- Canonical queue and manifest blobs remain unchanged. Their large contents were returned empty; queue/manifest counts and declared bytes are carried-forward snapshots, not freshly reconciled. Actions run #1032 attempt 3 failed before runner steps; no ingestion.
- Highest-value gaps remain the Act/Rules amendment and commencement chains, year-wise Finance Acts, GST/CBIC instruments and corrigenda, treaties, forms/schema/validation, signed tax judgments, and actual LFS pointer/object reconciliation.
- Details: [hourly run report](reports/2026/11/29/20261129T1510Z-hourly-live-first-tax-law-report.md).

---

# Coverage audit update — 29 November 2026, 16:36 IST

This update records the current live-first check only; it does not mark any subject/year catalogue complete.

- New metadata candidate discovered: DGTR Pentaerythritol second questionnaire-response extension (25-Nov-2026; deadline extended to 09-Dec-2026). Official PDF text identity was extracted, but reproduction permission is pending; no binary, hash or LFS object exists. Candidate remains in a separate addendum, not the canonical queue.
- GSTAT bench-reconstitution listing now displays 29-Nov; official archive still points to Office Order 4/2026 dated 01-Aug and the detail route timed out. Treat as listing discrepancy, not confirmed new instrument/version. BharatKosh 28-Nov listing was already staged.
- Canonical queue and manifest blob SHAs unchanged; large contents returned empty via authorized connector. Snapshot metrics remain carried forward, not freshly reconciled: queue 1,038; manifest 2,716 records / 2,714 unique / 2 duplicate; declared bytes 1,820,669,294. Actual LFS payload size is not verified.
- No new PDF binaries, manifest records or LFS payload bytes. Actions run #1032 attempt 2 and its accepted rerun failed before runner steps; no collector execution.
- Catalogue families reconciled this update: 0. Historical coverage remains incomplete. Highest-value gaps are still the Act/Rules amendment chains, annual Finance Acts, GST/CBIC instrument series, treaty versions, forms/schema, signed tax judgments and LFS pointer reconciliation.
- [Run report](reports/2026/11/29/20261129T1106Z-hourly-live-first-tax-law-report.md) · [candidate addendum](download-queue-addenda/2026-11-29/20261129T1103Z-hourly-discovery-pentaerythritol.json).

---



# Live-first coverage note — 29 November 2026, 14:35 IST

This run added a metadata-only discovery shard for five new DGTR procedural customs/trade-remedy notices dated 26–27 Nov. Gazette listing candidates 278237/278238 were previously surfaced and re-staged because they were absent from the canonical queue. The five DGTR official PDF texts were first-page identity checked, but reproduction permission is required and raw binaries/SHA-256/LFS objects were not created. The two Gazette entries remain unclassified until exact PDF first-page identity is verified. Canonical queue update did not persist; live queue remains 1,038 records. See [run report](reports/2026/11/29/20261129T0905Z-hourly-live-first-tax-law-report.md).

New verified archive PDFs / actual LFS bytes / manifest records: **0 / 0 / 0**. Manifest currently has 2,716 records, 2,714 unique IDs, 2 duplicate IDs, 2,715 downloaded-status records, and only 33 records with explicit `media_verification.status=verified`. Declared bytes are 1,820,669,294 across all records and 1,820,170,606 de-duplicated by document ID; neither is an actual LFS payload audit. The live tree contains 2,439 small pointer-like PDF Git blobs (319,680 bytes of pointer text), not the underlying LFS payload. Its latest run summary is stale at 21-Nov-2026. Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain verified and were not requeued.

No subject/year catalogue family was reconciled this run. Historical coverage remains incomplete; continue live-release monitoring first and historical gap reduction as secondary work. Do not mark a family complete without catalogue reconciliation and documented blockers.
# Live-first checkpoint — 29 November 2026, 08:34 IST / 03:04:49Z

- Official eGazette PDF text now confirms identity for Gazette 278190 (CBIC Notification 97/2026-Customs (N.T.), S.O. 6393(E)), 278212 (CBDT Notification 154/2026, S.O. 6394(E)), 278237 (Income-tax Ninth Amendment Rules, G.S.R. 1011(E)), and 278238 (CBIC Notification 98/2026-Customs (N.T.), S.O. 6428(E)). These were already staged candidates; no duplicate IDs were added.
- This is **text-index identity verification only**. Actual PDF bytes, %PDF signature, local first-page parsing, byte count, SHA-256, LFS OID and reproduction permission remain unverified; none is marked archived.
- Canonical queue and manifest blobs were re-fetched, but the connector returned empty content. Queue membership and live counts cannot be freshly parsed. Prior snapshots remain carried forward, not a fresh reconciliation.
- Latest Actions run #1031 attempt 2 and its authorized rerun both failed before any workflow steps. Logs returned Azure BlobNotFound (404); no runner execution or LFS transfer occurred.
- Catalogue families reconciled this checkpoint: **0**. The subject/year sweep and historical gaps remain open.

# Late 27-Nov official tribunal source sweep — 17:11 UTC

- GSTAT official Latest Updates currently displays **27-11-2026** beside the BharatKosh circular and bench-reconstitution/reclassification entries. Both correspond to existing queue candidates; no duplicate IDs were added. The circular's detail page has conflicting earlier listing dates, and the reconstitution announcement archive still lists 01-08-2026 with a 749 KB attachment. Treat the 27-Nov display as an index/listing refresh, not proof of a newly issued instrument or revised version; exact attachment comparison is pending.
- ITAT's official site surfaced 27-Nov pronouncement/cause lists; no substantive signed tax judgment body was verified. Routine lists are not substantive judgment corpus.
- Two eGazette candidates (278190, 278212) remain absent from the queue; the full queue update repeatedly failed with an HTTP/2 transport error. Queue remains 1,038 unique IDs. No PDF or LFS media claim.
- No historical catalogue family reconciled in this late sweep.

---

# Live-first coverage checkpoint — 27 November 2026, 22:34 IST / 2026-11-27T17:04:56Z

This checkpoint is based on the live `main` tree and full queue/manifest blob reads. It does not establish comprehensive catalogue coverage.

- Official listing candidates rechecked: Gazette IDs 278190 and 278212, both dated 27-Nov. Exact instrument text and binary media remain pending; secondary indexes identify reported Customs Notification 97/2026-Customs (N.T.) / S.O. 6393(E) and CBDT Notification 154/2026-CBDT / S.O. 6394(E). Queue update failed due connector HTTP/2 transport error and the live queue remains unchanged at 1,038 unique IDs.
- Manifest: 2,716 records / 2,714 unique / 2 duplicate / 2,715 downloaded-status / 1 pending; declared byte sum 1,820,669,294. Manifest last updated 21-Nov; declared bytes are not verified LFS payload totals.
- Newly verified PDF binaries and actual LFS bytes this run: 0 / 0. Notification 121/2026 and Notification 3 of 2026 pointer metadata matches their manifest hashes/sizes; neither was requeued.
- Workflow #1024 attempt 3 failed with logs unavailable (404 BlobNotFound); attempt 4 accepted and queued. No collector success or media transfer is evidenced.
- Source status: official eGazette listing accessible via search, direct PDFs unreadable by the web reader; CBIC portal visible but latest indexed update 28-Oct; Income Tax Department latest visible news posts 6-Nov and 3-Nov. Runner TLS/source reachability not probed.
- Historical subject/year catalogue families reconciled: 0. Highest-value gaps remain IT Act 1961 / Rules 1962 and amendment chain; Finance Acts/Bills/memoranda by year; IT Act 2025 / Rules 2026 transition; post-2017 GST Acts and CBIC instruments; treaties/protocols; annual forms/schema/validation; substantive signed tax judgments; and duplicate/unmatched LFS audit.

No subject/year family is marked complete. Coverage remains incomplete.

---

# Actions failure update — 25 November 2026, 16:42 IST

The latest Actions list showed workflow run [#1016](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45546210699), event `schedule`, latest attempt **4**. Attempts 1–4 all failed before runner assignment (`runner_id=0`, no steps). Attempts 3 and 4 were retried via the normal authenticated GitHub API; attempt 4 failed at 2026-11-25T11:21:40Z. Authorized logs returned 404 BlobNotFound and the exact platform cause is unavailable. The workflow never reached the collector; no PDF/LFS work occurred. No further retry was started in this pass.

---

# Live-first coverage audit — 25 November 2026, 16:42 IST / 2026-11-25T11:12:44Z

This checkpoint reconciles the current main tree, live queue/manifest blobs, official release indexes and exact official PDF text for three existing CBDT queue candidates.

- New official tax-law releases confirmed since the previous check: **0**; new verified PDF binaries: **0**; actual LFS bytes: **0**.
- Official Gazette PDF text verified for existing Notification 142/2026 (277953), 143/2026 (277952) and 144/2026-CBDT (277951), all dated 16-Nov-2026. Queue records already exist; no IDs added. Exact official Gazette URLs are documented in [the run report](reports/2026/11/25/20261125T1112Z-hourly-live-first-tax-law-source-audit.md). Raw binaries, runner TLS, byte/hash, LFS payload and rights checks remain pending.
- Queue: 1,038 unique IDs, 0 duplicates; stored last update 23-Nov 11:39:52Z. Manifest: 2,716 records, 2,714 unique, 2 duplicates, 2,715 downloaded-status, 1 pending; last update 21-Nov 09:35:15Z. Downloaded byte-field sum is 1,819,847,426 across records (1,819,348,738 unique), a manifest declaration only.
- Latest visible official updates: Income Tax e-Filing statutory cards 141/2026 and 139/2026 (6-Nov and 3-Nov posts); CBIC Tax Information Portal 10/2026-Central Tax (Rate), 28-Oct; GST Council 57th Meeting recommendations, 8-Oct (nonbinding until implemented). No new substantive tax judgment body verified; Supreme Court dynamic page returned no records while its search index showed 25-Nov uploads.
- Queue metadata enrichment was attempted twice via the authenticated Contents API and failed with an HTTP/2 body-read transport error; main/queue SHA remained unchanged. The run report and this coverage checkpoint preserve the source-resolution result. No repository write was blocked by a safety denial.
- Actions run listing/dispatch is unavailable through the connected GitHub functions; current run attempts/failures are unknown. Workflow YAML retains hourly cron and strict TLS.

Coverage remains incomplete. Highest-priority unreconciled families: original Income-tax Rules, 1962/S.O. 969(E) and amendment chain; annual Finance Acts/Bills/memoranda, especially 2009–2014; Income-tax Act, 2025/Rules, 2026 transition; GST Acts and post-2017 amendments; treaties/protocols; annual forms/schema/validation rules; and substantive searchable SC/HC/ITAT/CESTAT/GSTAT decisions.

---

# Live-first coverage checkpoint — 24 November 2026, approximately 19:10 IST / 2026-11-24T13:40Z

Since the previous checkpoint at 2026-11-24T12:08:05Z:

- Newly verified in-scope tax-law instruments: **0**; new verified PDF binaries: **0**; actual LFS payload bytes added: **0**; confirmed queue IDs and manifest records added: **0**.
- Official eGazette listings surfaced new 24-Nov records, but the visible Ministry of Finance item 278149 concerns an NDPS Rules alkaloid-import permission, outside tax-law scope. Gazette 278150 and 278152 remain existing unclassified metadata-only candidates. Secondary-only leads suggest CBDT Notification 151/2026 / S.O. 6350(E) and CBIC Notification 96/2026-Customs (N.T.) / S.O. 6366(E); neither identity nor PDF binary was verified from an official document in this pass.
- A third-party result describes Gazette 278148 as a possible Income-tax Act, 2025 Schedule III / section 11 Regional Air Connectivity Fund Trust notification. No matching official listing/PDF was verified; it was not added to the official index or queue.
- e-Filing Latest News still shows 06-Nov Notification 141/2026 and 03-Nov Notification 139/2026 as its latest dated statutory cards. The exact CBIC PDF lead and eGazette PDFs 278150/278152 were inaccessible through the web reader. No runner-side host probe occurred.
- ITAT's surfaced 24-Nov Mumbai cause list is marked HOLIDAY; the surfaced CESTAT item is administrative, not a merits decision. No new substantive signed tax judgment body was verified.
- Official Income Tax Department notifications from 2013–2016 continue to cite S.O.969(E), 26-Mar-1962, as the principal Income-tax Rules promulgation. The original Gazette text remains unresolved; no historical PDF was added and no subject/year family was reconciled.
- Queue blob remains b9a1c4519618373d9d3a99e660603f16ebf1cdde; last parsed count remains 1,038 unique IDs, but current content reads empty. Manifest blob remains 5a430f0357cffd7fc773a3e4df1f08ffd103b866; last parsed totals remain 2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending / 1,820,669,294 declared bytes. These are stale claims, not fresh LFS payload validation.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 pointer text/OID/size were re-fetched; neither was requeued. Underlying LFS payloads were not re-downloaded.
- Last retrievable Actions run remains #1009 (attempt 3), failed before first step; job 138113467731 has steps=null and authorized logs return 404 BlobNotFound. A newer Actions run list is unavailable through the connected GitHub tools; collector attempts are not measurable. Workflow cron remains 21 * * * * UTC with strict TLS and discovery-before-ingestion ordering.
- Detailed report: [20261124T1340Z live-first release sweep](reports/2026/11/24/20261124T1340Z-live-first-release-sweep.md). Source observations: [20261124T1340Z source-registry addendum](source-registry-addenda/20261124T1340Z-live-first-official-source-check.json).

Coverage remains incomplete. New-release monitoring remains first priority; historical backfill remains active and secondary.

---

# Live-first coverage checkpoint — 24 November 2026, 17:38 IST / 2026-11-24T12:08:05Z

Since the previous successful discovery checkpoint at 2026-11-24T10:16:27Z:

- **Additional new official instruments verified: 0.** The two already-staged eGazette listing candidates remain Gazette IDs 278150 and 278152, each exactly once in the unclassified discovery index. Exact official instrument identity, PDF URL and binary remain pending.
- Secondary-only metadata leads suggest 278152 may be Notification 96/2026-Customs (N.T.) / S.O. 6366(E), and 278150 may be CBDT Notification 151/2026 / S.O. 6350(E). These are not official verification, did not change legal classification, and were not added to the queue or archive.
- **New verified PDFs / actual LFS payload bytes: 0 / 0.** Confirmed queue IDs added: 0; manifest records added: 0.
- Supreme Court Latest Orders still showed 23-Nov uploads at the top; no 24-Nov tax order or new signed decision body was verified. ITAT indexed material was scheduling/cause-list material (including a 24-Nov Mumbai holiday list); CESTAT's surfaced 23-Nov item was an adjournment notice. GST Council's latest visible press release remains the 57th Meeting recommendations dated 08-Oct-2026 (nonbinding until implemented).
- Official Income Tax Department sitemap/catalogues and India Code historical records were checked. The sitemap links the 1961/2025 Acts, 1962 Rules, circulars, notifications, Finance Bills, Finance Acts and forms. India Code identifies the 1961 Act as Act 43, enacted 13-Sep-1961. Official Income Tax Department records include S.O.107 (01-Jan-1964), S.O.3660 (13-Oct-1964), and the principal Rules reference S.O.969(E) (26-Mar-1962). This is source-inventory progress, not a completed subject/year reconciliation or archival claim.
- Current queue blob remains `b9a1c4519618373d9d3a99e660603f16ebf1cdde`; last parsed count remains 1,038 unique IDs, but the current large JSON could not be parsed. Current manifest blob remains `5a430f0357cffd7fc773a3e4df1f08ffd103b866`; last parsed snapshot remains 2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded / 1 pending / 1,820,669,294 declared bytes. These remain stale manifest claims, not fresh LFS payload verification.
- Live Notification 121/2026 and DGIT(Systems) Notification 3/2026 pointer texts were re-fetched; OIDs/sizes remain 068796bd… (421,278 bytes) and 309139f3… (929,515 bytes). Neither was requeued. Underlying LFS payloads were not re-downloaded; manifest could not be freshly parsed.
- Web-reader status: eGazette listing visible but direct PDF retrieval DisabledError; CBIC Tax Information direct open timed out; ITAT notice-board timed out; Income Tax Department sitemap, Supreme Court Latest Orders, GST Council press-release archive and CESTAT homepage responded. **No runner-side host probe occurred.**
- Last retrievable Actions run remains [#1009](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45239944821), attempt 3: failed before first step (steps null; authorized log retrieval 404 BlobNotFound). Workflow still declares hourly cron `21 * * * *` UTC, strict TLS and discovery-before-ingestion ordering. No newer run listing was available through the connected Actions tools.
- Historical catalogue families fully reconciled this run: **0**. Coverage remains incomplete; highest-value gaps remain the original 1961 Act and 1962 Rules/S.O.969(E), annual Finance Acts/Bills/memoranda (especially 2009–2014), 2025 Act/2026 Rules transition history, post-2017 GST/CBIC and state GST, treaties/protocols, substantive signed judgments, annual forms/schemas, and unmatched LFS pointers/duplicates/unindexed records.

Coverage is not complete. New-release monitoring remains first priority while historical work continues secondarily.

---
# Live-first coverage checkpoint — 24 November 2026, 15:46 IST / 2026-11-24T10:16:27Z

Since the previous successful discovery checkpoint at 2026-11-24T00:16:00Z:

- **Two new official Gazette listing candidates** were identified for publish date 24-Nov-2026: `CG-DL-E-24112026-278152` (“Tariff Value Notification”) and `CG-DL-E-24112026-278150` (title begins “Notification under section 536(2)(a) and (b) ...”). Both remain unclassified, identity-pending metadata. They were staged in the official discovery index; the existing Gazette queue script will import them idempotently on the next successful workflow run. Queue insertion is not yet confirmed.
- **New verified PDF binaries / actual LFS payload bytes: 0 / 0.** No queue IDs or manifest records were confirmed added. No PDF is described as archived.
- Existing Gazette candidate 278096 / CBDT Notification 149/2026 now has a parsed alternate official Income Tax Department PDF page. It is already represented in prior repository evidence and was not requeued. Raw binary signature, final URL, byte count, SHA-256 and LFS payload remain unverified.
- e-Filing Latest News still shows Notifications 141/2026 and 139/2026 as its latest dated statutory cards. No new 24-Nov Supreme Court tax-order listing or substantive signed tax decision was verified. GST Council’s latest visible substantive material remains the 57th Meeting recommendations of 08-Oct (nonbinding until implemented).
- Direct eGazette PDF retrieval for 278150 and 278152 failed through the current web reader. The prior GitHub Actions eGazette TLS certificate-verification blocker remains; no runner-side probe occurred and TLS verification was not weakened.
- Last parsed queue snapshot: **1,038 unique IDs**; current queue blob remains `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes), but the 3.99 MB JSON could not be parsed through the connected reader. Last parsed manifest snapshot remains **2,716 records / 2,714 unique / 2 duplicates; 2,715 downloaded / 1 pending; 1,820,669,294 declared bytes**, blob `5a430f0357cffd7fc773a3e4df1f08ffd103b866`. These remain stale claims, not fresh media validation.
- The discovery index was updated in commit `7a80f58703fcff67cee846123f6db4e8d408b759`; source evidence is in `research/source-registry-addenda/2026-11-24T101627Z-live-first-official-source-check.json`; the run report is `research/reports/2026/11/24/20261124T101627Z-live-first-new-gazette-candidates-and-alternate-official-source.md`.
- Last verified Actions run remains [#1009](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45239944821), attempt 3: failed before any step, no collector attempts, logs unavailable (404 `BlobNotFound`). The workflow still declares hourly cron `21 * * * *` UTC, strict TLS and discovery-before-ingestion ordering. No newer run listing was available through the connected Actions API.

Historical catalogue families reconciled this run: **0**. Coverage remains incomplete. Highest-value gaps remain the original Income-tax Act 1961 and Income-tax Rules 1962/S.O. 969(E), year-wise Finance Acts/Bills/memoranda (especially 2009–2014 and Finance Act 2010), Income-tax Act 2025/Rules 2026 transition history, post-2017 GST/CBIC and state GST instruments, treaty/protocol versions, signed substantive SC/HC/ITAT/CESTAT/GSTAT decisions, annual forms/schemas, and unmatched LFS pointers/duplicate/unindexed records.

Coverage is not complete. New-release monitoring remains first priority while historical work continues secondarily.

---

# Live-first coverage checkpoint — 24 November 2026, 05:46 IST / 2026-11-24T00:16Z

This is a current-release discovery checkpoint, **not a coverage-completion claim**. Since 2026-11-23T11:39:52Z, two new official Supreme Court tax-related order-listing records were identified: Shell India Markets (Diary 43531/2026) and Manish Kumar Radheshyam Nyati (HUF) (Diary 48254/2024), both uploaded on 23-Nov after the previous check. Their official viewer pages did not expose the order bodies or direct PDF binaries. No new substantive signed decision body, no new verified PDF, no actual LFS payload bytes and no confirmed queue insertion resulted.

- Queue: 1,038 unique IDs per the unchanged live queue blob `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes). The oversized JSON was not safely parsed for a manual mutation; the Actions runner did not execute the discovery script.
- Manifest: unchanged blob `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes); last parsed snapshot remains 2,716 records / 2,714 unique IDs / 2 duplicate IDs / 2,715 downloaded / 1 pending / 1,820,669,294 manifest-declared bytes. These are manifest claims, not fresh LFS payload rehashes.
- No new enacted Act, Rule, CBDT/CBIC instrument or GST Council recommendation was verified in-window. e-Filing's latest dated statutory items remain Notifications 141/2026 and 139/2026. CBIC Tax Information still surfaces 10/2026-Central Tax (Rate), dated 28-Oct; direct portal opening timed out in the web reader. GST Council's latest visible press release remains the 57th Meeting recommendations dated 08-Oct (nonbinding until implemented).
- The eGazette visible 23-Nov recent uploads show RBI, BIS, Commerce, Environment and Railways entries; no new Ministry of Finance/Department of Revenue item was identified in the visible latest results. Existing Gazette 278085 remains a 20-Nov Customs candidate.
- ITAT 23-Nov items are notices/cause lists/pronouncement lists; GSTAT E-Journal reports judgments up to 31-Aug; Delhi High Court cause lists are scheduling records. No new signed substantive tax decision body was verified.
- Actions scheduled run #1008 and manual run #1009, attempt 3, failed before any step. Both jobs returned no step list and authorized log retrieval returned 404 `BlobNotFound`. One authorized rerun was accepted but did not reach the first step. Exact infrastructure cause is unavailable; collector attempts and document-level failures are not measurable. No runner-side host tests occurred.
- Workflow YAML still declares hourly cron `21 * * * *` UTC and discovery-before-ingestion ordering. Strict TLS remains enabled; no schedule was disabled.
- No historical subject/year catalogue family was reconciled. Highest-value gaps remain the original Income-tax Act 1961 and Rules 1962/S.O.969(E), annual Finance Acts/Bills/memoranda (especially 2009–2014), Income-tax Act 2025/Rules 2026 transition history, post-2017 GST/CBIC and state GST instruments, treaty/protocol versions, signed substantive court/tribunal decisions, annual forms/schemas, unmatched LFS pointers and duplicate/unindexed records. Coverage remains incomplete.

Evidence: [detailed run report](reports/2026/11/24/20261124T0016Z-live-first-tax-release-discovery-and-actions-runner-blocker.md) · [source-registry addendum](source-registry-addenda/2026-11-24T0016Z-live-first-official-source-check.json) · [latest checkpoint](LATEST.md).

---

# Live-first source/coverage checkpoint — 23 November 2026, 17:09 IST / 2026-11-23T11:39:52Z

From the previous discovery checkpoint at 10:21:05Z through 11:39:52Z, **0 newly verified in-window official publications, 0 new substantive signed tax-judgment bodies, 0 new verified PDF binaries and 0 actual LFS payload bytes** were confirmed.

- One pending official-source resolution lead was added: CBIC Circular 48/2026-Customs. Its CBIC Tax Information Portal URL was located, but direct retrieval timed out; primary identity, publication date and media remain unverified.
- The existing Gazette 278085 / claimed Notification 95/2026-Customs (N.T.) candidate now carries the exact official eGazette PDF URL. The official endpoint timed out; legal classification and PDF identity remain pending.
- Existing CBDT Notifications 143/2026 and 144/2026 were enriched with 16-Nov-2026 publication dates and effective Tax Year metadata from official Income Tax Department PDF text. These are text-extraction checks, not raw binary/LFS verification.
- The official Income Tax e-Filing Latest News page still shows 06-Nov-2026 / Notification 141/2026 as its latest dated statutory entry. The GST Council archive still shows the 57th Meeting recommendations dated 08-Oct-2026; recommendations are nonbinding until implemented.
- ITAT 23-Nov material was cause-list scheduling; CESTAT 23-Nov material was adjournment/administrative orders. No new signed substantive tax judgment body was verified.
- The queue now contains 1038 unique IDs; the manifest remains 2716 records / 2714 unique IDs / 2 duplicates, 2715 downloaded and 1 pending, with 1,820,669,294 manifest-declared bytes.
- Actions #1007 attempt 6 failed before its first step (0 steps; log retrieval 404 BlobNotFound). No runner-side source test or collector execution occurred. Strict TLS remains enabled.
- Historical coverage remains incomplete. Original Income-tax Act 1961 and Rules 1962/S.O.969(E), annual Finance Acts/Bills, Act 2025/Rules 2026 transition history, post-2017 GST/CBIC, treaty protocols, substantive court/tribunal decisions, forms/schemas and unmatched LFS pointer paths remain open.

Detailed report: [20261123T113952Z-live-first-official-release-discovery.md](../reports/2026/11/23/20261123T113952Z-live-first-official-release-discovery.md).

Secondary discovery indexes were used only to locate official source URLs; no third-party binary or document text was archived.

---

# Live-first source/coverage checkpoint — 23 November 2026, 08:45 IST / 2026-11-23T03:15:00Z

The current-release sweep remains first priority. From the prior recorded checkpoint at 2026-11-23T02:12:53Z through 03:15:00Z, **0 new verified tax-law instruments, 0 new substantive signed tax-judgment bodies, 0 new queue IDs, 0 new verified PDF binaries and 0 actual LFS payload bytes** were confirmed.

- Income Tax: the latest dated statutory items surfaced remain Notifications 141/2026 and 139/2026. No later dated instrument was found.
- GST Council: 57th-meeting recommendations dated 08-Oct remain the latest identified substantive press release; nonbinding until implemented. The official SGST Tax Notifications index links state tax departments; a limited Maharashtra/Gujarat check found no 23-Nov state tax item.
- eGazette: 20-Nov Ministry of Finance Gazette 278098 and 19-Nov Gazette 278058/Notification 94/2026-Customs (N.T.) are already represented in the queue. Weekly multi-ministry Gazettes 278104, 278103 and 278102 are listed for 21-Nov, but their tax-law contents were not identified and direct official PDF endpoints were inaccessible. They were not classified as tax instruments from index titles alone.
- CBIC Tax Information direct opening timed out. GSTAT search-indexed Latest Updates results conflict between 22-Nov and 23-Nov for two existing candidates; homepage/archive dates remain older and detail pages timed out. No new GSTAT instrument/version or attachment identity was verified.
- Supreme Court 20-Nov tax/customs order listings remain metadata-only; no signed order body was verified. ITAT 23-Nov material was scheduling/pronouncement material. CESTAT's 20-Nov adjournment notice is procedural; final-order search remains CAPTCHA-gated.
- No GitHub Actions runner was allocated. The latest retry of scheduled run #1006 failed before its first step (0 steps; authorized log retrieval 404 BlobNotFound). No runner-side host test or collector attempt occurred. Prior eGazette SSL certificate-verification failure remains unresolved; TLS was not weakened.
- The queue remains 1,037 unique records (blob 864661bd2dea67268af86c28be541e8707d8ec65); the manifest remains 2,716 records / 2,714 unique / 2 duplicate IDs, 2,715 downloaded / 1 pending, with 1,820,669,294 manifest-declared bytes (blob 5a430f0357cffd7fc773a3e4df1f08ffd103b866). A queue metadata update returned an HTTP/2 transport error and a fresh read confirmed no queue/main/manifest change; the queue's discovery-check timestamp remains stale.
- Historical subject/year catalogue reconciliation remains incomplete. Highest-priority gaps remain the original Income-tax Act 1961 and Rules 1962/S.O. 969(E), annual Finance Acts/Bills/memoranda, Income-tax Act 2025/Rules 2026 transition, post-2017 GST/CBIC and state GST materials, treaties/protocols, substantive signed court/tribunal decisions, annual forms/schemas, unmatched LFS pointers and duplicate/unindexed archive records.

Detailed evidence: [run report](reports/2026/11/23/20261123T0315Z-live-first-gstat-date-observation-and-actions-retry-failure.md) and [source-registry addendum](source-registry-addenda/2026-11-23T0315Z-live-first-source-check.json).

---

# Live-first source/coverage checkpoint — 23 November 2026, 01:05 IST

This is a fresh discovery snapshot, **not a claim of complete coverage**. The interval from 2026-11-22T18:42:45Z to 2026-11-22T19:35:54ZZ produced zero newly verified tax-law instruments and zero new substantive signed tax judgment bodies. The live queue and manifest were re-fetched and parsed.

- Income Tax Department: latest dated statutory items remain Notification 141/2026 (dated 04-Nov, listed 06-Nov) and Notification 139/2026 (dated 30-Oct, listed 03-Nov). The 27-Oct Seventh Amendment Rules item remains a proposal. FADS 2026 and integrated-payment-module notices are undated portal guidance/feature material; existing FADS FAQ/manual candidates are already queued.
- GST Council: latest press release remains 57th-meeting recommendations dated 08-Oct-2026; nonbinding until implemented.
- CBIC Tax Information: search surface visible but direct opening timed out; no later dated item than the 28-Oct batch was verified.
- eGazette: direct open returned 502; the prior Actions runner `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved. No TLS bypass.
- Supreme Court: nine tax/customs order-listing candidates dated 20-Nov are already queued; direct viewer did not expose signed order bodies.
- Delhi High Court: 23-Nov pronouncement schedule checked; no tax-law judgment was identified in that schedule.
- ITAT: 20-Nov pronouncement/cause-list PDFs and 21-Nov WebEx details surfaced; no new signed individual order body verified.
- CESTAT: 20-Nov procedural adjournment notice is not a substantive decision; final-order search remains CAPTCHA-gated.
- GSTAT: E-Journal announcement still reports judgments through 31-Aug-2026.
- MEA: no new tax treaty/protocol surfaced.

Live counts: queue 1,037 unique records; manifest 2,716 records / 2,714 unique IDs / 2 duplicates / 2,715 downloaded / 1 pending identity verification; manifest-declared bytes 1,820,669,294. The single pending manifest item remains the Titanium Dioxide Gazette 277401 candidate, whose first-page identity mismatch is unresolved.

Historical gaps remain: original/as-enacted Income-tax Act 1961 and full amendment chain; original Income-tax Rules 1962 (S.O. 969(E), 26-Mar-1962) and amendment chain; Finance Acts/Bills/memoranda by year; Income-tax Act 2025 and Rules 2026 transition history; post-2017 GST laws and CBIC instruments; treaty/protocol versions; signed substantive court/tribunal decisions; annual forms/schemas; and unmatched LFS pointers. Official Notification 31/2016 cross-refers to S.O. 969(E) but is not the original 1962 Rules text. Coverage remains incomplete.

No runner-side host tests or PDF ingestion occurred because Actions jobs failed before workflow steps. See `research/reports/2026/11/22/20261122T193554Z-live-first-official-source-sweep.md` and `research/source-registry-addenda/2026-11-22T193554Z-live-first-source-check.json` for evidence and exact limitations.

---

# Live-source checkpoint — 23 November 2026, 00:12 IST

The current live-first check found **0 newly verified official tax-law publications** in the interval since 22-Nov-2026 22:45 IST. Existing queued eGazette candidates for Notification 94/2026-Customs (N.T.) / Gazette 278058 and Notification 37/2026-Customs / Gazette 278098 were enriched using official PDF text extraction only. No raw PDF binary, `%PDF-` signature, actual byte count, SHA-256 or new LFS payload was obtained. Gazette 278085 / claimed Notification 95/2026-Customs (N.T.) remains pending official-host identity verification; Circular 48/2026-Customs remains a secondary lead pending an accessible official CBIC source.

The live queue blob remains `55bbfe9a57a72e90191f09f8208aa02da95f9ea4` (3,975,939 bytes) and the live manifest blob remains `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes). Their last parsed counts are 1,037 unique queue entries and 2,716 manifest records / 2,714 unique / 2 duplicates, 2,715 downloaded / 1 pending, with 1,820,669,294 manifest-declared bytes. The current oversized JSON contents were not returned for a fresh parse; these counts remain the last parsed snapshot, not a new integrity audit.

Actions run [#1005](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45055914272) was a `workflow_dispatch` run, not a scheduled event. Its first attempt and one authorized rerun both failed before any step; no collector execution or runner-side host test is evidenced. The workflow YAML still declares the hourly cron, but the latest observed scheduled run remains #1004 and the workflow enabled-state flag is not independently available. No PDF binary was verified and no LFS payload bytes were added.

Historical subject/year reconciliation remains incomplete. No coverage family was closed in this check. See [the run report](reports/2026/11/22/20261122T1842Z-live-first-discovery-and-actions-dispatch-runner-failure.md) and [source-check addendum](source-registry-addenda/2026-11-22T1842Z-live-first-source-check.json).

---

# Runner-allocation evidence correction — 22 November 2026, 20:58 IST

For inspected collector runs #999 and #1000–#1004, the job wrapper did not expose a `runner_id`; the steps endpoint returned zero steps (or `steps: null` for #1004), and authorized log retrieval returned 404 `BlobNotFound` for all six jobs. The precise conclusion is that no job step or runner execution is evidenced; the underlying pre-step failure cause is unavailable. Collector attempts and collector failures remain 0/0 because the collector never began. See the [run report](reports/2026/11/22/20261122T151610Z-live-first-gazette-and-sci-order-reconciliation.md).

---

# Scheduled run #1004 — 22 November 2026, 20:56 IST

The scheduled trigger fired at 15:26:05 UTC (run [#1004](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45038291084)) and failed at 15:26:09 UTC before the first step. Its only job returned zero steps; authorized log retrieval returned 404 `BlobNotFound`; no runner was allocated. The schedule is active enough to trigger, but the collector did not start. Post-run live reads confirm queue 1,022 and manifest 2,716 records / 1,820,669,294 declared bytes; both remain unchanged. No new PDF or LFS bytes were added. See the [run report](reports/2026/11/22/20261122T151610Z-live-first-gazette-and-sci-order-reconciliation.md).

---

# Actions schedule observation — 22 November 2026, 20:54 IST

The authenticated Actions run-list query returned 1,198 total repository runs. The latest collector workflow runs visible were #1003, #1002, #1001 and #1000 (push events), followed by #999 (scheduled). All five inspected jobs failed before the first step and each returned zero steps. No runner was allocated, so no collector attempts or runner-side source checks occurred. No 15:21 UTC scheduled run was visible by 15:24:39 UTC; record this as a delayed/missing run observation, not a disabled-state conclusion. The workflow-state API was not available through the connected reader; the live workflow file still contains the hourly cron. Queue remains 1,022 records. See [run report](reports/2026/11/22/20261122T151610Z-live-first-gazette-and-sci-order-reconciliation.md).

---

# Live-first collector checkpoint — 22 November 2026, 20:46 IST

**Run report:** [20261122T151610Z live-first Gazette and Supreme Court reconciliation](reports/2026/11/22/20261122T151610Z-live-first-gazette-and-sci-order-reconciliation.md)  
**Main SHA at checkpoint start:** `62d0a909a2097b948c50c34314f20fb3702c5404`  
**Tree SHA at checkpoint start:** `913acad23bf8779d6f58eb9ab64d492eb08f98aa`

## Discovery delta

- Two previously unrepresented official eGazette records were identified: **CG-DL-E-20112026-278098**, CBIC Notification No. 37/2026-Customs, S.O. 6337(E), dated/effective 20-Nov-2026; and **CG-DL-E-20112026-278085**, an index-only Customs Wing CBIC candidate dated 20-Nov-2026.
- For 278098, the official PDF text preview identifies the notification and operative text. The raw binary was not downloaded; final URL, `%PDF-` signature, actual byte count, SHA-256 and LFS pointer remain unverified. It is not in the manifest and is not archived.
- For 278085, only the official index row is verified. Instrument number, exact PDF URL, first-page identity, operative text and effective date remain unresolved; classification stays unclassified.
- Eight Supreme Court tax/revenue order listings uploaded 21-Nov-2026 were documented as metadata-only candidates (Diary Nos. 58919/2026, 62513/2026, 63242/2026, 65713/2026, 59503/2026, 59688/2026, 42815/2015 and 39091/2026). Individual viewer pages returned a loading shell; no signed order body or direct PDF was resolved. Do not infer holdings from case titles.

## Live repository snapshot

- Queue: **1,022** records; 1,018 queued, 3 pending, 1 pending source resolution. Blob SHA `5182bb000bbb5fd08c61481227bd74959fdf5817`.
- Manifest: **2,716** records; 2,714 unique IDs, 2 duplicates; 2,715 downloaded and 1 pending identity verification; declared bytes **1,820,669,294**. Blob SHA `5a430f0357cffd7fc773a3e4df1f08ffd103b866`.
- Source registry blob SHA `e31f6e207f5636cdde82376f8b139c5f5766ab60`; this file was not updated in this checkpoint.
- Tree: 4,465 entries; 2,726 PDF paths; 2,459 LFS pointer-text blobs (322,272 Git bytes) and 267 ordinary Git PDF blobs (258,143,183 Git bytes). Pointer-text bytes are not LFS payload bytes. The 21 unmatched pointer paths are carried forward from the last full crosswalk and were not re-read in this run.
- Protected Notification 121/2026 and Notification 3/2026 still have downloaded manifest records; live LFS pointer OIDs and sizes match. No requeue.

## Media and Actions

- New verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- Collector attempts/failures: **0/0**.
- The queue update was attempted through the authenticated GitHub Contents API but returned an HTTP/2 transport error. A fresh live read confirmed the queue blob SHA and main SHA were unchanged; no candidate was persisted. No alternate write route was used.
- The workflow on main contains hourly cron `21 * * * *` UTC, `workflow_dispatch`, and discovery steps before ingestion. Workflow enabled-state API was not directly verified.
- Last known scheduled run #999 attempt 5 and push run #1003 attempt 2 both failed before their first step; job endpoints returned zero steps and the authorized log endpoint returned 404 `BlobNotFound`. No runner was allocated, so no runner-side host results exist.
- Web research reached the official eGazette PDF/index, Supreme Court latest-orders listing and IP India Copyright Act section 52 page. This is not runner connectivity evidence. The previously recorded eGazette `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; strict TLS was not disabled and no cooldown-bypassing retry was made.

## Historical coverage status

No historical candidates or PDFs were added in this checkpoint. Subject/year catalogue reconciliation is **not complete**. Highest-value gaps remain: original as-enacted Income-tax Act, 1961 and amendment/commencement chain; Income-tax Act, 2025 as-enacted text and commencement; Finance Acts/Bills/memoranda by year; Income-tax Rules, 1962 and original S.O. 969(E), plus 2026 Rules amendments/corrigenda; post-2017 GST Acts/Rules/CBIC instruments; treaty/protocol versions and effective dates; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/instructions/FAQs/schemas/validation rules; and the 21 last-known unmatched LFS pointer paths.

---

## Live-first checkpoint — 22-Nov-2026 20:13 IST / 2026-11-22T14:43:16Z

- Newly published in-scope releases since the 19:35 IST checkpoint: **0 verified**. No new queue IDs, verified PDF binaries or LFS payload bytes.
- Live queue: **1,022 unique entries**, latest publication date 20-Nov-2026; queue blob `5182bb000bbb5fd08c61481227bd74959fdf5817`, timestamp 21-Nov 09:34:44Z.
- Live manifest: **2,716 records / 2,714 unique / 2 duplicate IDs; 2,715 downloaded / 1 pending; 1,820,669,294 declared bytes**. The pending item remains Titanium Dioxide Gazette candidate 277401 (821,868 declared bytes). Counts are parsed from the current manifest blob; no full media rehash occurred.
- Current tree: 2,726 PDF paths, 2,459 pointer-sized entries and 267 ordinary Git PDF blobs. New verified PDF binaries: **0**; actual LFS payload bytes added: **0**.
- Notifications 121/2026 and 3 of 2026 remain downloaded; current pointer OIDs/sizes match their manifest SHA/byte records. No requeue.
- Actions [scheduled run #999 attempt 5](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44996193190) and [push run #1003 attempt 2](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45033030141) both failed before the first step (zero steps; log 404 `BlobNotFound`). No runner-side source checks or ingestion took place.
- Coverage remains incomplete. Priority gaps: original Income-tax Act 1961 and Rules 1962 amendment chains; year-wise Finance Acts/Bills/memoranda; Income-tax Act 2025 and Rules 2026 transition history; post-2017 GST Acts/Rules/CBIC instruments; treaty protocols; signed substantive SC/HC/ITAT/CESTAT/GSTAT decisions; 21 unmatched LFS pointers; unmanifested Finance Act 2025 pointer; pending 277401 identity; 278 unindexed PDFs; two duplicate legacy manifest IDs.

Evidence: [current run report](reports/2026/11/22/20261122T1443Z-official-release-sweep-live-state-and-actions-prestep-failure.md).

---

## Live-first checkpoint — 22-Nov-2026 19:35 IST / 2026-11-22T14:05:00Z

- Newly published in-scope releases since the 09:42 IST checkpoint: **0 verified**. The existing eGazette candidate `CG-DL-E-18112026-278035` (published 18-Nov-2026) now has official PDF text identity: Corrigenda G.S.R. 1001(E), correcting the English and Hindi printed texts of the CGST (Amendment) Rules, 2026, parent G.S.R. 919(E) dated 26-Oct-2026. This is a late source-identity enrichment, not a new publication or a new queue ID.
- Direct official PDF URL: https://egazette.gov.in/WriteReadData/2026/278035.pdf. The PDF text includes the FORM GST RFD-06/RFD-05 revalidation provisos. No separate effective date is stated.
- **Media status remains pending:** no raw binary, `%PDF-` signature, final URL verified by runner, actual byte count, SHA-256 or LFS payload was checked. eGazette says access is free but the Controller of Publications retains copyright; no explicit redistribution licence was found. Keep the candidate on `terms_review_pending`.
- The discovery index was enriched and the Gazette queue script now enriches existing metadata-only records idempotently when an official PDF URL is resolved. Live queue enrichment is not confirmed until the runner executes. New verified PDFs: **0**; actual LFS payload bytes added: **0**.
- Queue/manifest blob SHAs remain unchanged. The oversized JSON files were not fully retrievable through the authenticated connector; last parsed counts are stale manifest/queue claims, not a fresh integrity or payload audit. The last committed tree snapshot is also not a fresh recursive tree.
- Latest independently inspected Actions run #998 failed before runner allocation (0 steps; log retrieval 404 `BlobNotFound`). The connected GitHub tools do not expose a repository-wide run list for this private repository, so the push-triggered run from the script/test commits has no independently confirmed run ID/result yet.
- Historical coverage remains incomplete. Priority gaps remain the original Income-tax Act 1961 and Rules 1962/S.O. 969(E), annual Finance Acts/Bills/memoranda (especially 2009–2014), Income-tax Act 2025/Rules 2026 commencement and transition history, post-2017 GST Acts/Rules/CBIC instruments, treaty protocols, substantive signed court/tribunal decisions, 21 unmatched LFS pointers, the unmanifested Finance Act 2025 pointer, pending Titanium Dioxide 277401 and 278 unindexed archived documents.

Evidence: [live-first report](reports/2026/11/22/20261122T1405Z-live-first-cgst-corrigendum-official-pdf-identity-and-runner-blocker.md) · [source-registry addendum](source-registry-addenda/2026-11-22T1405Z-cgst-corrigendum-official-pdf-identity.json).

---

## Live-first checkpoint — 22-Nov-2026 09:42 IST / 2026-11-22T04:12:00Z

- New statutory tax-law publications verified since the prior checkpoint: **0**. The official Supreme Court Latest Orders index surfaced **8 tax/revenue-related order listings** uploaded 21-Nov, with order dates 17–20 Nov: four Customs matters (Subhash Iyyappan, J.R.D. Industries, R.K. Impex, HMD Exim), two Income-tax matters (Jajodia Finance, Om Siddhakala Associates), Mantola Co-operative Thrift and Credit Society Ltd v. CIT, and Chief General Manager, BSNL v. Collector of Central Excise. These are metadata-only listings; no direct official PDF binary or substantive order body was verified. Three further leads (Sasmita Investments, MJBR Marketing, Neelkanth Entrepreneurs) remain unclassified pending official case-text confirmation.
- No new CBDT, CBIC, GST Council or eGazette tax instrument was verified. Income Tax e-Filing's latest dated entries remain Notifications 141/2026 and 139/2026; CBIC's latest surfaced entry remains 10/2026-Central Tax (Rate), dated 28-Oct, while direct portal access returned 502; GST Council's 57th-meeting recommendations dated 08-Oct remain nonbinding until implemented. ITAT surfaced 20-Nov pronouncement lists, not signed individual orders; GSTAT's E-Journal announcement covers judgments through 31-Aug-2026.
- Live queue: **1,022 unique records, 0 duplicate IDs**, blob `5182bb000bbb5fd08c61481227bd74959fdf5817`. The oversized queue was not fully parsed; insertion of the 8 new SCI candidates is **not confirmed** because the Actions runner never allocated. The existing Supreme Court discovery script is already in the workflow before ingestion.
- Manifest claims remain **2,716 records / 2,714 unique / 2 duplicates; 2,715 downloaded / 1 pending; 1,820,669,294 declared bytes**. Current manifest blob: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`. The latest summary (09:35:15Z) reports 1,022 queued/remaining, 0 attempted, 0 new files, 0 archived bytes and 0 failures. No fresh archive-wide payload rehash occurred.
- Repository tree: **2,726 PDF paths**, including **2,459 pointer-sized LFS entries** and **267 ordinary Git PDF blobs**. New verified PDFs: **0**; actual LFS payload bytes added: **0**. Notifications 121/2026 and 3 of 2026 remain marked downloaded in the last parsed manifest and were not requeued; payloads were not rehashed.
- Actions run [#998](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44961767377), attempt 3, failed before runner allocation: zero steps; log retrieval returned 404 `BlobNotFound`. No source checks, queue mutation, collector attempts or document-level failures occurred. The workflow YAML still declares hourly `21 * * * *` UTC; enabled state was not independently queryable and no schedule change was made.
- Source blockers: prior runner summary shows `www.incometaxindia.gov.in` on cooldown until 05:11:04Z after 11 HTTP 403 responses; `www.naa.gov.in` and `www.sci.gov.in` had item-retry cooldown skips. The prior eGazette runner error `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; TLS verification stays enabled. CBIC Tax Information direct access returned 502 in this pass. These runner-side states were not retested because no runner was allocated.
- **Coverage remains incomplete.** Highest-value gaps: original/as-enacted Income-tax Act 1961 and amendment/commencement chain; original Income-tax Rules 1962/S.O. 969(E); annual Finance Acts/Bills/memoranda; Income-tax Act 2025 and Rules 2026 transition history; post-2017 GST Acts, Rules and CBIC instruments; treaty protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; 21 unmatched LFS pointers; unmanifested Finance Act 2025 pointer; pending Titanium Dioxide 277401 identity; 278 unindexed archived documents. No subject/year family is complete.

Evidence: [live-first source-registry addendum](source-registry-addenda/2026-11-22T0412Z-live-first-official-release-and-sc-order-listings.json).

---

## Live-first checkpoint — 21-Nov-2026 12:47 IST / 2026-11-21T07:17:48Z

- Four new Supreme Court tax/revenue-related order listings were surfaced on the official Latest Orders search index, order-dated 20-Nov and uploaded 21-Nov 10:17:59–10:18:54 IST: PCIT 25 v. Sunil Babulal Doshi (Diary 62229/2026), PCIT 3 v. Spice Island Apparel Ltd (Diary 32159/2026), Rakesh Dhamir v. Commissioner of Customs (Export) (Diary 60217/2026), and Dr Smitas Herbal Laboratories v. Commissioner of Central Excise (C.A. 7937/2022; Diary 25788/2022). The first three are corroborated by the official 20-Nov daily cause lists. These are listing-only metadata; no substantive order body or direct PDF binary was verified. Diary 25788/2022 already has a separate 16-Nov order candidate; the 20-Nov order must remain a distinct date if queued.
- No new statutory release was verified from Income Tax e-Filing, CBIC or GST Council. Latest visible entries remain Income Tax Notifications 141/2026 (06-Nov) and 139/2026 (03-Nov), CBIC 10/2026-Central Tax (Rate) (28-Oct), and GST Council 57th-meeting recommendations (08-Oct; nonbinding until implemented). ITAT surfaced 20-Nov cause/pronouncement lists, not signed decisions; CESTAT final-order search remained empty/CAPTCHA-gated. eGazette 21-Nov tax publication was not verified; strict-TLS/direct-access blockers remain.
- No new verified PDF binary and no actual LFS payload bytes were added. The Actions #994 attempt 4 rerun failed before runner allocation; job 136771469463 had zero steps and log retrieval returned 404 BlobNotFound. No runner-side collector attempts or document-level failures occurred.
- Manifest last-run summary (06:19:10Z) reports 1,022 queued/remaining entries, 0 attempted, 0 new files and 0 archived bytes. Last parsed manifest inventory remains 2,716 records / 2,714 unique / 2 duplicates; 2,715 downloaded / 1 pending; 1,820,669,294 declared bytes. The current large JSON was not fully re-parsed, so these remain manifest claims, not fresh media validation.
- Historical coverage remains incomplete: original/as-enacted Income-tax Act 1961 and amendment chain; original Rules 1962/S.O. 969(E); year-wise Finance Acts/Bills/memoranda; Income-tax Act 2025 and Rules 2026 transition history; post-2017 GST Acts/Rules/CBIC instruments; treaty protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; 21 unmatched LFS pointers; unmanifested Finance Act 2025 pointer; pending Titanium Dioxide 277401 identity; 278 unindexed archived documents. No subject/year family is complete.

Report: [live-first Supreme Court order discovery and runner-allocation blocker](research/reports/2026/11/21/20261121T071748Z-live-first-supreme-court-order-discovery-and-runner-allocation-blocker.md).

---

## Coverage interpretation

The four Supreme Court entries above are discovery leads only. They do not count as verified substantive judgments, searchable order-body coverage, or archived PDF media until the official order body and binary pass identity and integrity checks. Historical coverage remains incomplete.

---

## Live-first checkpoint — 21-Nov-2026 09:41 IST / 2026-11-21T04:11:24Z

- New official tax-law publications with a verified publication date after the previous check at 03:25:23Z: **0**. New queue candidates: **0**. New verified PDF binaries: **0**. Actual LFS payload bytes added: **0**. Collector attempts: **0**; document retrieval/validation failures: **0** because no collector runner executed.
- The four official Income Tax Department documents resolved in the previous pass remain late-discovered/rights-held, not new releases: Notifications 142/2026, 143/2026 and 144/2026 are instrument-dated 16-Nov; the FAST-DS Supplementary FAQ filename/title carries 20-Nov as a document date. Separate publication dates were not verified. Their source host remains `terms_review_pending`, `permission_granted=false`; no raw PDF binary is archived.
- The 20-Nov eGazette candidates 278085 and 278098 were already known. Exact instrument identity and official PDF media remain unverified. Direct eGazette opens timed out/inaccessible; no PDF URL was synthesized. The third-party-derived CBIC paths for claimed Notification 37/2026-Customs and Circular 48/2026-Customs were tried directly on the official CBIC portal but were inaccessible; they remain unverified and unqueued.
- Official Income Tax e-Filing Latest News still shows Notification 141/2026 (instrument date 04-Nov, posted 06-Nov) and Notification 139/2026 (30-Oct, posted 03-Nov) as the latest dated statutory entries. CBIC Tax Information search results still show 28-Oct as the latest dated notification surface; the direct portal timed out. GST Council's press-release catalogue still lists 08-Oct recommendations of the 57th meeting (nonbinding until implemented). Its 03-Nov Office Memorandum on GST officers' committees was already queued as permission-held administrative material.
- Supreme Court Latest Orders returned “No records found” in the web reader; no substantive tax order body was verified. ITAT's current search result showed 20-Nov pronouncement lists and upcoming cause lists, not signed individual decisions. These are catalogue checks, not runner tests.
- Historical catalogue cross-check: the official Income Tax Department sitemap exposes the Act 1961/2025, Rules 1962/2026, Finance Acts and Finance Bills catalogue families. Official section pages for the 1961 Act expose historical year-specific versions (for example 1980 and 1994) and a 2024-amended text; the original/as-enacted text and complete amendment chain remain unresolved. This is catalogue evidence only, not a verified PDF archive.
- Live queue blob `a49133babaed99e7837a475bb12c6c19bb29dd9c` (4,496,392 bytes) and manifest blob `66e9d68372efdd89abf30183679bfa7c59648fb8` (5,309,966 bytes) are unchanged. Their oversized JSON contents again returned blank through the connector. Last parsed queue snapshot: **1,018 unique** (373 direct PDF URLs; 103 candidate URLs, 98 candidate-only; 547 without a PDF URL), last updated 2026-11-20T14:52:35Z. Last parsed manifest snapshot: **2,716 records / 2,714 unique IDs / 2 duplicate IDs; 2,715 downloaded / 1 pending; 1,820,669,294 declared bytes** (1,819,847,426 downloaded-status; 821,868 pending). These are not fresh parses or a full media re-hash; the persisted last-run summary is stale.
- Protected records were rechecked on live main. Notification 121/2026 pointer OID/size: `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, 421,278 bytes. DGIT(Systems) Notification 3 of 2026 pointer OID/size: `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, 929,515 bytes. Both match the last parsed downloaded manifest records; neither was requeued. LFS payloads were not rematerialized or rehashed in this check.
- Actions run [#994](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44861729677), attempt 2, failed before runner allocation: job 136726947792 exposed **0 steps** and the log endpoint returned **404 BlobNotFound**. The authorized rerun was accepted but failed again in seconds. No runner-side source tests, collector attempts, PDF transfers or LFS writes occurred. The workflow YAML still declares hourly `21 * * * *` UTC, strict TLS and discovery before ingestion. No schedule or automation setting was changed.
- Historical coverage remains incomplete: original/as-enacted Income-tax Act 1961 and amendment/commencement chain; original Rules 1962/S.O. 969(E); year-wise Finance Acts/Bills/memoranda, especially 2009–2014; Income-tax Act 2025 and Rules 2026 versions/transition history; post-2017 GST Acts/Rules/CBIC instruments; treaty texts/protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; 21 unmatched LFS pointers, unmanifested Finance Act 2025 PDF pointer, pending Titanium Dioxide 277401 identity, and 278 unindexed archived documents. No subject/year family is complete.

Report: [live-first discovery and runner retry](reports/2026/11/21/20261121T041124Z-live-first-discovery-and-runner-retry.md).

---

## Live-first checkpoint — 20-Nov-2026 18:40 IST / 2026-11-20T13:10:18Z

- Since the previous successful source check at 08:05:47Z, the live queue gained **3** new DGTR candidates. One 6-APA extension letter dated 20-Nov was identity-checked from its official page/PDF text; two other DGTR entries remain metadata-only. They are procedural trade-remedy records, not new general tax notifications. No new binding tax instrument or substantive judgment body was verified.
- New verified PDFs archived: **0**; actual LFS payload bytes added: **0**; collector attempts this run: **0**. The latest Actions run [#984](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44740988891) failed before runner allocation (runner ID 0, zero steps; log endpoint returned 404), so no runner-side discovery or ingestion ran.
- Two DGTR case-page rows labelled 20-Nov were checked against their linked PDFs and found to point to 2025 documents: the Plastic Processing Machines corrigendum is dated 26-Jun-2025, and the R-134a postponed-hearing letter is dated 09-Jul-2025. Do not treat either as a new 2026 publication; retain the existing date-conflict evidence.
- Reconfirmed eGazette candidates from 19-Nov: 278064 is CBDT Notification 148/2026, S.O. 6290(E), deemed effective 01-Apr-2023; 278059 is CBDT Notification 146/2026, S.O. 6292(E). Both remain queued and text-layer-only, not archived. 278058 and 278062 remain unclassified pending exact instrument identity.
- Queue: **1018 unique**; 373 direct PDF URLs; 103 candidate URLs (98 candidate-only); 547 without a PDF URL. Manifest: **2716 records / 2715 downloaded / 1 pending identity verification**, with **1,820,669,294 declared bytes** and two duplicate IDs. These are manifest claims, not a fresh payload re-hash.
- Live tree: 4445 entries / 2726 PDF paths; 2459 pointer-sized PDF paths and 267 ordinary Git PDFs. The last LFS crosswalk recorded 21 unmatched pointers; it was not recomputed in this check. Notification 121/2026 and Notification 3 of 2026 pointer OIDs/sizes still match the manifest; neither was requeued.
- Official web-reader checks reached Income Tax e-Filing, GST Council and DGTR; eGazette PDF text was searchable but its runner TLS problem remains unresolved. CBIC Tax Information direct access timed out in the prior check; ITAT open timed out; CESTAT final-order search remained unavailable; GSTAT had a prior TLS handshake failure; MEA treaty endpoint remained unavailable. No runner hosts were tested because the Actions job never started.
- Historical coverage remains incomplete: original Income-tax Act 1961/Rules 1962 and amendment chains; year-wise Finance Acts/Bills; Income-tax Act 2025/Rules 2026 version history; post-2017 GST legislation and CBIC instruments; treaties/protocols; substantive signed court/tribunal decisions; 21 unmatched LFS pointers and full payload re-hash.
- Detailed evidence: [live-first source and runner audit](reports/2026/11/20/20261120T131018Z-live-first-dgtr-verification-and-runner-blocker.md). No schedule or automation setting was changed.

---


## Live audit snapshot — 20 November 2026

## Live-first checkpoint — 20-Nov-2026 13:35 IST / 2026-11-20T08:05:47Z

- New official releases verified since 2026-11-20T07:18:57Z: **0**; new queue candidates: **0**; new verified PDFs: **0**; actual LFS payload bytes added: **0**. Bounded check only: eGazette, direct CBIC Tax Information and MEA treaty endpoints remained unavailable; latest Actions job executed zero steps.
- Income Tax e-Filing latest dated statutory cards remain 06-Nov (Notification 141/2026 dated 04-Nov) and 03-Nov (Notification 139/2026 dated 30-Oct). CBIC search surfaced 10/2026-Central Tax (Rate), dated 28-Oct. GST Council latest substantive release remains 57th-meeting recommendations dated 08-Oct (nonbinding until implemented). Eight latest Supreme Court uploads were screened; none was tax/revenue-related. ITAT surfaced lists, not signed orders.
- India Code has migrated to indiacode.gov.in. Official CGST Act bitstream text identifies the 11-Jun-2026 consolidation, but the queued record remains terms-review-pending and binary-unverified; no download was made.
- Queue: **1015/1015 unique**; 370 direct PDF URLs; 103 candidate URLs (98 candidate-only); 547 without any PDF URL.
- Manifest: **2716 records / 2715 downloaded / 1 pending identity verification**; 1820669294 declared bytes (1819847426 downloaded-status; 821868 pending); 2 duplicate IDs.
- Live tree: 4443 entries / 2726 PDF paths. Last LFS crosswalk at 06:07:56Z: 2,459 pointer-text paths, 267 ordinary Git PDFs and 21 unmatched pointers; no archive-wide payload rehash this window.
- Actions [run #983](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44667720635), attempt 2, failed before first step (0 steps; log retrieval 404 BlobNotFound). Workflow YAML declares `21 * * * *`; no stale rerun was triggered. Main: `a95377d24b8192fc30fe5f6cda9fff3143ef999c`.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded; live pointer OIDs/sizes match manifest; neither was requeued.
- Historical coverage remains incomplete: original Income-tax Act 1961/Rules 1962 and amendment histories; Income-tax Act 2025/2026 Rules; year-wise Finance Acts/Bills; original and amended GST Acts/Rules; treaty versions; substantive court/tribunal corpus.

Coverage remains partial. The sole pending identity record is the Titanium Dioxide ADD Gazette candidate. Duplicate manifest IDs remain: tree-5a319ea84870e380, tree-62e34ef5e8c82fcd.

## Live-first coverage audit — 20-Nov-2026 12:48 IST / 2026-11-20T07:18:57Z

- Current queue: 1015 records / 1015 unique IDs; 370 direct PDF URLs, 103 candidate URLs (98 candidate-only), 547 without either URL.
- Current manifest: 2716 records / 2714 unique IDs / 2 duplicate IDs; 2715 downloaded / 1 pending; 1820669294 declared bytes. These are manifest claims, not an archive-wide media audit.
- Current tree: 2726 PDF paths; 2459 LFS pointer-text paths; 2438 pointer paths matched to manifest; 21 unmatched pointers; 267 ordinary Git PDFs. Manifest PDF paths missing from tree: 0. Unindexed PDFs: 1 official and 20 sample paths.
- Manifest-declared LFS payload bytes on matched pointer paths: 1557260311; actual payload bytes explicitly verified in 33 media-verification records: 36369157. Full payload re-hash: **not performed**.
- New verified PDFs this window: 0; actual LFS bytes added: 0. Actions run #983 failed before runner allocation; no runner-side collection or host checks occurred.
- Subject/year catalogue reconciliation is **not complete**. Priority gaps remain the original Income-tax Act 1961 and amendment chain; original Rules 1962/S.O.969(E); year-wise Finance Acts/Bills/memoranda; Income-tax Act 2025/Rules 2026 version history; post-2017 GST Acts/Rules/CBIC instruments; DTAA/TIEA/MoU protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and the 21 unmatched pointers/full payload re-hash.
- Detailed evidence: [20261120T071857Z-live-first-tax-law-sweep-and-runner-startup-blocker.md](research/reports/2026/11/20/20261120T071857Z-live-first-tax-law-sweep-and-runner-startup-blocker.md).

---
## Live-first checkpoint — 20-Nov-2026 10:41 IST / 2026-11-20T05:11Z

- New official publications verified since the 04:19:58Z portal checkpoint: **0**; new queue candidates: **0**; new verified PDFs: **0**; actual LFS payload bytes added: **0**.
- Existing Gazette candidate `CG-DL-E-19112026-278059` is now identity-enriched from the official PDF text layer as CBDT Notification No. 146/2026, S.O. 6292(E), dated 19-Nov-2026, concerning a section 10(46) exemption for the Kerala Abkari Workers Welfare Fund Board. It remains a previously queued metadata candidate, not a new publication or archived PDF. Raw binary, `%PDF-` signature, parsed binary first page, final URL, actual bytes, SHA-256, LFS pointer and item-specific reproduction basis remain unverified.
- Queue and manifest: **1,015** unique queued candidates; **2,716** manifest records / **2,715** downloaded / **1** pending; **1,820,669,294 declared bytes**. The latest persisted snapshot reports 370 direct PDF URLs, 103 candidate URLs (98 candidate-only), 547 without either URL, 2,459 pointer-text PDFs, 267 ordinary Git PDFs and 21 unmatched pointers. These are last audited inventory values, not a fresh recursive-tree or archive-wide payload re-hash; the large live JSON contents were not returned by the connected reader.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 were rechecked as live LFS pointer text: OIDs/sizes match 421,278 and 929,515 bytes respectively. Latest manifest checkpoint marks both downloaded; neither was requeued. No payload was re-downloaded.
- Actions [run #982](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44626585143): latest observed job `136056239749` failed with zero steps; log retrieval returned 404 `BlobNotFound`. Earlier attempts also failed before runner allocation. No collector attempts or document-level failures occurred.
- Web-reader source checks: Income Tax e-Filing, Supreme Court Latest Orders, ITAT, GST Council and the eGazette 278059 text layer responded. CBIC Tax Information Portal returned 502/timeout; eGazette homepage timed out; direct 278062/278058 opens were unavailable; MEA treaty page was inaccessible. None is a GitHub Actions runner test. Respect the legacy `www.incometaxindia.gov.in` 403 cooldown through **2026-11-20T19:43:12Z** and keep TLS verification enabled.
- Historical coverage remains incomplete: original Income-tax Acts 1961/2025 and amendment histories; Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST legislation and CBIC instruments; treaty protocols; substantive signed court/tribunal decisions; 21 unmatched LFS pointers and full payload re-hash.
- Detailed evidence: [live-first report](reports/2026/11/20/20261120T0511Z-live-first-discovery-and-actions-runner-blocker.md).

Main SHA before this documentation refresh: `3a1778a03857567ceef2d0ae0874e90460de19a8`. No queue or manifest record was changed.

---

## Live-first coverage audit — 20-Nov-2026 06:34 IST / 2026-11-20T01:04:19Z

- New official releases verified since the 23:36:40Z source checkpoint: **0**; new queue candidates: **0**; new verified PDFs: **0**; actual LFS payload bytes added: **0**. This is not a complete Gazette sweep: eGazette timed out in the web reader and no Actions runner was allocated.
- Queue: **1,015 / 1,015 unique / 0 duplicates**; 370 direct PDF URLs; 103 candidate URLs (98 candidate-only); 547 with neither direct nor candidate URL.
- Manifest: **2,716 records / 2,714 unique IDs / 2 duplicate IDs / 2,715 downloaded / 1 pending identity verification**; **1,820,669,294 declared bytes**. Downloaded-status bytes: 1,819,847,426; pending bytes: 821,868.
- Live tree crosswalk: 2,726 PDF paths; 2,459 LFS pointer-text paths (322,272 Git-tree bytes); 267 ordinary Git PDFs (258,143,183 bytes); 21 unmatched pointer paths; 0 manifest paths missing from tree. Manifest-declared bytes on pointer paths: 1,557,260,311; this is not a fresh payload re-hash.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded. Current pointer text OID/size matches the manifest for both; neither was requeued or re-downloaded.
- Official web-reader checks: Income Tax e-Filing, CBIC-GST homepage, GST Council, Supreme Court Latest Orders and ITAT Notice Board responded. The CBIC Tax Information search surface timed out; eGazette timed out; MEA treaty page was inaccessible. These are not runner tests. Legacy Income Tax host remains on HTTP 403 cooldown until 2026-11-20T19:43:12Z; prior GSTAT TLS handshake and DGTR/Jawahar Customs timeouts remain.
- Actions run [#982](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44626585143) failed on both attempts before runner allocation (runner_id=0; zero steps). No runner-side source tests or collector attempts occurred.
- Historical coverage remains **incomplete**. Highest-priority gaps remain the original Income-tax Acts 1961/2025 and amendment histories, Finance Acts/Bills/memoranda by year, Income-tax Rules 1962/2026 and annual forms/schemas, post-2017 GST legislation and CBIC instruments, treaty protocols, substantive signed court/tribunal decisions, the 21 unmatched pointers and archive-wide payload re-hash.

Detailed run evidence: [20-Nov live-first report](reports/2026/11/20/20261120T010419Z-live-first-no-new-release-actions-runner-blocker.md).

---

## Live-first coverage audit — 19-Nov-2026 22:36 IST (2026-11-19T17:06:48Z)

### Current-release delta

- The official eGazette homepage lists Ministry of Finance, “Tariff Value Notification”, publish date 19-Nov-2026, Gazette ID `CG-DL-E-19112026-278058` (displayed catalogue label 0.67 MB). This is an official listing candidate only: exact instrument number, issuing wing, statutory basis, operative text, effective date, direct PDF URL and reproduction basis remain unresolved. It is unclassified and is not counted as a verified binding instrument.
- New binding instruments verified: **0**. New substantive court/tribunal order bodies verified: **0**.
- Ten tax/revenue-related Supreme Court Latest Orders listings were added as missed-catalogue candidates. Their upload timestamps predate the previous successful check at 2026-11-19T14:51:12Z; they are not counted as new releases in the current discovery window. They remain metadata-only, with no direct PDF URLs and no inferred holdings:
  - *The Commissioner of Customs v. M/s Nitta Gelatin India Ltd.* — C.A. Nos. 8989–8990/2026; Diary 50472/2025; order date 2026-11-19; uploaded 19-Nov-2026 19:19:19 IST.
  - *Gujarat State Cooperative Marketing Federation Ltd. v. C.I.T., Gujarat* — C.A. No. 1620/2012; Diary 2891/2011; order date 2026-11-19; uploaded 19-Nov-2026 19:19:15 IST.
  - *Thermax Ltd. through its Deputy General Manager v. Commissioner of Customs (Import)* — C.A. No. 5454/2011; Diary 9552/2011; order date 2026-11-19; uploaded 19-Nov-2026 19:19:10 IST.
  - *Commissioner of Income Tax, Patiala v. Haryana State Counselling Society* — C.A. No. 9364/2011; Diary 4523/2011; order date 2026-11-19; uploaded 19-Nov-2026 19:19:05 IST.
  - *M/s Mitsubishi Corporation v. Commissioner of Income Tax* — C.A. Nos. 7437–7439/2012; Diary 32952/2011; order date 2026-11-19; uploaded 19-Nov-2026 17:56:37 IST.
  - *Principal Commissioner of Income Tax, Delhi 4 v. Nestle India Ltd.* — SLP(C) No. 2423/2024; Diary 616/2024; order date 2026-11-17; uploaded 19-Nov-2026 16:44:10 IST.
  - *M/s Emami Agrotech Limited v. Commissioner of Customs (Port), Kolkata* — SLP(C) No. 31153/2025; Diary 61410/2025; order date 2026-11-19; uploaded 19-Nov-2026 17:02:57 IST.
  - *Bank of Baroda v. The State Tax Officer* — C.A. No. 8724/2026; Diary 35429/2026; order date 2026-11-18; uploaded 19-Nov-2026 17:08:09 IST.
  - *M/s Giri Transport Company v. Appellate Authority for Advance Ruling, Rajasthan* — SLP(C) No. 22714/2026; Diary 34736/2026; order date 2026-11-18; uploaded 19-Nov-2026 16:41:03 IST.
  - *Commissioner of Central Excise, Panchkula v. M/s Chaque Jour Outsourcing Solutions Pvt. Ltd.* — C.A. Nos. 7400–7401/2025; Diary 24940/2025; order date 2026-11-16; uploaded 19-Nov-2026 13:58:32 IST.
- ITAT's 19-Nov What's New page lists pronouncement/cause-list PDFs. Those are lists, not signed individual decisions, and are not counted as substantive judgments.
- Targeted official-source checks did not surface a later dated CBDT/Income Tax instrument, CBIC alternate PDF, GST Council release or treaty protocol. The official Income Tax search result surfaced Notification 141/2026 dated 04-Nov-2026; MEA's treaty database responded without a new protocol.

### Current inventory snapshot

- Queue after update: **1012 records / 1012 unique IDs / 0 duplicates**; 369 direct PDF URLs; 103 candidate PDF URLs (98 candidate-only); 545 without either URL.
- Manifest: **2716 records / 2714 unique IDs / 2 duplicate IDs / 2715 downloaded / 1 pending identity verification**; **1,820,669,294 total declared bytes** (1,819,847,426 downloaded-status bytes).
- Live tree: 4,433 entries; 2,726 PDF paths; 2,459 pointer-sized PDF files (322,272 pointer-text bytes); 267 ordinary Git PDFs (258,143,183 bytes).
- Manifest paths missing from tree: 0; unmatched pointer paths: 21; manifest-declared bytes on pointer-sized paths: 1,557,260,311. These are metadata/pointer checks, not a fresh LFS payload re-hash.
- New verified PDFs: **0**; actual LFS payload bytes added: **0**; manifest unchanged; archive-wide payload re-hash not performed.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and their live LFS pointer text matches manifest SHA-256 and byte count. Neither was requeued.

### Source and execution status

- eGazette official listing surfaced, but direct page opening returned a web-reader `DisabledError`; no runner test or PDF binary was obtained. The prior runner-side TLS certificate-verification failure remains unresolved.
- Supreme Court Latest Orders page responded; the individual viewer HTML routes showed a loading shell and did not expose a direct PDF binary.
- ITAT What's New/Notice Board showed current pronouncement/cause-list listings, not individual signed order bodies.
- The active Income Tax host cooldown for `www.incometaxindia.gov.in` remains until 2026-11-19T18:43:20Z after 11 HTTP 403 failures; it was not retried.
- No runner-side host was tested, worked or failed. Latest Actions run #980 attempt 4 failed before runner allocation: job 135719152470, 0 steps, log retrieval 404 `BlobNotFound`. No collector/download attempts or LFS writes occurred.

### Highest-priority unreconciled coverage

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement/savings chain.
2. Income-tax Rules 1962 original S.O. 969(E), version cut-offs, amending notifications and corrigenda.
3. Finance Acts, Bills and memoranda by year; keep Bills and memoranda separate from enacted law.
4. Income-tax Act 2025 and Income-tax Rules 2026 commencement/version/amendment history.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU protocols with signature, entry-into-force and effective dates.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; listing pages, pronouncement lists and viewer HTML are not judgment bodies.
8. Reconcile 21 unmatched LFS pointer paths and perform an archive-wide payload re-download/re-hash.

**Coverage remains incomplete.** Main SHA at the start of this audit: `87df6fa674a60a97f952beee706261f524c3fae9`. Detailed run evidence: [run report](reports/2026/11/19/20261119T170648Z-live-first-gazette-and-court-listing-reconciliation.md).

---

## Live-first coverage audit — 19-Nov-2026 20:21 IST (2026-11-19T14:51:12Z)

### Current-release delta

The discovery window began at the previous persisted official-release sweep, 2026-11-18T11:12:00Z.

- No new dated statutory tax instrument was verified: 0 Acts/Finance Acts, Rules amendments, CBDT/CBIC notifications/circulars/orders, dated guidance/forms, GST Council publications or treaty protocols.
- Three new official court-listing candidates were added as metadata-only queue records:
  - Supreme Court, *Commissioner of Customs — Kandla Customs v. Kitchen Xpress Overseas Ltd.*, C.A. 7402/2025, Diary 21929/2025, order 18-Nov-2026; listing uploaded 19-Nov at 17:20:58 IST.
  - Supreme Court, *Nitin Khandelwal v. Principal Commissioner of Customs (Import)*, C.A. 13626/2026, Diary 14364/2025, order 19-Nov-2026; listing uploaded 19-Nov at 17:20:01 IST.
  - Delhi High Court, *AM Mining India Private Limited v. Collector of Stamps Delhi & Anr.*, W.P.(C) 13257/2026, judgment date 19-Nov-2026. The pronouncement PDF is a list, not the signed judgment.
- One previously identified Ministry of Finance eGazette listing, CG-DL-E-18112026-278035 (publish date 18-Nov-2026; title “Corrigenda to CGST Amendment rules 2026 dated 26 October 2026”), was carried into the queue as unclassified metadata only. The official PDF body was not retrieved or identity-matched.
- No new substantive judgment/order body was verified. The new court records are not counted as substantive precedent or completed case-law coverage.

### Current inventory snapshot

- Queue: **1,001 records / 1,001 unique IDs / 0 duplicates**; 369 direct PDF URLs; 103 candidate PDF URLs (98 candidate-only); 534 records without any direct or candidate PDF URL.
- Manifest: **2,716 records / 2,714 unique IDs / 2 duplicate IDs / 2,715 downloaded / 1 pending identity verification**; **1,820,669,294 total declared bytes**. Downloaded-status bytes: 1,819,847,426. Pending record bytes: 821,868.
- Live tree: 4,432 entries; 2,726 PDF paths; 2,459 pointer-sized PDF files (322,272 Git pointer-text bytes); 267 ordinary Git PDFs (258,143,183 bytes).
- Manifest paths missing from the live tree: 0. One unindexed `documents/official/` PDF alias remains (Finance Act 2025 alias; previous audit identified matching manifest SHA/size).
- Manifest-declared bytes on pointer-sized paths: 1,557,260,311. This is not an actual LFS payload re-hash. Full payload re-download/re-hash remains open.
- New verified PDFs: **0**. Actual LFS payload bytes added: **0**. No manifest media record was changed.
- Protected records rechecked: Notification 121/2026 (421,278 bytes; OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`) and DGIT(Systems) Notification 3 of 2026 (929,515 bytes; OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`). Both live manifest entries and current LFS pointer text match. Neither was requeued. This is not a fresh payload download.

### Source and execution status

All current source observations were made through web search/reader access, not from a GitHub Actions runner.

- eGazette official listing metadata surfaced; direct PDF open did not succeed in the web reader. The previously recorded runner `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved and was not re-tested.
- Supreme Court Latest Orders search listing surfaced two customs-related order entries uploaded 19-Nov. Opening the page through the reader returned “No records found”; individual order bodies and PDFs remain unresolved.
- Delhi High Court homepage and 19-Nov pronouncement list surfaced the AM Mining India stamp-duty candidate. The individual judgment is unresolved; prior written permission is required for systematic reproduction/storage.
- Income Tax e-Filing latest dated statutory item surfaced remains Notification 141/2026 (dated 04-Nov, displayed 06-Nov). CBIC Tax Information Portal search/index surfaces remain dated 28-Oct. No later statutory tax instrument was verified.
- ITAT What's New surfaced pronouncement/cause-list material uploaded 19-Nov; no individual signed tax-order body was found. Lists were not archived as judgments.
- No runner-side host test occurred. Last inspectable Actions run #979 attempt 5 failed before any step; job 135525869808 exposed 0 steps and log retrieval returned 404 `BlobNotFound`. No collector attempts, source probes, downloads or LFS writes are evidenced. A newer scheduled run after the 12:37:59 UTC manifest summary could not be independently verified.

### Highest-priority unreconciled coverage

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement/savings chain.
2. Income-tax Rules, 1962 original S.O. 969(E), exact version cut-offs, amending notifications and corrigenda.
3. Finance Acts and original Gazette binaries by year; Bills and memoranda remain separate non-enacted/explanatory records.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 commencement and amendment/version history.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU texts and protocols.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; listing metadata and cause lists do not close this gap.
8. Reconciliation of unmatched LFS pointers and archive-wide payload re-hash.

No historical media batch executed because no runner-backed collector execution was verified. No subject/year catalogue-complete status is asserted. **Coverage remains incomplete.**

Detailed run evidence: [19-Nov live-first report](reports/2026/11/19/20261119T1451Z-live-first-official-release-and-court-listing-check.md).

---

## Actions attempt audit correction — 18-Nov-2026 10:18 UTC

Collector run #975 attempts 1, 2 and 3 all failed before any workflow step; each job had 0 steps and each log retrieval returned 404 `BlobNotFound` (jobs 134680110980, 134680518710 and 134730035787). The authorized rerun initiated in this run became attempt 3 and failed the same way. Downloader attempts remain 0.

---

# Coverage audit — 18-Nov-2026 15:34 IST (2026-11-18T10:04:05Z; live-first release sweep)

## Live-first delta

The discovery window was 2026-11-18T08:50:00Z to 2026-11-18T10:04:05Z. No new dated binding Act, enacted Finance Act, Rules amendment, CBDT/CBIC notification/circular/order, dated guidance/form version, GST Council publication, or treaty protocol was confirmed.

One newly surfaced Supreme Court tax-relevant order listing was uploaded on 18-Nov-2026 at 15:12:14 IST: *South Delhi Municipal Corporation v. Sports and Leisure Apparel Ltd.*, SLP(C) No. 18215/2015, Diary No. 20171/2015, order date 27-Oct-2026. The underlying dispute concerns municipal advertisement tax under section 142 of the Delhi Municipal Corporation Act, 1957. The current order body and direct PDF are unresolved; it is queued as metadata-only and is not counted as a substantive tax judgment or archived coverage.

The substantive GST judgment *M/s. Sterling and Wilson Pvt. Ltd. v. Union of India and others*, 2026 INSC 1222, dated 16-Nov-2026, remains a carry-forward candidate from the prior checkpoint. The official Supreme Court PDF text preview identifies the parties and body. The official PDF URL is held in `candidate_pdf_url`; raw binary, final URL, `%PDF-` signature, binary first-page identity, actual byte count, SHA-256 and item-level third-party-rights review remain pending. It is not archived.

No new Income Tax, CBIC, eGazette, India Code, GST Council or treaty instrument was verified in the window. The Income Tax e-Filing Latest News page still displays Notification No. 141/2026 (dated 04-Nov, displayed 06-Nov) and Notification No. 139/2026 (dated 30-Oct, displayed 03-Nov) as its latest dated statutory entries. Undated FADS/Form 3 availability and payment-module notices were not counted as dated publications.

## Current inventory snapshot

- Queue: **985 records / 985 unique IDs / 0 duplicates**; 367 direct PDF URLs; 103 candidate PDF URLs (98 candidate-only); 520 records without any direct or candidate PDF URL.
- Manifest: **2,715 records / 2,713 unique IDs / 2 duplicate IDs / 2,714 downloaded / 1 pending identity verification**; **1,820,048,742 total declared bytes**. Downloaded-status declared bytes are 1,819,226,874. The pending Titanium Dioxide candidate declares 821,868 bytes but is not counted as downloaded.
- Live tree: 4,424 entries; 2,725 PDF paths; 2,458 LFS-pointer PDF texts (322,141 Git pointer-text bytes); 267 ordinary Git PDFs (258,143,183 bytes).
- The 2,447 manifest-listed `documents/official/` records declare 1,561,083,691 payload bytes. These are manifest-declared payload sizes, not a fresh archive-wide LFS payload re-hash.
- Manifest paths missing from the live tree: 0. The prior full pointer crosswalk still has 21 unmatched pointer paths (one Finance Act 2025 alias with matching SHA/size and 20 sample/synthetic/manual references). Archive-wide payload re-download/re-hash remains open.
- New verified PDFs: **0**. Actual LFS payload bytes added in this run: **0**. No manifest or PDF/LFS object was modified.

## Protected media

Notification 121/2026 remains downloaded at 421,278 bytes with SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. DGIT(Systems) Notification 3 of 2026 remains downloaded at 929,515 bytes with SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Their current pointer files match the recorded sizes/OIDs. Neither was requeued or re-downloaded.

## Source and execution status

All source observations in this run were made through web-reader/search access only; no host was tested from a GitHub Actions runner.

- Responded at the research layer: Supreme Court homepage/latest-orders (`www.sci.gov.in`), Income Tax e-Filing (`www.incometax.gov.in`), GST Council (`www.gstcouncil.gov.in`) and CBIC-GST (`cbic-gst.gov.in`) source surfaces.
- Search-index text only: the official `api.sci.gov.in` PDF text preview for 2026 INSC 1222; the raw binary was not retrieved.
- Direct timeouts/unavailable: eGazette catalogue/PDF retrieval, CBIC Tax Information Portal PDF endpoint, India Code handle page and ITAT judicial notice-board page. The known eGazette GitHub Actions `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; no TLS verification was disabled.
- Other recorded blockers: `www.incometaxindia.gov.in` remains on HTTP 403 cooldown until 18:27:04 UTC; CESTAT search is CAPTCHA-gated; prior GSTAT runner TLS-handshake failures remain. No CAPTCHA or access-control bypass was attempted.
- Actions collector run [#975](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44268865464), attempt 3, failed before any workflow step; zero visible steps and job-log retrieval returned 404 `BlobNotFound`. The authorized rerun also failed before runner allocation. Scheduled run #974 also failed before steps. No runner-side probes, collector attempts, downloads or LFS writes occurred. This is an Actions execution/log-storage blocker, not a source-host result.

## Highest-priority unreconciled coverage

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement/savings chain. The available India Code PDF is consolidated/annotated and does not close the original-text gap.
2. Income-tax Act, 2025 commencement, amendment history and transition/version reconciliation.
3. Finance Acts and original Gazette binaries by year. The 2011–2014 Bill/memorandum component records do not close enacted-Act gaps.
4. Original Income-tax Rules, 1962 (S.O. 969(E), 26-Mar-1962), exact version cut-offs, amending notifications and corrigenda; annual forms, instructions, schemas and validation rules.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders, including official-PDF and rights-resolution blockers.
6. DTAA/TIEA/MoU texts and protocols.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions, not cause lists or case-title metadata.
8. Reconciliation of unmatched LFS pointers and archive-wide payload re-hash.

No historical media batch executed because the Actions job did not allocate a runner. The 22 Finance Bill/memorandum records remain queued (21 PDF component candidates and one HTML-only record), with terms review pending. Coverage remains incomplete; no subject/year catalogue-complete status is asserted.

Detailed run report: [18-Nov-2026 live-first report](reports/2026/11/18/20261118T100400Z-live-first-tax-law-release-and-actions-runner-audit.md).

---

# Coverage audit — 18-Nov-2026 14:20 IST (live-first run; Supreme Court and India Code body resolution)

## Live-first delta

No new dated binding tax instrument, enacted Finance Act, Rules amendment, CBDT/CBIC notification or circular, nonbinding GST Council publication, or dated guidance/form version was confirmed after the 2026-11-18T01:40:02Z checkpoint. The Income Tax Department homepage currently exposes an undated FADS 2026 rollout/Form 3 availability notice and an integrated payment-module announcement; neither yielded a dated standalone PDF or versioned form file, so neither is counted as a new dated publication.

One previously listed Supreme Court case has advanced from title/listing metadata to body-level verification: M/s. Sterling and Wilson Pvt. Ltd. v. Union of India and others, C.A. No. 14228/2026, Diary No. 43631/2025, judgment dated 16-Nov-2026, uploaded on the Supreme Court homepage at 18:29:09 IST that day. The official PDF endpoint is now resolved and the web-reader has parsed its 28-page text; the first-page text identifies 2026 INSC 1222 and the parties. The judgment body confirms a substantive GST dispute. This is a newly resolved official document body for a previously surfaced case lead, not a new publication date.

The judgment holds that the 70:30 deemed goods/services ratio introduced by Notification No. 24/2018-Central Tax (Rate) operated prospectively from 01-Jan-2019. Circular No. 163/19/2021-GST gave assessees an option to use that ratio for specified solar power projects supplied during 01-Jul-2017 to 31-Dec-2018; it did not make the ratio compulsory for all pre-2019 transactions. The Court also held the Section 74 extended limitation/fraud premise unsustainable on these facts and found that detachable solar PV systems were not immovable property merely by being fixed to foundations for stability. The appeal was allowed and the impugned CGST orders were set aside.

Media and rights remain pending: the direct URL is stored as a candidate only in the discovery script; pdf_url remains blank. The raw binary was not obtained in this run, so there is no verified PDF signature, final redirect URL, actual byte count, SHA-256 or binary-level first-page check. The Supreme Court Copyright Policy requires due and prominent source acknowledgement and excludes third-party copyrighted material; item-level third-party review remains open. The case is not in the queue or manifest yet because the Actions job did not execute. It is not counted as archived coverage.

No historical backfill batch ran this turn. The runner/execution blocker is recorded below; the 22 Finance Bill/memorandum records remain queued as before.

Historical source-resolution (secondary workstream): the official India Code PDF at https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf was parsed by the web reader. Its first page identifies Act 43 of 1961 and 13-Sep-1961; section 1(3) states general commencement on 01-Apr-1962. The body contains later insertions/omissions and amendment footnotes through at least Act 7 of 2019 (effective 01-Apr-2020), carries the note 'Subject to verification and confirmation by the Department', and contains no explicit Finance Act 2020/2021 amendment reference in the inspected text. It is an existing queued consolidated-text candidate, not the original as-enacted Act; exact cutoff remains unknown. Raw binary downloads from both the official bitstream and official upload.indiacode.nic.in alternate failed in this execution environment, so no byte count, SHA-256 or archive claim exists. The original-as-enacted candidate remains separate and unresolved. The official Income Tax Department legacy site also exposes section-level historical versions for 1963, 1969, 1978, 1979, 1980, 1994, 1997 and 2024; at least the 1994 page bears an explicit Taxmann Publications copyright notice, so do not copy/archive those pages without item-level rights clearance. The Department hosts a separate HTML Finance Bill 1961 (Bill No. 10 of 1961), not the Income-tax Bill 1961; its 29-Nov-2025 value is a portal upload date. Official Rajya Sabha publications confirm the Income-Tax Bill 1961 existed as a Money Bill and record recommended amendments to clauses 13, 88 and 288, but the primary Bill number/text PDF remains unresolved. No historical PDF was downloaded or archived.

## Current inventory snapshot

- Queue: **978 records / 978 unique IDs**; 367 direct PDF URLs; 100 candidate PDF URLs (95 candidate-only); 516 with neither a direct nor candidate PDF URL.
- Manifest: **2,715 records / 2,713 unique IDs**; 2,714 downloaded-status records; 1 pending; **1,820,048,742 total declared bytes**. The manifest was not modified.
- Live tree: 2,725 PDF paths; 2,458 LFS pointer texts; 267 ordinary Git PDFs. LFS pointer text bytes: 322,141; ordinary Git PDF bytes: 258,143,183.
- Manifest/tree membership: 0 manifest paths missing from the tree. The last full crosswalk still has 21 unmatched pointer paths: one Finance Act 2025 alias with matching SHA/size and 20 sample/synthetic/manual PDFs. Archive-wide LFS payload re-download/re-hash remains open.
- Two duplicate manifest IDs remain: `tree-5a319ea84870e380` and `tree-62e34ef5e8c82fcd`.

## Protected media

Notification 121/2026 remains downloaded at 421,278 bytes with SHA-256/LFS pointer OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; DGIT(Systems) Notification 3 of 2026 remains downloaded at 929,515 bytes with SHA-256/LFS pointer OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Live pointer OIDs and sizes match the manifest. Neither was requeued. The underlying PDF payloads were not re-downloaded in this run.

## Source and execution status

The Income Tax e-Filing homepage and Latest News page responded at the web-reader layer. Latest dated items remain Notification No. 141/2026 (dated 04-Nov, displayed 06-Nov; effective 01-Apr-2026) and Notification No. 139/2026 (dated 30-Oct, displayed 03-Nov). The homepage also shows FADS 2026 Form 3 availability and a new integrated payment module, but without a dated standalone document/version URL.

The Supreme Court homepage, Latest Orders page and official api.sci.gov.in judgment PDF text endpoint responded. The PDF text preview identifies 2026 INSC 1222 and the case parties; raw bytes were not retrieved. The Supreme Court Copyright Policy requires prominent acknowledgement and excludes identified third-party content.

The GST Council source surface responded; no newer publication than the previously recorded 57th-meeting recommendations dated 08-Oct was surfaced. The CBIC homepage timed out and the Tax Information Portal was inaccessible through the web reader; no new CBIC instrument was verified. eGazette direct access timed out. The legacy www.incometaxindia.gov.in host remains on its recorded 24-hour HTTP 403 cooldown until 18:27:04 UTC; it was not retried. ITAT search surfaced cause lists for 19-Nov, not substantive orders. CESTAT final-order search remains CAPTCHA-gated; GSTAT direct retrieval timed out.

Push-triggered ingestion run #975 failed on attempts 1 and 2 before any workflow step; its job log returned 404 BlobNotFound. The validation workflow #182 also failed on attempts 1 and 2 before any step. Scheduled run #974, attempt 2, likewise failed before steps. No runner-side host/TLS probes, collector attempts, PDF downloads or LFS writes occurred. Exact platform-level cause was not exposed by the available job records/logs. The workflow still declares hourly cron 21 * * * *; it was not disabled or modified.

The current live tree at the start of this status update was main a81f12633eb1d4b1745bd88c0994a3456b0d2386, tree 87ce584c1bda5b483ce59a34aa779f037490a0c2. Current blob identities: queue 051a0daa8bea65d9c273aa6edcd323cb88ceb109; manifest 6fbe4447cad638495646edbc45a3b1964473dd5d; source registry 10a9aa230f263ec9f541e63e35e8ee1f5fe11469; coverage 1255249f2069f1371e99e882344f0880e539925e; backfill plan 200140f83f192e11898644c6af7287ecfa528f56; LATEST 1a5923e00a079e7bbcc6d1fd8a741e7188cac9ec; ingestion workflow 0739c35bcdef02cc511fc8e47218dba91e8b0df8.

## Highest-priority unreconciled coverage

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement/savings chain. The India Code PDF candidate is consolidated/annotated, with an uncertain cutoff, not the original Act.
2. Income-tax Act, 2025 commencement, amendments and version history.
3. Enacted Finance Acts and original Gazette binaries by year. The 2011/2012 Bill component sets and 2013/2014 Bill/memorandum records do not close the enacted-Act gaps.
4. Income-tax Rules 1962/2026, amending notifications/corrigenda, annual forms, instructions, schemas and validation rules.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC instruments.
6. DTAA/TIEA/MoU treaty texts and protocols.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions, not cause lists or case-title metadata.
8. Reconciliation of the 21 unmatched pointer paths and archive-wide LFS payload re-hash.

The Sterling and Wilson judgment is now body-confirmed but remains a candidate-only media record; it does not change archived coverage counts. Coverage remains incomplete; no subject/year catalogue-complete status is asserted. [Detailed run report](reports/2026/11/18/20261118T0840Z-live-first-supreme-court-gst-pdf-resolution-and-runner-blocker.md).

---

# Coverage audit — 18-Nov-2026 05:35 IST (2026-11-18T00:05:28Z)

## Live-first delta

No new binding tax instrument, nonbinding GST Council publication, dated official guidance/form version, or signed substantive tax judgment body was verified after the 2026-11-17T23:03:53Z checkpoint. One previously missed Supreme Court income-tax order listing (Commissioner of Income Tax v. SDFC Ireland Limited; SLP(C) 39944/2026; Diary 64137/2026) was added to the queue as metadata-only. The order viewer remains HTML/loading; no direct official PDF or first-page identity is available. This does not count as a substantive judgment.

## Current inventory snapshot

- Queue: 956 records / 956 unique IDs; 367 direct PDF URLs; 79 candidate PDF URLs (74 candidate-only); 515 without a direct/candidate PDF URL.
- Manifest: 2,715 records / 2,713 unique IDs; 2,714 downloaded; 1 pending identity verification; 1,820,048,742 total declared bytes (1,819,226,874 downloaded-status bytes and 821,868 pending bytes).
- Live tree: 2,725 PDF paths; 2,458 LFS pointer texts; 267 ordinary Git PDFs.
- Two duplicate manifest IDs remain: `tree-5a319ea84870e380` and `tree-62e34ef5e8c82fcd`.
- Previous tree crosswalk: 0 manifest paths missing from the tree; 21 unmatched pointer paths (one Finance Act 2025 alias with matching SHA/size and 20 sample/synthetic/manual reference PDFs). Archive-wide payload re-download/re-hash remains outstanding.

## Protected media

Notification 121/2026 (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`) and DGIT(Systems) Notification 3 of 2026 (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`) remain downloaded. Their current LFS pointer OIDs and sizes match the manifest. The manifest records prior materialized-binary checks for `%PDF-` and parsed first-page identity on 01-Nov-2026; neither payload was re-downloaded in this run. Neither item was requeued.

## Source and execution status

Income Tax e-Filing Latest News, Supreme Court Latest Orders and GST Council press releases responded at the web-reader layer. ITAT search results showed cause/pronouncement lists only; direct opening timed out. eGazette and CBIC Tax Information Portal direct opening timed out. CESTAT final-order search remains CAPTCHA-gated; no bypass was attempted. Prior portal discovery recorded 11 legacy Income Tax HTTP 403 failures, four GSTAT TLS handshake failures and one DGTR timeout.

No source host was tested from a GitHub Actions runner in this run. Scheduled Actions run [#973](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44194902036), attempt 2, failed before any workflow step (zero steps; job log 404 BlobNotFound). No runner-side probes, collector attempts, PDF downloads or LFS uploads occurred. Workflow cron remains `21 * * * *`.

## Highest-priority unreconciled coverage

1. Original/as-enacted Income-tax Act, 1961 and complete amendment chain.
2. Income-tax Act, 2025 commencement, amendments and version history.
3. Finance Acts, Bills and memoranda for 2011–2014 and other unreconciled years.
4. Income-tax Rules 1962/2026, amending notifications/corrigenda, annual forms, schemas and validation rules.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC instruments.
6. DTAA/TIEA/MoU treaty texts and protocols.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions, not cause lists or case-title metadata.

Coverage remains incomplete; no subject/year catalogue-complete status is asserted. [Detailed run report](reports/2026/11/18/20261118T000528Z-live-first-tax-law-discovery-and-actions-runner-blocker.md).

---

# Actions execution follow-up — 18-Nov-2026 04:47 IST

Scheduled workflow run [#973](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44194902036) and its one authorized rerun both ended in failure with zero steps. The latest job-log request returned 404 BlobNotFound. Older run #965 was also retried once and failed with zero steps. No runner-side host probes, collector attempts, new PDFs or LFS bytes resulted. This is an Actions runner/execution blocker; do not classify it as an official-host TLS result and do not disable the scheduled workflow.

The live inventory and coverage gaps below are unchanged. Continue live-release discovery first on the next successful scheduled runner, then resume historical backfill.

---

# Coverage audit — 18-Nov-2026 04:33 IST (2026-11-17T23:03:53Z)

## Live-first delta

No new official tax-law publication or substantive tax judgment body was verified after the live 18:27:04 UTC checkpoint. No new queue ID, PDF binary or LFS payload was added. The official Income Tax e-Filing page, Supreme Court Latest Orders page and GST Council press-release page responded at the web-research layer; their latest visible tax-law materials were already known/queued. The Supreme Court's latest visible upload at 17-Nov 19:22:50 IST was not a tax matter.

## Current archive inventory

- Queue: 955 records / 955 unique IDs; 367 direct PDF URLs; 79 candidate PDF URLs (74 candidate-only); 514 without a direct/candidate PDF URL.
- Manifest: 2,715 records / 2,713 unique IDs; 2,714 downloaded; 1 pending; 1,820,048,742 declared bytes.
- Live tree: 2,725 PDF paths; 2,458 LFS pointer texts; 267 ordinary Git PDFs.
- Manifest/tree membership: 0 manifest paths missing from the tree.
- 21 pointer paths not linked to a manifest path: one alias path for the already-manifested Finance Act 2025 payload (same SHA/size), and 20 sample/synthetic/manual reference PDFs. These are not 21 missing official legal documents.
- Two duplicate manifest IDs remain: `tree-5a319ea84870e380` and `tree-62e34ef5e8c82fcd`. An archive-wide LFS payload re-download/re-hash remains outstanding.

## Media and protected records

Notification 121/2026 (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`) and DGIT(Systems) Notification 3 of 2026 (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`) remain marked downloaded. Their current LFS pointer OIDs/sizes match the manifest and the manifest contains prior materialized-binary records for the `%PDF-` signature and parsed first-page identity. Neither was requeued. The payload binaries were not re-downloaded in this run.

Finance Act 2010 is marked downloaded from an official Meghalaya Gazette republication (200,571 bytes; SHA-256 `b4bf6284a7526563eb916229b9b32a8fcb10bad14aec827fb89f66ebfa3eab75`). This is not the original Gazette of India binary. Finance Act 2025 remains represented by its official Gazette record; the unmatched pointer alias resolves to that same SHA/size.

## Source and pipeline blockers

- Legacy `www.incometaxindia.gov.in` discovery recorded 11 HTTP 403 failures; one RSS feed also returned 403 and three further RSS feeds were skipped after the same-run failure. The persisted cooldown maps were empty, so repeated legacy-host retries should be avoided until cooldown handling is made durable. Prefer the current `www.incometax.gov.in` e-Filing portal.
- GSTAT discovery recorded four TLS handshake failures. No TLS verification was disabled.
- DGTR contact page timed out. DGTR media remains subject to its recorded permission requirements.
- ITAT direct notice-board open timed out; CESTAT final-order search remains CAPTCHA-gated. No bypass was attempted.
- eGazette and CBIC Tax Information Portal direct retrieval have prior timeout/TLS blockers. No runner-side source probes occurred in this audit.
- Actions run #965 retry failed before any steps; log retrieval returned 404 BlobNotFound. No collector run or LFS upload occurred.

## Highest-priority unreconciled coverage

1. Original/as-enacted Income-tax Act, 1961 and complete amendment chain.
2. Income-tax Act, 2025 commencement, amendments and version history.
3. Finance Acts, Bills and memoranda for 2011–2014 and other unreconciled years.
4. Income-tax Rules 1962/2026, amendment notifications/corrigenda, and annual forms, instructions, schemas and validation rules.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU treaty texts and protocols.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions, not cause lists or case-title metadata.

Coverage remains incomplete. The detailed run report is [here](reports/2026/11/17/20261117T230353Z-live-first-official-release-and-runner-retry-audit.md).

---

# Collector run update — 17-Nov-2026 19:14 IST (2026-11-17T13:44:35Z)

## Live-first update — 17-Nov-2026 19:14 IST

- **New official discovery:** 9 tax-relevant Supreme Court order-listing candidates dated 16–17-Nov and uploaded 17-Nov 16:37:36–18:02:31 IST were added idempotently as metadata-only queue records. Individual signed order PDFs, first-page identities and substantive holdings remain unresolved; no direct PDF URL was synthesized.
- **New binding instruments / new signed tax-decision bodies / new verified PDFs:** 0 / 0 / 0 in this run. Actual LFS payload bytes added by this run: **0**.
- **Historical reconciliation since the 10:14:38Z full check:** the live manifest now marks Finance Act, 2010 (Act 14 of 2010) downloaded from an official Meghalaya Gazette republication at 12:27:30Z. The manifest records 200,571 bytes and SHA-256 `b4bf6284a7526563eb916229b9b32a8fcb10bad14aec827fb89f66ebfa3eab75`; its LFS pointer OID and size match. The manifest note records strict-TLS retrieval, PDF signature and first-page identity. This was an intervening archive operation, not a new upload in this run; the payload was not re-fetched/rehashed now. The original Gazette of India binary remains unresolved.
- **Queue:** 955 records / 955 unique IDs; 367 direct PDF URLs, 79 candidate PDF URLs and 514 with neither. Zero duplicate/blank IDs.
- **Manifest:** 2715 records / 2713 unique IDs; 2714 downloaded-status and 1 pending; 1820048742 manifest-declared bytes. Manifest claims are not a fresh archive-wide payload rehash.
- **Tree/LFS metadata:** 2725 PDF paths; 2458 LFS pointer-text files; 267 ordinary Git PDFs. The Finance Act 2010 pointer was individually matched to its manifest SHA/size; the last archive-wide crosswalk still had 21 unmatched pointers.
- **Protected items:** 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded with live pointer OIDs/sizes matching their manifest SHA/byte counts. Notification 141/2026 and 139/2026 also remain downloaded. None was requeued.
- **Actions:** scheduled run #965 attempts 1–8 all failed before runner allocation (runner_id 0, zero steps); latest job 134074059291 log retrieval returned 404 BlobNotFound. Collector/downloader attempts: 0/0. No runner-side source probes occurred.
- **Source checks:** Supreme Court, Income Tax e-Filing, GST Council, GSTAT, CESTAT, ITAT and Allahabad High Court official listing surfaces responded at the web-research layer. eGazette and CBIC direct retrieval timed out; canonical India Code could not be opened; CESTAT final-order search is CAPTCHA-gated. Legacy www.incometaxindia.gov.in remains on HTTP 403 cooldown until 17:56:55Z.
- **Historical gaps remain:** original/as-enacted Income-tax Act 1961 and amendment chain; Income-tax Act 2025 commencement/amendments; Finance Acts 2011–14; Income-tax Rules 1962/2026 and annual forms/schema; post-2017 GST Acts/Rules/CBIC instruments; treaty protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; 21 unmatched LFS pointers and archive-wide payload rehash.

[Detailed run report](reports/2026/11/17/20261117T134435Z-live-first-supreme-court-tax-order-listings-and-historical-reconciliation.md).

---

# Collector run update — 17-Nov-2026 13:46 IST (2026-11-17T08:16:00Z)

## Live-first update — 17-Nov-2026 13:46 IST (2026-11-17T08:16:00Z)

- **New current tax-law releases verified:** 0 binding instruments, 0 nonbinding GST Council materials, 0 substantive tax judgment bodies, and 0 new dated official guidance/form versions in the check window 07:18:21–08:16:00 UTC. Delhi High Court's 17-Nov pronouncement schedule was a schedule only, not a decision body, and was not queued.
- **Historical source resolution:** the complete as-passed Finance Act, 2010 (Act No. 14 of 2010) was located in the official Gazette of Meghalaya, No. 3, Part VII, dated 16-Feb-2012. Its opening table identifies the original Gazette of India publication date as 10-May-2010; the PDF text contains sections 1–87 and the First–Twelfth Schedules. Section 1(2) deems sections 2–56 effective from 01-Apr-2010, save as otherwise provided. This is an official State Gazette republication, not the original Gazette of India binary.
- The Printing and Stationery Department's [Terms of Use](https://megpns.gov.in/terms.html) permit accurate reproduction with prominent source acknowledgement, subject to the exclusion for material explicitly identified as third-party copyright. Item-level third-party review is recorded. The candidate now has the direct official PDF URL and is eligible for strict-TLS binary validation.
- **Media status:** 0 new PDFs verified; 0 actual LFS bytes uploaded. The Finance Act 2010 candidate remains metadata-only until the runner confirms the PDF signature, parsed first-page identity, final URL, actual byte count, SHA-256 and matching LFS pointer. Original Gazette of India binary remains unresolved.
- **Queue:** 944 records / 944 unique IDs; one existing historical candidate updated, no new candidate ID.
- **Manifest:** 2714 records / 2712 unique IDs; 2713 downloaded; 1 pending; 1,819,848,171 manifest-declared bytes. Manifest unchanged; no new media claim.
- **Actions:** five workflow attempts/jobs were observed failing before runner allocation: scheduled run #965 attempt 3, plus push-triggered download/validate jobs #966/#177 and #967/#178. All five had zero steps; all five job-log requests returned 404 BlobNotFound. The collector, tests and runner-side source/TLS probes did not execute. No TLS verification was disabled.
- **Source checks:** Meghalaya Printing and Stationery PDF/terms, Income Tax e-Filing search surface, GST Council press-release page and Delhi High Court pronouncement schedule responded at the web-reader layer. Supreme Court latest-orders page initially returned empty; a subsequent refresh confirmed two already-queued tax-related 16-Nov orders uploaded 17-Nov at 10:32:16 and 11:55:56 IST; viewer pages remain HTML/loading and direct PDFs unresolved; CBIC Tax Information Portal timed out; CESTAT final-order search remains CAPTCHA-gated; ITAT search surfaced lists only. eGazette was not runner-tested.
- **Coverage remains incomplete.** Highest-value gaps: original as-enacted Income-tax Act 1961; Income-tax Act 2025 commencement/amendment history; Finance Acts 2011–14 and original Gazette binaries; Income-tax Rules 1962/2026 and annual forms/schema; GST Acts/rules and post-2017 CBIC instruments; treaty protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and the outstanding pointer/payload hash reconciliation.
- **Automation run-start state:** main SHA 47d931dc78ab2d898a82480561ebdd83b374f30e; tree 08ea852692183b8e81cc5255f2a216f03e2adcd3; queue blob 92070f3b2d5d0ca640d9b9d35bf63760b387b4d7; manifest blob f887388d78c92e88edf6e2515435dd77c30c5dec. **Historical source-resolution batch began at** main SHA 46b4891c0b53ae1cbfc45bef05c83ae611a4ce5f. The queue and source registry were updated; the manifest was intentionally not changed because no PDF binary was validated.


---

## Live coverage follow-up — 17-Nov-2026 12:48 IST / 07:18 UTC

Two Supreme Court tax-relevant order listings dated 16-Nov-2026 and uploaded 17-Nov-2026 were added to the queue as metadata-only candidates. The official viewer pages are HTML; direct PDF binaries, first-page identity and substantive holdings remain unverified. No historical candidates or media were added.

- Queue: **944 / 944 unique**; 366 PDF URLs, 79 candidate-PDF URLs, 504 with neither.
- Manifest: **2,714 / 2,712 unique / 2,713 downloaded / 1 pending**; **1,819,848,171 declared bytes**.
- New verified PDFs: **0**; actual LFS bytes added: **0**. The latest Actions run failed before runner allocation, so no collector or runner-side host tests executed.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded with live pointer OIDs/sizes matching their manifest SHA-256 and byte counts.
- Coverage remains **incomplete**. Subject/year catalogues are not reconciled; the original/as-enacted Income-tax Acts, annual Finance Acts/Bills/memoranda, Income-tax Rules and forms, GST Acts/Rules/CBIC instruments, treaty protocols, substantive court/tribunal decisions, 21 unmatched LFS pointers and archive-wide payload rehash remain open.

[Detailed run report](reports/2026/11/17/20261117T071821Z-live-first-supreme-court-order-discovery-and-actions-retry.md).

---
## Live coverage follow-up — 2026-11-17 09:46 IST / 04:16 UTC

**One nonbinding GST Council administrative material candidate added; no new tax-law media and no completeness claim.**

- Newly discovered: GST Council Office Memorandum F.No.1414/Re-constitutionofofficerscommittees/GSTCS/2026, dated 03-Nov-2026, reconstituting Officers’ Committees under GST. Added to queue as nonbinding administrative material.
- The official Copyright Policy requires prior email permission; candidate is held with `permission_required`. No PDF binary was downloaded or archived; no manifest/LFS change.
- Queue **942 / 942 unique**; manifest **2,714 / 2,712 unique / 2,713 downloaded / 1 pending**, **1,819,848,171 declared bytes**. New verified PDFs **0**; LFS bytes added **0**.
- No new binding tax instrument or substantive judgment body verified. Historical gaps remain unchanged; coverage is incomplete.

[Follow-up report](reports/2026/11/17/20261117T041634Z-gstcouncil-om-discovery-and-rights-hold.md).

---

## Live coverage checkpoint — 2026-11-17 09:37 IST / 04:07 UTC

**No new verified tax-law media; no completeness claim.**

- New binding instruments: **0**; substantive tax judgment bodies: **0**; new queue IDs: **0**. eGazette 277958/277959 and 277953 remain unresolved listing leads; generic MoF row 277955 lacks identity and is not classified from title alone.
- Income Tax Latest News remains at Notification 141/2026 (06-Nov listing); CBIC portal last updated 13-Nov with latest visible dated items on 28-Oct; GSTAT E-Journal coverage remains through 31-Aug-2026.
- Delhi HC's 17-Nov pronouncement list includes GST W.P.(C) 7639/2025 and 8990/2025 for 14:30 IST; it is not the judgment body. No new decision PDF was verified.
- Queue **941 / 941 unique**; manifest **2,714 / 2,712 unique / 2,713 downloaded / 1 pending**, **1,819,848,171 declared bytes**. New PDFs **0**; LFS payload bytes added **0**.
- Actions run #962 attempt 4 failed before runner allocation (zero steps; logs 404 BlobNotFound). No collector or runner-side host tests ran.
- Historical gaps remain: original Income-tax Act 1961/amendment chain; Act 2025 commencement/amendments; Finance Acts/Bills/memoranda by year; Income-tax Rules 1962/2026 and annual forms/validation versions; GST Acts/Rules/CBIC instruments; treaty protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; 21 unmatched LFS pointers and archive-wide payload rehash.

[Detailed run report](reports/2026/11/17/20261117T0407Z-live-first-tax-law-discovery-and-runner-retry.md).

---

## Live coverage checkpoint — 2026-11-17 05:40 IST / 00:10 UTC

**No new tax-law media; no completeness claim.**

- Confirmed newly published tax instruments since the previous 22:06 UTC checkpoint: **0**. The prior 16-Nov eGazette leads 277959/277958 remain unresolved listing metadata; no new 17-Nov Gazette instrument was verified.
- Delhi High Court’s official 17-Nov pronouncement list identifies two GST matters (W.P.(C) 7639/2025, ISP Technologies Private Limited; W.P.(C) 8990/2025, Logix Realtors Private Limited) for pronouncement at 14:30 in Court No. 6. The list is not a judgment body; follow up after pronouncement.
- Supreme Court Diary No. 43631/2025 (M/S Sterling and Wilson Pvt Ltd v Union of India; C.A. 14228/2026; judgment dated 16-Nov) is a recovered GST case lead based on a CC-BY-4.0 secondary index. The official viewer is HTML and direct PDF/first-page validation is unresolved. A narrow exact-case metadata-discovery fix and regression test were committed; no third-party copy was archived and the candidate is not yet in the queue.
- Queue remains **941 / 941 unique**; manifest remains **2,714 / 2,712 unique / 2,713 downloaded / 1 pending**, with **1,819,848,171 declared bytes**. No new queue ID, PDF or LFS payload was added.
- Tree contains 2,724 PDF paths: 2,457 LFS pointer-text files and 267 ordinary Git PDFs. The last pointer crosswalk remains 2,436 matched / 21 unmatched; no fresh archive-wide LFS payload rehash.
- Actions scheduled/push/validation runs failed before runner allocation (no steps; logs 404 BlobNotFound). No collector attempts or runner-side host tests occurred.
- Historical coverage remains incomplete: original Income-tax Act 1961/amendment chain; Income-tax Act 2025 commencement/amendments; annual Finance Acts/Bills/memoranda; Income-tax Rules 1962/2026 and forms/validation versions; GST Acts/Rules/CBIC instruments; treaty protocols; substantive signed court/tribunal decisions; 21 unmatched LFS pointers and full payload rehash.
- [Detailed run report](reports/2026/11/17/20261117T0010Z-live-first-discovery-and-case-filter-fix.md).

---

## Live coverage checkpoint — 2026-11-17 03:36 IST / 2026-11-16 22:06 UTC

**Discovery-only update; no verified new tax-law media and no completeness claim.**

- Official eGazette now exposes two additional 16-Nov-2026 Ministry of Finance catalogue leads: `CG-DL-E-16112026-277959` (“Central Excise Notifications”) and `CG-DL-E-16112026-277958` (“Appointment of Common Adjudication Authority”). The listing gives an issue date, not a posting time; it cannot establish whether they appeared after the previous 18:12 UTC check. Exact instrument identity/effective date and direct PDF URLs remain pending; 277958 is unclassified until its PDF is inspected.
- Previously surfaced eGazette 277953 and weekly issues 277932/277933 are not new. The weekly issues remain multi-ministry/multi-subject containers, not tax-law classifications.
- Income-tax e-Filing newest visible item remains Notification 141/2026 (listed 06-Nov); CBIC Tax Information Portal latest visible update remains 28-Oct; GST Council latest substantive set remains the 57th-meeting recommendations; no new signed substantive court/tribunal decision PDF was verified.
- Queue: **941 entries / 941 unique IDs**; no new queue IDs persisted. Manifest: **2,714 records / 2,712 unique IDs / 2,713 downloaded-status / 1 pending identity**; **1,819,848,171 manifest-declared bytes**. These are the latest committed live inventory figures; manifest bytes are not a fresh payload rehash.
- Git tree: **2,724 PDF paths**; **2,457 LFS pointer-text files**; **267 ordinary Git PDF blobs / 258,143,183 bytes**. Last documented crosswalk: 2,436 matched pointers / 21 unmatched; matched pointer-declared payload 1,556,439,188 bytes. Pointer sizes are not actual payload bytes.
- New verified PDFs: **0**. Actual LFS payload bytes added: **0**. The Actions runner failed before allocation, so the collector made no download attempts and historical backfill did not advance.
- [Run report](reports/2026/11/16/20261116T2206Z-live-first-release-discovery-and-actions-runner-retry.md) contains source checks, blob SHAs, runner failures, cooldowns and historical gaps.

## Live coverage checkpoint — 2026-11-16 07:43 IST

**Measured live inventory only; this is not a completeness claim.**

- Discovery window: 16-Nov-2026 01:08:19–02:13:35 UTC. No new binding tax instrument, dated official guidance version or signed substantive tax-decision body was verified; no new queue IDs, PDFs or LFS payload bytes.
- Two existing GSTAT administrative candidates now appear with 15-Nov-2026 dates in the Latest Updates table, while the homepage cards retain 03-Nov and 01-Aug. The exact publication dates and attachments remain unresolved; existing candidates remain metadata-only.
- Queue: **941 records / 941 unique IDs / 0 duplicates**; 576 have no direct/candidate PDF URL. Queue blob SHA remains `60c64882bfed969b6b142f704e9bb46c4d046497`. The metadata-only checkpoint write hit a transient HTTP/2 transport error, so the queue file itself remains unchanged.
- Manifest: **2,714 records / 2,712 unique IDs / 2,713 downloaded-status / 1 pending identity**; **1,819,848,171 manifest-declared bytes**. Manifest blob SHA remains `a6ed7cd4b5a8abfe903cd1367d074006fe11f50d`. These declarations are not a fresh payload rehash.
- Tree: **4,402 entries**; 2,724 PDF paths; 2,457 pointer-sized files; 2,436 pointer paths matched to manifest paths and 21 unmatched. Matched pointer payload declarations total 1,556,439,188 bytes; pointer text is 319,286 bytes for matched pointers (322,010 bytes for all pointer-sized files). Ordinary Git PDFs: 267 files / 258,143,183 bytes. No payload was added or rehashed in this run.
- Historical correction: the official India Code-hosted Finance Act 2010 extract contains sections **78–82**, not only section 78 and not the complete Act. The complete original Finance Act 2010 remains missing. The Income-tax Rules 1962 official PDF candidate remains queued with unknown cutoff; the `www.incometaxindia.gov.in` cooldown remains active until 16-Nov-2026 14:41:03 UTC.
- GitHub Actions [run #957](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43771921428), attempt 3, failed before visible steps; job 133047775497 returned an empty step list and log retrieval returned 404 `BlobNotFound`. Collector attempts/failures: 0/0. No runner-side source reachability data was available.
- Current dated report: [2026-11-16 live-first sweep and historical source audit](reports/2026/11/16/20261116T021335Z-live-first-official-tax-law-sweep-gstat-and-historical-source-audit.md).

**Outstanding coverage remains substantial:** original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Rules 1962/2026 and annual forms/validation rules; complete Finance Acts/Bills/memoranda including the full Finance Act 2010; original GST Acts and post-2017 amendments; CBIC instrument series; treaties/protocols; signed SC/HC/ITAT/CESTAT/GSTAT judgments; 21 unmatched pointer paths and a full LFS payload rehash.

---

## Live coverage checkpoint — 2026-11-16 06:38 IST

**Measured live inventory only; not a completeness claim.**

- Queue: **941 records / 941 unique IDs / 0 duplicates**; queue SHA `60c64882bfed969b6b142f704e9bb46c4d046497`.
- Manifest: **2,714 records / 2,712 unique IDs / 2,713 downloaded-status / 1 pending identity**; **1,819,848,171 manifest-declared bytes**; manifest SHA `a6ed7cd4b5a8abfe903cd1367d074006fe11f50d`.
- Tree: **4,399 entries**, 2,724 PDF paths, 2,457 pointer-sized PDF blobs (322,010 pointer-text Git bytes) and 267 ordinary Git PDF blobs (258,143,183 Git bytes). Existing crosswalk: 2,436 manifest-matched pointers / 21 unmatched.
- Manifest-declared payload bytes for matched pointers: **1,556,439,188**; not a fresh LFS payload rehash. Explicit media-verification subset: **33 records / 36,369,157 bytes**. Full archive-wide payload rehash remains outstanding.
- Official release discovery from 15-Nov 21:04:21 UTC to 16-Nov 01:08:19 UTC found **0 new primary-verified tax instruments, 0 new dated guidance versions, 0 new substantive tax-decision bodies, 0 new queue IDs, 0 new verified PDFs and 0 actual LFS payload bytes added**. The 14-Nov weekly Gazette issues 277905–277907 remain unclassified, already-queued scope-review candidates; direct PDFs were inaccessible. No title-only classification was made.
- Income Tax e-Filing latest dated statutory items remain 141/2026 (04-Nov; listed 06-Nov) and 139/2026 (30-Oct; listed 03-Nov); the 27-Oct Rule 281A item is a proposal. CBIC-GST homepage surfaced no newer item. CBIC Tax Information Portal returned 502. GST Council's latest press release remains the 57th Meeting recommendations dated 08-Oct (nonbinding until implemented). ITAT surfaced lists, not individual signed orders; Supreme Court latest visible order is 05-Nov and non-tax. CESTAT search requires CAPTCHA; GSTAT direct retrieval timed out. These are web-reader observations, not runner tests.
- Both attempts of Actions [#957](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43771921428) failed before runner allocation (jobs 132989498801 and 133011163647; runner_id=0; zero steps; both log downloads returned 404 `BlobNotFound`). No collector execution or runner-side host probes occurred. Collector attempts/failures are 0/0, not successful ingestion metrics.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 were not requeued. Their live LFS pointer OIDs/sizes were re-fetched and match the previously verified manifest records; underlying payloads were not re-downloaded.
- Highest-value gaps remain: original Income-tax Act 1961 and amendment history; Income-tax Act 2025 provenance; Finance Acts/Bills/memoranda 2009–2014 and full Finance Act 2010; Income-tax Rules 1962/2026 and forms/schemas; GST Acts/Rules/CBIC series; treaty/protocol corpus; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; 21 unmatched LFS pointers and full payload rehash.

Detailed run record: [20261116T010819Z live-first official tax-law sweep and Actions startup audit](reports/2026/11/16/20261116T010819Z-live-first-official-tax-law-sweep-and-runner-startup-audit.md).

## Live coverage checkpoint — 2026-11-15 20:38 IST

**This is a measured inventory snapshot, not a completeness claim.**

- Download manifest: 2,714 records, 2,712 unique document IDs, 2,713 marked downloaded, 1 pending identity; 1,819,848,171 declared bytes. Two duplicate IDs are duplicate legacy paths with identical SHA-256 and byte counts.
- Queue: 941 records, 941 unique IDs, no duplicate IDs. The last stored integrity audit references older main/queue SHAs; the live count was independently recounted.
- Git tree PDF inventory: 2,724 paths = 2,457 LFS pointer files and 267 ordinary Git PDF blobs. Ordinary Git PDFs total 258,143,183 bytes. Of the pointer paths, 2,436 match manifest paths and 21 remain unmatched.
- Detailed media evidence: 33 manifest records carry verified LFS media metadata, totaling 36,369,157 bytes. This is only the verified subset; no full archive-wide LFS payload rehash was performed. Pointer-file byte totals and manifest-declared bytes must not be presented as verified LFS payload totals.
- Current release check through 15:08:39 UTC found no new in-scope binding tax instrument, dated statutory guidance version or substantive tax judgment body. No new PDF or LFS bytes were added.
- The Income-tax Rules, 1962 source lead points to a 3-page Form No. 3CL extract, not the full consolidated Rules. It is not evidence of Rules coverage; the source's version/cutoff and reuse permission remain unresolved.

### Highest-priority unreconciled catalogues

1. Income-tax Act, 1961 as enacted and complete amendment/commencement history.
2. Income-tax Act, 2025 original text, commencement and amendment provenance.
3. Finance Acts, Bills and explanatory memoranda by year, especially 2009–2014 and complete Finance Act 2010 materials.
4. Income-tax Rules, 1962 and 2026, amendment notifications, corrigenda, annual forms, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC Rules, circulars and orders.
6. DTAA/TIEA/MoU/protocol texts with signature, notification, commencement and effective dates.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decision bodies rather than listing pages, cause lists or pronouncement lists.
8. Reconcile the 21 unmatched LFS pointer paths and complete an archive-wide LFS payload rehash.

**Runner limitation:** latest scheduled Actions #952 and push runs #953/#954 failed before visible steps; job-log retrieval returned 404 BlobNotFound. No runner-side host reachability or collector execution is verified. See [the 15-Nov run report](reports/2026/11/15/20261115T150839Z-live-first-official-release-and-archive-audit.md).

## 15-Nov-2026 12:27 UTC — court copyright rights and ingestion controls

No new official tax-law publication was verified in the 11:07:48–12:27:12 UTC discovery window. The two court-source additions are historical backfill, not newly published releases.

- **2026 INSC 1171 (Supreme Court):** the official SCI Copyright Policy permits reproduction with prominent source acknowledgement and excludes identified third-party material. The existing candidate now records this public licence and third-party review. Raw PDF/LFS validation remains pending.
- **2026:DHC:9812-DB (Delhi High Court):** the official court Copyright Policy requires proper permission by email, and its Terms & Conditions prohibit systematic database creation and storage in an electronic retrieval system without prior written permission. The queue candidate is explicitly held as `permission_required`; do not retrieve or archive its PDF until written permission/legal clearance. The statutory court-judgment exception is not assumed to override the court's express site restriction.
- Downloader permission policies now encode the Supreme Court public reproduction licence and the Delhi High Court written-permission hold; regression tests were added but have not been executed in a runner.

Queue remains **939 / 939 unique / 0 duplicates**; 363 direct PDF URLs, 79 candidate URL records (74 candidate-only), 502 without either. Manifest remains **2,714 / 2,712 unique / 2 duplicate IDs**, 2,713 downloaded-status, 1 pending identity, **1,819,848,171 declared bytes**. New verified PDFs and actual LFS bytes added: **0 / 0**. Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain verified and were not requeued. No manifest or PDF/LFS media was changed.

Actions #952 and run #948 attempt 7 failed before runner allocation (runner_id=0, zero steps; log retrieval 404 BlobNotFound). No collector attempts or runner-side probes. No host is labelled runner-working or runner-failing. Coverage remains incomplete: original Acts/amendment histories; Finance Acts/Bills/memoranda 2009–2014; Income-tax Rules 1962/2026; GST Acts/Rules/CBIC series; treaties/protocols; substantive court/tribunal corpus; raw media validation for 2026 INSC 1171 and 536; Delhi HC written permission; full LFS rehash and 21 unmatched pointers.

Detailed run record: [20261115T121528Z live-first release sweep and Supreme Court source resolution](reports/2026/11/15/20261115T121528Z-live-first-release-sweep-and-supreme-court-source-resolution.md).

---

## 15-Nov-2026 12:22 UTC — historical court-source expansion

No new in-scope tax instrument, dated statutory-guidance version or substantive tax-decision body was published/verified in the 11:07:48–12:22:04 UTC release window. The 13-Nov eGazette customs candidates remain queued; direct Gazette PDFs were inaccessible in web retrieval. Official Income Tax e-Filing, CBIC-GST and GST Council pages show no newer dated statutory material; ITAT's 13-Nov uploads are procedural lists/notices, and CESTAT's 13-Nov uploads are dispatch reports.

Two substantive tax decisions now have official PDF endpoints represented in the backfill queue:
- **2026 INSC 1171**, *Principal Commissioner of Income Tax, Bhubaneswar v. Orissa Mining Corporation Ltd.* and connected appeals, dated 28-Oct-2026. Existing candidate enriched with official Supreme Court PDF URL and first-page identity.
- **2026:DHC:9812-DB**, *Commissioner of Customs (Export) v. G.D. Manglam Exim Pvt. Ltd.* and connected exporters, CUSAA 92/2025 and connected matters (22 appeals), pronounced/uploaded 04-Nov-2026. New high-value candidate added with the official 88-page Delhi High Court PDF endpoint and first-page identity.

Both are **metadata/source resolution only**. Neither has runner-side raw `%PDF-` validation, final URL, actual byte count, SHA-256 or matching LFS pointer. Neither is counted as archived media.

Live state: queue **939 records / 939 unique IDs / 0 duplicates**, 363 direct PDF URLs, 79 candidate URL records (74 candidate-only), 502 without either. Manifest **2,714 records / 2,712 unique IDs / 2 duplicate IDs**, 2,713 downloaded-status and 1 pending identity, **1,819,848,171 declared bytes**. New verified PDFs and actual LFS payload bytes added: **0 / 0**. The latest complete LFS crosswalk remains 2,457 pointers, 2,436 manifest-matched pointers, 267 ordinary-Git PDFs and 21 unmatched pointer paths; no full payload rehash.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded with verified manifest records and matching pointer OID/size; neither was requeued. Their full binaries were not rematerialized/rehashed in this run.

Actions #952 and run #948 attempt 7 failed before runner allocation (runner_id=0, zero steps; log retrieval 404 BlobNotFound). No collector attempts or runner-side source probes occurred. The Supreme Court and Delhi High Court official PDF endpoints responded in web research; eGazette direct PDFs and CBIC Tax Information direct opening remain inaccessible in web retrieval; CESTAT final-order search is CAPTCHA-gated. No host is labelled runner-working or runner-failing.

Coverage remains incomplete. Open priorities: original as-enacted Income-tax Acts and amendment/commencement histories; Finance Acts/Bills/memoranda 2009–2014, especially Finance Act 2010 original Gazette binary; Income-tax Rules 1962/2026; GST Acts/Rules/CBIC series; treaty/protocol texts; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; raw media validation for 2026 INSC 1171, 2026 INSC 536 and 2026:DHC:9812-DB; full LFS payload rehash and 21 unmatched pointer paths. No subject/year catalogue is marked complete.

Detailed run record: [20261115T121528Z live-first release sweep and Supreme Court source resolution](reports/2026/11/15/20261115T121528Z-live-first-release-sweep-and-supreme-court-source-resolution.md).

---

## 15-Nov-2026 12:15 UTC — current live-first coverage checkpoint

No new in-scope official tax instrument, dated statutory-guidance version or substantive tax-decision body was verified in the 11:07:48–12:15:28 UTC window. The official Income Tax e-Filing, CBIC-GST and GST Council surfaces were rechecked; the latest dated statutory items remain already represented. eGazette's surfaced Finance Ministry entries remain dated 13-Nov and existing customs candidates remain queued; direct official PDF endpoints were inaccessible in this web pass. ITAT's 13-Nov uploads were procedural lists/notices, and CESTAT's 13-Nov uploads were dispatch reports. No runner was allocated, so these are web observations only.

One existing high-value historical candidate was enriched: **2026 INSC 1171**, *Principal Commissioner of Income Tax, Bhubaneswar v. Orissa Mining Corporation Ltd.* and connected appeals, judgment dated 28-Oct-2026. The official Supreme Court 13-page PDF endpoint was parsed and first-page identity confirmed; its URL and identity groups were added to the existing queue candidate. This is **not** a media archive: runner-side raw `%PDF-`, final URL, byte count, SHA-256 and matching LFS pointer remain pending.

Live state after metadata updates: queue **938 records / 938 unique IDs / 0 duplicates**, 362 direct PDF URLs, 79 candidate URL records (74 candidate-only), 502 without either; manifest **2,714 records / 2,712 unique IDs / 2 duplicate IDs**, 2,713 downloaded-status and 1 pending identity, **1,819,848,171 manifest-declared bytes**. New verified PDFs and actual LFS payload bytes added: **0 / 0**. The latest complete LFS crosswalk remains 2,457 pointers, 2,436 manifest-matched pointers, 267 ordinary-Git PDFs and 21 unmatched pointer paths; no full payload rehash.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded with verified manifest records and matching LFS pointer OID/size; neither was requeued. Their actual binary payloads were not rematerialized/rehashed in this run.

Scheduled Actions #952 and retry attempt 7 of #948 failed before runner allocation (runner_id=0, zero steps; log retrieval 404 BlobNotFound). No collector attempts or runner-side source probes occurred. No host is labelled runner-working or runner-failing. eGazette direct PDF retrieval and CBIC Tax Information direct opening remain blocked in web retrieval; the prior eGazette runner TLS failure remains unresolved. CESTAT final-order search remains CAPTCHA-gated.

Coverage remains incomplete. Open priorities: original as-enacted Income-tax Acts and amendment/commencement histories; Finance Acts/Bills/memoranda 2009–2014, especially the original Finance Act 2010 Gazette binary; Income-tax Rules 1962/2026; GST Acts/Rules/CBIC series; treaties/protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; full LFS payload rehash and 21 unmatched pointers. No subject/year catalogue is marked complete.

Detailed run record: [20261115T121528Z live-first release sweep and Supreme Court source resolution](reports/2026/11/15/20261115T121528Z-live-first-release-sweep-and-supreme-court-source-resolution.md).

---

## 15-Nov-2026 07:09 UTC — live catalogue and media checkpoint

No new in-scope official tax-law publication or substantive tax-decision body was verified in the 04:31:28–07:09:16 UTC discovery window. The Income Tax Department's latest dated statutory news remains Notifications 141/2026 and 139/2026, both already present in the manifest; the 14-Nov eGazette weekly issues 277905–277907 remain scope-review candidates, not classified law. DGTR's 13-Nov notices remain queued but permission-gated. ITAT/CESTAT listings checked in this pass were procedural lists/dispatch reports, not substantive decision bodies.

Live state: queue 938 unique records; manifest 2,714 records / 2,712 unique IDs, 2,713 downloaded-status and one pending identity, 1,819,848,171 declared bytes. Current PDF crosswalk: 2,457 LFS pointer files, 2,436 manifest-matched pointers declaring 1,556,439,188 payload bytes, 267 ordinary-Git PDFs (258,143,183 bytes), and 21 unmatched pointer paths. No full LFS payload rehash was performed. New verified PDFs and LFS bytes added this pass: 0 / 0.

Actions #948 attempt 4 and push run #951 failed before runner allocation (zero visible steps; log retrieval 404 BlobNotFound). No collector or runner-side source probes ran. Historical coverage remains incomplete: original Income-tax Acts/amendment histories, Finance Act 2010 and 2009–2014 Finance Acts/Bills/memoranda, Income-tax Rules 1962/2026, GST Acts/Rules/CBIC series, treaties/protocols, substantive signed tax decisions, and unmatched LFS pointer/payload reconciliation. No subject/year catalogue is marked complete.

Detailed evidence: `research/reports/2026/11/15/20261115T070916Z-live-first-discovery-actions-runner-retry.md`.

---

## 15-Nov-2026 04:31 UTC — rights hold for Meghalaya Gazette republication

The Meghalaya Police Terms of Use contain both a limited non-commercial reproduction permission and a Legal Notice Policy stating that downloads are only for personal non-commercial use and no further reproduction is permitted. This is ambiguous for an archival/rehosting workflow. Require written clarification/authorization before downloading, copying or redistributing the Finance Act 2010 republication. No media is archived.

## 15-Nov-2026 04:27 UTC — Finance Act 2010 source cross-check

The existing Finance Act 2010 historical candidate now has an official Meghalaya State Gazette republication (16-Feb-2012; original Gazette date 10-May-2010; host terms restrict reuse) and an [India Code legacy-upload extract](https://upload.indiacode.nic.in/showfile?actid=AC_DL_64_854_00004_00004_1552646831403&filename=noti_cst_act_2010.pdf&type=notification) covering sections 78–82 only (CST amendments; URL parameter `type=notification` is misleading; reuse terms unresolved). Neither is a verified media archive. The 2010-11 Union Budget archive confirms Finance Bill and memorandum components already represented in the queue as Bill-stage/nonbinding documents, terms-review-pending. No new queue IDs or PDFs. The original Gazette of India binary remains unresolved.

# Live-first tax-law collector — 15 November 2026, 04:18 UTC

## Current live repository state

- Main at documentation refresh: `776a10c18c7f81c774a750b206f92a62f51ba35e`; tree SHA `db7e88d61761e9f78f136488db5bf2818648e50e`; **4,389** entries, recursive tree not truncated.
- Queue: **938 records / 938 unique IDs / 0 duplicates**; 361 direct PDF URLs; 79 candidate PDF URL records (74 candidate-only); 503 without either.
- Manifest: **2,714 records / 2,712 unique IDs / 2 duplicate IDs**; 2,713 downloaded-status and 1 pending identity; **1,819,848,171 manifest-declared bytes**. Last collector summary is stale at 2026-11-14 20:17:38 UTC.
- PDF/LFS crosswalk: 2,724 PDF paths; 2,457 LFS pointer texts / 322,010 Git bytes; 2,436 manifest-matched pointers declaring 1,556,439,188 payload bytes; 267 ordinary-Git PDFs / 258,143,183 Git bytes; 21 unmatched pointer paths. No full LFS payload rehash this pass.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain media-verified in the manifest; live pointer OIDs/sizes match. Neither was requeued.
- New verified PDFs: **0**; actual LFS bytes added: **0**.

## Discovery-first delta

- No new binding tax instruments, dated guidance versions, substantive tax-decision bodies or current-release queue IDs were verified between 00:09:31 and 04:18:12 UTC on 15-Nov-2026.
- Income Tax e-Filing latest dated item remains Notification 141/2026 (listed 06-Nov); CBIC-GST's What's New list remains HSNS Cess Notifications 01/02/03 of 2026 and Advisory 09/2026; GST Council's latest substantive material remains 57th Meeting recommendations/FAQs dated 08-Oct.
- eGazette surfaced 14-Nov non-tax index subjects; weekly issues 277905–277907 remain queued for scope review. No title-only classification or PDF-media claim was made.
- One existing Finance Act 2010 historical candidate was enriched with an official Meghalaya Gazette republication source. Terms restrict reproduction to non-commercial research/private study/review/news reporting with attribution; other reproduction requires authorization. It remains metadata-only and is not the original Gazette of India binary.
- Actions run #948 attempt 3 failed before visible steps (runner_id=0, zero steps, log 404 BlobNotFound). No collector execution or runner source probes.

## Source and historical blockers

- eGazette and CBIC Tax Information direct opens timed out; eGazette's prior strict-TLS runner certificate failure remains. No TLS bypass.
- Supreme Court, ITAT and GSTAT direct pages timed out; CESTAT final-order search remains CAPTCHA-gated.
- Legacy Income Tax India host remains on HTTP 403 cooldown until 04:20:21 UTC.
- Highest-value gaps: original Income-tax Act 1961 and 2025 provenance/amendment histories; Finance Acts/Bills/memoranda 2009–2014 (especially Finance Act 2010 original Gazette binary); Income-tax Rules 1962/2026 and forms/schemas; GST Acts/Rules/CBIC instruments; treaties/protocols; substantive signed court/tribunal decisions; 21 unmatched pointer paths and full LFS payload rehash.

**No subject/year catalogue is complete. Coverage remains incomplete.**

Detailed run record: [research/reports/2026/11/15/20261115T041812Z-live-first-release-sweep-actions-runner-and-finance-act2010-source-lead.md](research/reports/2026/11/15/20261115T041812Z-live-first-release-sweep-actions-runner-and-finance-act2010-source-lead.md).

---

# Live-first tax-law collector — 15 November 2026, 00:10 UTC

## Current live repository state

- Main at refresh: `28371d0eb657e3886902a6c2644639ef2afb4af5`; root tree SHA: `b80742938d948f0a28db68c8035c43fa6e91abbd`; 4387 entries, recursive tree not truncated.
- Queue: **938 records / 938 unique IDs / 0 duplicates**; 361 direct PDF URLs; 79 candidate-URL records; 503 without either.
- Manifest: **2714 records / 2712 unique IDs**; {"downloaded":2713,"pending_identity_verification":1}; **1,819,848,171 manifest-declared bytes**. These are manifest claims, not a fresh full binary rehash.
- Last stored collector summary predates this pass; Actions did not allocate a runner, so no current collector summary exists.
- Latest complete PDF/LFS crosswalk (14-Nov 22:10 UTC): 2,724 PDF paths; 2,457 LFS pointer texts / 322,010 Git bytes; 2,436 manifest-matched pointers declaring 1,556,439,188 payload bytes; 267 ordinary-Git PDFs / 258,143,183 Git bytes; 21 unmatched pointer paths. Only 33 records carry structured media-verification objects (36,369,157 recorded bytes). No full LFS payload rehash this pass.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain `downloaded` with `media_verification.status=verified`; their current pointer OIDs/sizes match the manifest. Neither was requeued.

## Discovery and ingestion delta

- New binding tax instruments: **0**; new dated statutory guidance versions: **0**; new substantive tax-decision bodies: **0**; new queue IDs: **0**.
- New verified PDFs: **0**; actual LFS payload bytes added: **0**.
- Income Tax e-Filing's latest dated items remain 141/2026 and 139/2026; the 27-Oct Seventh Amendment Rules entry remains a proposal. GST Council's latest press release remains the 57th Meeting recommendations dated 08-Oct (nonbinding until implemented).
- CESTAT's latest visible 13-Nov uploads are administrative dispatch reports; final-order search is CAPTCHA-gated. Supreme Court latest Orders shows a non-tax order dated 05-Nov and Latest Judgements shows no documents. No new substantive tax judgment body was verified.
- eGazette direct open timed out; CBIC-GST and CBIC Tax Information direct opens were unavailable; GSTAT returned 502. Prior strict-TLS failures remain; no TLS or CAPTCHA bypass.

## Actions and source blockers

- [Scheduled workflow run #947](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43651118067) attempt 1 and rerun attempt 2 both failed before visible steps. Latest job `132636737942` reports `runner_id=0`, empty runner name, zero steps, and job-log retrieval 404 `BlobNotFound`.
- No runner allocation, collector execution, collector attempts, or runner-side source probes occurred. **Collector attempts/failures 0/0**; **new verified PDFs 0**; **actual LFS bytes added 0**. The underlying GitHub startup cause is not exposed.
- Workflow YAML still declares hourly cron `21 * * * *` UTC; a scheduled event produced run #947. The separate hourly automation is confirmed enabled with no end date.

## Historical coverage status

Highest-value gaps remain original Income-tax Act 1961 and 2025 texts/amendment histories; Finance Acts/Bills/memoranda 2009–2014 (especially enacted Finance Act 2010); Income-tax Rules 1962/2026; GST Acts/Rules and CBIC series; DTAA/TIEA/MoU/protocol texts; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and full LFS payload rehash plus 21 unmatched pointer paths.

**No subject/year catalogue is complete. Coverage remains incomplete.**
Detailed run record: [research/reports/2026/11/15/20261115T000931Z-live-first-discovery-and-actions-runner-retry.md](research/reports/2026/11/15/20261115T000931Z-live-first-discovery-and-actions-runner-retry.md).

---

# Live-first tax-law collector — 14 November 2026, 23:11:25 UTC

## Current live repository state

- Main before this documentation refresh: `d022f2688c53aa4ad20512f444b7b2c504a676b5`; tree SHA: `f77f9b3ead1a406a6d0408951414e45ecbffe4df`; 4,386 entries, recursive tree not truncated.
- Queue: **938 records / 938 unique IDs / 0 duplicates**; 361 direct PDF URLs; 79 candidate-URL records; 503 with neither.
- Manifest: **2714 records / 2712 unique IDs**; 2713 downloaded-status and 1 pending-identity; **1,819,848,171 manifest-declared bytes**. These are declarations, not a fresh binary rehash.
- Manifest last collector summary: 2026-11-14T20:17:38Z; 0 attempts, 0 new files, 0 bytes, 0 failures. This summary predates the current run.
- The prior 22:10 PDF/LFS crosswalk: 2,457 LFS pointer texts / 322,010 Git bytes; 2,436 matched pointers declaring 1,556,439,188 payload bytes; 267 ordinary-Git PDFs / 258,143,183 Git bytes; 21 unmatched pointer paths. Full LFS payload rehash remains outstanding.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain verified in the manifest and pointer crosswalk; neither was requeued. Notifications 141/2026 and 139/2026 remain downloaded.

## Discovery and backfill delta

- New binding tax instruments: **0**; new dated statutory guidance versions: **0**; new substantive tax decisions in the window: **0**.
- Three new eGazette extraordinary rows (BIS 277910, Railways 277909, Chemicals/Fertilizers 277903) were reviewed and excluded as non-tax. Existing weekly issue candidates 277905–277907 remain unclassified scope-review records.
- One historical substantive Supreme Court judgment candidate was added: 2026 INSC 536, *Commissioner of Customs, Kandla v. Reliance Industries*, Civil Appeal 569/2012, 25-May-2026. Official PDF text parsed; runner-side raw binary and LFS verification pending. **0 new verified PDFs; 0 actual LFS payload bytes added.**

## Source and workflow blockers

- Official web research parsed the Supreme Court PDF. Income Tax e-Filing, CBIC Tax Information, eGazette and GSTAT search surfaces returned index results; these do not prove runner reachability.
- Direct web opens: eGazette DisabledError; CBIC Tax Information timeout; GSTAT timeout. Prior runner blockers: eGazette TLS certificate verification failure, CBIC strict-TLS/502, GSTAT strict-TLS handshake failure; ITAT timeout; CESTAT CAPTCHA. `www.incometaxindia.gov.in` remains under HTTP 403 cooldown until 2026-11-15 04:20:21 UTC.
- Last directly inspectable Actions run #946 attempt 3 failed before visible steps (0 steps; log 404 `BlobNotFound`); no runner or collector execution. Workflow YAML declares `21 * * * *` UTC; enabled state is not directly verified by the reader.

## Historical coverage status

Highest-value gaps remain original Income-tax Act 1961 and 2025 texts/amendment histories; Finance Acts/Bills/memoranda 2009–2014 (especially Finance Act 2010); Income-tax Rules 1962/2026; GST Acts/Rules and CBIC notifications/circulars/orders; DTAA/TIEA/MoU/protocol texts; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and full LFS payload rehash plus 21 unmatched pointer paths.

**No subject/year catalogue is complete. Coverage remains incomplete.**
Detailed run record: [research/reports/2026/11/14/20261114T231125Z-live-first-discovery-and-historical-case-backfill.md](research/reports/2026/11/14/20261114T231125Z-live-first-discovery-and-historical-case-backfill.md).

---

# Live-first tax-law collector — 14 November 2026, 22:10:50 UTC

## Current live repository state

- Main at coverage refresh: `bd68dcaffab7f8713cfbc4b16ec5c388d52ff36c`; root tree SHA: `709ba5da5555c807aa06e2ffc46b56db2c3ff0d1`; 4386 entries (recursive tree not truncated).
- Queue: **937 records / 937 unique IDs / 0 duplicates**; 360 direct PDF URLs; 79 candidate PDF URLs (74 candidate-only); 503 with neither direct nor candidate URL. Three 14-Nov weekly Gazette issue candidates 277905–277907 are queued as unclassified scope-review records only.
- Manifest: **2714 records / 2712 unique IDs**; 2713 downloaded-status records; 1 pending-identity record; 2703 PDF paths; 11 non-PDF schema records; **1,819,848,171 manifest-declared bytes**. These are manifest declarations, not a fresh binary rehash.
- PDF tree: 2724 PDF paths; 2457 LFS pointer texts / 322,010 Git bytes; 2436 manifest-matched pointer paths declaring **1,556,439,188 payload bytes**; 267 ordinary-Git PDFs / 258,143,183 Git bytes; 21 unmatched pointer paths (one Finance Act 2025 alias and 20 sample fixtures). The 11 non-PDF schema records declare 5,265,800 bytes; earlier summaries that included them in the LFS figure are corrected. Only 33 records carry structured media-verification objects (36,369,157 recorded bytes); no full LFS payload rehash was performed.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain `downloaded` with structured `media_verification.status=verified`; live pointer OIDs/sizes match their recorded SHA-256 and byte counts. Neither was requeued or rematerialized.

## New-release discovery — 2026-11-14T21:12:04Z to 2026-11-14T22:10:50Z UTC

- **0** newly verified binding tax instruments; **0** new dated guidance versions; **0** new signed substantive tax-decision bodies; **3** new official index issue leads (weekly Gazette 277905–277907); **3** new queue IDs, each unclassified and scope-review only; **0** new verified PDFs; **0** actual LFS payload bytes added.
- Income Tax e-Filing still shows Notification 141/2026 (04-Nov; listed 06-Nov; effective 01-Apr-2026) and Notification 139/2026 (30-Oct; listed 03-Nov) as the latest dated statutory items. The 27-Oct Seventh Amendment Rules item remains a proposal, not notified Rules.
- CBIC-GST What's New contains the already represented HSNS Act/Notifications and Advisory 09/2026. The CBIC Tax Information Portal search surface still shows 28-Oct-2026 rate notifications; direct retrieval was not verified in this pass.
- GST Council's latest visible press release remains the 57th Meeting recommendations dated 08-Oct; nonbinding until implemented.
- eGazette's 14-Nov weekly issues 277905–277907 are queued as issue-level scope-review candidates; the accessible listing does not identify constituent instruments or direct PDF URLs. Visible extraordinary rows are road/rail, BIS and TRAI matters; no tax-law classification was applied.
- Supreme Court and ITAT direct pages timed out; CESTAT final-order search is CAPTCHA-gated; GSTAT direct page timed out. No signed individual tax decision body was verified.

## Actions and source blockers

- [Scheduled workflow run #946](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43630890109) attempt 3 failed before visible steps: 0 steps; job 132605585622; log retrieval 404 `BlobNotFound`; no runner allocation or collector execution.
- eGazette direct PDF access remains unavailable; prior runner TLS certificate-verification failure persists. CBIC Tax Information Portal direct retrieval previously timed out/returned 502. GSTAT prior runner TLS handshake failures remain. ITAT direct page timed out. CESTAT requires CAPTCHA.
- `www.incometaxindia.gov.in` remains under HTTP 403 cooldown until 2026-11-15T04:20:21Z; no retry.
- **No current runner-side host reachability test was possible.** Web access to official listing pages is not evidence of GitHub Actions runner reachability.
- The workflow YAML still declares discovery-first hourly cron `21 * * * *` UTC. The connected GitHub reader does not expose a reliable workflow-enabled-state flag; no pause, disable or cancellation was made.

## Historical coverage

The subject/year catalogue sweep remains incomplete. Highest-value gaps remain original Income-tax Act 1961 and 2025 texts and amendment/commencement chains; Finance Acts/Bills/memoranda 2009–2014, especially the complete Finance Act 2010; Income-tax Rules 1962/2026; GST Acts/Rules and CBIC notification/circular/order series; DTAA/TIEA/MoU/protocol texts; and substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions. The 21 unmanifested LFS pointer paths are one duplicate Finance Act 2025 alias and 20 sample fixtures; the full LFS payload rehash is still outstanding.

**No coverage completeness claim.** Detailed run record: [reports/2026/11/14/20261114T200341Z-live-first-release-and-integrity-audit.md](reports/2026/11/14/20261114T200341Z-live-first-release-and-integrity-audit.md).

---

# Live-first tax-law collector — 14 November 2026, 19:03:57 UTC

## Live repository state

- Main SHA at run start: `0a313945ed73509d5796c314df02285f68a4454d`; recursive tree SHA: `cb103d74dc571e23384dbdffa352513a2507c35b`; 4,382 entries.
- Queue: 934 unique records (360 direct URLs; 79 candidate URLs, 74 candidate-only; 500 without any direct/candidate PDF URL).
- Manifest: 2,714 records / 2,712 unique IDs; 2,713 downloaded-status, 1 pending identity; 1,819,848,171 declared bytes.
- Current PDF tree: 2,724 PDF paths; 2,457 LFS-pointer-sized PDFs; 267 ordinary-Git PDFs / 258,143,183 bytes. The prior 18:16 crosswalk matched 2,436 pointers declaring 1,556,439,188 payload bytes; 21 pointer paths remain unmatched. Full LFS payload rehash not performed.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded; their live pointer OIDs/sizes match manifest SHA-256/byte counts. Neither was requeued.

## New-release discovery — 2026-11-14T18:16:28Z to 2026-11-14T19:03:57Z UTC

- **0** new verified binding tax instruments, **0** new dated guidance versions, **0** new signed substantive tax decision bodies and **0** new queue IDs.
- The 13-Nov Ministry of Finance eGazette IDs 277892, 277893 and 277899 remain in the queue as metadata-only candidates; no official PDF binary or first-page validation was obtained. Secondary index labels are leads only, not legal classification.
- CBIC Tax Information Portal's latest visible update remains 10/2026-Central Tax (Rate), dated 28-Oct-2026. GST Council's latest visible press release remains the 57th-meeting recommendations dated 08-Oct-2026 (nonbinding until implemented). CESTAT's latest visible Order No.155 dated 09-Nov is administrative, not a substantive tax decision. No new Supreme Court tax decision body was found in the latest visible orders surface.
- eGazette direct PDF retrieval remains unavailable; no Gazette-ID-derived PDF URL was guessed and TLS verification was not disabled.

## Historical source lead — Finance Act, 2010

- An alternate official government-hosted PDF URL was found on the Commissionerate of Taxes, Government of Assam: https://comtax.assam.gov.in/sites/default/files/swf_utility_folder/departments/cot_finance_uneecopscloud_com_oid_18/menu/document/NO.18_14_OF_2010.pdf.
- The web PDF reader parsed the first page as Gazette of India Extraordinary, Part II, Section 1, No.18, 10-May-2010; Finance Act, 2010, Act No.14 of 2010; assent 08-May-2010. Section 1(2) deems sections 2–56 effective 01-Apr-2010 save as otherwise provided.
- Runtime binary download failed; raw `%PDF-` signature, byte count, SHA-256 and LFS payload remain unverified. The site's Copyright Policy link was visible but the policy page timed out; no reproduction permission is inferred.
- The existing Finance Act 2010 queue record was not changed: the queue update call returned an HTTP/2 body-transport error and a fresh read confirmed the queue blob remained unchanged. This is a source lead, not an archive claim.

## Operational blockers and workflow status

- [Manual Actions run #945](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43627417737) failed before visible steps; log retrieval returned 404 `BlobNotFound`. [Scheduled run #944, attempt 3](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43603825248) also failed before visible steps. No runner-side source probes or collector attempts occurred.
- `www.incometaxindia.gov.in` remains under HTTP 403 cooldown until 2026-11-15T04:20:21Z. GSTAT's four official endpoints previously failed with TLS handshake errors. eGazette's prior runner failure remains `SSL: CERTIFICATE_VERIFY_FAILED`.
- The workflow YAML declares hourly cron `21 * * * *` UTC; enabled state is not independently verified.
- This pass: **0 collector attempts, 0 collector failures, 0 new PDFs, 0 actual LFS bytes uploaded**. The prior manifest summary records 816 permission skips and 9 item cooldown skips; its zero-attempt/zero-byte result is not ingestion success.

**Coverage remains incomplete.** Highest-value gaps remain: original Income-tax Act 1961 and amendment chain; year-wise Finance Acts/Bills/memoranda 2009–2014, especially Finance Act 2010; Income-tax Rules 1962/2026; GST Acts/Rules and CBIC series; treaty/protocol texts; signed substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and 21 unmatched LFS pointer paths plus full payload rehash.

---

# Live-first tax-law collector — 14 November 2026, 18:16:28 UTC

## Live repository state

- Main SHA: `5fa83f874c48458be50de1845ab73b0a18154d39`; recursive tree SHA: `aa7b23d3f627e7efe09a71f397a62b8a75020347`; 4381 entries; tree not truncated.
- Queue: 934 unique records (360 direct URLs; 79 candidate URLs; 500 without a PDF URL).
- Manifest: 2714 records / 2712 unique IDs; 2713 downloaded-status, 1 pending identity; 1,819,848,171 declared bytes.
- PDF crosswalk: 2724 PDF paths; 2457 LFS pointer texts; 2436 manifest-matched pointers; 267 ordinary Git PDFs; 21 unmatched pointer paths (1 duplicate Finance Act 2025 alias matching the canonical manifest OID/size, 20 sample fixtures). Full LFS payload rehash not performed.

## New-release discovery — 2026-11-14T17:09:25Z to 2026-11-14T18:16:28Z UTC

- **0** new verified binding tax instruments, **0** new dated guidance versions, **0** new signed substantive tax decision bodies and **0** new queue IDs.
- Income Tax e-Filing latest dated statutory entries remain Notification 141/2026 (dated 04-Nov; listed 06-Nov) and Notification 139/2026 (dated 30-Oct; listed 03-Nov).
- CBIC Tax Information Portal latest visible update remains 10/2026-Central Tax (Rate), 28-Oct; direct retrieval timed out in web access.
- GST Council latest substantive release remains 57th Meeting recommendations, 08-Oct; nonbinding until implemented.
- eGazette 13-Nov Ministry of Finance IDs 277892, 277893 and 277899 remain queued metadata-only; 14-Nov weekly issue 277904 is a recruitment-rules issue, not tax law. No first-page identity/effective-date verification.
- Supreme Court latest listed item is a non-tax order uploaded 12-Nov; ITAT 13-Nov uploads are pronouncement/cause lists and administrative notices, not signed individual decisions.

## Operational blockers

- Actions [run #944 attempt 3](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43603825248) failed before visible steps; no runner allocated; job-log retrieval returned 404 BlobNotFound. No collector attempts, failures, source probes or LFS uploads.
- eGazette direct PDF retrieval remains unavailable; prior strict-TLS certificate-verification failure remains unresolved. TLS verification was not disabled.
- CBIC Tax Information Portal direct retrieval and GSTAT homepage timed out in web access; prior GSTAT runner TLS handshake failures remain unresolved.
- www.incometaxindia.gov.in remains under manual HTTP 403 cooldown until 2026-11-15T04:20:21Z after 11 prior failures; no retry.
- CESTAT final-order search remains CAPTCHA-gated; MEA treaty database prior HTTP 403 remains unresolved.

## Historical coverage

The India Code catalogue identifies additional 1960s tax-law inventory leads (Acts 46/1961, 55/1962, 52/1962, 7/1964 and 11/1964); these are catalogue metadata only and were not queued or archived. The existing Income-tax Act 1961 PDF is consolidated/annotated, not the original as-enacted text, with exact cutoff unresolved. Finance Act 2010 remains missing as an enacted binary; 21 Finance Bill 2010 components remain rights-pending. Income-tax Rules 1962, GST amendment chains, treaty texts and substantive signed tax decisions remain incomplete.

**No subject/year catalogue is complete.** Full report: [research/reports/2026/11/14/20261114T181628Z-live-first-tax-law-sweep.md](research/reports/2026/11/14/20261114T181628Z-live-first-tax-law-sweep.md).

---

# Live-first tax-law collector — 14 November 2026, 16:14 UTC

## Live repository state

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main/tree SHA at the start of this audit: `5339678c3cd009cdb2a6c70d9e23562e66078600`.
- Queue blob: `0b65ab1b98b2e9a481ab8d977024ef16de6a95b0`; manifest blob: `87eca5071b26b9fdd63ac20dca925d8805ea9d9f`; source-registry blob: `76c31e0ac513d6cddd937fbe635b96c9f85b17b3`.
- Workflow blob: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`; collector script blob: `0bea4f6a245ffe4257df69cff4cd38361c2d3a5d`.

## New-release discovery: 13:23:02–16:14:02 UTC

- **0** new verified binding tax instruments, **0** new dated guidance versions, **0** new substantive tax judgment/order bodies and **0** new current-release queue IDs were verified in this window.
- CBDT/e-Filing's latest visible dated items remain Notification 141/2026 (dated 04-Nov, listed 06-Nov, effective 01-Apr-2026) and Notification 139/2026 (dated 30-Oct, listed 03-Nov). The 27-Oct Rule 281A item is still a proposal, not an enacted rule. These are existing items, not new releases in this window. Source: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC's Tax Information Portal search surface still shows 10/2026-Central Tax (Rate), dated 28-Oct; direct portal retrieval timed out. No later CBIC instrument was verified. Source: https://taxinformation.cbic.gov.in/
- GST Council's Press Release index still lists the 57th Meeting recommendations dated 08-Oct as its latest press release. Recommendations remain nonbinding until implemented by operative instruments. The 03-Nov officers' committee OM is administrative material, not a new statutory instrument. Sources: https://gstcouncil.gov.in/press-release and https://gstcouncil.gov.in/Standing-Committee-of-Officers
- GSTAT's current homepage shows the BharatKosh circular dated 03-Nov and the bench-reconstitution notice dated 01-Aug. A prior search-result date of 14-Nov is not corroborated by the current homepage; no new dated GSTAT release or substantive judgment body was verified. Direct detail retrieval timed out. Source: https://gstat.gov.in/
- eGazette's visible 14-Nov extraordinary entries 277921–277924 and 277914/277915/277917 identify MoRTH, Railways and BIS matters, not tax instruments. Weekly issues CG-DL-W-14112026-277905/277906/277907 remain multi-ministry/multi-subject issues with unknown contents; they are not classified as tax documents and no PDF identity was established. Source: https://egazette.gov.in/
- Supreme Court search/listing checks surfaced no new tax-specific signed decision body. ITAT surfaces were pronouncement/cause lists only; CESTAT final-order search remains CAPTCHA-gated. No CAPTCHA or access control was bypassed.
- The 13-Nov eGazette candidates 277892, 277893 and 277899 remain existing metadata-only queue items; they were not treated as new releases or archived.

## Queue, manifest and media

- Queue: **934 records / 934 unique IDs / 0 duplicates**; 360 direct PDF URLs, 79 candidate URLs (74 candidate-only), and 500 entries with no PDF URL. The latest queue integrity note records one historical Income-tax Rules, 1962 source candidate added; this is historical backfill, not a new publication.
- That historical candidate is `income-tax-rules-1962-official-department-pdf-version-pending`, with an official department URL but an unknown exact version/cut-off date and `terms_review_pending` rights status. No PDF binary was downloaded or identity-verified: https://www.incometaxindia.gov.in/documents/d/guest/103120000000007783-pdf
- Manifest: **2,714 records / 2,712 unique IDs / 2 duplicate IDs**; 2,713 downloaded-status records and 1 pending identity record; 2,703 PDF paths and 11 non-PDF official JSON schema records; **1,819,848,171 declared bytes** (1,819,026,303 downloaded-status bytes; 821,868 pending bytes).
- The manifest's 15:51:50 UTC last-run summary records **0 attempts, 0 new files, 0 bytes downloaded, 0 bytes archived and 0 failures**; 816 permission skips and 9 item-retry cooldown skips (eGazette and NAA). Its manual-cooldown host list includes `www.incometaxindia.gov.in`.
- PDF tree: **2,724 PDF paths**; **2,457 LFS pointer texts** (322,010 Git bytes); 2,436 manifest-matched pointers with 1,556,439,188 manifest-declared payload bytes; 267 ordinary-Git PDFs (258,143,183 bytes); 21 unmatched pointer paths (one Finance Act 2025 duplicate alias and 20 sample fixtures). Full LFS payload rehash was not performed. Pointer-declared payload sizes are not fresh binary downloads.
- **New verified PDFs: 0. Actual LFS payload bytes added: 0.** No PDF binary was created or uploaded in this audit.
- Notification 121/2026 remains `downloaded` with `media_verification.status=verified`, actual byte count 421,278, SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, and matching pointer size. DGIT(Systems) Notification 3 of 2026 remains `downloaded`/verified, 929,515 bytes, SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, and matching pointer size. Neither was requeued or rehashed.

## Workflow and source-host observations

- The repository workflow remains scheduled hourly at minute 21 UTC (`21 * * * *`) and its YAML orders discovery before queue processing. The latest scheduled Actions run is [#944](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43603825248), attempt 3. It failed before visible steps; no runner was allocated and log retrieval returned `404 BlobNotFound`. The collector did not execute, so this run produced no runner-side source reachability results.
- `www.incometax.gov.in`: official e-Filing latest-news pages were accessible in web research; the latest dated tax-law item surfaced was 06-Nov. This is not a GitHub-runner test.
- `gstcouncil.gov.in`: official home and press-release pages were accessible in web research; latest substantive press release is 08-Oct. This is not a GitHub-runner test.
- `taxinformation.cbic.gov.in`: search index visible; direct page retrieval timed out (HTTP 400 from the web reader); prior runner issuer-chain TLS failure remains unresolved.
- `egazette.gov.in`: search-index results visible; direct page open was unavailable and prior runner `SSL: CERTIFICATE_VERIFY_FAILED` remains the known blocker. TLS verification was not disabled.
- `gstat.gov.in`: homepage surfaced in search; direct detail open timed out; prior runner strict-TLS failure has not been retested.
- `www.incometaxindia.gov.in`: manual cooldown remains active until 2026-11-15T04:20:21Z after 11 prior HTTP 403 failures; do not retry before expiry.
- `www.mea.gov.in`: HTTP 403 on treaty database. `cestat.gov.in`: CAPTCHA-gated. `itat.gov.in`: direct notice-board timeout; lists only. `indiacode.nic.in`: catalogue search result only; direct page timed out. `www.indiabudget.gov.in`: archive index visible but legacy terms page inaccessible.
- These web-reader observations must not be described as GitHub Actions runner success. The failed Actions attempt did not execute a source probe.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Income-tax Act, 2025 enactment provenance, original text, commencement and amendment history.
3. Year-wise enacted Finance Acts, Bills and memoranda, especially 2009–2014 and the enacted Finance Act, 2010; the 21 Finance Bill 2010 components remain `terms_review_pending` and must stay distinct from enacted law.
4. Income-tax Rules, 1962/2026, amending notifications/corrigenda, annual forms, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 amendment chains.
6. DTAA/TIEA/MoU/protocol texts and amendment history.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. Full LFS payload rehash and reconciliation of 21 unmatched pointer paths.

**Coverage is incomplete. No subject/year catalogue is marked complete.** Continue new-release discovery first on every run; historical inventory remains secondary and rights/source gated.

---

## 14-Nov-2026 13:23:02 UTC — live-first release and archive reconciliation

- **New verified in-scope publications in 12:42:53–13:23:02 UTC:** 0 binding tax instruments, 0 dated legal-guidance versions, 0 substantive tax judgment/order bodies and 0 new tax queue IDs.
- **Official Gazette leads:** the eGazette homepage lists weekly issues CG-DL-W-14112026-277905/277906/277907 for 14-Nov, each multi-ministry/multi-subject. Direct PDFs were inaccessible; no tax classification or binary-media claim is made. Visible 14-Nov extraordinary entries were BIS, MoRTH, Railways and Rajya Sabha, not a tax-specific Ministry of Finance item. The three 13-Nov Ministry of Finance candidates 277892/277893/277899 remain already queued metadata-only.
- **GSTAT listing refresh:** the official Latest Updates search result displays the BharatKosh circular and bench-reconstitution notice as 14-Nov; the BharatKosh detail result displays 13-Nov and the homepage tile 03-Nov; the reconstitution Public Announcements archive remains 01-Aug with a 749 KB attachment. Direct detail pages timed out. Both existing candidates remain unclassified beyond administrative/procedural metadata; issue/effective dates and attachments are unresolved.
- **Queue:** 934 unique / 0 duplicates; 360 direct URLs, 79 candidate URLs (74 candidate-only), 500 without a URL. Live queue blob remains `bc40dd5729d1ba104788cc51fbaf9a74cd65dc72`.
- **Manifest:** 2,714 records / 2,712 unique / 2 duplicate IDs; 2,713 downloaded-status, 1 pending; 2,703 PDF paths; 1,819,848,171 declared bytes (1,819,026,303 downloaded-status; 821,868 pending). The 11 non-PDF records are official JSON schemas and are within the forms/validation scope.
- **LFS/tree:** 2,724 PDF paths; 2,457 pointer files (322,010 pointer-text Git bytes); 2,436 manifest-matched pointers with 1,556,439,188 manifest-declared payload bytes; 267 ordinary Git PDFs (258,143,183 bytes); 21 unmatched pointers (one Finance Act 2025 alias, 20 sample fixtures). Full LFS payload rehash was not performed.
- **Protected media:** Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain manifest-downloaded/structured-media-verified; pointer OIDs/sizes match; neither was requeued. No new PDFs or LFS bytes were added.
- **Actions:** run [#943](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43567229662), attempt 3, failed before visible steps (0 steps; no runner; logs 404 `BlobNotFound`). Collector attempts/failures attributable to this run: 0/0. No runner-side source reachability was tested.
- **Source observations (web only):** Income Tax e-Filing through 06-Nov (141/2026 and 139/2026 already represented); CBIC-GST visible HSNS items already represented; CBIC Tax Information Portal direct retrieval timed out/502 with prior runner issuer-chain TLS failure; GST Council 57th recommendations 08-Oct remain latest; GSTAT Latest Updates search surface refreshed but detail attachments unresolved; eGazette search index visible but direct PDFs inaccessible; ITAT lists only; CESTAT CAPTCHA-gated; MEA 403; India Code direct page timed out. These do not establish runner reachability.
- **Historical backfill:** the 21 Finance Bill 2010 components remain `terms_review_pending` and candidate-URL-only; the legacy terms page is inaccessible and no reproduction permission is established.
- **Write note:** a queue metadata update was attempted and failed at the HTTP/2 transport layer; live main and queue blob were re-read and unchanged. A separate run report was created. No alternate write route was used.
- Coverage remains incomplete; no subject/year catalogue is marked complete.

Detailed evidence: [13:23 UTC report](reports/2026/11/14/20261114T132302Z-live-first-tax-law-sweep.md).

---

## 14-Nov-2026 06:05:12 UTC — live-first release and archive reconciliation

- **New in-scope releases verified in 04:12:58–06:05:12 UTC:** 0 binding tax instruments, 0 dated legal-guidance versions, 0 substantive tax decision/order bodies and 0 new current-release queue IDs.
- **Untriaged Gazette index leads:** weekly issues CG-DL-W-14112026-277905, 277906 and 277907 are listed for 14-Nov-2026 as multiple-ministry/multiple-subject issues. The search-rendered homepage did not expose their contents; direct eGazette retrieval timed out. No tax classification or binary-media claim is made.
- **Historical backfill addition:** 21 new official Finance Bill 2010 component candidates were added to the queue. They cover the Wealth-tax continuation, Customs/Central Excise/Service Tax components, Clean Energy Cess, Schedules 1–12, Statement of Objects and Reasons, Notes on Clauses, and Memorandum Regarding Delegated Legislation. They are Bill-stage/explanatory material, not enacted law. All remain `terms_review_pending`, with `candidate_pdf_url` only and `pdf_url` blank. The legacy 2010-11 archive terms page was inaccessible; no express reproduction permission was established.
- **Queue after update:** blob `c07f96d27d6ff5d77c5700d9d29ab1439030af0b`, 934 unique / 0 duplicates; 360 direct PDF URLs, 79 candidate URLs (74 candidate-only), 500 with neither URL.
- **Manifest:** blob `50a3816943eac53ebe135797ced79f8890dbed5b`, 2,714 records / 2,712 unique / 2 duplicate IDs; 2,713 downloaded-status, 1 pending identity; 2,703 PDF paths; 1,819,848,171 declared bytes (1,819,026,303 downloaded-status; 821,868 pending). The manifest was not modified.
- The 05:25:34 UTC manifest summary records 0 attempts, 0 failures, 0 new files and 0 bytes; 795 permission skips and 9 item cooldown skips. Its queue counter is 913 and is stale by 21 after the new historical candidates were added. The manual `www.incometaxindia.gov.in` cooldown remains active until 2026-11-15 04:20:21 UTC after 11 prior HTTP 403 failures; no retry was made.
- **Actions:** [run #942](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43528616529), attempt 6, job 132341485303, failed before visible steps (0 steps; log retrieval 404 `BlobNotFound`). Collector attempts/failures attributable to that attempt: 0/0; runner source reachability was not tested. The workflow YAML still declares `21 * * * *` UTC and strict TLS. No later 05:21 UTC schedule run was visible; this does not prove the workflow is disabled. Its enabled-state flag is not directly exposed by the available API.
- **Current tree/LFS crosswalk:** 4,377 entries; 2,724 PDF paths; 2,457 pointer-sized PDF blobs (322,010 pointer-text bytes); 267 ordinary-Git PDFs (258,143,183 bytes). 2,436 pointer paths match manifest paths; 21 paths do not. The official unmatched Finance Act 2025 path is a duplicate alias whose pointer OID and 1,280,178-byte payload size exactly match the already manifest-verified Finance Act 2025 record at its canonical path. The other 20 unmatched pointer paths are sample/fixture PDFs outside the official archive manifest. Manifest PDF paths missing from the tree: 0. Matched LFS payload size declared by the manifest: 1,556,439,188 bytes. Full LFS payload rehash was not performed.
- **Protected media:** Notification 121/2026 remains downloaded/verified (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`); DGIT(Systems) Notification 3 of 2026 remains downloaded/verified (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`). Both live pointer OIDs/sizes match their manifest records; neither was requeued or payload-rehashed.
- **Source observations (web only):** Income Tax e-Filing, CBIC-GST, GST Council, DGTR, Supreme Court and India Budget archive pages responded. eGazette search index responded but direct retrieval timed out; CBIC Tax Information Portal direct retrieval timed out; ITAT notice-board direct retrieval timed out; MEA treaty database returned 403; CESTAT remains CAPTCHA-gated; GSTAT remains blocked by prior strict-TLS/timeout observations. Web-reader responses do not establish Actions-runner reachability.
- **Historical priorities remain open:** original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 original text/provenance/commencement; Finance Acts/Bills/memoranda by year (including complete Finance Bill 2010 components and enacted Finance Act 2010 binary); Income-tax Rules 1962/2026, amendments, corrigenda, forms and schemas; GST amendment chains; treaties/protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and archive-wide LFS payload rehash. No subject/year catalogue is complete.

Detailed evidence: [06:05 UTC report](reports/2026/11/14/20261114T060512Z-live-first-tax-law-sweep.md).

---

## 14-Nov-2026 04:12:58 UTC — live-first release and archive reconciliation

- **New releases verified in 03:11:10–04:12:58 UTC:** 0 binding tax instruments, 0 dated guidance versions, 0 substantive tax judgment/order bodies, 0 new queue IDs. This is limited to the official source surfaces checked; no exhaustive-catalogue completeness claim is made.
- **Queue:** blob `9f0262b6c81a4d9e4b57dac0df84d1d7a8492723`, 913 unique / 0 duplicates; 360 direct PDF URLs, 58 candidate URLs (53 candidate-only), 500 with neither URL.
- **Manifest:** blob `3a5600e8205c7b745026c439e6be4ece5da717f8`, 2,714 records / 2,712 unique / 2 duplicate IDs; 2,713 downloaded-status and 1 pending; 1,819,848,171 declared bytes (1,819,026,303 downloaded-status bytes; 821,868 pending bytes).
- The manifest's 03:25:24 UTC last-run summary records 9 attempts, 9 failures, 0 new files and 0 bytes. Its queue counters (905) differ from the live queue (913) by 8. This stale historical metric is recorded, not rewritten.
- **Actions:** run [#942](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43528616529), attempt 5, job 132310873205, failed before visible steps; log retrieval 404 `BlobNotFound`. Collector attempts attributable to this Actions attempt: 0; runner source reachability not tested. Current-pass verified PDFs / actual LFS payload bytes: **0 / 0**.
- **Protected media:** Notification 121/2026 pointer OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, payload size 421,278 bytes; Notification 3 of 2026 pointer OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, payload size 929,515 bytes. Both pointer OID/size records match the manifest and remain `verified`; neither was requeued. Payloads were not materialized or rehashed this pass.
- **Source observations (web only):** Income Tax e-Filing responded, latest dated statutory entries 141/2026 (06-Nov) and 139/2026 (03-Nov); CBIC-GST responded, HSNS Act/Notifications already represented; GST Council responded, 57th Meeting recommendations 08-Oct; Supreme Court Latest Orders responded, latest visible order 05-Nov has no tax nexus; ITAT search showed lists/notices only; Delhi HC homepage and the CUSAA 132/2022 PDF responded; eGazette direct open timed out despite index results; CBIC Tax Information Portal direct retrieval timed out; CESTAT is CAPTCHA-gated; GSTAT direct retrieval timed out. These do not establish runner reachability.
- **Delhi HC case-law lead:** CUSAA 132/2022, Harish Goyal v. Commissioner of Customs, pronounced 06-Nov, already exists in the queue with the official PDF URL. The first page and judgment text were readable via the web reader, but the Court's terms require prior written permission for systematic storage/reproduction or retrieval-system inclusion. No binary archive claim is made.
- **Historical priorities remain open:** original Income-tax Act 1961 and amendment/commencement history; strict-TLS provenance and commencement for Income-tax Act 2025; annual Finance Acts/Bills/memoranda, especially 2009–2014 and Finance Act 2010; Income-tax Rules 1962/2026 and forms/schemas; GST amendment chains; treaties/protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; 21 unmatched LFS pointers; archive-wide payload rehash.
- Recursive tree SHA/tree inventory was not refreshed in this pass; last recorded crosswalk is not treated as a fresh tree audit. Coverage remains incomplete.

Detailed evidence: [04:12 UTC report](research/reports/2026/11/14/20261114T041258Z-live-first-release-and-archive-recheck.md).

---

## 14-Nov-2026 03:11 UTC — live-first discovery and archive snapshot

- Discovery window 02:14–03:11 UTC: no new in-scope official tax instrument, dated guidance version or substantive tax judgment body verified; no new queue IDs.
- New verified PDF binaries: **0**; actual LFS payload bytes added: **0**. GitHub Actions #942 attempt 5 failed before visible steps; collector did not execute.
- Queue: **913 unique records**, 0 duplicates; 360 direct PDF URLs, 58 candidate URLs (53 candidate-only), 500 with neither URL.
- Manifest: **2,714 records / 2,712 unique / 2 duplicate IDs**; 2,713 downloaded-status records; 1 pending; **1,819,848,171 declared bytes**.
- Current tree: 2,724 PDF paths; 2,457 LFS pointer texts; 2,436 manifest-matched pointers; 21 unmatched pointers; 267 ordinary Git PDFs. Pointer-declared payload bytes are not a fresh payload rehash.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded; their current LFS pointer OID/size metadata matches the manifest. Neither was requeued.
- Latest visible source checks: Income Tax e-Filing through 06-Nov; CBIC-GST HSNS 01/02/03 already archived; GST Council 57th Meeting dated 08-Oct; Supreme Court latest order 05-Nov has no tax nexus; ITAT lists only; CESTAT CAPTCHA; GSTAT statistics only. eGazette 277893/277892 remain metadata-only; direct PDF identity/rights unresolved.
- Coverage remains incomplete. Priority gaps: original Income-tax Act 1961; strict-TLS provenance and commencement for the 2025 Act; Finance Acts/Bills/memoranda by year; Income-tax Rules 1962/2026 and forms; GST Act/rule amendment chains; treaty texts; signed tax judgments; 21 unmatched pointers and full LFS payload rehash.
- Details: [research/reports/2026/11/14/20261114T031110Z-live-first-discovery-and-actions-retry.md](research/reports/2026/11/14/20261114T031110Z-live-first-discovery-and-actions-retry.md).

---

## 14-Nov-2026 01:12 UTC — live-first release and archive checkpoint

- Discovery window 00:12–01:12 UTC: no new in-scope official publication, dated guidance version or substantive tax decision body verified; no new queue IDs.
- Income Tax e-Filing Latest News remains dated through 06-Nov (Notification 141/2026, instrument dated 04-Nov) and 03-Nov (Notification 139/2026, instrument dated 30-Oct). CBIC Tax Information Portal search index still shows 28-Oct Notification 10/2026-Central Tax (Rate); direct open timed out in this pass (the prior direct check recorded HTTP 502). GST Council’s latest substantive meeting material remains the 57th Meeting recommendations dated 08-Oct (nonbinding until operative instruments). Supreme Court latest surfaced judgment/order dates remain 06-Nov/05-Nov; ITAT search results show 13-Nov board lists/notices, while direct page opening timed out; these are not signed decisions.
- Official NAA/GSTAT Final Orders page 1 was checked; latest listed order dates are 23-Oct and 22-Oct; the listing-page footer says last updated 04-Nov, while opened individual detail-page footers show 12-Nov as the site update timestamp. The 16 case records reviewed are already queued; readable detail pages did not expose direct order-body PDF URLs. The NAA/GSTAT copyright policy permits accurate reproduction with attribution but excludes third-party-copyright material; item-level review remains required.
- Queue: **913 / 913 unique / 0 duplicates**; 360 direct URLs; 58 candidate URLs; 500 with neither.
- Manifest: **2714 / 2712 unique / 2 duplicate IDs**; 2713 downloaded-status; 1 pending identity; **1,819,848,171 declared bytes**.
- Tree: 2724 PDF paths; 2457 LFS pointer texts (322,010 Git bytes); 21 unmatched pointers; 267 ordinary-Git PDFs (258,143,183 Git bytes). Full LFS payload rehash not performed.
- Actions #942 attempts 1–3 failed before visible steps (attempt 3 job 132274943988, logs 404 BlobNotFound). Collector attempts/failures 0/0; new PDFs 0; actual LFS bytes added 0.
- Highest-value gaps remain the original/as-enacted Income-tax Act 1961 and its amendment history; strict-TLS provenance for the original 2025 Act; Finance Act 2010 and annual budget series; Income-tax Rules 1962/2026 and forms/schemas; central and State GST amendment chains; treaty versions; substantive signed court/tribunal decisions; 21 unmatched LFS pointers and a full payload rehash.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain manifest-downloaded with matching LFS pointer OID/size; neither was requeued. No completeness claim is made.

Detailed evidence: [01:12 UTC run report](research/reports/2026/11/14/20261114T0112Z-live-first-discovery-and-actions-retry.md).

---

## 13-Nov-2026 22:08 UTC — live-first sweep and Tamil Nadu state-GST backfill

- Discovery window **21:17–22:08 UTC**: no new in-scope central tax instrument, dated guidance version or substantive tax judgment body was verified. The three 13-Nov Ministry of Finance eGazette rows (277899, 277893, 277892) were already queued. Adjacent IFSCA commodity-trading rows were excluded as non-tax financial regulation.
- Four historical official Tamil Nadu tax-law candidates were added to the queue: Gazette No.397 (enacted Acts 22/23/24 of 2026); No.422 (seven GST notifications, G.O.Ms.Nos.138/139/140/141/143/144/146); No.432 (two GST Rules amendments, SRO A-17(C-1)/2026 and C-2/2026); and No.464 (G.O. Ms. No.161 commencing sections 2–4 of Act 23/2026 from 01-Nov-2026).
- Queue: **913 records / 913 unique IDs / 0 duplicates**; 360 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 500 with neither direct nor candidate PDF URL. Queue commit: `5537635e1c22a50cdad8d964d6c2846f011fda16`.
- Rights/media gate: all four candidates are `terms_review_pending`, `permission_granted=false`, and `media_archived=false`. The official site’s Web Portal Policies PDF URL returned 404. Web-reader extraction is not local binary validation. No %PDF- signature, final URL, byte count, SHA-256 or LFS pointer was verified; **0 PDFs / 0 LFS bytes** added.
- Manifest unchanged: **2,714 records / 2,712 unique / 2 duplicates**; 2,713 downloaded-status, 1 pending identity; **1,819,848,171 declared bytes** (1,819,026,303 downloaded-status bytes).
- Tree/media: 4,369 entries; 2,724 PDF paths; 2,457 LFS pointer texts (322,010 Git bytes); 2,436 manifest-matched pointers declaring 1,556,439,188 payload bytes; 21 unmatched pointer paths; 267 ordinary-Git PDFs (258,143,183 Git bytes). Full LFS payload rehash not performed.
- Actions #940 (scheduled) and #941 (manual, attempts 1–3) failed before visible steps; both jobs had runner ID 0 and zero steps. #941 log retrieval returned 404 `BlobNotFound`. No collector execution, runner-side source probe or ingestion attempt occurred. Workflow YAML retains discovery-first hourly cron `21 * * * *` UTC; the separate hourly automation remains enabled without an end date.
- Tamil Nadu official Gazette catalogue/PDFs, Income Tax e-Filing Latest News, eGazette search index, ITAT pronouncement listings and Delhi HC pronouncement list responded in web research. These are not runner-reachability tests. Tamil Nadu reproduction terms remain unresolved; eGazette runner TLS certificate verification, CBIC Tax Information Portal timeout/issuer-chain TLS, CESTAT CAPTCHA and GSTAT TLS handshake remain blockers.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded with matching manifest/LFS pointer OID and size; neither was requeued.
- Coverage remains incomplete. High-value gaps include original/as-enacted Income-tax Acts 1961/2025, Finance Act 2010 and annual Finance Act/Bill/memorandum series, Income-tax Rules 1962/2026 amendments and forms/schemas, central and State GST Acts/rules/amendments, treaty versions, substantive court/tribunal decisions, and 21 unmatched LFS pointer paths.

Detailed evidence: [22:08 UTC live-first run report](reports/2026/11/13/20261113T220804Z-live-first-tamil-nadu-gst-backfill.md).

---

## 13-Nov-2026 21:17 UTC — live-first Gazette candidates queued; Actions #941 startup failures

- Main SHA at the start of the research pass: `20fafd7b3ed365f5ae35b6844146edc1005ae6e5`. The queue metadata commit is `fee6c58d41be5382b25886762eac6a2be295566e`; the latest source-registry update commit is `e821e0655c9610ea26e19105efb84456cda57d6f`.
- Queue: **909 records / 909 unique IDs / 0 duplicates**; 356 direct PDF URLs, 58 candidate PDF URLs (53 candidate-only), 500 with neither direct nor candidate PDF URL, and 553 without a direct PDF URL. Three new unclassified metadata-only eGazette candidates are persisted: `egazette-live-cg-dl-e-13112026-277899-candidate`, `...277893-candidate`, and `...277892-candidate`. The first pretty-JSON update returned an HTTP/2 body-read error and a live reread confirmed no change; a compact retry through the same authorized Contents API succeeded. No alternate write route was used.
- Official eGazette index displays three Ministry of Finance entries dated 13-Nov-2026: “ADD Met coke amending Notification”; “Amendment in the notification No 4 2018 Customs dated the 18th January 2018”; and “Tariff Value Notification”. The index verifies ministry, publication date, Gazette ID and displayed title/size only. All three queue records remain `category=unclassified`, with blank `pdf_url`, `instrument_identity_verified=false`, `direct_pdf_binary_verified=false`, `actual_pdf_binary_downloaded=false` and `media_archived=false`. No instrument number, effective date or first-page identity is asserted; no PDF URL was inferred from a Gazette ID.
- Manifest unchanged: **2,714 records / 2,712 unique IDs / 2 duplicates**; 2,713 downloaded-status and 1 pending identity-verification record; **1,819,848,171 total declared bytes** (1,819,026,303 downloaded-status bytes). All 2,714 manifest path records remain present in the live tree.
- Tree/media crosswalk: 2,724 PDF-named paths; 2,457 LFS pointer-text files (322,010 Git bytes); 2,436 pointers match manifest paths; 21 pointer paths remain unmatched (one Finance Act 2025 path and 20 sample fixtures); 267 ordinary-Git PDF files total 258,143,183 Git bytes. Pointer text is not payload. Full LFS payload rehash was not performed.
- New verified PDFs: **0**. Actual LFS payload bytes added: **0**. Collector attempts/failures: **0 / 0** because no Actions runner executed the collector.
- Actions [run #941](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43484054669), attempts 1–3, all failed before visible steps. Each job had `runner_id=0`, zero steps, and log retrieval returned HTTP 404 `BlobNotFound`. No source probe or collector execution occurred; the exact platform startup cause is not exposed.
- Web-reader source observations: eGazette index search responded, but direct PDF retrieval remained unavailable and prior runner-side `SSL: CERTIFICATE_VERIFY_FAILED` persists. Income Tax e-Filing Latest News responded with no dated statutory item after Notification 141/2026 (06-Nov) and 139/2026 (03-Nov). CBIC-GST homepage responded without a new item; CBIC Tax Information Portal direct retrieval timed out and prior runner issuer-chain TLS failure/502 remains. GST Council's latest substantive materials remain the 57th Meeting recommendations/FAQs dated 08-Oct (recommendations nonbinding until implemented). ITAT showed 13-Nov pronouncement/cause lists only, not signed individual decisions. Supreme Court surfaced no new tax decision body. CESTAT final-order search remains CAPTCHA-gated; GSTAT prior runner TLS handshake failure remains. These are not runner-reachability tests.
- CBDT Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded with manifest media-verification records; the live 131-byte LFS pointers match each manifest SHA-256 and byte count. Neither was requeued; no fresh payload rehash occurred.
- Historical gaps remain open: original/as-enacted Income-tax Act, 1961 and amendment history; Finance Act 2010 and annual enacted Finance Act/Bill/memorandum series; Income-tax Rules 1962/2026 amendment chains and annual forms/schemas; GST Acts and post-2017 amendments; treaty texts/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies; and 21 unmatched LFS pointer paths. The queued Income-tax Rules, 1962 PDF lead still lacks a verified consolidation cutoff and reproduction basis. No new historical candidate or verified historical PDF was added.
- The separate hourly automation is confirmed enabled with no end date. The repository workflow YAML retains hourly cron `21 * * * *` UTC and discovery-first ordering; its enabled state is not directly exposed by the available API.

Coverage remains **incomplete**. Full subject/year catalogue reconciliation and the remaining source, rights, identity and media blockers are still required.

---

## 13-Nov-2026 17:18 UTC — live-first source and archive reconciliation

- Main commit at the start of this documentation pass: `7ddb4f93c27ddc656982f5f3e4d78185300236f5`. Recursive tree: 4,368 entries, not truncated.
- Live queue: **906 records / 906 unique IDs / 0 duplicates**; 356 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 497 with no direct or candidate PDF URL; 550 without a direct PDF URL. One historical candidate was added: `income-tax-rules-1962-official-department-pdf-version-pending`.
- Live manifest (unchanged): **2,714 records / 2,712 unique IDs / 2 duplicate IDs**; 2,713 downloaded-status and 1 pending identity verification; 2,703 PDF-path records; **1,819,848,171 manifest-declared bytes** (1,819,026,303 downloaded-status bytes; 821,868 pending). No manifest write or new media occurred.
- Current tree/media crosswalk: 2,724 PDF-named paths; 2,457 LFS pointer-text files (322,010 Git bytes); 2,436 pointers match manifest PDF paths and declare 1,556,439,188 LFS payload bytes; 21 pointer paths are unmanifested (one Finance Act 2025 path and 20 sample fixtures); 267 ordinary-Git PDFs total 258,143,183 Git bytes; no manifest PDF path is missing from the tree. Pointer-text size is not payload size. A full LFS payload rehash was **not** performed.
- New binding tax instruments, dated guidance versions and substantive tax judgment bodies verified in the 16:14:30–17:18:36 UTC window: **0 / 0 / 0**. New verified PDFs: **0**. Actual LFS payload bytes added: **0**. The 17:18 recency recheck returned no new official tax-law results.
- Historical backfill: one official Income Tax Department URL for an `INCOME-TAX RULES, 1962` PDF was added to the queue: [official PDF candidate](https://www.incometaxindia.gov.in/documents/d/guest/103120000000007783-pdf). The exact consolidation cutoff and first-page identity are unknown; the search result's crawl age is not a publication date. Reproduction terms remain pending, and the host cooldown runs until **2026-11-13 20:19:55 UTC**. This is not an as-enacted 1962 text and is not an archived PDF.
- Protected records: CBDT Notification 121/2026 remains downloaded at 421,278 declared bytes with SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; DGIT(Systems) Notification 3 of 2026 remains downloaded at 929,515 declared bytes with SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Both current LFS pointers match the manifest OID and declared size (131-byte pointer text each). Neither was requeued; this is a pointer cross-check, not a fresh payload rehash.
- Official web surfaces responding: Income Tax e-Filing Latest News, CBIC-GST search/home surface, GST Council What's New, DGTR/SETU, Supreme Court Latest Orders, CESTAT homepage and GSTAT statistics page. Search-only or direct-access limitations: eGazette direct open timed out (prior runner strict-TLS certificate failure); CBIC Tax Information Portal direct retrieval timed out (prior runner issuer-chain TLS failure); ITAT direct page timed out and only lists were visible; India Code direct Act pages timed out; MEA treaty page previously returned 403; CESTAT final-order search is CAPTCHA-gated. These are web-reader observations, not runner-reachability tests.
- Latest observed Actions run: [#939, attempt 7](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43403121963) failed before visible steps. Job `132004347369` had zero visible steps; log retrieval returned HTTP 404 `BlobNotFound`. No collector execution, runner-side probes, PDF attempts or LFS uploads are evidenced; the exact infrastructure root cause is unavailable. The workflow YAML retains hourly cron `21 * * * *` UTC and discovery-first steps; workflow enabled state was not directly exposed. The separate hourly automation remains enabled with no end date.
- Coverage remains **incomplete**. Subject/year catalogues are not reconciled; the highest-value gaps remain the original/as-enacted Income-tax Act 1961 and amendment history, full enacted Finance Act 2010 and annual Finance Act/Bill/memorandum series, complete Income-tax Rules 1962/2026 amendment chains and annual forms/schemas, GST Acts and post-2017 amendments, treaty texts/protocols, substantive SC/HC/ITAT/CESTAT/GSTAT decisions, and the 21 unmanifested pointer paths.

Detailed evidence: [17:18 UTC live-first run report](reports/2026/11/13/20261113T171836Z-live-first-release-and-income-tax-rules-backfill.md).

## 13-Nov-2026 14:20 UTC — live coverage and source-status reconciliation

- Main commit at start: f8a05eaa4586ffd893a311cc0173460b85c1bcee. Current recursive tree SHA/entry count could not be retrieved through the authenticated private-repository reader. Last full tree/LFS crosswalk is the 12:08Z snapshot only.
- Live queue: **905 records / 905 unique / 0 duplicates**; 355 direct PDF URLs; 58 candidate URL records (53 candidate-only); 497 without any PDF URL.
- Live manifest: **2,714 records / 2,712 unique / 2 duplicates**; 2,713 downloaded-status, 1 pending identity verification, 2,703 PDF records; 1,819,848,171 manifest-declared bytes (1,819,026,303 downloaded-status bytes; 821,868 pending).
- Latest manifest summary (13:26:41Z): 0 attempts, 0 new files, 0 downloaded/archived bytes, 0 failures, 787 permission skips, 9 per-item cooldown skips. New verified PDFs and actual LFS payload bytes added in this pass: **0 / 0**.
- Last full tree/LFS crosswalk (12:08Z; not refreshed in this pass): 2,457 pointer-text paths, 2,436 manifest-matched pointers declaring 1,556,439,188 LFS payload bytes, 267 ordinary-Git PDFs (258,143,183 Git bytes), 21 unmanifested pointers and no manifest PDF path missing from that snapshot. Full payload rehash was not performed.
- Official pages that responded: Income Tax e-Filing Latest News, GST Council What's New, Supreme Court latest orders/judgments, and CESTAT notice-status. ITAT search listings surfaced but direct open timed out. CBIC and Tax Information Portal timed out; eGazette returned 502; GSTAT runner TLS handshake failures persist. Supreme Court SCR and CESTAT final-order search are CAPTCHA-gated; no bypass.
- No new binding instrument, dated guidance version or substantive tax decision body was verified in the 13:26–14:20Z window. CESTAT's 09–13 Nov weekly dispatch report is index-only. No new queue item or PDF was added.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain media-verified in the live manifest and are not queued.
- Historical gaps remain: original Income-tax Act 1961 and Income-tax Act 2025; Finance Acts/Bills/memoranda by year (including full enacted Finance Act 2010); Income-tax Rules 1962/2026 and annual forms/schemas; GST Act amendment chains; treaties; and substantive tax judgments/orders. Four India Code consolidated GST Act PDFs remain terms-review-pending with no reproduction grant.
- The last-known 278 search-index gaps and 21 unmanifested LFS pointers were not recomputed in this pass. Coverage is incomplete; no subject/year catalogue family is declared reconciled.

Detailed evidence: [live-first official tax-law sweep](reports/2026/11/13/20261113T142018Z-live-first-official-tax-law-sweep.md).

## 13-Nov-2026 12:08 UTC — live coverage and archive reconciliation

- Main/tree at read: 9ef8a050416dcc2b19e97657465f7d4b50f958d2 / fe15102f37687ea87b892abe5f0e2e852e42589e; 4365 entries, not truncated.
- Queue: **905 records / 905 unique / 0 duplicates**; 355 direct PDF URLs; 58 candidate URL records (53 candidate-only); 497 with no direct/candidate PDF URL.
- Manifest: **2714 records / 2712 unique IDs / 2 duplicate IDs**; 2713 downloaded-status; 1 pending identity; 2703 PDF records; 1,819,848,171 total declared bytes (1,819,026,303 downloaded-status; 821,868 pending).
- Tree/media crosswalk: 2724 PDF paths; 2457 pointer-text paths (322,010 Git bytes); 2436 manifest-matched pointers declaring 1,556,439,188 LFS payload bytes; 267 ordinary Git PDFs (258,143,183 Git bytes); 21 unmanifested pointer paths; 0 manifest PDF paths missing from tree.
- Explicit media evidence: 33 structured verified-media records (36,369,157 recorded actual bytes) and 202 first-page identity flags. This is stored evidence, not a new full LFS payload rehash.
- New tax-law publications/substantive tax decision bodies verified in the 10:18–12:08 UTC window: **0**. New verified PDFs / actual LFS payload bytes added: **0 / 0**. The collector did not run because Actions #939 attempt 3 failed before visible steps.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded and media-verified with matching SHA/size in the LFS pointer; neither was requeued.
- The queue is three records higher than the 10:18 checkpoint. Its 11:27:38Z portal summary reports 2 new candidates and 1 metadata enrichment; the visible 13-Nov DGTR notices are procedural and permission-gated, not duty-imposition instruments.
- The latest source sweep records a courier.cbic.gov.in TLS handshake timeout and four GSTAT SSL handshake failures; www.incometaxindia.gov.in remains on 24-hour HTTP 403 cooldown through 20:19:55Z. No runner-side host probe occurred in Actions attempt 3.
- The last-known search-index gap count remains 278 and was not recomputed. The 21 unmanifested pointer paths include one Finance Act 2025 Gazette-named path and 20 sample assets. Full LFS payload rehash is not complete.

Coverage is **incomplete**. No subject/year family is declared complete. Detailed evidence: [12:08 UTC run report](reports/2026/11/13/20261113T1208Z-live-first-tax-law-sweep-actions-939-attempt3.md).

---
## 13-Nov-2026 10:40 IST / 05:10 UTC — live coverage evidence and legal-classification correction

- Main/tree at start: 141787a7b7b6a539cf439dc505b26210dee172b5 / 7fab925494412caa61547d4e8b86d5c58fa50d18; 4360 entries, not truncated.
- Queue: 902 unique records, 0 duplicate IDs; 352 direct PDF URLs, 58 candidate URL records (53 candidate-only), 497 with no direct/candidate PDF URL.
- Manifest: 2714 records / 2712 unique IDs; 2713 downloaded-status; 1 pending identity verification; 2703 PDF records; 1,819,848,171 total declared bytes (1,819,026,303 downloaded-status; 821,868 pending).
- Tree/media crosswalk: 2724 PDF paths; 2457 pointer-sized paths (322,010 Git pointer-text bytes); 2436 manifest-matched pointers declaring 1,556,439,188 LFS payload bytes; 267 ordinary Git PDFs (258,143,183 bytes); 21 unmanifested pointer paths (1 official Finance Act 2025 path, 20 sample paths); 0 manifest PDF paths missing from tree.
- Explicit media evidence: 33 records have media_verification.status=verified, %PDF- signature and matching pointer SHA/size; 202 have first_page_identity_verified=true. Full archive-wide LFS payload rehash not performed.
- Pending identity record remains egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate; it is not counted as archived.
- Notification 137/2026 is an issued rule notification, not a proposal: the official e-Filing-linked PDF shows G.S.R. 901(E), 19-Oct-2026, and the Seventh Amendment Rules; the existing Gazette record is already downloaded with explicit PDF/identity/hash/LFS verification. No duplicate queue item.
- No newly published in-scope instrument or substantive tax judgment was verified since 01:08 UTC. New PDFs: 0; LFS bytes added: 0. Latest Actions #938 attempt 2 failed before visible steps; the collector did not run.
- High-value gaps remain: original as-enacted Income-tax Act 1961 and amendment history; Finance Act 2010 and 2009–2014 Finance Act/Bill/memorandum series; full Income-tax Rules 1962/2026 amendments/corrigenda/forms/schemas; consolidated GST Acts and post-2017 amendment chain; treaty versions; substantive SC/HC/ITAT/CESTAT/GSTAT decision corpus. Last-known search-index gap count 278 was not recomputed.

Coverage is **not complete**. Detailed run record: research/reports/2026/11/13/20261113T051052Z-live-first-release-sweep-and-notification-137-correction.md.

---

## 13-Nov-2026 06:38 IST / 01:08 UTC — live archive evidence reconciliation

- Live main/tree: `e5cded8251d389e9c169f51310ef50e07da4abe2` / `f2e7f80f185b7ea4323b1bb8aa729bf543ca4625`; 4359 entries, not truncated.
- Live manifest: 2714 records; 2713 downloaded-status; 1 pending identity verification; 2703 PDF paths; 1,819,848,171 total declared bytes (1,819,026,303 downloaded-status; 821,868 pending).
- Live queue: 902 unique records, 0 duplicates; 352 direct PDF URLs; 58 candidate URL records (53 candidate-only); 497 without direct/candidate PDF URLs.
- Tree: 2724 PDF paths; 2457 pointer-sized PDF paths; 2436 manifest-matched pointer paths declaring 1,556,439,188 LFS payload bytes; 267 ordinary Git PDFs (258,143,183 bytes); 21 unmanifested pointers (1 official Finance Act 2025 path and 20 samples); 0 manifest PDF paths missing from tree.
- **Evidence-level distinction:** 33 records currently have explicit `media_verification.status=verified` plus `%PDF-` signature and matching pointer SHA/size; 202 records have `first_page_identity_verified=true`. These counts do not establish that every other downloaded-status record has a retrievable LFS payload. Full archive-wide LFS payload rehash was not performed.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 retain prior binary/first-page/SHA verification and matching LFS pointer metadata; both remain absent from the queue. No requeue.
- One pending identity record remains: `egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate`. Do not count it as archived.
- No new in-scope publication or queue ID was verified since 00:10 UTC. Current high-value unverified official leads are CBIC Circulars 265/11/2026-GST and 266/12/2026-GST; their official Tax Information Portal URLs timed out, and permission/terms review remains pending.
- Actions #937 attempt 5 failed before visible steps (0 steps; log 404 `BlobNotFound`); no collector or runner source probe. Current manifest summary records 0 attempts, 0 files, 0 bytes, 0 failures, 784 permission skips and 9 item cooldown skips.

**Coverage remains incomplete.** Last-known search-index gap count remains 278 and was not recomputed. The as-enacted Income-tax Act 1961, Finance Act 2010 and 2009–2014 annual series, full Income-tax Rules amendment chains, current consolidated GST texts, treaties/protocols, substantive court/tribunal decisions and annual forms/schemas remain open.

Full evidence: [01:08 UTC run report](reports/2026/11/13/20261113T010800Z-live-first-tax-law-release-sweep-actions-937.md).

---

## 13-Nov-2026 00:10 UTC — fresh live-tree reconciliation

- New official tax-law publications verified since the 23:50:32 UTC live queue snapshot: **0**; new queue IDs: **0**. The four DGTR 12-Nov procedural items and two GSTAT administrative/procedural listings dated 12-Nov are already represented in the queue.
- Live queue: **902 unique / 0 duplicate**; 352 direct PDF URLs, 58 candidate URL records (53 candidate-only), 550 without any PDF URL.
- Live manifest: **2,714 records**, 2,713 downloaded-status, 1 pending identity verification; 2,703 PDF records; total manifest-declared bytes **1,819,848,171**; downloaded-status declared bytes **1,819,026,303**; pending bytes **821,868**. Two duplicate document IDs are raw archive records with identical SHA/size but different paths.
- Live recursive tree: 4,358 entries, 2,724 PDF paths; no manifest PDF path is missing from the tree. There are 2,457 pointer-sized PDF paths (322,010 Git pointer-text bytes), 2,436 manifest-matched LFS PDF records declaring 1,556,439,188 payload bytes, and 267 ordinary Git PDFs (258,143,183 bytes).
- **21 unmanifested pointer paths remain:** one official Finance Act 2025 Gazette-named path and 20 sample PDFs. The pending Gazette 277401 titanium-dioxide candidate remains identity-unverified.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded and their pointer OID/size match the manifest; neither was requeued. Payload binaries were not rehashed in this pass.
- The last-known search-index gap count is 278; not recomputed here. Full LFS payload hash audit is not complete for this pass. **Coverage remains incomplete.**
- Actions #937 attempt 5 failed before visible steps (0 steps; log 404 BlobNotFound); no collector execution, new PDF, LFS payload byte or runner-side host probe occurred.

Detailed evidence: [current run report](reports/2026/11/13/20261113T001000Z-live-first-release-sweep-actions-937-attempt5.md).

---

## 12-Nov-2026 22:32 UTC — live release and archive integrity update

- New official releases after the 20:10 UTC checkpoint: **0 verified**. The current portal sweep checked 50 pages, queued 0 new candidate IDs and enriched 1 existing candidate.
- Historical media delta since that checkpoint: **6 verified NAA/GSTAT final-order PDFs; 3,333,097 bytes**. Current pointers match each record's manifest SHA-256 and size. The 22:28 UTC integrity snapshot reports 2,713 manifest records, 2,505 LFS-tracked paths, `full_hash=true`, 0 pointer-only documents and 278 not indexed.
- Current pass: 0 attempts, 0 new PDFs, 0 bytes, 0 failures. Queue 902 unique / 0 duplicates; 352 direct PDF URLs; 550 without direct URLs; 497 without any PDF URL.
- Actions #937 attempt 4 failed before visible steps; no runner-side collector or host probe ran. The hourly cron remains enabled.
- Current blockers: 8 Gazette first-page identity mismatches and 1 NAA non-PDF response from the 20:20 UTC run; one pending Gazette 277401 manifest path; one unmanifested Finance Act 2025 path; 278 search-index gaps; Delhi CUSAA 132/2022 permission pending; Bombay ITXAL/39/2026 PDF/terms unresolved.
- Coverage remains incomplete; no subject/year family is declared complete.

Detailed report: [research/reports/2026/11/12/20261112T2232Z-live-first-official-release-sweep-actions-937.md](research/reports/2026/11/12/20261112T2232Z-live-first-official-release-sweep-actions-937.md).

---

## 12-Nov-2026 20:10 UTC — current-release sweep, live tree and Actions #936

No new official tax-law publication first published after 12-Nov 19:10 UTC was verified. No queue ID, verified PDF or LFS payload byte was added. The latest visible sources remain CBDT Notification 141/2026 (4-Nov; listed 6-Nov), CBDT Notification 139/2026 (30-Oct; listed 3-Nov), CBIC GST rate notifications dated 28-Oct, GST Council 57th Meeting recommendations dated 8-Oct (nonbinding until implemented), GSTAT administrative updates dated 12-Nov already known, DGTR's four procedural items dated 12-Nov already queued, and ITAT 11-Nov pronouncement/cause lists rather than signed order bodies.

Live main `eadc57ee2c71d78733b211a693d853aa7022cafa`; recursive tree 4,348 entries, 2,718 PDF paths, 2,451 LFS-pointer-text candidates (321,223 Git bytes), 267 ordinary Git PDFs (258,143,183 Git bytes). Queue/manifest blobs are `ece35fcf97e1fc85d2d0cea9a57ec2340080dc85` / `a1b1f333f39c638b3a9ed61fb1ed36e64e292088`; large JSON bodies were not returned. Latest full inventory remains queue 908 unique records and manifest 2,708 records / 2,706 unique IDs / 2 duplicates / 2,707 downloaded-status / 1 pending identity, 1,816,515,074 total declared bytes. These are carried-forward manifest claims, not a fresh reparse or payload rehash.

Actions #936 (manual dispatch attempt 2) failed before visible steps; job 131458238040 had zero steps and log retrieval returned 404 `BlobNotFound`. The collector did not execute. The hourly workflow cron `21 * * * *` UTC remains configured. Web research opened DGTR, Income Tax e-Filing, GST Council, ITAT and CESTAT home pages; CBIC/GSTAT direct pages timed out, CESTAT/eCourts searches are CAPTCHA-gated, eGazette direct retrieval timed out. None of these web observations proves GitHub runner reachability; no runner probe ran.

Historical backfill made no media progress. India Code's official Act-number catalogue confirms Income-tax Act, 1961 as Act 43 of 1961, enacted 13-Sep-1961, but the exact detail page timed out and no as-enacted PDF was verified. Priorities remain the as-enacted Income-tax Acts 1961/2025 and amendment/commencement history; Finance Acts/Bills/memoranda; Income-tax Rules 1962/2026; post-2017 GST/CBIC; notified treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas; and the 21 unmanifested LFS pointer paths plus 278 search-index gaps.

Coverage remains incomplete; no subject/year family is declared complete. See [full run report](reports/2026/11/12/20261112T2010Z-hourly-release-sweep-actions-936.md) and [source-registry addendum](source-registry-addenda/2026-11-12-2010Z-official-source-sweep.json).

---

## 12-Nov-2026 19:10 UTC — live-first coverage and GSTAT date reconciliation

**No new official tax-law publication first published after the 12-Nov 18:46 UTC checkpoint was verified.** No new queue ID, verified PDF or actual LFS payload byte was added.

- The official GSTAT “Latest Updates” index now displays the BharatKosh payments circular as dated 12-11-2026. Earlier coverage already recorded it as an existing administrative/procedural candidate, but homepage/detail surfaces had shown 03/04-Nov dates. The current index exposes no publication time or direct PDF URL, and direct detail retrieval timed out. This is a date reconciliation only; no new post-checkpoint issue is established and no new queue ID is warranted.
- The same index displays the bench-reconstitution/classification item as 12-11-2026, while its official detail page still displays 01-08-2026. Treat this as an unresolved listing/detail discrepancy, not a new publication. GSTAT e-Journal coverage remains advertised through 31-Aug-2026.
- Four DGTR procedural publications dated 12-Nov remain visible and were already represented in the queue; they are not operative duty-imposition measures. CBDT's latest dated statutory entries remain Notifications 141/2026 (4-Nov; effective 1-Apr-2026) and 139/2026 (30-Oct). CBIC's visible latest remains 10/2026-Central Tax (Rate), dated 28-Oct. GST Council's latest press release remains the 57th Meeting recommendations (8-Oct; nonbinding pending implementation).
- Supreme Court's visible latest judgment is a 6-Nov non-tax matter. ITAT's latest visible uploads are lists/notices; one indexed PDF has contradictory hearing/pronouncement dates and is not treated as a new order. CESTAT final-order search remains CAPTCHA-gated.
- Queue/manifest blob SHAs and latest counts are recorded in [the 13-Nov run report](reports/2026/11/13/20261113T1910Z-hourly-release-sweep-actions-retry.md). The current queue/manifest JSON bodies exceed the connector's content-return limit, so no fresh full item-level reconciliation was possible. The latest available queue count remains 908 unique; manifest remains 2,708 records with 1,816,515,074 total declared bytes (not a fresh payload rehash).
- New verified PDFs / actual LFS bytes: **0 / 0**. Last full LFS crosswalk remains historical (17:36 UTC), not re-certified in this pass.
- Actions #935 re-run again failed before visible steps (job 131423831565; log retrieval 404 `BlobNotFound`). No collector execution or runner-side source test occurred.

Coverage remains incomplete; no subject/year family is declared complete. Keep new-release discovery first and historical backfill active in parallel.

---

## 12-Nov-2026 14:20 UTC — post-write live queue/manifest refresh

A second live fetch after the 14:13 documentation commit returned newer queue and manifest blobs. The latest commit visible to the private-repository commit-search interface remains `c623a58fcb0b8bdb0c2638c5b66fd04828098db1`; the refreshed file blobs are recorded in the post-write addendum because the connector did not expose the commit/tree object linking them.

- Queue blob `66c803f0173ac867dd26fc805ce6ad086977f6d0`, updated **14:19:53 UTC**: 908 records, 908 unique, 0 duplicates; 358 direct PDF URLs; 58 candidate/alternate URLs (53 candidate-only); 497 without any PDF URL. The 14:19 portal sweep checked 50 pages, added **0** candidates, enriched 1 existing record, and again recorded four GSTAT TLS handshake failures. The Income Tax legacy host API remained skipped under its active 403 cooldown.
- Manifest blob `ecd5abd9aa9ed2978a20a0f20feee9a9d742ffad`, updated **14:20:22 UTC**: 2,708 records (2,707 downloaded; 1 pending identity verification), 2,697 PDF records, 1,816,515,074 total declared bytes and 1,811,249,274 PDF-path declared bytes.
- Latest manifest summary: **0 attempts, 0 new files, 0 downloaded/archived bytes, 0 media failures**, 784 permission skips and 15 item retry-cooldown skips. No new verified PDF or LFS payload is evidenced.
- This refresh supersedes the 13:16 queue/manifest timestamps in the 14:13 run report; it does not change the coverage conclusion.

See [the 14:20 post-write source addendum](../source-registry-addenda/2026-11-12-1420Z-post-write-live-refresh.json).

---

## 12-Nov-2026 14:13 UTC — live-first coverage checkpoint

**Coverage remains incomplete. No subject/year family is declared complete.**

- Live queue: **908 records / 908 unique / 0 duplicates**; 358 direct PDF URLs; 58 candidate/alternate URLs (53 candidate-only); 497 without any PDF URL.
- Live manifest: **2,708 records**, 2,707 downloaded, 1 pending identity verification; 2,697 PDF records; 1,816,515,074 total declared bytes; 1,811,249,274 PDF-path declared bytes.
- Current-run media delta: **0 new verified PDFs; 0 actual LFS bytes added; 0 download attempts; 0 media failures**. The latest manifest summary is 13:16:33 UTC and predates this checkpoint.
- New-release-first checks found no new binding Income Tax, CBIC, GST Council, Gazette or court/tribunal document body with an official primary PDF. The 13:16 queue sweep added one DGTR procedural interested-party list; permission is required before reproduction and it does not itself impose duty.
- The Income Tax e-Filing page remains current through Notification 141/2026 (4-Nov instrument; 6-Nov listing; effective 1-Apr-2026). GST Council's latest press release is the 57th Meeting recommendations (8-Oct, nonbinding pending implementation). ITAT's 11-Nov entries are pronouncement/cause lists; GSTAT's e-Journal advertises coverage through 31-Aug-2026.
- Historical court-corpus leads remain unresolved at primary-source level: Arjun Flour Mills v State of Orissa (reported 4-Nov 2026; official Supreme Court judgment PDF not found) and Nilesh Ramesh Modi v ITO (Bombay HC, 2-Nov 2026; official case-search security code blocks automated retrieval). Neither is archived or queued from a secondary mirror.
- The 13:16 queue-discovery summary records four GSTAT `SSLV3_ALERT_HANDSHAKE_FAILURE` errors. eGazette's prior runner certificate-verification failure, CBIC timeouts, MEA 404, India Code's unreadable homepage, and CAPTCHA/security-code gates remain blockers. The legacy Income Tax host cooldown runs until 19:21 UTC.
- A full recursive main tree was not available through the connected private-repository read interface. Last-known tree/LFS counts from 13:04 are not re-certified as current.

Priority gaps remain: as-enacted Income-tax Acts 1961/2025 and amendment histories; Finance Acts/Bills/memoranda by year; Income-tax Rules 1962/2026 and corrigenda; post-2017 GST Acts/CBIC instruments; Indian-notified treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas/validation rules.

See [the full run report](reports/2026/11/12/20261112T1413Z-live-first-release-sweep-case-law-gaps-actions-935.md).

---

## 12-Nov-2026 13:04 UTC — new-release-first coverage audit

**Coverage remains incomplete; no subject/year family is declared complete.** No new binding tax instrument, substantive tax decision body or official guidance version was verified after the 12:04:51 UTC checkpoint. No new queue ID, verified PDF or LFS payload byte was added.

- Live queue: **907 unique / 0 duplicates**; 357 direct PDF URLs; 58 candidate/alternate URLs (53 candidate-only); 497 without any PDF URL.
- Manifest: **2,708 records** (2,707 downloaded-status; 1 pending identity), 2,697 PDF paths; **1,816,515,074 total declared bytes / 1,811,249,274 PDF-path declared bytes**. The last manifest summary is 12:21:29Z, before Actions #935; it records 0 attempts, 0 new files, 0 bytes, 783 permission skips and 15 retry-cooldown skips.
- Official current surfaces: Income Tax e-Filing latest dated statutory entry remains Notification 141/2026 (06-Nov listing); CBIC Tax Information still exposes 28-Oct rate notifications but direct retrieval timed out; GST Council's latest substantive entry remains the 57th Meeting recommendations/FAQ (08-Oct, nonbinding until implemented); eGazette's visible 12-Nov rows are Road Transport and Highways; Supreme Court's latest displayed judgments remain 06-Nov; ITAT's current uploads are pronouncement/cause lists, not signed orders.
- Three 12-Nov DGTR procedural trade-remedy notices are already permission-skipped in the queue; they are not duty-imposition notifications. CBIC Circular 265/11/2026-GST and 266/12/2026-GST remain candidate-only with official URLs but no verified PDF identity.
- India Code's legacy `.nic.in` root now redirects to `indiacode.gov.in`; the new official root returned no readable lines. MEA treaty page returned 403. CESTAT remains previously CAPTCHA-gated; GSTAT runner TLS status was not retested because no runner was allocated.
- New verified PDFs: **0**; actual LFS payload bytes added: **0**. Tree snapshot: 2,718 PDF paths; 2,451 LFS pointer-text files / 321,223 Git bytes; 267 ordinary-Git PDFs / 258,143,183 Git bytes; 2,430 manifest-tracked pointers declaring 1,553,106,091 payload bytes; 21 unmanifested pointer paths.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded with stored verified media records; current LFS pointer OIDs/sizes match their manifest SHA-256/byte counts. Neither was requeued.
- Actions #935 failed before runner allocation (0 steps; job log 404 `BlobNotFound`); no collector, runner-side host probe, candidate attempt or historical backfill ran. Hourly discovery-first cron and strict TLS remain configured.
- Highest-value gaps remain the original/as-enacted Income-tax Acts 1961/2025 and amendment/commencement history; Finance Acts/Bills/memoranda by year; Income-tax Rules 1962/2026; post-2017 GST statutes and CBIC instruments; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT bodies; annual forms/schemas; 21 unmanifested pointers and 278 search-index gaps.

Detailed evidence: [13:04 UTC run report](reports/2026/11/12/20261112T1304Z-live-first-hourly-source-sweep-actions-935.md) · [structured source-registry addendum](source-registry-addenda/2026-11-12-1304Z-live-first-hourly-source-check.json).

---

## 12-Nov-2026 11:16 UTC — new-release-first coverage audit

**Coverage remains incomplete; no subject/year family is declared complete.** The live queue already contains two newly added 12-Nov DGTR procedural letters concerning internally grooved copper tubes and pipes (one anti-subsidy/CVD investigation and one anti-dumping investigation). They are not duty-imposition notifications or enacted tax law. Both are permission-blocked under the DGTR website policy pending prior written reproduction permission; neither PDF binary or first-page identity was verified.

- New binding CBDT/CBIC instruments verified: 0.
- New substantive tax judgment/order bodies verified: 0.
- New verified PDFs: 0; actual LFS payload bytes added: 0; candidate download attempts: 0.
- Live queue metadata: 907 records / 907 unique IDs / 0 duplicates; 357 direct PDF URLs; 58 candidate/alternate URL records (53 candidate-only); 497 without either URL type. Large queue body was not returned by the connector; counts are from the 10:19 UTC live manifest/queue diff.
- Manifest checkpoint: 2,708 records (2,707 downloaded-status; 1 pending identity); 1,816,515,074 total declared bytes / 1,811,249,274 PDF-path declared bytes. These are carried-forward manifest declarations, not a full fresh binary or manifest audit. The 10:19:15Z summary records 0 attempts, 0 new files and 0 downloaded/archived bytes; its execution environment is not identified.
- Income Tax e-Filing latest visible dated statutory item: Notification 141/2026 (06-Nov listing); CBIC latest visible notifications: 28-Oct; GST Council latest press release: 57th Meeting recommendations (08-Oct, nonbinding until implemented); Supreme Court latest visible judgment: 06-Nov; ITAT 11-Nov items are pronouncement/cause lists, not verified substantive orders.
- Actions #934 failed before visible steps; job-log fetch returned 404 BlobNotFound. No runner-side source probe or collector execution is evidenced. Hourly workflow schedule 21 * * * * UTC remains configured and strict TLS remains enabled.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain protected as downloaded in the latest status evidence; their LFS pointer OIDs/sizes match the recorded manifest values. Neither was requeued; payloads were not rematerialized this pass.

Historical priorities remain: original/as-enacted Income-tax Act 1961 and amendment history; reconcile Income-tax Act 2025 original/amended versions and commencement; Finance Acts/Bills/memoranda by year; Income-tax Rules 1962/2026 and amendments; post-2017 GST statutes and CBIC instruments; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas/validation rules; 21 unmanifested LFS pointer paths and 278 search-index gaps. No historical item was processed because Actions had no runner.

Full evidence: [run report](reports/2026/11/12/20261112T1116Z-live-first-new-release-discovery-and-collector-audit.md) · [source-registry addendum](source-registry-addenda/2026-11-12-1116Z-live-first-discovery-and-collector-audit.json).

---

## 12-Nov-2026 09:02 UTC — live-first release and coverage checkpoint

**Coverage remains incomplete; no subject/year catalogue family is declared complete.** One new official SETU listing row is visible: AD/OI/063/2026 (Isopropyl Alcohol), displayed publication date 12-Nov-2026. The official DGTR case-detail page still shows the 06-Nov letter as its latest linked item; no exact PDF URL or first-page identity was verified, so this remains metadata-only. The separate 08:45Z TDI candidate in the queue is not corroborated by the visible DGTR homepage or TDI case-detail page and remains permission-gated.

- New binding CBDT/CBIC instruments verified: 0. New substantive tax judgment/order bodies verified: 0.
- New verified PDFs: 0. Actual LFS payload bytes added: 0.
- Live queue metadata: 905 records / 905 unique IDs / 0 duplicates; 355 direct PDF URLs; 58 candidate/alternate URLs (53 candidate-only); 497 without a direct or candidate PDF URL.
- Manifest: 2,708 records (2,707 downloaded-status; 1 pending identity), 1,816,515,074 declared bytes overall / 1,811,249,274 PDF-path bytes. The latest manifest summary at 08:45:48Z is a metadata refresh with 0 attempts and 0 files, not a collector execution.
- Actions #934 failed before visible steps; job log retrieval returned 404 `BlobNotFound`. No runner-side source probes or collector execution are evidenced.
- Historical gaps remain: original/as-enacted Income-tax Acts 1961/2025 and amendment histories; Finance Acts/Bills/memoranda by year; Income-tax Rules 1962/2026; post-2017 GST Acts and CBIC instruments; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas; unmanifested LFS pointers and full payload audit.

Full evidence: [live-first report](reports/2026/11/12/20261112T0902Z-live-first-discovery-and-queue-audit.md) · [source-registry addendum](source-registry-addenda/2026-11-12-0902Z-live-first-source-check.json).

---

## 12-Nov-2026 01:06 UTC — live-first release and coverage checkpoint

**Coverage remains incomplete; no subject/year catalogue family is declared complete.** Discovery remained first. In the 11-Nov 20:17 UTC–12-Nov 01:06 UTC window, no new binding tax instrument, official substantive tax decision body, new guidance version, queue ID, verified PDF or LFS payload byte was verified.

- Four 11-Nov DGTR customs/trade-remedy procedural notices are already represented in the queue and remain subject to prior reproduction permission. No PDF binary was fetched.
- Income Tax e-Filing's latest dated statutory items remain Notification 141/2026 (04-Nov instrument; 06-Nov portal listing; effective 01-Apr-2026) and Notification 139/2026 (30-Oct instrument; 03-Nov portal listing); both are already represented. FADS rollout and the integrated payment module are undated operational portal announcements, not new instrument/PDF candidates.
- CBIC-GST visible HSNS notifications 01–03/2026 and Advisory 09/2026 are already represented. The CBIC Tax Information Portal search surface still shows the 28-Oct 10/2026-Central Tax (Rate) item; direct retrieval timed out.
- GST Council's latest substantive press-release entry remains the 57th Meeting recommendations dated 08-Oct-2026; recommendations remain nonbinding until implemented by operative instruments. Its related FAQ is already represented.
- eGazette's visible 11-Nov IDs 277843–277846 are Ministry of Road Transport and Highways items. The 10-Nov Ministry of Finance 277814 item is a government-securities auction. ID 277819 remains a generic Ministry of Finance index row; its direct PDF timed out, so it was not classified or queued.
- Supreme Court's displayed latest judgments remain 06-Nov; ITAT 11-Nov uploads are pronouncement/cause lists and administrative notices, not individual signed orders. No new substantive High Court, CESTAT or GSTAT tax decision body was verified.
- Queue: **894 unique / 0 duplicates**; 344 direct PDF URLs; 58 candidate/alternate URLs (53 candidate-only); 497 without any PDF URL. Manifest: **2,708 records**, 2,697 PDF paths, **1,816,515,074 total declared bytes**, 1,811,249,274 PDF-path declared bytes; 33 structured media-verification records / 36,369,157 recorded actual bytes.
- New verified PDFs and actual LFS bytes: **0 / 0**. The 00:40 local integrity report full-hashed all 2,707 downloaded manifest records and found 0 stale index entries, but 278 records are not yet indexed. It also flags the pending 277401 Gazette identity record and an unmanifested Finance Act 2025 alias. Hash checking is not a substitute for first-page identity verification.
- Actions #933 failed before visible steps (job logs 404 `BlobNotFound`); no collector or runner-side source checks ran. The current workflow YAML still has its hourly cron. The separate hourly automation remains enabled.

Highest-priority gaps: original/as-enacted Income-tax Acts 1961 and 2025 plus amendment/commencement histories; Finance Acts/Bills/memoranda by year (especially 2009–2014 and complete 2010); Income-tax Rules 1962/2026; GST Acts and CBIC series; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas; 21 unmanifested LFS pointer paths; 278 unindexed documents.

Full evidence: [12-Nov live-first discovery and integrity audit](research/reports/2026/11/12/20261112T0106Z-live-first-discovery-and-integrity-audit.md).

---

## 11-Nov-2026 19:07 UTC — live-first coverage checkpoint

**Coverage remains incomplete; no subject/year catalogue family is declared complete.** New-release discovery remains the first workstream.

- Four official DGTR customs/trade-remedy procedural notices dated 11-Nov-2026 are present in the live queue: Ceramic Tablewares, DCC, Persulphates and Sodium Cyanide investigation notices. All four have official PDF URLs but remain `permission_required` under DGTR's website copyright policy; no binary was fetched or archived.
- The GSTAT Latest Updates search result now displays 11-Nov-2026 for two existing administrative candidates (BharatKosh payments circular; reconstitution/classification announcement). Earlier homepage/announcement dates conflict and direct detail retrieval failed. These are not treated as new instrument versions or new queue IDs.
- No new CBDT/CBIC binding instrument, GST Council implementation instrument, treaty/protocol or official substantive tax decision body was verified. ITAT 11-Nov uploads are pronouncement/cause lists and administrative notices; the Supreme Court's latest visible judgments remain 06-Nov. Secondary case-law leads remain separate from the official archive until primary signed PDFs are resolved.
- Queue: **894 records / 894 unique / 0 duplicates**; 344 direct PDF URLs; 58 candidate/alternate URLs (53 candidate-only); 497 without a direct or candidate PDF URL.
- Manifest: **2,708 records** (2,707 downloaded-status; 1 pending identity), 2,697 PDF paths; **1,816,515,074 total declared bytes** and **1,811,249,274 PDF-path declared bytes**. Structured media verification remains 33 records / 36,369,157 recorded actual bytes.
- Tree: 2,718 PDF paths; 2,451 LFS pointer-text files / 321,223 Git bytes; 2,430 manifest-tracked pointers declaring 1,553,106,091 payload bytes; 267 ordinary-Git PDFs / 258,143,183 bytes; 21 unmanifested pointer paths. Full LFS payload rehash remains incomplete.
- This pass added **0 verified PDFs** and **0 actual LFS payload bytes**. Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded, not requeued, and their re-read pointer OIDs/sizes match the manifest's prior `%PDF-`/first-page/hash records.
- Actions #931 failed before visible steps; job logs returned 404 `BlobNotFound`. No collector execution or runner-side source probes are evidenced. eGazette strict-TLS, CBIC Tax Information Portal timeout/issuer-chain, GSTAT TLS/detail timeout, CESTAT CAPTCHA, India Code binary/terms and MEA treaty-page blockers remain unresolved or untested.

Highest-priority catalogue gaps remain: original/as-enacted Income-tax Acts 1961 and 2025 with amendment/commencement histories; Finance Acts/Bills/memoranda by year (especially 2009–2014 and complete 2010); Income-tax Rules 1962/2026; post-2017 GST Acts and CBIC series; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas/validation rules; 21 unmanifested LFS pointer paths and a full payload audit.

Full run evidence: [live-first official release audit](reports/2026/11/11/20261111T1907Z-live-first-official-release-audit.md).

---

## 11-Nov-2026 12:05 UTC — live-first release and archive reconciliation

**Coverage remains incomplete.** New-release discovery remains the first workstream; historical backfill remains secondary and ongoing. This checkpoint reconciles the current live main tree, queue, manifest, LFS pointer-text crosswalk, official-source web observations and the latest inspectable Actions job.

- Discovery window 11:48:47–12:05:06 UTC: **0** new binding tax instruments, **0** new substantive tax decision bodies, **0** verifiable new guidance versions, **0** new queue IDs, **0** new verified PDFs and **0** actual LFS payload bytes added.
- Main/tree at check start: `c4467a79d61071ff8838b427fd7338c557d61d34`; 4,320 entries, not truncated.
- Queue: **893 records / 893 unique IDs / 0 duplicates**; 343 direct PDF URL records; 58 candidate URL records (53 candidate-only); 497 with no direct or candidate PDF URL.
- Manifest: **2,708 records** (2,707 downloaded-status; 1 pending identity); 2,697 PDF paths; **1,816,515,074 total declared bytes** and **1,811,249,274 PDF-path declared bytes**. Structured media verification: 33 records / 36,369,157 recorded actual bytes.
- Tree: 2,718 PDF paths; 2,451 LFS pointer texts / 321,223 pointer-text bytes; 2,430 manifest-tracked pointers / 1,553,106,091 declared payload bytes; 267 ordinary-Git PDFs / 258,143,183 bytes; 21 unmanifested pointer paths. All manifest PDF paths exist. No full LFS payload rehash.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded; their current LFS pointer OIDs/sizes match stored SHA-256 and byte counts. Neither was requeued; payloads were not freshly rematerialized.
- The 2025 Gazette records for Finance Act 2025, Notification 16/2025–Central Tax and original Income-tax Act 2025 remain provenance-held: prior source retrieval disabled TLS verification. Finance Act 2025 has a structured PDF/first-page record but no strict-TLS provenance; the other two lack structured media verification. Their manifest `downloaded` status is not archive-grade proof.
- Income Tax e-Filing latest dated statutory item remains Notification 141/2026 (06-Nov); CBIC-GST visible items are already represented; CBIC Tax Information Portal search still exposes 28-Oct material but direct open timed out; GST Council's latest substantive release remains 57th Meeting recommendations (08-Oct; nonbinding until implemented); Supreme Court visible latest judgments remain 06-Nov and orders 05-Nov (uploaded 10-Nov); ITAT 10-Nov uploads are lists/notices, not individual signed orders. The legal-heir help-page search snippet's 11-Nov review date was not independently verifiable; its manual destination is HTML and icons are SVG.
- Source blockers: eGazette prior DNS/connection and strict-TLS certificate failure; Tax Information Portal direct timeout and prior issuer-chain TLS/502; legacy Income Tax host HTTP 403 cooldown through 18:43:38Z; four GSTAT TLS handshake failures in earlier discovery metadata (not a current runner test); CESTAT CAPTCHA gate; MEA treaty URL currently redirects to an error page. No TLS or CAPTCHA bypass.
- Actions [#923](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43013133226) attempts 1 and 2 failed before visible steps (zero steps; log retrieval 404 `BlobNotFound`). No runner was allocated; collector did not execute; no runner-side source probes occurred. Collector attempts/failures and actual LFS bytes attributable to this run: **0 / 0 / 0**. Exact pre-step platform cause is not exposed.
- Highest-value gaps remain original/as-enacted Income-tax Act 1961 and Income-tax Act 2025/version histories; Finance Acts 2009–2014 including complete 2010 Act; complete Income-tax Rules 1962/2026; GST Acts and CBIC series; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas; 21 unmanifested LFS pointers and full payload audit.
- Full detail: [12:05Z live-first discovery and Actions audit](reports/2026/11/11/20261111T1205Z-live-first-release-and-archive-audit.md).

---

## 11-Nov-2026 11:48 UTC — live-first release and archive reconciliation

**Coverage remains incomplete.** Discovery of new official releases remains first; historical backfill remains secondary and ongoing. This checkpoint reconciles the live main tree, queue, manifest, LFS pointer-text crosswalk and current official-source web checks. It is not a full subject/year catalogue reconciliation or a full LFS payload rehash.

- Discovery window 11:35:25–11:48:47 UTC: **0** new binding tax instruments, **0** new substantive tax decision bodies, **0** new guidance candidates with a verifiable new version, **0** new queue IDs, **0** new verified PDFs and **0** actual LFS payload bytes added.
- Main at check start: `22eb21779f5aa7a84483d465388def6f2cb1be85`; tree: 4,319 entries, not truncated.
- Queue: **893 records / 893 unique IDs / 0 duplicates**; 343 direct PDF URL records; 58 candidate URL records (53 candidate-only); 497 with no direct or candidate PDF URL.
- Manifest: **2,708 records** (2,707 downloaded-status; 1 pending identity); 2,697 PDF paths (2,696 downloaded; 1 pending); **1,816,515,074 total declared bytes** and **1,811,249,274 PDF-path declared bytes**. Structured media verification: 33 records / 36,369,157 recorded actual bytes.
- Tree: 2,718 PDF paths; 2,451 LFS pointer texts / 321,223 pointer-text bytes; 2,430 manifest-tracked pointers / 1,553,106,091 declared payload bytes; 267 ordinary-Git PDFs / 258,143,183 bytes; 21 unmanifested pointer paths. All manifest PDF paths exist. No full LFS payload rehash.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain `downloaded`; structured media records retain verified `%PDF-` signatures, first-page identities, actual byte counts and SHA-256 values, and the current LFS pointer OIDs/sizes match. Neither was requeued; payloads were not freshly rematerialized in this pass.
- Income Tax e-Filing latest dated item remains Notification 141/2026 (06-Nov); CBIC-GST visible HSNS items are already represented; CBIC Tax Information Portal still exposes 28-Oct material but direct open timed out; GST Council's latest substantive release remains 57th Meeting recommendations (08-Oct, nonbinding until implemented); Supreme Court visible latest judgments remain 06-Nov and orders 05-Nov (uploaded 10-Nov); ITAT 10-Nov uploads are lists/notices, not individual signed orders. India Code confirms Income-tax Act 1961 metadata, but its direct PDF timed out and the original as-enacted binary remains unresolved.
- Source blockers: eGazette prior DNS/connection and strict-TLS certificate failure; Tax Information Portal direct timeout and prior issuer-chain TLS/502; legacy Income Tax host HTTP 403 cooldown through 18:43:38Z; four GSTAT TLS handshake failures in earlier 08:30 discovery metadata (not a runner test); CESTAT CAPTCHA gate; MEA treaty page prior HTTP 403. No TLS or CAPTCHA bypass.
- Actions [#923](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43013133226) attempts 1 and 2 both failed before visible steps (zero steps; 404 `BlobNotFound` logs). No runner was allocated; collector did not execute; no runner-side source probes occurred. Collector attempts/failures and actual LFS bytes attributable to those attempts: **0 / 0 / 0**. Exact pre-step platform cause is not exposed.
- Highest-value gaps remain original/as-enacted Income-tax Act 1961 and as-enacted Income-tax Act 2025/version histories; Finance Acts 2009–2014 including complete 2010 Act; complete Income-tax Rules 1962/2026; GST Acts and CBIC series; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas; 21 unmanifested LFS pointers and the full payload audit.
- Full detail: [live-first discovery and Actions retry audit](reports/2026/11/11/20261111T1148Z-live-first-discovery-and-actions-retry.md).

---

## 11-Nov-2026 09:12 UTC — live-first coverage and archive reconciliation

**Coverage remains incomplete.** This checkpoint is based on the live main tree, queue, manifest, LFS pointer-text crosswalk and official-source web checks. It is not a full subject/year catalogue reconciliation or a full LFS payload rehash.

- Discovery window 08:34–09:12 UTC: **0** new binding tax instruments, **0** new substantive tax decision bodies, **0** new queue IDs, **0** new verified PDFs and **0** actual LFS payload bytes uploaded.
- One historical Income-tax Act, 2025 FAQ index and its official HTML topic pages were added to the source registry. They have no displayed publication date and no PDF attachment; this is an HTML guidance reference only, not a new publication or PDF archive.
- Queue: **893 records / 893 unique IDs / 0 duplicates**; 343 direct PDF URLs; 58 candidate PDF URL records (53 candidate-only); 497 with neither direct nor candidate PDF URL. Canonical integrity counters agree. Two older compatibility aliases remain stale (338 versus 343 direct URLs; 496 versus 497 no-URL); the alias-writer gap is documented for a tested code repair.
- Manifest: **2,708 records** (2,707 downloaded; 1 pending identity verification); 2,697 PDF paths (2,696 downloaded; 1 pending); **1,816,515,074 total declared bytes** and **1,811,249,274 PDF-path declared bytes**. Structured media verification: 33 records / 36,369,157 recorded actual bytes. These are manifest declarations/records, not a fresh full-payload rehash.
- Live tree: 2,718 PDF paths; 2,451 LFS pointer-text files / 321,223 pointer-text bytes; 2,430 manifest-tracked pointers / 1,553,106,091 declared payload bytes; 267 ordinary-Git PDFs / 258,143,183 bytes; 21 unmanifested LFS pointer paths. All 2,697 manifest PDF paths exist. No full LFS payload rehash was performed.
- Three 11-Nov DGTR procedural records (DCC, Persulphates and Sodium Cyanide) are already in the queue with prior-reproduction-permission holds; they are not duty-imposition notifications and do not close a statutory tax-law coverage gap. The DGTR Public Hearing index is an event index and is excluded from publication-date inference.
- e-Filing latest dated statutory item remains Notification 141/2026 (06-Nov; effective 01-Apr-2026); Notification 139/2026 is dated 30-Oct and portal-published 03-Nov. CBIC yielded no new 11-Nov instrument; GST Council's latest substantive release remains the 57th Meeting recommendations (08-Oct; nonbinding until implemented); no new substantive Supreme Court tax judgment body was verified. ITAT 10-Nov uploads remain lists/notices, not signed individual orders.
- The queue's 08:30:41Z discovery metadata reports 50 pages checked, 0 new candidates, 1 metadata enrichment, 5 index failures (4 GSTAT strict-TLS handshakes; 1 DGTR timeout) and the legacy Income Tax headless API skipped under its 403 cooldown through 18:43:38Z. These observations are not GitHub Actions runner reachability tests.
- Actions #921 attempt 3 failed before visible steps (job 130430659295, zero steps, log retrieval 404 `BlobNotFound`). No runner was allocated, no collector executed and no runner-side source probes occurred. The repository workflow YAML still declares `21 * * * *` UTC; the separate hourly automation remains enabled with no end date.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain `downloaded`; recorded first-page identity, `%PDF-`, SHA-256 and byte counts match the live LFS pointer OID/size. Neither was requeued. Their underlying payloads were not freshly rematerialized in this pass.
- Highest-value gaps remain: original/as-enacted Income-tax Act 1961 and complete amendment/commencement history; as-enacted Income-tax Act 2025 and version/commencement history; Finance Acts/Bills/memoranda by year (especially 2009–2014 and Finance Act 2010); complete Income-tax Rules 1962/2026 and amendments/corrigenda; CGST/IGST/UTGST/Compensation Acts and CBIC rules/notifications/circulars/orders; DTAA/TIEA/MoU texts and protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/instructions/FAQs/schemas/validation rules; 21 unmanifested LFS pointers and the full payload audit.

Full run evidence: [live-first release, queue integrity and Actions retry](reports/2026/11/11/20261111T0912Z-live-first-release-queue-integrity-and-runner-audit.md).

---

## 11-Nov-2026 — live-first coverage reconciliation (checked through 07:12 UTC)

- New verified binding tax instruments / new official substantive tax decisions / new PDFs / actual LFS bytes: **0 / 0 / 0 / 0**.
- Two 11-Nov DGTR procedural extension notices were added to the live queue by the 06:42Z discovery pass. They are customs/trade-remedy procedural notices, not duty-imposition instruments; reproduction permission remains required. They do not close a tax-law subject/year coverage gap.
- Live queue: **892 unique IDs / 0 duplicates**; 342 direct PDF URLs; 58 candidate/alternate URL records (53 candidate-only); 497 records without any PDF URL. Manifest: **2,708 records**, 2,697 PDF paths, 2,696 downloaded-status paths, 1 pending PDF path and 1,816,515,074 declared bytes overall.
- Current tree: 2,718 PDF paths; 2,451 LFS pointer-text files; 267 ordinary-Git PDFs; 21 unmanifested LFS pointer paths. No full LFS payload rehash was performed.
- Income Tax e-Filing latest dated legal update remains 06-Nov; CBIC latest visible batch 28-Oct; GST Council latest substantive release 08-Oct; Supreme Court latest visible judgments 06-Nov/orders 05-Nov; ITAT 10-Nov uploads are lists/notices. No new official substantive tax decision body was verified.
- Actions #921 attempt 2 again failed before visible steps; zero runner-side source checks and zero collector attempts. Web visibility is not runner reachability.
- Highest-value gaps remain original as-enacted Income-tax Act 1961 and Income-tax Act 2025 text/history; Finance Acts 2009–2014; complete Income-tax Rules 1962/2026; GST Acts and CBIC series; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas; and the 21 unmanifested pointers plus full LFS payload audit.

**Coverage remains incomplete.** No subject/year catalogue family is marked complete.

---

## 11-Nov-2026 06:07 UTC — live-first coverage audit

- New dated binding tax releases / new guidance candidates / new substantive decision bodies / new queue IDs / new verified PDFs / actual LFS bytes: **0 / 0 / 0 / 0 / 0 / 0**.
- Queue: **890 unique IDs / 0 duplicates**; 340 direct PDF URLs; 62 candidate/alternate URL records; 497 without a direct or candidate URL. Historical-backfill tags: **655**.
- Manifest: **2708 records**, 2697 PDF paths, 2696 downloaded-status PDF paths, 1 pending PDF path, **1,816,515,074 declared bytes overall**. Structured media verification: **33 records / 36,369,157 recorded actual bytes**.
- Live tree: 2718 PDF paths; 2451 LFS pointer texts; 2430 manifest-tracked pointers declaring 1,553,106,091 payload bytes; 267 ordinary-Git PDFs / 258,143,183 bytes; 21 unmanifested pointer paths. All manifest PDF paths exist; no full LFS payload rehash.
- Current official listings did not reveal a new release: Income Tax e-Filing 06-Nov/03-Nov notifications and 27-Oct proposal; CBIC 28-Oct rate batch; GST Council 08-Oct 57th Meeting material; ITAT 10-Nov lists only; Supreme Court visible latest orders 05-Nov. Bills/proposals and nonbinding GST Council recommendations remain separately classified.
- Notification 121/2026 and Notification 3/2026 remain downloaded with recorded %PDF-, first-page identity, byte count, SHA-256 and matching live LFS pointer OID/size. Neither was requeued.
- Actions #921 failed before runner allocation; zero steps and log 404 `BlobNotFound`. No runner-side source reachability was tested. eGazette cooldown/TLS, CBIC issuer-chain/direct-open, GSTAT strict-TLS, CESTAT CAPTCHA, and legacy Income Tax 403 cooldown remain blockers.
- Highest-value gaps: original Income-tax Act 1961 and 2025 Gazette text/history; Finance Acts 2009–2014; complete Income-tax Rules 1962/2026; GST Acts and CBIC series; treaty/protocol permissions; substantive tax judgments; annual forms/schema/validation rules; full LFS payload audit.

**Coverage remains incomplete.** No subject/year catalogue family is marked complete.

---
## 11-Nov-2026 04:16 UTC — live-first coverage audit

- New dated in-scope releases / new official guidance candidates / new substantive tax decision bodies / new queue IDs / new verified PDFs / actual LFS bytes: **0 / 0 / 0 / 0 / 0 / 0**.
- Queue: 890 unique IDs, 0 duplicates; 340 direct PDF URLs; 62 candidate/alternate URL records (53 candidate-only); 497 without either URL type.
- Manifest: 2,708 records (2,707 downloaded-status, 1 pending identity), 2,697 PDF paths, 1,816,515,074 declared bytes. Structured media verification: 33 records / 36,369,157 actual bytes.
- Tree: 2,718 PDF paths; 2,451 LFS pointer texts / 321,223 pointer-text bytes; 2,430 manifest-tracked LFS pointers / 1,553,106,091 declared payload bytes; 267 ordinary-Git PDFs / 258,143,183 bytes; 21 unmanifested pointer paths. All manifest PDF paths exist; no full LFS payload rehash.
- Income Tax e-Filing's latest dated items remain Notifications 141/2026 and 139/2026; FADS Form 3 is now shown as online-enabled, but the user manual is HTML-only and the PDF icons are SVG assets. CBIC's 28-Oct rate-notification batch remains in the queue; direct portal open timed out. GST Council 57th Meeting recommendations/FAQ (08-Oct) remain latest substantive materials and recommendations are nonbinding until implemented. DGTR/SETU's 10-Nov items are already queued; ITAT 10-Nov uploads are lists, not individual orders; no new Supreme Court tax judgment body surfaced.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain structured-media-verified and were not requeued. Notification 141/2026's pointer matches its manifest but lacks structured media verification; its path is now in the priority LFS verification list.
- Actions #919 attempt 2, #920 push and #167 validation failed before visible steps; each job had zero steps and log retrieval returned 404 `BlobNotFound`. No runner, collector or runner-side source tests executed. The workflow cron remains `21 * * * *` UTC.
- Historical coverage remains incomplete: original Income-tax Act 1961 and amendment history; Income-tax Act 2025 strict-TLS provenance/commencement; Finance Acts 2009–2014; complete Income-tax Rules 1962/2026; GST Acts/CBIC series; treaties/protocols; substantive tax judgments; annual forms/schemas/validation rules; full LFS payload audit.
- Full detail: [live-first official-source and priority-media check](reports/2026/11/11/0416Z-live-first-official-source-and-priority-media-check.md).

**Coverage remains incomplete.** No subject/year catalogue family is marked complete.

---

## 11-Nov-2026 — strict-TLS provenance correction

The 8-Nov verification report `research/reports/2026/11/08/0836Z-verified-finance-act-2025-and-ita-2025-gazette-pdfs.md` explicitly states that its direct eGazette downloads used insecure SSL/TLS verification disabled. The stored LFS pointers match the manifest's SHA-256 and byte counts, but this does not establish a verified official source transport.

- Finance Act 2025 (Act 7 of 2025): stored media and first-page identity are recorded as verified, but source TLS provenance is pending; not archive-grade.
- Notification 16/2025-Central Tax: manifest-present, but structured media verification is absent and source TLS provenance is pending; not archive-grade.
- Income-tax Act 2025 (Act 30 of 2025), original Gazette: manifest-present, but structured media verification is absent and source TLS provenance is pending; not archive-grade.
- No exact alternate official binary was found. No retry was made while the eGazette source cooldown/certificate issue remains active. No TLS checks were disabled in this run.
- The manifest still says `downloaded` for these records because its update request failed with an HTTP/2 transport error. The correction overlay is `research/manifest-provenance-corrections/2026-11-11T0131Z.json`; the detailed correction is `research/reports/2026/11/11/0131Z-gazette-tls-provenance-correction.md`. Do not interpret the existing manifest status as archive-grade verification.

---

# Current verified coverage checkpoint — 11 November 2026, 04:35 IST (10 November 2026, 23:05 UTC)

**Coverage remains incomplete.** New-release discovery remains first; historical backfill remains secondary and ongoing. This checkpoint reconciles the live main tree, queue, manifest, LFS pointer texts and current official-source checks. It does not claim a complete subject/year catalogue sweep or a fresh full LFS payload rehash.

- Discovery window: 2026-11-10T21:06:45Z–2026-11-10T23:05:14Z. New binding tax instruments / new substantive tax judgment bodies / new current-release queue IDs / new verified PDFs / actual LFS bytes: **0 / 0 / 0 / 0 / 0**.
- Main at check start: `c4084933e84823507e4157bf4e81b8775b49dcbc`; tree read: 4,304 entries.
- Queue: **890** unique IDs / 0 duplicates; 340 direct PDF URLs; 62 candidate-URL records (55 candidate-only); 495 without either URL type; 550 without a direct PDF URL.
- Manifest: **2,708** records (2,707 downloaded-status; 1 pending identity); 2,697 PDF paths; **1,816,515,074** total declared bytes and **1,811,249,274** PDF-path declared bytes.
- Structured media verification: 33 records / 36,369,157 recorded actual bytes. These are recorded manifest audits, not a fresh full-payload rehash.
- Live tree crosswalk: 2,718 PDF paths; 2,451 LFS pointer-text blobs (321,223 pointer-text bytes), including 2,430 manifest-tracked pointers with 1,553,106,091 manifest-declared payload bytes; 267 ordinary-Git PDFs (258,143,183 bytes). All 2,697 manifest PDF paths exist; 21 PDF paths are unmanifested pointer texts (one Finance Act 2025 pointer and 20 samples). Pointer-text bytes are not payload bytes.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded with structured verified-media records. Live pointer OIDs and sizes match their recorded SHA-256 and actual byte counts; the underlying payloads were not re-downloaded in this pass.
- Latest manifest collector summary (22:26:28Z): 0 attempts / 0 failures, 0 new files / 0 bytes, 766 permission skips and 15 item retry-cooldown skips. This is not an Actions run.
- Actions run #918 attempt 1 and authorized attempt 2 both failed before visible steps; each job had zero steps and log retrieval returned 404 `BlobNotFound`. No runner-side source probes or ingestion occurred. Workflow YAML still declares hourly cron `21 * * * *` UTC.
- e-Filing's latest dated entries remain Notifications 141/2026 (06-Nov) and 139/2026 (03-Nov), already represented. CBIC Tax Information Portal search still shows the 28-Oct rate-notification batch; direct open returned 502. GST Council 57th Meeting recommendations/FAQs dated 08-Oct remain latest substantive material; recommendations are nonbinding until implemented. ITAT 10-Nov uploads were pronouncement/cause lists, not individual order bodies. CESTAT's latest visible 09-Nov item was a weekly dispatch report; final-order search remains CAPTCHA-gated. GSTAT has a prior strict-TLS chain failure; MEA treaty access previously returned 403; legacy Income Tax notifications host remains on 403 cooldown until 2026-11-11T18:43:38Z.
- Historical search did not resolve an original as-enacted Income-tax Act, 1961 or complete enacted Finance Act, 2010 PDF. The official repeal table and India Code Circular No. 1/2011 are not substitutes for those enacted texts.
- Full detail: [live-first hourly discovery and archive audit](reports/2026/11/10/20261110T230514Z-live-first-hourly-check.md).

---

# Current verified coverage checkpoint — 11 November 2026, 02:36 IST (10 November 2026, 21:06 UTC)

**Coverage remains incomplete.** New-release discovery remains the first workstream; historical backfill remains secondary and ongoing. This checkpoint reconciles the current live tree, queue and manifest. It does not claim a complete subject/year catalogue sweep or a fresh full LFS payload audit.

- Discovery window: 2026-11-10T20:08:30Z–2026-11-10T21:06:45Z. New binding tax instruments / new substantive tax judgment bodies / new current-release queue IDs / new verified PDFs / actual LFS bytes: **0 / 0 / 0 / 0 / 0**.
- Main at check start: `9293ef32c6a94c974891fbfe9db4933a856c0c06`; root tree `4f343fff864de804c72cca4fc58b33479b1c706f` (4,303 entries; not truncated).
- Queue: **890** unique IDs / 0 duplicates; 340 direct PDF URLs; 58 candidate-URL records (53 candidate-only); 497 without either URL type.
- Manifest: **2,708** records (2,707 downloaded-status; 1 pending identity); 2,697 PDF paths; **1,816,515,074** total declared bytes and **1,811,249,274** PDF-path declared bytes.
- Structured media verification: 33 records / 36,369,157 recorded actual bytes. These are recorded manifest audits, not a fresh full-payload rehash.
- Live tree crosswalk: 2,718 PDF paths; 2,451 LFS pointer-text blobs (321,223 pointer-text bytes), including 2,430 manifest-tracked pointers with 1,553,106,091 manifest-declared payload bytes; 267 ordinary-Git PDFs (258,143,183 bytes). All 2,697 manifest PDF paths exist; 21 PDF paths are unmanifested (one Finance Act 2025 pointer and 20 samples). Pointer-text bytes are not payload bytes.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded with structured verified-media records; their current pointer OIDs and sizes match the manifest SHA-256 and actual byte counts. Their payloads were not re-downloaded in this pass; neither was requeued.
- Latest manifest collector summary (20:28:17Z): 0 attempts / 0 failures, 0 new files / 0 bytes, 766 permission skips and 15 item retry-cooldown skips. The last actual attempt batch at 18:44:14Z–18:44:38Z contained 14 first-page identity mismatches and 1 non-PDF response; it is not attributed to this check.
- Actions run #918 failed before visible steps; job 130121336271 had zero steps and log retrieval returned 404 `BlobNotFound`. No runner-side source probes or ingestion occurred. The workflow YAML still declares hourly cron `21 * * * *` UTC.
- Income Tax e-Filing's latest dated entries remain Notifications 141/2026 (06-Nov) and 139/2026 (03-Nov), already represented. The CBIC Tax Information Portal search surface still shows the 28-Oct rate-notification batch; direct open timed out. GST Council 57th Meeting recommendations/FAQs dated 08-Oct remain latest substantive material; recommendations are nonbinding until implemented. ITAT 10-Nov uploads were pronouncement/cause lists, not verified individual order bodies. CESTAT remains CAPTCHA-gated; GSTAT has a prior strict-TLS chain failure; MEA treaty access previously returned 403; legacy Income Tax notifications host remains on 403 cooldown until 2026-11-11T18:43:38Z.
- One 05-Nov eGazette historical lead (Gazette ID `CG-DL-E-05112026-277715`, subject “Provisional Assessment”) was reviewed. The official PDF URL returned 502; instrument identity, legal classification and terms remain pending. It was not queued or archived. The 10-Nov row `CG-DL-E-10112026-277819` remains generic/index-only and was not classified as tax law.
- Full detail: [live-first hourly discovery and archive audit](reports/2026/11/10/20261110T210645Z-live-first-hourly-check.md).

---

# Current verified coverage checkpoint — 11 November 2026, 00:38 IST (10 November 2026, 19:08 UTC)

**Coverage remains incomplete.** New-release discovery remains the first workstream; historical backfill remains secondary and ongoing. This checkpoint is a read-only catalogue/manifest audit; no new queue or manifest item was added.

- Discovery window: 2026-11-10 17:15:59Z–19:08:12Z. New binding tax instruments / new substantive tax judgment bodies / new queue IDs / new verified PDFs / actual LFS bytes: **0 / 0 / 0 / 0 / 0**. Two 10-Nov DGTR procedural items were reconfirmed but already queued and remain permission-gated. The 12-Nov SETU item is future-dated. ITAT pronouncement/cause lists were not treated as individual judgments.
- Main at check start: `a6cae4489586efe522d0164a6e99f88420fa68fc`; root tree `ea049867bc695438da19e8108c50225916f22723` (4,300 entries; not truncated).
- Queue: 890 unique IDs / 0 duplicates; 340 direct PDF URLs; 58 candidate-URL records; 497 without either URL type.
- Manifest: 2,708 records (2,707 downloaded-status; 1 pending identity); 2,697 PDF paths; 1,816,515,074 declared bytes.
- Structured media verification: 33 records / 36,369,157 recorded actual bytes. These are recorded manifest audits, not a fresh full-payload rehash.
- Live tree crosswalk: 2,718 PDF paths; 2,451 LFS pointer-text blobs (321,223 pointer-text bytes), including 2,430 manifest-tracked pointers with 1,553,106,091 manifest-declared payload bytes; 267 ordinary-Git PDFs (258,143,183 bytes). All 2,697 manifest PDF paths exist; 21 PDF paths are unmanifested (one Finance Act 2025 pointer and 20 samples). Actual LFS payloads were not freshly rehashed.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded with verified media records and current pointer OID/size matches; neither is queued. Their payloads were not re-downloaded in this check.
- Latest manifest collector summary at 18:45:04Z records 15 attempts / 15 failures, 0 new files / 0 bytes, 766 permission skips and 0 cooldown skips. Failure breakdown: 8 eGazette identity mismatches, 6 NAA identity mismatches and 1 NAA non-PDF response. This is not attributed to Actions run #917.
- Actions run #917 failed before visible steps; the job had no steps and log retrieval returned 404 `BlobNotFound`. No runner-side source probes or ingestion occurred. The workflow YAML still declares hourly cron `21 * * * *` UTC.
- Official web/search surfaces responded for Income Tax e-Filing, CBIC/CBIC-GST, GST Council, DGTR/SETU, Supreme Court and ITAT. eGazette direct retrieval remains limited and prior runner `SSL: CERTIFICATE_VERIFY_FAILED` is unresolved; CESTAT is CAPTCHA-gated; GSTAT's prior strict-TLS issuer-chain failure remains untested because no runner was allocated. Web visibility is not runner reachability.
- Historical coverage remains incomplete: original Income-tax Act 1961 text and amendment history; Income-tax Act 2025 as-enacted text/commencement history; central Finance Acts 2009–2014; complete Income-tax Rules 1962/2026 and corrigenda; original GST Acts and CBIC series; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; full LFS payload/signature/identity/final-URL/hash audit.

Evidence: [live-first run report](reports/2026/11/10/20261110T1908Z-live-first-official-release-check.md) · [source-registry addendum](source-registry-addenda/2026-11-10-1908Z-live-first-official-source-check.json).

---

# Current verified coverage checkpoint — 10 November 2026, 20:37 IST

**Coverage remains incomplete.** New-release discovery remains the first workstream; historical backfill remains secondary and ongoing.

- Main at run start: `71df550564cba4523c26bc11c510c46bebea1772`; recursive tree `b3b1396f0693a30a2c4db9146af5f6d2c841aa48` (4,296 entries).
- Queue: 890 unique IDs / 0 duplicates; 340 direct PDF URLs; 58 candidate-URL records (53 candidate-only); 497 records without any direct or candidate PDF URL.
- Manifest: 2,708 records (2,707 downloaded-status, 1 pending identity); 2,697 PDF paths; 1,816,515,074 total declared bytes and 1,811,249,274 PDF-path declared bytes.
- Structured media verification: 33 records / 36,369,157 recorded actual bytes. These are manifest declarations, not a fresh full-payload rehash.
- Current tree crosswalk: 2,718 PDF paths; 2,451 LFS pointer-text blobs (321,223 pointer-text bytes) and 267 ordinary-Git PDF blobs (258,143,183 bytes). The 2,451 pointer texts include 2,430 manifest-tracked pointers, one unmanifested official Finance Act 2025 pointer and 20 sample pointers. All 2,697 manifest PDF paths exist; 21 PDF paths are unmanifested. Manifest-declared LFS payload bytes remain 1,553,106,091; this is not a fresh payload rehash.
- Two DGTR procedural releases dated 10-Nov were re-confirmed and are already in the queue: the Copolymer Polyol questionnaire-response extension (deadline 30-Nov) and the Copper Tubes and Pipes PUC/PCN methodology communication. DGTR policy requires prior permission before reproduction. No raw PDF binary was downloaded; new verified PDFs / actual LFS bytes: **0 / 0**.
- Actions run #915 failed before visible steps (job 129861935687; log 404 `BlobNotFound`). The collector did not execute; no runner-side source tests occurred.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded, structured-media-verified and live-pointer-matched; neither was requeued.
- Sources: DGTR and GST Council web pages responded; CBIC-GST homepage responded; CBIC Tax Information Portal direct open timed out; Income Tax e-Filing latest-news responded (latest dated entries 06-Nov and 03-Nov are already represented; the 27-Oct Seventh Amendment Rules item is a proposal); legacy www.incometaxindia.gov.in notifications route returned 403 and remains on cooldown; eGazette direct open was disabled and prior strict-TLS failure remains; ITAT direct open timed out; court search results were cause lists rather than judgments.
- Highest-value gaps remain: original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 as-enacted text and commencement/version history; Finance Acts 2009–2014; complete Income-tax Rules 1962/2026 and corrigenda; original GST Acts and CBIC notifications/circulars/orders; treaty texts/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and the full PDF/LFS payload/signature/first-page/final-URL/hash audit.

Evidence: [current run report](research/reports/2026/11/10/20261110T1507Z-live-first-official-release-check.md) · [source-registry addendum](source-registry-addenda/2026-11-10-1507Z-dgtr-release-verification.json).

---

# Current verified coverage checkpoint — 10 November 2026, 17:01 IST

**Coverage remains incomplete.** Fresh-release discovery remains first; historical backfill continues as a secondary, ongoing workstream.

- Main at run start: `a2fcf066311d9e715e988eae3d2ee3989f560c08`; tree `e7f5eb5c5c4fd016f96222f2d498f848e501d1a0` (4,293 entries).
- Queue: 888 unique IDs / 0 duplicates; 338 direct PDF URLs; 53 candidate-only PDF URL records; 497 without a direct or candidate PDF URL.
- Manifest: 2,708 records (2,707 downloaded-status, 1 pending identity); 2,697 PDF paths; 1,816,515,074 total declared bytes; 1,811,249,274 PDF-path declared bytes.
- Structured media verification: 33 records / 36,369,157 recorded actual bytes. These are manifest claims, not a fresh full LFS payload rehash.
- New in-scope official releases / queue IDs / substantive tax decision bodies / verified PDFs / actual LFS bytes since 15:45 IST: **0 / 0 / 0 / 0 / 0**. The visible 10-Nov Gazette Finance Ministry item is a Government Securities auction, not a tax-law instrument; the Income Tax portal's 10-Nov help-page updates are operational how-to material.
- Actions run #914 attempt 4 failed before visible steps; log retrieval returned 404 `BlobNotFound`. No collector or runner-side source tests ran. Do not interpret the stale manifest summary as a fresh run.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded, structured-media-verified and live-pointer-matched; neither was requeued.
- **TLS provenance correction:** the 10:36Z Gazette retrieval report has been amended. Its insecure-TLS downloads are not accepted as archive-grade media. The Finance Act 2025 (Act 7 of 2025) and Notification 16/2025-Central Tax are manifest-present with matching LFS pointer OIDs/sizes, but the 8-Nov verification report documents insecure TLS for their eGazette source fetch; they are not archive-grade pending strict-TLS provenance revalidation. The Income-tax Act 2025 (Act 30 of 2025) original Gazette PDF is also manifest-present, but its prior fetch used insecure TLS and the manifest has no structured media_verification record; it is not archive-grade. The Finance Act 2025 manifest-tracked path exists; a duplicate alias pointer is one of the 21 unmanifested pointer paths.
- Web-side pages responded for GST Council, Supreme Court, Delhi High Court and CESTAT; eGazette search index responded but direct media remains unverified; Income Tax notifications route returned 403; CBIC Tax Information Portal and ITAT direct opens timed out. Web access is not runner reachability.

Highest-value gaps remain: original/as-enacted Income-tax Act 1961 and full amendment history; Income-tax Act 2025 as-enacted text and commencement/version history; Finance Acts 2009–2014; complete Income-tax Rules 1962/2026 and corrigenda; original GST Acts and CBIC notifications/circulars/orders; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and full LFS payload/signature/first-page/final-URL/hash audit.

Evidence: [17:01 IST live-first sweep and Actions retry](reports/2026/11/10/20261110T1131Z-live-first-release-and-actions-retry.md) · [source-registry addendum](source-registry-addenda/2026-11-10-1131Z-live-first-official-source-check.json).

---

# Current verified coverage checkpoint — 10 November 2026, 15:45 IST

**Coverage remains incomplete.** Fresh-release discovery remains first; historical backfill continues as a secondary workstream.

- Main at run start: `a4e4858ea21123ae897dbb679acdae3f3230cce3`; tree `f8a05a277825f8b6ebfd1a3a71c0787753df2c0a` (4291 entries).
- Queue: 888 unique IDs / 0 duplicates; 338 direct PDF URLs; 58 candidate-URL records (53 candidate-only); 496 records without either URL type.
- Manifest: 2708 records (2707 downloaded-status, 1 pending identity); 2697 PDF paths; 1,816,515,074 total declared bytes and 1,811,249,274 PDF-path declared bytes.
- Structured media verification: 33 records / 36,369,157 bytes; 2664 PDF-path records lack a structured verified-media record. This is not a full payload rehash.
- Tree crosswalk: 2718 PDF paths; 2430 manifest-tracked LFS pointers with 1,553,106,091 manifest-declared payload bytes; 267 ordinary-Git PDFs / 258,143,183 bytes; 0 manifest PDF paths missing; 21 unmanifested paths (one Finance Act 2025 pointer and 20 sample fixtures).
- New official releases / queue IDs / verified PDFs / actual LFS bytes since 13:05 IST: **0 / 0 / 0 / 0**. No historical candidate or official PDF URL was resolved.
- Actions run #914 attempt 3 failed before visible steps; no runner-side discovery or ingestion occurred. The manifest's last collector summary remains 0 attempts / 0 failures / 0 new files / 0 archived bytes, with 764 permission skips and 15 per-item cooldown skips.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded, structured-media-verified and pointer-matched. Notification 139/2026 is also downloaded and structured-media-verified; Notification 141/2026 is downloaded with its first-page identity flag. The Titanium Dioxide Gazette candidate remains pending identity verification.
- Official web pages responded for Income Tax, CBIC-GST, GST Council, DGTR/SETU, Supreme Court and Bombay High Court search. ITAT direct notice-board open timed out; India Code and MEA were search-index-only (direct open had no readable lines / 403). eGazette and the CBIC Tax Information Portal remain direct-media/source-resolution blockers; CESTAT is CAPTCHA-gated; GSTAT has a prior strict-TLS failure. Web access is not runner reachability.

Highest-value remaining gaps: original as-enacted Income-tax Act 1961 and full amendment history; Income-tax Act 2025 commencement/version history; Finance Acts 2009–2014; complete Income-tax Rules 1962/2026 and corrigenda; original GST Acts and CBIC series; treaty texts/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; full LFS payload/signature/first-page/hash audit.

Evidence: [15:45 IST live-first sweep and Actions retry](reports/2026/11/10/20261110T1015Z-live-first-official-release-and-actions-retry.md).

---

# Current verified coverage checkpoint — 10 November 2026, 11:41 IST

**Coverage remains incomplete.** Fresh-release discovery remains the first workstream; historical backfill is secondary and ongoing.

- Main at run start: `c63ea476cb9863bed6d4f2f984db072ffeefd997`. A fresh recursive tree read was unavailable through the authorized private-repository reader; no current tree count is asserted.
- Queue: 888 unique records / 0 duplicates; 338 direct URLs; 58 candidate-URL records (53 candidate-only); 497 without either URL type; 143 recent-priority records.
- Manifest: 2,708 records (2,707 downloaded-status, 1 pending identity verification), 2,697 PDF paths; 1,816,515,074 total declared bytes and 1,811,249,274 PDF-path declared bytes.
- Structured media verification: 33 records / 36,369,157 bytes; 2,664 manifest PDF-path records lack a structured verified-media record. These are manifest declarations, not a full payload rehash.
- New official releases / queue IDs / verified PDFs / actual LFS bytes: **0 / 0 / 0 / 0**. No historical candidates or verified historical PDF URLs were added.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and structured-media-verified; live LFS pointer OIDs/sizes match their manifest records. Neither was requeued. The Finance Act 2025 pointer remains unmanifested and unverified; do not count it as archived.
- Latest Actions retry (run #912, job 129664875544) failed before visible steps; logs return 404 `BlobNotFound`. Collector attempts and runner-side source tests: 0.
- Web-side official listings responded for Income Tax e-Filing, SETU, GST Council, Supreme Court and ITAT; CBIC direct portal and eGazette direct retrieval timed out. Runner reachability was not tested.
- Highest-value unresolved coverage remains the original Income-tax Act 1961, Income-tax Act 2025 commencement/version history, Finance Acts 2009–2014, complete Income-tax Rules 1962/2026, original GST Acts and CBIC series, treaty texts/protocols, substantive court/tribunal decisions, and the full LFS payload/signature/first-page/hash audit.

Evidence: [11:41 IST live-first release sweep and Actions retry](reports/2026/11/10/20261110T0611Z-live-first-release-actions-retry.md) · [source-registry addendum](source-registry-addenda/2026-11-10-0611Z-live-first-release.json).

---

# Current verified coverage checkpoint — 10 November 2026, 03:16 IST

**Coverage remains incomplete.** Fresh-release discovery remains first; historical backfill continues as a secondary workstream.

- Live main at this audit: `8a9bf56b7a1a0a240e665d6808ecb78117fcb597`; recursive tree `57a0f7024a748e5bdfb4ad205ffe595e75558016` (4,287 entries).
- Queue: 888 unique records, 0 duplicates; 338 direct PDF URLs; 58 candidate-PDF-URL records (53 candidate-only); 497 records with neither URL type. No new official queue IDs were added since the 02:37 IST checkpoint.
- Manifest: 2,708 records (2,707 downloaded-status, 1 pending), 2,697 PDF-path records; 1,816,515,074 total declared bytes and 1,811,249,274 PDF-path declared bytes.
- Structured media verification: 33 records / 36,369,157 bytes; 2,664 manifest PDF-path records lack structured verification. These are manifest claims, not a full payload rehash.
- Fresh tree crosswalk: 2,718 PDF paths; 2,451 LFS pointer-text blobs; 267 ordinary-Git PDF blobs (258,143,183 bytes); 0 manifest PDF paths missing; 21 unmanifested PDF paths. The 21 comprise one Finance Act 2025 pointer and 20 sample/e-tutorial/synthetic PDFs.
- The unmanifested Finance Act 2025 pointer declares OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6` and size 1,280,178 bytes. The official Income Tax Department PDF text view identifies Finance Act 2025, Act No. 7 of 2025, but normal-TLS binary retrieval failed. No manifest record or archive-grade media verification exists; do not count it as archived.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain manifest-downloaded and structured-media-verified; their live LFS pointer OIDs/sizes match. Neither was requeued. Notification 141/2026 is manifest-downloaded and its pointer matches the declared SHA/size, but no structured media-verification record exists.
- No new verified PDF or actual LFS bytes were added. The last manifest summary (21:17:47 UTC) records 0 attempts, 0 new files, 0 bytes and 0 downloader failures; 764 permission skips and 15 item cooldown skips.
- Actions #912 attempt 5 failed before visible steps (job 129463388726; log retrieval 404 `BlobNotFound`). No collector execution or runner-side source tests occurred.
- Web-side current pages responded for Income Tax e-Filing, CBIC-GST, GST Council and the official Finance Act PDF text view. GSTAT direct pages timed out; eGazette binary retrieval failed. Web access is not runner reachability. Prior runner blockers remain: eGazette certificate verification, CBIC Tax Information Portal issuer-chain/502, GSTAT TLS handshake, CESTAT CAPTCHA, and the legacy Income Tax host's HTTP-403 cooldown through 2026-11-10 18:38:49 UTC.
- Highest-value gaps remain: original as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 versions/commencement; Finance Acts 2009–2014; complete Income-tax Rules 1962/2026; original GST Acts and CBIC series; treaty texts/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT judgments; complete LFS payload/signature/first-page/hash audit; and authorized migration of 267 ordinary-Git PDFs.

Evidence: `reports/2026/11/10/20261110T0316IST-live-first-release-tree-and-actions-audit.md`.

---

# Current verified coverage checkpoint — 10 November 2026, 02:37 IST

**Coverage is incomplete.** Fresh-release discovery remains the first workstream and is not gated by historical backfill.

- Live main at run start: `53674b5fe3cb1f0901c00edadf1cf58a50fb536a`.
- Queue: 888 unique candidates, 0 duplicates; 338 direct PDF URLs; 58 candidate-URL records (53 candidate-only); 497 without either URL type; 143 recent-priority records.
- Manifest: 2,708 records (2,707 downloaded-status, 1 pending), 2,697 PDF-path records, 1,816,515,074 total declared bytes and 1,811,249,274 PDF-path declared bytes.
- Structured media verification: 33 records / 36,369,157 bytes; 2,664 PDF-path records lack structured media verification. These are manifest declarations, not a fresh full binary/LFS audit.
- No new official queue IDs, verified PDFs or actual LFS bytes were added in this pass.
- The latest manifest summary (20:27:59 UTC) records 0 attempts, 0 new files, 0 downloaded/archived bytes and 0 failures; it records 764 permission skips and 15 per-item retry-cooldown skips. The separate latest actual attempt batch (18:38–18:39 UTC) recorded 15 failures: 8 eGazette first-page identity mismatches, 6 NAA first-page identity mismatches and 1 NAA non-PDF response. Runner attribution for that batch is not recorded.
- Actions #912's accessible latest job failed before visible steps; job ID 129405404238, empty steps, log retrieval 404 `BlobNotFound`. No collector or runner-side source checks ran in that job.
- Last full tree/LFS crosswalk (16:13:46 UTC; not refreshed): 4,281 entries; 2,718 PDF paths; 2,451 LFS pointer-text files; 1,553,106,091 manifest-declared LFS payload bytes; 267 ordinary-Git PDFs; 21 unmanifested PDF paths.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and structured-media-verified; neither was requeued.

## Highest-value unresolved coverage

1. Original as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 authoritative version and commencement history.
3. Central Finance Acts, Bills and memoranda by year, especially original enacted texts for 2009–2014.
4. Complete Income-tax Rules, 1962 and 2026, amending notifications, corrigenda, forms, instructions, schemas and validation rules.
5. Original CGST, IGST, UTGST and Compensation Acts, post-2017 amendments, CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU treaty texts, protocols and effective-date histories.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions/orders.
8. Full LFS payload, PDF-signature, first-page identity, byte-count and SHA-256 reconciliation; authorized migration of ordinary-Git PDFs.

The India Code Income-tax Act 1961 PDF remains a consolidated text, not the original as-enacted Gazette copy. The previously surfaced “Income-tax Rules, 1962” false lead resolved to Form No. 3CL, not the full Rules. No historical candidate was added in this pass.

Run evidence: reports/2026/11/10/20261110T0237IST-live-first-source-and-actions-audit.md
Source observations: source-registry-addenda/2026-11-10-0237IST-live-first-source.json

---

# Current verified coverage checkpoint — 10 November 2026, 00:41 IST

**Coverage is incomplete.** Fresh-release discovery remains the first workstream and is not gated by historical backfill.

- Live manifest at run start: 2,708 records (2,707 downloaded-status, 1 pending), 2,697 PDF-path records, 1,816,515,074 total declared bytes and 1,811,249,274 PDF-path declared bytes.
- Structured media verification: 33 records / 36,369,157 bytes verified; 2,664 PDF-path records lack structured media verification. These are manifest records, not a full fresh binary audit.
- Queue: 888 unique candidates, 0 duplicates; 338 direct PDF URLs; 58 candidate-URL records (53 candidate-only); 497 without either URL type; 143 recent-priority records.
- No new official queue IDs, verified PDFs or LFS bytes were added in this run.
- The last manifest-recorded collector batch (18:39:34 UTC) attempted 15 items and recorded 15 failures: 8 eGazette first-page identity mismatches, 6 NAA first-page identity mismatches and 1 NAA response that was not a PDF. It recorded 764 permission skips. Runner attribution is not present in the manifest.
- Actions #912 attempt 3 failed before visible steps; no collector or runner-side source checks ran. The separate hourly automation remains enabled.
- Last full tree/LFS crosswalk (16:13:46 UTC; not refreshed in this run): 4,281 tree entries; 2,718 PDF paths; 2,451 LFS pointer-text files; 1,553,106,091 manifest-declared LFS payload bytes; 267 ordinary-Git PDFs. Do not present these as a new tree audit.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and structured-media-verified. Neither was requeued.

## Highest-value unresolved coverage

1. Original as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 authoritative version and commencement history.
3. Central Finance Acts, Bills and memoranda by year, especially original enacted texts for 2009–2014.
4. Complete Income-tax Rules, 1962 and 2026, amending notifications, corrigenda, forms, instructions, schemas and validation rules.
5. Original CGST, IGST, UTGST and Compensation Acts, post-2017 amendments, CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU treaty texts, protocols and effective-date histories.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions/orders.
8. Full LFS payload, PDF-signature, first-page identity, byte-count and SHA-256 reconciliation; migration of ordinary-Git PDFs only through an authorized LFS workflow.

The India Code Income-tax Act 1961 PDF is consolidated with later amendments and is not established as the original as-enacted Gazette text. A search result titled “Income-tax Rules, 1962” resolved to Form No. 3CL, not the full Rules; it was excluded as a false lead. No historical candidate was added in this run.

Run evidence: reports/2026/11/10/20261110T0041IST-live-first-release-actions-retry.md
Source observations: source-registry-addenda/2026-11-10-0041IST-live-first-release.json

---

# Live-first coverage checkpoint — 9 November 2026, 16:13:46 UTC (21:43:46 IST)

- Current main: `f48d5f83216fd10b97dc5d248db69eecce4d0223`; recursive tree 4281 entries.
- Queue: 888 unique records; 338 direct PDF URLs; 58 candidate URL records (53 candidate-only); 497 with neither URL type. No new current or historical queue IDs were added in this pass.
- Manifest: 2708 records, 2707 downloaded-status, 1 pending identity verification; 2697 PDF paths; 1,816,515,074 total declared bytes. These are manifest claims.
- Tree crosswalk: 2718 PDF paths; 2451 LFS pointer-text blobs; 267 ordinary-Git PDF blobs; 0 manifest PDF paths missing; 21 unmanifested PDF paths. Only 33 PDF records have structured `media_verification.status=verified`; the full payload/hash/first-page audit remains incomplete.
- Latest collector summary: 0 attempted entries, 0 new files, 0 downloaded/archived bytes, 0 failures; 764 permission skips. GitHub Actions #912 attempt 2 failed before visible steps and logs return 404 `BlobNotFound`; no runner-side source tests occurred.
- Current-release check: the two 9-Nov DGTR customs/trade-remedy notices are already queued; Income Tax e-Filing latest dated items (141/2026 and 139/2026) are already manifest-downloaded; GST Council 57th-meeting recommendations remain nonbinding until implemented; ITAT pronouncement lists are not substantive decision bodies. No new queue IDs or verified PDFs.
- **Coverage is not complete.** Outstanding subject/year gaps remain original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 versions/commencement; Finance Acts/Bills/memoranda 2009–2014 and full year reconciliation; Income-tax Rules 1962/2026; GST Acts/Rules/CBIC series; treaty/protocol history; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; older NAA/GSTAT catalogue pages; Arjun Flour Mills exact official PDF; and full LFS payload/hash/first-page audit.

Detailed evidence: [16:13 UTC live-first discovery, Actions retry and archive audit](research/reports/2026/11/09/20261109T161346Z-live-first-discovery-actions-retry-and-archive-audit.md).

---

# Live-first release and archive checkpoint — 9 November 2026, 15:21:10 UTC (20:51:10 IST)

- **Fresh-release discovery:** 0 new unrepresented official tax-law releases and 0 new queue IDs. Two 9-Nov DGTR entries were rechecked and found already queued; they remain permission-gated.
- **Media:** 0 new verified PDFs; 0 actual LFS payload bytes added. Actions #910/#911 exposed zero steps and log retrieval returned 404 `BlobNotFound`; the collector did not run.
- **Live main at run start:** `6094cbf0066044e2bd9a6c36f9c14840dae227e5`; root tree `733eb39dd9097e2e2561de171ce03d6d98a26b98`; 4,279 entries, not truncated.
- **Queue:** 888 unique records, 0 duplicates; 338 direct PDF URLs; 58 candidate URLs (53 candidate-only); 497 with neither; 143 recent-release-priority records.
- **Manifest:** 2,708 records; 2,707 downloaded-status; 1 pending identity verification; 2,697 PDF paths; 1,816,515,074 total declared bytes (1,811,249,274 declared PDF-path bytes).
- **Tree/LFS:** 2,718 PDF paths; 2,451 pointer-text files (321,223 pointer bytes); 267 ordinary-Git PDFs (258,143,183 bytes); 0 manifest PDF paths missing; 21 unindexed paths (1 official Finance Act 2025 pointer and 20 sample/e-tutorial/synthetic PDFs). Full payload/hash/first-page audit remains incomplete.
- **Protected records:** Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded with matching pointer OID/size; neither was requeued. Payloads were not freshly redownloaded/rehashed.
- **Source/runner distinction:** Income Tax e-Filing, CBIC-GST, GST Council, DGTR and ITAT listings responded in web research. No runner-side host tests occurred. Prior eGazette TLS, CBIC Tax Information Portal, GSTAT TLS, CESTAT CAPTCHA and Income Tax HTTP-403 cooldown blockers remain.
- **Coverage status:** incomplete. The catalogue sweep by subject/year is not reconciled. Highest-value gaps remain original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 versions/commencement; Finance Acts/Bills/memoranda 2009–2014; Income-tax Rules 1962/2026; GST Acts/Rules/CBIC instruments; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and the full LFS audit.
- **Evidence:** [15:21 UTC live-first source and Actions audit](reports/2026/11/09/20261109T1521Z-live-first-source-sweep-actions-runner-audit.md).

---

# Live-first release and archive checkpoint — 9 November 2026, 11:50:44 UTC (17:20:44 IST)

- **Fresh-release discovery:** 0 additional verified queue IDs since the 11:04 UTC checkpoint; 0 new dated binding instruments, substantive judgment/order bodies, or dated guidance candidates. Two 9-Nov DGTR items remain queued and permission-gated.
- **Media delta:** 0 new verified PDFs; 0 actual LFS bytes added. No collector attempt occurred because Actions exposed no steps.
- **Live state:** main `7b9dd0edba609c81b9b1c201c8784575b3090389`; tree `7e88963ef35a81c097d8394a8daa4594e4b76092`; 4,274 entries. Queue 888 unique/0 duplicate; 338 direct URLs; 58 candidate URLs (53 candidate-only); 497 with neither. Manifest 2,708 records (2,707 downloaded-status, 1 pending), 2,697 PDF-path records, 1,816,515,074 declared bytes.
- **Tree crosswalk:** 2,718 PDF paths; 0 manifest paths missing; 1 unindexed official Finance Act 2025 PDF path and 20 unindexed sample PDFs. 2,451 pointer-sized LFS files (321,223 pointer-text bytes) and 267 ordinary-Git PDFs (258,143,183 bytes). Full LFS payload/hash/first-page audit remains incomplete.
- **Actions #910:** first attempt and accepted retry (attempt 2) both failed before visible steps; logs return 404 `BlobNotFound`. No runner-side source tests or collector execution.
- **Current source observations:** official e-Filing latest dated updates are 6-Nov/3-Nov (141/2026 and 139/2026, already archived); CBIC portal index latest visible date is 28-Oct (candidates already queued); CBIC 03/2026-HSNS PDF is already represented in the manifest; GST Council 57th-meeting material remains nonbinding until implemented; ITAT 6-Nov listings are not substantive decision bodies.
- **Coverage status:** incomplete. Highest-value gaps remain original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 versions/commencement; Finance Acts/Bills/memoranda 2009–2014; Income-tax Rules 1962/2026; GST Acts and CBIC instruments; treaties; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; Finance Act 2025 unmanifested path; full LFS audit.
- Full evidence: [11:50 UTC live audit](reports/2026/11/09/20261109T115044Z-live-first-release-and-actions-retry-audit.md).

---

- **New official tax-law releases since 09:38:52 UTC:** 0 binding tax instruments; 0 substantive tax-judgment/order bodies; 0 dated guidance candidates; 0 new queue IDs. Two 9-Nov DGTR trade-remedy candidates were already queued at the previous checkpoint; both are permission-gated and not duty-imposition notifications.
- **Media delta:** 0 new verified PDFs; 0 actual LFS bytes uploaded. The manifest summary records 0 attempts, 0 new files, 0 bytes and 0 failures; Actions did not reach visible steps.
- **Queue:** 888 records, 888 unique IDs, 0 duplicates; 338 direct PDF URLs; 58 candidate URLs (53 candidate-only); 497 with no PDF URL; 550 without a direct PDF URL.
- **Manifest:** 2,708 records; 2,707 downloaded-status; 1 pending identity verification; 2,697 PDF records; 1,816,515,074 total declared bytes; 1,811,249,274 declared PDF bytes. These are manifest claims.
- **Tree/LFS:** no fresh recursive tree read was exposed by the private-repository connector. Last recorded crosswalk: 2,451 LFS pointers, 2,430 manifest-matched pointers declaring 1,553,106,091 payload bytes, 267 ordinary-Git PDFs (258,143,183 declared bytes), and 21 unmanifested pointer paths. Full LFS payload/hash/first-page audit remains incomplete.
- **Actions:** inspectable scheduled #903 and manual #908 jobs failed before visible steps; logs returned 404 `BlobNotFound`. No runner-side source checks or collector execution occurred.
- **Historical source blocker:** DOR-hosted Income-tax Act 2011 PDF is a Taxmann special edition, amended by Finance Act 2011, and reproduction is prohibited without written publisher permission. It is not an as-enacted source; DOR terms also exclude third-party copyrighted material from the site's permission grant. Do not archive without permission.
- **Source observations:** Income Tax e-Filing, CBIC-GST, GST Council, SCI, ITAT, Bombay High Court, DGTR, India Code and DOR responded in web research. eGazette prior runner TLS certificate failure, GSTAT strict-TLS handshake failures, CBIC Tax Information Portal 502/timeouts, CESTAT CAPTCHA gate and legacy Income Tax 403 cooldown remain blockers. Web-side access is not runner reachability.
- **Protected media:** Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and were not requeued. No fresh payload re-verification occurred.
- **Historical coverage remains incomplete.** See [the detailed 10:08 UTC run report](reports/2026/11/09/20261109T1008Z-live-first-release-and-historical-source-audit.md) and [source-registry addendum](source-registry-addenda/2026-11-09-1008Z.md).

---

# Live-first release and archive checkpoint — 9 November 2026, 05:21 UTC (10:51 IST)

- **New official releases:** 0 newly confirmed, previously unrepresented binding tax instruments; 0 new substantive tax-judgment/order bodies; 0 new dated guidance candidates; 0 new queue IDs.
- **Existing-source resolution:** 1 already-queued Gazette candidate enriched with an official Income Tax Department alternate PDF reference for Notification 141/2026. The alternate PDF is already archived and its manifest/LFS pointer match; the eGazette Gazette-ID-to-instrument mapping remains probable, not primary-confirmed. No duplicate media was created.
- **Media delta:** 0 new verified PDFs; 0 actual LFS bytes uploaded. The collector did not execute because the latest Actions jobs failed before visible steps.
- **Live queue:** 886 records, 886 unique IDs, 0 duplicates; 336 direct PDF URLs, 58 candidate URLs (53 candidate-only), 497 with neither.
- **Live manifest:** 2,708 records; 2,707 downloaded-status; 1 pending identity verification; 2,697 PDF-path records; 1,816,515,074 total declared bytes; 1,811,249,274 declared PDF bytes. These are manifest claims, not a fresh complete media audit.
- **Live PDF/LFS tree:** 2,718 PDF paths; 2,451 pointer-sized LFS blobs (321,223 pointer-text bytes); 2,430 manifest-matched pointers declaring 1,553,106,091 payload bytes; 21 unmanifested pointers (1 official Finance Act 2025 pointer and 20 sample/e-tutorial/synthetic files); 267 ordinary-Git PDFs totalling 258,143,183 bytes. Full LFS payload/hash/first-page audit remains incomplete.
- **Protected records:** Notification 121/2026 (421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f) and DGIT(Systems) Notification 3 of 2026 (929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15) remain downloaded with matching LFS pointer OIDs/sizes; neither was requeued.
- **Actions:** latest visible scheduled run #903 and manual run #906 failed before visible steps; run #906 job-log retrieval returned 404 BlobNotFound. The minimal runner test also failed with zero steps. No runner-side host checks or collector execution occurred. The workflow YAML still declares hourly cron, but no scheduled event newer than #903 is visible in the current Actions run list.
- **Source checks:** Income Tax e-Filing, CBIC-GST homepage, GST Council archive, Supreme Court, DGTR/SETU and ITAT listing pages responded in web research. eGazette direct retrieval timed out and has prior runner TLS certificate failure; CBIC Tax Information Portal timed out/returned 502; India Code direct open timed out; CESTAT is CAPTCHA-gated; the existing legacy Income Tax host 403 cooldown remains active until 17:51:15Z. Web access is not runner reachability.
- **Historical coverage:** no new historical candidate IDs were added. Highest-value gaps remain original Income-tax Act 1961/amendment history, Finance Acts 2009–2014, Income-tax Rules 1962/2026, GST/CBIC instruments, treaties and substantive court/tribunal decisions; the official Finance Act 2025 LFS pointer remains unmanifested and unverified.

Detailed evidence: [20261109T0521Z live-first release and archive audit](reports/2026/11/09/20261109T0521Z-live-first-release-and-archive-audit.md).

---

# Live-first release and archive checkpoint — 9 November 2026, 04:12 UTC (09:42 IST)

- **New official releases:** 0 newly confirmed, previously unrepresented binding tax instruments; 0 new substantive tax-judgment/order bodies; 0 new dated guidance candidates; 0 new queue IDs.
- **Media delta:** 0 new verified PDFs; 0 actual LFS bytes uploaded. No binary transfer occurred in this orchestration pass.
- **Live state at check start:** main `5c123c2772550856d4e4afa1d69ed1d13d118dd0`; queue 886/886 unique IDs (0 duplicates); manifest 2,708 records (2,707 downloaded, 1 pending identity), 2,697 PDF records and 1,816,515,074 total declared bytes. Queue/manifest blob SHAs and the full media crosswalk are recorded in the run report.
- **Actions:** scheduled run #903 and manual run #904 failed before visible steps. Run #904 job-log retrieval returned 404 `BlobNotFound`. The manifest’s 03:35Z zero-attempt summary is a metadata refresh, not a successful collector execution.
- **Protected media:** Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded; current LFS pointer OIDs/sizes match their manifest SHA-256/byte-count fields. Neither was requeued.
- **Source check:** Income Tax e-Filing, CBIC-GST homepage, GST Council, SETU/DGTR, Supreme Court, ITAT index, CESTAT homepage/search and India Budget archive responded in web research. eGazette, GSTAT, CBIC Tax Information Portal and selected High Court pages timed out or were inaccessible; CESTAT order search is CAPTCHA-gated. No runner-side reachability check occurred.
- **Historical work:** no new historical candidate was added. The official India Budget archive confirms the existing Finance Bill 2010 direct-tax component lead; it remains a Bill component with reuse terms pending, not an enacted Act or archived PDF. Coverage remains incomplete.
- Detailed evidence: [research/reports/2026/11/09/20261109T0412Z-live-first-release-and-archive-audit.md](research/reports/2026/11/09/20261109T0412Z-live-first-release-and-archive-audit.md).

---

# Live coverage delta — 9 November 2026, 02:19 UTC

- New-release discovery since the 01:30:34Z live queue refresh: 0 new binding tax instruments, 0 new substantive tax-judgment bodies, 0 new guidance candidates and 0 queue IDs.
- Queue: 886 records, 886 unique IDs, 0 duplicates; 336 direct PDF URLs, 58 candidate URLs, 497 with neither, 550 without a direct PDF URL.
- Manifest: 2708 records; 2707 downloaded-status; 1 pending identity verification; 2697 PDF records; 1,816,515,074 total declared bytes.
- Tree: 2718 PDF paths; 2451 LFS pointer blobs (321,223 pointer-text bytes); 2430 manifest-matched pointer paths with 1,553,106,091 declared payload bytes; 21 unmanifested pointer paths; 267 ordinary-Git PDFs totalling 258,143,183 bytes. Payload bytes are not freshly materialized or hash-audited.
- New verified PDFs / actual LFS bytes uploaded: 0 / 0. Latest scheduled Actions run #897 and manual run #901 attempt 2 failed before visible steps; no runner-side source probes or collector execution occurred.
- Source observations and exact blockers are recorded in [20261109T021930Z-live-first-release-and-runner-status.md](research/reports/2026/11/09/20261109T021930Z-live-first-release-and-runner-status.md). Historical coverage remains incomplete.

---
# Post-run reconciliation — 9 November 2026, 00:19 UTC (05:49 IST)

- The separate autopilot refresh commit `5f8da80a8a13468c4747088ffceb5e95bc26c94d` updated only `research/download-queue.json`, `research/download-manifest.json` and evaluation-history files. Queue timestamp is 00:15:33Z; manifest timestamp is 00:16:01Z. It added no queue IDs, manifest records, PDF paths or LFS payload.
- Queue discovery summary: 50 pages checked; 0 new candidates; 2 existing metadata candidates enriched; 4 index failures (GSTAT SSL handshake failures); 1 manual source-cooldown skip. Income Tax headless API remained skipped until 17:51:15Z under the existing 24-hour cooldown.
- Manifest summary at 00:16:01Z: 886 queued; 0 attempts; 886 remaining; 0 new files; 0 bytes downloaded/archived; 0 failures; 762 permission skips; 15 per-item retry-cooldown skips. This is a queue/manifest refresh, not successful media ingestion.
- Queue still has 886 live document objects and modern counters showing 886 unique IDs, but legacy `queue_integrity`, `records` and `unique_ids` aliases remain 874. The fix is now committed in `scripts/queue_io.py` and `tests/test_queue_io.py` (commit `1761d4a4d2bdd52b9ee1c47817b1effa8189a68a`). Four isolated regression tests passed locally using the same logic. Push Actions run #899 and validation run #166 both failed before visible steps; CI did not execute, so the live queue-data repair remains pending.
- The source registry was reconciled in commit `c45fdbe2811603a205b563136abe9012df8f5ac7`. Current main at this checkpoint is `c45fdbe2811603a205b563136abe9012df8f5ac7`.
- No new verified PDFs or actual LFS bytes were added. PDF/LFS tree counts remain 2,718 PDF paths, 2,451 pointer-sized LFS blobs (321,223 pointer-text bytes), and 267 ordinary-Git PDFs (258,143,183 bytes). The 1,553,106,091-byte LFS payload total remains a prior declaration, not a fresh full payload download.
- Next operational priority: obtain a successful scheduled runner allocation, execute the new queue-integrity regression suite and discovery-first workflow, repair the queue aliases through the corrected writer, then inspect post-run queue/manifest/LFS state. Do not bypass TLS or source permission gates.

---

# Live coverage delta — 9 November 2026, 00:04 UTC

This is a delta over the detailed 8-Nov coverage audit below, not a new full catalogue or LFS-payload audit.

- Live release discovery: 0 newly published, previously unrepresented binding tax instruments; 0 new substantive tax judgment bodies; 0 eligible new queue IDs; 0 new verified PDFs; 0 actual LFS bytes added.
- Live queue: 886 document objects; 336 direct PDF URLs, 58 candidate URLs and 550 with no PDF URL. Current top-level/latest counters show 886 unique IDs and no duplicates. Legacy `queue_integrity` / `records` / `unique_ids` aliases still show 874; `scripts/queue_io.py` requires a code/test repair to synchronize every legacy alias.
- Live manifest: 2,708 records; 2,707 downloaded-status; 1 pending identity verification; 2,697 PDF records; 1,816,515,074 declared bytes. Embedded collector summary at 23:21:09Z predates this check and records 0 attempts, 0 new files and 0 bytes; it is not current-run proof.
- Live tree: 2,718 PDF paths; 2,451 LFS-pointer-sized blobs with 321,223 bytes of pointer text; 267 ordinary-Git PDF blobs totalling 258,143,183 bytes. Prior crosswalk declaration of 1,553,106,091 LFS payload bytes is not a fresh materialized-payload verification. No PDF paths changed in the single main commit between the prior 9a49... head and the 8-Nov e6a800... head.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and retain existing %PDF-, parsed first-page, actual byte-count, SHA-256 and LFS-pointer matches; neither was requeued.
- Fresh source check: SETU/DGTR listing reports a 9-Nov 04:01 AM update; the 7/8-Nov procedural items are already queued. AD/OI/063/2026 displays 12-Nov as its publication date and is held as future-dated, not treated as published on 9-Nov. Income Tax, CBIC-GST, GST Council, Supreme Court and ITAT visible releases remain represented; CBIC Tax Information Portal direct open returned 502; eGazette direct access timed out; CESTAT remains CAPTCHA-gated; GSTAT direct page timed out.
- Actions run #898 attempt 2 failed before visible steps (0 steps; log retrieval 404 BlobNotFound). No runner-side source probe or collector execution was established.
- Historical coverage remains incomplete. The highest-value gaps remain the original Income-tax Act 1961/amendment history; Income-tax Act 2025 version history; Finance Acts 2009–14; Income-tax Rules 1962/2026; GST Acts/Rules/CBIC instrument series; treaty versions; substantive court/tribunal decisions; older NAA/GSTAT catalogues; Arjun Flour Mills PDF; full LFS payload/hash audit; and the 267 ordinary-Git PDFs.

Detailed run evidence: [9-Nov 00:04 UTC live-first release check](reports/2026/11/09/20261109T0004Z-hourly-live-first-release-check.md).

---

# Live coverage snapshot — 2026-11-08 18:04:11 UTC

- Live main before documentation refresh: `e48e006b082bc7bf68d2fa53fc4f4cbe8d7ede4b`.
- Manifest: 2,708 records; 2,707 downloaded; 1 pending identity verification; 2,697 PDF records; 1,816,515,074 total declared bytes.
- Queue: 886 unique IDs, no duplicates; 336 direct PDF URL records, 58 candidate PDF URL records, 497 records without any PDF URL.
- Tree/media crosswalk: 2,718 PDF-named paths; 2,451 LFS pointer blobs with 1,553,106,091 manifest-declared payload bytes and 321,223 bytes of pointer text; 267 ordinary-Git PDF blobs totaling 258,143,183 bytes; zero manifest PDF paths missing from the tree.
- Only 33 PDF records (36,369,157 bytes) have modern structured media-verification records. The full LFS payload/hash audit is not complete. Do not equate pointer size, manifest declaration or a successful workflow conclusion with a verified PDF binary.
- Last collector summary (17:53:05Z): 15 attempts, 15 failures, 0 new files, 0 bytes downloaded/archived, 762 permission skips; 14 identity mismatches and 1 non-PDF response. No Actions runner execution was visible in the latest failed jobs.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain out of queue; current LFS pointer SHA/size values match their already verified manifest records.
- The collector now rejects scanned PDFs with no readable first-page text after OCR instead of accepting catalogue metadata alone; regression test added, execution pending.

## Outstanding subject/year coverage gaps

1. Original as-enacted Income-tax Act, 1961 and full amendment/commencement history; current consolidated copies are not substitutes.
2. Income-tax Act, 2025 version and amendment history.
3. Original enacted Finance Acts 2009–2014 and year-wise reconciliation of Finance Acts, Bills and memoranda; 2015–2026 coverage still needs catalogue reconciliation.
4. Income-tax Rules 1962/2026, amendments, commencement/effective dates and corrigenda.
5. CGST/IGST/UTGST/Compensation Acts, original texts, post-2017 amendments, Rules and complete CBIC circular/notification/order series.
6. Treaty/DTAA/TIEA/MoU protocol texts, notified versions and effective-date history.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions and orders; NAA/GSTAT older catalogue pages, Arjun Flour Mills PDF and identity-pending Gazette PDFs remain unresolved.
8. Audit/migrate the 267 ordinary-Git PDF blobs through an authorized Git LFS process; do not use the Contents API for LFS media.

Detailed run evidence: [research/reports/2026/11/08/180411Z-live-release-backfill-and-identity-audit.md](research/reports/2026/11/08/180411Z-live-release-backfill-and-identity-audit.md)

---

## 8 November 2026, 17:12 UTC — live-first release and strict-media reconciliation

- New previously unrepresented binding tax instruments: **0**. New substantive tax-judgment bodies: **0**. New queue IDs: **0**. New verified PDFs: **0**. Actual LFS bytes added: **0**.
- Live queue: **886 records / 886 unique IDs / 0 duplicates**; 336 direct PDF URLs, 58 candidate PDF URLs (5 with both), 497 with neither. Queue blob SHA: `46156f9a7b048bccddd781a33f0b2050d1ea6a68`.
- Live manifest: **2,708 records** (2,707 downloaded-status, 1 pending identity), **2,697 PDF records**, 1,816,515,074 total declared bytes and 1,811,249,274 declared PDF bytes. Manifest blob SHA: `04241c656da2ab69d4d452c85353c1485b8e673b`; its 10:28 UTC summary is stale against the live 15:13 UTC queue.
- Full tree: 2,718 PDF paths; 2,431 under `documents/official/`; 2,430 official PDF paths in the manifest. The single unindexed official path is an alternate Finance Act 2025 filename whose LFS pointer OID/size exactly match the manifest's Finance Act 2025 record. Twenty other extra PDF paths are sample files.
- PDF media cohort: 2,451 LFS pointer blobs, with 1,553,106,091 manifest-declared payload bytes; 267 ordinary-Git PDF binaries totalling 258,143,183 bytes. Only **33** records have modern structured `media_verification.status=verified` (36,369,157 actual bytes). **2,664** PDF records lack modern structured verification. Full LFS payload/hash reconciliation remains incomplete.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain verified in the live manifest with `%PDF-` signature, first-page identity, byte count, SHA-256 and matching current LFS pointer OID/size. Neither is queued; do not requeue.
- Notification 141/2026's official PDF text identifies S.O. 6016(E), dated 04-Nov-2026, effective 01-Apr-2026. Its existing manifest record and LFS pointer match, but it is not part of the 33-record modern structured-verification cohort.
- Supreme Court Arjun Flour Mills (C.A. 8763/1994; 04-Nov-2026; 2026 INSC 1192 per secondary discovery) is already queued. The official viewer currently returns a generic Loading shell with an unrelated page title; no official PDF binary was verified. Keep pending.
- The scheduled ingestion workflow's latest inspected run #879 and manual run #887 failed before steps; no collector attempts, downloads or LFS bytes resulted. The workflow YAML still declares hourly cron `21 * * * *` UTC. No workflow or automation was disabled.
- Coverage remains incomplete: original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 version history; Finance Acts/Bills/memoranda; Income-tax Rules 1962/2026; GST Acts/Rules/CBIC instruments; treaty/protocol history; substantive SC/HC/ITAT/CESTAT/GSTAT corpus; Titanium Dioxide Gazette 277401 identity; NAA/GSTAT page 14; and the complete media/LFS audit.

Detailed run evidence: [17:12 UTC live-first release and media-integrity audit](reports/2026/11/08/1712Z-live-first-release-and-media-audit.md).

---

## 8 November 2026, 15:13 UTC — live-first coverage checkpoint

- Queue: 886 records, 886 unique IDs, no duplicates. One new DGTR/SETU procedural extension candidate (AD/OI/053/2026, 07-Nov-2026) is metadata-only and is not counted as an archived tax instrument.
- Manifest: 2708 records; 2697 PDF records; 1,816,515,074 declared bytes. No new PDF binaries or LFS bytes were added in this check.
- The official India Code result for Income-tax Act 1961 confirms Act 43 of 1961 and the 13-Sep-1961 date, but the available text includes amendment footnotes; original-as-enacted identity remains unresolved.
- Historical subject/year coverage remains incomplete. Highest-value gaps remain the original Income-tax Act 1961 and amendment history; Income-tax Act 2025 versions; Finance Acts/Bills/memoranda; Income-tax Rules 1962/2026; GST Acts/Rules/CBIC instruments; treaty protocols; substantive court/tribunal decisions; NAA/GSTAT historical catalogues; and complete LFS payload/hash reconciliation.


---

# Coverage checkpoint — 8 November 2026, 14:56 UTC

- **Live-release sweep first:** 0 new binding tax instruments, 0 new substantive tax-judgment bodies and 0 new queue IDs confirmed after the 14:40Z check. Notification 141/2026 (06-Nov) is already downloaded; Notification 139/2026 (03-Nov) is represented; the 27-Oct Seventh Amendment Rules item remains a proposal. CBIC-GST's visible HSNS items are represented; GST Council 57th-meeting recommendations/FAQs dated 08-Oct remain nonbinding until implemented. Four 08-Nov DGTR/SETU procedural letters are already queued and permission-gated.
- **Queue:** 885 unique records, 0 duplicate IDs; 336 direct PDF URLs, 58 candidate PDF URLs (53 candidate-only), 496 without either. No queue IDs added/removed in this check.
- **Manifest:** 2,708 records (2,707 downloaded-status, 1 pending identity), 2,697 PDF records, 1,816,515,074 total declared bytes and 1,811,249,274 PDF-record declared bytes. The manifest's last collector summary is 05:25:05Z; it is not a current-run result.
- **Archive delta:** 0 new verified PDFs and 0 actual LFS bytes uploaded. Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and absent from the queue; their live pointer OIDs/sizes still match the manifest.
- **Actions:** runs #883 and #884 failed before steps with 0 visible steps and log retrieval 404 `BlobNotFound`; one rerun of #884 also failed before steps. No collector execution or runner-side host probes occurred.
- **Source access:** Income Tax e-Filing, CBIC-GST, GST Council, SCI and DGTR/SETU listings responded in web research. CBIC Tax Information Portal and direct eGazette retrieval timed out; ITAT direct notice-board timed out; CESTAT is CAPTCHA-gated; GSTAT has a prior strict-TLS issuer-chain failure; NAA/GSTAT page 14 remains inaccessible. These are not fresh runner tests.
- **Highest-value unresolved coverage:** original-as-enacted Income-tax Act 1961 and complete amendment/commencement history; year-wise Finance Acts/Bills/memoranda; Income-tax Rules 1962/2026 and corrigenda; post-2017 GST Acts/Rules/CBIC instruments; treaty/DTAA/TIEA/protocol history; substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies; NAA/GSTAT page 14 and earlier catalogues; official Arjun Flour Mills PDF; Titanium Dioxide Gazette 277401 identity; and full payload rehash of 267 legacy ordinary-Git PDF blobs. Coverage is not complete.
- The authoritative workflow YAML still declares `21 * * * *` UTC. No schedule was paused or cancelled.

Report: [live-first collector checkpoint](LATEST.md) · [backfill plan checkpoint](backfill-plan.md).

---

# Actions runner and live-source status supplement — 8 November 2026, 14:40:29 UTC

- Current live-first source sweep: **0 new binding tax instruments and 0 new substantive tax-judgment bodies**. The latest official Income Tax dated item remains Notification 141/2026 (06-Nov), already downloaded; Notification 139/2026 (03-Nov) is already represented; the 27-Oct Seventh Amendment Rules item remains a proposal. CBIC-GST's visible HSNS notices are already represented; GST Council's latest substantive material remains the 57th Meeting recommendations/FAQs dated 08-Oct (nonbinding until implemented); DGTR's 06-Nov findings/procedural notices are already queued and reproduction-permission gated.
- The Supreme Court's latest 08-Nov uploads surfaced additional 06-Nov orders on school education and air pollution, neither tax-related. Arjun Flour Mills (2026 INSC 1192; 04-Nov) remains queued, but the official viewer returns an HTML loading shell and no official PDF binary was resolved.
- Queue counters were stale: the live documents array has **885 unique records**, not 874. Metadata now records 336 direct PDF URLs, 58 candidate PDF URLs (53 candidate-only), 496 without either, and 0 duplicate IDs. The queue repair added/removed no candidate.
- Manifest remains 2,708 records (2,707 downloaded-status, 1 pending identity), 2,697 PDF records, 1,816,515,074 total declared bytes and 1,811,249,274 PDF-record declared bytes. Its last collector summary remains 05:25:05Z; it was not relabelled as a current ingestion result.
- Existing protected records verified from live manifest/pointers: Notification 121/2026 (421,278 bytes), DGIT(Systems) Notification 3 of 2026 (929,515 bytes), and Notification 141/2026 (323,675 bytes). No new PDF binaries or LFS bytes were added.
- Actions [#882](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42486944353), attempt 2: runner ID 0, 0 steps, 404 `BlobNotFound`; collector did not execute. The scheduled workflow's enabled-state flag is not exposed by the read endpoint; its YAML still declares hourly cron.
- Web-side hosts that responded: Income Tax e-Filing, CBIC-GST, GST Council, DGTR and Supreme Court. Tax Information Portal timed out; eGazette direct open timed out with prior runner TLS certificate failure; ITAT direct page timed out; CESTAT is CAPTCHA-gated; NAA page 14 inaccessible; GSTAT has a prior strict-TLS chain failure. No runner probes occurred.
- Coverage remains incomplete: original Income-tax Acts and amendments; year-wise Finance Acts/Bills/memoranda; Income-tax Rules 1962/2026; GST Acts/Rules/CBIC instruments; treaties; substantive court/tribunal decisions; NAA/GSTAT page 14; Titanium Dioxide Gazette 277401 identity; 267 legacy ordinary-Git PDF blobs and full LFS payload audit.
- [Detailed report](reports/2026/11/08/20261108T143036Z-live-first-release-sweep-actions-882-attempt2.md) · [machine-readable source observations](source-registry-addenda/2026-11-08-143036Z-hourly-official-source-check-actions-882-attempt2.json).

---

# Actions runner status supplement — 8 November 2026, 10:37:42 UTC

Two later manual-dispatch ingestion runs, #874 and #875, failed before steps. Both jobs returned empty step lists and log retrieval returned 404 `BlobNotFound`. Run #873 attempt 2 had the same pre-step failure. The collector executed in none of these attempts; collector attempts/failures for this supplement are 0/0, and no runner-side host tests occurred.

Latest observed scheduled event remains #868 at 06:12:58Z. Workflow YAML declares `21 * * * *` UTC; enabled-state flag is not exposed. The separate hourly automation remains active.

Live queue and manifest remain unchanged: 885 unique queue records; 2,708 manifest records (2,707 downloaded-status, 1 pending identity), 2,697 PDF records, 1,816,515,074 declared bytes. New verified PDFs and actual LFS bytes since 10:31Z: 0 / 0.

[Actions status report](reports/2026/11/08/20261108T103742Z-actions-rerun-status-supplement.md) · [machine-readable observation](source-registry-addenda/2026-11-08-103742Z-actions-rerun-status.json).

---

# NeuroTrom coverage snapshot — 8 November 2026, 10:31:47 UTC

## Live state and delta

- Main SHA at start of this checkpoint: `b38702de1df9726d73c221cf4b74d80fd90684c7`; recursive tree: 4,245 entries, not truncated.
- Queue: **885 unique records**, 0 duplicate IDs. The 11-record increase from the prior 874-record queue is historical DGTR procedural material, not newly enacted tax law. All 11 new records require prior permission before reproduction. Current URL coverage: 336 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 496 with neither.
- Queue blob SHA: `3e7829e1dcdb8e42a3471d53833ec96b58b3173c`. The queue's `updated_at_utc` remains 09:32:58.494Z despite the 10:04:03Z content commit; treat that timestamp as stale.
- Manifest: **2,708 records**; 2,707 downloaded-status; 1 pending identity verification; **2,697 PDF records**; **1,816,515,074 total declared bytes** (1,811,249,274 declared PDF bytes). Manifest SHA: `68234aa4eaa1efd5788f6c3ee53cd10062244682`; its last collector summary is still 05:25:05Z.
- Manifest/tree crosswalk: all 2,697 manifest PDF paths are present; 0 missing. 2,430 manifest PDF paths are pointer-sized LFS files; 267 are ordinary Git PDF blobs in legacy archive paths. This is a path/blob-size audit, not a complete LFS payload rehash.
- **Finance Act 2025 correction:** the extra path `documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf` is now a 132-byte LFS pointer alias with the same Git blob SHA as the canonical manifest path. Both pointers identify LFS OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`, size 1,280,178 bytes. The canonical manifest record already contains verified `%PDF-`, first-page identity, actual byte count and SHA-256 (verified 2026-11-01). This is a duplicate path alias, not a separate raw Git PDF or a new unverified media item.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 LFS pointer OIDs/sizes still match their manifest records; neither was requeued.
- New verified PDFs: **0**; actual LFS bytes uploaded: **0**.

## Current-release sweep

Window: 09:32:58–10:31:47 UTC. No new binding tax instrument or substantive tax-judgment body was verified as published in this window. Income Tax Latest News still shows 141/2026 and 139/2026 (both represented) and a 27-Oct proposal (not enacted). CBIC's latest surfaced GST rate notifications remain dated 28-Oct and are already queued. GST Council 57th-meeting recommendations/FAQs remain nonbinding until implemented.

The Supreme Court's official latest-judgments listing includes *Arjun Flour Mills v. State of Odisha Finance Department Secretary*, C.A. 8763/1994, dated 04-Nov-2026. It is already queued as `sc-judgment-diary-71852-1994-2026-11-04`; the official viewer has not exposed a direct PDF binary, so the case remains pending official-text verification and legal classification. Three Supreme Court orders uploaded on 08-Nov are non-tax.

## Source and runner status

Web-side observations only: Income Tax e-Filing, GST Council and Supreme Court listings responded; CBIC search/index content responded but its direct page timed out; eGazette direct open timed out and the prior runner TLS certificate-verification failure remains; ITAT direct page timed out; CESTAT is CAPTCHA-gated; GSTAT has a prior strict-TLS chain failure; India Code historical circular texts remain text-only pending raw binary and terms review. No source host was tested from the Actions runner in this checkpoint.

Ingestion run [#873](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42467808545), attempt 2, failed before steps (0 steps; log retrieval 404 `BlobNotFound`). Collector attempts/failures in this checkpoint: 0/0. The last recorded collector summary (05:25:05Z) had 7 attempts and 7 failures, 0 new files, 0 bytes, 725 permission skips and 8 eGazette cooldown skips. Workflow YAML declares `21 * * * *` UTC; latest observed scheduled event remains #868 at 06:12:58Z. Workflow enabled-state flag is not exposed.

## Highest-value unresolved coverage

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 versions and commencement history; Income-tax Rules 1962/2026 and all amending notifications/corrigenda.
3. Finance Acts, Bills and memoranda by year, preserving bill/enacted/explanatory status.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; Rules and CBIC notifications/circulars/orders.
5. Treaties, DTAA/TIEA and protocols.
6. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders, including the official PDF for the already-queued Arjun Flour Mills judgment.
7. NAA/GSTAT page 14 and earlier catalogue years; item-level rights review for NAA media.
8. The pending Titanium Dioxide Gazette identity record.
9. Full LFS payload verification and the 267 legacy ordinary-Git PDF blobs' signature/hash/first-page audit.

Coverage remains incomplete. See [the 10:31Z run report](reports/2026/11/08/20261108T103147Z-live-first-release-sweep-and-archive-reconciliation.md) and [source observations](source-registry-addenda/2026-11-08-103147Z-live-first-official-source-check.json).

---

# NeuroTrom coverage snapshot — 8 November 2026, 15:02 IST

## Current live-state reconciliation

- Queue: **874 unique records**, 0 duplicate IDs; 325 direct PDF URLs, 58 candidate PDF URLs, 53 candidate-only URLs, 496 without a direct/candidate PDF URL; 3,908,882 UTF-8 bytes.
- Manifest: **2,708 records**, 2,707 downloaded-status, 1 pending identity verification; **2,697 PDF records**; **1,816,515,074 declared bytes**. Manifest blob SHA remains `e238eb461c60365066294b7d55cb9f8f06e3770e`; no media run occurred.
- New-release sweep for 08:19:59–09:32:58 UTC: **0 new binding tax instruments, 0 new substantive tax judgment bodies, 0 new guidance candidates**. Notification 141/2026 and 139/2026 remain represented; the 27-Oct Seventh Amendment Rules item remains a proposal; GST Council 57th-meeting recommendations remain nonbinding until implemented.
- Historical source-resolution improvement: alternate official India Code PDF URLs added to the existing Circular 01/2011 and Circular 03/2014 queue records. First-page identity/date text is confirmed; both remain terms-review pending. No binary or LFS media verified.
- New verified PDFs: **0**; actual LFS bytes uploaded: **0**. Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 LFS pointer OIDs/sizes still match the manifest; no fresh payload download was performed.
- Actions #870 attempt 4 failed before steps (runner ID 0, zero steps, 404 BlobNotFound). Collector did not execute; no runner-side source tests or download attempts occurred. The workflow YAML still declares the hourly cron.
- Web-side source checks: Income Tax e-Filing, CBIC-GST, GST Council and Supreme Court listings responded; India Code upload host returned the two exact historical circular texts. eGazette direct open timed out; prior runner TLS certificate-verification failure remains. Tax Information Portal previously returned 502; ITAT direct page timed out; CESTAT is CAPTCHA-gated; GSTAT has prior strict-TLS certificate-chain failures. Web access is not runner reachability.

**Coverage remains incomplete.** Highest-value gaps remain original/as-enacted Income-tax Act 1961 and complete amendment history; Income-tax Act 2025 versions/commencement; Finance Acts/Bills/memoranda by year; Income-tax Rules 1962/2026 and corrigenda; GST Acts/Rules/CBIC instruments; treaty protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; NAA/GSTAT page 14; the unmanifested ordinary-Git Finance Act 2025 PDF path; and a full LFS payload audit.

[Detailed run report](reports/2026/11/08/20261108T093258Z-live-first-release-sweep-india-code-alternates-actions-870-attempt4.md).

---

# NeuroTrom coverage snapshot — 8 November 2026, 13:50 IST

## Current live-state reconciliation

- Queue: **874 unique records**, 0 duplicate IDs; 325 direct PDF URLs, 58 candidate PDF URLs, 53 candidate-only URLs, 496 without either.
- Manifest: **2,708 records**, 2,707 downloaded-status, 1 pending identity verification; 2,697 PDF records; **1,816,515,074 total declared bytes**. Manifest blob SHA unchanged; embedded run summary remains stale at 7-Nov 14:16:57 UTC.
- Current-release sweep: no newly published binding tax instrument confirmed in 07:13:57–08:19:59 UTC. Notification 141/2026 and 139/2026 remain represented; the 27-Oct Seventh Amendment Rules item is still a proposal; CBIC Notification 10/2026-Central Tax (Rate) dated 28-Oct remains the latest surfaced binding item; GST Council 57th-meeting recommendations/FAQs remain nonbinding until implemented.
- Recent High Court case-law discovery: two previously unqueued records were added. Delhi High Court CUSAA 132/2022 (06-Nov-2026) has an official PDF URL and text-layer identity/outcome observed, but Delhi High Court terms require prior written permission for systematic reproduction/storage; no local binary/hash/LFS validation. Bombay High Court ITXAL/39/2026 (05-Nov-2026) is official listing metadata only, marked O (Reported Order); direct PDF and terms review remain pending.
- Queue additions are metadata candidates, not archived PDFs. No new PDF binary was verified and no actual LFS bytes were uploaded.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 LFS pointer OIDs/sizes match their manifest records; no fresh binary re-download was performed.
- Actions #870 attempt 3 failed before steps (zero steps; 404 BlobNotFound). Collector attempts: 0. No runner-side host tests occurred. The workflow file still declares the hourly cron; the latest observed scheduled event in the last 20 runs was #868 at 06:12:58 UTC.
- Full subject/year coverage remains incomplete. The unmanifested ordinary-Git Finance Act 2025 PDF path remains an integrity exception pending binary signature/hash reconciliation.

[Detailed report](reports/2026/11/08/081602Z-live-first-high-court-tax-decisions-actions-870-attempt3.md) · [Source observations](source-registry-addenda/2026-11-08-081602Z-hourly-high-court-discovery-and-actions-870-attempt3.json).

---

# NeuroTrom coverage snapshot — 8 November 2026, 12:43 IST

- Queue: **872 unique records**, 0 duplicate IDs; 324 direct PDF URLs, 58 candidate PDF URLs, 53 candidate-only URLs, 495 without any PDF URL.
- Manifest: **2,708 records**; 2,707 downloaded-status and 1 pending identity verification; 2,697 PDF records; **1,816,515,074 total declared bytes**. Manifest blob SHA remains unchanged; its embedded last-run summary is stale at 7-Nov 14:16:57 UTC because the research-only metadata refresh could not be committed.
- Current-release discovery window (05:16:34–07:10:17 UTC): no new, previously unrepresented binding tax instrument or substantive tax-judgment body confirmed.
- Historical backfill: one Allahabad High Court VAT ROP order lead added metadata-only (AC/11359/2011; TTR/229/2010; TTR/230/2010; decision 29-Oct-2026). No direct PDF, first-page identity or substantive holding verified.
- Media: 0 new verified PDFs; 0 actual new LFS bytes. Protected 121/2026, DGIT(Systems) 3/2026 and 141/2026 LFS pointer OIDs/sizes match manifest rows; no fresh binary re-download was performed.
- Actions #869 retry attempt 2 and scheduled #868 attempt 2 failed before steps; empty steps and 404 BlobNotFound. No collector attempts or runner-side host probes occurred.
- Full subject/year coverage remains incomplete. The 2025 Finance Act extra raw Git blob outside its canonical LFS pointer remains an integrity exception pending binary signature/hash reconciliation.

[Detailed report](reports/2026/11/08/071357Z-live-first-release-and-allahabad-hc-vat-order-lead-actions-869-retry2.md) · [Source addendum](source-registry-addenda/2026-11-08-071357Z-hourly-official-source-check.json).

---

# NeuroTrom coverage snapshot — 8 November 2026, 11:48 IST (source sweep completed 11:35 IST)

## Current live-state reconciliation

- Queue: **871 unique records**, 0 duplicate IDs; 324 direct PDF URLs, 58 candidate PDF URLs, 53 candidate-only URLs, 494 without any PDF URL; 3,873,941 serialized UTF-8 bytes.
- Manifest: **2708 records**; 2707 downloaded and 1 pending identity verification; 2697 PDF records; **1,816,515,074 total declared bytes**. The manifest's last-run summary is stale (7-Nov 14:16:57 UTC) and was not updated because Actions never entered collector steps.
- Current check: 0 new verified PDFs, 0 actual LFS bytes, 0 collector attempts, 0 collector failures.
- Current-release discovery: no new, previously unrepresented binding tax instrument or substantive tax-judgment body; Notification 141/2026 and 139/2026 remain represented, GST Council 57th-meeting FAQ remains represented, and three new 8-Nov Supreme Court uploads have no apparent tax nexus.
- NAA/GSTAT page 13 (39/2019–10/2019) is the last reconciled historical batch. Page 14 was not retrievable in this check; no candidates were inferred or added.
- The 121/2026, DGIT(Systems) 3/2026 and 141/2026 LFS pointer OIDs/sizes match their manifest records; payload binaries were not rematerialized.
- Scheduled Actions run #868 fired; attempt 1 and retry attempt 2 both failed before steps (runner ID 0, empty steps, log 404 BlobNotFound). Manual run #867 attempt 3 also failed before steps. No runner-side source probes occurred. The scheduled event is firing; the separate hourly automation remains enabled.
- Full subject/year coverage remains incomplete. The legacy PDF audit and all major historical subject families remain open.

[Detailed run report](reports/2026/11/08/060514Z-hourly-live-first-release-check-actions-run867-retry.md) · [Source observations](source-registry-addenda/2026-11-08-060514Z-hourly-official-source-check.json).

---

# NeuroTrom coverage snapshot — 8 November 2026, 07:35 IST

## Current live-state reconciliation

- Queue: **747 unique records**, no duplicate IDs; 319 direct PDF URLs, 47 candidate-only URLs, 381 without either.
- Manifest: **2,708 records**; 2,707 downloaded and 1 pending identity verification. There are 2,697 PDF records, 2,696 downloaded PDF records, 1,811,249,274 declared PDF bytes, 1,810,427,406 downloaded PDF bytes, and 1,816,515,074 total declared bytes.
- NAA/GSTAT page 8: 28 missing historical records were added after two overlaps were excluded.
- NAA/GSTAT page 9: 30 previously unrepresented NAA orders (79/2020–50/2020) were added as metadata-only records after full queue/manifest dedup. Thirty portal-posted dates were verified; order dates and PDF bodies remain unresolved.
- New verified PDFs: **0**; actual new LFS bytes: **0**.

## Tree-to-manifest crosswalk and unmanifested raw PDF

The current recursive tree has 4,224 entries and is not truncated. It contains 2,718 PDF-named paths. All 2,697 manifest PDF paths are present; none is missing. Twenty extra PDF paths are sample/fixture files. One additional non-sample path is a full-size raw Git blob:

`documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf` — tree blob size 1,280,178 bytes, not an LFS pointer and not a manifest path.

The canonical manifest record instead points to `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf`, whose LFS pointer declares OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6` and size 1,280,178 bytes. The raw path's filename SHA prefix and size match the manifest payload, suggesting a duplicate, but its binary could not be decoded for a fresh `%PDF-` or full SHA-256 check. It remains a **pending archive-hygiene issue**, not a new verified file. No deletion or binary rewrite was attempted.

## Current-release and runner status

No new binding tax instrument, binding Customs/GST duty notification, or substantive tax-judgment body was confirmed. Income Tax e-Filing, CBIC-GST, GST Council, DGTR and NAA/GSTAT responded to web research. The CBIC Tax Information Portal and ITAT notice board timed out; Supreme Court Latest Orders returned “No records found”; eGazette timed out. These are web-side observations, not runner tests.

Actions #861 failed before steps with runner ID 0 and no logs. Collector attempts: 0. The separate hourly automation remains enabled. The repository workflow still declares `21 * * * *` UTC; its enabled-state flag was not directly verified.

Historical coverage remains incomplete. Continue year/subject reconciliation, official PDF identity and rights review, and the legacy LFS audit. Do not treat metadata-only queue entries or manifest-declared bytes as new verified media.

---


## 8-Nov-2026 catalogue delta — NAA/GSTAT page 8

Official page 8 was reconciled at the catalogue level: 30 entries, one known overlap with the preceding page-7 batch (NAA 07/2022), and 29 potential non-overlap metadata candidates. These are **not confirmed new queue records** because the 2.89-MB live queue content was not returned by the connector and no safe item-level dedup could be performed. No queue update or media archive claim was made.

The NAA Copyright Policy allows accurate reproduction with prominent source acknowledgement but excludes third-party-copyright material and requires authorization from the relevant rights holder. Page-8 binary media and item-level rights were not verified. Page 9 (orders 74/2020–45/2020) remains a future catalogue sweep.

Source: https://www.naa.gov.in/news.php?cat=2&page=8&pagesize=30 ; https://www.naa.gov.in/page.php?id=copyright-policy

Current-release companion delta: the existing DGTR Pentaerythritol AD/OI/062/2026 metadata candidate now has a resolved official PDF URL and matching one-page text-reader identity. It remains permission-gated; no raw binary or LFS payload was archived.


Official [Principal Bench GSTAT Anti-Profiteering Final Orders catalogue page 7](https://www.naa.gov.in/news.php?cat=2&page=7&pagesize=30), footer last updated 16-Oct-2026, lists NAA orders 36/2022 through 07/2022. A fresh live-main queue identity check found all 30 absent; **30 unique metadata-only historical candidates were added**.

- 20 official detail-page posting dates were verified from the individual NAA pages; these are posting dates, not necessarily order dates.
- 10 direct official PDF candidate URLs were resolved; 20 records remain detail-page-only.
- NAA 20/2022 has an explicit identity conflict: catalogue title says Avenue Pvt. Ltd., while the linked PDF filename says Suncity Projects. The candidate remains flagged and must not be treated as matching media until first-page verification.
- All 30 records require item-level third-party-copyright review under the [NAA Copyright Policy](https://www.naa.gov.in/page.php?id=copyright-policy). The policy permits accurate reproduction with prominent source acknowledgement but excludes third-party-copyright material.
- No raw PDF binary was downloaded; no first-page identity, SHA-256, byte count or LFS object was verified or created.

Queue after insertion: **690 unique IDs**, zero duplicates; 319 direct PDF URLs, 46 candidate-only URLs, 325 without either. Queue UTF-8 size 2,893,005 bytes; Unicode code points 2,890,045. Manifest unchanged at 2,708 records, 2,707 downloaded-status and one pending identity verification, with 1,816,515,074 declared bytes. Pending item remains Titanium Dioxide Gazette 277401 (821,868 declared bytes; first-page identity unresolved).

Source page: https://www.naa.gov.in/news.php?cat=2&page=7&pagesize=30  
Rights policy: https://www.naa.gov.in/page.php?id=copyright-policy  
Detailed run report: [231025Z live-first official-release and NAA page-7 backfill](`reports/2026/11/08/231025Z-live-first-official-release-and-naa-page7-backfill-actions-retry.md`).

# GSTAT/NAA page-5 catalogue reconciliation — 8 November 2026, 02:45 IST

Official [Principal Bench GSTAT Anti-Profiteering page 5](https://www.naa.gov.in/news.php?cat=2&page=5&pagesize=30), last updated 4-Nov-2026, was reconciled against live main. It lists 30 records: 18 CCI orders from 2023 and 12 NAA orders from 2022. All 30 were absent and are now metadata-only candidates; 13 direct official PDF URLs and 17 detail-page-only records.

All 30 retain `third_party_copyright_review_required=true` under the [NAA Copyright Policy](https://www.naa.gov.in/page.php?id=copyright-policy). NAA order 75/2022 appears for two distinct parties; NAA 71/2022 filename describes an addendum. Four linked PDFs rendered in the web reader and nine exceeded its size limit; no raw PDF binary, hash or LFS object was created.

Queue: 628 unique, zero duplicates; 319 direct, 34 candidate-only, 275 without a URL. Manifest unchanged at 2,708 records / 1,816,515,074 declared bytes. Metadata backfill only; subject/year case-law coverage remains incomplete.

---

# Historical GSTAT/NAA page-4 queue reconciliation — 8 November 2026, 01:37 IST

The official [Principal Bench GSTAT Anti-Profiteering Final Orders catalogue, page 4](https://www.naa.gov.in/news.php?cat=2&page=4&pagesize=30) was reconciled against the live queue and manifest.

- Catalogue entries: 30.
- Already queued: 2 (Gopal Teknocon, NAPA/15/PB/2025; IREO City Central, NAPA/73/PB/2025).
- Newly queued: **28** historical candidates covering 11 NAPA orders from 2025, 11 CCI/anti-profiteering orders from 2024 and six from 2023.
- Direct official PDF URL candidates: 11. These are candidate URLs only; no binary was downloaded or identity-verified.
- One listed PDF URL for Baxium Health Science (CCI 09/2024) returned HTTP 404; it remains without a candidate download URL pending an alternate official copy.
- Sixteen additional records expose official detail-page metadata but no direct order-body PDF URL.
- All 28 new records have `third_party_copyright_review_required=true`. The [NAA Copyright Policy](https://www.naa.gov.in/page.php?id=copyright-policy) permits accurate reproduction with prominent source acknowledgement but excludes third-party-copyright material. Item-level review remains mandatory.

**Media status:** 0 new PDFs verified, 0 actual bytes added to LFS. These 28 records increase catalogue metadata coverage only; they are not counted as archived judgments/orders or verified media.

**Queue after this reconciliation:** 598 records, 598 unique IDs, 0 duplicates; 319 direct PDF URLs, 21 candidate-only URLs, 258 with neither. Historical case-law coverage remains incomplete; no subject/year catalogue is complete.

Detailed record: [200742Z live-first official-release and Supreme Court order discovery](reports/2026/11/08/200742Z-live-first-official-release-and-supreme-court-order-discovery.md).

---

# Current-release monitoring delta — 8 November 2026, 01:37 IST

This section records discovery leads separately from verified case-law corpus coverage.

- No new statutory tax instrument or substantive tax-judgment body was verified between the 7-Nov 18:17:36 UTC checkpoint and 20:07:42 UTC.
- One previously published Supreme Court GST-enforcement-related order listing was added to the queue as a pending candidate: **Arbin Taj A v. Director General of GST Intelligence**, Crl.A. No. 5316-5319/2026, Diary No. 50871/2026; order dated 6-Nov-2026, listing uploaded 7-Nov-2026 at 13:18:35 IST.
- The official listing page's live open returned “No records found”; the order body/direct PDF and first-page identity remain unresolved. It is not counted as a verified Supreme Court judgment/order in the searchable media corpus.
- Related Supreme Court order candidates for **Flowmore Limited** (Diary 42365/2026) and **Sahani Electricals** (Diary 37821/2026) were already in the queue. **ITO Ward 1 Nalgonda v. Veeravelly Srinivas** (Diary 48662/2026) was also already queued.
- Queue after the update: 570 unique candidates; 319 direct PDF URLs, 10 candidate-only URLs, 241 with neither. No new PDF media or LFS bytes were added.
- Current Income Tax, CBIC, GST Council and court catalogue checks did not establish a newer unrepresented statutory publication. The Income Tax portal's latest dated item remains Notification 141/2026 (6-Nov publication); CBIC Tax Information Portal returned HTTP 502; ITAT direct page and eGazette direct homepage timed out.
- This order-listing discovery does not complete any subject/year catalogue. Historical coverage remains incomplete.

Source report: [200742Z live-first official-release and Supreme Court order discovery](reports/2026/11/08/200742Z-live-first-official-release-and-supreme-court-order-discovery.md).

---

## Live coverage update — 8 November 2026, 00:35 IST / 2026-11-07T19:05:52Z UTC

- Current-release sweep across Income Tax, CBIC-GST, GST Council, ITAT and the previously monitored Supreme Court/DGTR sources confirmed **no new, previously unrepresented statutory tax instrument or substantive tax judgment body** in this interval. The 27-Oct Seventh Amendment Rules item remains a proposal; the GST Council's 57th-meeting release dated 08-Oct remains recommendations, not operative law until implemented.
- Official ITAT pages show Mumbai pronouncement lists for 05–06-Nov uploaded 06-Nov and administrative cause lists for 09–13-Nov. These are indexes/administrative lists, not individual substantive judgment bodies.
- GSTAT/NAA Final Orders catalogue page 4 contains 30 historical entries: eight NAPA orders from 2025, eleven CCI/section-171 orders from 2024 and eleven from 2023. Identifiers/parties are recorded in `research/backfill-plan.md`. These are historical inventory leads, not new November releases.
- Five direct NAA/GSTAT PDF URLs were resolved. Three first pages visually confirm Ranga 70MM CCI Case 10/2024 (order 27-Sep-2024), Swastik Harmony Developers Case 08/2024 (order 20-Aug-2024) and Nayan Developers Case 01/2024 (order 16-Jan-2024). Two Cinema Ventures PDF screenshot requests timed out; first-page identity remains unverified. The Baxium Case 09/2024 PDF URL returned 404.
- NAA's copyright policy permits accurate reproduction with prominent source acknowledgement but excludes third-party-copyright material. No page-4 PDF binary was downloaded, hashed or archived; zero new verified PDFs and zero new LFS payload bytes.
- The queue and manifest were not changed. Current tree still points to queue blob `c628a5a6c0687c770b63c81f379379c1774d0be4` and manifest blob `e238eb461c60365066294b7d55cb9f8f06e3770e`. The connector omitted the large queue/manifest payloads, so the last successfully parsed counts remain the reference: queue 569 unique records; manifest 2,708 records, 2,707 downloaded-status and one pending, 1,816,515,074 declared bytes. These counts were not independently recomputed in this run.
- Last known successful collector execution is Actions #823: 0 download attempts, 0 new PDFs, 0 failures, 382 permission skips, 9 per-item cooldown skips, priority LFS verification success. Latest run #845 failed before steps; no current-run ingestion occurred.
- No subject/year catalogue is complete. The page-4 candidates must be deduplicated against the live queue before insertion.

## Live coverage update — 7 November 2026, 2026-11-07T06:10:11Z UTC

- Live queue: **488 records / 488 unique IDs**, zero duplicates and zero blank IDs. It has 311 direct PDF URLs, 10 candidate-only PDF URL leads and 167 records with neither. Three 7-Nov official weekly Gazette issue-level scope-review records (IDs 277773, 277774 and 277776) are present, but their direct PDF URLs, constituent instruments, tax relevance and reproduction terms are unresolved. They are not classified as tax-law instruments.
- Live manifest: **2,707 records**, 2,706 downloaded-status and one pending; **1,816,191,399 declared bytes**. Titanium Dioxide Gazette 277401 remains pending first-page identity (821,868 declared bytes). Manifest declarations are not a full independent LFS payload audit.
- No new, previously unrepresented statutory tax instrument or substantive tax judgment was confirmed in the latest official-source check. Notification 141/2026 remains queued (portal release 6-Nov; effective 1-Apr-2026); Notification 139/2026 remains archived. FADS Form 3's existing official user-manual candidate was reconfirmed; no duplicate was added.
- Actions [#821](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42343361425) completed successfully but made **0 download attempts, 0 failures, 0 new verified PDFs and 0 new LFS payload bytes**. The final post-run log records 382 permission skips and 9 per-item cooldown skips. It reverified 33 existing priority LFS objects representing 36,369,157 existing payload bytes, with zero priority-media failures. Reverification is not new ingestion.
- The manifest's embedded downloader summary reports 485 queued entries and 379 permission skips, while the final post-run log reports 488 raw pending records and 382 permission skips. Keep the raw queue count and downloader-summary counters distinct; the three new issue-level scope-review records explain the observed three-record difference, but the workflow does not explicitly label these counter scopes.
- Runner source checks: 50 pages checked, 36 responded, 14 failed. Four GSTAT endpoints failed strict TLS certificate-chain verification; ten DGTR individual nodes timed out. General CBIC-GST, CBIC Courier, DGTR/SETU and eGazette listing pages responded. The legacy Income Tax headless host remains on manual cooldown through 2026-11-08T02:36:15Z after eleven HTTP 403 responses. No TLS or CAPTCHA bypass was used.
- Historical coverage remains incomplete. Finance (No. 2) Act, 2009 remains metadata-only; original enacted Gazette/Act PDF and provision-specific commencement are unresolved. The legacy audit remains 267 PDFs without modern per-item media verification (187 matching hashes, 80 distinct hashes requiring source/rights/identity review). Subject/year catalogues are not reconciled.

Detailed run report: [061011Z live-first Gazette scope and Actions #821 audit](reports/2026/11/07/061011Z-live-first-gazette-weekly-scope-actions-821-audit.md).

---

## Live coverage update — 7 November 2026, 2026-11-07T02:13:55Z UTC

- Live queue contains 486 unique metadata/media candidates with zero duplicate IDs. The manifest remains 2706 records (2705 downloaded-status, 1 pending) and 1,815,976,514 declared bytes; Actions #812 added no new PDF media or LFS bytes.
- A separate metadata-only historical candidate now records the enacted Finance (No. 2) Act, 2009 (Act 33 of 2009). Official CBDT Circular 05/2010 confirms the Act number and 19-Aug-2009 assent date, but the original Gazette/Act binary, publication date and section-specific commencement remain unresolved. This is not the Bill component or explanatory circular and is not archived.
- Full subject/year coverage remains incomplete. Principal open areas remain original Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; Finance Acts 2009–2013; original GST Acts/amendments; CBIC instruments; treaties; annual forms/schemas; and substantive tribunal/court decisions.

Detailed live-first report: [021355Z-live-first-scheduled-812-finance-act-2009-lfs-safety.md](reports/2026/11/07/021355Z-live-first-scheduled-812-finance-act-2009-lfs-safety.md).

---

## Live-first coverage update — 6 November 2026, 18:12 UTC / 23:42 IST

### Current archive and queue
- Live queue: **477 records / 477 unique IDs**, zero duplicate IDs and zero blank IDs; **1,814,527 UTF-8 bytes** after the metadata correction. It contains 312 populated `pdf_url` fields, 10 candidate-only URLs and 155 records with neither field. Of the populated `pdf_url` values, 38 are CBIC `view-pdf` HTML viewer routes, not binary PDF URLs.
- Live manifest: **2,706 records**, 2,705 `downloaded`, one pending; total manifest-declared bytes **1,815,976,514** (downloaded records declare 1,815,154,646 bytes; the pending Titanium Dioxide Gazette 277401 record declares 821,868 bytes). These are manifest declarations, not a full independent LFS payload audit.
- Actions #789 completed successfully, but made **0 download attempts, 0 failures, 0 new verified PDFs and 0 new LFS payload bytes**. It reverified 31 existing priority LFS objects representing 35,470,260 existing payload bytes, with zero priority-object failures. It skipped 371 candidates for reproduction-permission reasons and 10 under per-item retry cooldowns.
- No new unrepresented official tax-law instrument or substantive tax judgment was confirmed in the 17:39:17–18:12:12 UTC discovery interval. The 6-Nov Income Tax, DGTR and Supreme Court candidates already have queue records. The eGazette strict-TLS listing returned no new candidate.

### Identity and rights corrections
- **Notification 141/2026, S.O. 6016(E):** its queue record now requires only the two identifiers actually printed on page 1 — `S.O. 6016(E)` and `Income-tax Act, 2025`. The notification number and Form No. 1(N) appear on page 2 and remain full-document identity terms. The earlier first-page failure was caused by incorrectly requiring `141/2026` on page 1. The official Income Tax PDF is not archived; retry remains held until **2026-11-07 08:46:29 UTC**. The official e-Filing Copyright Policy permits accurate reproduction with prominent attribution, excluding third-party IP; preserve that condition.
- **Form HSNS CE-01:** the existing historical queue record now carries first-page identity groups `FORM HSNS CE-01`, `See rule 10`, and `Certificate of Chartered Engineer`. It remains `terms_review_pending`, with `permission_granted=false`; direct linking is permitted by CBIC terms, but a general reproduction licence is not granted. Do not archive its media without written permission or a separately documented lawful basis.
- **Supreme Court inventory:** 80 queue records are classified as court-order/judgment candidates (74 orders pending classification, one judgment pending classification, four judgments pending PDF identity and one order candidate). Actions #789 examined two new homepage listing candidates, added zero and resolved zero direct PDF URLs. Listing metadata is not a substantive judgment corpus.

### Runner reachability and blockers
- Actions #789 checked 50 source pages: 36 responded and 14 failed. Responding page counts: Income Tax e-Filing 10; India Code 1; CBIC-GST 3; CBIC Courier 2; GST Council 3 across its two hostnames; DGTR 15; SETU 2.
- Failures: four GSTAT endpoints failed strict TLS certificate-chain verification; ten selected DGTR catalogue-node pages timed out. TLS verification remained enabled.
- The IncomeTaxIndia legacy host remains on manual cooldown until **2026-11-07 01:47:53 UTC** after 11 prior HTTP 403 responses. Notification 141/2026 remains on its per-item cooldown until **2026-11-07 08:46:29 UTC**. CESTAT remains CAPTCHA-gated; no bypass was attempted. CBIC Tax Information Portal runner access is not confirmed. eGazette listing discovery succeeded with strict TLS; no binary was downloaded in this run.

### Historical coverage status
No historical PDF or new historical candidate was added. The principal gaps remain the original Income-tax Act, 1961 and amendment history; Income-tax Act, 2025 and Income-tax Rules 1962/2026; year-wise Finance Acts/Bills/memoranda (especially 2009–2013); original GST Acts and amendments; CBIC notifications/circulars/orders; treaty texts/protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and complete LFS payload/hash/path reconciliation. **Historical coverage remains incomplete.**

Evidence: [Actions #789](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42262884897), [Notification 141/2026 official PDF](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf), [Income Tax portal Copyright Policy](https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies), [CBIC terms](https://cbic-gst.gov.in/terms.html).

## Live-first coverage update — 6 November 2026, 15:45 UTC / 21:15 IST

### Current queue and archive
The latest queue integrity record reports 475 unique IDs, zero duplicates, zero blank IDs and 1,797,538 UTF-8 bytes. The top-level queue `queue_count` and `unique_candidate_count` both equal 475. The nested `latest_queue_integrity_check.queue_count` remains stale at 450, and its `queue_ids_added` list does not include the Madras Race Club catch-up record. The queue blob SHA at the discovery commit was `f713a1a8d7f00c67d4c86fec236e8267394fc883`.

The manifest blob remained unchanged at `3c92195736c2829b74cd6385494bbc9bfcd72317`: 2,706 records, 2,705 downloaded, one pending and 1,815,976,514 declared bytes.
- Latest manifest `last_run_summary` is timestamped 15:26:23 UTC, before the 15:39:49 portal sweep and 15:40:54 queue update: 474 queued, 0 attempted, 0 new files, 0 downloaded/archived bytes, 0 failures, 369 permission skips and 10 per-item cooldown skips. It lists the manual source cooldown for `www.incometaxindia.gov.in`; it is not the later discovery pass's final workflow result.
- Live-manifest checks: Notification 121/2026 remains `downloaded` (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`); DGIT(Systems) Notification 3 of 2026 remains `downloaded` (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`); Notification 139/2026 remains `downloaded` (320,031 bytes; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`). Notification 141/2026 is absent from the manifest and remains queue-only. Titanium Dioxide Gazette 277401 remains the pending item (821,868 declared bytes; first-page identity unresolved). These are manifest declarations, not a full independent LFS payload audit.

No new PDF was verified and no new LFS payload bytes were added. No historical PDF was added.

### Current-release discovery
The official Income Tax e-Filing page and linked PDF text resolve the identity of Notification 141/2026, S.O. 6016(E), dated 04-Nov-2026 under the Income-tax Act, 2025, with deemed effect from 01-Apr-2026. The notification concerns qualifying IFSC aircraft-leasing dividend TDS treatment and Form 1(N). It remains queued and outside the manifest pending runner binary validation and the existing cooldown.

The queue now includes Madras Race Club v. Union of India, Diary 33423/2024, order date 06-Nov-2026. Its official listing and connected tax-case context are recorded, but the exact diary mapping, order body and direct PDF remain unresolved. It is metadata-only, not a verified substantive judgment.

DGTR 06-Nov final findings/procedural notices visible in the official catalogue were already represented; DGTR reproduction permission remains a blocker. CBIC's web portal returned 502 in this check; GST Council's latest visible press release remains 08-Oct-2026. ITAT's newest visible entries are cause/pronouncement schedules through 05-Nov; GSTAT's public orders page returned zero rows and its E-Journal page describes coverage through 31-Aug. No new substantive tribunal decision was verified.

### Collector and pipeline integrity
Actions #773 failed at the Supreme Court test step because the checked-out test expectations had not yet been aligned to the 48-hour recent-priority behavior; that failed run did not reach PDF ingestion. A later GitHub Actions bot commit `64f09ef` refreshed the queue and added the Madras Race Club metadata candidate, but its corresponding run URL and final workflow conclusion were not exposed. The new parser/test commits `7650200` and `e37fd5a` correct the false `MADRAS` case-number extraction and add regression coverage; CI status is pending verification.

The 15:39:49 UTC portal sweep checked 50 pages and recorded 15 index failures, including four GSTAT strict-TLS certificate-verification failures and eleven DGTR case-node timeouts. TLS verification remained enabled.

### Historical coverage
Historical work remains incomplete: original Income-tax Act 1961/amendment history; Income-tax Act 2025 and Rules 1962/2026; annual Finance Acts/Bills/memoranda; original GST Acts and amendments; CBIC/customs/central-excise instruments; treaty texts/protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and full LFS payload/hash/path reconciliation. No subject/year catalogue is declared complete.

Detailed evidence: [154500Z live-first discovery and metadata integrity audit](reports/2026/11/06/154500Z-live-first-discovery-and-case-metadata-integrity-audit.md).

## Live-first coverage update — 6 November 2026, 18:36 IST (2026-11-06T13:06:14Z)

### Queue and manifest reconciliation
The latest observed main commit is 368582a47754638fe61ed9e549a0b534c0b9dc12. The live queue audit reports 473 unique IDs, zero duplicate IDs, zero blank IDs, 1,790,396 UTF-8 bytes and 1,788,738 Unicode code points. The manifest's compatibility queue_count is stale at 450; its last_run_summary and latest queue audit report 473. The 18:04 LATEST checkpoint also repeated the stale 450 figure; the live queue had already reached 464 by 12:27 UTC, then grew by 6 and 3 records in subsequent commits.

The manifest remains at 2,706 records (2,705 downloaded, 1 pending), with 1,815,976,514 declared bytes. Titanium Dioxide Gazette 277401 remains the sole pending manifest item (821,868 declared bytes; first-page identity unresolved). These are manifest declarations, not a fresh independent LFS payload/hash audit.

### Recent official-release queue additions
Two queue commits after the 18:04 IST checkpoint added nine records: five current-release candidates and four historical DGTR candidates. Current items are:
- Supreme Court, Commissioner of Income Tax (Judicial)-3, New Delhi v. Standard Operating Procedure of the Income Tax Department through its Commissioner, SLP(C) 13113/2017, Diary 9871/2017, order date 6-Nov-2026.
- Supreme Court, M/s ABB India Limited v. Commissioner of Customs, Diary 61284/2026, order date 5-Nov-2026.
- DGTR Medical Examination Rubber Gloves final findings, 6-Nov-2026.
- DGTR Isopropyl Alcohol PUC/PCN clarification and questionnaire-response extension, 6-Nov-2026.
- DGTR Untreated Fumed Silica NCV final findings, 6-Nov-2026.

The four historical DGTR leads are Rubber Gloves oral-hearing rescheduling (22-Apr-2026), Rubber Gloves initiation notification (30-Sep-2025), Untreated Fumed Silica oral hearing (1-Jul-2026), and Untreated Fumed Silica NCV final findings (20-Sep-2021). DGTR's website policy requires prior written permission before reproduction; these media remain held. DGTR final findings/recommendations are not themselves duty-imposition notifications.

The official Supreme Court homepage lists Arjun Flour Mills v. State of Odisha Finance Department Secretary, judgment dated 4-Nov-2026 and uploaded 6-Nov at 16:19:01 IST. Its existing queue record was already promoted to recent priority on 5-Nov. The official viewer returns an HTML loading shell. Secondary sources suggest 2026 INSC 1192 and a sales-tax surcharge reference, but no holding or legal classification is imported without the court's own judgment text.

SETU's current official Notifications table includes a 5-Nov-2026 CPVC Resin and Compound questionnaire-response extension. Queue membership could not be conclusively reconciled against the large queue blob; retain as a possible membership gap, not a confirmed omission. The 6-Nov Pentaerythritol extension and Aluminium Wire oral hearing were already represented. Future-dated 7–8 November rows are not treated as already published.

### Actual media delta
No new PDFs were verified; no actual LFS payload bytes were added. The 12:58:07 UTC manifest summary records zero download attempts, zero new files and zero downloaded/archived bytes. The latest portal discovery at 12:57:52 UTC checked 50 pages, queued zero additional candidates and recorded 16 index failures: one CBIC-GST handshake timeout, four GSTAT strict-TLS handshake failures and eleven DGTR node timeouts. No TLS verification was disabled.

The 12:58 manifest summary could not be mapped to a specific Actions run URL. The last independently inspectable Actions run remains #766 and is not represented as the 12:58 execution.

### Historical coverage status
No historical PDF was added. Highest-value gaps remain:
1. Original/as-enacted Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, particularly 2009–2013 rights-held components.
4. Original CGST, IGST, UTGST and Compensation Acts and post-2017 amendments.
5. CBIC GST, customs and central-excise notifications/circulars/orders.
6. DTAA/TIEA/MoU texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.
9. Full LFS payload/hash/path reconciliation and searchable case-law index.

No subject/year catalogue is declared complete. Detailed checkpoint: [130614Z live-first Supreme Court, DGTR and queue reconciliation](reports/2026/11/06/130614Z-live-first-sc-dgtr-queue-and-runner-audit.md).

## Live-first coverage update — 6 November 2026, 17:41 IST (2026-11-06T12:11:41Z)

### New-release delta
The 11:34:00Z–12:11:41Z official-source sweep identified eight new Supreme Court tax/customs order listings and one new DGTR procedural extension notice. All nine were added to the live queue as metadata-only candidates. The eight Supreme Court records are: Daiwa Portfolio Advisory (Diary 7715/2025), Sindhu Lakshmi Impex (40289/2025), Cholamandalam MS General Insurance (21533/2026), Savita Oil Technologies (29357/2022), HP India Sales (53009/2026), A.S. Chattha Exim (62586/2026), Sunil Babulal Doshi (63566/2026), and MLA Metals (57368/2026). Their official listing titles, order dates and upload timestamps are recorded in the queue; the order bodies/direct PDFs remain unresolved, so none is counted as a substantive judgment or archived document. The Daiwa and Sindhu viewer links returned only an HTML loading shell.

The new DGTR/SETU item is the 06-Nov-2026 extension for questionnaire responses in the Pentaerythritol anti-dumping investigation (AD/OI/062/2026). It is procedural, not a duty notification. Its exact PDF URL is not exposed by the listing; reproduction permission remains required. Existing 06-Nov Aluminium Wire hearing, 02-Nov Copolymer Polyol PUC/PCN, 04-Nov Pentaerythritol PUC/PCN and 06-Nov weekly Gazette issue candidates were not duplicated. The Gazette issue is still issue-level scope review only.

The e-Filing Latest Updates index shows 03-Nov-2026 Notification 139/2026 and the 27-Oct proposal for the Seventh Amendment Rules. CBIC's direct Tax Information Portal fetch timed out; its last visible dated batch remains 28-Oct. GST Council's latest listed press release remains 08-Oct. No new enacted Act, Finance Act, CBDT/CBIC statutory instrument or substantive judgment body was verified in this window.

### Current live archive and queue
- Manifest: 2706 records; 2705 downloaded; 1 pending; 1,81,59,76,514 manifest-declared bytes.
- Pending: ADD on Titanium Dioxide — official Gazette candidate (identity pending PDF verification) (821868 bytes; pending_identity_verification).
- Queue: 463 records / 463 unique; 0 duplicates; 302 direct PDF URLs; 12 candidate-only URLs; 149 without either URL; 17,67,827 UTF-8 bytes.
- Delta: 9 new metadata-only queue IDs; 0 new verified PDFs; 0 actual new LFS bytes. The manifest is unchanged because no binary passed validation.
- The manifest's 11:44:34Z run summary still says 450 queue entries; it predates the live queue at 12:11:41Z (463). Do not treat the older summary as the current queue count.

### Protected documents and archive integrity
Notification 121/2026 remains downloaded (421278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f); DGIT(Systems) Notification 3 of 2026/Form 98 remains downloaded (929515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15); Notification 139/2026 remains downloaded (320031 bytes; SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a). Notification 141/2026 remains queued and is not in the manifest; raw runner binary validation is still cooldown-gated until 07-Nov-2026 08:46:29Z. None was requeued.

### Runner and workflow status
Latest verifiable Actions run is [#766](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42203861672): successful conclusion but 0 attempts, 0 failures, 0 new PDFs and 0 new bytes; 31 existing priority LFS objects totalling 35,470,260 existing payload bytes were reverified. This is not new ingestion. Latest runner observations remain 35/50 source pages responding, 15 index failures, four GSTAT strict-TLS certificate failures and eleven DGTR node timeouts. Current web checks are kept separate from runner reachability. The workflow still declares hourly cron 21 * * * * UTC; its enabled-state API flag was not directly verified. The separate hourly automation is verified enabled with no end date.

### Historical coverage status
No historical catalogue candidate or PDF was added in this pass. Coverage is not complete. Priority gaps remain the original Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Income-tax Rules 1962/2026; year-wise Finance Acts/Bills/memoranda (especially 2009–2013); original GST Acts and post-2017 amendments; CBIC GST/customs/central-excise instruments; DTAA/TIEA/MoU treaty texts/protocols; annual forms, instructions, FAQs, schemas and validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and full LFS payload/hash/path reconciliation.

Detailed run evidence: [research/reports/2026/11/06/121141Z-live-first-sc-dgtr-discovery.md](research/reports/2026/11/06/121141Z-live-first-sc-dgtr-discovery.md).

## Current live coverage snapshot — 6 November 2026, 16:40 IST (2026-11-06T11:10:42Z)

### New-release delta
The live-first discovery window from 10:47:40Z to 11:10:42Z produced zero new unrepresented official releases, zero new queue IDs and zero new substantive tax judgments. The existing CBDT Notification 141/2026 queue record remains a statutory-notification candidate: notification date 04-Nov-2026, portal release 06-Nov-2026 and deemed effective date 01-Apr-2026. It is not in the manifest; raw runner binary validation remains pending until 07-Nov-2026 08:46:29Z. Notification 139/2026 is archived with a verified first-page identity, 320,031 bytes, SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a and a matching LFS pointer. Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain verified and were not requeued.

DGTR's 06-Nov Ceramic PUC/PCN methodology item and the 04–05 Nov procedural notices are already queued. Reproduction permission is required for the DGTR media. The Penicillin G and 6-APA queue records preserve the conflict between the DGTR case-page date (04-Nov) and the SETU table's future displayed date (08-Nov); the future date is not treated as already published. The Supreme Court Latest Orders page was checked through 06-Nov 15:48:50 IST. Commissioner of Sales Tax, Odisha v. Adhunik Metaliks Ltd. (order date 28-Oct; uploaded 06-Nov 12:09:40 IST) remains queued metadata-only; the viewer does not expose a direct PDF. No other tax-related title was identified in the visible latest batch.

### Live archive and queue
- Manifest: 2,706 records; 2,705 downloaded; 1 pending identity verification.
- Manifest-declared bytes: 1,815,976,514; downloaded-record declared bytes: 1,815,154,646; pending: 821,868.
- Pending manifest item: Titanium Dioxide Gazette 277401; first-page identity remains unresolved.
- Queue: 450 records / 450 unique IDs; 0 duplicates; 302 direct PDF URLs; 10 candidate-only URLs; 138 without either URL.
- Queue JSON: 1,725,851 UTF-8 bytes / 1,724,267 Unicode code points.
- Recursive tree: 4,167 entries, not truncated; 2,715 PDF paths; 2,695 manifest PDF records; zero missing manifest paths and zero unindexed documents/official PDF paths.
- Actions #766 reverified 31 existing priority LFS payloads totalling 35,470,260 bytes. This is not new ingestion; the full LFS payload/hash audit remains incomplete.

### Runner reachability and blockers
Actions #766 checked 50 source pages: 35 responded and 15 failed. eGazette listing discovery succeeded with strict TLS (0 new candidates; 3 already queued). Income Tax e-Filing, India Code, CBIC-GST, CBIC Courier, GST Council, DGTR/SETU and Supreme Court listing pages responded. Four GSTAT endpoints failed strict TLS with certificate-chain errors; eleven selected DGTR case nodes timed out while general DGTR pages responded. The www.incometaxindia.gov.in headless API remains on manual cooldown until 07-Nov-2026 01:47:53Z after 11 HTTP 403 responses. Notification 141's per-item cooldown ends 07-Nov-2026 08:46:29Z. CESTAT remains CAPTCHA-gated from prior checks; no bypass was attempted. CBIC Tax Information Portal direct retrieval remains unresolved.

### Historical coverage status
Historical coverage is not complete. Highest-value gaps remain the original Income-tax Act 1961 and amendment/commencement history; Income-tax Act 2025 and Income-tax Rules 1962/2026; year-wise Finance Acts/Bills/memoranda including 2009–2013 gaps; original GST Acts and post-2017 amendments; CBIC/customs/central-excise instruments; treaty texts/protocols; annual forms/instructions/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and full LFS reconciliation. No historical candidate or PDF was added in this pass.

Detailed evidence: [research/reports/2026/11/06/111042Z-live-first-official-release-and-actions-766-audit.md](research/reports/2026/11/06/111042Z-live-first-official-release-and-actions-766-audit.md).

---
## Current live coverage snapshot — 6 November 2026, 15:41 IST (2026-11-06T10:11:42Z)

### New-release delta
The official Income Tax e-Filing Latest News page now lists Notification No. 141/2026 dated 04-Nov-2026 (portal entry dated 06-Nov-2026). Its linked two-page official PDF text identifies S.O. 6016(E), the Income-tax Act, 2025 and the 01-Apr-2026 deemed effective date. The existing queue item was corrected and promoted to a statutory-notification candidate; no duplicate ID was added. Raw runner binary validation remains pending under the existing per-item cooldown until 07-Nov-2026 08:46:29 UTC.

The Supreme Court Latest Orders page shows 06-Nov uploads through 15:00 IST. No new tax-related item was found in that batch. Commissioner of Sales Tax, Odisha v. Adhunik Metaliks Ltd. (order date 28-Oct; uploaded 06-Nov 12:09:40 IST) is already queued as metadata-only; its viewer exposes no order PDF. DGTR's Ceramic PUC/PCN communication dated 06-Nov was already queued; the Aluminium Wire oral-hearing notice relates to a 22-Oct publication and is already queued.

### Live manifest and queue
- Manifest: 2,706 records; 2,705 downloaded; 1 pending identity verification.
- Manifest-declared bytes: 1,815,976,514; downloaded-record declared bytes: 1,815,154,646; pending: 821,868.
- Pending manifest item: Titanium Dioxide Gazette 277401; first-page identity remains unresolved.
- Queue: 450 records / 450 unique IDs; 0 duplicates; 302 direct PDF URLs; 10 candidate-only URLs; 138 without either URL.
- Queue JSON: 1,711,819 UTF-8 bytes / 1,710,241 Unicode code points.
- Notification 141/2026 is now correctly identified and has an evidence-backed public-reproduction-licence status, but it is **not** in the manifest and is **not** archived. No raw binary signature, byte count, SHA-256 or LFS pointer has yet been recorded for it.

### Media and workflow
- This pass: 0 new verified PDFs; 0 actual new LFS bytes.
- Actions #764: success; 0 attempts, 0 failures, 0 new PDFs; 360 permission skips and 9 per-item retry-cooldown skips. Thirty-one existing priority LFS payloads totalling 35,470,260 bytes were reverified with zero media/first-page failures. Existing-media verification is not new ingestion.
- Notification 121/2026 and DGIT(Systems) Notification No. 3 of 2026 remain downloaded and their verified hashes were rechecked in the live manifest; neither was requeued.

### Source availability and blockers
- Runner indexes responding: Income Tax e-Filing, CBIC-GST, Courier, GST Council, DGTR/SETU, Supreme Court and eGazette listing (strict TLS; three relevant rows, all already queued).
- Runner failures: four GSTAT certificate-chain failures; 11 DGTR node-page timeouts. CESTAT remains CAPTCHA-gated. Legacy IncomeTaxIndia remains on HTTP-403 cooldown until 07-Nov-2026 01:47:53 UTC.
- CBIC Tax Information Portal direct web retrieval timed out; its prior runner TLS issuer-chain failure remains unresolved. CBIC-GST/Courier indexes did respond.
- Supreme Court order viewer remains an HTML loading shell; no order body/PDF was verified for Adhunik Metaliks.

### Historical coverage gaps
1. Original Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially rights-held/missing 2009–2013 components.
4. Original CGST, IGST, UTGST and Compensation Acts plus post-2017 amendments.
5. CBIC GST/customs/central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty texts, protocols and effective-date evidence.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. Full LFS payload/hash/path reconciliation; pointer-sized Git blobs are not payload bytes.

No subject/year catalogue is declared complete. Detailed checkpoint: [101142Z Notification 141 identity resolution and live-first audit](research/reports/2026/11/06/101142Z-live-first-notification-141-identity-resolution.md).

## Current live coverage snapshot — 6 November 2026, 14:36 IST (2026-11-06T09:06:16Z)

### New-release delta
Two candidates were added after the 06:10:49 UTC snapshot: Supreme Court Diary No. 35397/2024 (tax case; official order PDF unresolved) and an Income Tax portal PDF link labelled by filename as Notification 141/2026 (first-page identity failed; now unclassified and rights-pending). The DGTR ceramic PUC/PCN communication dated 06-Nov was already queued and remains permission-gated. No new verified PDF or LFS payload bytes were added in this pass.

### Live manifest and queue
- Manifest: 2,706 records; 2,705 downloaded; 1 pending identity verification.
- Manifest-declared bytes: 1,815,976,514; downloaded-record declared bytes: 1,815,154,646; pending: 821,868.
- Pending: Titanium Dioxide Gazette 277401; first-page identity remains unresolved.
- Queue: 450 records / 450 unique IDs; 0 duplicates; 0 blank IDs.
- Direct `pdf_url`: 302; candidate-only `candidate_pdf_url`: 10; neither URL field: 138.
- Queue JSON: 1,709,832 UTF-8 bytes / 1,708,256 Unicode code points.
- The 141/2026 candidate is explicitly unclassified after its first-page mismatch; the Supreme Court order candidate remains metadata-only.

### Media and workflow
- This pass: 0 new verified PDFs; 0 actual new LFS bytes.
- Notification 121/2026: downloaded, 421,278 bytes, SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification No. 3 of 2026: downloaded, 929,515 bytes, SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.
- Actions #756 completed successfully but made 0 eligible download attempts; 31 existing priority LFS objects (35,470,260 bytes) were reverified, not newly ingested. Current manifest summary at 08:46:53 UTC records one failed first-page identity attempt and zero bytes archived.

### Source reachability and blockers
Runner reachability last verified for Income Tax e-Filing, CBIC-GST/Courier, GST Council, DGTR/setu and Supreme Court. Four GSTAT pages failed strict TLS; 11 DGTR node pages timed out; CESTAT remains CAPTCHA-gated. IncomeTaxIndia is on HTTP-403 cooldown through 07-Nov 01:47:53 UTC. eGazette cooldown expired at 07:05:12 UTC but runner reachability has not been rechecked. The Supreme Court order viewer exposes no direct PDF body. The current recursive tree could not be refreshed; the 06:10:49 UTC tree snapshot is historical.

### Historical coverage status
The original/as-enacted Income-tax Act 1961 and amendment history, Income-tax Act 2025 and Rules 1962/2026 version history, year-wise Finance Acts/Bills, original GST Acts/amendments, CBIC/customs/excise instruments, treaties/protocols, annual forms/schemas and substantive court/tribunal corpus remain incomplete. The Central Secretariat Library 1950–2002 Gazette lead still returns HTTP 502; the India Code Act text is consolidated/annotated rather than the original enactment. Full LFS payload/hash reconciliation is incomplete. No subject/year catalogue is declared complete.

Detailed checkpoint: [090616Z live-first Supreme Court/DGTR discovery and queue audit](reports/2026/11/06/090616Z-live-first-sc-dgtr-queue-audit.md).

## Current live coverage snapshot — 6 November 2026, 11:40 IST (2026-11-06T06:10:49Z)

### New-release and media delta
No new official tax-law instrument or substantive tax judgment was verified in the 05:56:01–06:10:49 UTC discovery window. New queue IDs: 0. New verified PDF binaries: 0. Actual new LFS payload bytes: 0. Actions #756 reverified 31 existing priority objects totalling 35,470,260 payload bytes; this is not new ingestion.

### Live manifest and queue
- Manifest: 2706 records; 2705 downloaded; 1 pending.
- Manifest-declared bytes: 1,815,976,514; downloaded records: 1,815,154,646; pending: 821,868.
- Pending: Titanium Dioxide Gazette 277401, first-page identity verification unresolved.
- Queue: 448 records / 448 unique IDs; 0 duplicates; 0 blank IDs.
- Direct `pdf_url`: 301; candidate-only `candidate_pdf_url`: 10; neither URL field: 137. The 147 “without direct pdf_url” count includes the 10 candidate-only leads.
- Queue JSON: 1,708,140 UTF-8 bytes / 1,706,568 Unicode code points. The stale 438-record audit note and unsupported queue-added ID have been corrected.

### Current Git tree / LFS path crosswalk
- Main at start: `6af773ed8053a9e451298bea9734af400c1521a0`; recursive tree: `84084c30074e686ecb36f9946465073697022fdb`; 4,158 entries, not truncated.
- PDF paths: 2,715; official PDF paths: 2,428; manifest PDF records: 2,695; JSON-schema records: 11.
- Missing manifest paths: 0; unindexed official PDF paths: 0; unmanifested sample PDFs outside the official archive: 20.
- Pointer-sized PDF Git blobs: 2,448; official pointer-shaped PDF blobs: 2,428. Raw Git PDF blobs: 267 / 258,143,183 Git-blob bytes, not LFS payload bytes.
- Full LFS payload/hash/path reconciliation remains incomplete; only 31 priority payloads were actually pulled and verified in Actions #756.

### Protected notifications
Notification 121/2026, DGIT(Systems) Notification 3/2026 and Notification 137/2026 remain downloaded in the live manifest with matching Git LFS pointer OID/size. None is in the live queue; none was requeued.

### Coverage status
No subject/year catalogue is declared complete. Highest-value gaps remain the original/as-enacted Income-tax Act 1961 and its amendment history, Income-tax Act 2025 and Rules 1962/2026, year-wise Finance Acts/Bills/memoranda, original GST Acts and amendments, CBIC/customs instruments, treaty texts/protocols, annual forms/schemas, substantive SC/HC/ITAT/CESTAT/GSTAT decisions and complete LFS payload/hash reconciliation.

Detailed current evidence: [061049Z live-first discovery, queue integrity and Actions #756 reconciliation](reports/2026/11/06/061049Z-live-first-discovery-queue-integrity-and-actions-756.md).

---

# Live coverage checkpoint — 6 November 2026, 10:42 IST (05:12 UTC)

## Live-first delta

No newly published official tax-law instrument or substantive tax judgment was verified in the 04:51:39–05:12:10 UTC discovery window. Income Tax e-Filing's latest dated statutory item remains 03-Nov-2026 (Notification 139/2026, already archived). The GST Council What's New page still lists the 57th-meeting recommendations/FAQs as the newest substantive GST items. The Supreme Court Latest Orders page was updated on 06-Nov at approximately 10:26 IST; its 20 visible latest entries contain no identifiable tax, GST, customs or excise matter. The CBIC Tax Information Portal timed out; eGazette remains under its active cooldown. No new queue IDs, PDFs or LFS bytes were added.

## Live archive and path crosswalk

- Manifest: 2,706 records; 2,705 downloaded; one pending; 1,815,976,514 manifest-declared bytes (1,815,154,646 downloaded; 821,868 pending). Pending: Titanium Dioxide Gazette 277401, awaiting first-page identity verification.
- Queue: 438 records, 438 unique IDs, zero duplicates; 291 PDF URLs and 147 metadata-only candidates. The post-update queue blob SHA/size is recorded in the live tree and source registry; queue record count did not change.
- Recursive tree: 4,156 entries, not truncated; 2,715 PDF paths, including 2,428 under `documents/official/`.
- Manifest path crosswalk: 2,695 PDF records plus 11 JSON-schema records; zero manifest paths missing from the tree. Twenty unmanifested PDF paths are sample artifacts outside `documents/official/`; no unindexed official PDF path was found.
- 2,448 PDF Git blobs are pointer-sized (<200 bytes), including all 2,428 official PDF paths and 20 samples. This is pointer shape only, not proof of LFS payload availability.
- 267 non-pointer-sized PDF Git blobs total 258,143,183 Git bytes. These are raw Git objects, not LFS payload bytes.
- Full LFS payload/hash/path reconciliation remains incomplete. Actions #755 actually pulled and verified 31 priority payloads totalling 35,470,260 bytes, with zero priority failures.

## Latest ingestion evidence

[Actions #755](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42163397541) was a successful manual dispatch, not a scheduled event: 50 pages checked, 35 responded, 15 index failures (four GSTAT strict-TLS failures and eleven DGTR node timeouts); zero download attempts, zero failures, zero new PDFs and zero new LFS bytes. It verified 31 existing priority payloads (35,470,260 bytes), with 349 permission skips, 8 source/manual cooldown skips and one per-item retry cooldown. Two constituent mappings and one explicit identity recheck remain pending.

The live manifest summary is timestamped 04:58:42 UTC, while #755's log summary is timestamped 04:51:34 UTC. The counts agree, but no later Actions run appears in the run list; the timestamp-to-run mapping remains unresolved.

## Historical source finding

The official India Code upload-domain route for the Income-tax Act, 1961 yields only a 200-page / 9,633-line amended extract ending mid-section 35AD, with a “Subject to verification and confirmation by the Department” caveat. It is not a complete Act or the original as-enacted text. No raw binary, signature, size, SHA-256, LFS pointer or reproduction permission was verified. Keep both the original-as-enacted and consolidated-text candidates pending.

## Scheduling and source blockers

The repository workflow YAML still declares `21 * * * *` UTC, but the latest scheduled Actions event is #744 at 00:22:56 UTC; the latest workflow runs #754/#755 are manual dispatches. The repository workflow enabled-state API flag is not directly verified. The separate hourly automation is independently confirmed enabled with no end date and is currently in progress.

Runner-reported responding sources: Income Tax e-Filing, CBIC-GST, CBIC Courier, GST Council, DGTR (partial) and SETU-DGTR. Blockers: eGazette cooldown through 07:05:12 UTC; legacy Income Tax host cooldown through 07-Nov 01:47:53 UTC after eleven HTTP 403 responses; one ITR-7 FAQ per-item cooldown; CBIC Tax Information Portal timeout / prior strict-TLS failure; four GSTAT strict-TLS failures; eleven DGTR case-node timeouts; CESTAT CAPTCHA gate. No TLS verification or CAPTCHA bypass was used.

No subject/year catalogue is complete.

---

# Coverage checkpoint — 6 November 2026, 09:45 IST (04:15 UTC)

## Live-first delta

No new statutory instrument or substantive tax-judgment body was added by the latest official-source sweep. The latest completed collector workflow is [Actions #753](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42160765372): 50 official pages checked, 35 responded, 15 index failures (four GSTAT TLS failures and eleven DGTR node timeouts); 16 Supreme Court listing candidates examined; zero new queue IDs or direct Supreme Court PDF URLs. The 05-Nov DGTR T-shaped, CPVC and PTOP publications and the 05-Nov Supreme Court tax/customs/GST orders were already represented in the queue. The 06-Nov Aluminium Wire entry is a hearing schedule, not a new publication.

## Archive and queue snapshot

- Manifest: 2,706 records; 2,705 downloaded; 1 pending; 1,815,976,514 declared bytes (1,815,154,646 downloaded; 821,868 pending). The remaining pending item is Titanium Dioxide Gazette 277401, awaiting first-page identity verification.
- Queue: 438 records, 438 unique IDs, zero duplicates; 291 with PDF URLs and 147 metadata-only; 1,676,839 UTF-8 bytes / 1,675,265 Unicode code points.
- The previous 414-versus-438 discrepancy is resolved: `queue_records`, `queue_count` and `unique_candidate_count` now all equal 438. The serialized queue's byte and code-point audit fields match the live file.
- Actions #753: zero download attempts, zero failures, zero new verified PDFs and zero new LFS bytes. It reverified 31 existing priority LFS objects (35,470,260 actual payload bytes), with zero priority failures. Permission skips: 349; source cooldown skips: 8; per-item retry cooldown skips: 1.
- Notifications 121/2026 and DGIT(Systems) Notification 3/2026 remain verified in the manifest and LFS; neither was requeued. Notification 139/2026 remains archived.
- Notification 137/2026 (G.S.R. 901(E), Income-tax (Seventh Amendment) Rules, 2026, Rule 281A/Form 173A) is already archived as Gazette ID 277288: 2,070,763 bytes, SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`, matching LFS pointer and verified priority payload. The Income Tax portal's 27-Oct listing says “proposed”, but its linked PDF is a final rule-making notification dated 19-Oct. An alternate official e-Filing PDF URL was found; first-page identity matches, but its binary size/hash has not been compared, so the existing eGazette source remains canonical.

## Source availability and blockers

Runner-confirmed responding pages: Income Tax e-Filing, India Code homepage, CBIC-GST, CBIC Courier, GST Council, DGTR/SETU-DGTR and Supreme Court Latest Orders. DGTR is partially reachable: eleven individual catalogue nodes timed out. Four GSTAT endpoints failed strict TLS certificate verification. eGazette was not retried under its active cooldown through 06-Nov 07:05:12 UTC; `www.incometaxindia.gov.in` remains under manual cooldown through 07-Nov 01:47:53 UTC. One ITR-7 FAQ item remains under per-item retry cooldown. CESTAT final-order search remains CAPTCHA-gated. No TLS verification was disabled and no CAPTCHA/cooldown was bypassed.

The ITR-7 FAQ candidate's first-page identity metadata was corrected to the exact printed headings “FAQs on ITR-7” and “POST PROCESSING QUERIES”. Its regression test passed in validation run #134. The next ingestion run respected the per-item cooldown; the FAQ is still pending and is not counted as archived.

## Historical coverage gaps

Still open: original/as-enacted Income-tax Act 1961 and full amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; original GST Acts and post-2017 amendments; CBIC notifications/circulars/orders; treaty texts and protocols; annual forms/instructions/FAQs/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; NAC CAAR/AAAR media rights; and full LFS payload/hash/path reconciliation. No subject/year catalogue is complete.

---

# Coverage checkpoint — 6 November 2026, 07:41 IST (02:11 UTC)

## Live-first delta

No new primary-verified statutory instrument, substantive tax judgment body, queue candidate, verified PDF binary or LFS payload was added in this interval.

The latest directly inspected ingestion workflow is [Actions #745](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42137905714). It completed successfully but performed zero download attempts, verified zero new PDFs and added zero LFS bytes. It reverified 31 existing priority objects (35,470,260 existing bytes), with zero priority identity/media failures. Its run summary was 324 permission skips, 8 source-cooldown skips and 1 per-item retry-cooldown skip.

## Queue-count reconciliation — open discrepancy

The live metadata currently declares 438 candidates (291 with PDF URLs; 147 metadata-only; 1,676,043 UTF-8 bytes / 1,674,469 code points). However:
- the previous 06:13 IST checkpoint reported 439 candidates / 292 PDF URLs / 147 metadata-only;
- the latest nested `latest_queue_integrity_audit` reports 414 queue records but 438 unique candidates, an internally inconsistent relationship;
- the latest manifest `last_run_summary` and `latest_queue_integrity_check` report 438 queued/remaining and 438 unique candidates;
- Actions #745, before the NAC additions, reported 413 remaining.

The raw queue JSON returned its blob SHA but no content through the connected reader, so the actual array could not be independently parsed. **438 is the latest declared count, not a fresh raw-array count.** The next runner must parse the raw file and reconcile all count fields before any queue rewrite.

## Live archive

- Manifest: 2,705 records; 2,704 downloaded; 1 pending (Titanium Dioxide Gazette 277401 awaiting first-page identity).
- Declared bytes: 1,815,294,397 total; 1,814,472,529 downloaded; 821,868 pending.
- Queue blob: `30b73f50cb77d78e2705a632e0c4366f2c350dd1`.
- Manifest blob: `811d5258c957d9de945cba570f8ec65024650d1e`.
- Main at checkpoint start: `afdcb279ade5b9492d3ff3931eac2d6369bbcde9`.

## Publication-source status

Income Tax e-Filing, India Code homepage, CBIC-GST, CBIC Courier, GST Council, DGTR and SETU-DGTR responded during Actions #745; none yielded a new candidate. The 6-Nov DGTR Aluminium Wire oral hearing is based on a 22-Oct notice already queued. Supreme Court tax/customs/GST order listings remain dated/uploaded 5-Nov; sampled candidates are already represented. ITAT cause lists are procedural schedules.

Blockers: four GSTAT strict-TLS failures; CBIC HSN/cess strict-TLS failure; eGazette manual cooldown through 07:05:12 UTC; `www.incometaxindia.gov.in` cooldown through 7-Nov 01:47:53 UTC after 11 HTTP 403 responses; one per-item retry cooldown on `www.incometax.gov.in`; CESTAT CAPTCHA. NAC browser pages responded but runner reachability remains untested.

## Historical priorities

Original Income-tax Act 1961 and amendment chain; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; original GST Acts and amendments; CBIC instruments; treaty texts/protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments; NAC CAAR/AAAR rights review and remaining Annexure C triage; complete LFS payload/hash reconciliation.

No subject/year catalogue is declared complete. Full details: [021100Z live-first discovery and queue-integrity reconciliation](reports/2026/11/06/021100Z-live-first-discovery-queue-integrity-reconciliation.md).

---

# Coverage checkpoint — 6 November 2026, 06:13 IST (00:43:30 UTC)

The live queue at checkpoint start was 413 unique records, not 414 as stated earlier. This update adds 26 NAC candidates, producing 439 unique records (292 with PDF URLs; 147 metadata-only; zero duplicates; 1,678,859 UTF-8 bytes).

NAC Annexure B has 28 rows and 24 unique references after four duplicate rows. Five CAAR rulings were posted 29-Oct-2026; four overlap the catalogue and Sanmina is additional. The 24 catalogue references include 23 CAAR and one KAR/AAAR (GST scope). Total CAAR/AAAR candidates: 25. Annexure C has 25 legal-fora records; one Credence High Court order is queued, 24 remain untriaged. All 25 CAAR/AAAR candidates are terms-review holds; no PDF media retrieved. Credence is marked for Copyright Act s.52(1)(q)(iv), with raw media validation pending.

Manifest 2705 records (2704 downloaded; 1 pending); 1,815,294,397 declared bytes (1,814,472,529 downloaded; 821,868 pending). No new verified PDF or LFS bytes. Actions #745 reverified 31 existing priority objects, 35,470,260 existing bytes.

No subject/year catalogue is complete. Highest-value gaps remain the as-enacted Income-tax Act 1961 and amendment chain; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; GST Acts and CBIC instruments; treaty protocols/effective dates; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT/CAAR decisions; and full LFS reconciliation.

---

## 6 November 2026 — live coverage checkpoint (03:38 IST / 22:08 UTC)

### Current live counts

- Queue: **414 unique candidates**, zero duplicate IDs; 267 have PDF URLs and 147 are metadata-only. Queue UTF-8 size: 1,591,161 bytes; Unicode code points: 1,589,681.
- Manifest: **2,705 records**, 2,704 downloaded and 1 pending; declared bytes 1,815,294,397 (downloaded 1,814,472,529; pending 821,868). The pending record is Titanium Dioxide Gazette 277401, awaiting identity verification.
- No new PDF or LFS payload was added in this checkpoint. Actions #741 verified 31 existing priority LFS payloads; re-verification is not new ingestion.
- Tree audit at start: 4,151 entries, not truncated; 2,714 PDF paths, 2,427 official PDF paths, 2,694 manifest PDF records, zero missing manifest paths, zero unindexed official PDF paths, 20 unmanifested sample paths, 2,447 pointer-shaped paths, and 267 raw Git PDF blobs totalling 258,143,183 bytes. Pointer-shaped paths are not a verified LFS-object count; the full payload/hash/path reconciliation remains incomplete.

### Live-release monitoring

Since the last completed runner discovery in Actions #741 (5 November, 21:36:45 UTC), no new primary-verified statutory instrument or substantive tax judgment body was found. The latest dated Income Tax e-Filing news remains 3 November; the latest visible CBIC notification batch remains 28 October; the latest identified GST Council press release remains the 57th-meeting recommendations dated 8 October. GST Council recommendations remain nonbinding until implemented by operative instruments.

The in-scope Supreme Court tax/customs/GST order-list entries dated/uploaded 5 November are already represented as candidates. Their viewer pages are not direct PDF binaries, so they remain metadata candidates and are not counted as judgments archived.

### Historical backfill additions

- Added `dgtr-pty-rescheduled-oral-hearing-2026-10-23-6-57-2025`: DGTR's official PTY investigation page lists a rescheduling notice published 23 October 2026. The linked one-page PDF text identifies F. No. 6/57/2025-DGTR and moves the oral hearing to 5 November 2026 at 15:00 IST. It is procedural, not a duty-imposition instrument, and the hearing date has passed. The official PDF URL is recorded; no raw binary signature, size, SHA-256 or LFS payload was verified. DGTR prior written reproduction permission remains required.
- Enriched the existing India Code consolidated-text candidate for the Income-tax Act, 1961 with an alternate official upload URL. The extracted text identifies Act No. 43 of 1961, 13 September 1961 and commencement on 1 April 1962, but contains later amendments/omissions and is not the original as-enacted text. Media and reproduction permission remain unverified.

### Source and workflow status

- Actions #741 completed successfully but made zero download attempts: 0 failures, 0 new PDFs, 0 new LFS bytes; 324 permission skips, 8 source cooldown skips, 1 per-item cooldown skip; 31 existing priority payloads passed identity/hash verification.
- Runner #741: 40 official pages checked; one strict-TLS failure at the CBIC HSN/cess explorer. eGazette and the legacy Income Tax headless API were skipped under cooldown. GSTAT's four prior strict-TLS failures were not retested in #741. CESTAT remains CAPTCHA-gated.
- Repository workflow cron: `21 * * * *` UTC. Latest scheduled run in the current 30-run list: #738 (5 November, 18:48:32 UTC). Latest inspected run: #741, manual dispatch. The workflow's enabled-state API flag remains unverified. The separate hourly automation remains enabled with no end date.

### Highest-value remaining gaps

1. Original/as-enacted Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, with amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, particularly 2009–2014.
4. Original CGST, IGST, UTGST and Compensation Acts and post-2017 amendments.
5. CBIC GST, customs and central-excise notifications, circulars, instructions and orders.
6. DTAA/TIEA/MoU treaty texts, protocols and effective-date histories.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. GSTAT E-Journal access and individual judgment indexing.
10. Full LFS payload/hash/path-to-manifest reconciliation and legacy raw-Git PDF review.

**Coverage is not complete. No subject/year catalogue is declared reconciled.**

Detailed checkpoint: [220811Z live-first official release and historical backfill checkpoint](reports/2026/11/06/220811Z-live-first-official-release-and-historical-backfill-checkpoint.md).

---

## 6 November 2026 — live archive and coverage snapshot (02:38 IST / 21:08 UTC)

- Main at audit start: `02e770ae55237b4204850c2f817f9560c35ef776`; recursive tree `a67ff906a4becb9c21377174d39c30f471db84a3`; 4,150 entries; not truncated.
- Manifest: 2,705 records; 2,704 downloaded; 1 pending identity verification; 1,815,294,397 declared bytes (downloaded 1,814,472,529; pending 821,868); blob SHA `fc643178cc8cb8adb3f6d41b9f1155bd9568e69b`. Pending: Titanium Dioxide Gazette 277401.
- Queue: 413 records / 413 unique IDs; 266 PDF URLs / 147 metadata-only; zero duplicate IDs; 1,593,820 UTF-8 bytes (1,592,344 Unicode code points); blob SHA `27e4032a9aed171cebfffeae7e713c588b631605`. Document records unchanged versus the prior checkpoint.
- Tree/media crosswalk: 2,714 PDF paths; 2,427 official paths; 2,694 manifest PDF records; 0 missing manifest paths; 0 unindexed official paths; 20 unmanifested PDF paths; 2,447 pointer-shaped Git blobs (129–133 bytes); 267 raw Git PDF blobs totalling 258,143,183 bytes. This is not a full LFS payload audit.
- Live-first delta since 20:03:06 UTC: 0 new primary-verified statutory instruments, 0 new substantive judgment bodies, 0 new queue IDs, 0 new PDFs and 0 actual LFS bytes.
- Actions #740: 0 attempts, 0 failures, 0 new PDFs/bytes; 324 permission skips; 8 source cooldown skips; 1 item retry cooldown skip; 31 existing priority LFS payloads reverified, 0 failures.
- Official source checks: Income Tax latest dated update 03-Nov; CBIC latest visible notification batch 28-Oct; GST Council latest identified release 08-Oct; Supreme Court discovery examined 16 candidates and added none. Four GSTAT index endpoints and one CBIC HSN/cess endpoint failed strict TLS on the runner.
- Protected LFS pointers re-read from live main: Notification 121/2026 OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` (421,278 bytes); DGIT(Systems) Notification 3/2026 OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` (929,515 bytes). Their 131-byte pointers match, and Actions #740 reverified first-page identity. Neither was requeued.
- Rights review: 324 permission skips. Official Copyright Office and India Code texts identify potential statutory exceptions for Gazette matter other than Acts and judgments/orders unless prohibited; exact scope and host terms still require review. No permission flags changed.
- Historical gaps remain original Income-tax Act 1961/2025 texts and amendment histories, Income-tax Rules 1962/2026, year-wise Finance Acts/Bills, original GST Acts/amendments, CBIC/customs instruments, treaty texts/protocols, annual forms/schemas, substantive court/tribunal judgments, GSTAT E-Journal access and full LFS payload/hash reconciliation.
- No subject/year catalogue is declared complete. Detailed checkpoint: [210800Z live-first official release and integrity audit](reports/2026/11/06/210800Z-live-first-official-release-and-integrity-audit.md).

---

## 6 November 2026 — live archive and coverage snapshot (01:33 IST)

- Main at audit start: `868ae4c7bc62359d362f9584caa861998c1dad08`; recursive tree SHA: `e9a185fac0dfe77b6cb61e36e28069f9036de43f`; 4,148 entries; tree not truncated.
- Manifest: 2,705 records; 2,704 downloaded; 1 pending identity verification; declared bytes 1,815,294,397 (downloaded 1,814,472,529; pending 821,868). Pending: Titanium Dioxide Gazette 277401. Current manifest blob SHA `82b3fcb4693cb39b758c0cc28d3cde4278634e81`; record/media data unchanged from the prior checkpoint, with only summary timestamps/counters updated.
- Queue: 413 records / 413 unique IDs; 266 PDF URLs / 147 metadata-only; zero duplicate IDs; 1,594,123 UTF-8 bytes; queue blob SHA `6e5debd1359b744c1737f992520b3b9b6ddd2f44`.
- Tree/media crosswalk: 2,714 PDF paths; 2,427 official PDF paths; 2,694 manifest PDF records; 0 missing manifest paths; 0 unindexed official PDF paths; 20 unmanifested sample PDFs; 2,447 pointer-sized paths; 267 raw Git PDF blobs totalling 258,143,183 bytes. Full LFS payload/hash reconciliation remains open.
- Live-first discovery since the prior automation check: 0 new primary-verified tax instruments, 0 new substantive tax judgment bodies, 0 new queue IDs, 0 new PDFs and 0 new LFS bytes. Official Income Tax Latest Updates remains dated 03-Nov; CBIC’s latest visible dated batch remains 28-Oct; GST Council’s latest press release remains 08-Oct.
- Actions #739 (manual dispatch) checked 40 official pages, found 0 new candidates and recorded 5 strict-TLS failures (4 GSTAT catalogue endpoints, 1 CBIC HSN/cess explorer). It completed with 0 attempts, 0 failures, 0 new PDFs/bytes; 324 permission skips, 8 source cooldown skips and 1 per-item retry cooldown skip. Its priority-LFS audit verified 31 existing objects, with 1 pending Gazette 277401 and 0 priority media/identity failures.
- Protected pointers re-read from live main: Notification 121/2026 OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` (421,278 bytes); DGIT(Systems) Notification 3/2026 OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` (929,515 bytes); Notification 139/2026 OID `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a` (320,031 bytes). Their live pointer files match; none was requeued.
- New historical source leads: GSTAT’s official E-Journal launch announcement is dated 24-Sep-2026 and says it reports judgments through 31-Aug-2026; CESTAT case-status pages expose Final Order 86223–86232/2026 dated 08-Oct-2026 in Sodexo service-tax matters, but the final-order search is CAPTCHA-gated and no order-body PDF was resolved. Both remain metadata/source leads, not archived judgment bodies.
- Cooldowns/blockers: eGazette until 06-Nov 07:05:12 UTC; legacy Income Tax API until 06-Nov 01:38:15 UTC; GSTAT and CBIC HSN strict-TLS failures; CESTAT CAPTCHA; 324 candidates held by reproduction-permission checks.
- Workflow YAML declares `21 * * * *` UTC, but recent schedule events are sparse (#738 at 18:48 UTC; preceding #720 at 11:05 UTC). The repository workflow’s enabled-state flag was not directly exposed by the connected reader. The separate hourly automation remains enabled with no end date.
- Historical gaps remain original Income-tax Acts/amendment history, Income-tax Rules 1962/2026, annual Finance Acts/Bills, original GST Acts/amendments, CBIC instruments, treaty texts/protocols, annual forms/schemas, substantive SC/HC/ITAT/CESTAT/GSTAT judgments and full LFS reconciliation. No subject/year catalogue is complete.

Detailed report: [200306Z live-first publication and archive audit](reports/2026/11/06/200306Z-live-first-publication-and-archive-audit.md).

---

## 5 November 2026 — live archive and coverage snapshot

## 6 November 2026 — live archive and coverage snapshot (00:36 IST)

- Main at audit start: `ef95b761e2c8dda5bfc9b0de1d6f7488bf27afd3`; recursive tree SHA: `b827d515f70a6f846668302261644638ba18d115`; 4,147 entries; tree not truncated.
- Manifest: 2,705 records; 2,704 downloaded; 1 pending identity verification; declared bytes 1,815,294,397 (downloaded 1,814,472,529; pending 821,868). Pending: Titanium Dioxide Gazette 277401. Manifest SHA `5775ac24a389cff5a9d2777d4b931af684e6b797`; no manifest/media change in this checkpoint.
- Queue: 413 records / 413 unique IDs; 266 PDF URLs / 147 metadata-only; zero duplicate IDs; **1594123 UTF-8 bytes / 1592647 Unicode code points**; updated queue blob `6e5debd1359b744c1737f992520b3b9b6ddd2f44`.
- Full recursive tree crosswalk: 2,714 PDF paths; 2,427 official PDF paths; 2,694 manifest PDF records; 0 missing manifest paths; 0 unindexed official PDF paths; 20 unmanifested sample PDFs. Pointer-sized paths: 2,447. Raw Git PDF blobs: 267, totalling 258,143,183 bytes. Pointer-sized blobs are not proof of available LFS payloads; full LFS payload/hash reconciliation is still open.
- Protected media: Notification 121/2026 and DGIT(Systems) Notification 3/2026 pointers match manifest SHA-256 OIDs and sizes; Actions #736 independently verified their first-page identities. Notification 139/2026's pointer matches the manifest; its 320,031-byte actual LFS upload was recorded in Actions #719. None was requeued.
- New-media delta: **0 verified PDFs / 0 actual LFS bytes**. Latest inspected Actions #736: 0 attempts, 0 failures, 0 new PDFs, 0 new bytes; 31 existing priority PDFs verified, 0 media/identity failures, 2 constituent mappings pending and 1 explicit recheck pending.
- Current source blockers: last runner probe (18:36:41 UTC) checked 40 pages and recorded 5 strict-TLS failures (4 GSTAT, 1 CBIC HSN/cess); legacy Income Tax API cooldown until 01:38:15 UTC; eGazette cooldown until 07:05:12 UTC. CESTAT daily/final order searches remain CAPTCHA-gated.
- The 47-page GST Council 57th-meeting FAQ is nonbinding guidance and already queued; page 32 disclaims legal validity. The 28-Oct CBIC rate-notification batch is already queued; direct media/effective dates remain unverified. The DGTR Aluminium Wire hearing scheduled for 6-Nov is based on a 22-Oct notice already queued.
- Priority historical gaps remain the original Income-tax Act 1961/amendments; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; original GST Acts/amendments; CBIC notifications/circulars/orders; treaties/protocols; annual forms/schemas/validation rules; substantive tax judgments; and full LFS reconciliation. No subject/year catalogue is declared complete.

Latest run report: [research/reports/2026/11/05/190634Z-live-first-official-release-and-tree-audit.md](research/reports/2026/11/05/190634Z-live-first-official-release-and-tree-audit.md).

---


- Manifest: 2,705 records; 2,704 downloaded; 1 pending identity verification; declared bytes 1,815,294,397 (downloaded records 1,814,472,529; pending 821,868); current blob SHA `5775ac24a389cff5a9d2777d4b931af684e6b797`. The 17:43:14 UTC sync corrected paths for two existing Income Tax portal PDFs without changing their byte counts or SHA-256 values; no new media was added.
- Queue: 413 records; 413 unique IDs; 266 PDF URLs; 147 metadata-only candidates; 1,564,039 UTF-8 bytes (1,562,561 Unicode code points); no duplicate IDs; current blob SHA `7886290d7b336893ed3a7857c87ef692cc9d1d5c`.
- Last full recursive main-tree snapshot (17:05:23 UTC; not refreshed in this run): 4,143 entries; 2,714 PDF paths; 2,427 under `documents/official/`; 2,694 manifest PDF records; 0 missing manifest PDF paths; 0 unindexed official PDF paths. Twenty unmanifested PDF paths remain under `samples/`. This is a prior path crosswalk, not a current-tree read or a full LFS payload audit.
- Queue integrity follow-up at 17:54:05 UTC: current queue blob `7886290d7b336893ed3a7857c87ef692cc9d1d5c`; 413 records / 413 unique IDs; 266 PDF URLs / 147 metadata-only; 1,564,039 UTF-8 bytes / 1,562,561 code points. Seventeen in-scope Supreme Court tax/customs/GST order-list candidates, including Diary 57632/2026, are already queued. At 17:39:32 UTC, the Actions bot re-ordered the existing Arjun Flour Mills judgment candidate into the recent-priority position. At 17:48:49 UTC, one metadata-only FADS Form 3 user-manual candidate was added; no direct PDF URL or publication date was resolved. The nested audit and top-level counters now agree after the queue-writer fix.
- Queue writer integrity fix: `scripts/queue_io.py` now refreshes nested queue-audit counts and exact serialized byte/code-point lengths whenever a meaningful queue write occurs; `tests/test_queue_io.py` includes a nested-audit regression test. Push-triggered CI status was not available through the connected status reader at this checkpoint.
- Existing Gazette issue 277559 is archived and its 1,294,625-byte LFS payload was reverified in Actions #733 (SHA-256 `71b19ae6e81b2f077d3b89ebdd40c8be45be7d69eac0bc8fa7a46c2675024572`). First-page identity is issue-level only; Notifications 55/2026 and 56/2026-Central Excise are secondary-reported constituents and have not been independently mapped from the full PDF.
- Supreme Court Latest Orders: 17 in-scope tax/customs/GST order-list candidates were cross-checked and already exist in the queue. Arjun Flour Mills (judgment dated 4 November 2026) is promoted to recent priority; official full-text PDF remains unresolved.
- UTGST commencement is verified from the official India Code consolidated Act: Notification 1/2017-UT Tax (G.S.R. 616(E)) commenced sections 1–5, 17, 21 and 22 on 22 June 2017; Notification 3/2017-UT Tax (G.S.R. 701(E)) commenced sections 6–16, 18–20 and 23–26 on 1 July 2017. Both notifications are already archived. Manifest effective-date fields remain blank pending a successful metadata-only update.
- Actions #733: 0 attempts, 0 failures, 0 new PDFs, 0 new LFS bytes; 324 permission skips, 8 source-cooldown skips, 1 item-retry cooldown skip. The later 17:53:24 UTC runner summary checked 40 pages, queued 0 new candidates and recorded 5 strict-TLS failures (4 GSTAT endpoints, 1 CBIC HSN/cess explorer).
- `eval/results/integrity.json` at 17:43:48 UTC reports 2,704 manifest records hash-checked (`full_hash: true`), 2,493 LFS-tracked files and 0 pointer-only documents; status is `warn` because one pending manifest file is on disk and 278 archived documents are not in the search index. These are the local integrity report's figures; the recursive tree snapshot above is older and does not replace a fresh tree audit.
- Historical coverage remains incomplete: original Income-tax Act 1961/2025 texts and amendment history; Finance Acts/Bills; Income-tax Rules; GST Acts/amendments; CBIC/customs/central-excise instruments; treaty protocols; annual forms/schemas; substantive tribunal/court judgments; full LFS payload/hash audit.

Detailed checkpoint: [research/reports/2026/11/05/170523Z-live-first-tax-order-and-utgst-commencement-reconciliation.md](research/reports/2026/11/05/170523Z-live-first-tax-order-and-utgst-commencement-reconciliation.md).

---

## Live coverage checkpoint — 5 November 2026, 19:36 IST / 14:06 UTC

### Current live manifest and queue
- Main at checkpoint start: `dc81d82bc290fa17e7f2f4229502cff3b52828c8`; current recursive tree was not re-enumerated through the connected GitHub read actions.
- Manifest: 2705 records; 2704 downloaded; 1 pending; 1,815,294,397 declared bytes. The pending record is Titanium Dioxide Gazette 277401 (821,868 declared bytes), awaiting first-page identity verification.
- Queue: 410 unique IDs; 265 with PDF URLs; 145 without PDF URLs. UTF-8 byte and Unicode code-point counters are corrected separately.
- Last known recursive tree snapshot: 12:42:28 UTC, tree `65f58ef9599a9f7d3571cbd61cbe3d8062f9ff10`, 4,140 entries and 2,714 PDF paths; zero unindexed official PDF paths, 20 unmanifested PDFs under `samples/`. This is a prior snapshot, not a fresh audit of the current main.
- The manifest's last-run summary is stale at 13:22:37 UTC and reports 409 queued; the live queue has 410. No manifest-only summary was fabricated.

### Live case-law discovery (metadata only)
- Official [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) now lists **Pr. Commissioner of Income Tax v. PowSol Advisoors Ltd.**, Diary 52259/2024, order date 05-Nov-2026, uploaded 18:29:31 IST. It is already queued. The [official viewer](https://www.sci.gov.in/view-pdf/?diary_no=522592024&type=o&order_date=2026-11-05&from=latest_judgements_order) rendered an HTML shell and exposed no PDF/order body.
- 16 tax-relevant Supreme Court order-list candidates dated 03–05 Nov are already in the queue; 64 Supreme Court candidate records exist overall. These are metadata-only, not verified substantive judgments.
- Official [Delhi High Court pronouncements](https://www.delhihighcourt.nic.in/web/announcements) list a 05-Nov combined schedule (681.41 KB), not an individually identified judgment. ITAT 05-Nov cause/pronouncement lists are procedural listings.
- GSTAT's BharatKosh payment circular is shown on the homepage as dated 03-Nov; attachment/date reconciliation remains unresolved. Four GSTAT catalogue endpoints failed strict TLS from the runner. CESTAT case-law search remains CAPTCHA-gated.

### Current official-source observations
- Income Tax e-Filing Latest News remains dated 03-Nov; Notification 139/2026 is downloaded.
- CBIC Tax Information Portal's latest visible dated batch remains 28-Oct (09/2026-Central Tax (Rate), 10/2026-Central/Integrated/UT Tax (Rate)). The direct portal timed out; runner HSN explorer failed strict TLS.
- GST Council's latest visible press release remains the 57th-meeting recommendations dated 08-Oct, nonbinding until implemented.
- Secondary-only SCMTR leads (Circular 47/2026-Customs and Notification 90/2026-Customs (N.T.), reportedly 01-Nov) remain unverified. The candidate official CBIC view-pdf URL for Circular 47 timed out; no primary binary was obtained.
- eGazette and Income Tax legacy API cooldowns were respected; no TLS checks were disabled.

### Media delta
- New verified PDFs this checkpoint: **0**.
- Actual new LFS bytes: **0**.
- Last verified addition: Notification 139/2026, 320,031 bytes, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`.
- Notification 121/2026 (421,278 bytes) and DGIT(Systems) Notification 3/2026 (929,515 bytes) remain downloaded and pointer-matched; neither is in the queue.
- No subject/year coverage family is declared complete.

### Historical coverage gaps
1. Original Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda; six 2009–2013 direct-tax/Bill items remain rights-held.
4. Original GST Acts and post-2017 amendments.
5. CBIC notifications, circulars, orders and customs instruments.
6. DTAA/TIEA/MoU texts and protocol/effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders, subject to source terms.
9. Reconcile the full LFS payload/hash/path crosswalk; pointer-sized path counts are not an LFS object count.

Detailed report: [research/reports/2026/11/05/140600Z-live-first-supreme-court-orders-and-archive-reconciliation.md](research/reports/2026/11/05/140600Z-live-first-supreme-court-orders-and-archive-reconciliation.md).

## Live coverage checkpoint — 5 November 2026, 18:12 IST

### Current catalogue/media crosswalk
- Main at read: `cab2c80099935fb20d7010e32caa3de2de2a669c`; tree `65f58ef9599a9f7d3571cbd61cbe3d8062f9ff10` (4,140 entries, untruncated).
- Manifest: 2,705 records; 2,704 downloaded; 1 pending; 1,815,294,397 declared bytes. Queue: 397 unique IDs, 255 with PDF URLs, 142 without.
- 2,694 manifest PDF records all have matching tree paths. No unindexed PDF paths remain under `documents/official/`. Twenty additional unmanifested PDFs are under `samples/` and are not official archive coverage.
- Tree has 2,714 PDF paths: 2,447 pointer-sized Git blobs and 267 raw Git PDF blobs totalling 258,143,183 Git-blob bytes. Pointer-sized path counts are not a verified LFS object count; raw Git bytes are not LFS payload bytes. Full payload/hash reconciliation remains incomplete.

### New case-law discovery (metadata only)
- Actions #722 added 14 Supreme Court order-list candidates from the official Latest Orders catalogue. Viewer links are HTML; no direct PDF URL or actual order binary was verified. They remain candidates, not verified substantive judgments.
- Actions #723 found no additional portal candidates. ITAT 5 November cause/pronouncement lists remain procedural listings, not individual judgments. GSTAT E-Journal currently reports judgments through 31 August; four GSTAT catalogue endpoints failed strict TLS from the runner.

### GST commencement metadata rechecked
| Act | Act number | Enactment | Commencement confirmed in this recheck |
|---|---:|---|---|
| Central Goods and Services Tax Act, 2017 | 12 | 12 April 2017 | 22 June 2017 for sections 1–5, 10, 22–30, 139, 146, 164; 1 July 2017 for remaining specified provisions (G.S.R. 605(E), 658(E)) |
| Integrated Goods and Services Tax Act, 2017 | 13 | 12 April 2017 | 22 June 2017 for sections 1–3, 14, 20, 22; 1 July 2017 for sections 4–13, 16–19, 21, 23–25 (G.S.R. 603(E), 662(E)) |
| Goods and Services Tax (Compensation to States) Act, 2017 | 15 | 12 April 2017 | All provisions from 1 July 2017 (G.S.R. 700(E)) |
| Union Territory Goods and Services Tax Act, 2017 | 14 | 12 April 2017 | Unresolved from an official source in this run; do not infer |

These are metadata findings only. India Code reproduction terms remain under review; no binary PDF was downloaded or added to LFS in this check.

### Highest-value unresolved coverage
1. Income-tax Act, 1961 as enacted and complete amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules 1962/2026 with all amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda; six 2009–2013 direct-tax/Bill components remain rights-held.
4. Original GST Acts, UTGST commencement evidence and post-2017 amendment history.
5. CBIC notifications, circulars, orders and customs instruments.
6. DTAA/TIEA/MoU treaty texts and protocols with effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

**No subject/year catalogue is declared complete.**

## Coverage checkpoint — 5 November 2026, 13:37 IST / 08:07 UTC

### Live-first discovery since 07:05:12 UTC

- New primary-verified tax-law instruments: **0**.
- New individually verified substantive tax judgments: **0**.
- New queue IDs: **0**; existing candidates enriched in this interval: **0**.
- Income Tax e-Filing Latest News was opened successfully. Latest dated item remains **03-Nov-2026**: CBDT Notification 139/2026, dated 30-Oct-2026, G.S.R. 961(E), Income-tax (Eighth Amendment) Rules, 2026, Rule 189A and Form 112A. The 27-Oct card labelled “proposed” links to the already-archived Notification 137/2026; it is not a separate draft.
- CBIC Tax Information Portal search result continues to show **28-Oct-2026** as its latest dated batch, including 09/2026 and 10/2026 Central Tax (Rate) counterparts; direct open timed out.
- CBIC homepage search index still lists the Draft Warehousing Operations Regulations, 2026. This was already in source-registry `pending_scope_review`; secondary sources report a 21-Sep-2026 letter date, which remains secondary-only. The draft is not enacted or in force.
- eGazette homepage search result shows recent Extraordinary Gazette rows through 03-Nov-2026, none tax-specific. Existing Gazette 277668 (04-Nov) remains queued; its exact official PDF URL was resolved earlier, but binary/first-page identity and reproduction basis remain unverified under active cooldown.
- GST Council's Press Release page opened successfully; latest visible recommendation is for the 57th meeting dated 08-Oct-2026. Recommendations remain nonbinding until implemented.
- ITAT's 05-Nov revised cause lists and 03–05-Nov pronouncement list are procedural listings, not individual judgments.
- Delhi High Court's Latest Judgments page confirms CUSAA 92/2025 dated 04-Nov-2026, already metadata-only. Court terms restrict systematic electronic database storage without permission.
- No new substantive Supreme Court, ITAT, CESTAT or GSTAT tax judgment was individually verified.

### Current archive snapshot (live manifest/queue blobs parsed)

- Queue: **384 unique** candidates; 256 with PDF URLs, 128 without.
- Manifest: **2,704** records; 2,703 downloaded; 1 pending.
- Manifest-declared total: **1,814,974,366 bytes**.
- Downloaded-record declared bytes: **1,814,152,498**.
- Pending manifest record: Titanium Dioxide Gazette 277401; first-page identity remains unresolved.
- New verified PDFs: **0**; actual new LFS bytes: **0**; attempts: **0**; failures: **0**.

### Latest runner evidence

The latest manifest summary is timestamped 07:42:02 UTC: 384 queued, zero attempts, zero new files/bytes, zero failures, 8 source-cooldown skips, 8 manual cooldown skips and 313 permission skips. The portal discovery summary at 07:41:48 UTC checked 40 pages, found zero new candidates and recorded four GSTAT strict-TLS handshake failures. The Income Tax headless API was skipped under cooldown until 06-Nov-2026 01:38:15 UTC. eGazette cooldown remains until 06-Nov-2026 07:05:12 UTC. TLS verification remained enabled.

### Protected LFS pointer rechecks

- Notification 121/2026: live 131-byte pointer, OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, payload size 421,278 bytes.
- DGIT(Systems) Notification 3/2026: live 131-byte pointer, OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, payload size 929,515 bytes.
- Finance Act 2025: live 132-byte pointer, OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`, payload size 1,280,178 bytes.

All three pointer OIDs and sizes match the live manifest. These are pointer checks in this run, not fresh payload downloads. Actions #712 previously reverified 30 priority payloads totalling 34,807,855 existing bytes; no new LFS bytes were added.

### Historical coverage

No historical candidates were added. The six 2009–2013 Finance Bill/direct-tax components remain rights-held. Highest-value gaps remain the original Income-tax Act 1961 and amendments; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; GST Acts/amendments; CBIC instruments; treaties; annual forms/schemas; substantive court/tribunal decisions; and 278 archived-but-unindexed records from the last stored integrity snapshot. No subject/year family is complete.

The last full recursive tree audit remains 04-Nov-2026 17:11:19 UTC: 4,119 entries and 2,713 PDF paths, untruncated. A fresh tree SHA/count could not be obtained through the connected GitHub read actions in this run.

### Scheduling

The separate hourly automation was privately checked and remains enabled, with no end date. Repository workflow YAML still declares `21 * * * *` UTC; the workflow enabled-state API flag remains unverified. Actions #712 is the latest inspectable run in this pass and was manual, not scheduled.

Detailed report: [080750Z live-first discovery and archive integrity](reports/2026/11/05/080750Z-live-first-official-discovery-and-archive-integrity.md).

# Coverage checkpoint — 5 November 2026, 12:35 IST / 07:05 UTC

## Live-first source and archive delta

- Discovery window: 06:07–07:05 UTC.
- New primary-verified tax-law instruments: 0.
- New substantive tax judgments: 0.
- New queue IDs: 0.
- Existing Gazette candidate CG-DL-E-04112026-277668 enriched with exact official eGazette PDF URL `https://egazette.gov.in/WriteReadData/2026/277668.pdf`; direct fetch timed out, no binary/first-page identity.
- Secondary index reports Notification 141/2026 / S.O. 6016(E), but that remains secondary-only. Do not populate primary instrument number, issue date, effective date or legal classification from it.
- eGazette About Us states the Controller of Publications holds copyright. Copyright Act s.52(1)(q)(i) is a possible exception for non-Act Official Gazette matter, but the item remains terms_review_pending until its first page and Act-exclusion are verified. A 24-hour manual eGazette source cooldown runs until 2026-11-06T07:05:12Z.
- GSTAT Latest Updates table lists BharatKosh payment circular and bench-reconstitution notice dated 04-Nov-2026; homepage cards show 03-Nov and 01-Aug. Both candidates were already queued. No attachment or first-page identity was retrieved; runner-side GSTAT catalogue paths failed strict TLS.

## Current queue and archive

- Queue: 384 unique candidates; 256 with PDF URLs; 128 without.
- Manifest: 2,704 records; 2,703 downloaded; 1 pending.
- Manifest-declared total: 1,814,974,366 bytes; downloaded-record declared total: 1,814,152,498 bytes.
- New verified PDFs: 0; actual new LFS bytes: 0; attempts by this orchestration: 0; failures: 0.
- Pending manifest record: Titanium Dioxide Gazette 277401, awaiting first-page identity.
- Latest stored full LFS snapshot: 2,492 tracked objects; 2,703 manifest documents hash-checked; full_hash=true; 278 archived-but-unindexed. This snapshot is not a fresh full LFS run in this interval.
- Live protected pointers re-read: Notification 121/2026 (131 bytes), DGIT(Systems) Notification 3/2026 (131 bytes), Finance Act 2025 (132 bytes); OIDs/sizes match their manifest declarations. Actions #712 reverified their payloads/priority media.

## Latest runner evidence

Actions #712 was a manual dispatch: 0 download attempts, 0 failures, 0 new PDFs, 0 new LFS bytes; 310 permission skips; 10 item cooldown skips; 30 existing priority PDFs verified; 34,807,855 existing payload bytes reverified; 2 mappings pending; 1 identity recheck pending.

The later 06:48:14Z portal discovery summary checked 40 pages, added 0 candidates and recorded four GSTAT strict-TLS failures. It skipped the headless Income Tax API under the existing www.incometaxindia.gov.in cooldown. The 06:48:26Z manifest summary records 0 attempts/failures/new files/bytes, 312 permission skips and 10 item cooldown skips.

## Official source status

- Income Tax: latest dated e-Filing update 03-Nov-2026; Notification 139/2026 (G.S.R. 961(E), 30-Oct) remains queued and unarchived. Next item retry: 2026-11-05T10:33:31Z.
- CBIC: latest confirmed dated Tax Information Portal batch 28-Oct-2026; Circular 47/2026-Customs official endpoint timed out.
- GST Council: 57th-meeting recommendations 08-Oct-2026 remain latest visible; nonbinding until implemented.
- DGTR/SETU: 02–04 Nov existing procedural/finding records remain queued; 07–08 Nov hearing events excluded as future events.
- Supreme Court: Latest Orders endpoint returned "No records found"; this is a source-response observation, not proof no judgments exist.
- Delhi High Court: CUSAA 92/2025 dated 04-Nov remains metadata-only under Court terms; no judgment PDF fetched.
- ITAT: cause lists/pronouncement schedules only; no new individual judgment body verified.
- GSTAT: official Latest Updates table searchable, but direct details time out and four runner catalogue endpoints fail strict TLS.
- CESTAT: CAPTCHA-gated; no bypass.
- India Code/MEA: no new tax Act, treaty or protocol verified.

## Historical coverage gaps

No historical candidate was added this interval. The six 2009–2013 Finance Bill/direct-tax items remain rights-held. Priority gaps remain the Income-tax Act 1961 original text and amendments; Income-tax Act 2025 and Rules 1962/2026; Finance Acts/Bills by year; original GST Acts and amendments; CBIC circulars/orders; treaty texts/protocols; annual forms/schemas; substantive court/tribunal judgments; and 278 archived-but-unindexed records. No subject/year catalogue is complete.

---
## Previous coverage checkpoint (superseded)


## Live-first source and archive reconciliation

- Discovery interval 05:04–06:07 UTC: no new primary-verified tax-law instrument, individually verified substantive tax judgment, queue ID or PDF media.
- Actions #712 (manual dispatch) checked 40 portal pages; 0 download attempts, 0 failures, 0 new verified PDFs, 0 new LFS bytes; 310 permission skips; 10 per-item cooldown skips; 30 existing priority PDFs verified; 34,807,855 existing payload bytes reverified. The last figure is not new upload volume.
- Four GSTAT endpoints failed strict TLS handshake. Ten per-item cooldown skips involved eGazette and Income Tax. No TLS verification was disabled.
- Live tree at start: 4,134 entries, recursive response untruncated. Queue: 382 unique (253 with PDF URLs / 129 without). Manifest: 2,704 records, 2,703 downloaded, 1 pending, 1,814,974,366 declared bytes.
- Pending Titanium Dioxide Gazette 277401 remains identity-unverified; 821,868 declared bytes are not counted as downloaded.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 were reverified in Actions #712; neither was requeued.

## Finance Act, 2025 — archive status correction

The 11:05 IST checkpoint incorrectly stated that the Finance Act, 2025 was not yet committed to LFS. The live manifest and tree show the existing record is downloaded and the LFS pointer is present:

- Gazette ID CG-DL-E-29032025-262125; Act No. 7 of 2025; published 29-Mar-2025.
- Path: `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf`.
- Actual payload: 1,280,178 bytes; SHA-256/LFS OID: `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`.
- LFS pointer file: 132 bytes; payload size matches.
- Source registry records strict-TLS materialized-binary verification at 24-Oct-2026 18:36:26 UTC; Actions #712 reverified the materialized LFS payload and first page at 05-Nov 05:40:36 UTC.
- The separate 05-Nov 05:34 UTC sandbox retrieval reported use of `-k`; it is rejected and not relied upon. It did not change the repository and does not invalidate the earlier strict-TLS verification.

An official Income Tax Department-hosted alternate PDF was found at https://incometaxindia.gov.in/Documents/Act/Finance-Act-2025.pdf. Its official PDF text view confirms the same Gazette ID and Act identity. It has not been binary-downloaded or runner-TLS-verified. The official Department disclaimer prohibits commercial use of website content without written permission; keep it metadata-only until rights are cleared.

## Historical coverage

No new historical candidate was added in this interval. The six 2009–2013 Finance Bill/direct-tax components remain rights-held. Major gaps remain the original Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; original GST Acts and amendments; CBIC notifications/circulars/orders; treaty texts/protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments; and 278 archived-but-unindexed documents.

No subject/year catalogue is declared complete. The backfill plan remains unchanged because no historical catalogue addition was verified.

[Full run report](reports/2026/11/05/060716Z-live-first-discovery-and-finance-act-2025-archive-reconciliation.md)

---

# Coverage checkpoint — 5 November 2026, 10:34 IST

## Live-first source and media audit

- Discovery interval 04:37:44Z–05:04Z: no new primary-verified tax-law instrument, individually verified substantive tax judgment, queue ID, or PDF media.
- Income Tax Latest News remains dated 03-Nov-2026 (Notification 139/2026, dated 30-Oct). Its cooldown expires 05-Nov 10:33:31Z (16:03:31 IST); no premature retry was attempted.
- CBIC Tax Information Portal latest visible dated batch remains 28-Oct-2026. Circular 47/2026-Customs remains unresolved from the prior checkpoint.
- GST Council latest visible press release remains 08-Oct-2026; recommendations are nonbinding until implemented. GSTAT public announcements currently advertise an e-Journal covering judgments through 31-Aug-2026; individual judgment media was not identified.
- DGTR SETU shows four existing 04-Nov records. Future-dated 07–08 Nov rows were not treated as already published. The records remain procedural/finding material and are not automatically customs-duty notifications.
- ITAT's 05-Nov entries are revised cause lists and pronouncement schedules. Supreme Court visible 04-Nov updates are procedural; no new substantive tax judgment was individually verified. CESTAT 05-Nov display-board content is court activity, not a judgment.
- eGazette's latest visible Extraordinary Gazette row in this check was a 03-Nov Ministry of Railways publication, not tax.
- Actions #710: 40 pages checked; 0 new candidates; 0 attempts; 0 failures; 0 new verified PDFs; 0 new LFS bytes; 10 item cooldown skips. Four GSTAT pages and one CBIC HSN/cess page failed strict TLS. Income Tax headless API returned an empty response and was skipped under an active cooldown.
- Actions #710 priority check: 30 existing PDFs verified; 34,807,855 existing payload bytes reverified; 0 priority media/first-page failures; 2 constituent mappings and 1 explicit recheck remain pending.
- Current tree: 4,132 entries, untruncated. Queue summary: 382 unique (253 with PDF URLs / 129 without). Manifest summary: 2,704 records, 2,703 downloaded, 1 pending, 1,814,974,366 declared bytes. The large queue/manifest bodies were not returned by the reader; counts are carried from the latest committed summary and diff, not a fresh full parse.
- Pending Titanium Dioxide Gazette 277401 pointer exists (131 bytes; OID 0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84; declared payload 821,868 bytes) but identity remains unverified; do not count it as archived.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded; pointers match the manifest and Actions #710 reverified payload/first-page identity.
- Latest recorded integrity snapshot (04:38:22Z): 2,492 LFS-tracked objects, 2,703 manifest documents, 2,703 hash-checked, full_hash=true, 278 archived-but-unindexed, one pending manifest path on disk. This is a stored snapshot, not a newly rerun full audit.
- Historical gaps remain: Income-tax Act 1961/as-enacted amendments; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; original GST Acts and amendments; CBIC circulars/orders; treaties/protocols; annual forms/schemas; substantive court/tribunal decisions. Six 2009–2013 Finance Bill components remain rights-held.
- No subject/year catalogue is declared complete.

[Full run report](research/reports/2026/11/05/0504Z-live-first-publication-and-actions-710-audit.md)

---
# Coverage checkpoint — 5 November 2026, 09:37 IST

## Current live-first coverage delta

- Discovery interval 03:29:08–04:07:03 UTC: no new primary-verified tax-law instrument, individually verified substantive tax judgment, queue ID or PDF media.
- Official Income Tax Latest News remains dated 03-Nov-2026 (Notification 139/2026, G.S.R. 961(E), dated 30-Oct). The four-page PDF's separate verification record is 320,031 bytes with SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`; it is not in the LFS archive or downloaded manifest. Its cooldown expires 05-Nov 10:33:31 UTC.
- CBIC Tax Information Portal's latest dated batch remains 28-Oct-2026. Circular 47/2026-Customs remains unverified because its candidate official PDF endpoint timed out.
- GST Council's latest press release is the 57th-meeting recommendations dated 08-Oct-2026; recommendations are not operative law until implemented. The Consultant Grade-1 vacancy circular remains scope-review only: first-page identity is unverified and reproduction permission is required.
- DGTR/SETU 02–04 Nov entries remain existing procedural/finding candidates; no later publication date was verified. The 05-Nov Delhi High Court pronouncement page is a daily listing, not an identified tax judgment; no PDF was fetched. No new substantive Supreme Court/ITAT judgment was verified.
- eGazette targeted search found no 05-Nov Ministry of Finance tax publication. GSTAT's four runner-side TLS handshake failures remain unresolved; TLS verification was not weakened.
- Actions #708: 1 download attempt, 1 failure (Income Tax headless API empty response), 0 new verified PDFs, 0 new LFS bytes; 310 permission skips, 9 item cooldown skips; priority LFS check passed for 30 existing PDFs / 34,807,855 existing payload bytes (not new uploads). Final reporting correctly failed on the retrieval failure.
- Validation Actions #126: 247 tests passed, 0 failures, 27 skipped. This does not change the failed ingestion outcome.
- Queue's last committed summary: 382 unique records (253 with PDF URLs, 129 without). Manifest's last committed counts: 2,704 records, 2,703 downloaded, 1 pending, 1,814,974,366 declared bytes. Current blob SHAs were fetched, but the connector returned empty content for the large JSON files; these counts are carried forward from the latest committed summary/diff, not freshly parsed from the full JSON bodies.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded under the last verified manifest/pointer checks; neither was requeued.
- The latest full LFS audit remains 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed records. Last tree audit reported 2,713 PDF paths; 267 legacy raw Git PDF blobs total 258,143,183 Git blob bytes and are not LFS payload bytes. Full pointer/payload/hash/manifest reconciliation remains incomplete.
- Historical gaps remain: Income-tax Act 1961/as-enacted amendments; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; original GST Acts and amendments; CBIC circulars/orders; treaties/protocols; annual forms/schemas; substantive court/tribunal judgments. Six 2009–2013 Finance Bill components remain rights-held. GST Council reproduction rights are unresolved; legacy permission labels are not proof of authorization.
- No subject/year catalogue is declared complete.

[Full run report](research/reports/2026/11/05/093700IST-live-first-discovery-and-actions-708-audit.md)

---

# Coverage checkpoint — 5 November 2026, 06:42 IST

## Current live-first coverage delta

- No new primary-verified tax-law instrument, substantive tax judgment, queue ID or PDF media was added in this interval.
- Income Tax Latest News remains dated 03-Nov (Notification 139/2026, G.S.R. 961(E), dated 30-Oct). Its official PDF text is verified, and a separate binary verification record exists (320,031 bytes; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`), but no repository LFS pointer or manifest record exists. The 24-hour retry expires 05-Nov 10:33:31 UTC.
- CBIC's latest dated Tax Information Portal batch remains 28-Oct. The exact official Circular 47/2026-Customs URL timed out; its identity and operative text remain unverified.
- eGazette 277657 remains a secondary-only lead with primary PDF retrieval unresolved; 277668 remains title/instrument-identity unresolved. Gazette 277574 is already archived; its 131-byte pointer OID/size matches the manifest.
- DGTR's 05-Nov Polyester Textured Yarn and 06-Nov Aluminium Wire entries are hearing events, not newly published legal instruments. The PTY rescheduling PDF is dated 23-Oct; the Aluminium Wire case page's latest hearing row is dated 22-Oct. No new DGTR candidate was queued.
- Delhi High Court's 05-Nov pronouncement index is a daily listing (681.41 KB), not an individually identified tax judgment. No PDF was fetched. CUSAA 92/2025 remains metadata-only. ITAT current entries are procedural schedules; no new substantive order was verified.
- GST Council's 57th-meeting recommendations dated 08-Oct remain nonbinding until implemented. Supreme Court latest-orders discovery produced no new substantive tax judgment.
- Actions #703 manual: 0 attempts, 0 failures, 0 new PDFs, 0 new LFS bytes; 309 permission skips, 9 item cooldown skips; 30 existing priority PDFs reverified (34,807,855 existing bytes), zero priority media failures. Runner failures: four GSTAT strict-TLS and three DGTR timeouts, plus one separate ITD headless empty response.
- Queue: 380 unique (251 PDF URLs, 129 without). Manifest: 2,704 records, 2,703 downloaded, 1 pending, 1,814,974,366 declared bytes. The pending record remains Titanium Dioxide Gazette 277401, identity-unverified. The manifest's embedded summary remains stale; it was not changed cosmetically.
- Tree: 4,125 entries, untruncated; 2,713 PDF paths, 2,446 pointer-sized blobs, 267 non-pointer-sized raw Git PDF blobs totalling 258,143,183 Git blob bytes. These are not LFS payload bytes. Full LFS/path/manifest reconciliation remains incomplete (last full audit: 2,490 tracked objects, 80 hashes checked, 278 archived-but-unindexed).
- Historical gaps remain: original Income-tax Act 1961/amendments; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; original GST Acts and amendments; CBIC instruments; treaties/protocols; annual forms/schemas; substantive court/tribunal decisions. Six 2009–2013 Finance Bill components remain rights-held. No subject/year family is complete.

[Full run report](research/reports/2026/11/05/011200Z-live-first-discovery-and-actions-703-audit.md)

---

# Coverage checkpoint — 5 November 2026, 04:40 IST

## Current live-first coverage delta

- No new primary-verified tax-law instrument, substantive tax judgment, queue ID or PDF media was added.
- Income Tax Latest News remains dated 03-Nov (Notification 139/2026, G.S.R. 961(E), dated 30-Oct); CBIC latest dated batch remains 28-Oct; GST Council latest press release remains the 57th-meeting recommendations dated 08-Oct (nonbinding until implemented).
- DGTR SETU confirms existing 04-Nov Caprolactam, Soda Ash and Pentaerythritol entries and Copper Tubes/Pipes extension; Copolymer Polyol is dated 02-Nov. These are already queued and are not operative customs-duty imposition notifications.
- Delhi High Court's 04-Nov CUSAA 92/2025 listing remains metadata-only due Court terms requiring prior permission for systematic storage/reproduction. ITAT current items are procedural lists; no new substantive order verified.
- Queue: 380 unique records (251 PDF URLs, 129 without); latest queue-side discovery at 04-Nov 22:37:42 UTC checked 40 pages, added 0 candidates and recorded 7 failures (4 GSTAT TLS, 3 DGTR timeouts).
- Manifest: 2,704 records, 2,703 downloaded, 1 pending; 1,814,974,366 declared bytes. Pending Titanium Dioxide Gazette 277401 remains identity-unverified. Embedded summary is stale and was not rewritten cosmetically.
- Actions #699 scheduled: 0 attempts, 0 failures, 0 new PDFs, 0 new LFS bytes; 309 permission skips, 9 per-item cooldown skips; 30 existing priority PDFs reverified (34,807,855 existing bytes), zero media failures.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded; exact pointer OID/size match and actual payloads were reverified in #699.
- Notification 139/2026 remains pending LFS ingestion/pointer validation until its 05-Nov 10:33:31 UTC retry window.
- Historical coverage remains **incomplete**: original Income-tax Acts/amendments, Income-tax Rules 1962/2026, year-wise Finance Acts/Bills/memoranda, original GST Acts/amendments, CBIC instruments, treaty texts, annual forms/schemas/validation rules and substantive court/tribunal decisions remain open. Full LFS pointer/payload/hash/manifest reconciliation is also incomplete.

[Full run report](research/reports/2026/11/05/044032IST-live-first-official-release-and-archive-integrity.md)

---

# Coverage checkpoint — 5 November 2026, 02:41 IST

## Current live-first coverage delta

- No new primary-verified tax-law instrument or substantive tax judgment was found in this interval. No new PDF queue IDs or media were added.
- Income Tax portal guidance was refreshed: Form 3 under FADS 2026 is now shown as available online; its Rule 7 user manual is HTML-only. The integrated payment module homepage announcement is also metadata-only. Neither has a displayed publication date or static PDF attachment; neither is a new statutory instrument.
- Notification 139/2026 remains the latest dated Income Tax item (30-Oct instrument, shown in 03-Nov Latest Updates) and remains queued, not archived.
- DGTR SETU's 04-Nov entries and Copolymer Polyol (02-Nov) are already queued; preserve procedural/finding classification. GST Council 57th-meeting recommendations (08-Oct) remain nonbinding until implemented.
- Supreme Court 05-Nov material is cause-list/index only; ITAT current material is cause/pronouncement schedules. The earlier DHC CUSAA 92/2025 lead remains metadata-only under the Court's stated storage/reproduction restrictions.
- CBIC Tax Information Portal direct open timed out; last confirmed dated batch is 28-Oct. GSTAT runner endpoints have four strict-TLS certificate failures; CESTAT search is CAPTCHA-gated. No bypass.
- Actions #697: 0 attempts, 0 failures, 0 new PDFs, 0 new LFS bytes; 309 permission skips, 9 per-item cooldown skips; 30 existing priority payloads reverified (34,807,855 bytes), zero media failures.
- Current live archive: 2,704 manifest records; 2,703 downloaded; one pending; 1,814,974,366 manifest-declared bytes. Queue: 380 unique records (251 with PDF URLs, 129 without).
- Current PDF tree: 2,713 paths; 267 legacy raw Git PDF blobs totalling 258,143,183 Git blob bytes. The full LFS pointer/payload SHA-256/path-to-manifest crosswalk remains incomplete.
- Historical coverage is **not complete**. Outstanding families remain original Income-tax Act 1961 and amendment history, Income-tax Act 2025/Rules 1962 and 2026, year-wise Finance Acts/Bills/memoranda, original GST Acts and amendments, CBIC instruments, treaty primary texts, annual forms/schemas/validation rules, and substantive court/tribunal decisions subject to source permissions.

[Full run report](research/reports/2026/11/05/021141Z-live-first-official-release-and-fads-guidance-reconciliation.md)

---

# Coverage checkpoint — 4 November 2026, 22:41 IST

## Current live-first coverage delta

- Current source sweep found no new primary-verified tax-law instrument or substantive judgment and added no queue IDs.
- Official DGTR SETU currently displays four 4-November 2026 entries already represented in the queue (Caprolactam, Soda Ash, Pentaerythritol, Copper Tubes/Pipes) plus Copolymer Polyol dated 2-November. Preserve their procedural/finding classifications; none is an operative duty-imposition notification. DGTR reproduction permission remains required.
- Gazette 277668 is a metadata-only official listing; Gazette 277657 is still a secondary-index lead with the official PDF retrieval timed out. Do not treat either as archived.
- Actions #692: 0 attempts, 0 failures, 0 new PDFs, 0 new LFS bytes; 30 existing priority payloads reverified (34,807,855 bytes), zero media failures.
- Current live archive: 2,704 manifest records; 2,703 downloaded; one pending; 1,814,974,366 manifest-declared bytes. Current queue: 374 unique records (251 PDF URLs, 123 without).
- Four GSTAT catalogue paths failed strict TLS; three DGTR nodes timed out. Income Tax legacy headless API remains on cooldown. CBIC/GST Council/DGTR/Supreme Court indexes were checked; no new direct PDF media was resolved.
- Historical coverage is **not complete**. Outstanding families remain original Income-tax Act 1961 and amendment history, Income-tax Act 2025/Rules 1962 and 2026, year-wise Finance Acts/Bills/memoranda, original GST Acts and amendments, CBIC instruments, treaties, annual forms/schemas/validation rules, and substantive tax judgments/orders. Full LFS path/hash reconciliation is also incomplete.

[Full run report](research/reports/2026/11/04/171119Z-live-first-official-release-and-actions-692-audit.md)

---

# Follow-up coverage delta — 4 November 2026, 21:54 IST

## New eGazette candidate (metadata only)

The collector's latest queue update adds Gazette ID `CG-DL-E-04112026-277668`, Ministry of Finance, listing date 04-Nov-2026, title excerpt “Exemption of TDS from any income in nature of...”. It is a high-priority official-listing candidate, not yet a verified tax-law instrument:

- Exact title, instrument number, statutory authority, operative text and effective date are unresolved.
- No direct official PDF URL was resolved; no PDF binary, first-page identity, actual byte count or SHA-256 exists.
- The displayed “0.7 MB” is catalogue metadata only.
- Keep queued and unarchived until the exact official PDF is found and validated.

The candidate was added by collector bot commit [b8e3b51](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/b8e3b51b6c66f954ff53e1243453ed476d1bbfcb). Its associated Actions run URL/log was not exposed; do not infer download attempts or failures from the commit.

## Updated live counts

- Queue: 373 records, 373 unique IDs, 0 duplicates, 0 missing IDs; 250 with PDF URLs and 123 without; 1,377,041 UTF-8 bytes.
- Manifest: 2,704 records, 2,703 downloaded, 1 pending (Gazette 277401, Titanium Dioxide); 1,814,974,366 manifest-declared bytes.
- New verified PDFs: 0. New actual LFS bytes: 0.
- The two verified recruitment/vacancy exclusions remain absent after the discovery-script exact-URL/source-page filters and queue serializer correction.

The GSTAT E-Journal announcement (24-Sep-2026; judgments through 31-Aug-2026) remains a catalogue lead only. The route/API and individual judgment media are unresolved. The Mica Pearlescent Pigment DGTR final finding (AD/SSR/28112025/01, 21-Oct) is queued metadata-only without a direct PDF URL.

No historical subject/year catalogue is complete. The original Income-tax Acts and amendment histories, Finance Acts/Bills, Rules, GST primary Acts/amendments, treaties, forms/schemas and substantive tax tribunal/court judgments remain active coverage gaps.

---

# Coverage delta — 4 November 2026, 21:37 IST

## New catalogue evidence and unresolved media

- DGTR SETU now provides an official case/document index crosswalk. Copper Tubes CVD/SSR/001/2026 (04-Nov), Copolymer Polyol AD/OI/067/2026 (02-Nov), Mica Pearlescent Pigment AD/SSR/28112025/01 (21-Oct), Seamless Tubes AD/SSR/004/2026 (23-Oct), PVC Suspension Resin CVD/OI/15122025/01 (26-Oct), Decor Paper AD/SSR/010/2026 (23-Oct), and Insoluble Sulphur AD/ABS/22122025/03 (18-Sep) are now reconciled against queue/manifest records. The Mica final-finding item is newly queued as metadata-only because no direct PDF URL was resolved.
- DGTR SETU renderings conflict on Pentaerythritol AD/OI/062/2026: one open page lists a 04-Nov PUC/PCN item, while a separate official search-result rendering omits it. Its publication date remains provisional.
- Soda Ash QR/OI/001/2026 has a DGTR homepage “New” Final Findings lead but no matching dated SETU Final Findings row. Caprolactam AD/OI/052/2026 has a 14-Oct SETU extension row, not a verified match for the separate 04-Nov homepage methodology candidate. Both dates/document mappings remain unresolved.
- The Penicillin G, 6-APA and Montelukast rows show 07/08-Nov dates, future relative to this 04-Nov checkpoint; they are not treated as already published.
- The official GSTAT E-Journal announcement dated 24-Sep-2026 reports judgments through 31-Aug-2026. It is an index/catalogue lead only; the route/API and individual judgment PDFs remain unresolved.

## Current media/manifest status

- Queue: 372 records, 372 unique IDs, 0 duplicates, 0 missing IDs; 250 with PDF URLs, 122 without; 1,371,412 UTF-8 bytes.
- Manifest: 2,704 records, 2,703 downloaded, 1 pending; 1,814,974,366 manifest-declared bytes. The pending manifest record is Gazette 277401 (Titanium Dioxide).
- New verified PDFs: 0. New actual LFS bytes: 0.
- Last full LFS audit remains 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed records. This is not a complete payload/path reconciliation.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 retain matching 131-byte LFS pointer files and manifest OIDs; neither was requeued.
- Notification 139/2026 remains queue-only; its separate sandbox binary is not a repository/LFS archive.

## Source availability and blockers

- Income Tax e-Filing Latest News is accessible in web research; latest dated item remains 03-Nov-2026. The legacy `www.incometaxindia.gov.in` headless API cooldown remains recorded through 20:29:16 UTC on 04-Nov.
- CBIC Tax Information Portal latest dated search result remains 28-Oct-2026; direct runner retrieval has prior strict-TLS/timeout blockers.
- eGazette search results show 04-Nov weekly issues 277634/277635 and extra-ordinary 277646-277649. The extra-ordinary entries inspected are MoRTH Section 3A land-acquisition notices; weekly issue contents remain unverified.
- GSTAT direct runner checks in Actions #682 had four strict-TLS handshake failures; DGTR had four catalogue timeouts. CESTAT final-order search remains CAPTCHA-gated. No bypasses were used.
- The latest inspectable Actions run #682 was a manual dispatch: 0 attempts, 0 new PDFs, 0 new bytes, 0 failures; 303 permission skips and 9 item cooldown skips. It reverified 30 existing priority LFS payloads (34,807,855 bytes).

No subject/year catalogue family is complete. Original Acts, amendment/commencement histories, Finance Acts/Bills, Rules, treaties, forms/schemas and substantive SC/HC/ITAT/CESTAT/GSTAT judgment coverage remain active gaps.

---

## Notification 139/2026 queue state — 4 November 2026

Notification 139/2026 (G.S.R. 961(E), 30-Oct-2026) is a queue candidate, not a manifest-downloaded record. Its separate-sandbox binary verification record reports 320,031 bytes and SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`, but no repository/LFS payload or LFS pointer exists. The manifest's one pending record is the Titanium Dioxide Gazette 277401 candidate, not Notification 139.

The 24-hour per-item retry cooldown remains unchanged: last attempt 2026-11-04T10:33:31Z; next eligible retry 2026-11-05T10:33:31Z (16:03:31 IST). The stale prose note naming 2026-11-04T09:23:34Z was corrected without changing timestamps or attempting a download.

## DGTR SETU publication-date verification — 4 November 2026, 20:47 IST

The official [SETU Notifications table](https://www.setu.dgtr.gov.in/Notifications) was checked after the DGTR homepage's “New” badges. It confirms three dated records already present in the queue:
- CVD/SSR/001/2026, extension for filing questionnaire responses for Plain Copper Tubes and Pipes — published 04-Nov-2026.
- AD/OI/062/2026, PUC/PCN methodology for Pentaerythritol — published 04-Nov-2026.
- AD/OI/067/2026, PUC/PCN scope/methodology for Copolymer Polyol — published 02-Nov-2026.

No new queue IDs were needed. Five existing DGTR records were enriched with SETU case IDs/listing provenance and date notes. These are trade-remedy procedural documents/findings; none is an operative Central Government customs-duty imposition notification. DGTR reproduction permission remains pending; no media was downloaded.

Two homepage “New” badges remain unresolved against the Notifications table:
- QR/OI/001/2026 Final Findings (Soda Ash): no matching table publication date identified.
- AD/OI/052/2026 Caprolactam PUC/PCN methodology: the table lists a related extension dated 14-Oct-2026; exact mapping to the homepage/direct-PDF candidate remains unresolved.

Do not infer publication date from a “New” badge or treat a DGTR finding as an operative duty notification.

## Coverage checkpoint — 4 November 2026, 20:42 IST

### Current-release monitoring
No new primary-verified tax-law instrument or substantive tax judgment was identified in the 14:08:26Z–15:10:33Z discovery window.

- **CBDT/Income Tax:** Official e-Filing Latest News remains dated 03-Nov-2026; Notification 139/2026 (G.S.R. 961(E), 30-Oct-2026) is queued and not archived.
- **CBIC:** Official Tax Information Portal's latest dated batch remains 28-Oct-2026. Notifications 09/2026 and 10/2026 Central Tax (Rate), with IGST/UTGST counterparts, are already represented.
- **eGazette:** Official search results show weekly issue containers CG-DL-W-04112026-277634 and 277635 and 04-Nov extraordinary entries 277646–277649 (MoRTH). No new tax-specific PDF binary was identified.
- **Secondary-source lead only:** A third-party Gazette index reports a possible CBDT corrigendum, Notification 140/2026 / S.O. 6011(E), for Andhra Pradesh Electricity Regulatory Commission. It gives conflicting Gazette IDs (CG-DL-E-04112026-277657 and CG-BR-E-04112026-277638). The matching official eGazette/CBDT listing and direct PDF URL were not resolved. It is not in the verified queue and is not counted as a discovered official instrument.
- **DGTR:** Seven 04-Nov procedural/final-finding candidates remain in the queue. They are not operative Central Government customs-duty notifications; source reproduction permission is pending.
- **GST Council:** 57th-meeting recommendations dated 08-Oct-2026 remain nonbinding pending implementation through competent instruments.
- **GSTAT:** BharatKosh circular's official index/detail and homepage tile still disagree on 04-Nov versus 03-Nov; attachment and circular identity remain unresolved.
- **Courts/tribunals:** Supreme Court 04-Nov items are procedural and its current Judgments/Orders panels show no records. ITAT 04-Nov cause lists and 03/04-Nov pronouncement schedule are not individual orders. CESTAT search remains CAPTCHA-gated; no bypass attempted.

### Live archive and queue
- Manifest: 2,704 records; 2,703 downloaded; 1 pending; 2,693 PDF records; 2,692 downloaded PDF records; 1,814,974,366 declared bytes.
- Queue after scope cleanup: 371 records; 371 unique non-empty IDs; 0 duplicates; 0 missing IDs; 250 candidates with PDF URLs; 121 without; 1,347,327 UTF-8 bytes.
- Removed two clearly non-tax recruitment items: DGTR interview result for Young Professional/Associate and GST Council Consultant Grade-1 vacancy circular. Both are recorded in the queue's `scope_exclusion_audit`; no media was downloaded.
- Git tree: 4,115 entries, untruncated; 2,713 PDF-named paths. The path-to-manifest/LFS crosswalk remains incomplete.
- Last full LFS audit: 2,490 tracked objects, 80 payload hashes checked, 278 archived-but-unindexed records. Full payload-hash reconciliation is not complete.

### Ingestion verification
Actions [#682](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41849986839) was a manual dispatch and completed successfully:
- 0 download attempts; 0 new verified PDFs; 0 new LFS bytes; 0 retrieval failures.
- 303 permission skips; 9 per-item retry cooldown skips.
- 30 existing priority PDFs were re-pulled and independently verified by PDF signature, byte count, SHA-256 and first-page identity, totalling 34,807,855 existing payload bytes. These are not new uploads.
- Four GSTAT strict-TLS handshake failures and four DGTR catalogue timeouts were recorded in the runner discovery summary.
- Income Tax headless API sweep was skipped under its 24-hour manual cooldown after 11 prior HTTP 403 responses.

Protected records:
- Notification 121/2026: 421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f; live 131-byte LFS pointer matches and payload passed Actions #682 priority verification.
- DGIT(Systems) Notification 3/2026: 929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15; live 131-byte LFS pointer matches and payload passed Actions #682 priority verification.
Neither was requeued.

### Outstanding coverage gaps
1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amending notifications and corrigenda.
3. Finance Acts, Bills and memoranda by year, especially 2010–2014.
4. Original CGST, IGST, UTGST and GST Compensation Acts, separately from dated consolidated versions, plus post-2017 amendments.
5. CBIC GST/customs/central-excise notifications, circulars, orders and instructions.
6. Primary Gazette DTAA/TIEA/protocol instruments, preserving signature, entry-into-force and domestic effective dates separately.
7. Annual forms, schemas, validation rules and official filing guidance.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions/orders.

Historical catalogue reconciliation remains incomplete. No coverage-complete claim is made.

Detailed checkpoint: [Live-first discovery, queue cleanup and Actions #682 audit](reports/2026/11/04/151033Z-live-first-discovery-queue-cleanup-and-actions-682-audit.md).

---

## Current coverage delta — 4 November 2026, 19:38 IST

### Live-source check

No new primary-verified tax-law instrument or substantive tax judgment was identified in the 13:12:49–14:08:26 UTC discovery window.

- Income Tax e-Filing Latest News: latest visible dated batch remains 3 November; Notification 139/2026 (G.S.R. 961(E), dated 30 October) remains queued and pending.
- CBIC: latest dated Tax Information Portal batch remains 28 October. HSNS Cess Notifications 01/2026, 02/2026 and 03/2026 are already downloaded in the manifest.
- eGazette: weekly issue IDs CG-DL-W-04112026-277634 and 277635 remain listing-only scope-review candidates; no tax-specific binary verified.
- DGTR: seven 4 November procedural/final-finding candidates are in the queue and permission-held. Six official PDF text views were identity-checked; one Montelukast text view was inaccessible. Soda Ash final findings recommend quantitative restrictions but are not themselves an operative Central Government measure.
- GST Council: 57th-meeting recommendations/FAQ remain nonbinding until implemented by operative instruments.
- GSTAT: four strict-TLS certificate failures on announcements, Whats-new, explore-service and orders; BharatKosh circular attachment/date remains unresolved.
- Supreme Court and ITAT: current visible updates were procedural notices, cause lists and pronouncement schedules; no individual substantive tax judgment body verified.
- CESTAT case-law search remains CAPTCHA-gated; no bypass attempted.

### Current archive/queue snapshot

- Manifest: 2,704 records; 2,703 downloaded; 1 pending; 1,814,974,366 declared bytes.
- Queue: 372 unique candidates; 0 duplicates; 251 with PDF URLs; 121 without.
- Git tree: 2,713 PDF-named paths versus 2,693 PDF manifest records. The path/payload crosswalk is incomplete.
- Last full LFS audit: 2,490 tracked objects, 80 payload hashes checked, 278 archived-but-unindexed records. Full reconciliation is not complete.
- New PDFs and new LFS bytes this checkpoint: 0.

See [the detailed 4 November checkpoint](../reports/2026/11/04/140826Z-live-first-publication-sweep-and-queue-integrity.md).

## Current official-source and archive delta — 2026-11-04 18:42:49 IST

- New primary-verified tax-law instruments: **0**.
- New substantive tax judgments: **0**.
- One newly observed 04-Nov DGTR Pentaerythritol PUC/PCN procedural candidate is already in the live queue; it is permission-held and is not a duty-imposition notification.
- The Income Tax Department's latest visible entry is 03-Nov Notification 139/2026 (instrument dated 30-Oct); it remains queued and retry-held.
- The CBIC Tax Information Portal latest dated batch is 28-Oct (09/2026 and 10/2026 rate notifications); no newer primary instrument verified.
- GSTAT BharatKosh listing remains unresolved (04-Nov index/detail versus 03-Nov homepage tile).
- GST Council 57th-meeting recommendations/FAQ remain nonbinding pending operative instruments.
- Supreme Court 04-Nov updates are procedural; current homepage shows no judgment/order records. ITAT 04-Nov cause lists and 03/04-Nov pronouncement list are not individual orders.
- Actions #679 manual run: 0 attempts, 0 failures, 0 new PDFs, 0 new LFS bytes; 301 permission skips and 9 item cooldown skips. Priority LFS step passed; five explicit existing-media verification lines totalled 4,056,791 bytes.
- Queue integrity corrected to 371 records / 371 unique IDs / 0 duplicates; 250 candidates have PDF URLs and 121 do not.
- Manifest remains 2,704 records, 2,703 downloaded, 1 pending; 1,814,974,366 declared bytes. No manifest media change.
- Full LFS payload audit and subject/year catalogue reconciliation remain incomplete.



## Current official-source and archive delta — 4 November 2026, 16:38 IST

The official Income Tax Department Latest News catalogue was reconciled against the live manifest. Notification 139/2026 (G.S.R. 961(E), 30-Oct-2026) remains queued, not archived. Notification 137/2026 (G.S.R. 901(E), 19-Oct-2026) is already downloaded; its 2,070,763-byte LFS pointer matches SHA-256 58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b. The portal's 27-Oct “proposed” description does not override the final operative Gazette text. Notifications 133/2026, 134/2026, 121/2026, 120/2026, DGIT(Systems) 3/2026, 114/2026 and Circular 07/2026 are also already downloaded. Protected pointers for 121/2026 and DGIT(Systems) 3/2026 were independently matched to manifest OIDs and sizes.

Notification 139's official first page visibly prints “189A.” after rule 189. The previous first-page identity group required the literal contiguous phrase “Rule 189A” and therefore produced a false-negative identity check. The queue now accepts “189A” as an alternative while retaining the G.S.R. and Eighth Amendment Rules title checks. The item remains pending LFS ingestion; its 24-hour retry hold runs through 05-Nov-2026 10:33:31Z.

Eight eGazette candidates had binary retrieval attempts but failed first-page identity checks; no PDF was archived. Their per-item retry holds now run through 05-Nov-2026 06:19:04–06:19:23Z. Direct web retrieval of those PDFs also timed out/returned 502. The eGazette weekly issue containers 277634/277635 remain unclassified, with no resolved PDF URL or reproduction permission.

Actions #675 (scheduled) had 0 attempts/0 failures/0 new media. #677's first pass had 1 failed attempt before a rebase conflict; its second pass had 0 attempts. #678 failed after three GitHub push errors, with 0 download attempts. No new verified PDF or LFS bytes were added. Existing priority media reverified: 30 objects / 34,807,855 bytes (not new uploads).

Live manifest: 2,704 records, 2,703 downloaded, 1 pending, 1,814,974,366 declared bytes. Queue: 367 distinct IDs, zero duplicates. The stale unique_candidate_count field was corrected. LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked, 278 archived-but-unindexed records. Historical coverage remains incomplete.

## Current official-source and archive delta — 4 November 2026, 15:54 IST

Two eGazette weekly issue listing containers (CG-DL-W-04112026-277634 and CG-DL-W-04112026-277635) are in the queue as **unclassified scope-review candidates only**. Catalogue size labels are not binary byte counts; direct PDF URLs, first-page identity and reproduction permission are unresolved. No tax-law constituent has been identified.

The existing GSTAT BharatKosh payments circular remains metadata-only: the official Latest Updates index/detail show 04-Nov while the homepage tile shows 03-Nov; attachment, circular number, issue date and operative text remain unresolved.

Actions #676 (manual) failed after one retrieval failure and three remote push errors. It produced zero new verified PDFs and zero new LFS bytes. It reverified 30 existing priority PDFs (34,807,855 existing bytes). Live manifest: 2,704 records, 2,703 downloaded, one pending, 1,814,974,366 declared bytes. Queue: 341 unique candidates, zero duplicate IDs.

The manifest file's embedded run summary remains at 08:43:35Z because GitHub returned HTTP/2 body-read errors on two normal update attempts; no alternate write route was used. The current #676 run metrics are documented in the source registry/report. LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked, 278 archived-but-unindexed records. Historical coverage remains incomplete.

## Supplemental treaty-source coverage — 4 November 2026, 14:53 IST

The official Income Tax Department page for USA Comprehensive Agreements is now rechecked as an Indian official HTML source for the India–US Convention and related notification history. It references G.S.R. 992(E) (20-Dec-1990), G.S.R. 342(E) (12-Jul-1991), G.S.R. 899(E) (26-Nov-1976), G.S.R. 223(E) (18-Apr-1980) and G.S.R. 626(E) (15-Jun-1989). Five separate metadata-only queue candidates were added; the existing 1989 treaty candidate was enriched. citeturn938251search0

The page's treaty body states signature on 12-Sep-1989 and entry into force on 18-Dec-1990; Article 30 gives India effect from 1-Apr-1991 on that body date. The page header separately shows signature year 1990 and entry into force 31-Aug-2015. Preserve the discrepancy pending context review. Direct page retrieval still redirects to wm.incometaxindia.gov.in and previously returned HTTP 500. No direct Indian PDF or primary Gazette notification binary was resolved.

The five new records remain metadata-only with blank PDF URLs, no first-page identity verification, no media and no LFS pointers. The existing G.S.R. 899(E) 2026 Customs notification is distinct from the G.S.R. 899(E) 1976 treaty reference.

Queue now contains 339 unique candidates (220 with PDF URLs, 119 without); manifest remains 2,704 records, 2,703 downloaded, 1 pending, with 1,814,974,366 declared bytes. No new verified PDFs or LFS bytes. Historical coverage remains incomplete.

## Live coverage delta — 4 November 2026, 14:37 IST (2026-11-04T09:07:54Z)

Coverage remains **incomplete**. This interval added one official GSTAT administrative/procedural listing candidate with unresolved attachment/date discrepancy; it did not verify a new tax-law instrument or substantive judgment.

| Measure | Live value |
|---|---:|
| Manifest records | 2704 |
| Downloaded records | 2703 |
| Pending records | 1 |
| PDF records | 2693 |
| Downloaded PDF records | 2692 |
| Manifest-declared bytes | 1,814,974,366 |
| Queue records | 334 |
| Unique queue IDs | 334 |
| Candidates with PDF URLs | 220 |
| Candidates without PDF URLs | 114 |
| Duplicate queue IDs | 0 |
| Queue serialized UTF-8 bytes | 1,214,415 |
| Recursive tree entries | 4,102 (untruncated) |
| PDF paths in tree | 2713 |
| Manifest PDF paths present / missing | 2693 / 0 |

The queue's unique_candidate_count field was stale at 332 while the live array contained 333 distinct IDs. It is now reconciled to 334 after adding the GSTAT listing candidate. The new candidate has no direct PDF URL, no verified issue/effective date, no verified binary and no archive record.

**Current publication discovery:** GSTAT's official Latest Updates index/detail list “Circular regarding payments on BharatKosh” as 04-Nov-2026; the homepage tile says 03-Nov. It is retained as administrative/procedural metadata only. The Delhi High Court's 04-Nov pronouncement schedule lists 22 customs appeals at 14:30, but no individual judgment body was found in targeted post-pronouncement searches. The schedule is not archived as a judgment. CBDT Notification 139/2026 remains queued and is not eligible for retry until 09:23:34Z (14:53:34 IST).

**Media delta:** zero new verified PDFs and zero new LFS bytes. Actions #675 completed with zero attempts/failures and reverified 30 existing priority PDFs (34,807,855 existing payload bytes). These bytes are not new uploads. Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded; their 131-byte LFS pointer files match the manifest SHA-256 OIDs and declared payload sizes.

The last full LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked, 278 archived-but-unindexed documents. Highest-priority catalogue gaps remain original Income-tax Act 1961 and amendment history; Income-tax Act 2025/Rules; year-wise Finance Acts 2010–2014; original IGST/UTGST/Compensation Acts; CBIC instruments/forms; treaties/protocols; and substantive tribunal/court decisions. No subject/year catalogue is complete.

## Live coverage delta — 4 November 2026, 11:34 IST (2026-11-04T06:04:36Z)

Coverage remains **incomplete**. This interval found zero new primary-verified tax-law instruments, zero new substantive tax judgments, zero new queue IDs and zero new PDF media.

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Unique queue candidates | 332 |
| Candidates with PDF URLs | 216 |
| Candidates without PDF URLs | 116 |
| Duplicate queue IDs | 0 |
| Queue UTF-8 bytes after metadata correction | 1,191,361 |
| Recursive tree entries | 4,095 (untruncated) |
| Tree PDF paths | 2,713 |
| Missing manifest PDF paths | 0 |

The prior queue blob was 1,183,768 UTF-8 bytes. The earlier 1,182,568 value was a JavaScript string-length measurement and not a UTF-8 byte count. The canonical queue_character_count field is defined by scripts/queue_io.py as serialized UTF-8 bytes including the trailing newline. The current field and integrity audit now match the new queue blob's exact 1,191,361-byte size. The queue still contains 332 unique candidates and zero duplicates; no candidate was added or removed.

Official current-source checks: Income Tax Latest News remains dated through 03-Nov (Notification 139/2026 already queued); CBIC Tax Information Portal latest dated batch remains 28-Oct; eGazette visible 03-Nov row is non-tax; GST Council latest press release remains 08-Oct; Supreme Court updates are procedural; ITAT 04-Nov entries are lists rather than judgment bodies. CESTAT search is CAPTCHA-gated. GSTAT runner-side strict-TLS failures and DGTR catalogue timeouts remain blockers.

Historical gaps remain the original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules; complete Finance Acts/Bills/memoranda (especially 2010–2014); original GST Acts and post-2017 amendments; CBIC instruments; treaties/protocols; annual forms/schemas; and substantive tax judgments/orders. The four original GST Act candidates remain metadata-only pending exact official binaries and a lawful reproduction basis. DHC systematic judgment-media collection remains held pending written permission or legal review.

Actions #673 (manual) made zero download attempts, recorded zero failures, zero new PDFs and zero new LFS bytes; 262 permission skips and nine per-item cooldown skips. Thirty existing priority payloads totalling 34,807,855 bytes were reverified, not newly uploaded. The last full LFS audit remains 2,490 objects / 80 hashes checked / 278 archived-but-unindexed; full reconciliation is incomplete.

## Previous queue-byte snapshot correction

The 10:42 IST snapshot's queue blob SHA d4099d65dda848f58f240dfba120753d0369243d is 1,183,768 UTF-8 bytes. This replaces the incorrect 1,182,568 value in the previous coverage snapshot.

---

## Live coverage delta — 4 November 2026, 10:42 IST (2026-11-04T05:12:58Z)

Coverage remains **incomplete**. This window found zero new primary-verified tax-law instruments and zero new substantive tax judgments. No new queue candidates, historical candidates or PDF media were added.

### Live archive and queue

| Measure | Value |
|---|---:|
| Manifest records | 2704 |
| Downloaded records | 2703 |
| Pending records | 1 |
| PDF records | 2693 |
| Downloaded PDF records | 2692 |
| Manifest-declared bytes | 1,81,49,74,366 |
| Downloaded-record declared bytes | 1,81,41,52,498 |
| Unique queue candidates | 332 |
| Queue candidates with PDF URLs | 216 |
| Queue candidates without PDF URLs | 116 |
| Duplicate queue IDs | 0 |
| Queue UTF-8 bytes | 11,83,768 |
| Recursive tree entries | 4094 |
| Tree PDF paths | 2713 |
| Manifest PDF paths present | 2693 |
| Missing manifest PDF paths | 0 |
| Extra sample PDF paths | 20 |

The recursive tree is untruncated. All manifest PDF paths are present. The 20 extra sample paths comprise 16 synthetic fixtures and four official instructional sample PDFs.

### Duplicate-content and LFS integrity

The manifest contains 2516 distinct SHA-256 values across 2704 records, with 186 duplicate-hash groups and 188 extra duplicate records. No duplicate group has inconsistent declared byte counts.

The manifest's 1,81,49,74,366 declared bytes include 9,06,93,413 bytes repeated across duplicate records. The one-record-per-SHA declared total is 1,72,42,80,953 bytes. These are manifest-derived totals, not a fresh LFS storage measurement. No duplicate files were deleted.

The current tree has 2209 PDF path blobs of 131–133 Git blob bytes (pointer-shaped by size); this is not a complete LFS pointer audit. The last full LFS audit remains 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed. Full LFS reconciliation is incomplete.

### Current source and access blockers

- Income Tax Latest News remains dated 03-Nov for Notification 139/2026; it is already queued and not yet retry-eligible at this check.
- CBIC Tax Information Portal latest dated batch remains 28-Oct; direct retrieval timed out.
- eGazette visible 03-Nov rows contain no tax-law instrument; direct web open timed out, while Actions #673 had previously reached the listing using strict TLS.
- GSTAT has four runner-side strict-TLS issuer-chain failures; DGTR has three catalogue timeouts.
- CESTAT final-order search remains CAPTCHA-gated.
- Delhi High Court media collection remains on hold pending written permission/legal review under current site terms.
- MEA treaty reproduction holds remain unresolved.

### Historical gaps

Original/as-enacted Income-tax Act 1961; Income-tax Act 2025 and Income-tax Rules 1962/2026 amendment histories; original Finance Acts/Bills/memoranda (especially 2010–2014); original GST Acts and post-2017 amendments; treaties/protocols; annual forms/schemas/instructions; and substantive tax judgments/orders remain outstanding. The official India Code Finance Act 2010 file located in this pass contains only sections 78–82, not the complete Act, and is not accepted as full-Act media.

[Detailed live-first report](https://github.com/harshyadavv2456/NeuroTrom-legal/blob/main/research/reports/2026/11/04/051258Z-live-first-official-release-and-duplicate-content-audit.md)

## Live coverage delta — 4 November 2026, 09:33 IST (2026-11-04T04:03:47Z)

Coverage remains **incomplete**. This live-first sweep found zero new primary-verified tax-law instruments and zero new substantive tax judgments. No historical candidates or PDF media were added in this window. Four original-as-enacted GST Act targets from the previous run remain metadata-only.

### Current live archive/queue snapshot

| Measure | Value |
|---|---:|
| Manifest records | 2704 |
| Downloaded records | 2703 |
| Pending records | 1 |
| PDF records | 2693 |
| Downloaded PDF records | 2692 |
| Manifest-declared bytes | 1,81,49,74,366 |
| Downloaded-record declared bytes | 1,81,41,52,498 |
| Unique queue candidates | 332 |
| Queue candidates with PDF URLs | 216 |
| Queue candidates without PDF URLs | 116 |
| Duplicate queue IDs | 0 |
| Queue UTF-8 bytes after checkpoint | 11,83,768 |
| Recursive tree entries | 4093 |
| Tree PDF paths | 2713 |
| Manifest PDF paths missing from tree | 0 |

The tree is untruncated. The 20 additional PDF paths outside manifest records remain classified as 16 synthetic fixtures and four official instructional sample PDFs. The last full LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked, and 278 archived-but-unindexed documents.

### Current source and rights blockers

- **Delhi High Court:** The official Terms & Conditions (last updated 31-Oct-2026) prohibit regular/systematic downloading and storage to create a database and prohibit reproduction/storage in another website or electronic retrieval system without prior written permission. The Copyright Policy (updated 04-Nov-2026) requires permission by email and excludes third-party material. The 22 CUSAA appeals on the 04-Nov pronouncement list remain a metadata-only watchlist. No DHC judgment media or case-level archive record is added until written permission or documented legal review.
- **GSTAT:** Four official catalogue paths failed strict TLS certificate verification in Actions #673; the NIC e-Filing Orders/Judgement route timed out.
- **DGTR:** Three official catalogue nodes timed out; existing website reproduction-permission holds remain.
- **CESTAT:** final-order search remains CAPTCHA-gated; no bypass.
- **CBIC:** direct Tax Information Portal retrieval timed out; Circular 47/2026-Customs remains secondary-only pending primary verification and rights review.
- **eGazette:** listing discovery worked with strict TLS in Actions #673; nine per-item retry cooldown skips remain. No TLS bypass.

No subject/year catalogue family is complete. Highest-value historical gaps remain the original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; annual Finance Acts/Bills/memoranda; original GST Acts and post-2017 CBIC instruments; DTAA/TIEA/protocol versions; annual forms/schemas/validation rules; and substantive SC/HC/ITAT/CESTAT/GSTAT decisions from sources whose terms permit collection.

## Live coverage delta — 4 November 2026, 05:44 IST (2026-11-04T00:14:37Z)

Coverage remains **incomplete**. The latest current-release sweep found zero new primary-verified tax-law instruments and zero new substantive tax judgments. Four historical original-as-enacted GST Act catalogue candidates were added from official India Code records; no PDF binary, permission grant or LFS object was added.

### Live archive/queue snapshot

| Measure | Value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Unique queue candidates | 332 |
| Queue candidates with PDF URLs | 216 |
| Queue candidates without PDF URLs | 116 |
| Duplicate queue IDs | 0 |
| Queue UTF-8 bytes | 1,177,055 |
| Recursive tree entries | 4,091 |
| Tree PDF paths | 2,713 |
| Manifest PDF paths missing from tree | 0 |
| Extra sample PDF paths outside manifest | 20 |

The 20 extra PDF paths are under `samples/` (16 synthetic fixtures and four official instructional sample PDFs), not additional manifest-indexed official archive records. The last full LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked, and 278 archived-but-unindexed documents.

### Historical GST Act inventory expansion

Added four distinct original-as-enacted targets:

- `indiacode-cgst-act-2017-original-as-enacted-gazette-text-pending` — Act ID 201712 / Act 12; enactment 12-Apr-2017; phased commencement 22-Jun and 01-Jul-2017 under G.S.R. 605(E)/658(E).
- `indiacode-igst-act-2017-original-as-enacted-gazette-text-pending` — Act ID 201713 / Act 13; enactment 12-Apr-2017; phased commencement 22-Jun and 01-Jul-2017 under G.S.R. 603(E)/662(E).
- `indiacode-utgst-act-2017-original-as-enacted-gazette-text-pending` — Act ID 201714 / Act 14; enactment 12-Apr-2017; enforcement date unresolved in the retrieved India Code record.
- `indiacode-gst-compensation-act-2017-original-as-enacted-gazette-text-pending` — Act ID 201715 / Act 15; enactment 12-Apr-2017; enforcement 01-Jul-2017 under G.S.R. 700(E), dated 28-Jun-2017.

These are official catalogue-backed metadata candidates only. No exact original Gazette PDF URL, raw binary, first-page media identity, SHA-256, LFS pointer or reuse permission has been verified. The existing CGST consolidated reference as on 11-Jun-2026 remains separate and must not be substituted for the as-enacted text.

### Current-release status and blockers

CBDT Notification 139/2026 remains queued, not archived. CBIC 10/2026 rate-notification candidates remain queued; CBIC Tax Information Portal direct retrieval returned 502, while CBIC-GST homepage/sitemap and courier pages were accessible. eGazette listing access succeeded with strict TLS but produced no new candidates. GST Council 57th-meeting recommendations remain nonbinding pending operative instruments. Supreme Court 04-Nov updates were procedural; no new substantive tax judgment verified.

GSTAT public pages failed strict TLS (four failures); the separate e-Filing Orders/Judgement route timed out. Three DGTR nodes timed out. CESTAT remains CAPTCHA-gated. No bypass or third-party media was used.

No subject/year catalogue is complete. Highest-value gaps remain the original Income-tax Act 1961 Gazette and amendment chain, Income-tax Rules 1962/2026, year-wise Finance Acts/Bills/memoranda, original/as-enacted GST Act texts and amendment chains, treaty protocols, annual forms/schemas and substantive tribunal/court judgments.

Full report: [001437Z live-first sweep and GST Act backfill expansion](reports/2026/11/04/001437Z-live-first-sweep-and-gst-act-original-text-backfill.md).

## Live coverage delta — 4 November 2026, 02:36 IST (2026-11-03T21:06:10Z)

Coverage remains **incomplete**. The 20:19:35Z–21:06:10Z sweep found no new primary-verified tax-law instrument or substantive tax judgment and no new historical candidate. No PDF binary was verified and no LFS bytes were uploaded. One existing GSTAT case-law source record now includes the official NIC-developed e-Filing portal route.

### Live archive/queue snapshot

| Measure | Value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Unique queue candidates | 328 |
| Queue with PDF URLs | 216 |
| Queue without PDF URLs | 112 |
| Duplicate queue IDs | 0 |
| Queue UTF-8 bytes | 1,147,844 |

The single pending manifest record remains an identity-verification item. Manifest-declared bytes are not a fresh rehash of all LFS payloads.

### Current-source coverage

- **CBDT:** Notification 139/2026 remains queued, not archived; next eligible retry 04-Nov 09:23:34Z.
- **CBIC:** latest indexed portal update 28-Oct; direct retrieval timeout.
- **eGazette:** Actions #667 strict-TLS discovery produced no new tax candidate; Gazette 277630 is a Railways listing, not tax.
- **GST Council:** 57th-meeting recommendations 08-Oct remain latest; nonbinding pending operative instruments.
- **GSTAT:** Official 03-Nov What's New listing and 01-Aug Public Announcements entry conflict. The existing candidate remains pending attachment identity/version comparison. The official e-Filing portal exposes Judgement / Orders/Judgement navigation; no case-level PDF is yet resolved.
- **SC/HC/ITAT/CESTAT:** no new substantive tax judgment verified; ITAT lists are procedural; CESTAT search remains CAPTCHA-gated.

### Media and blockers

Actions #667 was a manual dispatch: 0 download attempts, 0 failures, 0 new PDFs, 0 new LFS bytes; 30 existing priority PDFs passed first-page identity verification. The 34,807,855 bytes are existing payloads reverified. Four GSTAT strict-TLS handshake failures and three DGTR catalogue timeouts remain recorded in the 40-page portal discovery. The Income Tax headless API remains on cooldown until 04-Nov 20:29:16Z after 11 HTTP 403 responses. The new GSTAT e-Filing portal route is web-indexed, but direct page retrieval timed out and runner TLS is untested.

### Historical coverage

Original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Rules 1962/2026; Finance Acts/Bills/memoranda by year; GST Acts and post-2017 CBIC instruments; DTAA/TIEA/MoU texts; annual forms/schemas; and substantive tribunal/court judgments remain open. The last full LFS audit remains 80/2,490 hashes checked and 278 archived-but-unindexed. No subject/year catalogue family is complete.

Detailed checkpoint: [210610Z live-first sweep report](./reports/2026/11/04/210610Z-live-first-gstat-portal-case-law-source-discovery.md).

---

## Live coverage delta — 4 November 2026, 00:40 IST (2026-11-03T19:10:51Z)

Coverage remains **incomplete**. The 18:06:25Z–19:10:51Z sweep found no new primary-verified tax-law instrument, substantive tax judgment or historical candidate. No new PDF binary was verified and no LFS bytes were uploaded.

### Current archive/queue reconciliation

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared total bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Unique queue candidates | 328 |
| Queue candidates with PDF URLs | 216 |
| Queue candidates without PDF URLs | 112 |
| Duplicate queue IDs | 0 |
| Queue serialized UTF-8 bytes | 1,139,859 |

The pending manifest identity review remains Gazette 277401 (Titanium Dioxide). Manifest-declared bytes are not equivalent to a fresh rehash of every LFS payload.

### Current-release coverage

- **CBDT/e-Filing:** Notification 139/2026 (G.S.R. 961(E), dated 30-Oct) remains queued, not archived. The official Latest News listing date is 03-Nov. Its separate-sandbox binary verification does not establish repository/LFS archival. Next eligible retry: 04-Nov 09:23:34Z.
- **CBIC:** Latest visible Tax Information Portal batch remains 28-Oct. Notifications 03–07/2026-Central Tax (Rate) are already queued. Notification 07/2026 has a resolved official CBIC PDF URL, but primary binary, first-page identity and operative dates remain unverified; source reproduction terms are unresolved.
- **eGazette:** Strict-TLS live discovery in Actions #665 succeeded but found no new eligible PDF. Weekly issue 277581 remains scope review only. Gazette 277456 direct PDF returned HTTP 502 in web retrieval; do not infer its constituent notifications from secondary text.
- **GST Council:** 57th-meeting recommendations dated 08-Oct remain latest visible press release; nonbinding until implemented by operative instruments.
- **Courts/tribunals:** Supreme Court Judgments/Orders panels show no current records; 04-Nov listing notices are procedural. No new substantive tax judgment verified. Chetan Sabharwal remains queued pending official PDF. CESTAT is CAPTCHA-gated.
- **GSTAT/DGTR:** Latest collector index sweep recorded four strict-TLS handshake failures at GSTAT and three DGTR catalogue timeouts. One Income Tax headless source page remained under a manual 403 cooldown through 20:15:24Z on 03-Nov.

### Media and workflow evidence

The latest local manifest summary is timestamped 19:10:35Z: 0 attempts, 0 failures, 0 new PDFs, 0 new bytes, 258 permission skips and 9 per-item cooldown skips. This is not a GitHub Actions run.

Actions #665 was a manual dispatch, not a scheduled run. It completed with 0 attempts, 0 failures, 0 new PDFs and 0 new LFS bytes; it reverified 30 existing priority PDFs totalling 34,807,855 bytes. These are existing media, not new uploads. Latest observed scheduled Actions run remains #660.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded. Their manifest SHA values, LFS pointer OIDs and sizes match; Actions #665 reverified their actual payloads and first-page identities. Neither was requeued.

Notification 139/2026 remains queued, not archived. Its prior sandbox binary (320,031 bytes; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`) has no repository LFS pointer or manifest archive record.

### Retry metadata and integrity

Nine stale `next_eligible_retry_at_utc` fields were corrected to the actual 24-hour cutoff derived from `last_attempt_at_utc`. Eight eGazette candidates are next eligible 04-Nov 05:26:02Z–05:26:21Z; Notification 139/2026 is next eligible 04-Nov 09:23:34Z. This correction changes queue metadata only, not document status or media.

The last recorded full tree snapshot at 18:06:25Z contained 4,085 entries, was untruncated and showed all 2,693 manifest PDF paths present. No fresh recursive tree read was possible in this run. The last recorded LFS audit lists 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed documents. Full payload hash reconciliation and subject/year catalogue reconciliation remain incomplete.

### Historical coverage and blockers

Historical priorities remain: original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments; treaty texts/protocols; annual forms/schemas/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders.

No subject/year catalogue family is declared complete.

Detailed checkpoint: [191051Z live-first sweep report](./reports/2026/11/03/191051Z-live-first-official-release-sweep-and-retry-metadata-reconciliation.md).

---

## Live coverage delta — 3 November 2026, 23:36 IST (2026-11-03T18:06:25Z)

Coverage remains **incomplete**. The 17:15:29Z–2026-11-03T18:06:25Z sweep found no new primary-verified tax-law instrument, substantive tax judgment or historical candidate. No new PDF binary was verified and no LFS bytes were uploaded.

### Current archive/queue reconciliation

| Measure | Live value |
|---|---:|
| Manifest records | 2704 |
| Downloaded records | 2703 |
| Pending manifest records | 1 |
| PDF records | 2693 |
| Downloaded PDF records | 2692 |
| Manifest-declared total bytes | 1814974366 |
| Downloaded-record declared bytes | 1814152498 |
| Unique queue candidates | 328 |
| Queue candidates with PDF URLs | 216 |
| Queue candidates without PDF URLs | 112 |
| Duplicate queue IDs | 0 |
| Recursive tree entries | 4085 |
| Tree truncated | false |
| Manifest PDF paths missing from tree | 0 |

The pending manifest identity review remains Gazette 277401 (Titanium Dioxide). Manifest-declared bytes are not equivalent to a fresh rehash of every LFS payload.

### Current-release coverage

- CBDT/e-Filing: official search-indexed Latest News lists Notification 139/2026 on 03-Nov; it is already queued, not archived. Next eligible retry: 04-Nov 09:23:34Z. Direct page-open snapshot was stale at 27-Oct.
- CBIC: latest visible Tax Information Portal batch remains 28-Oct and is already represented in the queue. CBIC-GST homepage/sitemap checks succeeded; direct Tax Information Portal web retrieval timed out.
- eGazette: 03-Nov indexed rows include Railways, FSSAI draft regulations, Petroleum, IFSCA and Road Transport; no tax instrument was verified. Gazette 277626 (IFSCA) full text was not accessible, so no tax classification or queue ID was assigned. Weekly issue 277581 remains multi-ministry scope review; no constituent tax instrument or direct PDF URL verified.
- GST Council: 57th-meeting recommendations dated 08-Oct remain latest; nonbinding until implemented by operative instruments.
- Courts/tribunals: no new substantive tax judgment verified. Supreme Court 03-Nov cause/index listings are not judgments; Chetan Sabharwal remains queued pending official PDF resolution. CESTAT remains CAPTCHA-gated.
- GSTAT/DGTR: latest runner portal sweep recorded four GSTAT strict-TLS issuer failures and three DGTR catalogue timeouts.

### Media and workflow evidence

Actions #665 was a manual dispatch, not a scheduled run. It completed with 0 attempts, 0 failures, 0 new PDFs and 0 new LFS bytes; 258 permission skips and 9 per-item cooldown skips. It reverified 30 existing priority PDFs totalling 34,807,855 bytes. These are existing media, not new uploads.

The manifest's `last_run_summary` remains at 16:14:24Z because the workflow restores the prior manifest when only timestamps/run-summary metadata changed. Use Actions #665 logs for current run metrics; do not treat the stale manifest summary as current.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded. Their LFS pointer OIDs and sizes match manifest values, and Actions #665 reverified actual payloads/first-page identity. Neither was requeued. Notification 139/2026 remains queued, not archived.

### Historical coverage and integrity limitations

Historical priorities remain: original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; CGST/IGST/UTGST/Compensation Acts and CBIC instruments; treaty texts/protocols; annual forms/schemas/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders.

The last recorded LFS audit lists 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed documents. Full payload hash reconciliation and subject/year catalogue reconciliation remain incomplete. No subject/year family is declared complete.

Detailed checkpoint: [180625Z live-first sweep report](./reports/2026/11/03/180625Z-live-first-official-release-sweep-no-new-tax-instrument.md).

---

## Live coverage delta — 3 November 2026, 22:45 IST (2026-11-03T17:15:29Z)

Coverage remains **incomplete**. The 2026-11-03T16:03:13Z–2026-11-03T17:15:29Z sweep found no new primary-verified tax-law instrument, substantive tax judgment or historical candidate. No PDF binary was verified and no LFS bytes were uploaded.

### Current archive/queue reconciliation

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared total bytes | 1,81,49,74,366 |
| Downloaded-record declared bytes | 1,81,41,52,498 |
| Unique queue candidates | 328 |
| Queue candidates with PDF URLs | 216 |
| Queue candidates without PDF URLs | 112 |
| Duplicate queue IDs | 0 |
| Recursive tree entries | 4,084 |
| PDF paths in tree | 2,713 |
| Manifest PDF paths missing from tree | 0 |
| Extra sample/fixture PDF paths | 20 |

The pending manifest identity review remains Gazette 277401 (Titanium Dioxide). Manifest-declared bytes are not equivalent to a fresh rehash of every LFS payload.

### Current-release coverage

- CBDT/e-Filing: Notification 139/2026 remains queued, not archived; Gazette/effective date 30-Oct-2026. No newer CBDT instrument verified.
- CBIC: latest visible portal batch remains 28-Oct-2026, including Notification 10/2026-Central Tax (Rate); corresponding candidates are already queued. Direct Tax Information Portal retrieval remains a runner blocker.
- eGazette: 03-Nov rows 277609/277608/277607 are outside tax scope; 02-Nov Finance row 277591 is a government-security auction. Weekly issue 277581 remains a multi-ministry scope review; no constituent tax instrument or direct PDF URL verified.
- GST Council: 57th-meeting recommendations dated 08-Oct-2026 remain latest; nonbinding until implemented by operative instruments.
- Courts/tribunals: no new substantive tax judgment verified. Delhi HC 03-Nov lists are not judgment bodies; Patna HC case-status leads are not orders; CESTAT display boards are not judgments; Chetan Sabharwal remains queued pending official PDF resolution.
- GSTAT: 24-Sep E-Journal announcement remains a case-law discovery lead, not an individual judgment; attachment N/A and direct journal/order route unresolved.

### Historical coverage gaps

1. Original/as-enacted Income-tax Act 1961 and complete year-wise amendment history.
2. Income-tax Rules 1962/2026 and amendment/corrigendum chain.
3. Finance Acts, Bills and memoranda by year, especially 2010–2014 originals.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols.
6. Annual forms, schemas, FAQs and validation rules.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.

### Integrity limitations

The last recorded LFS audit lists 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed documents. Full payload hash reconciliation remains incomplete. No subject/year catalogue family is declared complete.

Actions #663 reverified 30 existing priority PDFs (34,807,855 existing bytes) with zero media failures; these are not new uploads. Its downloader attempted zero items because 258 were permission-skipped and 9 were under per-item cooldown.

Detailed checkpoint: [171529Z live-first sweep report](./reports/2026/11/03/171529Z-live-first-official-release-sweep-no-new-tax-release.md).

---

## Live coverage delta — 3 November 2026, 21:33 IST (2026-11-03T16:03:13Z)

Coverage remains **incomplete**. In the 15:06:40Z–16:03:13Z discovery window, no new primary-verified tax-law instrument or historical candidate was added. No new PDF binary was verified and no LFS bytes were uploaded. Two existing Act 43/1961 queue records were enriched with carefully classified Section 1 research leads only.

### Current archive/queue reconciliation

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared total bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Unique queue candidates | 328 |
| Queue IDs with PDF URLs | 216 |
| Queue IDs without PDF URLs | 112 |
| Duplicate queue IDs | 0 |
| Tree entries | 4,083 |
| PDF paths in tree | 2,713 |
| Manifest PDF paths missing from tree | 0 |
| Extra sample/fixture PDF paths | 20 |

The pending manifest identity review remains Gazette 277401 (Titanium Dioxide). Manifest-declared bytes and LFS pointer metadata are not equivalent to a fresh rehash of every LFS payload.

### Direct-tax statute version status

- **Income-tax Act, 1961, original as enacted (Act 43 of 1961):** still not located as a verified original Gazette binary. Enactment date 13-Sep-1961 and general commencement 01-Apr-1962 are known; the original text must remain separate from later consolidated copies.
- **Income-tax Act, 1961 as amended by Finance Act 2026:** already present in the manifest as downloaded (6,212,350 declared bytes; SHA-256 `ecdd7ea6ef58415848a0bca8f88854c23f52dcb830e9ce7eb42b4520f30db2fc`). Its 132-byte LFS pointer OID and declared size match the manifest. The payload was not independently re-fetched in this checkpoint.
- **Income-tax Act, 2025 (Act 30 of 2025), original Gazette text:** already present in the manifest as downloaded (6,428,678 declared bytes; SHA-256 `7acfb16fd7f3db8b4f85fc532b6d6924478ef86fa2e5b7683d282f8825f8017c`). Pointer OID/size match; payload not re-fetched in this checkpoint.
- **Income-tax Act, 2025 as amended by Finance Act 2026:** already present in the manifest as downloaded (3,299,341 declared bytes; SHA-256 `d54a0ed6a91673d1a4fbcef9b5e472c3efe441139fae38f85a5a0c5b2cfc998b`). Pointer OID/size match; payload not re-fetched in this checkpoint.

The Income Tax Department site exposes Section 1 extracts labelled 1963, 1971, 1980, 1997, 2007, 2009, 2013, 2018 and 2024. The 1963–2013 pages explicitly credit Taxmann Publications Pvt. Ltd.; the 2018/2024 pages show the Department footer. These are **Section 1 extracts only**, not full Act versions and not the original as-enacted text. The older Taxmann extracts are third-party-authored content hosted on an official ITD domain; they are retained as non-archival discovery leads, not reproduced or treated as primary statutory publications.

### Live-release coverage and blockers

- CBDT/e-Filing: Notification 139/2026 remains queued, not archived; Gazette publication/effective date 30-Oct-2026. Next per-item retry eligibility is 04-Nov-2026 09:23:34 UTC. Notification 137/2026 remains the already-downloaded final Gazette 277288 record.
- CBIC: no new instrument verified. Official CGST Act section 34 continues to show the Finance Act 2026 section 154 insertion as “yet to be notified”; the secondary Notification 03/2026-Central Tax lead remains unverified.
- eGazette: runner strict-TLS listing discovery worked in Actions #662 (5 rows parsed, 3 relevant, 0 new, 3 already queued). Weekly Gazette 277581 remains scope-review only; no constituent tax instrument or binary is verified.
- GST Council: 57th-meeting recommendations dated 08-Oct remain latest; nonbinding until implemented by operative instruments.
- Supreme Court/High Courts/tribunals: no new substantive tax judgment body verified. Chetan Sabharwal remains queued with the official PDF unresolved; Delhi HC 03-Nov schedules were not judgment bodies; eSCR/CESTAT search remains CAPTCHA-gated.
- GSTAT: four strict-TLS certificate failures in the latest inspected Actions portal sweep.
- DGTR: three catalogue-node timeouts in the latest inspected Actions sweep; the 02-Nov Copolymer Polyol PUC/PCN procedural communication is already queued and reproduction permission is required.
- Income Tax legacy headless API: skipped under its existing 11x-403 manual cooldown through 03-Nov 20:15:24 UTC. No retry or TLS bypass was attempted.

### Media and completeness

Actions #662 was a manual dispatch, not a scheduled run. It made 0 download attempts, had 0 failures, verified 0 new PDFs and uploaded 0 new LFS bytes. It reverified 30 existing priority PDFs totalling 34,807,855 bytes. Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded and were actually payload/first-page reverified in #662; neither was requeued.

The last recorded full LFS integrity snapshot has 2,490 tracked objects, only 80 payload hashes checked, and 278 archived-but-unindexed documents. Full payload hash reconciliation and subject/year catalogue reconciliation remain incomplete. Historical priorities remain: original Act 43/1961 and amendment chain; Income-tax Rules 1962/2026; Finance Acts/Bills/memoranda by year; GST Acts and CBIC instruments; treaties/protocols; annual forms/schemas/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT judgments. No coverage family is declared complete.

## Live operational delta — 3 November 2026, 19:39 IST (2026-11-03T14:09:33Z)

Coverage remains incomplete. No new current tax-law instrument or new historical candidate was verified in the 13:20:13Z–14:09:33Z window. The official e-Filing Latest News page lists Notification 139/2026 on 03-Nov (already queued, not archived) and Notification 137/2026 on 27-Oct (already archived under Gazette 277288). The 27-Oct value is a news-listing date; the manifest's issue/publication/effective date for Notification 137 is 19-Oct-2026. The linked PDF's visual first page confirms G.S.R. 901(E), New Delhi 19-Oct-2026 and final rulemaking language (“hereby makes”); despite the e-Filing summary's word “proposed”, classify as final delegated legislation, effective on Gazette publication. Its existing LFS pointer matches 2,070,763 bytes and SHA-256 58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b; Actions #660 reverified its first-page identity. The separate e-Filing copy was not byte-compared.

The official CBIC search-index result surfaced 28-Oct listings for Notifications 10/2026-Central Tax (Rate), 10/2026-Integrated Tax (Rate), 10/2026-UT Tax (Rate), and 09/2026-Central Tax (Rate), all already queued. The 28-Oct value is a portal listing date only. Direct CBIC portal/PDF requests timed out or returned 502; primary binary identity and reproduction terms remain pending. Circulars 265/11/2026-GST and 266/12/2026-GST and Instruction 02/2026-GST are also already queued; no duplicate IDs added.

Delhi High Court's 03-Nov pronouncement PDF was inspected with no tax-relevant matter found; Supreme Court 03–05 Nov pages were cause/index listings, not substantive judgments. No new court/tribunal judgment was verified.

| Measure | Live value |
|---|---:|
| Manifest records / downloaded / pending | 2,704 / 2,703 / 1 |
| PDF records / downloaded PDFs | 2,693 / 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Queue records / unique IDs / duplicates | 328 / 328 / 0 |
| New verified PDFs / actual new LFS bytes | 0 / 0 |
| Actions #660 attempts / failures | 0 / 0 |
| Actions #660 permission / item retry-cooldown skips | 256 / 9 |
| Existing priority PDFs / existing bytes reverified | 30 / 34,807,855 |
| LFS tracked / hash checked | 2,490 / 80 |
| Archived but unindexed | 278 |

The 34,807,855 bytes are existing payloads reverified, not new uploads. The 0 source-cooldown skip count is consistent with the script: host arrays enumerate active cooldown hosts, while numeric counters count candidate items that reach the cooldown check; permission checks occur first. The 256 permission-skipped candidates do not increment cooldown counters.

The queue and manifest are unchanged from the start of this run. No PDF media was downloaded or uploaded. Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded and pointer-verified; neither was requeued.

### Historical gaps and blockers

No historical candidate/PDF was added. Outstanding: original/as-enacted Income-tax Act 1961 and amendments; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts and CBIC instruments; treaties; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions. The latest integrity snapshot shows 278 archived-but-unindexed and 80 of 2,490 LFS objects hash-checked. Full LFS audit and subject/year reconciliation remain incomplete.

eGazette strict-TLS/HTTP 502; CBIC direct timeout/502; GSTAT TLS handshake/timeouts; DGTR catalogue timeouts; ITAT order mapping unresolved; CESTAT CAPTCHA-gated; MEA treaty database HTTP 403; legacy Income Tax API manual cooldown through 2026-11-03T20:15:24Z; Notification 139 per-item cooldown through 2026-11-04T09:23:34Z. No TLS/CAPTCHA bypass or third-party media.

Detailed run report: [Live-first official release sweep](reports/2026/11/03/140933Z-live-first-official-release-sweep-cbic-candidate-reconciliation.md).

---

## Live operational delta — 3 November 2026, 18:50 IST (2026-11-03T13:20:13Z)

Coverage remains incomplete. No new current tax-law instrument was verified in the 12:04:47Z–13:20:13Z window. GSTAT has a 03-Nov Latest Updates listing observation but conflicts with its official 01-Aug archive/detail date. CBIC consolidated CGST Act section 34 shows Finance Act 2026 section 154 as “yet to be notified”.

| Measure | Live value |
|---|---:|
| Manifest records / downloaded / pending | 2,704 / 2,703 / 1 |
| PDF records / downloaded PDFs | 2,693 / 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Queue records / unique IDs / duplicates | 328 / 328 / 0 |
| New verified PDFs / actual new LFS bytes | 0 / 0 |
| Actions #660 attempts / failures | 0 / 0 |
| Actions #660 permission / item cooldown skips | 256 / 9 |
| Existing priority PDFs reverified | 30 |
| Existing priority bytes reverified | 34,807,855 |
| LFS tracked / hash checked | 2,490 / 80 |
| Indexed / not indexed / stale | 2,428 / 278 / 0 |

The queue stale unique_candidate_count was corrected from 326 to 328. The 34,807,855 bytes are existing media, not new uploads. Manifest totals are declared metadata, not a full-archive payload rehash. The 13:17:27Z manifest snapshot reports 258 permission skips; Actions #660 log reports 256.

### Historical gaps

No historical candidate/PDF added. Prior India Code candidates remain reproduction-terms and raw-binary validation pending. Outstanding: Income-tax Act 1961 and amendments; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills; post-2017 GST Acts/CBIC instruments; treaties; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions. Latest integrity snapshot: 278 archived-but-unindexed; 80 of 2,490 LFS objects hash-checked. No family is complete.

### Operational blockers

eGazette strict-TLS/HTTP 502; legacy Income Tax API 11 prior HTTP 403s with cooldown; Notification 139 per-item cooldown to 2026-11-04T09:23:34Z; CBIC direct timeout; GSTAT timeout/strict-TLS issuer errors and date conflict; DGTR timeouts; ITAT order mapping; CESTAT CAPTCHA; MEA treaty HTTP 403. No TLS/CAPTCHA bypass or third-party media.

### Automation

Separate hourly automation remains enabled with no end date. Repository workflow cron remains 21 * * * * UTC; latest scheduled Actions run #660, with no #661 observed through 13:20:13Z. Repository workflow enabled-state API flag remains unverified.

---
## Live operational delta — 3 November 2026, 17:34 IST (12:04:47Z)

**Coverage remains incomplete.** No new current tax-law instrument was found in the 11:04:38Z–12:04:47Z discovery window. Notification 139/2026 remains the latest Income Tax Department news entry and was already queued. Its raw official PDF binary was independently verified in a separate sandbox (320,031 bytes; %PDF-1.7; SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a), but no LFS pointer or manifest record exists. It is **not archived**. The queue now records this verification while preserving the next eligible retry at 2026-11-04T09:23:34Z.

| Measure | Live value |
|---|---:|
| Manifest records / downloaded / pending | 2,704 / 2,703 / 1 |
| PDF records / downloaded PDFs | 2,693 / 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Declared bytes on downloaded records | 1,814,152,498 |
| Queue candidates / unique IDs / duplicates | 328 / 328 / 0 |
| Populated PDF URL fields / blank fields | 216 / 112 |
| New verified PDFs / actual new LFS bytes | 0 / 0 |
| Latest scheduled Actions #660 attempts / failures | 0 / 0 |
| Permission skips / per-item cooldown skips | 258 / 9 |
| Existing priority PDFs reverified | 30 |
| Existing priority payload bytes reverified | 34,807,855 |

The manifest totals are declared metadata, not a fresh full-archive payload rehash. The 34,807,855 bytes are existing media re-materialized and verified, not new uploads. The current queue contains Notification 139/2026, but the manifest does not.

### Current official-source findings

- Income Tax e-Filing latest-news page: 03-Nov entry for Notification 139/2026; official four-page PDF text confirms G.S.R. 961(E), Rule 189A and Form 112A, effective on Gazette publication 30-Oct-2026. Raw binary metadata is recorded in the queue; LFS ingestion remains pending.
- eGazette visible 03-Nov extraordinary row: Ministry of Railways. Visible 02-Nov Ministry of Finance row: government-security auction, not tax law. No new tax item identified in the visible latest rows.
- CBIC: latest visible dated batch remains 28-Oct-2026, including Notification 10/2026-Central Tax (Rate), already queued. Direct Tax Information Portal retrieval timed out.
- GST Council: official FAQ index lists FAQs on the 57th-meeting recommendations of 08-Oct-2026. Already queued as nonbinding explanatory material; prior permission is required for reproduction.
- Supreme Court: Latest Orders page returned no records. Delhi High Court's 03-Nov pronouncement PDFs were inspected; no tax/GST/customs/income/excise matches. No new substantive SC/HC/ITAT/CESTAT/GSTAT judgment was verified.

### Source blockers and rights holds

- GSTAT: runner endpoints continue to fail strict TLS with certificate issuer/handshake errors.
- DGTR: three official catalogue page timeouts.
- Legacy Income Tax API: 11 previous HTTP 403 failures; cooldown through 2026-11-03T20:15:24Z.
- eGazette: direct media remains subject to per-item cooldown; no TLS bypass.
- CBIC Tax Information Portal: direct retrieval timeout and reproduction-terms review.
- GST Council FAQ, DGTR, CBIC and India Code candidates remain under their recorded reproduction-permission holds.

### Historical coverage priorities

No historical candidate or PDF was added this interval. Outstanding high-value families remain: original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025; Income-tax Rules 1962/2026 and amendments; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts and CBIC instruments; DTAA/TIEA/MoU protocols; annual forms/schemas/validation rules; and substantive SC/HC/ITAT/CESTAT/GSTAT decisions. No subject/year family is complete.

## Live operational snapshot — 3 November 2026, 16:34 IST (2026-11-03T11:04:38Z)

**Coverage remains incomplete.** The latest official-source sweep found zero new current tax-law instruments. It added two historical official-source candidates, both pending reproduction-terms review and raw-binary validation. The latest Income Tax news row remains Notification 139/2026, already queued.

| Measure | Live value |
|---|---:|
| Manifest records / downloaded / pending | 2,704 / 2,703 / 1 |
| PDF records / downloaded PDFs | 2,693 / 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Declared bytes on downloaded records | 1,814,152,498 |
| Queue candidates / unique IDs / duplicates | 328 / 328 / 0 |
| Populated PDF URL fields / blank fields | 216 / 112 |
| New verified PDFs / actual new LFS bytes | 0 / 0 |
| Scheduled Actions run #660 attempts / failures | 0 / 0 |
| Permission skips / per-item cooldown skips | 256 / 9 |
| Existing priority PDFs reverified | 30 |
| Existing priority payload bytes reverified | 34,807,855 |

The manifest's byte total is declared metadata, not a fresh full-archive rehash. The current Actions #660 summary was taken from its logs; the committed manifest's embedded summary remains at 10:38:21Z because the workflow intentionally discarded a timestamp/summary-only delta.

### New historical inventory leads

- Notification No. 18/2011-Central Excise (N.T.), G.S.R. 580(E), dated 28-Jul-2011: official India Code upload PDF text confirms it appoints 01-Aug-2011 for commencement of section 62 of Finance Act 2011. Queue status: terms review pending; no binary archived.
- CBDT Circular No. 01/2015, dated 21-Jan-2015: official India Code upload PDF text confirms 59 pages of explanatory notes to Finance (No. 2) Act 2014. Queue status: terms review pending; no binary archived.
- Finance Act 2011 is Act No. 8 of 2011; official Notification 18/2011 and a Legislative Department report confirm the number. Original Act text remains unresolved.
- Finance (No. 2) Act 2014 is Act No. 25 of 2014, assented 06-Aug-2014, confirmed by official CBDT Circular 01/2015. It remains distinct from Finance Act 2014 (Act No. 11 of 2014); original Act text remains unresolved.

### Latest official-source sweep

- Income Tax e-Filing: 03-Nov row for Notification 139/2026 remains latest; already queued. Raw PDF binary remains pending; retry cooldown through 2026-11-04T09:23:34Z.
- CBIC-GST sitemap/home and Courier advisory/news indexes: reachable from the runner; zero new candidates.
- eGazette: strict-TLS live discovery completed; zero new eligible PDFs.
- GST Council: 57th meeting recommendations dated 08-Oct-2026 remain latest visible press release; nonbinding until implemented.
- DGTR: three runner catalogue timeouts; no new dated instrument verified.
- GSTAT: four strict-TLS certificate-verification failures.
- Supreme Court: official Latest Orders page returned no records; no new substantive tax order verified.
- India Code: legacy indiacode.nic.in redirects to indiacode.gov.in. New landing page exposed no readable catalogue text in this web inspection. upload.indiacode.nic.in returned official PDF text views, but reproduction terms remain unresolved.

### Ingestion and integrity

[Actions #660](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41623983732) was an actual scheduled event and concluded successfully. Its current-run log reports 0 attempts, 0 failures, 0 new PDFs and 0 new LFS bytes; 256 permission skips; 9 per-item retry-cooldown skips. It verified 30 existing priority PDFs (34,807,855 bytes) with zero media/first-page failures. These are existing bytes, not new uploads.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 payloads and LFS pointers passed. Two constituent mappings and one Gazette 277401 identity recheck remain pending.

### Historical gaps

1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 with amendment chains and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, including 2010–2014 originals and the distinct 2014 Finance (No. 2) Act.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders.

The last recorded inventory identified 278 archived-but-unindexed documents. The last full LFS hash audit checked 80 of 2,488 tracked objects. Subject/year reconciliation and full LFS hash reconciliation remain incomplete.

## Live operational snapshot — 3 November 2026, 15:35 IST (2026-11-03T10:05:02Z)

**Coverage remains incomplete.** One new official Income Tax e-Filing news row surfaced CBDT Notification No. 139/2026 (dated 30-Oct-2026). Its linked official four-page PDF text view confirms G.S.R. 961(E), the Income-tax (Eighth Amendment) Rules, 2026 and Rule 189A; Rule 1(2) makes it effective on Gazette publication, 30-Oct-2026. The candidate was promoted to live-release priority and a probable duplicate Gazette 277540 queue entry was consolidated. The raw PDF binary, byte count, SHA-256 and LFS pointer remain unverified; it is not archived.

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending identity review | 1 |
| PDF records / downloaded PDFs | 2,693 / 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Queue candidates / unique IDs | 326 / 326 |
| Duplicate queue IDs | 0 |
| Populated PDF URL fields / blank fields | 214 / 112 |
| New verified PDFs / new LFS bytes | 0 / 0 |
| Actions #657 attempts / failures | 0 / 0 |
| Actions #657 permission skips | 256 |
| Actions #657 per-item cooldown skips | 10 |

A populated queue URL or parsed web PDF text is not proof of an archived PDF binary. The manifest's byte total is declared metadata, not a fresh full-archive rehash. The manifest's #657 run summary is timestamped 09:43:37Z and still records 327 queued at that time; the current queue is 326 after the metadata dedup. The manifest was deliberately not edited because no media was added.

### Latest official-source sweep

- **Income Tax:** official e-Filing latest-news row dated 03-Nov-2026 links Notification No. 139/2026, dated 30-Oct-2026. Official PDF text confirms G.S.R. 961(E), Income-tax (Eighth Amendment) Rules, 2026, Rule 189A and Form No. 112A. Effective date: 30-Oct-2026 by Rule 1(2). The official reproduction policy permits accurate reproduction with source attribution, excluding third-party material. Raw binary download failed in the orchestration container; preserve the 24-hour item cooldown through 2026-11-04T09:23:34Z. [Official index](https://www.incometax.gov.in/iec/foportal/latest-news) · [Official PDF](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-No-139-2026.pdf).
- **CBIC:** CBIC-GST homepage and official Notification No. 03/2026-HSNS Cess PDF are accessible. This 20-May-2026 G.S.R. 381(E) Second Amendment Rules notification is already downloaded (578,866 bytes; SHA-256 and LFS pointer match). CBIC Tax Information Portal root timed out; no new 03-Nov CBIC instrument verified.
- **GST Council:** 57th-meeting recommendations dated 08-Oct-2026 remain the latest visible press release and are nonbinding until implemented by operative instruments.
- **DGTR:** 02-Nov Copolymer Polyol PUC/PCN methodology communication remains queued; procedural, not a duty-imposition notification.
- **GSTAT:** 24-Sep E-Journal announcement says judgments through 31-Aug-2026; already queued as an index source. Direct page timed out; no individual judgment PDF verified.
- **Courts:** Delhi High Court 02-Nov and 03-Nov pronouncement schedules were inspected; no tax/GST/customs/excise terms found. They are listing aids, not judgments. Supreme Court 03-Nov cause list is not a judgment; no new substantive tax order verified. ITAT cause/pronouncement lists are not individual orders; CESTAT remains CAPTCHA-gated.

### Ingestion and integrity

[Actions #657](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41612215328) was a manual dispatch, conclusion success: 0 attempts, 0 failures, 0 new PDFs, 0 new LFS bytes; 256 permission skips; 10 per-item retry-cooldown skips; 30 existing priority PDFs (34,807,855 bytes) reverified with zero media/first-page failures. Notification 121/2026 and DGIT(Systems) Notification 3/2026 payloads passed; their current pointer OIDs/sizes match the manifest. These are existing bytes, not new uploads.

- Pending manifest identity review remains Gazette 277401 (Titanium Dioxide).
- The last recorded inventory identified 278 archived-but-unindexed documents.
- The last full LFS hash audit checked 80 of 2,488 tracked objects.
- Full LFS hash and subject/year catalogue reconciliation remain incomplete.

### Source blockers

- www.incometax.gov.in: HTML and PDF text view work; raw binary retrieval from this orchestration container failed. Per-item cooldown until 2026-11-04T09:23:34Z.
- egazette.gov.in: Gazette 277540 direct binary remains unresolved; alternate e-Filing PDF text is available, but the Gazette binary was not cross-checked.
- www.incometaxindia.gov.in: prior 11 HTTP 403 failures; source cooldown through 2026-11-03T20:15:24Z.
- taxinformation.cbic.gov.in: root timeout; cbic-gst.gov.in homepage/PDF text works.
- gstat.gov.in: direct timeout; E-Journal index source already queued.
- www.mea.gov.in: HTTP 403.
- itat.gov.in: individual order PDF resolution remains blocked by prior HTTP 502.
- cestat.gov.in: CAPTCHA-gated; no bypass.
- dgtr.gov.in: prior catalogue timeouts and reproduction-permission holds remain.

No TLS checks were disabled and no CAPTCHA was bypassed.

### Highest-priority historical gaps

1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 amendment chains and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially unresolved 2010–2014 originals.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

### Scheduling

The separate NeuroTrom Tax-Law Hourly Updates automation remains enabled hourly with no end date. The repository workflow YAML still declares 21 * * * * UTC; latest observed scheduled run is #651 at 02:55:57Z, while #657 was manual. The repository workflow enabled-state API was not directly verified.

[Latest live-first checkpoint](LATEST.md)

---

## Live operational snapshot — 3 November 2026, 14:41 IST

**Coverage remains incomplete.** The live-first sweep from 08:16:07Z to 09:11:12Z found no new primary-verified tax-law instrument, no new queue ID, no new historical candidate, no new verified PDF and no new LFS bytes.

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending identity review | 1 |
| PDF records / downloaded PDFs | 2,693 / 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Queue candidates / unique IDs | 326 / 326 |
| Duplicate queue IDs | 0 |
| Populated `pdf_url` fields / blank fields | 214 / 112 |
| URLs ending literally in `.pdf` | 132 |
| New verified PDFs / new LFS bytes | 0 / 0 |
| Actions #656 attempts / failures | 0 / 0 |
| Actions #656 permission skips | 256 |
| Actions #656 source cooldown skips | 9 |

A populated queue `pdf_url` is not proof that a direct PDF binary is retrievable. The manifest's 1,814,974,366 bytes are declared metadata, not a fresh full-archive rehash.

### Latest official-source sweep

- Income Tax e-Filing's latest dated news row remains 27-Oct-2026. Its linked official PDF is final Notification 137/2026, G.S.R. 901(E), dated 19-Oct-2026; the rules take effect on Gazette publication. The existing Gazette 277288 archive record is retained; no duplicate was added.
- CBIC Tax Information Portal's latest visible dated batch remains 28-Oct-2026; Notification 10/2026-Central Tax (Rate) is already queued.
- GST Council's latest visible press release remains the 57th-meeting recommendations dated 08-Oct-2026 (nonbinding until implemented).
- DGTR's 02-Nov-2026 Copolymer Polyol PUC/PCN methodology communication is already queued and remains subject to prior reproduction permission.
- eGazette direct homepage retrieval timed out in this web pass; Actions #656 discovery queued no new candidate. Gazette 277588 remains unclassified and pending primary PDF identity.
- Supreme Court 03-Nov cause-list entries are listings, not judgments; the Latest Orders page returned no records. No new substantive SC/HC/ITAT/CESTAT/GSTAT tax decision was primary-verified.

### Operational blockers

- Reproduction permission is the dominant gate: 256 candidates were skipped in Actions #656.
- Nine source/manual cooldown skips cover the same candidates, principally eGazette and the legacy Income Tax host. eGazette cooldown is recorded through 09:35:39Z; legacy Income Tax HTTP-403 cooldown through 20:15:24Z on 03-Nov.
- GSTAT has four prior strict-TLS issuer failures and current retrieval timeouts; DGTR had three catalogue timeouts; ITAT direct retrieval previously returned HTTP 502; CESTAT remains CAPTCHA-gated; CBIC direct PDF retrieval/terms remain unresolved.
- No TLS verification was disabled and no CAPTCHA was bypassed.

### Integrity and coverage status

- Recursive live tree: 4,076 entries, 2,713 PDF paths, not truncated; all 2,693 manifest PDF paths are present; 20 additional PDF paths are sample/fixture paths.
- Actions #656 verified 30 existing priority PDF payloads totalling 34,807,855 bytes, with zero media/first-page failures. These are existing bytes, not new uploads.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 pointer OIDs/sizes match the manifest; both actual payloads and first pages were reverified in #656.
- The last recorded inventory identified 278 archived-but-unindexed documents. The last full-LFS audit checked only 80 of 2,488 tracked objects. Full LFS hash and subject/year catalogue reconciliation remain incomplete.
- Pending manifest identity review remains Gazette 277401 (Titanium Dioxide). Do not count it as verified media.

### Highest-priority historical gaps

1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 amendment chains and corrigenda.
3. Finance Acts, Bills and memoranda by year, including unresolved 2010–2014 originals.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

### Scheduling

The repository workflow YAML still declares `21 * * * *` UTC. Latest observed scheduled Actions run is #651 at 02:55:57Z; #656 at 07:35:07Z was manual. No later scheduled event appears in the latest run list through 07:35Z; repository workflow enabled-state remains unverified. The separate NeuroTrom Tax-Law Hourly Updates automation remains enabled hourly with no end date.

[Latest live-first checkpoint and report](LATEST.md)


---


- Queue: **326 unique candidates**, 0 duplicate IDs; 213 with PDF URLs and 113 without.
- New queue records in this pass: JNCH PN 136/2026 (official Customs operational notice, reproduction permission pending) and a Bombay High Court interim-order lead (official court PDF unresolved). No new tax-law instrument or PDF was verified.
- Manifest: last independently reconciled 2,704 records, 2,703 downloaded, 1 pending identity review, 2,693 PDF records, 2,692 downloaded PDFs, and 1,814,974,366 declared total bytes. Current manifest summary records no new files or bytes; no manifest/LFS changes in this pass.
- Last directly inspectable Actions job #648: success but 0 download attempts, 0 new PDFs and 0 new LFS bytes; 30 existing priority PDFs / 34,807,855 existing bytes checked.
- Source blockers: eGazette TLS/timeouts and item cooldowns; CBIC direct timeout; GSTAT strict-TLS failures; DGTR timeouts and reproduction permission; Income Tax headless API HTTP 403 cooldown; CESTAT CAPTCHA.
- Coverage remains incomplete: 278 archived-but-unindexed records; 2,489 tracked LFS objects with 80 previously hash-checked; subject/year catalogue reconciliation and full LFS hash audit remain open.

### New high-value Customs/court leads

1. **JNCH Public Notice 136/2026 (27-Oct-2026):** official notice communicates Bombay HC interim stay in Aegon Shipping matter. The PDF link and text are available on the official JNCH domain, but the page states all rights reserved. Metadata/direct link only; no PDF reproduction until permission or a lawful rights basis is documented.
2. **Bombay HC interim order (16-Oct-2026):** IA 6232/2026 in Customs Appeal 61/2026, Aegon Shipping India Pvt. Ltd. v. Commissioner of Customs, Nhava Sheva (General). JNCH PN136 is the official reference; official court copy remains unresolved. Do not use third-party mirrors as official archive media.

No subject/year family is declared complete.

The source registry was reconciled after full blob retrieval; it now records this run, live manifest counts, queue integrity, source blockers and preserved historical checkpoints. Final source-registry blob SHA: `ddace99f767ed5cc70ea8df54a7c90012f36f42d`.

---
## Live-first checkpoint — 3 November 2026, 03:33 IST (2 November 2026, 22:03 UTC)

- **Release window:** 2026-11-02T21:04:14Z to 2026-11-02T22:03:24Z. New primary-verified tax-law instruments: **0**; new official listing candidates: **0**; new guidance candidates: **0**; new historical candidates: **0**; existing candidates enriched: **0**.
- **Official listings:** eGazette's latest visible extraordinary rows were Gazette 277575 (02-Nov-2026, Rural Development Rules; outside tax scope) and Gazette 277574 (01-Nov-2026, Ministry of Finance; already queued, but exact instrument identity/direct official PDF remain unresolved). No legal classification was changed from an index row. CBIC's latest visible dated item remains Notification 10/2026-Central Tax (Rate), 28-Oct-2026, already queued. GST Council's 57th-meeting recommendations dated 08-Oct-2026 remain nonbinding until implemented.
- **Income Tax e-Filing guidance:** FADS landing page, FAQ, payment user manual and Form 1 user manual were checked. They are HTML pages, no direct PDF attachments or fixed publication/revision date were found; the existing FADS guidance candidate already covers them. Notification 137/2026 remains in the archive and was not requeued.
- **Court/tribunal discovery:** Delhi High Court's 03-Nov-2026 combined and supplementary pronouncement schedules were reviewed; no substantive tax judgment was identified. The supplementary schedule concerns W.P.(C) 13167/2025, not a tax matter. Supreme Court cause-list material was not treated as judgment text. No new substantive SC/HC/ITAT/CESTAT/GSTAT judgment PDF was verified.
- **Latest inspected repository Actions:** [#646](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41529686033), event `workflow_dispatch`, conclusion `success` (not a scheduled event): 0 download attempts, 0 failures, 0 new PDFs, 0 actual LFS bytes uploaded, 253 permission skips, 0 source-cooldown skips, 0 ingestion-stage manual-cooldown skips, and 9 eGazette per-item retry-cooldown skips. The priority LFS verifier re-materialized and verified 30 existing PDFs (34,807,855 bytes), with 0 media/first-page failures; this is **existing-media verification, not new upload**. Two constituent mappings and one explicit recheck remain pending.
- **Runner source sweep:** 40 official portal pages checked; 7 index failures (4 GSTAT strict-TLS issuer-chain failures; 3 DGTR timeouts). One portal-discovery manual cooldown skip prevented the Income Tax headless API check; the 24-hour HTTP 403 cooldown is recorded through 2026-11-03T20:15:24Z. The eGazette live discovery added 0 candidates, skipped 3 already queued, and the ingestion stage skipped 9 items under individual retry cooldowns. No TLS, CAPTCHA or reproduction-permission bypass was used.
- **Manifest:** 2,703 records; 2,702 downloaded; 1 pending identity verification; 2,692 PDF records; 2,691 downloaded PDFs; 1,809,049,686 declared PDF-path bytes; 1,808,227,818 downloaded PDF-path bytes; **1,814,315,486 total declared bytes**. Pending PDF identity: Gazette 277401, Titanium Dioxide.
- **Queue:** 323 documents; 323 unique IDs; 0 duplicates; 211 candidates have a PDF URL and 112 do not.
- **Full recursive tree at start:** main `5a0f880c2c99c1741992bca1ab76d775f83d4869`, tree `540be6eda9ed7de086e9a548a35876083605a1e7`; 4,064 entries, 2,712 PDF paths, no truncation; 0 manifest PDF paths missing; 20 extra sample/fixture PDFs; 0 unmanifested non-sample PDFs. This is a path crosswalk, not a full rehash of all 2,488 LFS objects.
- **Protected notifications:** Notification 121/2026 (421,278 bytes), DGIT(Systems) Notification 3/2026 (929,515 bytes), and Notification 137/2026 / Rule 281A-Form 173A (2,070,763 bytes) have pointer OIDs/sizes matching the manifest. All three were included in the 30-PDF priority media verification. None was requeued.
- **Historical coverage remains incomplete:** 278 archived-but-unindexed documents; 2,488 tracked LFS objects with only 80 hash-checked; full LFS hash audit and subject/year catalogue reconciliation remain incomplete. Highest-priority gaps remain the original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts and CBIC instruments; treaty texts/protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments. The consolidated India Code Act 1961 URL remains a terms-held candidate, not the original Act and not archived.
- **Scheduling:** separate hourly automation is directly confirmed enabled with no end date. Repository workflow YAML still declares `21 * * * *` UTC. Latest scheduled Actions event observed is #645 (20:49:16Z); #646 is manual. The 21:21Z schedule event is absent from the latest run listing; the next 22:21Z slot had not yet occurred. Workflow enabled-state API flag is not directly verified.
- No subject/year family is complete. Queue and manifest were unchanged; no new legal-media inventory is claimed.

---

## Collector compatibility correction — India Code Act 1961 URL

The direct official India Code bitstream URL is now the candidate's primary `pdf_url` and `direct_document_url`. The previous `upload.indiacode.nic.in/showfile` URL is preserved as an alternate. This matters because `scripts/ingest_official_pdfs.py` reads `pdf_url` or `direct_document_url`; it does not consume `alternate_official_pdf_url` alone.

**Rights remain unresolved:** `collection_permission_status=terms_review_pending`. The collector must skip this item until reproduction terms are resolved. No download was attempted; no PDF binary, byte count, SHA-256 or LFS pointer is claimed.

## Historical backfill enrichment — 3 November 2026, 02:34 IST

- Existing candidate enriched: `indiacode-income-tax-act-1961-official-text-version-status-pending`.
- Added alternate official India Code bitstream URL: https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf
- Official catalogue identifies Act ID 196143 / Act 43 of 1961, enacted 13 September 1961, enforcement date 1 April 1962. PDF text identifies the Act and date; section 1(3) states commencement on 1 April 1962.
- Latest positive amendment reference located in this official PDF: **Act 7 of 2019, section 8 (effective 1 April 2020)**. This supersedes the earlier Act 13 of 2018 reference as the latest positive match found. The exact last amendment incorporated remains unknown; no consolidated cutoff is asserted. The PDF itself says “Subject to verification and confirmation by the Department.”
- This is a consolidated amended text, **not** the original as-enacted Act. The original Gazette binary remains unresolved.
- Web text was parsed, but no raw PDF bytes, `%PDF-` signature, byte count, SHA-256, runner final URL or LFS pointer were verified. Reproduction terms remain `terms_review_pending`; the item is not archived.
- New historical candidates: 0. New verified PDFs: 0. New LFS bytes: 0.

The India Code consolidated Act 1961 candidate has a direct official bitstream URL, but no binary archival validation or rights clearance. It does not close the original-as-enacted Act gap.

## Live-first checkpoint — 3 November 2026, 02:34 IST

- New primary-verified tax-law instruments: **0**; new official candidates: **0**; new verified PDFs/LFS bytes: **0**.
- Latest inspected scheduled collector run: [Actions #645](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41522687174), event `schedule`, conclusion `success`; 0 attempts, 0 failures, 0 new PDFs, 0 bytes, 253 permission skips and 9 eGazette item-cooldown skips.
- Live manifest: 2,703 records (2,702 downloaded, 1 pending identity verification); 2,692 PDF paths, 2,691 downloaded; total declared bytes **1,814,315,486**.
- Live queue: 323 unique IDs, 0 duplicates.
- Full recursive tree at main `fdcd697e0b477f98d626a472dc81de2ddccafac8`: 4,062 entries, 2,712 PDF paths, no truncation; all 2,692 manifest PDF paths present; 20 extras are sample/fixture PDFs.
- Protected Notifications 121/2026, 3/2026 and 137/2026 have live LFS pointer OIDs/sizes matching their manifest records; underlying payloads were not rehashed in this pass.
- Historical coverage remains incomplete: 278 archived-but-unindexed documents; 2,488 tracked LFS objects with 80 hash-checked; subject/year catalogues not reconciled.
- The hourly automation remains enabled with no end date. The repository workflow's scheduled event #645 was observed; its YAML cron remains `21 * * * *` UTC.

No coverage family is declared complete. Historical catalogue gaps and LFS verification backlog remain open; this checkpoint changes no legal-media inventory.

---

# Live coverage checkpoint — 2026-11-02T19:04:07Z (2026-11-03 00:34 IST)

- **Priority:** discover new official Indian tax-law releases first on every run; continue historical backfill as a secondary, parallel workstream. Historical completion must never gate live monitoring.
- **Release window:** 2026-11-02T18:10:55Z to 2026-11-02T19:04:07Z. New primary-verified tax-law instruments: **0**. New official listing candidates: **0**. New historical candidate IDs: **0**. One existing high-value Supreme Court candidate was enriched with secondary metadata; queue count did not increase.
- **Supreme Court case-law follow-up:** existing candidate `sc-judgment-chetan-sabharwal-acit-29245-2019-2026-10-28` remains a historical candidate based on the official 28-Oct-2026 listing metadata. Secondary reports state neutral citation 2026 INSC 1163 and connected C.A. Nos. 13953–13956/2026, but the official viewer returned only a Loading HTML shell. Direct PDF, first-page identity and judgment body remain unresolved; no holding is promoted to primary verification and no media is archived.
- **Delhi High Court:** official 03-Nov-2026 combined and supplementary pronouncement schedules were reviewed. They list matters for pronouncement, not judgment bodies; no apparent tax-law matter was identified. No candidate was added.
- **Other official-source checks:** CBIC Tax Information Portal's latest visible dated update is 28-Oct-2026 (Notification 10/2026-Central Tax (Rate)); direct portal retrieval timed out. Income Tax e-Filing shows a 27-Oct-2026 update already represented by Notification 137/2026 in the manifest. GST Council's latest visible press release remains the 57th-meeting recommendations of 08-Oct-2026 (nonbinding until implemented). ITAT's latest visible pronouncement lists are dated 30-Oct-2026; 02-Nov uploads are administrative/bench/cause-list material. DGTR's 03-Nov homepage shows older 30-Sep investigation documents and future 04–06 Nov hearing notices; no new dated substantive instrument verified. eGazette yielded no indexed 03-Nov tax result and direct session retrieval remains unreliable. GSTAT direct retrieval timed out; prior strict-TLS issuer failures remain unresolved.
- **Queue:** 323 documents; 323 unique IDs; 0 duplicates. Existing Sabharwal candidate metadata enriched; no new candidate ID.
- **Manifest:** 2,703 records; 2,702 downloaded; 1 pending identity verification; 2,692 PDF records; 2,691 downloaded PDFs; 1,809,049,686 declared PDF-path bytes; 1,808,227,818 downloaded PDF-path bytes; **1,814,315,486 total declared bytes**. Manifest blob remains unchanged at `31dc87e4a6eda5648e82ae03ebc24fd2c9c9d50c`.
- **Media delta:** 0 new verified PDFs; 0 actual LFS bytes uploaded; 0 download attempts and 0 retrieval/validation failures in the latest inspected Actions run. Do not confuse workflow conclusion success with media progress.
- **Actions #643** ([run](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41492556109)): manual dispatch, success; 0 attempts, 0 failures, 0 new PDFs, 0 new bytes, 253 permission skips, 9 eGazette per-item retry-cooldown skips, 0 source-cooldown skips, priority LFS verification step success. Manual cooldown hosts recorded: www.incometaxindia.gov.in and www.mea.gov.in; zero manual-cooldown skips were counted in this run.
- **Protected media pointers:** Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded; live LFS pointer OIDs and sizes match manifest SHA-256/byte counts (421,278 and 929,515 bytes respectively). Pointer files were checked; underlying payloads were not rehashed in this pass. Notification 137/2026 also remains downloaded (2,070,763 bytes; SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`) and was not requeued.
- **Tree crosswalk at start:** 4,059 entries; 2,712 PDF paths; no truncation; 0 manifest PDF paths missing; 20 sample/fixture PDF extras; 0 unmanifested non-sample PDFs. This is a path reconciliation, not a complete LFS payload rehash.
- **Historical coverage remains incomplete:** 278 archived-but-unindexed documents; 2,488 tracked LFS objects, only 80 hash-checked in the last recorded audit; full LFS hash audit incomplete; subject/year catalogues unreconciled. Highest-priority gaps: original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Income-tax Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts and CBIC instruments; treaty texts/protocols including the India–USA Indian-notified DTAA direct PDF/terms/effective-date discrepancy; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions.
- **Repository workflow:** YAML cron remains `21 * * * *` UTC. Latest observed scheduled run is #638 at 11:17 UTC on 02-Nov; schedule events for 12:21–18:21 UTC were not observed. The 19:21 UTC slot had not yet occurred at this checkpoint. Workflow enabled-state API flag remains unverified. Separate hourly automation is directly confirmed enabled with no end date. No subject/year family is complete.

---

# Live coverage checkpoint — 2026-11-02T18:10:55Z

- **Priority:** new official publication discovery first on every run; historical catalogue/backfill second and parallel. It must not wait for historical completion.
- New primary-verified tax-law instruments: 0; new official candidates: 0; new historical candidates: 0; new verified PDFs: 0; actual LFS bytes uploaded: 0.
- Official Gazette 277574 remains queued with Ministry of Finance listing/date (01-Nov-2026) verified, but exact instrument identity, direct PDF URL, operative text and effective date remain unresolved. Gazette 277581 remains issue-level scope review. Gazette 277575 and 277577–277580 were excluded as outside tax scope.
- CBIC-GST/GST Council/ITAT/Delhi HC/Supreme Court source checks yielded no newly verified substantive tax instrument or judgment. ITAT entries were administrative/bench/cause-list material; Delhi HC's combined pronouncement listing was not case-level inspected. Income Tax help-page search metadata did not establish a new dated version.
- Queue: 323 documents; 323 unique IDs; 0 duplicate IDs.
- Manifest: 2,703 records; 2,702 downloaded; 1 pending; 2,692 PDF records; 2,691 downloaded PDFs; 1,809,049,686 declared PDF-path bytes; 1,814,315,486 total declared bytes.
- Media delta: 0 new PDFs; 0 actual LFS bytes. Manifest intentionally unchanged.
- Actions #643: 0 attempts; 0 new PDFs; 0 bytes; 0 retrieval failures; 253 permission skips; 9 eGazette per-item cooldown skips; priority LFS step success. Latest scheduled repository run observed #638 (11:17 UTC); cron remains 21 * * * * UTC, but no later schedule event appears in the latest run listing. Workflow enabled-state API flag not directly verified.
- Current tree: 4,058 entries, 2,712 PDF paths, 0 missing manifest paths, 20 sample/fixture extras, 0 unmanifested non-sample PDFs; not truncated.
- Historical coverage remains incomplete: 278 archived-but-unindexed documents; 2,488 tracked LFS objects with 80 hash-checked; original/as-enacted Income-tax Act 1961, Income-tax Act 2025/Rules, Finance Acts/Bills, GST acts/instruments, treaty texts/protocols, annual forms/schemas and substantive court/tribunal judgments remain priority gaps. No subject/year family is complete.

---

# Live coverage checkpoint — 2026-11-02T17:06:56Z

- Current release window: no new primary-verified tax-law instrument identified since 16:09 UTC.
- Historical addition: one India–USA DTAA Indian-notified HTML-text candidate added; G.S.R. 992(E), 20-Dec-1990, corrected by G.S.R. 342(E), 12-Jul-1991. Direct PDF unresolved, reproduction terms pending, effective-date conflict recorded. Not counted as archived media.
- Queue: 323 unique candidates; 0 duplicate IDs.
- Manifest: 2,703 records; 2,702 downloaded; 1 pending; 2,692 PDF records; 2,691 downloaded PDFs; 1,809,049,686 declared PDF-path bytes; 1,814,315,486 total declared bytes.
- Media delta: 0 new verified PDFs; 0 actual LFS bytes. Manifest unchanged.
- Protected notifications: current LFS pointer OIDs/sizes for Notifications 121/2026, 3/2026 and 137/2026 match their manifest records; underlying payload checks remain those recorded by Actions #641 / 1-Nov-2026 23:17:11 UTC.
- Source blockers: eGazette per-item cooldowns through 3-Nov 03:47:11–03:47:31 UTC; GSTAT 4 strict-TLS issuer failures; DGTR 3 timeouts; legacy Income Tax India HTTP 403 through 19:42:39 UTC; MEA HTTP 403 through 23:30:05 UTC. No TLS or CAPTCHA bypass.
- Historical gaps: 278 archived-but-unindexed records; 2,488 tracked LFS objects with only 80 hash-checked; full LFS hash audit and subject/year catalogue reconciliation remain incomplete.
- Latest inspected Actions: #641 manual, 0 attempts / 0 failures / 0 new PDFs / 0 new bytes; latest observed scheduled run #638 at 11:17 UTC. Repository workflow enabled-state API flag not directly verified.

---

## Full recursive tree and CI verification — 2 November 2026

Validation workflow [#114](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41443264094) passed all 237 controller unit tests, including the two new weekly-Gazette scope-review/deduplication tests. Python compilation, temporary searchable-index build, shell syntax, SQLite FTS5 smoke tests and `git diff --check` passed.

Full recursive tree audit at main `c22bf40c6a96b84ea4325c52a3b8f095d37e18e9`: 4,053 entries, 2,712 PDF paths, no truncation; 2,692 manifest PDF paths all present; 0 missing; 20 extra sample/fixture PDFs; 0 unmanifested non-sample PDFs. This is a repository-tree crosswalk, not a full rehash of all LFS payloads.

No new PDF or LFS bytes were added. The manifest remains 2,703 records and 1,814,315,486 declared bytes. The queue remains 316 unique candidates. Historical coverage remains incomplete: 278 archived-but-unindexed documents; 2,488 tracked LFS objects, only 80 hash-checked.

## Verified archive correction — Notification 138/2026 (2 November 2026)

The earlier unresolved-source entry for Notification 138/2026 is superseded. The existing official Gazette 277478 PDF was re-materialized and parsed in Actions #639. First-page Gazette issue identity and full-document constituent groups for Notification 138/2026, S.O. 5855(E) and International Rice Research Institute all matched.

- Official source/final URL: https://egazette.gov.in/WriteReadData/2026/277478.pdf
- Actual PDF bytes: 393,005
- SHA-256: `9d49656929fb871622d797b865620afe98b3ba2506bada2c54bcb6546a0db9c6`
- Manifest status: downloaded; first-page identity verified.
- Current Git LFS pointer OID and size: match manifest.
- Actions #639 priority LFS audit: actual payload re-materialized and parsed at 12:19:02 UTC.
- New media uploaded this run: 0 bytes. This is existing archive revalidation, not a new download.

Notification 138/2026 is removed from the current pending-scope list and the stale source blocker is resolved. Gazette 277477 remains unresolved. The separate legacy Income Tax portal HTTP 403 cooldown does not invalidate the archived eGazette record. Reproduction/reuse terms were not independently re-reviewed.

Actions #639 also verified 30 existing priority PDF payloads with zero media/first-page failures; two constituent mappings (India–Mauritius S.O. 5611(E) and Gazette 277559 Notifications 55/2026/56/2026) and one explicit Gazette 277401 recheck remain pending. Full archive coverage and LFS hash audit remain incomplete.

## Live coverage reconciliation — 2 November 2026, 17:37 IST

- **Manifest:** 2,703 records; 2,702 downloaded; 1 pending; 2,692 PDF records; 2,691 downloaded PDFs; 1,809,049,686 declared PDF-path bytes; 1,814,315,486 total declared bytes.
- **Queue:** 316 unique candidates; zero duplicate IDs. Two official weekly Gazette issue containers (277581 and 277551) are queued for scope review only; neither is classified as a tax-law instrument.
- **Current media delta:** 0 new verified PDFs; 0 actual new LFS bytes. Manifest unchanged.
- **Weekly Gazette coverage:** 277581 (issue 24-Oct, published 02-Nov, Weekly Part II Section 3(1)) and 277551 (issue/published 31-Oct, Weekly Part I Section 1) are multi-ministry/multi-subject issue candidates. Full issue PDFs/contents remain unresolved; constituent tax/treaty instruments must be queued separately after inspection.
- **GST Council FAQ metadata:** 08-Oct-2026 is the 57th meeting date, not a verified FAQ publication date; queue metadata corrected.
- **Historical index/media gaps:** 278 archived-but-unindexed documents; 2,488 tracked LFS objects; 80 hash-checked; full LFS hash audit incomplete.
- **Coverage remains incomplete.** Subject/year catalogue reconciliation is still required for Income-tax Acts/Rules, Finance Acts/Bills, GST/CBIC instruments, treaties and court/tribunal judgments.

The eGazette discovery script now includes weekly multi-subject issue rows as unclassified scope-review candidates; it does not infer tax-law status from the Gazette index or guess PDF URLs.


## Live coverage reconciliation — 2 November 2026, 17:06 IST

- **Manifest:** 2,703 records; 2,702 downloaded; 1 pending; 2,692 PDF records; 2,691 downloaded PDFs; 1,809,049,686 declared PDF-path bytes; 1,814,315,486 total declared bytes.
- **Queue:** 314 unique candidates; zero duplicate IDs. One new historical CESTAT candidate was added; no new tax-law release candidate.
- **Tree crosswalk:** 4,051 entries; 2,712 PDF paths; zero missing manifest PDF paths; 20 sample/fixture extras; zero unmanifested non-sample PDFs; recursive tree not truncated.
- **Actions #638:** scheduled run completed successfully but had 0 attempts, 0 failures, 0 new PDFs and 0 new LFS bytes. It skipped 245 items for reproduction permission and 9 under source cooldown. Thirty existing priority LFS objects passed verification, 0 failed, 1 remains pending; 34,807,855 existing payload bytes were materialized.
- **New CESTAT historical candidate:** Final Order 51140-51143/2026, Diary 53254/2016, official case-status metadata reports Disposed and order date 02-Jul-2026. No order PDF, holding, first-page identity or LFS media is verified; final-order search is CAPTCHA-gated and commercial reproduction permission remains pending.
- **Existing CESTAT Sodexo batch:** Diary 87562/2018 directly reports Disposed/Final Order 86223-86232/2026 dated 08-Oct-2026; five other direct case pages still report Pending while official search-index snippets report Disposed. Preserve the discrepancy; no batch order PDF or holding claimed.
- **Protected notifications:** CBDT Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded; neither was requeued.
- **Coverage remains incomplete:** 278 archived-but-unindexed documents; 2,488 tracked LFS objects, only 80 hash-checked; full LFS hash audit false. Original Income-tax Act 1961, Act 2025/Rules, Finance Acts/Bills, GST legislation, treaties, forms/schemas and substantive SC/HC/ITAT/CESTAT/GSTAT case-law remain open.

No subject/year catalogue is declared complete. This live section supersedes older snapshots below where they report queue size 313 or describe the new CESTAT 51140-51143/2026 lead as undiscovered.

---

## Live coverage reconciliation — 2 November 2026, 15:40 IST

This section supersedes older snapshots below wherever they say Gazette 277559 is still catalogue-only, weekly Gazette 277581 has no verified issue date, or Notification 137/2026's manifest effective date is blank.

- **Manifest:** 2,703 records; 2,702 downloaded; 1 pending; 2,692 PDF records; 2,691 downloaded PDFs; 1,809,049,686 declared PDF-path bytes; 1,814,315,486 total declared bytes.
- **Queue:** 313 unique candidates; zero duplicate IDs. No new tax-law candidate was added in this pass.
- **Tree crosswalk:** 4,049 entries, 2,712 PDF paths, zero missing manifest PDF paths, 20 sample/fixture extras, zero unmanifested non-sample PDFs; recursive tree not truncated.
- **Gazette 277559:** live manifest status `downloaded`; official final URL `https://egazette.gov.in/WriteReadData/2026/277559.pdf`; %PDF- signature and Gazette 277559 first-page identity verified; actual payload 1,294,625 bytes; SHA-256 and LFS OID/size match. This is issue-level verification only. Notifications 55/2026 and 56/2026 remain unmapped and are not counted as separately verified instruments.
- **Gazette 277581:** official Recent Uploads listing establishes issue date 24-Oct-2026 and publication date 02-Nov-2026. Weekly multi-ministry issue; content/tax relevance unresolved; scope-review only, not a tax-law candidate.
- **Gazette 277451:** official listing issue date 26-Oct-2026, publication date 27-Oct-2026. Parent issue already queued; direct PDF retrieval remains blocked. Secondary constituent leads for Notifications 04/2026 and 05/2026 Central Tax remain non-primary and unverified.
- **Notification 137/2026:** already downloaded; manifest publication/effective date 19-Oct-2026; 2,070,763 bytes; SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`. Earlier notes claiming its effective date is blank are superseded.
- **Protected records:** Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded; their LFS pointers match current manifest OID/size.
- **Media delta:** zero new PDFs and zero new LFS bytes in this pass. Actions #636 priority LFS audit verified 30 existing PDFs, zero media/first-page failures, two constituent mappings pending and one explicit recheck pending.
- **Integrity:** 278 archived-but-unindexed documents; 2,488 tracked LFS objects; 80 hash-checked; full hash audit incomplete. Gazette 277401 remains the one pending manifest PDF identity.
- **Scope:** no subject/year family is declared complete.

[Detailed run report](reports/2026/11/02/1010Z-live-official-source-and-media-reconciliation.md)

---

## Live coverage reconciliation — 2 November 2026, 14:43 IST

- Manifest: 2,703 records; 2,702 downloaded; 1 pending; 2,692 PDF records; 2,691 downloaded PDFs; 1,809,049,686 declared PDF-path bytes; 1,814,315,486 total declared bytes. Last manifest summary is 08:10:06 UTC; it reports zero attempts, zero new files, zero bytes and zero failures, with 245 permission skips and 9 eGazette item cooldown skips.
- Queue: 313 unique candidates, zero duplicate IDs. One metadata-only CESTAT candidate was added for reported Final Order 86223-86232/2026 (08-Oct-2026, Mumbai Customs Division Bench 2). Six official case-detail search-index snapshots report the same order number/date, but opened pages for three associated diaries show Pending and omit final-order fields. The final-order search is CAPTCHA-gated and commercial reproduction permission is not established. No PDF URL or order holding is claimed.
- New 2-Nov eGazette listing review: 277580 (draft Drugs Rules amendment) is outside tax scope; 277579 has no established tax relevance; 277578 and 277577 are transport/land notices outside scope; weekly issue 277581 is multi-ministry; official homepage confirms publish date 02-Nov but no separate printed issue date. A prior 24-Oct observation is unverified. Its contents/tax relevance remain unresolved. No tax candidate was inferred from the weekly issue.
- No new primary-verified tax-law publication, PDF binary or LFS byte was added. The manifest was intentionally unchanged.
- Last full tree crosswalk remains 04:40:04 UTC: 4,044 entries, 2,712 PDF paths, zero missing manifest PDF paths, 20 sample/fixture extras, zero unmanifested non-sample PDFs. No fresh recursive tree was available in this pass.
- Historical priorities: Income-tax Act 1961 original text/amendment history; Income-tax Act 2025; Rules 1962/2026; annual Finance Acts/Bills/memoranda; post-2017 GST legislation and subordinate instruments; treaties/protocols; forms/FAQs/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; 278 archived-but-unindexed documents; full LFS hash audit (80 of 2,488 tracked objects checked).
- No subject/year family is complete. See [run report](reports/2026/11/02/0913Z-live-release-sweep-and-cestat-case-law-candidate.md).

---

## Live coverage reconciliation — 2 November 2026, 10:10 IST

**Current manifest snapshot:** 2,703 records; 2,702 downloaded; 1 pending; 2,692 PDF records; 2,691 downloaded PDFs. Declared PDF-path bytes 1,809,049,686; downloaded PDF-path bytes 1,808,227,818; total declared bytes 1,814,315,486.

**Current tree reconciliation:** 4,044 entries; 2,712 PDF paths; tree not truncated; zero missing manifest PDF paths; 20 sample/fixture extras; zero unmanifested non-sample PDFs.

**Queue:** 310 unique candidate IDs, zero duplicate IDs. One new secondary constituent lead was added under Gazette 277456 for Notification 06/2026-Central Tax (Rate), G.S.R. 936(E); no primary PDF identity or effective date is claimed. Four existing CBIC candidates now carry a separate official portal search-index display date of 28-Oct-2026. This is not treated as an instrument/Gazette date.

**Media delta:** zero new verified PDFs and zero new LFS bytes. The 30-object priority LFS audit in Actions #633 passed; two constituent mappings remain pending and one explicit first-page recheck remains open. The last byte-counted priority materialization was 34,807,855 bytes of existing LFS objects, not new uploads.

**Integrity backlog:** 2,488 tracked LFS objects; 80 hash-checked; full hash audit false; 278 archived-but-unindexed records. The single pending manifest PDF is Gazette 277401, Titanium Dioxide, with 821,868 declared bytes and unresolved first-page identity.

**Outstanding coverage families:** Income-tax Act 1961 original/as-enacted text and amendment history; Income-tax Act 2025; Income-tax Rules 1962/2026 and amendments; Finance Acts/Bills/memoranda by year; post-2017 GST Acts, Rules and CBIC instruments; treaties/protocols; annual forms/FAQs/schemas; and substantive tax decisions from SC/HC/ITAT/CESTAT/GSTAT. No subject/year catalogue is complete.

**Rights and access:** CBIC Tax Information Portal media remains pending reproduction permission or an exact Official Gazette source. India Code runner certificate expired; GSTAT TLS handshakes fail; DGTR indexes time out; CESTAT final-order search is CAPTCHA-gated. No security bypass was used.

---
# Coverage checkpoint — 2026-11-02 07:37:39 IST

## Live coverage reconciliation — 2 November 2026, 04:04 UTC

- Manifest: 2,703 records; 2,702 downloaded; 1 pending; 2,692 PDF records; 1,809,049,686 declared PDF-path bytes; 1,814,315,486 total declared bytes.
- Tree: 4,043 entries and 2,712 PDF paths; latest full crosswalk found 0 missing manifest paths, 20 sample/fixture extras and 0 unmanifested non-sample PDFs.
- Queue: 309 unique candidates. Two historical treaty implementation notifications were added; neither has a verified binary.
- India–Mauritius 2024 protocol: the official Gazette S.O. 5611(E), Gazette 277118, is already archived (554,833 bytes; SHA-256/LFS OID `0501ae60287f3525d1debb28ebc3bb26290ae9656b9c4351f334800c8a9fc523`) and was verified in Actions #631. Full-document identity mapping is being added to correct the existing section 90 note and verify the reported 10 August 2026 effective date under section 159(1) of the Income-tax Act, 2025.
- Singapore Third Protocol (2016): implementing Notification 18/2017, S.O. 935(E), is a historical candidate; binary and reproduction terms pending.
- Mauritius 2016 Protocol: Notification 68/2016, S.O. 2680(E), is a historical candidate; binary and reproduction terms pending.
- MEA-hosted standalone treaty copies are held because MEA Copyright Policy requires prior permission. The India–Mauritius 2024 protocol text is already represented by the Gazette notification.
- Latest manifest summary: 9 attempts / 9 strict first-page identity failures; 0 new files / 0 bytes archived. Do not loosen identity groups. Per-item retry windows: 3 November 03:47:11–03:47:31 UTC.
- LFS priority audit #631 verified 30 existing objects and 34,807,855 existing payload bytes; this is materialization, not new upload. Full LFS hash audit remains false; last integrity snapshot had 80 files hash-checked and 278 archived-but-unindexed records.

Historical subject/year catalogues remain incomplete. Highest-value gaps: original Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; annual Finance Acts/Bills/memoranda; post-2017 GST legislation and subordinate instruments; treaty/implementing-notification reconciliation; annual forms/schemas/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; 278 archived-but-unindexed records; full LFS hashing.

- Manifest freshly parsed: 2703 records (2702 downloaded, 1 pending); 2692 PDF records (2691 downloaded); declared PDF-path bytes 1809049686; downloaded PDF-path bytes 1808227818; total declared bytes 1814315486.
- Queue after discovery update: 307 unique candidates; one new official GSTAT What's New listing candidate added with attachment unresolved and possible duplicate of the 01-Aug-2026 announcement. Gazette 277574 remains an existing listing-only candidate.
- New primary-verified tax-law instruments / new PDFs / actual LFS bytes: **0 / 0 / 0**. No binary was downloaded or archived in this pass.
- Official India Code legacy homepage now confirms migration to indiacode.gov.in. The crawler now checks the new canonical portal live-first; reproduction terms remain pending.
- Latest completed ingestion evidence remains Actions #627 (manual): 0 attempts, 0 new PDFs, 0 new LFS bytes; 30 existing priority LFS payloads (34,807,855 bytes) materialized and verified, not uploaded.
- Historical coverage remains incomplete: 278 archived-but-unindexed documents; 2,488 LFS objects tracked; 80 hash-checked; full hash audit false. Major gaps remain the Income-tax Act 1961 amendment chain, Income-tax Act 2025/Rules 1962 and 2026, Finance Acts/Bills by year, post-2017 GST instruments, treaties, forms/schemas and substantive tax judgments.
- Last full tree audit (01:08:30Z) passed with 4,041 entries, 2,712 PDF paths, zero missing manifest paths, 20 sample/fixture extras and zero unmanifested non-sample PDFs. No fresh tree crosswalk was available in this pass.
- No subject/year catalogue is declared complete.

---

# Coverage checkpoint — 2 November 2026, 06:38 IST

- Fresh manifest: 2,703 records (2,702 downloaded, 1 pending); 2,692 PDF records (2,691 downloaded); declared PDF-path bytes 1,809,049,686; downloaded PDF-path bytes 1,808,227,818; total declared bytes 1,814,315,486.
- Fresh recursive tree/manifest crosswalk: 4,041 entries, 2,712 PDF paths, 0 missing manifest paths, 20 sample/fixture extras, 0 unmanifested non-sample PDFs; tree not truncated.
- Queue: 306 unique candidates; 204 historical-reference flags; 185 historical-priority records; 226 in their union; 65 recent-release-priority and 3 new-release-triage.
- New primary-verified releases / new queue IDs / new PDFs / actual LFS bytes in this run: **0 / 0 / 0 / 0**. Gazette 277574 remains a listing-only queue candidate.
- Actions #627 manually verified 30 existing priority LFS PDFs (34,807,855 bytes materialized, not uploaded), including Notification 121/2026 and DGIT(Systems) Notification 3/2026. No new PDFs; 0 download failures.
- CESTAT Sodexo search-index results conflict with live case-status pages; final-order search is CAPTCHA-gated. No judgment candidate or media claim was added.
- Last integrity snapshot: 2,488 tracked LFS objects, 80 hash-checked, full hash audit false, 278 archived-but-unindexed.
- Historical gaps remain: original Income-tax Act 1961/amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills; post-2017 GST instruments; treaties/protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments.
- Source blockers: CBIC Tax Information Portal TLS issuer; Income Tax India HTTP 403; MEA HTTP 403; eGazette item cooldowns; GSTAT TLS issuer; DGTR timeouts; CESTAT CAPTCHA.
- Coverage remains **incomplete**; no subject/year family is declared complete.

---

# Coverage checkpoint — 2 November 2026, 05:42 IST

- One new official eGazette catalogue candidate (277574, 01-Nov-2026) added as listing-only; no direct PDF URL, instrument identity, effective date or PDF bytes verified.
- New primary-verified instruments / new PDFs / actual LFS bytes: **0 / 0 / 0**.
- Queue: 306; historical-reference flags 204; historical-priority items 185; combined historical set 226.
- Manifest counts are carried forward from the last parsed 01:37 IST checkpoint: 2,703 records, 2,702 downloaded, 1 pending; 2,692 PDFs, 2,691 downloaded; 1,809,049,686 declared PDF-path bytes; 1,808,227,818 downloaded PDF-path bytes. Current manifest blob d2b1290e23c8051bc7ac89867e212709fa79a0cf could not be fully read through the connector; intervening diffs show only summary/timestamp edits.
- Current recursive tree: 4039 entries / 2712 PDF paths; not truncated. Fresh tree/manifest crosswalk not certified in this pass.
- Latest completed ingestion #626 succeeded but changed queue metadata only; no new PDF/LFS upload is evidenced. #625 failed in the final reporting step.
- Historical gaps remain: Income-tax Act 1961/amendment history; Income-tax Act 2025 and Rules 1962/2026; Finance Acts/Bills by year; post-2017 GST Acts and instruments; treaties/protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; 278 archived-but-unindexed files; full LFS hash audit beyond 80 files.
- Source blockers remain active: CBIC Tax Information Portal TLS issuer; Income Tax India HTTP 403; eGazette per-item cooldowns; GSTAT TLS handshake; DGTR timeouts; CESTAT CAPTCHA.
- Coverage remains **incomplete**; no subject/year family is declared complete.

---

# Live coverage checkpoint — 2 November 2026, 01:37 IST (1 November 2026, 20:07 UTC)

- Manifest: 2,703 records (2,702 downloaded, 1 pending), 2,692 PDF records (2,691 downloaded); declared PDF-path bytes 1,809,049,686; downloaded PDF-path bytes 1,808,227,818.
- Queue: 306 candidates; 68 recent-release/triage; 204 historical-reference flags; 185 historical-priority; 226 combined historical flag/priority.
- No new primary-verified releases, queue IDs, PDFs or LFS uploads since the 20:05:19 UTC runner discovery.
- Latest push run #618 verified 30 priority LFS payloads totalling 34,807,855 materialized bytes; this is a read/verification total, not new uploaded media.
- GSTAT official announcements identify an E-Journal launched 24-Sep-2026, reporting judgments through 31-Aug-2026. The exact route/API is unresolved; official announcements, service navigation and orders pages are added to the live crawler with a terms-review media hold.
- The official Income Tax e-Filing copy of Notification 137/2026 confirms the Seventh Amendment Rules, Rule 281A and Form 173A; the Gazette 277288 record is already archived and its 19-Oct-2026 publication/effective dates are reconciled.
- Historical gaps remain: original Income-tax Act 1961/amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills; post-2017 GST legislation and instruments; treaties/protocols; annual forms/schemas/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT decisions.
- Last integrity snapshot: 2,488 tracked LFS objects, 80 hash-checked, full hash audit false, 278 archived-but-unindexed. Last complete tree audit: 4,037 entries, 2,712 PDF paths, zero missing, 20 sample/fixture extras.
- Coverage remains **incomplete**; no subject/year family is declared complete.

---

# Live coverage checkpoint — 1 November 2026, 18:03 UTC

Manifest 2703 records (2702 downloaded, 1 pending), 2692 PDFs, 1,809,049,686 declared PDF bytes, 1,808,227,818 downloaded PDF bytes; queue 305; tree 4036 entries/2712 PDF paths, 0 missing, 20 extra paths.

- Historical-reference flags: 204; historical-priority items: 185; combined historical set: 226; recent-release/triage: 67.
- Latest integrity snapshot: 2488 LFS objects tracked, 2436 materialized, 80 hash-checked, full hash audit false; 278 archived-but-unindexed; 0 stale.
- High-value gaps: Income-tax Act 1961 as-enacted/amendment history; Income-tax Act 2025; Income-tax Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts/Rules/notifications/circulars; treaties/protocols; annual forms/schemas/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT decisions.
- Rights holds and source blockers remain active; no subject/year family is declared complete.

---

# Live coverage checkpoint — 1 November 2026, 11:03 UTC

- Main e946e90317ccdb45d0926a83b0fb7ab2eda5d693; tree 8986fb20101f63360893dcfa764cbda365d0e70f: 4030 entries, 2,710 PDF paths, not truncated.
- Manifest 2,701 records (2700 downloaded, 1 pending); 2,690 PDF records; 2,689 downloaded PDFs.
- Declared PDF bytes 1,80,70,20,809; downloaded PDF bytes 1,80,61,98,941; total declared bytes 1,81,22,86,609.
- Queue 307; 64 recent-release priority; 204 historical flag; 226 historical flag/priority union.
- Tree/manifest crosswalk: 2,690 manifest PDF paths, 0 missing, 20 sample/fixture extras, zero unmanifested non-sample PDFs.
- 24 historical Customs/ECCS/GST Council references were added by the 10:40 portal scan but all require email reproduction permission. One 57th GST FAQ URL is a probable alias of an existing archived file; no raw hash comparison.
- Gazette 277401 remains the only pending manifest PDF; first-page identity unverified.
- New official releases/PDFs/actual LFS bytes: 0/0/0. Coverage remains incomplete.
- Last recorded, not re-run: 278 archived-but-unindexed; 2,485 tracked LFS objects; 80 hash-checked; full_hash=false.

See [11:03 UTC audit](reports/2026/11/01/1103Z-official-release-and-live-state-audit.md).

---

# Live coverage checkpoint — 1 November 2026, 07:06 UTC (12:36 IST)

## 2026-11-01 10:08 UTC coverage checkpoint

- Manifest: 2,701 records; 2,700 downloaded; 1 pending; 2,690 PDF records; 2,689 downloaded PDFs.
- Queue: 282 unique candidates; 202 historical-priority; 79 dated 26-Oct onward. No new candidate/PDF in this check.
- CESTAT Sodexo Diary 87549/2018 page shows Pending and no A/86223-86232/2026 final-order metadata; search CAPTCHA-gated. Commercial reproduction permission-held.
- India Code's new indiacode.gov.in portal and legacy indiacode.nic.in search interface coexist in official search evidence; no decommission notice verified. Both are discovery sources; catalogue/API and reuse terms remain unresolved.
- Major gaps: original/as-enacted Income-tax Acts/amendments; Finance Acts/Bills/memoranda by year; Income-tax Rules 1962/2026; post-2017 GST instruments; treaties/protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments.
- Full LFS hashing 80/2,485; full_hash=false. Coverage remains incomplete.

---

- Live manifest blob `3e87748c482d88ff8c17a0a899cd4ea8e564ed7b` (updated 05:39:44 UTC): **2,700 records**, 2,699 downloaded, 1 pending; 2,689 PDF records, 2,688 downloaded PDFs.
- Declared PDF-path bytes: **1,806,789,270**; downloaded PDF-path bytes: **1,805,967,402**; total declared bytes: **1,812,055,070**.
- Live queue blob `3ff5c3c75db1318f1dff3d81c39010846ffa7a99` (updated 06:16:32 UTC): **283 unique candidates**. Historical-workstream count is 202 when combining the `is_historical_reference=true` flag (181) with historical-backfill/high-value priority tags (21 additional items).
- No new unrepresented official release, candidate, verified PDF or LFS byte was added in this pass.
- Eight existing LFS pointer OIDs/sizes match the manifest. This is metadata verification only; no payloads were re-downloaded.
- Gazette 277401 remains pending identity verification. Gazette 277559 remains queued with its direct PDF/source-terms unresolved. Two DGTR Titanium Dioxide findings remain permission-held.
- Last full recursive tree audit: 05:11:52 UTC (4,021 entries; 2,709 PDF paths; 0 missing manifest paths; 20 sample/fixture extras; 0 unmanifested non-sample PDFs). No fresh recursive tree enumeration was available at 07:06 UTC.
- Historical coverage remains incomplete: 278 archived-but-unindexed records; 2,485 tracked LFS objects; 80 hash-checked; `full_hash=false`.
- The eligibility-aware backfill guard and 9 tests are committed, but a post-change Actions test result and eligible-backlog count are still pending.

See [the 07:06 UTC run report](reports/2026/11/01/0706Z-official-release-and-live-state-audit.md) and [the latest checkpoint](LATEST.md).

---

# Live coverage checkpoint — 1 November 2026, 06:07 UTC

- Manifest remains **2,700 records**: 2,699 downloaded, 1 pending; 2,689 PDF records, 2,688 downloaded PDFs.
- Manifest-declared PDF-path bytes: **1,806,789,270**; downloaded PDF-path bytes: **1,805,967,402**; total declared bytes: **1,812,055,070**.
- Queue: **283 unique candidates**, including 202 historical candidates. No new candidate or PDF was added in this check.
- New verified PDFs / actual LFS bytes: **0 / 0**. Three priority pointer files (Notification 121/2026, Notification 3/2026 and Notification 137/2026) were freshly fetched and their OIDs/sizes match the manifest. The underlying payloads were not re-downloaded in this check; Actions run #594 previously verified 27 priority payloads.
- Last complete recursive tree audit: 4,021 entries, 2,709 PDF paths, no missing manifest paths, 20 sample/fixture extras and no unmanifested non-sample PDFs. A new recursive tree listing was not available through the connector in this check; subsequent commits modified existing paths only.
- No new official publication was verified since the 05:11:52 UTC checkpoint. Latest official visible sources: Income Tax Department 27-Oct update; GST Council 57th-meeting recommendations 08-Oct; no new substantive tax judgment verified. CBIC's 01-Nov maintenance notice is not a tax-law instrument.
- Source blockers remain: `taxinformation.cbic.gov.in` strict-TLS certificate verification cooldown through 02-Nov 01:17:20 UTC; `www.incometaxindia.gov.in` HTTP 403 cooldown through 01-Nov 14:49 UTC; eGazette direct page retrieval timed out in web research, while the last runner listing check at 05:39:30 UTC found no new candidate.
- Historical coverage remains **incomplete**: 278 archived-but-unindexed records; 2,485 tracked LFS objects; 80 hash-checked files; `full_hash=false`.
- Pipeline correction: historical catalogue expansion now pauses only when 200 candidates are actually eligible for download, rather than when the raw queue reaches 200. Tests were added but await the next Actions execution. This is an operational improvement, not evidence of new historical coverage.

# Live coverage reconciliation — 1 November 2026, 01:41 UTC

## Current evidence-backed status

- Live main at start of this reconciliation: `6f370c7950b858d76581d8aadb2c67ef82a8d115`.
- Recursive tree: **4,019 entries**, complete (not truncated), **2,709 PDF paths**.
- Manifest: **2,700 records**, 2,699 downloaded, 1 pending; 2,689 PDF records, 2,688 downloaded PDFs.
- Declared PDF-path bytes: **1,806,789,270**; downloaded PDF-path bytes: **1,805,967,402**; total manifest-declared bytes: **1,812,055,070**.
- Path crosswalk: **0 manifest PDF paths missing**, **20 extra PDF paths all under samples/fixtures**, **0 unmanifested non-sample PDFs**. This is a path reconciliation, not a complete payload hash audit.
- Live queue: **282 unique candidates**.

## New official-source candidate

**ECCS Advisory No. 12/SYS/WZU/2026** — official index date **28-Oct-2026**; subject: processing SEZ export consignments through courier mode, amending Advisory No. 04/SYS/WZU/2026. Official index: https://courier.cbic.gov.in/advisory.jsp. Official PDF: https://courier.cbic.gov.in/advisory/2026/SEZ%20Advisory.pdf.

The official PDF text identifies Advisory No. 12/2026 and its operative table substitution. The first page does not state a separate issue date or commencement date; those fields remain blank. The item is queued as administrative operational guidance, not an Act, Rule or statutory notification. **Raw PDF binary, `%PDF-` signature, actual bytes, SHA-256 and LFS pointer are not verified.**

The ECCS website policy permits direct links without prior permission but requires proper permission by email before reproducing portal material. No written permission is recorded. The queue item is therefore marked `permission_required_before_reproduction` and must be skipped by automated retrieval until permission is documented.

**ECCS Advisory No. 13/SYS/WZU/2026** is already archived: 808,937 bytes, SHA-256 `3ad22ea32eda0af68d47a822d8004eea054466abdbafbcc1bd007fbbae29b811`; its live LFS pointer matches the manifest. It was not requeued.

## Collector and source limitations

Latest stored collector summary: 2026-11-01 01:42:40 UTC — 0 attempts, 0 failures, 0 new PDFs, 0 bytes, 92 source-cooldown skips, 35 permission skips and 76 item-retry cooldown skips. The summary's queue count is 281, while the current live queue is 282; this stale snapshot mismatch is documented in `research/source-registry.json` and was not silently rewritten.

Web-research access worked for the official ECCS advisory index/PDF text, Income Tax e-Filing homepage, CBIC-GST homepage, GST Council press-release index, Supreme Court, ITAT, GSTAT, India Code search and MEA treaty index. These are **not GitHub Actions runner probes**.

Active cooldowns respected:
- `egazette.gov.in`: strict-TLS cooldown through 2026-11-01 03:35 UTC.
- `taxinformation.cbic.gov.in`: runner TLS certificate-verification cooldown through 2026-11-02 01:17:20 UTC.
- `www.incometaxindia.gov.in`: HTTP 403 cooldown through 2026-11-01 14:49 UTC.

## Historical coverage remains incomplete

- 2,485 tracked LFS objects; 80 hash-checked files; `full_hash=false`.
- 278 archived-but-unindexed records.
- Highest-priority gaps: original/as-enacted Income-tax Act 1961 and full amendment history; Income-tax Act 2025 and Income-tax Rules 1962/2026; Finance Acts/Bills/memoranda by year (especially 1995–2014); post-2017 GST Acts/Rules/CBIC instruments; DTAAs/TIEAs/protocols; annual forms, schemas and validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT judgments.

No full-coverage claim is made.


---

## Live coverage checkpoint — 2026-11-01T23:07:54Z

- Main at start: `ea8f9fe7c9c7b83b6ffd48a6f4f5a2378f7a17bd`; root tree `f37ab9db2e9296028a37dd59184a916e5a4951f1`.
- Live recursive tree: **4,018 entries / 2,709 PDF paths**, not truncated. Manifest crosswalk: **0 missing paths / 20 sample-fixture extras / 0 unmanifested non-sample PDFs**.
- Live manifest blob `de8b95bbbd7e57d1e5b0f31b6561b6cb984b715c`, 5,123,871 bytes, updated 2026-10-31T22:24:53Z. Parsed counts: **2,700 records / 2,699 downloaded / 1 pending; 2,689 PDF records / 2,688 downloaded PDFs**. Declared PDF-path bytes **1,806,789,270**; downloaded PDF-path bytes **1,805,967,402**; total declared bytes **1,812,055,070**.
- Queue: **274** before this run; four ITAT Special Bench order candidates added from the official listing; now **278 unique candidates**. Queue blob after update: `6be805df3993ebb70fc4faccee2a8eab756f13e9`.
- New unrepresented official tax-law instruments since 2026-10-31T20:06:58Z: **0**. New historical case-law candidates: **4**. New verified PDF binaries / actual LFS bytes: **0 / 0**.
- ITAT Special Bench candidates: M D SONS (13-Jul-2026), Kanwaldeep Kaur Sahney (02-Jun-2026), Malwa Gramin Bank connected appeals (05-May-2026), and Shreyas Naynish Modi (23-Jan-2026). The official listing supplies case IDs, dates and reference outcomes; the direct page returned HTTP 502 and case-specific PDF URLs remain unresolved. These are pending order candidates, not archived judgments.
- CBIC's official listing continues to show Draft Warehousing Operations Regulations, 2026; this was already in scope review. Draft Warehouse Licensing Regulations, 2026 was added to source-registry scope review only. Both are draft consultations, not in-force law; no official PDF URL/date resolved.
- Official FADS FAQ/manual pages remain HTML-only source-scope references. Notification 114/2026 FADS Rules is already downloaded; no static FAQ/manual PDF was found.
- Three priority LFS pointers were freshly fetched and matched to manifest OIDs/sizes: Notification 121/2026 (421,278 bytes), DGIT(Systems) Notification 3/2026 (929,515 bytes), Notification 137/2026 (2,070,763 bytes). Underlying payloads were not re-downloaded.
- Latest stored collector summary at 2026-10-31T22:24:53Z: 0 attempts / 0 failures / 0 new PDFs / 0 bytes. Latest manual Actions #581 and latest scheduled #578 both failed before visible steps; job logs returned HTTP 404 BlobNotFound. No runner-side source probes.
- Workflow YAML retains hourly cron `21 * * * *` UTC. GitHub workflow enabled state is not directly verified; no schedule-triggered event after #578 appears in the latest 12 runs. The separate NeuroTrom automation remains enabled, hourly, with no end date.
- Source limitations: eGazette direct web open returned DisabledError after its prior cooldown expired; CBIC direct page timed out; Tax Information Portal returned HTTP 502; ITAT Special Bench page returned HTTP 502; CESTAT case-level search is CAPTCHA-gated. These are web observations, not runner connectivity tests.
- Coverage remains **incomplete**: 2,485 tracked LFS objects, 80 hash-checked files, `full_hash=false`, and 278 archived-but-unindexed records. Highest-value gaps remain original as-enacted Income-tax Act 1961/amendment history, Income-tax Act 2025 and Rules 1962/2026, year-wise Finance Acts/Bills/memoranda, post-2017 GST instruments, treaties/protocols, annual forms/schemas, substantive SC/HC/ITAT/CESTAT/GSTAT decisions and the full-hash audit.

No full-coverage claim is made. This checkpoint records catalogue and queue work, not new PDF ingestion.

---

## Live official-source and archive checkpoint — 2026-10-31T18:11:55Z

- Automation run began from main `cd5e2226d6170a337270d93c12306287bd0efed3`. A concurrent NeuroTrom Autopilot commit `2ba7eb926a8be2e10298635d5b55a577900f6089` at 18:15:16 UTC changed evaluation-history files and only telemetry fields in the manifest/queue; the queue's 273 document objects were unchanged by that commit.
- Current main immediately before this checkpoint update: `2ba7eb926a8be2e10298635d5b55a577900f6089`; root tree: `03ccf7e550ea30188827c1fbbf44f708b0987618`.
- Full live manifest blob `d576b14139eb0d4e417d1bdf601b32fceb41380a` (5,114,414 bytes) was fetched and parsed. Counts: **2,700 records / 2,699 downloaded / 1 pending; 2,689 PDF records / 2,688 downloaded**. Declared PDF-path bytes: **1,806,789,270**; downloaded PDF-path bytes: **1,805,967,402**; total declared bytes: **1,812,055,070**.
- Full recursive tree: **4,014 entries, 2,709 PDF paths, not truncated**. Crosswalk: 0 missing manifest paths, 20 sample/fixture extras, 0 unmanifested non-sample PDFs.
- Queue before this checkpoint: **273 unique candidates**, blob `db1ede970bb9eb48a2a22482160c05f35e782836` (776,488 UTF-8 bytes). One historical India Code CGST Act consolidation candidate was added; the queue becomes **274 unique candidates**. No duplicate candidate was found.
- New official tax-law instruments verified: **0**. New historical candidates: **1**. New verified PDF binaries / actual LFS bytes: **0 / 0**.
- Historical candidate: Central Goods and Services Tax Act, 2017 (Act 12 of 2017), official India Code consolidated text **as on 11 June 2026**. Its first-page text identifies the Act and lists Finance Act 2026 among amending Acts. The as-on date is a consolidation cutoff, not a publication date or single commencement date. It is not the original as-enacted Act. Binary bytes, `%PDF-`, byte count, SHA-256 and LFS pointer remain unverified; reuse terms are pending, so no binary download or archival claim is made.
- Official eGazette Gazette 277559 (Ministry of Finance, Central Excise Notifications, 31-Oct) remains queued; reported Notifications 55/2026 and 56/2026 are still secondary-only until the official PDF is identity-verified. Direct eGazette access remains under strict-TLS cooldown through 1-Nov-2026 03:35 UTC.
- Official Income Tax Department help pages for payment gateway and top-ten FAQ were checked. Their dynamic review label rendered “current time”; no dated revision or distinct new legal change was established. The FAQ PDF remains `terms_review_pending`.
- CBIC Tax Information Portal search index still surfaces Circular 256/02/2026-GST (25-Jul) and 255/01/2026-GST (25-Jun); direct open timed out. Circulars 265/266 and Instruction 02/2026-GST are already queued. No new CBIC instrument was verified.
- GST Council's latest visible press release remains the 57th meeting recommendations dated 8-Oct; recommendations remain nonbinding until implemented through competent legal instruments.
- Supreme Court Latest Orders page displayed “No records found”; three 28–29 Oct tax-order leads are already queued. ITAT results were procedural lists; CESTAT case-level search remains CAPTCHA-gated; GSTAT bench retrieval returned HTTP 502.
- Latest stored collector summary: 15:41:02 UTC, 0 attempts, 0 failures, 0 new files, 0 bytes; 56 source-cooldown skips, 9 manual cooldown skips, 27 permission skips and 112 item retry cooldown skips. This is stored collector telemetry, not a fresh runner execution.
- Manual Actions runs #574 and #575 failed before visible steps; #575 log retrieval returned HTTP 404 `BlobNotFound`. Latest observed scheduled run #572 also failed before runner allocation. No runner-side source probes occurred. Workflow YAML still contains hourly cron `21 * * * *` UTC; workflow enabled state was not independently verified.
- Priority LFS pointer files match current manifest records: Notification 121/2026 (421,278 bytes), DGIT(Systems) Notification 3/2026 (929,515 bytes), Notification 137/2026 (2,070,763 bytes). Payloads were not re-downloaded. Notification 121/2026 and Notification 3/2026 were not requeued.
- Notification 137/2026 (G.S.R. 901(E), 19-Oct-2026) has a blank manifest effective_date. Its official rule text supports 2026-10-19; the existing reconciliation script contains the correction, but the manifest was left unchanged because no collector runner executed.
- Historical coverage remains incomplete: 2,485 tracked LFS objects, 80 hash-checked files, `full_hash=false`, and 278 archived-but-unindexed documents. Highest-value gaps remain the original as-enacted Income-tax Act 1961 and amendment history, Income-tax Act 2025/Rules 1962 & 2026, year-wise Finance Acts/Bills/memoranda, post-2017 GST/CBIC instruments, treaties, annual forms/schemas and substantive SC/HC/ITAT/CESTAT/GSTAT decisions.

**Coverage remains INCOMPLETE.** No subject/year family is marked complete.

---

## Collector telemetry reconciliation — 2026-10-31T16:17:32Z

The manifest commit diff through 15:35 UTC shows no document-record additions/removals. Latest stored collector summary is **15:23:54 UTC: 0 attempts, 0 failures, 0 new files, 0 bytes**, with 56 source-cooldown skips and 112 item-retry cooldown skips. The preceding 14:49:42 UTC batch had 29 attempts/29 failures. Portal discovery at 15:23:16 UTC checked 30 pages, queued 0 candidates, recorded one courier.cbic.gov.in TLS-handshake timeout and 11 headless API failures. Queue document objects remained identical at 273 unique candidates; only top-level telemetry changed.

The current post-checkpoint tree contains 4,014 entries and 2,709 PDF paths. The manifest remains unparsed at 5,114,414 bytes; counts below are carried forward, not freshly parsed.

---

## Live coverage checkpoint — 2026-10-31T16:08:17Z

- Run-start main SHA: `c9ec6ae4ac5f1786494f8e322f309c0e737a6232`; root tree SHA: `3a17d304793e2991ef9a3257b70dcee18cbb2b86`.
- Current recursive tree: **4,013 entries, 2,709 PDF paths, not truncated**.
- Current manifest blob: `f1d6fa873fb1a329645d672398697325fcd57c9d` (5,114,414 bytes). Full body could not be parsed through the connector; current tree/manifest path crosswalk is **not re-certified**.
- Last fully parsed manifest snapshot (13:17:54 UTC; carried forward by the 15:35 LATEST checkpoint): **2,700 records / 2,699 downloaded / 1 pending; 2,689 PDF records / 2,688 downloaded**. Declared PDF-path bytes: **1,806,789,270**; downloaded PDF-path bytes: **1,805,967,402**; total declared bytes: **1,812,055,070**. These figures are not a fresh parse of the current manifest blob.
- Last verified complete path-level crosswalk: 2026-10-31T11:08:28Z, 4,007 tree entries, 2,709 PDF paths, 0 missing manifest paths, 20 sample/fixture extras, 0 unmanifested non-sample PDFs.
- Queue blob: `1917e86a2d0b19ec91c403e0adf9b427acc0f1f7` (776,675 bytes), **273 unique candidates**. No new queue candidates were required in this pass.
- New verified PDF binaries / actual LFS bytes: **0 / 0**. Three priority pointer files (Notification 121/2026, DGIT(Systems) Notification 3/2026 and Notification 137/2026) still match the last fully parsed manifest/source-registry OIDs and sizes; underlying payloads were not re-downloaded. Current manifest-to-pointer comparison is not freshly certified because the manifest body could not be parsed.
- Latest stored collector summary (15:23:54 UTC): 0 attempts, 0 failures, 0 new files, 0 bytes; 56 source-cooldown skips and 112 item-retry cooldown skips. The preceding 14:49:42 UTC batch had 29 attempts/29 failures. Portal discovery checked 30 pages, queued 0 candidates, recorded one courier.cbic.gov.in TLS-handshake timeout and 11 headless API failures. Scheduled Actions run #572 failed before runner allocation; no downloader or runner-side source probes executed.
- Latest official-source sweep found no new unrepresented tax-law instrument. Gazette 277559 remains queued; weekly 277560/277554/277553 and Gazette 277567 remain scope-review entries. Three 29-Oct Supreme Court tax-order leads remain queued. Draft Warehousing Operations Regulations 2026 remains draft-only scope review.
- Coverage status remains incomplete: latest integrity report still records 2,485 tracked LFS objects, 80 hash-checked files, `full_hash=false`, and 278 archived-but-unindexed documents.

**Coverage remains INCOMPLETE.** No subject/year family is marked complete.

---

## Live coverage checkpoint — 2026-10-31T13:17:54Z

- Run-start main SHA: `55c9578a2e926d8224d3a6d840b95fde9787cdf6`.
- Source-registry evidence update committed as `c6dd904c3027cc4a5ef81311490a176f329041c7`.
- Live manifest blob: `ebacf6dc2224c2acc995f239154d7c2bfa6627f2`, updated `2026-10-31T12:41:56Z`; freshly parsed: **2,700 records / 2,699 downloaded / 1 pending; 2,689 PDF records / 2,688 downloaded**.
- Declared PDF-path bytes: **1,806,789,270**; downloaded PDF-path bytes: **1,805,967,402**; total declared bytes: **1,812,055,070**.
- Queue blob: `a152ffe6062f3e2e815257a95dc513ac50f08c5e`; **273 unique candidates**. No new candidate was needed in this pass; the newly checked CBIC Instruction 02/2026-GST and Circulars 265/266 are already represented.
- New verified PDF media / actual LFS bytes this run: **0 / 0**. Priority pointers for Notification 121/2026, DGIT(Systems) Notification 3/2026 and Notification 137/2026 match their manifest OIDs/sizes; underlying payloads were not re-downloaded.
- The 57th GST Council FAQ is already a manifest record. The official 47-page PDF was parsed by the web PDF viewer; its page-31 disclaimer says the answers are educational/guidance only and have no legal validity, and page 35 says changes require relevant notifications/circulars. Its LFS pointer matches the manifest OID and size (563,840 bytes), but the raw payload was not re-fetched in this run.
- Its manifest `publication_date=2026-10-08` is flagged for provenance review: the official homepage label identifies 08.10.2026 as the 57th meeting date, not explicitly the FAQ publication date; the PDF has no issue date and the URL path identifies only October 2026. The GST Council homepage footer states all rights reserved, so reuse terms are also flagged for review. No automatic manifest correction or re-download was made.
- Official India Code's available Income-tax Act, 1961 PDF is a later consolidated text with amendment footnotes, not the original as-enacted version. The Central Secretariat Library describes digitized Gazette coverage for 1950–2002, but its page timed out; the original 1961 Gazette issue remains unresolved.
- Official searches did not locate complete central Finance Act PDFs for 2010–2014. Partial Finance Bill fragments remain excluded from complete-document counts.
- GitHub Actions manual run #564 was retried once; the retry failed before visible steps (0 steps; log retrieval HTTP 404 `BlobNotFound`). No runner-side source probes occurred. The hourly workflow cron remains present; the separate automation remains enabled.
- The full recursive tree was not re-enumerated in this run because the available GitHub connector does not expose a recursive tree-read action. The last full path-level audit remains the 09:14Z snapshot above; this checkpoint records only freshly fetched key blobs and pointer files.

**Coverage remains INCOMPLETE.** The latest stored integrity report still records 2,485 tracked LFS objects, only 80 hash-checked files, `full_hash=false`, and 278 archived-but-unindexed documents. No subject/year family is marked complete.

---

## Supplemental live audit — 2026-10-31T09:14:00Z

- Main at audit start: `224941c4eb559d5361b00dfe8f1cfb30ae89387f`; root tree: `bf60721cf14f8af760cf53673f86a21f0bc841a0`.
- Live manifest blob: `d8cefe23bb3868f828254c40d72b27422dff7b7a` (5,099,667 bytes), updated `2026-10-31T08:39:54Z`.
- Manifest: 2,700 records; 2,699 downloaded; 1 pending; 2,689 PDF records; 2,688 downloaded PDFs.
- Declared PDF-path bytes: 1,806,789,270; downloaded PDF-path bytes: 1,805,967,402; total declared bytes: 1,812,055,070.
- Recursive tree: 4,004 entries, 2,709 PDF paths, 0 missing manifest paths, 20 sample/fixture extras, 0 unmanifested non-sample PDFs.
- Queue: 273 unique candidates. One historical Income Tax Department FAQ PDF was added with publication date unknown and `terms_review_pending`; it is not a new statutory release and not archived.
- New verified PDFs / actual LFS bytes this run: 0 / 0. Coverage remains incomplete; 278 archived-but-unindexed documents and only 80 hash-checked files remain in the latest integrity report.

The previous snapshot below is retained as a dated historical checkpoint; this addendum is the later path-level audit.

---
## Live archive coverage snapshot — 2026-10-31T08:11:57Z

- Main at audit start: `7a8b835be8b74a1def1dfa8c8ea99c4389a71be8`; recursive root tree: `3cf25915191abeeab53c12825bcbba4c398e920b` (4003 entries, not truncated).
- Manifest blob: `6293bf80854f22a365e6b8284643a4c0ea37a0c7` (5099586 bytes), updated 2026-10-31T07:27:00Z; freshly parsed: 2700 records, 2699 downloaded, 1 pending; 2689 PDF records, 2688 downloaded.
- Declared PDF-path bytes: 1806789270; downloaded PDF-path bytes: 1805967402; total declared bytes: 1812055070.
- Tree reconciliation: 2709 PDF paths; all 2689 manifest PDF paths exist; 20 extra paths are sample/fixture files; zero unmanifested non-sample PDFs.
- Queue before/after: 271 → 272 unique candidates. New Gazette 277559 is a catalogue candidate only; it is not included in archived coverage.
- New verified PDF media: 0; new LFS payload bytes: 0. Priority pointers for Notification 121/2026 and DGIT(Systems) Notification 3/2026 match manifest OIDs/sizes; payloads were not re-downloaded.
- New official listing signal: Gazette ID CG-DL-E-31102026-277559, Ministry of Finance, “Central Excise Notifications”, published 31-Oct-2026. The secondary report's Notification 55/2026 and 56/2026 details are not primary-verified. No PDF URL or effective date has been asserted.
- Weekly Gazette IDs 277560, 277554 and 277553 dated 31-Oct are multi-ministry scope-review leads; contents remain uninspected.
- Integrity remains incomplete: latest stored integrity report 04:41:40Z; 2,485 tracked LFS objects, 80 hash-checked files, `full_hash=false`, and 278 archived documents not yet indexed.
- The one pending manifest record remains Gazette 277401 pending identity verification. No subject/year family is marked complete.

## Live archive coverage snapshot — 2026-10-31T07:17:13Z

- Main at audit start: `c239ff4d43a7173227072b7ef8bb2eecba000faa`; recursive root tree: `e54687b782aaec6c755b64cce795a87c75d50f2b` (4002 entries, not truncated).
- Manifest blob: `503c370035b8f291006e028c08575c8d7d1ffa1f`, updated 2026-10-31T06:38:02Z; freshly parsed: 2700 records, 2699 downloaded, 1 pending; 2689 PDF records, 2688 downloaded.
- Declared PDF-path bytes: 1806789270; downloaded PDF-path bytes: 1805967402; total declared bytes: 1812055070.
- Tree reconciliation: 2709 PDF paths; all 2689 manifest PDF paths exist; 20 extra PDF paths are sample/fixture files; zero unmanifested non-sample PDFs.
- Queue: 271 unique candidates after adding 10 secondary-only leads. These leads are not counted in archived coverage.
- New verified PDF media: 0; new LFS payload bytes: 0. Notifications 121/2026 and 3/2026 pointer OIDs/sizes match the manifest; underlying payloads were not re-downloaded.
- Integrity remains incomplete: 2,485 tracked LFS objects, 80 hash-checked files, `full_hash=false`, and 278 archived documents not yet indexed (latest integrity report 04:41:40Z).
- Recent case-law leads are discovery candidates only; no official case-specific order/PDF has been verified. The GSTAT/ITAT/CESTAT/APHC source-search blockers are documented in the queue and source registry.

**Coverage status: INCOMPLETE.** Do not count secondary citations, search-page listings, Gazette index rows or LFS pointers alone as verified archived media.

---

## Latest coverage audit — 2026-10-31T06:13:07Z

- Run-start main: `17013586538d6079eca8438cfc3e94ed3ec13584`; queue checkpoint/correction commit: `3628187a61df4129d4d4f93d92f58fee2893c645`. Current queue: **261 unique candidates**, blob `4a75f7b1152b81a7637aac91936f3e0798ae0448`; latest official-release checkpoint `2026-10-31T06:13:07Z`.
- Current manifest blob `63107be8782182ae1ed384e83e5714320644d9d7` (5,098,899 bytes), fully parsed from the live Git blob. Manifest timestamp: 2026-10-31T05:20:07Z. Counts: **2,700 records / 2,699 downloaded / 1 pending; 2,689 PDF records / 2,688 downloaded**. Declared PDF-path bytes **1,806,789,270**; downloaded PDF-path bytes **1,805,967,402**; total declared bytes **1,812,055,070**.
- Fresh recursive tree audit: root tree `f5753406cd4f6ac22dd2cb0bc41e6d209f257003`, **4,002 entries**, 2,709 PDF paths, not truncated. All 2,689 manifest PDF paths exist; 20 extra PDF paths are sample/fixture files; **0 unmanifested non-sample PDF paths**. Path crosswalk passed; this is not a full payload-hash audit.
- New unrepresented official tax-law instruments verified since 05:07:29Z: **0**. New verified PDFs: **0**. Actual new LFS bytes: **0**. Gazette 277540 is already queued; 277542 remains a secondary lead. Gazette 277543/277545 catalogue entries appear to concern petroleum pipeline land acquisition; first pages were not inspected, so they remain provisional scope-review items rather than final exclusions.
- The official Income Tax Department 27-Oct card refers to the Seventh Amendment/Rule 281A/Form 173A subject. The official Notification 137/2026 PDF is already archived and its operative clause says the rules commence on Gazette publication; the 27-Oct card is not counted as a second instrument. Gazette 277540 is a separate Eighth Amendment candidate and remains pending official PDF identity.
- FADS 2026 Form 1/Form 3 availability and the integrated payment module are visible on the official portal, but the related FAQ/user-manual pages are HTML guidance with no publication date or standalone PDF found. They remain tracked outside the verified PDF archive.
- CBIC's visible official index still surfaces Circulars 256/02/2026-GST and 255/01/2026-GST; Circulars 257–266 remain queue candidates pending primary verification. GST Council's latest visible 57th-meeting recommendations (08-Oct-2026) remain nonbinding until implemented. Supreme Court 30-Oct listings, CESTAT 31-Oct display boards and ITAT 30-Oct procedural lists did not yield a new substantive tax judgment/order PDF.
- Historical correction: India Code's official Act 43/1961 PDF text was parsed in web research (25,172 extracted lines). Its first-page title matches, but amendment footnotes show it is an amended/consolidated text, not the original as-enacted Act; exact cutoff is unknown. The queue candidate's `version_date` is now blank, enactment date 1961-09-13 and general commencement 1962-04-01 are separate, and collection is held at `terms_review_pending` until a lawful reproduction basis is documented. No binary or LFS object was created.
- The Income-tax Act, 1961 as amended by Finance Act, 2026 is already archived separately: `documents/official/income-tax/2026/income-tax-act-1961-finance-act-2026-consolidation-ecdd7ea6ef58.pdf`, OID `ecdd7ea6ef58415848a0bca8f88854c23f52dcb830e9ce7eb42b4520f30db2fc`, 6,212,350 bytes. Do not duplicate it; it is not the original 1961 Act.
- Three live LFS pointer/manifest checks passed: Notification 121/2026 (421,278 bytes; OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`), DGIT(Systems) Notification 3/2026 (929,515 bytes; OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`), and the FA2026 Act consolidation (6,212,350 bytes; OID above). These are pointer/manifest checks only, not fresh payload downloads.
- Latest stored collector summary (05:20:07Z): 0 attempts, 0 failures, 0 new files, 0 downloaded/archived bytes; 56 source-cooldown skips, 9 manual-cooldown skips, 14 permission skips and 113 item-retry skips. Last recorded attempt (04:27:16Z) for CBIC Circular 46/2026-Customs returned non-PDF content.
- Source blockers: eGazette strict-TLS cooldown through 2026-11-01T03:35:00Z; `www.incometaxindia.gov.in` HTTP 403 cooldown through 2026-10-31T13:51:43Z; CBIC Tax Information direct page returned HTTP 502 in web research. Ten courier-host candidates remain permission-blocked pending written reproduction permission. No runner-side source probes occurred this pass.
- [Manual Actions run #555](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41173198518) failed before visible steps (job 124455296271; 0 steps; log retrieval HTTP 404 `BlobNotFound`). The latest observed scheduled run is [#549](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41160058700), created 02:27:01Z; no later scheduled event appears in the latest 30-run listing. The live workflow file still contains cron `21 * * * *` UTC; no workflow disable/enable action was taken.
- Latest integrity report (04:41:40Z): 2,485 tracked LFS objects, 80 hash-checked files, `full_hash=false`, and 278 archived documents not yet indexed. Coverage remains **incomplete**; no subject/year family is declared complete.


---

## Latest coverage audit — 2026-10-31T04:06:44Z

- Queue now contains 261 unique candidates; two 30-Oct Gazette leads are tracked with official PDF targets but no verified binary.
- Manifest body not returned (blob 84ec1888e5a5e92f57566e1699098bae1511f53a, 5096705 bytes). Last fully parsed counts: 2,700 records / 2,699 downloaded / 1 pending; 2,689 PDF records / 2,688 downloaded. Declared PDF-path bytes 1,806,789,270; downloaded 1,805,967,402; total declared 1,812,055,070.
- Recursive tree: 3998 entries, not truncated; 2709 PDF paths. No new PDF path or LFS bytes added.
- Latest integrity report: 2,485 tracked LFS objects; 80 hash-checked; `full_hash=false`; 278 archived documents not yet indexed; Gazette 277401 pending first-page identity.
- Ten courier-host candidates are permission-blocked pending written reproduction permission. Existing archived media remain untouched.
- Highest-value gaps: original Income-tax Act 1961/amendment history; Act 2025 and Rules 1962/2026; Finance Acts/Bills by year; GST/CBIC instruments; treaties/protocols; forms/schemas; substantive court/tribunal judgments.
- No subject/year family is complete. Live publication discovery remains first priority.

---

## 31 October 2026 — post-collector update

- Collector at 23:15:27Z attempted eight 08/09/10-2026 Central/Integrated/UT Tax (Rate) CBIC URLs. All eight returned non-PDF content; 0 new PDFs and 0 bytes. Item retry cooldown applies.
- Official eGazette Gazette 277456 listing confirms publication on 28-Oct-2026 and its exact direct PDF URL is resolved. The composite issue is linked to the reported 06/2026–10/2026 notification family, but direct retrieval returned 502 and the host has a known TLS/cooldown blocker. No binary is archived.
- Gazette 277530 publication date 30-Oct-2026 is now verified from the official listing. Secondary mapping to Notification 89/2026-Customs (N.T.) and 31-Oct commencement remains unverified.
- The last integrity report lists one local Gazette 277401 PDF file that is not marked downloaded/verified; keep it pending identity validation.
- Current queue remains 259 unique candidates. Historical coverage is incomplete; original Acts, amendment history, Finance Acts, Rules, treaties, forms/schemas and substantive tax judgments remain priority gaps.

---

## 31 October 2026 — live-update and coverage checkpoint

- Queue is now 259 unique candidates. Six new CBIC notification candidates were added and two existing Central Tax (Rate) candidates were enriched with exact official CBIC endpoints.
- The new notification family covers 08/09/10-2026 Central, Integrated and Union Territory Tax (Rate) instruments. All nine family members are now represented in the queue; the 08/2026-UT candidate was already present. The six new and two enriched candidates remain pending primary PDF validation. Secondary-reported issue date is 27-Oct-2026, reported Gazette publication is 28-Oct-2026, and reported commencement is 01-Nov-2026; verified date fields remain blank until the official PDF is obtained.
- Direct CBIC endpoint retrieval returned timeouts/502. No new PDF binaries or LFS bytes were added. Do not treat secondary text as an archived legal source.
- Last fully parsed manifest snapshot carried forward: 2,700 records, 2,699 downloaded, 1 pending; 2,689 PDF records, 2,688 downloaded. The current 5,070,827-byte manifest body could not be fetched through the connector; the latest commit diff showed no document-record additions/removals, but no fresh full parse or path crosswalk is claimed.
- Recursive tree read: 3,995 entries and 2,709 PDF paths, not truncated. Path membership against the current manifest remains unrecertified.
- The bounded live Income Tax headless API gate was corrected in commit `d6034482bc2daf6fb454032eec38ee0cfb7b1939`; historical catalogue expansion remains pausable at the backlog threshold.
- Historical coverage remains incomplete: original Income-tax Act 1961, amendment history, Finance Acts/Bills, Income-tax Act 2025 and Rules, post-2017 GST legislation/instruments, treaties, annual forms/schemas, substantive tax judgments, and the last reported 278-document indexing gap still require reconciliation.

---

## Run 91 incremental audit — 30 October 2026, 2026-10-30 19:44 IST

- Main at start: e3b18b7609f72ea155b90e711e63de64eb0c31a8; full recursive tree read: 3,990 entries, not truncated; 2,708 PDF paths.
- Live integrity report at 13:52:31Z: 2,698 manifest documents; 2,432 on disk; 80 hash-checked; full_hash=false; one manifest file on disk not marked downloaded/verified (Gazette 277401 Titanium Dioxide); LFS tracked 2,484; pointer_only_documents=0; 2,423 indexed; 278 not indexed; stale=0.
- Manifest blob is 5,056,149 bytes. The connected file-read endpoint returned an empty body for the oversized file, so no full manifest parse or manifest/tree path crosswalk is claimed. Total declared bytes and downloaded status counts were not recomputed.
- Queue: 229 entries and 229 unique IDs. No new candidate or duplicate was added.
- No new verified PDF or actual LFS bytes were added by this orchestration.
- Latest stored collector summary at 13:52:06Z: 39 attempts, 39 failures, zero new files/bytes; 34 identity failures, four HTTP 404s, one HTTP 403. Host counts: dgtr.gov.in 15, courier.cbic.gov.in 10, gstcouncil.gov.in 9, cbic-gst.gov.in 4, incometaxindia.gov.in 1. Source cooldown skips 46; item retry skips 62.
- Current DGTR page lists Amoxycillin PUC/PCN and questionnaire-response extension dated 30-Oct, and Glycine questionnaire-response extension dated 29-Oct. Current main contains the corresponding LFS pointer paths. These were not re-downloaded this orchestration.
- Official ECCS index confirms 13/SYS/WZU/2026 dated 28-Oct, 11/SYS/WZU/2026 dated 05-Oct and 12/SYS/WZU/2025 dated 11-Nov-2025. It does not list 12/2026. Do not repeat the earlier Run 90 misidentification of a 28-Oct Advisory 12/2026; the generic 399,662-byte cbic-sez-advisory pointer is not enough to identify an instrument.
- The 30-Oct eGazette item surfaced in this sweep is a Railway Act publication, not tax law. Income Tax latest-news card (27-Oct) links to final Notification 137/2026; Gazette record 277288 was published 19-Oct. CBIC Tax Information direct open timed out; latest indexed circulars remain 256/02 (25-Jul) and 255/01 (25-Jun). GST Council's 57th-meeting recommendations (08-Oct) remain nonbinding until implemented. Supreme Court judgments/orders panels show no records; ITAT 30-Oct entries are procedural lists.
- Actions scheduled Run #530 failed before steps (0 steps; no runner probes). Coverage remains incomplete.

[Run 91 report](research/reports/2026/10/30/1409Z-run91.md).

---

## Run 89 incremental audit — 30 October 2026, 17:33 IST

- Live main after Run 89 documentation updates is being recorded in `research/LATEST.md`; the current manifest and queue blobs were fetched directly.
- Manifest blob `8ccbb40690de9c225e97d6b77bc6b5eb6bab2693`, 4,995,626 bytes, updated `2026-10-30T09:38:10Z`: **2,696 records; 2,695 downloaded; 1 pending; 2,685 PDF records; 2,684 downloaded PDF records**.
- Declared PDF-path bytes: **1,805,566,816**; downloaded PDF-path bytes: **1,804,744,948**; total declared bytes: **1,810,832,616**.
- Queue blob `2f878406228d829d4619cc0b6fa6a0d8673a891b`, 539,729 bytes: **228 entries / 228 unique IDs**. No new ID; one existing R-134a DGTR candidate was updated with a fresh official page/media conflict.
- Newly confirmed, previously unrepresented official publications: **0**; new verified PDFs: **0**; actual new LFS bytes: **0**.
- Fresh pointer-to-manifest checks matched for Notification 121/2026, DGIT(Systems) Notification 3 of 2026, Notification 137/2026 and Gazette 277478. Payload sizes/OIDs matched the manifest; payloads were not re-downloaded.
- R-134a official DGTR page row lists 29-Oct-2026, but its linked official PDF first page is dated 09-Jul-2025. PTBP page lists 15-Oct-2026 but linked PDF is dated 09-Sep-2025. PPM page lists 13-Aug-2026 while linked attachment points to a June 2025 PDF. These remain unresolved; no false media verification.
- CBIC catalogue fetch returned 502; GST Council's latest visible press release is 08-Oct; Supreme Court rendered Latest Orders page says no records found; ITAT 30-Oct results are procedural lists.
- Actions Run #526 / 41041825946 remains the latest known run; fresh job/log retrieval returned 404 BlobNotFound. No runner-side ingestion is claimed.
- **Tree limitation:** the prior full tree snapshot in source-registry is stale. A fresh recursive tree was not available through the connected private-repository functions in this run. No current tree crosswalk or completeness claim is made.
- Historical coverage remains incomplete across Acts/amendments, Rules, Finance Acts/Bills, GST/CBIC, treaties, annual forms/schemas and substantive court/tribunal decisions.

[Detailed Run 89 report](reports/2026/10/30/1203Z-run89.md).

---

## Run 83 incremental audit — 30 October 2026, 10:42:32 IST

- Fresh live main at start: `dbadf56d93693f7b0d8525b7ddce566b6d1ab9ed`; recursive tree `4fcb7f1f7796a6376095b03ba3a0fb202874e4c7`, 3976 entries, not truncated.
- Queue blob `3b9129ed51e7ed4697da90864c4db56bb4e60c89`: 227 entries, 227 unique IDs; no new candidates were confirmed.
- Manifest blob `1e9f62656c06debd0c8c65de8d8ac0e4dbb698c4`, updated `2026-10-30T04:41:11Z`: 2696 records; 2695 downloaded; 1 pending; 2685 PDF records; 2684 downloaded PDF records; declared PDF-path bytes 1,805,566,816; downloaded PDF-path bytes 1,804,744,948; total declared bytes 1,810,832,616.
- Tree crosswalk: 2705 PDF paths; 0 manifest paths missing from tree; 0 unmanifested non-sample PDF paths. This is a path audit only.
- Live-release sweep since 2026-10-30T04:11:32Z: 0 new official instruments, 0 new secondary leads, 0 new queue entries, 0 verified PDFs, 0 actual LFS bytes.
- Official listings: Income Tax search index still surfaces a 27-Oct proposed Seventh Amendment item but the rendered latest-news page is stale and no distinct instrument was verified; CBIC's visible official list still shows Circulars 256/02 (25-Jul) and 255/01 (25-Jun); GST Council's latest press release is 08-Oct; Supreme Court latest-orders page says no records found; ITAT 30-Oct material is procedural; CESTAT official order search is CAPTCHA-gated; GSTAT E-Journal announcement (24-Sep) reports coverage through 31-Aug.
- Circular 46/2026-Customs candidate's prior official-domain attempt returned non-PDF content at 03:14:30Z. Keep pending; no false-success record.
- Priority pointer checks match manifest for Notifications 121/2026 and 3/2026, Notification 137/2026 and Gazette candidate 277478. No payload was re-downloaded. Notification 137's supported effective date is 2026-10-19, but the manifest field remains blank.
- Actions Run #518 attempt 2 failed before visible steps; job `123904881483`, logs HTTP 404 `BlobNotFound`; no downloader ran. Run head `36b3b2ca9670120c283245b016006bd6fda3766b` is older than live main.
- Historical coverage remains incomplete, including strict-TLS provenance re-verification for Finance Act 2025 / Income-tax Act 2025, original Income-tax Act 1961, Rules, annual Finance Acts, post-2017 GST instruments, treaty versions, forms/schemas, and substantive court/tribunal corpus. The 278 archived-but-unindexed claim remains unreconciled.

---

## Run 82 incremental audit — 30 October 2026, 09:41 IST

- **Live manifest:** blob `a0920065eac020cab1f15cb19eaef4cc7d78cb7b`, fully fetched and parsed at 2026-10-30T04:11:32Z. 2696 records; 2695 downloaded; 1 pending; 2685 PDF records; 2684 downloaded PDF records. Declared PDF-path bytes 1,80,55,66,816; downloaded PDF-path bytes 1,80,47,44,948; total declared bytes 1,81,08,32,616.
- **Tree crosswalk:** complete recursive tree `bd3ababa4ff6b62a9e95379e5d92fe364b4754f4`, 3974 entries, 2705 PDF paths including 20 sample/fixture files. Missing manifest paths: 0; unmanifested non-sample PDF paths: 0. This verifies path consistency only.
- **Live-release discovery:** 0 newly confirmed official publications and 0 new secondary leads after the previous checkpoint. No new PDF or LFS bytes. Queue remains 227 unique candidates.
- **CBIC Circular 46/2026-Customs:** manifest attempt at 03:14:30Z returned non-PDF content. The candidate remains unverified; publication/effective dates stay blank and no third-party copy is admitted.
- **Notification 137/2026:** official sources support 2026-10-19; manifest field remains blank. The existing reconciliation script already contains a safe evidence-backed correction, pending a successful workflow runner.
- **Historical provenance correction:** Finance Act 2025's existing pointer (1,280,178 bytes) derives from a prior `--insecure` retrieval; Income-tax Act 2025's Run 81 copy used a third-party mirror and the older LFS pointer lacks accepted strict-TLS provenance. Both require strict-TLS official-source re-verification before being counted as compliant verified media.
- **Actions:** Run #517 attempt 2 failed before steps; runner ID 0, zero visible steps. No downloader ran.
- **Coverage remains incomplete.** The 278 previously reported archived-but-unindexed documents remain unreconciled. Subject/year catalogue sweeps for the Acts, Rules, Finance Acts, GST instruments, treaties, forms and case-law corpus remain outstanding.

---

## Run 80 incremental audit — 30 October 2026, 30/10/2026, 08:40:40 IST

- **Current manifest snapshot:** 2696 records; 2695 downloaded; 1 pending; 2685 PDF records; 2684 downloaded PDF records. Declared PDF-path bytes 1,80,55,66,816; downloaded PDF-path bytes 1,80,47,44,948; total declared bytes 1,81,08,32,616.
- **Repository path audit:** fresh recursive tree 3,972 entries, 2,705 PDF paths including 20 fixtures; zero missing manifest PDF paths and zero unmanifested non-sample PDF paths. Path reconciliation does not prove catalogue completeness.
- **Live releases:** no new instrument verified from an official primary binary in this pass. One secondary-source lead for CBIC Circular 46/2026-Customs was added with an exact CBIC-domain URL candidate; primary retrieval remains inaccessible. Existing CBIC Circulars 257-264 and recent Gazette candidates remain queued.
- **Media:** 0 new verified PDFs and 0 new LFS bytes. Queue now has 227 unique candidates.
- **Coverage remains incomplete.** Subject/year catalogue reconciliation is still outstanding for the Income-tax Acts/Rules, annual Finance Acts, GST legislation and CBIC issuances, treaties/protocols, forms/schemas, and substantive tax tribunal/court decisions. The 278 previously reported archived-but-unindexed records remain unreconciled.

---

## Run 79 incremental audit — 30 October 2026, 05:42 IST (checked 2026-10-30T00:12:54Z)

- **New-release result:** 0 newly published, previously unrepresented in-scope instruments were verified after the Run 78 checkpoint (2026-10-29T23:10:00Z). No new candidates or PDF media were added. Existing recent Gazette candidates remain the priority.
- **Queue:** 227 unique candidates. Queue blob after source-resolution update: `f6483b2e3231c6b20aabdb014f909410b39ba796`, updated 2026-10-30T00:12:54Z. Five existing candidates now have exact official eGazette PDF URLs: 277441, 277451, 277454, 277456 and 277478. Direct retrieval returned 502 or timeout for all five; no binary, first-page identity, final URL, byte count or SHA-256 was obtained. Candidate 277477 remains without an exact direct URL.
- **Manifest:** blob `d28fcde9baf6742be238e683a3815a4c44e0608a`, updated 2026-10-29T23:16:56Z, 4,991,433 bytes. Full blob was fetched and parsed. Counts: 2,695 records; 2,694 downloaded; 1 pending identity verification; 2,684 PDF records; 2,683 downloaded PDF records; declared PDF-path bytes 1,805,173,811; downloaded PDF-path bytes 1,804,351,943; total declared bytes 1,810,439,611.
- **Tree crosswalk:** full, non-truncated tree at `4e1eb992883eceee279118721b69d0640752976b`: 3,970 entries, 2,704 PDF paths including 20 sample fixtures. All 2,684 manifest PDF paths exist; 0 unmanifested non-sample PDF paths. This verifies path reconciliation, not independent re-parsing of every archived binary.
- **Pending media:** Gazette candidate 277401 remains `pending_identity_verification`, declared 821,868 bytes, SHA-256 `0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84`. Do not count it as verified.
- **Stored collector summary (prior collector run, not this orchestration):** 42 attempts, 42 failures, 0 new files, 0 bytes downloaded/archived; 48 source-cooldown skips and 50 item-retry-cooldown skips. The 42 attempt records comprise 41 first-page/identity failures and 1 non-PDF response (CBIC Instruction 21/2026). This orchestration had 0 runner-side downloader attempts and 0 runner-side downloader failures because Actions did not execute.
- **LFS:** Notification 121/2026 (421,278 bytes), DGIT(Systems) Notification 3/2026 (929,515 bytes), and Notification 137/2026 (2,070,763 bytes) pointers match manifest OIDs/sizes. These are pointer checks, not fresh binary downloads. No new LFS bytes were uploaded.
- **Actions:** Scheduled run [#513](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/40976770529), attempt 2, failed before visible steps. Job 123812530082 has 0 steps; logs return HTTP 404 `BlobNotFound`. Runner-side discovery/ingestion did not execute. The workflow still declares `21 * * * *` UTC; the separate recurring automation remains enabled hourly.
- **Source status:** Income Tax latest-news page accessible, newest visible item 27-Oct. GST Council What's New accessible, latest relevant materials dated 8-Oct. CBIC portal search visible, but direct view-pdf responses remain non-PDF/inaccessible; Circulars 257–266 remain primary-source-unverified. eGazette exact URLs resolved but direct requests return 502/timeouts; known runner TLS issue not retested because Actions did not execute. Supreme Court Latest Orders page returns “No records found”; older 29-Oct indexed tax orders predate the checkpoint and remain queued. ITAT visible items are procedural lists, not verified substantive judgments. India Code Income-tax Act 1961 PDF still timed out after the stored cooldown expired. The older Income Tax India host remains under HTTP 403 cooldown until 2026-10-30T13:45:12Z.
- **Notification 137/2026:** official PDF commencement clause supports 2026-10-19 (publication date 2026-10-19), but manifest `effective_date` remains blank. No manifest write was attempted in this run.
- **Coverage:** incomplete. Highest-value gaps remain Income-tax Acts 1961/2025 and Rules 1962/2026, Finance Acts/Bills/memoranda by year, post-2017 GST Acts/Rules/CBIC instruments, treaties/protocols, annual forms/schemas/validation rules, substantive SC/HC/ITAT/CESTAT/GSTAT judgments, and 278 archived documents previously reported as not yet indexed.


# Coverage Audit — Run 77 (2026-10-30T22:05:25Z; report refreshed 2026-10-30T22:07:38Z)

## Current incremental audit

- **Coverage remains incomplete.** Zero newly published, previously unrepresented in-scope tax-law instruments were confirmed after checkpoint `2026-10-29T21:15:59.614Z`. No new PDF media or LFS bytes were verified.
- **Queue:** 227 unique candidates; blob `cb6e383bcbe86b0fba74c625b333b6406c27528f`; 528,564 UTF-8 bytes; updated `2026-10-29T22:07:38Z`. Four CBIC leads remain unverified; the latest stored collector attempt received non-PDF content for their official view-pdf URLs. The candidates are leads, not confirmed archived instruments.
- **Manifest:** live blob `ee1df1a97cfcf2288c1dce49b3df31f55a33ec41`, updated `2026-10-29T22:03:42Z`. The connector returned empty content for this oversized file; no fresh full parse is claimed. Its intervening diff updated failed-attempt records and `last_run_summary`, not the documents array. Carried-forward counts from the last fully parsed snapshot: 2,695 records; 2,694 downloaded; 2,684 PDF records; 2,683 downloaded PDF records; one pending identity check. Declared PDF-path bytes 1,805,173,811; downloaded PDF-path bytes 1,804,351,943; total declared bytes 1,810,439,611.
- **Tree/crosswalk:** no fresh recursive tree enumeration was available through the connected GitHub API tools during this run. The prior verified full crosswalk recorded 3,968 tree entries, 2,704 PDF paths including 20 fixtures, and 2,684 archive PDF paths with no missing manifest paths or unmanifested non-sample paths. Subsequent observed commits changed queue, manifest attempt metadata, source registry and report files, not PDF paths; counts are therefore inherited by verified commit delta, not newly enumerated.
- **Stored collector delta:** latest summary at `2026-10-29T22:03:42Z`: 9 attempts, 9 failures, 0 new files, 0 bytes downloaded, 0 bytes archived; 47 source-cooldown skips and 84 item-retry-cooldown skips. Failures: Gazette candidates 277401 and 277417 failed first-page identity; CBIC circulars 265/266 and Notifications 03/06 returned non-PDF content; Mauritius and Singapore treaty PDFs had no usable first-page text; India Code Income-tax Act 1961 endpoint timed out.
- **Current orchestration:** 0 downloader attempts / 0 downloader failures; no new PDFs verified and 0 actual LFS bytes uploaded. The runner did not execute.
- **Priority notifications:** LFS pointers for Notification 121/2026, DGIT(Systems) Notification 3 of 2026, and Notification 137/2026 match their recorded OIDs/sizes. Pointer verification is not a fresh binary download. Notification 137/2026's supported effective date is 2026-10-19 based on its publication date and commencement clause, but the manifest field remains blank.
- **Actions:** Run [40950337828](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/40950337828), job 123760586369, failed after retry with zero visible steps; logs returned HTTP 404 `BlobNotFound`. No runner-side discovery or ingestion is claimed.

## Highest-priority unresolved coverage

1. Restore observable GitHub Actions runner execution.
2. Obtain genuine official binary PDFs for the four CBIC leads and establish whether Circulars 257–264 exist from official primary sources.
3. Resolve eGazette candidates 277401, 277417, 277441, 277451, 277454, 277455, 277456, 277477 and 277478; keep first-page identity failures pending.
4. Correct Notification 137/2026's `effective_date` through the authoritative reconciliation workflow; do not overwrite the oversized manifest from a partial read.
5. Obtain direct official Supreme Court/eSCR and ITAT PDFs for substantive tax cases; do not treat viewer pages or cause lists as archived judgments.
6. Continue historical coverage of Income-tax Act 1961 original text and amendments, Income-tax Act 2025, Finance Acts/Bills/memoranda, Income-tax Rules 1962/2026, GST Acts/Rules/instruments, treaty protocols, annual forms/schemas and substantive SC/HC/ITAT/CESTAT/GSTAT judgments.
7. Reconcile the 278 archived documents previously reported as absent from the search index, stale source-registry/coverage/backfill snapshots, and the integrity report's older manifest count.

## Source availability

- **Income Tax Department:** latest-news page accessible; newest visible item dated 27-Oct-2026. Notification 137 PDF text accessible; no later release confirmed.
- **CBIC Tax Information Portal:** searchable portal visible; latest visible circular is 256/02/2026-GST dated 25-Jul-2026. Four queued candidate endpoints returned non-PDF content in the latest stored collector attempt.
- **eGazette:** direct retrieval timed out in web research; latest collector downloads for 277401 and 277417 failed identity checks. Prior runner TLS certificate-verification issue remains unresolved.
- **Supreme Court:** Latest Orders page accessible but returns “No records found”; earlier search-indexed tax/revenue orders remain queued and direct PDFs unresolved.
- **ITAT:** official search results expose procedural listings; direct notice-board retrieval timed out.
- **DGTR:** official page accessible; 29-Oct Glycine extension already manifested.
- **India Code:** official Income-tax Act 1961 PDF lead exists, but direct upload host timed out; cooldown active until `2026-10-30T00:03:35Z`.
- **Income-tax India (older host):** HTTP 403 cooldown remains active until `2026-10-30T13:45:12Z`; do not retry before expiry.

Main SHA before this audit write: `c73323c8925a6948e4fa28e71d70a3bbb82a11b7`.

# Coverage Audit — Run 64 (2026-10-29T03:15:44Z)

## Current incremental audit

- **Coverage remains incomplete.** No new in-scope publication after the previous checkpoint was verified.
- Queue: 222 unique candidates; queue blob SHA 8c0224e38531c8ab393d0b3eec80489fcdc5521b. Three existing Supreme Court tax judgment records corrected to match the official Latest Judgments section. Direct PDFs remain unresolved.
- Manifest blob 45df8454a6fb77d8a9516b36ca18c97c31979879 is unchanged from the last fully parsed snapshot at 2026-10-29T00:41:58Z. Counts carried forward: 2,691 records, 2,680 PDF records, 2,679 downloaded PDF records, 1 pending PDF; declared PDF bytes 1,801,211,178, downloaded PDF bytes 1,800,389,310, total declared bytes 1,806,476,978. Current connector read returned empty content for this oversized file; no fresh full parse is claimed.
- Tree: complete recursive listing, 3,940 entries, non-truncated, 2,700 PDF paths including 20 samples and 2,680 non-sample PDF paths. Previous full crosswalk had zero manifest paths missing and one orphan pointer; commit 14b4a09 removed that sole pointer, and compare confirms no other path changes. Current counts reconcile by verified delta, not a fresh full manifest parse.
- Media delta: 0 new verified PDFs, 0 actual LFS bytes uploaded, 0 downloader attempts by this orchestration. Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded. Notification 137/2026 remains downloaded with a blank effective_date; supported date 2026-10-19, repair pending.
- Actions run #482 attempt 2 failed before visible steps; zero steps and log retrieval 404 BlobNotFound. No runner-side source probes or ingestion ran.

## Highest-priority unresolved coverage

1. Official primary PDFs for reported CBIC Circulars 257–264 and secondary-only GST Notifications 03/06/07/08/09-2026.
2. Gazette candidates 277441, 277451, 277454, 277455, 277456, 277477 and 277478; eGazette direct access still times out and runner TLS verification remains unresolved.
3. Direct official Supreme Court/eSCR PDF binaries for queued tax/revenue judgments, including the three corrected judgment candidates; viewer pages remain HTML/loading shells.
4. Notification 137/2026 effective-date correction through the authoritative collector reconciliation workflow.
5. Historical legislation and versions: Income-tax Act 1961 and amendment history; Income-tax Act 2025; Finance Acts/Bills/memoranda; Income-tax Rules 1962/2026 and corrigenda; post-2017 GST legislation/rules/instruments; treaty/protocol texts; annual ITR forms/schemas/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT judgments.

## Source availability

- Income Tax Department latest-news page: accessible; newest visible item dated 27-Oct-2026.
- Supreme Court homepage/Latest Judgments: accessible; four relevant judgment candidates already queued; direct PDF binary unresolved.
- ECCS advisory index: accessible; Advisory 13 dated 28-Oct already manifested.
- CBIC-GST homepage: accessible but visible What's New list is stale.
- CBIC Tax Information Portal: direct retrieval timed out; prior runner HTTP 502/TLS issuer-chain failure remains.
- eGazette: direct retrieval timed out; prior runner TLS certificate-verification failure remains.
- ITAT What's New: visible through official search result; latest items are procedural lists, not verified substantive individual judgments.

# Coverage Audit — Run 62 (2026-10-28T18:08:12Z)

## Current incremental audit

- **Coverage remains incomplete.** This run confirmed 0 newly published in-scope instruments with a verified publication/upload timestamp after the Run 61 checkpoint (`2026-10-28T17:35:06Z`). The direct eGazette listing timed out, so the live Gazette sweep is not certified complete.
- Queue after the historical catch-up write: **217 unique candidates**, queue blob `ecb83b0afd127f14ac31764002ecdf3844b394a7`, updated `2026-10-28T18:07:06Z`, canonical UTF-8 length **487,996 bytes**.
- Three historical Supreme Court tax/customs order candidates were added with direct PDF URLs blank: Sree Metaliks Ltd v Director General of Income Tax (Diary 57608/2025), HP India Sales v Commissioner of Customs (C.A. 4206/2026; Diary 13584/2026), and Continental Automotive Brake Systems v Commissioner of Customs (C.A. 13764/2026; Diary 46216/2026). Official listing metadata only; order bodies, substantive status and holdings remain unverified.
- Live manifest blob `23660682ba6d90360106ea339059ef84387d5b09` was fully fetched and parsed; manifest last updated `2026-10-28T17:31:09Z`. Counts: **2,691 records; 2,680 PDF records; 2,679 downloaded; 1 pending; 1,948 attempt records**. Declared PDF-path bytes: **1,801,211,178**; downloaded PDF-path bytes: **1,800,389,310**; all-record declared bytes: **1,806,476,978**.
- The manifest's last collector summary reports 2 attempts, 2 failures, 0 new files and 0 bytes; it is older than the queue update and still says 214 queued entries. It was not rewritten because this orchestration did not run the downloader. New PDFs and actual LFS bytes added by this orchestration: **0 / 0**.
- The known unmanifested Circular 257 pointer remains at `documents/official/gst/2026/cbic-circular-no-257-03-2026-gst-guidelines-for-gst-registration-applications-a9a6269ff667.pdf`: Git blob 128 bytes, LFS OID `8cae5f549f88e0e59a76f6862c0ce768762b729a915c5c19a19cfb4f373c3d29`, declared LFS payload 100 bytes, no matching manifest record. Direct fetch confirms it is a pointer, not a PDF binary. The crosswalk is not certified.
- Notification 137/2026 remains downloaded (2,070,763 bytes; SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`) but the manifest effective-date field remains blank; the previously verified official instrument supports 2026-10-19. Notifications 121/2026 and DGIT(Systems) Notification 3 of 2026 remain marked downloaded and were not requeued.
- The last full recursive tree snapshot remains `2026-10-28T17:23:35Z` (tree `ae46ea8e011e984a602c131cdd4f2735abf27d39`, 3,937 entries, 2,701 PDF paths including 20 samples). A fresh recursive tree enumeration was not available this run; the orphan pointer was checked directly.
- Official web-research listings accessible: Supreme Court Latest Orders, Income Tax Latest News, ECCS advisory index, CBIC-GST homepage and GST Council press releases. ITAT direct opening timed out and its visible 28-Oct items were administrative/procedural. eGazette direct opening timed out. These are web-research observations, not runner connectivity.
- Known source blockers remain eGazette runner TLS verification failure; Tax Information Portal prior HTTP 502/TLS issuer-chain problem; Income Tax India HTTP 403 cooldown through `2026-10-29T13:08:50Z`; prior India Code timeout; and unresolved MEA treaty/GSTAT binaries. No runner-side source probes occurred.
- Latest confirmed Actions evidence remains [Run #470](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/40734544910), job `122979443755`: zero visible steps and HTTP 404 `BlobNotFound` logs. No successful runner execution was verified.

## Run 62 next priorities

1. Re-fetch live main, queue and manifest; preserve new-release discovery as the first step of every run.
2. Restore Actions execution/observability without changing TLS policy; do not claim that new scripts or tests ran until logs prove it.
3. Resolve Gazette 277477/277478 and existing 277441/277451/277454/277455/277456 through verified official PDFs or exact alternate government/court domains.
4. Find official primary PDFs for CBIC Circulars 257–264; keep all unresolved candidates pending.
5. Execute the guarded Notification 137 effective-date correction and orphan-pointer reconciliation only when the runner has actually validated the live manifest and tree.
6. Resolve official Supreme Court/eSCR order binaries for the new and existing tax/customs/CGST candidates; inspect the order bodies before deciding substantive status or holdings.
7. Continue the original/as-enacted Income-tax Act 1961 and amendment history, Income-tax Act 2025, historical Finance Acts/Bills, Rules 1962/2026, GST amendments, treaty protocols, annual forms/schemas and substantive SC/HC/ITAT/CESTAT/GSTAT corpus.

**No full-coverage claim is made.**

---

# Coverage Audit — Run 60 (2026-10-28T17:03:17Z)

## Run 60 incremental audit

- Live main before this report commit: 714ba9b4cbb67e46acbc8b4897ebdb82e118d79f; root tree: ca3aea890a630707c15bc4dfb33193904ce66045.
- Current queue before this report commit: 214 unique IDs; queue count field 214. Two eGazette catalogue candidates and six historical Supreme Court order candidates were added. None has a direct PDF URL or archived-media claim.
- New instruments with a confirmed publication timestamp after the previous checkpoint: 0. The two new Gazette candidates are dated 28-Oct-2026 but the listing does not expose exact posting times.
- New PDFs / actual LFS bytes in this run: 0 / 0.
- Last fully parsed manifest snapshot: 2,691 records, 2,680 PDF records, 2,679 downloaded, 1 pending; declared PDF-path bytes 1,801,211,178 and downloaded PDF-path bytes 1,800,389,310. The current manifest blob SHA is aa23c1153d8f1514b8dc6e7071f4d1f9e98fbe37 (4,952,336 bytes), but the connector did not return its content; the latest autopilot diff at 2026-10-28T17:21:15Z changed only top-level updated_at_utc and last_run_summary, not document records. That summary records 213 queued, 0 attempted, 0 new files and 0 bytes downloaded/archived; the current queue is 214, so the summary is one candidate behind. The counts remain last-confirmed snapshot values, not a fresh full parse.
- Crosswalk is not currently certified: one unmanifested non-sample LFS pointer remains at documents/official/gst/2026/cbic-circular-no-257-03-2026-gst-guidelines-for-gst-registration-applications-a9a6269ff667.pdf (Git blob 128 bytes, declared LFS payload 100 bytes). It is not accepted as a verified PDF.
- Notification 137/2026's source-registry record supports effective date 2026-10-19; the manifest field was previously observed blank. A guarded runner-side reconciliation step was added, but its result is pending actual workflow execution.
- Pipeline gap: the historical Gazette queue script consumes a static discovery index. This run adds a live eGazette listing refresh before historical backfill, using strict TLS and never guessing a direct PDF URL. The workflow now includes offline tests and a guarded metadata repair step.
- Push-triggered Actions Run #467 (https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/40733681490) failed before visible steps; job 122976411373 has an empty step list and log retrieval returns HTTP 404 BlobNotFound. The new discovery/reconciliation scripts have not executed. No runner-side source probes occurred.
- Coverage remains incomplete. Highest priorities: resolve Gazette 277477/277478 and existing 277441/277451/277454/277455/277456; official CBIC Circulars 257–264; direct Supreme Court/eSCR binaries; original Income-tax Act 1961 and amendments; historical Finance Acts/Bills; Rules 1962/2026; GST amendments; treaties; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT corpus.


## Current incremental audit

Coverage remains **incomplete**. Live main at run start was `99906cadc7f91f63c4133ec5ee7647e97d3fc1ee`, root tree `44a3be4358b3cf27f7ba373d3774d7aa519cd968`. Recursive tree: 3926 non-truncated entries, 2700 PDF paths including 20 samples, 2680 non-sample archive PDF paths. Live manifest: 2691 records, 2680 PDF records, 2679 downloaded and 1 pending. PDF-path bytes 1801211178; downloaded PDF-path bytes 1800389310; total declared bytes 1806476978. Pre-write tree/manifest crosswalk passed with zero missing manifest paths and zero unmanifested non-sample PDF paths.

Queue before this run: 202. Added 2 official Gazette catalogue candidates, giving 204 unique candidates:
- `egazette-cg-dl-e-28102026-277456-gst-council-recommendations-candidate`: Ministry of Finance listing dated 28-Oct-2026; GST Council recommendations, nonbinding unless implemented; full subject/direct PDF unresolved.
- `egazette-cg-dl-e-28102026-277455-cvd-pvc-suspension-resin-candidate`: Ministry of Commerce and Industry listing dated 28-Oct-2026; CVD investigation concerning PVC S…; exact subject/direct PDF unresolved. A related DGTR PDF exists but is not confirmed to be the same document.

ECCS Advisory 13's catalogue discrepancy is resolved at the index level: the official ECCS advisory page lists the advisory dated 28-Oct and links the two-page PDF. Existing manifest record remains downloaded; this run did not re-download its payload. Notification 137/2026's effective date is verified as 2026-10-19, but its manifest field remains blank after the attempted multi-file Git Data API write failed at the transport layer before main moved. No manifest repair is claimed.

No runner-side source probes occurred because Actions Run #458 failed before visible steps. No new PDFs or LFS bytes were uploaded. Historical priorities remain original Income-tax Act 1961/amendment history; Finance Acts/Bills/memoranda 1995–2014; Rules 1962/2026 and corrigenda; post-2017 GST/CBIC; Circulars 257–264; Gazette candidates 277441/277451/277454/277455/277456; treaty/protocol effective dates; annual ITR forms/schemas/validation; substantive SC/HC/ITAT/CESTAT/GSTAT judgments.

[Run 55 report](./reports/2026/10/28/1208Z-run55.md)

---

# Coverage Audit — Run 54 (2026-10-28T11:15:43Z)

## Current incremental audit

Coverage remains **incomplete**. Run 54 began from main `168d20ad24b574e476d5aaa2973e2eba99d1c1e6`; the current recursive Git Trees endpoint is unavailable through the connected tool set. Last full tree snapshot: 2026-10-28T10:27:20Z, tree `6a29f4cd0e7293335d73372e0d5f1988cc21079a`, 3,924 entries, 2,700 PDF paths including 20 samples; the crosswalk passed at that time, but it is not a fresh Run 54 audit.

The live queue was fetched and parsed: 202 objects, count field 202, 202 unique IDs; blob `e3e4cb0bb98a5aa3b9e8dea19778850cea4f8779`, updated 2026-10-28T10:27:20Z. The live manifest blob SHA remains `2fcb145ecdc0e15f9d45086d68ee54e5d112dac8`, last updated 2026-10-28T09:43:32Z, but the connector returned no payload content for a fresh parse. Carry forward the last fully parsed counts: 2,691 records; 2,680 PDF records; 2,679 downloaded; 1 pending; 1,801,211,178 declared PDF-path bytes; 1,800,389,310 downloaded PDF-path bytes; 1,806,476,978 total declared bytes. Do not represent these as a new full manifest parse.

No newly published, previously unrepresented official tax-law instrument with a verified publication/upload timestamp after the Run 53 checkpoint (2026-10-28T10:34:00Z) was confirmed. No new queue candidates or manifest PDF records were added. Official listings checked via web research: Supreme Court Latest Orders (newest visible uploads predate Run 53 checkpoint); CBIC Tax Information Portal search results (Circulars 255/01/2026-GST and 256/02/2026-GST; direct retrieval HTTP 502); CBIC-GST homepage (existing HSNS Cess items); ECCS advisory index (last updated 26-Oct and lists through Advisory 11, not Advisory 13); GST Council 57th-meeting recommendations (8-Oct, nonbinding until implemented); Income Tax Department search results (older records; Notification 137/2026 already represented); ITAT procedural lists only. No runner-side source probes occurred.

ECCS Advisory No. 13/SYS/WZU/2026 remains in the manifest based on the prior background collector record (808,937 bytes, SHA-256 `3ad22ea32eda0af68d47a822d8004eea054466abdbafbcc1bd007fbbae29b811`, previously recorded strict-TLS/PDF/first-page verification and matching LFS pointer). Its official-index cross-link and precise publication time remain unresolved; do not requeue without media-invalidity evidence. The eight CBIC Circular 257–264 records remain secondary-only with blank PDF URLs and `primary_source_verified=false`.

Run 54 archived 0 PDFs and uploaded 0 LFS bytes. The prior background collector summary at 09:43:32Z reported 1 PDF/808,937 bytes and 1 failed DGTR Decor Paper identity check; that is not Run 54 activity. Latest inspectable Actions Run #457 attempt 2 failed before visible steps, job 122755288019, logs HTTP 404 `BlobNotFound`; no downloader ran. The connected tool set lacks a current workflow-run listing endpoint. The next configured slot is 2026-10-28T11:21:00Z.

## Highest-value unresolved coverage gaps

1. Official primary URLs/PDFs for CBIC Circulars 257/03/2026-GST through 264/10/2026-GST.
2. ECCS Advisory 13 official-index cross-link and publication-time reconciliation.
3. Exact official binaries for Gazette candidates 277441, 277451 and 277454; maintain strict TLS.
4. Direct official Supreme Court order PDFs and substantive classification for queued tax/customs matters.
5. Original/as-enacted Income-tax Act, 1961 and amendment history; enacted Finance Acts/Bills/memoranda, especially 1995–2014; Income-tax Rules 1962/2026 and corrigenda.
6. Post-2017 GST/CBIC Acts, rules, notifications, circulars and orders; treaties/protocols with effective dates; annual ITR forms, schemas and validation versions; substantive SC/HC/ITAT/CESTAT/GSTAT judgments.

[Run 54 report](./reports/2026/10/28/1115Z-run54.md)

---

# Coverage Audit — Run 52 (2026-10-28T10:14:55Z)

## Current incremental audit

Coverage remains **incomplete**. Live main at run start was af8b045bba2e807239ac171ebca7fb8e358796c1, root tree ecb2ada0e991aac453099cf09fd0fa5a0e9c2e36, with 3923 non-truncated entries and 2700 PDF paths including 20 samples. The full manifest has 2691 records, 2680 PDF records, 2679 downloaded PDF records and 1 pending identity-verification PDF. Declared PDF-path bytes are 1801211178; downloaded PDF-path bytes are 1800389310; total declared bytes are 1806476978. The pre-write tree/manifest crosswalk passed with zero missing manifest PDF paths and zero unmanifested non-sample PDF paths.

No new instrument with a confirmed official publication/upload timestamp after the previous checkpoint (2026-10-28T09:15:32Z) was verified. One CBIC Customs ECCS Advisory No. 13/SYS/WZU/2026 dated 28-Oct-2026 appeared in the live manifest at 09:42:11Z, after the previous checkpoint, with 808,937 bytes and SHA-256 3ad22ea32eda0af68d47a822d8004eea054466abdbafbcc1bd007fbbae29b811. The manifest records strict-TLS retrieval and first-page identity verification; the LFS pointer OID/size match. The official ECCS advisory index last updated 26-Oct-2026 still lists through No.11 and does not yet link No.13, and direct PDF access was unavailable in web research. Exact publication time after the previous checkpoint remains unconfirmed; keep catalogue cross-link review pending.

The eight CBIC circular leads 257/03/2026-GST through 264/10/2026-GST remain secondary-only, with blank PDF URLs and primary_source_verified=false. No third-party media was archived. Actions Run #457 attempt 2 failed before visible steps, so no runner-side source probes occurred. The separate background collector summary reports 2 attempts, 1 new PDF/808,937 bytes, and 1 first-page identity failure on the DGTR Decor Paper interested-party list (missing expected China PR identity group).

## Immediate gaps

- Resolve official CBIC primary URLs/PDFs for Circulars 257–264.
- Reconcile the ECCS Advisory 13 direct-PDF record with the official advisory catalogue.
- Resolve Gazette candidates 277441/277451/277454 without disabling TLS.
- Obtain direct official Supreme Court order PDFs and verify substantive holdings.
- Continue original/as-enacted Income-tax Act 1961, Finance Acts/Bills/memoranda 1995–2014, Income-tax Rules 1962/2026, GST/CBIC amendments, treaties/protocols, annual forms/schemas, and substantive SC/HC/ITAT/CESTAT/GSTAT corpus work.

---

# Coverage Audit — Run 51 (2026-10-28T09:15:32Z)

## Current incremental audit

Coverage remains **incomplete**. The current live main tree at run start has 3921 entries and 2699 PDF paths including 20 sample PDFs. The manifest has 2690 records, 2679 PDF records, 2678 downloaded PDF records and 1 pending identity-verification PDF. Declared PDF-path bytes are 1800402241; downloaded PDF-path bytes are 1799580373; total declared bytes are 1805668041. The recursive tree/manifest crosswalk passed before checkpoint writes with zero missing manifest paths and zero unmanifested non-sample PDF paths.

No new unrepresented in-scope instrument published after the previous checkpoint was verified. Official listings checked in web research: Supreme Court Latest Orders (no newer tax item verified), CBIC-GST homepage (only already represented HSNS notices/advisory), GST Council press releases (latest visible 57th-meeting recommendations dated 08-Oct-2026), Income Tax Department search results (latest visible dated items are already represented), and ITAT homepage (procedural cause/pronouncement lists only). These checks are not runner-side host probes.

Eight CBIC circulars numbered 257/03/2026-GST through 264/10/2026-GST remain secondary-source leads, not primary-source-verified documents. The official CBIC Tax Information Portal search result shows Circular 256/02/2026-GST dated 25-Jul-2026 and Circular 255/01/2026-GST dated 25-Jun-2026; direct retrieval returned HTTP 502/timeout in web research, and prior runner evidence records TLS issuer-chain failure. No third-party mirror was archived.

The latest scheduled Actions run (#456) and its normal API retry both failed before visible steps. Attempt 2 job 122728201201 has no steps/log URL; log retrieval returned HTTP 404 BlobNotFound. The exact platform cause is not exposed; no downloader ran and no runner-side source success can be claimed.

Current blockers remain: eGazette TLS certificate failure; CBIC portal TLS/HTTP 502; Income Tax Department HTTP 403 cooldown until 2026-10-28T12:23:39Z; India Code direct upload timeout; unresolved treaty first-page identity; GSTAT journal API/direct binaries; and Supreme Court viewer HTML without direct PDF binaries.

## Previous audit — Run 50

## Current incremental audit

Coverage remains **incomplete**. The live main tree at run start had 3920 entries and 2699 PDF paths including 20 synthetic samples. The manifest has 2690 records, 2679 PDF records, 2678 downloaded PDF records and 1 pending identity-verification PDF. Declared PDF-path bytes are 1800402241; downloaded PDF-path bytes are 1799580373; total declared bytes are 1805668041. The pre-commit tree/manifest crosswalk passed with zero missing manifest PDF paths and zero unmanifested non-sample PDF paths.

No new in-scope tax instrument published after the previous checkpoint was verified. Eight reported CBIC circulars numbered 257/03/2026-GST through 264/10/2026-GST (reported date 26-Oct-2026) were absent from the queue and manifest and are now recorded only as **secondary-source leads pending official primary-source verification**. No direct official PDF URLs were found; they are not counted as verified instruments or archived documents. The official CBIC portal result still shows Circular 256/02/2026-GST dated 25-Jul-2026 and Circular 255/01/2026-GST dated 25-Jun-2026, and direct portal retrieval returned HTTP 502 in web research.

Other major gaps remain: original/as-enacted Income-tax Act, 1961 and amendment history; original enacted Finance Acts/Bills/memoranda by year, particularly 1995–2014; Income-tax Rules 1962/2026 and corrigenda; post-2017 GST/CBIC instruments; treaty/protocol texts with effective dates; annual ITR forms, schemas and validation versions; and substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders. Gazette candidates 277441, 277451 and 277454 remain pending exact official PDF resolution and first-page identity. Supreme Court order viewer HTML candidates remain unarchived until direct binaries are verified.

The authoritative ingestion workflow did not reach its first step in Run 50: Run #455 attempt 2 failed with runner ID 0, no runner name and zero steps. Thus no runner-side host probes or downloader attempts occurred. Web-research access is not treated as runner connectivity.

## Previous detailed catalogue audit


Coverage remains **incomplete**. This audit used the live main tree, full manifest blob and live queue before the checkpoint write.

## Current reconciled state

- Main SHA at audit start: `4163960ae3cf769f1da40dbd9522362ce8258e7d`; root tree SHA: `fce8305ddd1d4887a7351d895177eb6530a7f8f2`.
- Tree: 3919 entries, non-truncated; 2699 PDF paths including 20 sample PDFs; 2679 non-sample PDF paths.
- Manifest: 2690 records; 2679 PDF paths; 2678 downloaded; 1 pending identity-verification PDF.
- Declared PDF-path bytes: **1800402241**; downloaded PDF-path bytes: **1799580373**; total declared bytes: **1805668041**.
- Manifest blob SHA `7851ef746611a98db02597e036b9695b5aa69ae1`; queue blob before update `24a2fe22e87e99c5cbd5771acd9afb3caef29f9c`.
- Crosswalk: **0 missing manifest paths; 0 unmanifested non-sample PDF paths**. The 20 sample PDFs are excluded from the official archive manifest by design.
- Queue before this run: 190; after four historical catch-up candidates: 194. No manifest or media record changed.

## Official discovery and backfill

- New in-scope legal instruments verified since the prior 06:35Z checkpoint: **0**.
- New-release candidates queued: **0**.
- Historical Supreme Court order listing candidates added: **4** (Orange 78 Rue; Nokia Solutions; Nirmal Seeds; Abhishek Mundhra). Their official viewer pages are HTML/loading content, so all remain pending direct PDF resolution, first-page identity and substantive classification.
- Larsen and Toubro v Additional Commissioner was excluded pending evidence of tax nexus; title alone is insufficient.
- Run 48 Finance Act 2025 sandbox re-fetch used disabled TLS verification and is rejected as fresh verification. The existing manifest record has a separate prior strict-TLS verified materialized-binary record and matching LFS pointer. No media was changed.

## Cooldown correction

The prior Run 49 draft incorrectly treated `2026-10-28T12:23:39Z` as local time. The Income Tax Department HTTP 403 cooldown remains active at this checkpoint and expires at 17:53:39 IST. Do not retry before expiry.

## Pipeline and coverage blockers

- Latest observed Actions run #455 failed before visible steps; zero steps and HTTP 404 BlobNotFound logs. No downloader execution; exact startup cause unknown.
- eGazette certificate verification; CBIC Tax Information prior HTTP 502/TLS chain; Income Tax India HTTP 403 cooldown still active until `2026-10-28T12:23:39Z` (17:53:39 IST); no retry before expiry and no fresh runner probe; India Code timeout; MEA treaty identity; GSTAT E-Journal/API; and Supreme Court viewer-to-PDF resolution remain open.
- Historical priorities: original Income-tax Act 1961 and amendments; enacted Finance Acts/Bills/memoranda 1995–2014; Rules 1962/2026 and corrigenda; post-2017 GST/CBIC; treaties/protocols/effective dates; ITR forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT corpus.

---

# Coverage Audit — Run 45 (`2026-10-28T04:06:11Z`)

Coverage remains **incomplete**. No new official legal instrument was verified in this bounded sweep. Work this run focused on live queue/manifest reconciliation and recording two background Finance Bill PDF additions.

## Current reconciled state

- Main SHA at audit start: `b2ca72e961c71d3b06a36a0e5309f0ce44bec57c`; root tree SHA: `8f632fc2011a6e35dba3f116263226dd5f6bd30e`.
- Queue: **187 actual objects**. Stale `queue_count=193` corrected to 187 after all six IDs absent since Run 44 were matched to downloaded manifest records. No candidate was requeued.
- Manifest: **2,690 records; 2,679 PDF paths; 2,678 downloaded PDF paths; 1 pending identity-verification PDF**. The 11 non-PDF path records are schema/validation JSON.
- Declared PDF-path bytes: **1,800,402,241**; downloaded PDF-path bytes: **1,799,580,373**; total declared bytes across all records: **1,805,668,041**.
- Tree: **3,915 entries; 2,699 PDF paths including 20 samples; 2,679 non-sample PDF paths**. Crosswalk passed with zero missing manifest paths and zero unmanifested non-sample PDF paths.
- Background archive delta since Run 44: two Finance Bill 2011 components, **812,056 bytes** total. Manifest verification notes and LFS pointer OIDs/sizes match; underlying payloads were not independently downloaded in Run 45.
- Latest observed Actions run #453 failed before steps; job had zero visible steps and log retrieval returned 404 BlobNotFound. Scheduled run #450 also failed before steps.

## Highest-value gaps

1. Original/as-enacted Income-tax Act, 1961 and amendment history.
2. Enacted Finance Acts, Bills and memoranda by year, particularly 1995–2014; Bill components and explanatory memoranda are not enacted law.
3. Income-tax Rules 1962/2026, amendments and corrigenda.
4. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules, CBIC notifications, circulars and orders.
5. Treaty/DTAA/TIEA/MoU protocols with versions and effective dates.
6. Annual ITR forms, instructions, schemas and validation-rule versions.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

## Source-specific blockers

- eGazette: direct binary unresolved; known runner TLS certificate-verification failure.
- CBIC Tax Information Portal: prior HTTP 502 and TLS issuer-chain failure; direct page timed out in web research.
- Income Tax Department: runner HTTP 403 cooldown through `2026-10-28T12:23:39Z`.
- India Code: original Income-tax Act, 1961 binary unresolved; no fresh runner probe.
- MEA: Mauritius Protocol 2024 and Singapore Third Protocol 2016 need first-page identity verification.
- GSTAT: E-Journal/API and individual judgment binaries unresolved.

See [Run 45 report](https://github.com/harshyadavv2456/NeuroTrom-legal/blob/main/research/reports/2026/10/28/0406Z-run45.md) for details.

---

# Coverage Audit — Run 44 (2026-10-28T03:12:06Z)

Coverage remains **incomplete**. The official-source sweep verified no new, previously unrepresented instrument dated 28 October. The main progress was queue integrity recovery and discovery of two historical Finance Bill 2011 components.

## Current reconciled state

- Queue: **193 actual objects**, `queue_count=193`; latest queue blob SHA `f50906227ecda5ae2a5f6ec0ef64e826661c4709`.
- Queue integrity: four historical Bill/memorandum records absent from the live main queue were restored from the verified Run 43 checkpoint. Three other components were already in the manifest and were not requeued.
- Historical candidates added this run: two Finance Bill, 2011 components linked from the official [Ministry of Finance/NIC Finance Bill listing](https://www.indiabudget.gov.in/budget2011-2012/bill.asp): Chapter I (Preliminary) and Chapter II (Rates of Income-tax). They are Bills as introduced, not enacted law; strict-TLS runner binary/LFS verification is pending.
- Manifest: **2,688 records; 2,677 PDF records; 2,676 downloaded; 1 pending identity-verification PDF**. Blob SHA `643af365b3efd4cd63c481f815e7ff2aab6f716c`, updated `2026-10-28T02:27:55Z`.
- Declared PDF-path bytes: **1,799,590,185**; downloaded PDF-path bytes: **1,798,768,317**; total declared bytes: **1,804,855,985**.
- This orchestration archived **0 new PDFs** and added **0 actual LFS bytes**. The manifest records three background Bill/memorandum PDF additions totalling 69,386 declared bytes; their pointer OIDs/sizes match, but their payloads were not re-downloaded in this run.
- The live manifest's single pending PDF remains Gazette candidate 277401 (Titanium Dioxide), 821,868 recorded bytes, SHA-256 `0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84`; first-page identity is unresolved.
- Current recursive tree/path crosswalk **not re-run**: the connector does not expose a Git Trees read. The last full crosswalk at `2026-10-28T02:06:24Z` passed with 3,911 entries and 2,697 PDF paths including 20 samples, zero missing manifest paths and zero unmanifested non-sample paths. It is stale after later commits; do not treat it as current.

## Official-source sweep

- Income Tax Department/CBDT: the latest visible statutory news cards are dated 12 October; Circular No. 7/2026 is already represented. Notification 137/2026 remains represented; no duplicate.
- CBIC: the official homepage shows HSNS Cess Notifications 01/2026–03/2026 and Advisory 09/2026, already represented. The Tax Information Portal timed out in web research; prior runner HTTP 502 and TLS issuer-chain failures remain.
- Supreme Court: the latest visible tax/revenue order candidates are already queued, but direct PDFs remain unresolved. No new substantive tax order was verified in this sweep.
- DGTR: visible recent Glycine/PVC Suspension Resin/Isopropyl Alcohol items are already represented. No new 28 October instrument was verified.
- eGazette candidates 277441, 277451 and 277454 remain pending exact official PDF resolution and first-page identity verification; no effective dates or legal classifications were inferred.
- These are web-research/listing observations, not runner connectivity tests.

## Highest-value unresolved coverage

1. Original Income-tax Act, 1961 and full amendment history.
2. Original enacted central Finance Acts and their Bills/memoranda, especially 1995–2014. The official Legislative Department [list of amending Acts](https://www.legislative.gov.in/static/uploads/2025/06/841228c964177f4503f2d0aacf6d696e.pdf) identifies Finance Act 2011 as Act No. 8 of 2011; the queue metadata is corrected, but the original enacted PDF, assent/publication metadata and section-specific commencement remain unresolved. Do not substitute the Bill as introduced or its memorandum. Do not substitute the as-introduced Bill or the explanatory memorandum.
3. Income-tax Rules 1962/2026, amending notifications and corrigenda.
4. Post-2017 GST/CBIC Acts, Rules, notifications, circulars and orders.
5. Treaty/protocol texts with effective dates; annual ITR forms, schemas and validation-rule versions.
6. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

## Current blockers

- `egazette.gov.in`: direct PDF unresolved; known runner certificate-verification failure. Do not disable TLS verification.
- `taxinformation.cbic.gov.in`: prior HTTP 502 and runner TLS issuer-chain failure; direct page timed out in web research.
- `www.incometaxindia.gov.in`: HTTP 403 cooldown through `2026-10-28T12:23:39Z`; do not retry through the runner before expiry.
- `upload.indiacode.nic.in`: prior timeout; no fresh runner probe; original Income-tax Act, 1961 unresolved.
- `www.mea.gov.in`: Mauritius Protocol 2024 and Singapore Third Protocol 2016 require first-page identity checks.
- `gstat.gov.in`: E-Journal/API route and individual judgment binaries unresolved.
- GitHub Actions Runs #450 and #451 failed before visible steps; log retrieval returned HTTP 404 `BlobNotFound`. No downloader ran and the exact platform startup cause is not exposed.

## Run 44 evidence links

- [Run 44 report](reports/2026/10/28/0312Z-run44.md)
- [Live queue](download-queue.json)
- [Live manifest](download-manifest.json)
- [Source registry](source-registry.json)
- [Backfill plan](backfill-plan.md)

---

# Coverage Audit — Run 43 (2026-10-28T02:06:24Z)

Coverage remains **incomplete**. No new unrepresented official legal instrument was verified. Four historical Finance Bill/memorandum candidates were restored after the live queue regressed from 194 checkpoint objects to 187 while retaining a stale `queue_count=194`. Three other Run 42 components are manifest-downloaded (69,386 declared bytes); pointer OIDs and sizes match, but this run did not independently retrieve the underlying LFS payloads.

## Current status

- New official releases: 0 unrepresented instruments verified.
- Historical queue repair: 4 records restored, pending strict-TLS runner binary validation.
- Manifest-downloaded Bill components: Finance Bill 2013 Chapters I and II, and explanatory memorandum Part 2; 69,386 declared bytes total.
- Queue: 191 actual objects; count field reconciled.
- Manifest: 2,688 records; 2,677 PDF records; 2,676 downloaded; 1 pending.
- Tree crosswalk: 2,697 PDF paths including 20 samples; zero missing manifest paths and zero unmanifested non-sample paths at the pre-write audit.
- Priority notifications 121/2026, DGIT(Systems) 3/2026 and 137/2026 remain marked downloaded; pointer metadata matches.

## Highest-value unresolved coverage

1. Original Income-tax Act, 1961 and amendment history.
2. Original enacted central Finance Acts, especially 1995–2014; Finance Act 2011 metadata remains title-only.
3. Income-tax Rules 1962/2026, amendments and corrigenda.
4. Post-2017 GST/CBIC Acts, Rules, notifications, circulars and orders.
5. Treaty/protocol texts with effective dates; annual ITR forms, schemas and validation versions.
6. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
7. Official PDF resolution for eGazette candidates 277441, 277451 and 277454, plus direct official PDFs for queued Supreme Court orders.

## Current blockers

- eGazette: known runner certificate-verification failure; do not disable TLS.
- CBIC Tax Information Portal: prior HTTP 502/TLS issuer-chain failure; direct page timed out in web research.
- Legacy Income Tax host: HTTP 403 cooldown through 2026-10-28T12:23:39Z.
- India Code: previous timeout; no fresh runner probe.
- MEA treaty binaries: identity verification pending.
- GSTAT: E-Journal/API and case-level binaries unresolved.
- GitHub Actions: latest scheduled/manual jobs failed before visible steps; logs return HTTP 404 BlobNotFound. No downloader steps ran.

---

### Historical snapshot (previous coverage audit)

# Coverage Audit — Run 42 (2026-10-28T01:12:00Z)

Coverage remains **incomplete**. No new unrepresented official tax-law instrument was verified. Seven official Union Budget Bill components/explanatory memorandum parts were added, each explicitly labelled as a Bill component or explanatory material rather than enacted law:

- `indiabudget-finance-bill-2013-chapter-i-preliminary` — Finance Bill, 2013 — Chapter I (Preliminary), Bill No. 18 of 2013, as introduced in Lok Sabha (one-page official component)
- `indiabudget-finance-bill-2013-chapter-ii-income-tax-rates` — Finance Bill, 2013 — Chapter II (Rates of Income-tax), Bill No. 18 of 2013, as introduced (official component)
- `indiabudget-finance-bill-2013-memorandum-direct-taxes-part-1` — Memorandum Explaining the Provisions in the Finance Bill, 2013 — Part 1 (Direct Taxes)
- `indiabudget-finance-bill-2013-memorandum-indirect-taxes-part-2` — Memorandum Explaining the Provisions in the Finance Bill, 2013 — Part 2 (customs, excise and service-tax proposals)
- `indiabudget-finance-bill-2014-interim-as-introduced-bill-7-2014` — Finance Bill, 2014 (Interim Budget 2014-15) — Bill No. 7 of 2014, as introduced in Lok Sabha on 17 February 2014
- `indiabudget-finance-no-2-bill-2014-as-introduced-bill-35-2014` — Finance (No. 2) Bill, 2014 — Bill No. 35 of 2014, as introduced in Lok Sabha on 10 July 2014
- `indiabudget-finance-no-2-bill-2014-memorandum-direct-taxes-part-1` — Memorandum Explaining the Provisions in the Finance (No. 2) Bill, 2014 — Part 1 (Direct Taxes)

The official PDFs and first-page text were inspected through web research only. Strict-TLS runner binary, first-page identity, final URL, actual byte count, SHA-256 and LFS validation remain pending. The two Finance Bill 2013 PDFs are partial chapters, not a complete consolidated Bill.

Live manifest at `4652fcaac2474d126969fb4e7a9a1bba3872f8eb`, last updated 2026-10-28T00:25:55Z: 2685 records, 2674 PDF records, 2673 downloaded, 1 pending; 1799520799 declared PDF-path bytes, 1798698931 downloaded PDF-path bytes, 1804786599 total declared bytes.

The non-truncated pre-commit tree `3a93672ed4d4cff423d3f2004cf9f7e2fd5803f9` has 3905 entries and 2694 PDF paths including 20 synthetic sample PDFs. The pre-commit path crosswalk passed with zero missing manifest PDF paths and zero unmanifested non-sample PDF paths.

Highest-value gaps remain: original Income-tax Act 1961 and amendment history; enacted Finance Acts and Bills/memoranda by year (especially 1995–2014); Income-tax Rules 1962/2026 and corrigenda; post-2017 GST/CBIC instruments; treaty/protocol texts with effective dates; annual ITR forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments.

Operational blockers: eGazette runner TLS certificate failure; CBIC Tax Information Portal HTTP 502/TLS chain; Income Tax Department apex host HTTP 403 cooldown through 2026-10-28T12:23:39Z; India Code original Act timeout; GSTAT journal API unresolved; latest Actions Run #449 failed before steps. Zero PDFs is not evidence of complete coverage.

---
## Run 41 — live coverage audit (2026-10-28T00:12:55Z)

- Newly published, previously unrepresented official tax-law instruments verified: **0**.
- New-release candidates added: **0**; historical original-Act candidates added: **6**.
- Queue: **187**. Manifest: 2,685 records; 2,674 PDF records; 2,673 downloaded; 1 pending.
- Declared PDF-path bytes: 1,799,520,799; downloaded PDF-path bytes: 1,798,698,931; total declared bytes: 1,804,786,599.
- Media delta: **0 new PDFs, 0 new LFS bytes**. Stored collector summary is prior-run data at `2026-10-27T23:20:15Z`, not a fresh downloader execution.
- Six original central Finance Act candidates (2010, 2011, 2012, 2013, Finance Act 2014, Finance (No. 2) Act 2014) are queued with blank PDF URLs and `primary_source_verified=false`. They are inventory leads, not archived media. The Finance Act 2011 record remains title-only pending exact official metadata and binary.
- Pre-write full tree/manifest crosswalk passed: 0 missing manifest PDF paths; 0 unmanifested non-sample PDF paths.
- Official-source checks: Supreme Court Latest Orders remains at 27-Oct 19:36:46 IST; CBDT circular feed surfaced Circular 7/2026 (manifest matches: 1); Income Tax e-Filing latest-news returned HTTP 503; eGazette direct page inaccessible; CBIC Tax Information page timed out with prior runner HTTP 502/TLS issuer-chain failure.
- MFAT terms prohibit automated retrieval of the consolidated NZ–India FTA; a similarly named India–EU Annex 8A-3 was rejected as a mismatch.
- Actions #447 (scheduled) and #448 (manual) failed before visible steps; logs return HTTP 404 `BlobNotFound`. Slots 22:21 and 23:21 UTC were absent; next configured slot is 00:21 UTC. Cron remains `21 * * * *`; recurring monitoring remains enabled.

### Historical priorities

1. Resolve original Income-tax Act, 1961 and amendment history.
2. Obtain original enacted central Finance Acts for 2010–2014, and complete the 1995–2009 year sweep. Finance Act 2011 primary metadata is still unresolved.
3. Reconcile Income-tax Rules 1962/2026, amending notifications and corrigenda.
4. Continue post-2017 GST/CBIC Acts, Rules, notifications, circulars and orders.
5. Verify treaty/protocol texts and effective dates; annual ITR forms, schemas and validation versions.
6. Expand substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

Coverage remains **incomplete**.

---

## Run 40 — live coverage audit (2026-10-27T23:10:35Z)

- Newly published, previously unrepresented official tax-law instruments verified: **0**.
- Queue: **181** candidates. No new candidate was added; existing Gazette candidates 277441 and 277454 were enriched with explicitly secondary-only search leads.
- Manifest: 2685 records; 2674 PDF records; 2673 downloaded; 1 pending identity-verification PDF.
- Declared PDF-path bytes: 1799520799; downloaded PDF-path bytes: 1798698931; total declared bytes: 1804786599.
- Media delta: **0 new PDFs, 0 new LFS bytes**.
- Full manifest blob parsed from the live Git blob API. Live recursive tree `8918a9c1353bb6ec1dfe954a6b93f0ba4de3b869` is non-truncated with 3902 entries and 2694 PDF paths including 20 samples. Crosswalk passed: 0 missing manifest PDF paths; 0 unmanifested non-sample PDF paths.
- Current stored collector summary is 2026-10-27T22:21:29Z: 0 attempts, 0 new files, 0 bytes archived, 0 failures. It is not a fresh attempt by this orchestration.
- Actions #447 (scheduled) and #448 (manual) failed before visible steps; job logs return HTTP 404 `BlobNotFound`. The 22:21 UTC scheduled slot was not present in the latest run listing. The next configured slot is 23:21 UTC; workflow cron remains `21 * * * *`.
- Secondary-only leads: Gazette 277441 may correspond to Notification 03/2026-Central Tax / S.O. 5791(E), reportedly effective 1-Nov-2026; Gazette 277454 may contain implementing GST notifications. Neither has primary PDF identity verification. Do not change effective dates or legal classification from secondary text.

### Sources checked

- Supreme Court Latest Orders: https://www.sci.gov.in/latest-orders/ — latest visible upload 27-Oct-2026; no newer in-scope order verified.
- DGTR: https://www.dgtr.gov.in/en — Glycine/PVC entries already represented; no new 28-Oct in-scope publication visible.
- Income Tax latest news: https://www.incometax.gov.in/iec/foportal/latest-news — HTTP 503 in web research; Notification 137/2026 already represented.
- CBIC-GST: https://cbic-gst.gov.in/ — homepage visible in search; no new unrepresented instrument verified.
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/ — direct timeout in web research; prior runner HTTP 502/TLS issuer-chain failure.
- GST Council press releases: https://gstcouncil.gov.in/press-release — latest visible release 8-Oct-2026; recommendations nonbinding until implemented.
- eGazette: https://egazette.gov.in/ — catalogue listings visible; direct PDF resolution unresolved and known runner TLS verification failure.
- ITAT What's New: https://itat.gov.in/page/whatsnew — 28-Oct items are procedural lists; no new substantive judgment PDF verified.

### Historical gaps remain open

Original Income-tax Act 1961 and amendment history; Finance Acts/Bills/memoranda by year (especially 1995–2014); Income-tax Rules 1962/2026 and corrigenda; post-2017 GST/CBIC Acts and instruments; treaty/protocol texts and effective dates; annual ITR forms, schemas and validation versions; substantive SC/HC/ITAT/CESTAT/GSTAT judgments.

---

## Run 39 — live coverage audit (2026-10-27T22:06:25Z)

- Newly published, unrepresented legal instruments verified: **0**.
- Queue: 181 candidates. No new candidates added; existing pending Gazette and DGTR candidates remain.
- Manifest: 2,685 records; 2,674 PDF records; 2,673 downloaded; 1 pending. Declared PDF-path bytes 1,799,520,799; downloaded PDF-path bytes 1,798,698,931; total declared bytes 1,804,786,599.
- Media: 0 new PDFs, 0 new LFS bytes.
- Manifest full body unavailable in this connector response; counts/bytes carried forward from the full parse at 21:19:47Z and current commit diff shows no document-record changes.
- Recursive tree crosswalk was not rerun. Last full audit at 21:19:47Z, tree 8927591112971ff0ab82428634584a89e12e7ce4, is stale after main commit 26cb98e64e5a4e6b4ca22050432a3ab2e901b7a2 changed queue/manifest/eval files. Do not claim a fresh path audit.

### Discovery
The Income Tax Department’s 27-Oct “proposed” Rule 281A/Form 173A news card refers to already archived Notification 137/2026, G.S.R. 901(E), dated 19-Oct. The conflicting news wording was not treated as a new law. The CBIC Tax Information index surfaces Circulars 255/01/2026-GST and 256/02/2026-GST, Notification 02/2026-Central Tax, Notification 01/2026-Central Tax (Rate), and a 6-May corrigendum; all corresponding candidates are already queued. Supreme Court listings show no later in-scope order after the previous checkpoint. Gazette 277451/277454 and DGTR Glycine initiation remain pending.

### Pipeline state
The previous collector batch at 21:32:32Z recorded 42 attempts, 42 failures, 0 files and 0 bytes. Run 39 itself made no downloader attempts. The retry of Actions Run #446 attempt 2 failed before visible steps; job logs returned HTTP 404 BlobNotFound.

### Blockers and remaining coverage
- eGazette direct binaries unresolved; preserve TLS verification.
- CBIC Tax Information portal prior HTTP 502/TLS issuer-chain failure; direct page timed out in research.
- Income Tax Department source cooldown through 2026-10-28T12:23:39Z.
- India Code original Act PDF timeout; no runner probe this run.
- Mauritius/Singapore protocol first-page identity and GSTAT/ITAT judgment PDF routes unresolved.

Highest-value gaps remain the original Income-tax Act 1961 and amendment history; enacted Finance Acts/Bills/memoranda by year, especially 1995–2014; Income-tax Rules 1962/2026 and corrigenda; post-2017 GST/CBIC; treaty/protocol texts and effective dates; annual ITR forms/schemas/validation versions; substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

Coverage remains **incomplete**.

---

## Run 38 — live coverage audit (2026-10-27T21:19:47Z)

- Main at start `9b11bacedcb5aad95d197209add34d7ed405a937`; tree `8927591112971ff0ab82428634584a89e12e7ce4`, 3900 entries, non-truncated.
- PDF paths 2694 including 20 samples; manifest PDF records 2674; downloaded 2673; pending 1.
- Declared PDF-path bytes 1799520799; downloaded PDF-path bytes 1798698931; total declared bytes 1804786599.
- Missing manifest paths: 0; unmanifested non-sample PDF paths: 0.
- Queue 180 → 181; no media changes.

### Discovery
No new, previously unrepresented legal instrument verified. eGazette 277451 (CGST Rules/e-invoice) and 277454 (57th GST Council recommendations-related) remain existing candidates with unresolved PDFs. The 57th GST Council FAQ and 8-Oct press release are already archived. Latest visible Supreme Court tax-order upload predates this check.

### Historical candidate
Queued `dgtr-initiation-glycine-ad-oi-045-2026-2026-09-22`: DGTR initiation notification dated 22-Sep-2026, File No. 6/41/2026-DGTR, SETU AD/OI/045/2026. Official page and linked PDF text checked in web research; strict-TLS runner binary, %PDF-, final URL, byte count, SHA-256 and LFS pointer remain pending. Initiation only, not final findings or duty imposition; separate from the archived 27-Oct PUC/PCN clarification.

### Blockers and priorities
- Actions #446 and #443 failed before visible steps; logs HTTP 404 BlobNotFound; no downloader ran.
- eGazette direct binaries unresolved; TLS verification stays enabled.
- CBIC Tax Information portal prior HTTP 502/TLS issuer-chain failure.
- Income Tax Department HTTP 403 cooldown through 2026-10-28T12:23:39Z.
- India Code timeout cooldown expired, but no runner probe possible.
- Treaty identity checks, GSTAT case-level PDFs and ITAT direct retrieval unresolved.

Coverage remains incomplete: original Income-tax Act 1961/amendment history; Finance Acts/Bills/memoranda by year, especially 1995–2014; Income-tax Rules 1962/2026; post-2017 GST/CBIC; treaties/protocols; annual ITR forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions.

---

## Run 37 discovery update — 2026-10-27T20:07:57Z

Two official eGazette catalogue candidates were added to the live queue: Gazette 277451 (CGST Rules/e-invoice) and Gazette 277454 (a truncated title concerning 57th GST Council recommendations). The listings show publication date 27-Oct-2026. The exact first-appearance time relative to the prior checkpoint is unknown; these are newly discovered catalogue candidates, not claims that publication occurred after the previous run.

Neither PDF URL is resolved. Keep both pending identity; do not infer effective dates, legal status, or a direct `WriteReadData` URL from a Gazette ID. Gazette 277454 may be related to the already archived 8-Oct GST Council recommendations press release; compare the first page before deduplication. No new PDF or LFS bytes were added.

Live manifest parse: 2,685 records, 2,674 PDF records, 2,673 downloaded PDFs, 1 pending; declared PDF-path bytes 1,799,520,799 and downloaded PDF-path bytes 1,798,698,931. Queue is 180. A fresh recursive Git tree could not be read with the exposed connector, so the previous full path audit is historical only and not asserted as a fresh pass.

Known source blockers remain eGazette TLS certificate verification, CBIC Tax Information HTTP 502/issuer-chain failure, Income Tax Department 403 cooldown through 2026-10-28T12:23:39Z, India Code timeout cooldown through 2026-10-27T20:26:26Z, treaty first-page identity checks, and GSTAT case-level PDF resolution. Coverage remains incomplete.

---

## Run 36 coverage audit — 2026-10-27T19:19:35Z

### Live reconciliation
- Main at run start: 79fde0819425c6e7ed81309b17599eb87823fcff; root tree: 487e09bde9b412650741c3fc78b8ddc3fe735793; tree entries: 3,898, non-truncated.
- PDF paths including samples: 2,694; sample PDFs: 20; manifest PDF records: 2,674.
- Manifest: 2,685 records; 2,673 downloaded PDFs; 1 pending PDF.
- Declared PDF-path bytes: 1,799,520,799; downloaded PDF-path bytes: 1,798,698,931; total declared bytes: 1,804,786,599.
- Missing manifest PDF paths: 0; unmanifested non-sample PDF paths: 0. Queue: 178 candidates.

### New release sweep
No newly published, previously unrepresented official instrument was verified since the prior checkpoint. Notification 137/2026 was matched to its existing Gazette record through the official e-Filing PDF; no duplicate. The newest visible Supreme Court upload predates the checkpoint, and the tax-relevant Lakshmi Sugar Mills order is already queued with direct PDF unresolved. Gazette 277441 remains queued with exact binary, notification number and commencement clause unresolved.

### Pipeline
The official portal crawler URL-canonicalization syntax defect is patched in commit 79fde0819425c6e7ed81309b17599eb87823fcff. A regression test and pre-discovery compile gate are committed. Push-triggered Actions run #445 failed before visible steps, so tests did not execute; no CI pass is claimed.

### Historical gaps
- Enacted central Finance Acts 2010–2014 remain missing.
- Finance Bills 2010–2013: official IndiaBudget PDF endpoints inspected are 1/1/1/5-page fragments, not complete Bills; they were not queued as complete documents.
- Original Income-tax Act 1961/amendment history, Income-tax Rules 1962/2026, post-2017 GST/CBIC instruments, treaty/protocol texts and effective dates, annual ITR forms/schemas/validation versions, and substantive SC/HC/ITAT/CESTAT/GSTAT judgments remain incomplete.

### Latest stored collector and Actions
The stored collector summary at 18:26:43Z reports 3 attempts, 3 failures, 0 new files and 0 bytes: two Gazette first-page identity mismatches (277401 and 277417) and one India Code timeout for the original Income-tax Act 1961. Actions run #445 failed before visible steps with no logs available. Coverage remains incomplete; hourly cron remains configured.
---

## Run 35 coverage audit — 2026-10-27T18:12:28Z

### Live path audit
- Main SHA at run start: `c9e59a23104fa30ef05f5fa6d5e942fdabc3bb75`; actual root tree SHA: `1acbba51c5c89f8499015b90a37cc3e2d35a0d77`; recursive tree non-truncated with 3896 entries.
- PDF paths including samples: 2694; sample PDF paths: 20; non-sample PDF paths: 2674.
- Manifest PDF records: 2674; missing manifest paths: **0**; unmanifested non-sample PDF paths: **0**.
- Manifest: 2685 records, 2674 PDF records, 2673 downloaded PDF records, 1 pending.
- Declared PDF-path bytes: 1799520799; downloaded PDF-path bytes: 1798698931; total declared bytes: 1804786599.
- Queue: 178 candidates; blob SHA `ba8522faf3818ca0ff7661f9d82e0b1477fa1579`; manifest blob SHA `e5ff4a7926519cbf64399f020bfa5fc22aca28c0`; source-registry blob SHA at run start `a235b46f343577c8e3e7489e44b2ba42cfb7e0ed`.

### New-release sweep
No newly published, previously unrepresented official tax-law instrument was verified since the previous checkpoint. No new queue entry was added. The latest visible Supreme Court order upload timestamp (18:14:44 IST on 27-Oct) predates the previous checkpoint. The Income Tax Department's Notification 137/2026 news-card signal maps to an existing archived Gazette instrument dated 19-Oct. Gazette candidate 277441 remains queued with direct binary and commencement clause unresolved. CBIC/GST Council/DGTR/ITAT/treaty checks yielded no new verified instrument or substantive judgment PDF.

### Collector and Actions health
- This orchestration: 0 PDFs archived, 0 LFS bytes, 0 downloader attempts/failures; the runner did not execute.
- Latest stored manifest summary: `2026-10-27T17:41:34Z`; it is stale for this orchestration and reports no attempted entries.
- Latest scheduled [Actions run #443](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/40543540605) and manual [#444](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/40552020258) fail before visible steps, with HTTP 404 `BlobNotFound` log retrieval. The configured hourly cron remains `21 * * * *` UTC; the 17:21Z slot was absent from the observed listing; next expected slot is 18:21Z.
- The old generated `eval/results/integrity.json` says the Titanium Dioxide PDF path is unmanifested, but this current crosswalk finds it in the manifest as `pending_identity_verification`; there are no unmanifested non-sample PDF paths. Do not hand-edit generated output; regenerate once runner startup works.

### Historical gaps
**Incomplete.** Highest-value gaps remain the original Income-tax Act 1961 and amendment history; enacted Finance Acts/Bills/memoranda by year, particularly 1995–2014 (a targeted title scan found standalone enacted central Finance Acts 2010–2014 missing); Income-tax Rules 1962/2026 and corrigenda; post-2017 GST/CBIC Acts/Rules/circulars; treaty texts/effective dates; ITR forms/schemas/validation versions; and substantive SC/HC/ITAT/CESTAT/GSTAT decisions.

---

## Run 31 coverage audit — 2026-10-27T15:07:00Z

### Live path audit
- Run-start main SHA: `3cb0048b530e7f2135e3f47f621bbc99f8e79119`; recursive tree SHA: `f97d9cb6c345ef00caf11a33505b7c841d8d5c59`; tree non-truncated with 3892 entries.
- PDF paths including samples: 2694; sample PDF paths: 20; non-sample PDF paths: 2674.
- Manifest PDF records: 2674; missing manifest PDF paths: **0**; unmanifested non-sample PDF paths: **0**. The live path crosswalk passed.
- Live manifest: 2685 records, 2674 PDF records, 2673 downloaded PDF records, 1 pending PDF.
- Declared PDF-path bytes: 1799520799; downloaded PDF-path bytes: 1798698931; total declared bytes: 1804786599.
- Queue count after this checkpoint: 174. The current manifest summary is stale at 2026-10-27T13:17:39Z; it records the preceding collector batch, not this run.

### Release coverage
No newly published in-scope tax-law instrument after the previous checkpoint was independently verified. The Gazette 277441 CGST commencement listing remains queued with direct PDF, notification number and commencement clause unresolved. The latest visible Supreme Court order upload predates the previous checkpoint. Eight previously unrepresented Supreme Court tax/customs listings were added as historical catch-up only; each remains pending official binary retrieval and substantive classification.

### Newly queued catch-up items
- `sc-order-diary-41280-2026-2026-10-27` — Deputy Commissioner of State Tax v. Avanti Feeds Limited (Diary No. 41280/2026; official viewer only; PDF unresolved).
- `sc-order-diary-59475-2026-2026-10-27` — The Commissioner of Customs v. Neelam Joshi (Diary No. 59475/2026; official viewer only; PDF unresolved).
- `sc-order-diary-47774-2026-2026-10-26` — Commissioner of Customs v. Hitin Sachdeva (Diary No. 47774/2026; official viewer only; PDF unresolved).
- `sc-order-diary-41473-2026-2026-10-26` — Commissioner of Customs v. M/s Good Luck Syndicate (Diary No. 41473/2026; official viewer only; PDF unresolved).
- `sc-order-diary-61717-2026-2026-10-26` — M/s Seher v. Commissioner of Central Excise and CGST, Delhi East (Diary No. 61717/2026; official viewer only; PDF unresolved).
- `sc-order-diary-18717-2026-2026-10-27` — M/s SEIL Energy India Limited v. The Principal Commissioner of Central Tax (Diary No. 18717/2026; official viewer only; PDF unresolved).
- `sc-order-diary-58305-2026-2026-10-27` — M/s Space Technology and Education Pvt. Ltd. v. Principal Commissioner of Central Tax (Diary No. 58305/2026; official viewer only; PDF unresolved).
- `sc-order-diary-61476-2026-2026-10-26` — The Commercial Tax Officer v. P. Mohan (Diary No. 61476/2026; official viewer only; PDF unresolved).

### Historical coverage status
**Incomplete.** The subject/year catalogues have not been reconciled. Highest-value gaps remain the original Income-tax Act 1961 and amendment history; central Finance Acts/Bills/memoranda for 1995–2014; Income-tax Rules 1962/2026 and corrigenda; post-2017 GST/CBIC Acts/Rules/circulars; treaty texts/effective dates; annual ITR forms/schema/validation versions; and substantive SC/HC/ITAT/CESTAT/GSTAT judgments.

### Pipeline status
- No new PDF or LFS bytes in this orchestration.
- Latest manual and scheduled Actions runs fail before runner assignment; no downloader ran.
- eGazette TLS verification remains enabled; no bypass.
- Priority notification pointers 121/2026, DGIT(Systems) 3/2026 and Notification 137/2026 match the manifest; underlying payloads were not re-downloaded.

---

## Run 30 coverage audit — 2026-10-27T14:09:32Z

### New-release discovery
- **One newly surfaced in-scope Supreme Court order listing was added to the queue:** *Lakshmi Sugar Mills Co. Ltd. v. Commissioner of Income Tax, Delhi II*, C.A. No. 8932/2013, Diary No. 8221/2013. The official Latest Orders page reports order date 27-Oct-2026 and upload time 27-Oct-2026 18:51:52 IST. Listing: https://www.sci.gov.in/latest-orders/
- Official viewer: https://www.sci.gov.in/view-pdf/?diary_no=82212013&from=latest_judgements_order&order_date=2026-10-27&type=o . The viewer returned generic HTML/loading content, not an identifiable order PDF. The candidate remains queued with blank `pdf_url`; the holding, precise issue, and legal effect are unverified. Do not mark archived.
- The existing Gazette candidate `CG-DL-E-27102026-277441` remains pending with no direct binary URL or verified commencement date. Do not infer 1-Nov-2026 from secondary reporting.
- DGTR's Glycine PUC/PCN clarification (F. No. 6/41/2026-DGTR, 27-Oct-2026) was archived by the preceding collector batch, not by this orchestration. Its manifest record declares 415,937 bytes and SHA-256 `8e43cea05593e175ae6236b0adc53647bc6470d322dc1d06f68a1793e9928188`; its Git LFS pointer OID and size match.
- Official Income Tax portal search results surfaced no distinct unrepresented statutory instrument in this bounded check. The CBIC homepage is accessible through web research, but direct Tax Information portal retrieval remains unresolved after prior 502/TLS issuer-chain failures. GST Council's latest visible recommendations remain the 57th-meeting recommendations dated 8-Oct-2026 (nonbinding until implemented). ITAT's visible latest items are procedural cause lists/notices, not verified substantive judgments.
- The Supreme Court listing also shows other tax/revenue matters uploaded earlier on 27-Oct (including Avanti Feeds, Commissioner of Customs v. Neelam Joshi, and Commercial Tax Officer v. P. Mohan). These were not added in this run because they predate the previous checkpoint and their manifest status could not be directly searched through the connected file API; deduplicate against the manifest before enqueueing.

### Live archive snapshot
- Main at start of this run: `1ca4c956c9abc8a5fb82c99009219cef4efc0a1c`. Queue update commit: `8c74313de4b67923ef98260b785c8d9cbc113168`. Source-registry update commit: `846285e86e6bbf8421c886bd0879e152082282a6`.
- Queue: **166 candidates** after adding the Lakshmi Sugar Mills order candidate; current queue blob SHA `cf868f7ffece0b5d808fabedc2817c21a43ee0d3`.
- Manifest last readable through the latest commit diff: **2,684 records**, **2,673 PDF records**, **2,672 downloaded**, **1 pending**. Manifest blob SHA `1a08c806b513f8448ce0583c5856b03e5984f497`, last updated `2026-10-27T13:17:39Z`.
- Declared PDF-path bytes: **1,799,104,862**; downloaded PDF-path bytes: **1,798,282,994**; total declared bytes: **1,804,370,662**.
- Sole pending manifest PDF remains Gazette candidate 277401 (Titanium Dioxide), with 821,868 recorded bytes and `pending_identity_verification`. It is not counted as downloaded.
- The complete manifest is too large for the connected GitHub file-fetch tool to return its content, and this connector exposes no recursive tree-read action. Therefore a **fresh** tree/manifest crosswalk was not possible this run. The last recorded crosswalk (13:11 UTC, tree SHA `308b95215cf42c4e7aec50f9866f5e840fb7469a`) predates the Glycine PDF addition and must not be represented as a current audit. The committed integrity report also warned of a Titanium Dioxide file on disk with no manifest entry; this mismatch remains unresolved pending a fresh runner/tree audit.

### Collector and workflow are distinct
- Current orchestration: **0 downloader attempts, 0 failures, 0 PDFs archived, 0 LFS bytes added**.
- Latest stored collector summary (`2026-10-27T13:17:39Z`, prior batch): 6 attempts, 1 new PDF, 415,937 bytes downloaded/archived, 5 failures. The five failures were first-page identity mismatches for GST Council newsletters/press release/procedure-guidance candidates. It also recorded 43 source-cooldown skips and 83 item-retry-cooldown skips. This is not this orchestration's media delta.
- Latest observed Actions run remains #440 attempt 3: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/40490052056 . The prior job failed before visible steps; log retrieval returned HTTP 404 `BlobNotFound`. The connected GitHub interface does not provide a repository-wide run listing in this run, so a newer scheduled run could not be independently confirmed.
- The workflow YAML still declares hourly cron `21 * * * *` UTC. No schedule changes were made.

### Historical gaps and blockers
- Highest-value gaps: original Income-tax Act 1961 and amendment history; central Finance Acts/Bills/memoranda by year (especially 1995–2014); Income-tax Rules 1962/2026 and amending notifications/corrigenda; post-2017 GST/CBIC Acts, Rules, notifications and circulars; treaty texts and effective dates; annual ITR forms/schema/validation versions; substantive SC/HC/ITAT/CESTAT/GSTAT decisions.
- `egazette.gov.in`: catalogue/search index accessible through web research; direct binary resolution and known runner-side certificate-verification issue remain unresolved. Do not disable TLS verification.
- `taxinformation.cbic.gov.in`: prior HTTP 502 and runner TLS issuer-chain failure.
- `upload.indiacode.nic.in`: prior timeout retrieving the official Income-tax Act 1961 PDF.
- `www.mea.gov.in`: Mauritius Protocol 2024 and Singapore Third Protocol 2016 first-page identity unresolved.
- `gstat.gov.in`: E-Journal/API and individual judgment binaries unresolved.
- `www.incometaxindia.gov.in`: prior HTTP 403 cooldown in the stored registry; no fresh runner probe was performed here.

**Coverage remains incomplete.** New-release discovery remains first priority. A listing is not an archived document; require real PDF bytes, `%PDF-` signature, identity-matched first page, verified official source/final URL, actual byte count, SHA-256 and matching LFS pointer.
---

## Run 29 coverage audit — 2026-10-27T13:11:00Z

### New-release discovery
- **One new official DGTR procedural document identified and queued:** PUC/PCN methodology clarification for Glycine from China PR, File No. 6/41/2026-DGTR, SETU Case AD/OI/045/2026, dated 27-Oct-2026.
- Official listing: https://www.dgtr.gov.in/en/anti-dumping-cases/initiation-anti-dumping-investigation-concerning-imports-glycine-originating-or?blink=9376
- Official PDF: https://dgtr.gov.in/sites/default/files/2026-10/PUC%20PCN%20notificatiion%20Glycine%20ADD.pdf
- Official PDF text identifies the file number, date, product and country. The document retains the original PUC scope and adopts no PCN methodology. It is procedural, not a final finding or duty-imposition notification. It is queued, not archived.
- Gazette 277441 remains queued with the direct binary URL and commencement clause unresolved. The official catalogue listing alone does not prove the instrument number or effective date.
- Income Tax, CBIC, GST Council, Supreme Court and ITAT checks produced no additional newly published, previously unrepresented substantive tax-law PDF in this bounded sweep. ITAT's latest visible 27-Oct uploads are cause lists/procedural notices.

### Live archive and path reconciliation
- Main at the pre-documentation audit: `28712fbd5f78a5fc6dfc77a0bb035e452c244f2d`; tree object `308b95215cf42c4e7aec50f9866f5e840fb7469a`; recursive tree non-truncated.
- Tree: 3,889 entries; 2,693 PDF paths including 20 sample PDFs; 2,673 non-sample PDF paths. **0 manifest PDF paths missing from tree; 0 unmanifested non-sample PDF paths.**
- Queue: 165 → 166; new queue blob `73f2063c921bf90a76a8384b6d258927240f85c4`.
- Manifest: 2,684 records; 2,673 PDF records; 2,672 downloaded; 1 pending. Manifest blob `49df9ed348d113d0b34633f626406d9f921ce7ca`, updated `2026-10-27T12:23:58Z`.
- Declared PDF-path bytes: **1,799,104,862**; downloaded PDF-path bytes: **1,798,282,994**; total declared bytes: **1,804,370,662**.
- Pending media: Gazette candidate 277401 (Titanium Dioxide), 821,868 recorded bytes, still `pending_identity_verification`; not a verified archive.
- Newly archived prior collector item: DGTR PVC Suspension Resin preliminary findings, 457,595 bytes, SHA-256 `bd8c9839ad504a9191e50b95ac633e965a3f2df1cc75c4f7e017fbc3955e3580`. Its LFS pointer OID and size match the manifest. This run's own media delta is 0 PDFs / 0 LFS bytes.

### Collector / workflow health
- Stored collector summary at `2026-10-27T12:23:58Z`: 38 attempts, 1 new PDF, 457,595 bytes downloaded/archived, 37 failures; 42 source cooldown skips and 52 item retry cooldown skips. This is a prior collector batch, not a new Actions execution.
- Latest observed Actions run [#440 attempt 2](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/40490052056) failed before visible steps; zero downloader attempts/failures/LFS bytes, log retrieval HTTP 404 `BlobNotFound`, root cause unknown. Cron remains `21 * * * *` UTC; next expected slot 13:21 UTC.
- Source blockers remain: eGazette TLS/direct binary, CBIC Tax Information TLS/502, India Code Act 1961 timeout, MEA protocol identity, GSTAT individual judgment binaries, and DGTR attachment/date/identity conflicts. Do not weaken TLS or infer identity from titles.

**Coverage remains incomplete.** Continue new-release-first discovery and reconcile the subject/year catalogues before marking any family complete.

---

## Run 28 coverage audit — 2026-10-27T12:13:17Z

### New-release checks
- **New fully verified official publications:** 0. **New official listing candidates:** 1. **New PDFs / actual LFS bytes:** 0 / 0.
- The official Supreme Court Latest Orders page lists **Principal Commissioner of Central Tax and Ors. v. Jawaharlal Nehru Technological University Kakinada (JNTUK)**, Diary No. **56055/2026**, order date 26-Oct-2026, uploaded 27-Oct-2026 at 17:29:12 IST. The official viewer returns generic HTML/loading; candidate `sc-order-diary-56055-2026-principal-commissioner-central-tax-jntuk-uploaded-2026-10-27` is queued with `pdf_url` empty. The precise issue and holding remain unverified.
- Existing eGazette candidate **CG-DL-E-27102026-277441** remains queued, with direct PDF URL and commencement date unresolved. Do not infer its identity/effective date from secondary reporting.
- Income Tax Notification 137/2026 / Rule 281A / Form 173A is already represented and its pointer matches the manifest. CBIC, GST Council, ITAT, GSTAT and DGTR checks produced no additional fully verified new tax-law PDF in this bounded sweep.

### Live archive and path audit
- Main SHA at run start: `e93cfaf4224e3de6267f1f34622bf36fb27db1c0`; tree SHA: `b354447fe1df276e1256fa55408d0bfd1e228206` (fresh, non-truncated recursive tree).
- Tree: 3,887 entries; 2,692 PDF paths including 20 sample PDFs; **0 missing manifest PDF paths; 0 unmanifested non-sample PDF paths**.
- Queue: 165 → 166; new queue blob `602026b2cac4e0152c6d428ff7cabe28949c1405`.
- Manifest: 2,683 records; 2,672 PDF records; 2,671 downloaded; 1 pending.
- Declared PDF-path bytes: **1,798,647,267**; downloaded PDF-path bytes: **1,797,825,399**; total declared bytes: **1,803,913,067**.
- Manifest blob `ab5122fa6f2b393fcfb0f541e3dfc62aac9f2e99`, updated 2026-10-27T11:24:40Z. Stored collector summary is historical and stale relative to the current queue.
- The sole pending manifest PDF is Gazette candidate 277401 (Titanium Dioxide), 821,868 recorded bytes; first-page identity and legal classification remain unresolved.
- Notification 121/2026, DGIT(Systems) Notification 3/2026 and Notification 137/2026 LFS pointer OIDs/sizes match their manifest records; payloads were not re-downloaded.

### Actions and source blockers
- Scheduled Run #440 attempt 2 failed before visible steps; job 122155903391 has no steps and logs return HTTP 404 `BlobNotFound`. Downloader attempts/failures/LFS bytes attributable to the job: 0/0/0; root cause unknown. Hourly cron remains `21 * * * *` UTC; next slot 12:21 UTC.
- eGazette direct retrieval is blocked in research and has a known runner-side certificate-verification issue; do not weaken TLS. Tax Information portal direct retrieval/runner TLS remains unresolved. India Code Act 1961 PDF, MEA Mauritius/Singapore protocol identity, GSTAT individual judgment binaries, and DGTR attachment/date conflicts remain pending.

**Coverage remains incomplete.** Reconcile subject/year catalogues before marking any family complete.


## Run 27 coverage audit — 2026-10-27T11:19:20Z

### New-release checks

- **New fully verified official publications:** 0. **New queue candidates:** 1. **New PDFs / LFS bytes:** 0 / 0.
- The official eGazette homepage/search result exposes Gazette ID **CG-DL-E-27102026-277441**, issue date 26-Oct-2026, publish date 27-Oct-2026, with the subject “Seeks to bring in force amendment to CGST Act made by Finance Act 2026” (catalogue display size 0.75 MB). It was added to the queue as `egazette-cg-dl-e-27102026-277441-cgst-finance-act-2026-commencement-candidate`, with `pdf_url` and `effective_date` empty. The direct page open returned DisabledError in the research environment; no binary URL was inferred. Exact notification number, commencement date and legal effect remain pending first-page identity verification.
- The Gazette listing may relate to the secondary-reported Notification 03/2026-Central Tax S.O. 5791(E), but this is not confirmed. Keep the nine secondary GST leads unresolved until the exact official PDF and first page establish identity; do not use the reported 1-Nov-2026 date as verified legal metadata.
- Income Tax e-Filing search results surfaced a 27-Oct Rule 281A/Form 173A card, but the direct latest-news page did not reproduce that card. The official Income Tax India record identifies Notification 137/2026 / G.S.R. 901(E), dated 19-Oct-2026, for the same Rule 281A/Form 173A subject; the existing manifest/LFS pointer match remains and no duplicate was created.
- Supreme Court Latest Orders was checked through 27-Oct-2026 16:18 IST; current visible titles do not establish tax relevance. Existing Chhata Sugar, Garg Furnace, Premium Suiting, International Air Charter, P.H. Jewels, SLMG Beverages and Genpact candidates remain queued with direct PDFs unresolved. ITAT's 27-Oct items are procedural cause lists, not new substantive judgments.

### Live archive and path audit

- Main SHA at run start: `382a72814744a048c2026f592abcbf392da7ca82`; tree SHA: `9419c5e3ccc35244bbd2a9194b908c92997acd01` (fresh, non-truncated recursive tree).
- Queue before/after: 164 → 165; new queue blob `05cecb25b116bc82a42a920fb799aa9ea9bb668b`.
- Manifest: 2,683 records; 2,672 PDF records; 2,671 downloaded; 1 pending.
- Declared PDF-path bytes: **1,798,647,267**; downloaded PDF-path bytes: **1,797,825,399**; total declared bytes: **1,803,913,067**.
- Pre-write path crosswalk: 3,886 entries, 2,692 PDF paths including 20 sample PDFs; **0 missing manifest paths; 0 unmanifested non-sample PDF paths**. A post-commit crosswalk is verified separately before this run closes.
- Pending PDF remains Gazette candidate 277401 (Titanium Dioxide), 821,868 recorded bytes; first-page identity/legal classification unresolved.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 pointers still match manifest; payloads were not re-downloaded.

### Actions and source blockers

- Scheduled Run #440 attempt 2 failed before visible steps; job 122155903391 has no steps and log retrieval returns HTTP 404 `BlobNotFound`. Downloader attempts/failures/LFS bytes: 0/0/0; exact startup cause unknown. Hourly cron remains `21 * * * *` UTC.
- eGazette runner-side certificate verification issue persists; `taxinformation.cbic.gov.in` has prior TLS issuer-chain failure/HTTP 502; `www.incometaxindia.gov.in` 403 cooldown through 11:36:57 UTC; India Code Act 1961 PDF, MEA Mauritius/Singapore protocol identity checks, GSTAT E-Journal route and DGTR listing/attachment conflicts remain unresolved.

**Coverage remains incomplete.** Reconcile subject/year catalogues before marking any family complete.


## Run 32 coverage audit — 2026-10-27T16:08:42Z

- Run-start main SHA: `12cf0c1939aa2ce0c1ef12af3fa2b8d28c3ff07e`; tree SHA: `3814da9211dea1708141c92ff9cf7bc302553215`; recursive tree entries: 3893, non-truncated.
- PDF paths including samples: 2694; samples: 20.
- Full manifest/tree crosswalk passed: 0 missing manifest PDF paths; 0 unmanifested non-sample PDF paths.
- Manifest: 2685 records, 2674 PDF records, 2673 downloaded, 1 pending.
- Declared PDF-path bytes: 1799520799; downloaded PDF-path bytes: 1798698931; total declared bytes: 1804786599.
- Queue increased from 174 to 176 with two historical CBDT explanatory circular candidates; neither has been downloaded or archived.
- Official Income Tax Department indexed text identifies Circular 05/2010 (Finance (No. 2) Act, 2009; 03-Jun-2010) and Circular 01/2011 (Finance Act, 2010; 06-Apr-2011). Both direct official PDF URLs are queued for strict-TLS runner binary validation.
- No newly published in-scope tax-law publication was independently verified after Run 31. Gazette 277441 remains queued; direct binary/commencement clause unresolved. Actions run #440/#442 failed before runner assignment.
- **Coverage remains incomplete.** Subject/year reconciliation gaps remain: Income-tax Act 1961 original and amendment history; central Finance Acts/Bills/memoranda 1995–2014; Income-tax Rules 1962/2026 and corrigenda; post-2017 GST/CBIC corpus; treaty versions/effective dates; annual forms/schema/validation versions; substantive court/tribunal judgments.


## Run 33 checkpoint — 27 October 2026, 22:44 IST

No newly published, unrepresented tax-law instrument was independently verified after the previous checkpoint. The Income Tax Department's 27-Oct news card refers to the existing Notification 137/2026 / G.S.R. 901(E), Gazette 277288, published and effective 19-Oct; no duplicate was queued. Its “proposed” wording is inconsistent with the Gazette text, so legal status is anchored to the Gazette instrument.

Two historical explanatory circulars are now queued for later strict-TLS runner validation: CBDT Circular 03/2014 (Finance Act 2013; official 56-page PDF first page parsed in web research) and Circular 3/2017 (Finance Act 2016; official page and PDF link confirmed, PDF fetch restricted in research). The Income Tax Department host cooldown runs until 2026-10-28 12:23:39 UTC; no runner retry occurred.

Current live manifest remains 2,685 records, 2,674 PDF records, 2,673 downloaded and 1 pending; declared PDF-path bytes 1,799,520,799, downloaded PDF-path bytes 1,798,698,931, total declared bytes 1,804,786,599. Queue increased from 176 to 178. No PDF or LFS bytes were added in this orchestration because scheduled Actions run #443 failed before visible steps. Coverage remains incomplete; see [Run 33 report](reports/2026/10/27/1712Z-run33.md).


## Run 46 coverage checkpoint — 2026-10-28T05:08:27Z

- New, previously unrepresented official tax-law instruments verified: **0**; new-release candidates queued: **0**. The official-source sweep found no new instrument that could be verified as distinct from the current queue/manifest. DGTR Penicillin G initiation (published 2026-09-28) is already queued.
- Historical inventory: one Finance Bill 2010 direct-tax component source lead (Chapters I–II, as introduced) was added. The applicable 2010–11 Budget archive terms page was inaccessible; `pdf_url` is intentionally blank and collection permission remains pending. This is neither a complete Bill nor the enacted Finance Act.
- Live manifest at run start: 2,690 records; 2,679 PDF-path records; 2,678 downloaded PDF paths; 1 pending identity-verification PDF. Declared PDF-path bytes 1,800,402,241; downloaded PDF-path bytes 1,799,580,373; total declared bytes 1,805,668,041.
- Live recursive tree at run start: 3,916 entries, 2,699 PDF paths including 20 sample PDFs. Crosswalk: 0 missing manifest PDF paths, 0 unmanifested non-sample PDF paths. This is path consistency only, not a fresh payload-integrity audit.
- Actions run #454 failed before visible steps (job 122633994766 had zero steps; log retrieval 404 BlobNotFound). No downloader ran; no new PDFs or LFS bytes were added by this orchestration.
- Source blockers remain: eGazette certificate verification; CBIC Tax Information HTTP 502/TLS issuer-chain; Income Tax India HTTP 403 cooldown to 2026-10-28T12:23:39Z; India Code original Act timeout; MEA protocol identity checks; GSTAT API/PDF routes.
- Coverage remains incomplete. Continue the original Income-tax Act 1961 and amendment history, enacted Finance Acts 1995–2014, Income-tax Rules 1962/2026, post-2017 GST/CBIC corpus, treaties/protocols, annual forms/schema/validation versions, and substantive court/tribunal judgments.


## Run 47 coverage checkpoint — 2026-10-28T06:10:01Z

- **New instruments after previous checkpoint:** 0 verified. Two unrepresented Supreme Court tax/customs listings surfaced, but upload timestamps (28-Oct 10:34:11 and 10:33:58 IST) predate 05:08:27Z; catch-up candidates, not new since the last check.
- **Catch-up candidates:** `sc-order-diary-9487-2023-2026-10-27` (Baroda Rayon Corporation Ltd. v Commissioner of Customs, Ahmedabad; SLP(C) 7005/2023; Diary 9487/2023) and `sc-order-diary-42860-2023-2026-10-27` (Navratan Gautam Singh Jain v Income Tax Office; SLP(C) 25308/2023; Diary 42860/2023). Official view-pdf pages are HTML viewers, not verified PDF binaries; both `pdf_url` values remain blank and substantive classification is pending. Existing Lakshmi Sugar Mills candidate enriched with its exact viewer URL.
- **Media:** 0 new PDFs; 0 new LFS bytes; 0 downloader attempts/failures.
- **Manifest:** 2,690 records; 2,679 PDF paths; 2,678 downloaded; 1 pending. Declared PDF bytes 1,800,402,241; downloaded PDF bytes 1,799,580,373; total declared bytes 1,805,668,041.
- **Pre-checkpoint tree audit:** 3,917 entries; 2,699 PDF paths including 20 samples; 2,679 manifest PDF paths; 0 missing and 0 unmanifested non-sample paths. Path consistency only, not full payload integrity.
- **Actions:** Run #454 attempt 2 failed before visible steps (job 122662006282 had 0 steps; log retrieval HTTP 404 BlobNotFound). No runner probe or downloader execution.
- **Blockers:** eGazette TLS; CBIC Tax Information HTTP 502/TLS issuer-chain; Income Tax India HTTP 403 cooldown until 2026-10-28T12:23:39Z; India Code timeout; MEA identity checks; GSTAT API/PDF; direct SCI order PDF.
- **Coverage remains incomplete.** Continue original Income-tax Act 1961/amendment history, enacted Finance Acts 1995–2014, Income-tax Rules 1962/2026, post-2017 GST/CBIC, treaty/protocol effective dates, ITR forms/schemas/validation versions, and substantive court/tribunal judgments.


## Run 56 incremental audit — 2026-10-28T13:15:32Z

- Live main at start: `8c2d58b14d10fa06fdea04cc96b331ace2b54fd1`; root tree: `7a55f57515bcfd68bada791694655b235bd57970`.
- Recursive tree: 3927 non-truncated entries; 0 PDF paths including samples; 2680 non-sample archive PDF paths.
- Current manifest blob `1834c1ea341611871a0439ec798c1fa59bc964bb`, updated 2026-10-28T13:09:03Z: 2691 records, 2680 PDF records, 2679 downloaded PDF records, 1 pending PDF; declared PDF-path bytes 1801211178, downloaded PDF-path bytes 1800389310, all-record declared bytes 1806476978.
- Live prewrite tree/manifest crosswalk passed: zero missing manifest paths and zero unmanifested non-sample PDF paths.
- Queue count discrepancy found and repaired: 204 unique document objects with `queue_count=202` before reconciliation; one historical Supreme Court tax judgment candidate added, yielding 205 unique objects and `queue_count=205`.
- New-release discovery found zero confirmed post-checkpoint tax-law instruments. eGazette's newer visible same-day IDs 277465/277472/277473/277475 are displayed as transport/rail/defence items. The Supreme Court judgments page surfaced Chetan Sabharwal v ACIT (C.A. 13953/2026; Diary 29245/2019), uploaded 15:25:54 IST before the previous checkpoint; added as historical catch-up. Official viewer is HTML/loading content; direct PDF unresolved.
- ECCS Advisory 13's official index cross-link is visible; its existing manifest record remains downloaded at 808,937 bytes. No payload re-download.
- Background collector's last summary (2026-10-28T13:09:03Z): 34 attempts, 34 failures, 0 new files, 0 bytes; 29 identity-validation failures, 3 HTTP 404, 1 TLS/connection timeout, 1 HTTP 403.
- GitHub Actions Run #458 failed before visible steps; zero steps and log HTTP 404 BlobNotFound. No runner-side source probes. Hourly workflow cron remains configured; schedule slots 09:21–12:21 UTC were absent from observed run listing; next expected slot 13:21 UTC.
- Notification 137/2026 effective date is verified as 2026-10-19 from the official PDF, but the live manifest field remains blank; repair pending.
- Coverage remains incomplete.


## Run 86 incremental coverage audit — 30 October 2026, 14:37 IST

- New official publications verified since the 08:39:57Z manifest checkpoint: 0. No new PDFs or LFS bytes were added.
- One missing historical instrument was identified and queued: Gazette S.O. 6153(E), 31-Dec-2025, appointing 1-Feb-2026 as commencement of the Health Security se National Security Cess Act, 2025 (Act 35 of 2025). Exact official PDF URL: https://egazette.gov.in/WriteReadData/2025/268972.pdf. The Act itself is already manifested. This separate commencement notification is not archived; strict-TLS binary retrieval and first-page validation remain pending.
- Live manifest: 2,696 records; 2,695 downloaded; 1 pending; 2,685 PDF records; 2,684 downloaded PDF records; declared PDF-path bytes 1,805,566,816; downloaded PDF-path bytes 1,804,744,948; total declared bytes 1,810,832,616.
- Queue increased from 227 to 228 unique candidates. No existing candidate was removed or duplicated.
- Recursive tree: 3,981 entries, not truncated; 2,705 PDF paths including 20 fixtures; zero missing manifest paths; zero unmanifested non-sample PDF paths. This is a path audit, not proof that all LFS payloads were re-downloaded.
- Structured media evidence recalculated from the live manifest: 27 complete media_verification objects; 1,519 TLS-verified records; 446 explicitly unverified eGazette fallback records; 731 records with no TLS-verification field; 1,501 non-empty first_page_identity text fields and 184 first_page_identity_verified=true flags; 1,241 records with both an identity marker and explicit verified TLS. These categories overlap. Do not infer that the remaining records are valid solely from downloaded status.
- Four priority LFS pointer files (Notification 121/2026, DGIT(Systems) Notification 3/2026, Notification 137/2026, and Gazette candidate 277478) match manifest OIDs and sizes. Candidate 277478 still lacks structured media_verification; the pointer match is not a complete independent media audit.
- Source catalogue remains incomplete: Income-tax Act 1961 original/amendment history; Income-tax Act 2025 and Finance Act 2025 strict-TLS provenance; Rules 1962/2026; Finance Acts/Bills by year; post-2017 GST Acts/Rules/CBIC issuances; treaties/protocols; annual forms/schema/validation; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and the previously reported 278 archived-but-unindexed records.
- Actions Run #523 attempt 2 failed before visible steps (job 123981191702; logs HTTP 404 BlobNotFound). No runner-side downloader or source probes occurred. Keep the hourly workflow and separate automation enabled; coverage is not complete.


## Run 87 live evidence and source checkpoint — 30 October 2026

- Live main at start: `a40399167161a578f824c567b6311ae7921f056a`; queue 228 candidates; manifest 2,696 records (2,695 downloaded, one pending).
- PDF-path totals: 2,685 manifest PDF records / 2,684 downloaded; declared PDF-path bytes 1,805,566,816; downloaded PDF-path bytes 1,804,744,948; total declared bytes 1,810,832,616.
- Full tree: 3,983 entries, not truncated; 2,705 PDF paths, of which 20 are `samples/`; zero manifest PDF paths missing from the tree and zero unmanifested non-sample PDF paths.
- Structured media evidence: 27 complete `media_verification` objects; 1,519 TLS-verified records; 446 explicitly unverified eGazette fallback records; 731 records with no TLS-verification field. Exact first-page fields: 1,501 non-empty `first_page_identity` values; 184 `first_page_identity_verified=true`; 1,241 records have identity text and TLS marked verified. These dimensions overlap and are not interchangeable.
- Correction: the earlier 1,694 “first-page identity markers” count is not reproduced by the exact live field definition. Use 1,501 non-empty identity text fields and 184 true verification flags; do not treat a text field as a verified identity flag.
- Four priority LFS pointers (Notification 121/2026, DGIT(Systems) Notification 3/2026, Notification 137/2026 and candidate 277478) match their manifest OIDs/sizes. This does not re-download their binaries.
- New official publications / new verified PDFs / new LFS bytes: 0 / 0 / 0. Historical S.O. 6153(E) attempt at 09:18:46Z failed first-page identity groups; remain pending and do not weaken identity rules.
- Actions #525 attempt 2 failed before visible steps; no runner-side source probes. Coverage remains incomplete.


## Supplemental live audit — 2026-10-31T11:08:28Z

- Main at audit start: 99957a79fd5895559ed7f2caafe5ddacd7d3ecd6; root tree: 647573bec8b9fa82310c696d51d94bd275d72b6a (4,007 entries; not truncated).
- Manifest blob: ca2a2769feac1c9f577f0da2e6b379c3cdea41c9 (5,099,726 bytes), updated 2026-10-31T10:40:56Z.
- Manifest: 2700 records; 2699 downloaded; 1 pending; 2689 PDF records; 2688 downloaded PDFs.
- Declared PDF-path bytes: 1806789270; downloaded PDF-path bytes: 1805967402; total declared bytes: 1812055070.
- Tree: 4007 entries, 2709 PDF paths, 0 missing manifest paths, 20 sample/fixture extras, 0 unmanifested non-sample PDFs.
- Queue: 273 unique candidates; no queue changes this run.
- New official tax-law instruments verified: 0. One new official weekly Gazette catalogue signal (277551) was added to source-registry scope review only; contents remain uninspected.
- Notification 137/2026 PDF was visually rechecked from the official Income Tax Department endpoint. Page 1 confirms 19-Oct-2026 and commencement on Gazette publication. Manifest effective_date is still blank; the live scripts/reconcile_archive_metadata.py contains the evidence-backed 2026-10-19 repair and awaits runner execution.
- Priority LFS pointer checks: Notification 121/2026 (421,278 bytes), DGIT(Systems) Notification 3/2026 (929,515 bytes), and Notification 137/2026 (2,070,763 bytes) all match manifest SHA-256 and size. Payloads were not re-downloaded.
- New verified PDFs / actual LFS payload bytes: 0 / 0. Latest stored collector summary at 2026-10-31T10:40:56Z reports 0 attempts, 0 failures, 56 source cooldown skips, 9 manual cooldown skips, 27 permission skips and 112 per-item retry skips.
- GitHub Actions scheduled run #561 and manual run #562 both failed before visible steps; each has 0 visible steps and log retrieval returned HTTP 404 BlobNotFound. No runner-side source probes or downloader execution occurred.
- Historical coverage remains incomplete: latest integrity report records 2,485 tracked LFS objects, 80 hash-checked files, full_hash=false, and 278 archived-but-unindexed documents. No subject/year family is complete.

The new weekly Gazette signal is scope-review metadata, not an archived tax-law document. The Notification 137 effective-date correction is evidenced but not yet reflected in the manifest. No PDF media status was changed.

## Additional eGazette catalogue signal — 2026-10-31

- Official eGazette homepage search result lists Gazette CG-DL-E-31102026-277567, Ministry of Textiles, partial modification of the Production Linked Incentive Scheme for Textiles, published 31-Oct-2026.
- Added to source-registry scope review only. The PDF/operative text is uninspected; no tax-law classification, queue entry, PDF archive or effective date is asserted.
- Existing weekly Gazette 277551 remains a separate uninspected scope-review item. eGazette direct retrieval remains under strict-TLS cooldown through 2026-11-01T03:35:00Z.


## Live audit checkpoint — 2026-10-31T15:09:15Z

- Main at start: `b79605f266b80cf9cf42fbcee5a3297611ea8235`; root tree: `a04f87e2f221bb58cfd88e5caa385d36d42790a7`.
- Fresh recursive tree: 4,011 entries, 2,709 PDF paths, not truncated.
- Manifest blob: `a1e164704183a7d2edf8507891dc4d7292c1eeec`, 5,114,388 bytes. The connector could not return the 5.1 MB body, including line-range reads. Last fully parsed counts remain 2,700 records / 2,699 downloaded / 1 pending; 2,689 PDF records / 2,688 downloaded; 1,806,789,270 declared PDF-path bytes; 1,805,967,402 downloaded PDF-path bytes; 1,812,055,070 total declared bytes. The current manifest commit diff changes attempt/cooldown telemetry only; document-record counts are carried forward, not freshly parsed.
- Queue: `a64d9a814dba7a6c7b4a073400c3b234214fe14e`, 273 unique candidates.
- New unrepresented official instruments / verified PDFs / actual new LFS bytes: **0 / 0 / 0**.
- Latest stored collector summary at 14:49:42Z: 29 attempts, 29 failures, 0 files, 0 bytes. DGTR 15 (identity/text failures), CBIC 4 (HTTP 404), CBDT 1 (HTTP 403), GST Council 9 (identity mismatch).
- The official CBIC homepage lists Draft Warehousing Operations Regulations, 2026. Added as a source-registry scope-review lead only; no official direct PDF or publication date resolved. It is a draft, not enacted law; secondary reports of the 21-Sep letter date remain separately labelled.
- Latest scheduled Actions #561 and manual #569 failed before visible steps; runner ID 0 and no source probes. Workflow YAML still contains hourly cron.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 pointer files were fetched; OIDs/sizes match the last fully parsed manifest records. Payloads were not re-downloaded.
- Historical coverage remains incomplete: 278 archived-but-unindexed records, 80 hash-checked files, `full_hash=false`; original Act 1961, Act 2025/Rules, Finance Acts, GST instruments, treaties and substantive judicial corpus remain open.

The last complete tree/manifest path crosswalk remains the 09:14Z audit; this run fetched the current tree but did not re-certify the crosswalk because the manifest body was unavailable.

## Live audit checkpoint — 2026-10-31T20:06:58Z

- Main at start: 77ab2a0125fb84f386968931b23108c20f6b76f0; root tree: dfb3e23d3cac6bf8288ab68f9811e23422ead24b.
- Fresh recursive tree: 4015 entries, 2709 PDF paths, not truncated.
- Manifest fully parsed: 2700 records, 2699 downloaded, 1 pending; 2689 PDF records, 2688 downloaded.
- Declared PDF-path bytes: 1806789270; downloaded PDF-path bytes: 1805967402; total declared bytes: 1812055070.
- Tree/manifest crosswalk: 0 missing manifest paths, 20 sample/fixture extras, 0 unmanifested non-sample PDFs.
- Queue: 274 unique candidates. No new official tax-law candidate or historical candidate was added in this sweep.
- New verified PDFs / actual LFS bytes: 0 / 0.
- Latest stored collector summary at 2026-10-31T19:25:15Z: 1 attempt, 1 failure, 0 files, 0 bytes. The sole attempt against CBIC Instruction 02/2026-GST returned a non-PDF response.
- Scheduled Actions #578 failed before visible steps; logs returned HTTP 404 BlobNotFound; no runner-side probes.
- Notification 121/2026, DGIT(Systems) Notification 3/2026 and Notification 137/2026 pointer OIDs/sizes match current manifest records; payloads not re-downloaded.
- Historical coverage remains incomplete: 278 archived-but-unindexed records, 80 hash-checked files, full_hash=false.
- The CBIC-GST maintenance notice for 1-Nov 18:00–23:00 IST is operational, not a legal publication, and was excluded from the queue.

The official Income-tax Act 1961 India Code catalogue metadata was reconfirmed; its existing candidate remains pending version-cutoff/reuse-term review and no PDF was downloaded.

### Follow-up official-source triage — 2026-11-01T23:17:51Z

- Official eGazette search result confirms existing queued Gazette 277540 (Ministry of Finance, “Amendment of the Income tax Rules, 2026”), published 30-Oct-2026. Secondary transcriptions identify Notification 139/2026, G.S.R. 961(E), Rule 189A and Form 112A; the exact official PDF URL is already in the queue, but direct web open is inaccessible and no binary/first-page verification was completed.
- Secondary sources report Notification 138/2026, S.O. 5855(E), dated 28-Oct-2026 concerning IRRI payments under section 400(1) of the Income-tax Act, 2025. No exact official listing/PDF was located; added to source-registry scope review only, not the PDF queue.
- Queue remains 278 unique candidates. New verified PDFs and actual LFS bytes remain 0 / 0. No third-party media was archived.



## Live coverage reconciliation — 1 November 2026, 04:11 UTC

- Main SHA at snapshot start: `82f9fcfcb483197826fc84cd01190a17acab7a8b`; root tree SHA: `bc7dd7918555795d5239d621833c1bf69af2ece4`.
- Recursive tree: 4,020 entries, 2,709 PDF paths, not truncated. The manifest/tree path crosswalk has 0 missing manifest PDF paths, 20 sample/fixture extras and 0 unmanifested non-sample PDFs.
- Manifest: 2,700 records; 2,699 downloaded; 1 pending; 2,689 PDF records; 2,688 downloaded PDFs. Declared PDF-path bytes 1,806,789,270; downloaded PDF-path bytes 1,805,967,402; total declared bytes 1,812,055,070.
- Queue: 281 unique candidates. The source registry's prior 282 count was stale and has been corrected. Queue SHA: `9f1fd28067ff51984ebf4a4b132f115b477ee8ab`; manifest SHA: `5368a8e4a389e7cb2dd553e8bf5723d95b894813`.
- Gazette 277478 is already downloaded in the manifest (393,005 bytes; SHA-256 `9d49656929fb871622d797b865620afe98b3ba2506bada2c54bcb6546a0db9c6`); the LFS pointer OID/size match. Do not requeue it. The title remains generic pending first-page metadata normalization from the archived payload.
- Run #593 verified 27 existing priority LFS PDFs with 0 failures and 1 pending recheck (Gazette 277401). New PDFs and new LFS bytes: 0 / 0.
- Historical coverage remains incomplete: 278 archived-but-unindexed records, 2,485 tracked LFS objects, 80 hash-checked files, `full_hash=false`. The portal historical catalogue expansion guard deferred new historical discovery because the queue backlog (281) exceeds its 200-item threshold. This is a temporary operational pause, not completion.
- Highest-value gaps remain original/as-enacted Income-tax Act 1961 and amendment history; year-wise Finance Acts/Bills/memoranda; Income-tax Rules 1962/2026 and amendments; post-2017 GST Acts/Rules/CBIC instruments; treaties/protocols; annual forms/schemas/validation rules; and substantive SC/HC/ITAT/CESTAT/GSTAT decisions.


## Live coverage checkpoint — 1 November 2026, 05:11 UTC

- Live manifest: 2,700 records; 2,699 downloaded; 1 pending; 2,689 PDF records; 2,688 downloaded PDFs; declared total bytes 1,812,055,070. Declared PDF-path bytes 1,806,789,270, of which 1,805,967,402 are on records marked downloaded.
- Live queue after this run: 283 unique candidates. Two historical candidates cover the original 12-Feb-2025 and remand 03-Aug-2026 DGTR final findings in the Titanium Dioxide anti-dumping investigation (Case AD (OI)-03/2024). Both remain permission-blocked under DGTR policy requiring prior email permission for reproduction; no PDF binary or LFS media was added.
- The original 2025 findings and Customs Notification 12/2025-Customs (ADD) were quashed by the Calcutta High Court on 22-Sep-2025 in WPO 148/2025, according to the official 2026 DGTR remand findings. The 03-Aug-2026 DGTR findings recommend a separate Central Government notification; they do not themselves impose duty. The court's case-specific PDF remains unresolved.
- CBIC HSNS Cess Notifications 01/2026, 02/2026 and 03/2026 are already downloaded and their LFS pointer OIDs/sizes match the manifest. Notification 121/2026, Notification 3/2026 and Notification 137/2026 remain downloaded and were not requeued.
- Run #594 checked 30 official HTML pages with zero index failures, made zero PDF attempts, and verified 27 existing priority LFS media objects with zero failures and one pending Gazette 277401 recheck. New PDFs and new LFS bytes: 0 / 0.
- Current recursive path crosswalk before this queue/documentation commit: 4,021 entries; 2,709 PDF paths; no missing manifest paths; 20 sample/fixture extras; no unmanifested non-sample PDFs. Full underlying LFS hash verification remains incomplete: 2,485 tracked objects, 80 checked, full_hash=false.
- Source blockers: taxinformation.cbic.gov.in strict-TLS certificate failure (cooldown to 2-Nov 01:17:20 UTC); www.incometaxindia.gov.in HTTP 403 (cooldown to 1-Nov 14:49 UTC); eGazette listing is reachable but individual PDF retries remain on cooldown. No TLS bypass.
- Highest-value gaps remain original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts/Rules/CBIC instruments; treaties/protocols; annual forms/schemas/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT judgments; and the 278 archived-but-unindexed records.
- Coverage remains incomplete; no subject/year catalogue is declared complete.


## 2026-11-01 — Source-rights audit

- Fresh pre-write tree: 4024 entries, not truncated; 2,709 PDF paths; 2,689 manifest PDF paths; 0 missing; 20 sample/fixture extras; 0 unmanifested non-sample PDFs.
- Manifest: 2700 records; 2,699 downloaded; 1 pending; declared PDF-path bytes 1,806,789,270; downloaded PDF-path bytes 1,805,967,402; total declared bytes 1,812,055,070. Queue: 283.
- DGTR 85 existing records and 62 queued candidates: prior email permission required unless an exact Official Gazette exception is verified.
- GST Council 636 existing records and 9 queued: prior email permission required; third-party material also requires rights-holder review.
- ECCS courier 28 existing records and 10 queued: prior email permission required.
- SETU 5 queued; separate reproduction terms not located.
- Income Tax e-Filing 143 existing records: public reproduction licence applies only to identified Department/CBDT material; third-party content is excluded.
- The separate Income Tax India host 523 existing records and CBIC-GST 673 existing records remain under source-terms/Gazette-exception review.
- Section 52 of the Copyright Act distinguishes Official Gazette matter except Acts, Acts accompanied by commentary/original matter, and judgments/orders unless prohibited. Existing media status and hashes are not changed by rights flags.


## Live recursive-tree coverage audit — 2026-11-01 08:46 UTC

- Main commit: `01f9c2cf9dda4512f507db386f610541c9457ab8`; tree: `71c50c60a36015c3d47086debeed34be0cbf381d`; 4,026 entries; not truncated.
- PDF paths in Git tree: 2,709. Manifest PDF paths: 2,689. Missing manifest PDF paths: 0. Extra PDF paths: 20, all sample/fixture files. Unmanifested non-sample PDFs: 0.
- Manifest: 2,700 records; 2,699 downloaded; 1 pending; 2,689 PDF records; declared PDF-path bytes 1,806,789,270; downloaded PDF-path bytes 1,805,967,402; total declared bytes 1,812,055,070. Eleven non-PDF records are JSON e-filing schemas. Two legacy Colab document IDs each have two identical-content path aliases; record count is not unique-document count.
- Queue: 283 candidates, of which the current backfill audit classifies 202 as historical workstream candidates. The eligibility-aware guard was proven by run #599: 0 currently downloadable backlog items out of 283, so bounded historical catalogue expansion continued.
- Historical inventory additions this audit: four CESTAT final-order metadata leads and one GSTAT E-Journal source catalogue. All are metadata-only; no direct PDF binary was verified or queued.
- Full historical coverage remains incomplete: 278 archived-but-unindexed records; 2,485 tracked LFS objects; only 80 hash-checked; `full_hash=false`. No subject/year catalogue is marked complete.


---

## Live audit update — 1 November 2026, 15:06 UTC

The current recursive main-tree/manifest crosswalk was re-run: 4,033 tree entries, 2,711 PDF paths, 2,691 manifest PDF paths, no missing manifest paths, and 20 extra PDF paths all under sample/fixture directories. There are no unmanifested non-sample PDFs.

The live manifest has 2,702 records (2,701 downloaded, 1 pending), 2,691 PDF records (2,690 downloaded PDFs), and 1,813,581,234 total declared bytes. The live queue has 306 unique candidates. The latest scheduled ingestion Actions #610 archived one official Gazette 277559 issue PDF and uploaded 1,294,625 actual bytes to LFS; no new queue candidate was discovered in that run.

Historical coverage is still incomplete. The latest integrity report (14:37:38 UTC) reports 2,487 tracked LFS objects, 2,435 materialized files, 80 hash-checked files, `full_hash=false`, 2,426 indexed records, 278 archived-but-unindexed records, and zero stale index records. Do not mark any subject/year catalogue complete on this basis.

The Gazette 277559 issue identity is verified, but constituent Notifications 55/2026 and 56/2026 are not independently mapped/verified. The one pending manifest item remains Gazette 277401 (Titanium Dioxide), awaiting first-page identity and legal-content review.


---

## 2026-11-01 16:07 UTC — live coverage status

This checkpoint updates the coverage status after the 16:07 UTC queue/source-resolution commit. It does not declare any subject/year catalogue complete.

### Live archive counts (manifest, not a fresh recursive tree crosswalk)

- Manifest: 2,702 records; 2,701 downloaded; 1 pending identity verification.
- PDF records: 2,691; downloaded PDFs: 2,690.
- Declared PDF-path bytes: 1,808,315,434; downloaded PDF-path bytes: 1,807,493,566; total declared bytes: 1,813,581,234.
- Queue: 306 unique candidates.
- Live manifest blob SHA: a6b07df38adaa2008a21da796fcbfc4f2c27fc5c.
- Live queue blob SHA: e9264f8491c14bfa03c4a6d0bb849db86460736d.

The one pending manifest PDF remains Gazette 277401 (Titanium Dioxide), 821,868 declared bytes; first-page identity is false. Do not count it as a verified archive document.

### Current-release coverage

- Gazette 277559 (31-Oct-2026) is downloaded; first-page identity verifies the Gazette issue only. The constituent Notifications 55/2026 and 56/2026 have not been individually page-mapped or independently verified.
- Gazette 277530 (reported Notification 89/2026-Customs (N.T.), S.O. 5914(E)) now has an exact official eGazette PDF URL resolved in the queue: https://egazette.gov.in/WriteReadData/2026/277530.pdf. Retrieval timed out; no binary or instrument identity verified. The reported 30-Oct issue date and 31-Oct commencement remain secondary-source leads; verified queue issue/effective dates remain blank.
- Gazette 277540 (reported Notification 139/2026 / G.S.R. 961(E), Income-tax Eighth Amendment Rules) and 277542 (reported cotton Customs exemption extension) remain pending official PDF identity.
- CBIC Notifications 02–10/2026, Customs Notification 34/2026, Circulars 257–266/2026-GST and Instruction 02/2026-GST remain primary-media pending. Do not treat the GST Council recommendations as operative instruments.
- ITAT 30-Oct cause/pronouncement listings are not a substantive judgment corpus. CESTAT final-order search is CAPTCHA-gated; GSTAT order endpoint has a prior 502/timeout blocker.

### Search/index and LFS integrity

Last reported integrity audit (not refreshed in this pass):
- 278 archived-but-unindexed documents.
- 2,487 tracked LFS objects.
- 2,435 materialized files.
- 80 files hash-checked.
- Full LFS hash audit: false.
- Search index records: 2,426; stale index records: 0.

### Subject/year catalogue gaps still open

1. Income-tax Act 1961 original/as-enacted text and complete amendment history.
2. Income-tax Act 2025 original text, Finance Act 2026 amendments, commencement/version history.
3. Income-tax Rules 1962 and 2026, with year-wise amending notifications and corrigenda.
4. Finance Acts, Bills and memoranda by year, including pre-2024 series.
5. CGST, IGST, UTGST and Compensation Acts, post-2017 amendments, Rules and CBIC notifications/circulars/orders.
6. Treaties, DTAA/TIEA texts, protocols and commencement/entry-into-force instruments.
7. Annual statutory forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions, with case number, decision date, bench, operative order and official media.
9. Full LFS payload hashing and reconciliation of archive paths to manifest and search index.

### Source-access limitations

Last runner-verified host evidence is from scheduled Actions #610 (13:32:34 UTC): eGazette listing and Gazette 277559 retrieval worked with strict TLS; Income Tax e-Filing, CBIC-GST, Courier CBIC, GST Council, DGTR and SETU public listings worked. The CBIC Tax Information Portal remains under strict-TLS issuer-error cooldown until 02-Nov-2026 01:17:20 UTC. Income Tax India HTTP 403 cooldowns expired at 14:49 UTC, but no post-expiry runner probe is available. CESTAT CAPTCHA and GSTAT 502/timeout remain unresolved.

No current recursive tree was fetched in this pass. The last full tree audit (15:06:25 UTC) reported 4,033 entries, 2,711 PDF paths, zero missing manifest paths, 20 sample/fixture extras and zero unmanifested non-sample PDFs. Do not present those as a newly refreshed tree count.

**Coverage status: incomplete.** Catalogue reconciliation must continue by subject and year; no full-coverage claim is made.


## Live release-monitoring snapshot — 1 November 2026, 19:49 UTC

The latest portal sweep checked 36 official pages, found one CBIC-GST sitemap handshake timeout, and recorded 11 HTTP 403 failures from the Income Tax India headless API. The updated crawler will merge manifest-derived TLS cooldowns into portal discovery and persist a 24-hour cooldown after repeated 403s. This prevents the same inaccessible host from being queried every hour while discovery continues on other official sources.

One instrument-level lead, CBDT Notification 138/2026 (S.O. 5855(E), IRRI), has been added as a secondary-discovered, terms/primary-source-pending candidate. The related Gazette issue 277478 is already represented in the manifest at issue level; the individual notification is not yet verified. No new primary-verified instrument or PDF was added in this audit.

The live manifest remains at 2,703 records, 2,702 downloaded and 1 pending; 2,692 PDF records. The queue now contains 306 candidates. Historical coverage remains incomplete: 278 archived-but-unindexed records and full LFS payload hashing remain open.


## Execution correction — 2 November 2026, 04:18 UTC

The first code/documentation commit `3e17f44dbeeb52d0bffe0ba77abe21bb35216268` did not persist the two queue additions. It also wrote an empty `research/source-registry.json` blob because the large-file fetch result was not copied into the Git tree content. This caused push-triggered ingestion Actions #632 to fail at `scripts/reconcile_archive_metadata.py` while parsing the empty registry. The run stopped before priority LFS verification, downloads or media commit; **0 PDFs and 0 LFS bytes** were added. The source registry is restored from its prior verified blob in this follow-up, and the two historical treaty candidates are now persisted. The queue count is 309 after this correction.

Actions #632 completed official portal discovery before the reconciliation failure: 40 pages checked, 0 new direct PDFs, 8 index failures, one manual Income Tax India cooldown skip; Supreme Court discovery added 0 candidates; eGazette historical expansion added 0 candidates. The 8 index failures were India Code expired TLS, four GSTAT TLS issuer failures and three DGTR timeouts.

The Notification S.O.5611(E) full-document verifier group now matches the Gazette wording “sub-section (1) of section 159”, rather than assuming the compact form “section 159(1)”.


## Live coverage reconciliation — 2 November 2026, 10:38 IST

- Manifest: 2703 records (2702 downloaded, 1 pending); 2692 PDF records (2691 downloaded); 1809049686 declared PDF-path bytes; 1808227818 downloaded PDF-path bytes; 1814315486 total declared bytes.
- Queue: 310 unique candidate IDs, zero duplicates. CBIC Circulars 257–266 and the 28-Oct CBIC rate-notification candidates are already represented; this sweep added no duplicate IDs.
- Tree: 4045 entries; 2712 PDF paths; zero missing manifest paths; 20 extra sample/fixture PDFs; tree not truncated.
- New primary-verified instruments / new PDFs / actual new LFS bytes: **0 / 0 / 0**.
- Actions #633 verified 30 existing priority LFS payloads (34,807,855 bytes materialized), with zero media/first-page failures. This is verification of existing media, not a new upload. Two constituent mappings and one explicit identity recheck remain pending.
- Integrity backlog: 2,488 tracked LFS objects; 80 hash-checked; full hash audit false; 278 archived-but-unindexed records. Gazette 277401 remains the sole pending manifest PDF with 821,868 declared bytes and unresolved first-page identity.
- Official-source status: CBIC portal search index accessible in web discovery but direct page retrieval timed out; Supreme Court latest page has no displayed new Decisions/Orders; ITAT 30-Oct uploads are procedural lists; eGazette runner listing discovery worked with strict TLS but found no new candidate. India Code TLS certificate expired on runner; GSTAT TLS issuer failures; DGTR timeouts; Income Tax India and MEA HTTP 403 cooldowns; CESTAT final-order search CAPTCHA-gated.
- Remaining subject/year gaps: original/as-enacted Income-tax Act 1961 and amendments; Income-tax Act 2025 and Rules 1962/2026; Finance Acts/Bills/memoranda by year; post-2017 GST Acts and subordinate instruments; treaty/protocol corpus; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments.

No subject/year catalogue is complete.


## GSTAT case-law discovery update — 2 November 2026, 11:40 IST

- The official GSTAT Public Announcements index lists “GSTAT E-Journal - Now Launched Reporting Judgements of the GST Appellate Tribunal up to 31st August, 2026”, dated 24-09-2026, with Attachment shown as N/A. This is a discovery-source announcement, not an individual judgment or operative legal instrument.
- The GSTAT site navigation exposes an E-Journal section, but the exact destination, index records and individual judgment PDFs remain unresolved. The official /orders index currently returns zero records in its indexed snapshot. Keep the E-Journal candidate in the historical case-law workstream; do not count the announcement as a judgment.
- The bench-reconstitution title has conflicting official listing observations: www.gstat.gov.in/Whats-new currently shows 02-11-2026; gstat.gov.in/Whats-new shows 01-11-2026; the separate Public Announcements page lists the same title on 01-08-2026 with a 749 KB attachment. These are not assumed to be three distinct instruments. Publication date remains unverified until the official page and attachment are compared by full text and SHA-256.
- GSTAT runner access previously failed strict-TLS issuer checks; web search indexes the listings, but direct page retrieval timed out. Reproduction terms remain pending. No PDF, judgment or legal effect is claimed.

The live manifest remains 2703 records, 2702 downloaded, 1 pending; 2692 PDF records and 2691 downloaded PDFs. Declared total bytes remain 1814315486. Queue is 311 unique candidates after adding one historical E-Journal source candidate. New PDFs and LFS bytes this run: 0. Historical coverage remains incomplete; no subject/year family is complete.


---

## 2026-11-02 13:28 IST — Income-tax Act, 1961 version inventory correction

The official India Code Act 43 of 1961 PDF text is a later amended compilation, not the original enactment. Its extracted body includes amendment footnotes through at least Act 13 of 2018 (effective 1 April 2018); the exact consolidation cutoff is not stated. The first-page/Act heading identifies Act 43 of 1961 dated 13 September 1961, and section 1(3) states general commencement on 1 April 1962. See the official [India Code PDF](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=a1961-43.pdf&type=actfile) and [official catalogue record](https://www.indiacode.nic.in/handle/123456789/2435?col=123456789%2F1362&view_type=search).

Coverage status is now split into two separate targets:

1. **Consolidated reference copy:** queued separately; amendments through at least 2018 are visible, exact cutoff unknown; no raw binary/LFS verification in this run; reproduction terms pending.
2. **Original as-enacted Act/Gazette text:** new high-priority metadata-only queue candidate; official binary and exact Gazette publication record remain unresolved. The consolidated copy must not satisfy this target.

The Income-tax Act, 2025 original Gazette text and the Act as amended by Finance Act 2026 are already separately represented in the manifest. This version correction does not change manifest records or bytes. No subject/year family is complete.


### Integrity refresh — 2 November 2026, 09:14:16 UTC

The latest integrity script reports status `warn`: one manifest PDF path (Gazette 277401) is present on disk but not marked downloaded/verified; 278 archived documents are not yet indexed; 2,488 LFS objects tracked; 0 pointer-only documents; 2,436 manifest files on disk; 80 hash-checked; full hash audit false; 2,427 indexed; 278 not indexed; 0 stale; Git ahead/behind 0/0. The manifest's latest summary refresh at 09:13:50 UTC records 0 attempts, 0 new files, 0 bytes and 0 failures. It reports queue count 312, while the live queue is now 313 after the CESTAT metadata candidate. Actual Actions #633 and #630 logs also show zero attempts/new PDFs/failures and no LFS uploads; both passed priority LFS verification. See [the detailed run report](reports/2026/11/02/0913Z-live-release-sweep-and-cestat-case-law-candidate.md).


Gazette 277581 date metadata was corrected at 2026-11-02T09:21:53Z: the official homepage establishes publish date 02-Nov-2026 only. A separate printed issue date remains blank; 24-Oct is retained only as an unverified alternate-listing observation. No tax instrument was inferred. [Official eGazette](https://egazette.gov.in/).


## Official FADS 2026 guidance inventory — 2 November 2026

- The official Income Tax e-Filing portal exposes the FADS 2026 landing page, FAQ (including ITNS 289), the Form 1 user manual and the payment user manual.
- These sources are HTML pages. The visible PDF icons resolve to SVG icon assets; no PDF attachment URL was found. They are indexed as guidance metadata only and are **not** represented in the PDF manifest or Git LFS archive.
- The guidance describes the underlying scheme in Chapter IV of the Finance Act, 2026. CBDT Notification 114/2026 (G.S.R. 732(E)) is dated 14-Aug-2026; the scheme commencement date is 16-Aug-2026 and the declaration window runs through 31-Dec-2026. These are underlying scheme dates, not publication/effective dates of the HTML guidance pages.
- Notification 114/2026 is already recorded as downloaded in the manifest (1,128,161 bytes; SHA-256 `420d74bfa5565cde76f9dd7961a1751c00fb4d0d38af3c52d9799dd1a557372d`); it was not requeued.
- The Income Tax e-Filing Copyright Policy permits accurate reproduction with prominent source acknowledgement and excludes third-party material. Any embedded or linked third-party assets require separate rights review.
- Queue metadata candidate: `incometax-fads-2026-official-guidance-pack-html`; `pdf_url` is intentionally blank. A separate HTML/text indexing lane is needed for this in-scope guidance family.
- This is a coverage inventory addition, not a newly published statutory instrument and not a claim of PDF archival.


### FADS guidance hyperlinking restriction

The e-Filing Copyright Policy permits accurate reproduction with prominent source acknowledgement and excludes third-party material. The same Website Policies page's Hyperlinking Policy restricts links to the portal or information hosted there without prior permission. NeuroTrom-legal is private, so the FADS source URLs are retained as internal metadata only; no public external links are authorized by this record. Obtain prior permission before publishing any outbound links. [Official Website Policies](https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies).


### Live release and archive cross-check — 2 November 2026, 20:53 IST

- No new primary-verified tax-law publication or PDF was added in the 14:44:24–15:23:38 UTC check window.
- Gazette 277530 is already in the manifest and Actions #641 revalidated its PDF/LFS payload and full-document identity as Notification 89/2026-Customs (N.T.), S.O. 5914(E).
- Gazette 277559 is already in the manifest and Actions #641 revalidated the issue-level PDF/LFS identity. Its reported constituent Notifications 55/2026 and 56/2026 are not independently mapped; do not count them as separate verified instruments.
- Gazette 277540 (Income-tax Rules 2026 NPO-merger amendment) and Gazette 277574 (Sea Cargo Manifest and Transshipment) remain queued. Their notification numbers and operative details are secondary leads only until the official PDFs are parsed and identity-matched.
- CBIC Circular 47/2026-Customs/SCMTR is recorded as a secondary-only candidate with no official PDF URL, no verified publication/effective date and no archival claim. The official CBIC listing was not located in this sweep.
- The queue now has 322 unique candidates and zero duplicates. Manifest counts remain 2,703 records, 2,702 downloaded, 2,692 PDF records, 2,691 downloaded PDFs and 1,814,315,486 declared bytes. Coverage remains incomplete.


## Live-source and coverage checkpoint — 2 November 2026, 16:09 UTC

The current main tree was fetched recursively at `aa49d2927c96da1f9216afbca8513ffa71c5883a` (main at start `0b39044a648facb77d87374c933721f1b3e8aaec`): 4,056 entries, 2,712 PDF paths, no truncation. All 2,692 manifest PDF paths are present; 0 missing; 20 extra PDF paths are sample/fixture files; 0 unmanifested non-sample PDFs. This is a path crosswalk, not a full LFS payload rehash.

Live manifest: 2,703 records, 2,702 downloaded, 1 pending identity verification; 2,692 PDF records, 2,691 downloaded; 1,814,315,486 total declared bytes. Queue: 322 unique candidates, 0 duplicates. No PDF or LFS bytes were added in this checkpoint.

The 02-Nov DGTR Copolymer Polyol PUC/PCN communication is classified as procedural trade-remedy material, not a duty notification. Its official linked PDF text was inspected, but DGTR's policy requires prior reproduction permission. It remains metadata-only and is not counted as archived media. Gazette 277575 is Rural Development rules and outside tax-law scope.

Latest inspected Actions #641 completed successfully with 0 download attempts, 0 new PDFs and 0 new LFS bytes; 251 permission skips and 9 eGazette item cooldown skips. Four GSTAT strict-TLS issuer failures and three DGTR timeouts remain. The separate hourly automation remains enabled; the repository workflow's independent enabled-state API flag is not directly verified.

Historical coverage remains incomplete: 278 archived-but-unindexed documents; 2,488 tracked LFS objects with only 80 hash-checked; no subject/year catalogue family reconciled. Continue the Income-tax Act 1961 original/amendment history, Income-tax Act 2025 and Rules, year-wise Finance Acts/Bills, GST legislation, treaties, forms/schemas and substantive court/tribunal decisions.


## Operational coverage snapshot — 2026-11-02T23:05:49Z

This is an operational checkpoint, not a declaration of coverage completeness.

| Metric | Live value |
|---|---:|
| Manifest records | 2703 |
| Downloaded records | 2702 |
| Pending manifest records | 1 |
| PDF records | 2692 |
| Downloaded PDF records | 2691 |
| Manifest-declared PDF-path bytes | 1809049686 |
| Manifest-declared downloaded PDF-path bytes | 1808227818 |
| Total manifest-declared bytes | 1814315486 |
| Queue candidates after this checkpoint | 324 |
| Unique queue IDs | 324 |
| Queue duplicates | 0 |

No new PDF binary or LFS object was added. Actions #647 reverified 30 existing priority PDF payloads totalling 34,807,855 bytes, with zero media/first-page failures; these bytes are not new uploads.

One new official Gazette listing (CG-DL-E-02112026-277588) is retained as an unclassified scope-review candidate only. Existing Gazette 277574 remains pending identity/binary verification even though its exact official eGazette PDF link target is now known; direct retrieval timed out.

Historical coverage remains incomplete: 278 archived-but-unindexed documents; 2,488 tracked LFS objects; 80 objects hash-checked in the last recorded full audit; full LFS hash audit incomplete; subject/year catalogue reconciliation incomplete. Priority gaps remain the original/as-enacted Income-tax Act 1961 and amendment history, Income-tax Act 2025 and Rules, annual Finance Acts/Bills/memoranda, GST/CBIC instruments, treaty texts/protocols, annual forms/schemas and substantive tax judgments/orders.

The single pending manifest PDF remains Gazette 277401 (Titanium Dioxide), pending identity verification. Do not count it as a verified archived PDF.


## Live coverage and LFS reconciliation — 4 November 2026, 12:33 IST

| Measure | Current evidence |
|---|---:|
| Manifest records | 2,704 |
| Downloaded / pending | 2,703 / 1 |
| PDF records / downloaded PDFs | 2,693 / 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Queue candidates / unique IDs / duplicates | 332 / 332 / 0 |
| Queue UTF-8 bytes after current metadata update | 1,198,578 |
| Tree entries / PDF paths | 4,097 / 2,713 |
| Missing manifest PDF paths | 0 |
| LFS tracked objects | 2,490 |
| LFS payload hashes checked | 80 |
| Indexed / not indexed | 2,428 / 278 |
| Pending manifest files on disk | 1 |

The 06:49:46 UTC integrity report records zero pointer-only objects and zero stale index records, but the full LFS hash audit remains incomplete. Do not infer full media integrity from pointer counts or the 80-object sample.

The two CBIC non-rate secondary candidates now have exact official Tax Information Portal PDF link targets in the queue. Both official endpoints returned 502 in web retrieval; the exact URLs were not tested from the Actions runner. Their reported issue/effective dates and G.S.R. numbers remain secondary-only. They are separate from the 04/2026 and 05/2026 Central Tax (Rate) candidates. No media was archived.

Actions #675 was a scheduled success but produced no new media: 0 attempts, 0 new PDFs, 0 new LFS bytes, 0 download failures; 262 permission skips, 8 source-cooldown skips and 1 per-item retry skip. Thirty existing priority payloads totalling 34,807,855 bytes were reverified, not uploaded. Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded with matching LFS pointer OIDs/sizes.

Historical coverage remains incomplete. Highest-priority gaps: original/as-enacted Income-tax Act 1961 and amendment chain; Income-tax Act 2025 and Rules 1962/2026; full Finance Acts/Bills/memoranda by year (especially 2010–2014); original GST Acts and post-2017 amendments; CBIC instruments; treaties/protocols; annual forms/schemas/FAQs; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and indexing of 278 archived documents. No subject/year catalogue family is reconciled.


## CGST historical version/source coverage — 4 November 2026, 12:54 IST

The existing original-as-enacted CGST Act 2017 candidate now has an alternate official PDF text-view link on the West Bengal Directorate of Commercial Taxes site. The first page matches the original Gazette of India Extraordinary, Part II, Section 1, No. 12, dated 12-Apr-2017. The host disclaimer says its website material is owned by the Government of West Bengal and protected by copyright; direct linking is permitted, but no reproduction licence is granted. Keep media blocked pending permission/legal review.

A separate India Code consolidated CGST Act version as on 26-May-2025 has been added to preserve an intermediate historical snapshot between the original enactment and the already-queued 11-Jun-2026 consolidation. The first-page text view identifies Act 12/2017 and the as-on date; no raw binary was downloaded and reuse terms remain unresolved.

Current archive metrics remain 2,704 manifest records, 2,703 downloaded, 1 pending and 1,814,974,366 declared bytes. The queue increases by one unique candidate; exact serialized UTF-8 bytes are recorded in the queue and source registry. No PDF media or LFS bytes were added. Full LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked, 278 archived-but-unindexed.

## GST legislation version audit — 2026-11-04 12:07:54Z

The current manifest contains separate as-enacted CGST, IGST and UTGST records. Their live LFS pointer OIDs and sizes match the manifest: CGST 1,435,047 bytes; IGST 1,146,116 bytes; UTGST 1,070,932 bytes. This checkpoint verified pointer metadata only; it did not re-read the raw LFS payloads or independently re-parse their archived first pages, so the full binary identity crosswalk remains open. The queue's corresponding original-text candidates now point to CBIC official HTML text pages and reference the existing manifest records rather than creating duplicate media.

The original Goods and Services Tax (Compensation to States) Act, 2017 remains absent from the downloaded manifest. CBIC's official HTML page provides the Act text (Act No. 15 of 2017, dated 12-Apr-2017), and Notification No. 1/2017-GST Compensation / G.S.R. 700(E), dated 28-Jun-2017, appoints 01-Jul-2017 as commencement. The original Gazette PDF is still unresolved.

Three distinct India Code consolidated snapshots are now queued as metadata-only candidates: IGST as on 23-May-2025; UTGST as on 27-Jun-2025; and Compensation Act as on 27-Jun-2025. They are not the original 2017 enactments. Their PDF text views identify the version dates and amending Acts, but no raw binary or LFS media was added. Reproduction remains held for legal/terms review.

Coverage is not complete: the original Compensation Act binary, the complete original/amendment chains, all subsequent consolidated versions and the raw-payload/first-page crosswalk remain open.


## Live-first source and coverage checkpoint — 2026-11-04 16:34:47Z

### New metadata-only CBDT corrigendum lead

- Gazette ID: `CG-DL-E-04112026-277657`.
- Secondary index reports CBDT Corrigendum S.O. 6011(E), Notification No. 140/2026, concerning Andhra Pradesh Electricity Regulatory Commission, dated 04-Nov-2026.
- Secondary text says it corrects the English version of Notification No. 24/2019 under section 10(46) of the Income-tax Act, 1961, invoking section 536 of the Income-tax Act, 2025. This legal description remains provisional pending the primary PDF.
- The secondary page's Official source hyperlink resolved to `https://egazette.gov.in/WriteReadData/2026/277657.pdf`; retrieval timed out. No alternate official Income Tax Department copy was located.
- Added to the queue as `egazette-cg-dl-e-04112026-277657-aperc-corrigendum-secondary-lead`, with primary-source verification false, binary verification false, and reproduction terms pending.
- The secondary index is discovery provenance only; it is not an official archive source. No text/PDF was copied from it. Effective date is not inferred.
- Gazette 277668 (“Exemption of TDS from any income in nature of...”) remains a separate, unresolved candidate and is not merged with this lead.

### Current-source coverage

- Income Tax Department Latest News: newest visible entry 03-Nov-2026, Notification 139/2026 dated 30-Oct-2026 (Eighth Amendment Rules, Rule 189A/Form 112A). Notification 139 remains queued, not archived. No official portal copy of Notification 140/2026 was found.
- CBIC Tax Information Portal: newest visible dated batch 28-Oct-2026, Notifications 09/2026 and 10/2026 Central Tax (Rate) and IGST/UTGST counterparts.
- GST Council press release index: latest visible press release 08-Oct-2026, recommendations of the 57th meeting. Treat recommendations as nonbinding until implemented.
- DGTR SETU: 04-Nov Copper Tubes and Pipes extension (CVD/SSR/001/2026) and 02-Nov Copolymer Polyol PUC/PCN methodology (AD/OI/067/2026) are already queued. Future-dated 07/08-Nov rows on the current page were not treated as already published on 04-Nov.
- GSTAT BharatKosh circular: 03/04-Nov date discrepancy and attachment/effective-date unresolved; prior runner strict-TLS failures remain.
- Courts: no new substantive tax judgment/order verified in targeted official searches. Cause lists and pronouncement schedules are not judgment media.

### Live metrics

- Queue: 374 records / 374 unique IDs, 0 duplicates, 0 missing IDs; 251 with PDF URLs, 123 without; 1,382,335 UTF-8 bytes.
- Manifest: 2,704 records, 2,703 downloaded, 1 pending (Titanium Dioxide Gazette 277401); 1,814,974,366 manifest-declared bytes.
- New verified PDFs: 0; actual new LFS bytes: 0. Manifest and media unchanged.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded; their 131-byte LFS pointers match the manifest SHA-256 OIDs and payload sizes. Pointer verification is not a fresh payload download.

### Source and workflow blockers

- eGazette exact PDF URL for Gazette 277657 timed out in web retrieval. No runner probe this run; do not disable TLS or bypass cooldowns.
- Actions #682 (manual dispatch) latest inspectable log: 0 attempts, 0 failures, 0 new PDFs, 0 new LFS bytes; 303 permission skips, 9 item retry-cooldown skips; 30 existing priority PDFs verified (34,807,855 existing payload bytes); 2 constituent mappings and 1 explicit recheck remain pending.
- Actions #682 runner: 4 GSTAT strict-TLS certificate failures, 4 DGTR catalogue timeouts, and Income Tax headless API empty-response followed by manual cooldown. Web accessibility is not runner reachability.
- Full main tree listing unavailable through the current connector. Last full tree audit (04-Nov 13:12:49Z) remains stale; 2,490 LFS objects, 80 payload hashes checked, 278 archived-but-unindexed records. Full payload/path reconciliation remains open.

No subject/year catalogue is complete. Continue the original Income-tax Act/Rules and Finance Act history, original GST Acts and amendments, CBIC instruments, treaty primary texts, annual forms/schemas, and substantive court/tribunal judgments.


## 2026-11-04 18:03:26Z — GSTAT date reconciliation, Notification 139 and Actions #694

- Current-release sweep: **0 new primary-verified tax-law instruments, 0 new substantive tax judgments and 0 new queue IDs**. Existing GSTAT candidates were enriched from official listing observations; no index title was promoted to operative law or verified media.
- GSTAT BharatKosh circular: official Latest Updates table and detail page display 04-Nov-2026; homepage card displays 03-Nov-2026. Circular number, operative text, effective date and attachment remain unresolved; publication date stays blank.
- GSTAT reconstitution notice: Latest Updates table/detail display 04-Nov-2026; homepage and Public Announcements archive retain 01-Aug-2026 and a 749 KB attachment. Possible republication/index refresh; no new version or date is claimed.
- CBDT Notification 139/2026: official four-page PDF confirms G.S.R. 961(E), issue date 30-Oct-2026, Eighth Amendment Rules 2026, Rule 189A and Form 112A; effective on Gazette publication. The Income Tax Department copyright policy permits accurate reproduction with source acknowledgement and excludes third-party material. Separate-sandbox binary verification remains 320,031 bytes, SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9; no repository LFS pointer or manifest record exists. Preserve retry 2026-11-05T10:33:31Z.
- Actions #693 and #694 were manual dispatches. #694: 0 attempts, 0 failures, 0 new PDFs, 0 new LFS bytes, 303 permission skips, 9 per-item cooldown skips; 30 existing priority PDFs verified (34,807,855 existing payload bytes), 0 media failures, 2 constituent mappings and 1 explicit recheck pending.
- Runner: Income Tax e-Filing, CBIC-GST, CBIC Courier, GST Council, DGTR/SETU and Supreme Court listing checks worked; 4 GSTAT strict-TLS certificate failures and 3 DGTR catalogue timeouts. Legacy Income Tax headless API skipped under HTTP 403 cooldown through 20:29:16Z. India Code home returned zero links. No TLS or CAPTCHA bypass.
- Live archive: 2,704 manifest records (2,703 downloaded, 1 pending), 1,814,974,366 declared bytes. Queue: 374 unique candidates, 251 with PDF URLs and 123 without. Manifest/media unchanged.
- Tree/LFS correction: 4,119 entries; 2,713 PDF paths; 2,693 manifest PDF records; 20 unindexed sample PDFs. 2,426 official PDF paths have pointer-sized blobs. 267 legacy PDFs are ordinary Git blobs totaling 258,143,183 bytes, not LFS pointer bytes or new uploads. This corrects the earlier description of the 258,463,750 aggregate as pointer-file bytes. Full LFS crosswalk remains open.
- Protected notification pointers: 121/2026 payload 421,278 bytes and Notification 3/2026 payload 929,515 bytes; both pointer OID/size match manifest. No fresh payload download this checkpoint.
- Workflow cron remains 21 * * * * UTC. Latest observed scheduled run #683 at 15:30:01Z; #693/#694 manual. 16:21Z and 17:21Z slots absent from the latest run list; next configured slot 18:21Z. Workflow enabled-state API flag not directly verified. Separate hourly automation remains enabled without end date.
- Historical coverage remains incomplete; no historical candidate added this checkpoint. Priorities remain original Income-tax Acts/Rules, Finance Acts 2010–2014, original GST Acts/amendments, CBIC instruments, treaty primary texts, annual forms/schemas and substantive court/tribunal decisions.
- Live main at checkpoint start: c7d12efe249c591bdf6c4168245374e520f5f829; tree: d2c29ba7c5092e02d3746b61d369f7090732a616. Queue blob before update: 2ae56f7090ad3086f89596767fc115ebb0b8eb18; manifest blob unchanged: ab8c609b5516a6d844ce8cea2196b07f755fa0ed.


## 2026-11-05 — additional case-law watchlist and historical Finance Bill components

### Court/tribunal decisions

- A new High Court of Delhi listing dated 4-Nov-2026 identifies **CUSAA 92/2025, The Commissioner of Customs (Export) v. M/s G.D. Manglam Exim Pvt. Ltd. (now M/s Welldone Exim Pvt. Ltd.)**. The official listing confirms only case number, parties and judgment date; the holding has not been reviewed. The DHC Terms & Conditions prohibit regular/systematic downloading and storage to create a database and require prior written permission for reproduction/storage in an electronic retrieval system. Keep this as a limited metadata-only watchlist item; do not fetch or archive the judgment PDF without written permission or documented legal review. Case-law coverage remains incomplete.

### Income-tax — historical Bills and explanatory material

Six incremental candidates from the official Union Budget archive were added to the queue as metadata-only rights holds:

- 2009 Finance (No. 2) Bill — Chapter III (Direct Taxes).
- 2009 Memorandum Explaining the Provisions in the Finance (No. 2) Bill — Part 1 (Direct Taxes).
- 2010 Finance Bill — Chapter III (Direct Taxes), distinct from the existing Chapters I–II component.
- 2011 Finance Bill — Chapter III (Direct Taxes).
- 2012 Finance Bill — Chapter III (Direct Taxes).
- 2013 Finance Bill — Chapter III (Direct Taxes).

These are Bill-stage components/explanatory material, not enacted Finance Acts. The new records have official candidate PDF URLs, but `pdf_url` is deliberately blank because the applicable Budget archive terms did not establish an express reproduction licence (legacy 2009–2010 terms endpoints were inaccessible). No binary was downloaded or archived. Existing 2010–2013 memoranda and 2014 Bill/memorandum records were not duplicated.

Queue after update: 380 unique candidates. Manifest remains 2,704 records (2,703 downloaded, 1 pending), 1,814,974,366 declared bytes. No new PDFs or LFS bytes. Do not mark any 2009–2013 subject/year family complete until original Acts, amendments, enacted Finance Acts and remaining Bill components are reconciled.


## 2026-11-05 03:34 IST — current source reconciliation

- DGTR SETU's current official Notifications table confirms 04-Nov-2026 publication rows for Caprolactam AD/OI/052/2026 (PUC/PCN methodology), Soda Ash QR/OI/001/2026 (Final Findings), Pentaerythritol AD/OI/062/2026 (PUC/PCN methodology), and Plain Copper Tubes/Pipes CVD/SSR/001/2026 (questionnaire-response extension). Copolymer Polyol AD/OI/067/2026 remains dated 02-Nov-2026. The same Caprolactam case has a distinct 14-Oct extension row; do not merge the two.
- Queue metadata for the three previously ambiguous DGTR records (Caprolactam, Soda Ash, Pentaerythritol) now matches the current SETU table. All three remain permission-held metadata candidates; no raw PDF binary, first-page identity, hash or LFS pointer was produced. Soda Ash final findings/recommendations are not themselves an operative customs-duty notification.
- Current official source sweep found no new individually verified tax-law instrument or substantive tax judgment. Delhi High Court's 05-Nov pronouncement listing is a daily list, not an individually identified tax judgment. ITAT listings are procedural; GST Council recommendations remain nonbinding until implemented.
- Scheduled Actions #699 completed successfully but attempted zero downloads and added zero PDFs/zero LFS bytes. It verified 30 existing priority PDFs (34,807,855 existing payload bytes) with zero media failures; 2 constituent mappings and 1 explicit recheck remain pending. Runner discovery checked 40 pages and had 4 GSTAT strict-TLS failures plus 4 DGTR catalogue timeouts; no security bypass.
- Current queue: 380 unique records (251 with PDF URLs, 129 without). Current manifest: 2,704 records (2,703 downloaded, 1 pending), 1,814,974,366 declared bytes. The manifest's embedded summary is stale at 2026-11-04 15:20:55 UTC and still reflects 373 queue entries; use the live queue and Actions log for current state.
- Historical coverage remains incomplete. The full LFS/path/manifest audit remains incomplete; last full audit found 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed records. The 267 legacy raw Git PDF blobs (258,143,183 Git blob bytes) are not LFS pointers or new uploads.


## 2026-11-05 16:38:24 IST — live-first release and full-tree path reconciliation

- Discovery window 10:37:21–11:08:24 UTC: 0 new primary-verified tax-law instruments, 0 new substantive tax judgments/orders, 0 new queue IDs and 0 new historical candidates.
- Income Tax Department Latest News still shows Notification 139/2026 (G.S.R. 961(E), dated 30-Oct-2026; Rule 189A/Form 112A) as the latest dated item. It was successfully archived by Actions #719: 320,031 actual bytes, SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a, 131-byte LFS pointer with matching OID/size.
- Scheduled Actions #720 completed successfully with 0 attempts, 0 failures, 0 new PDFs and 0 new LFS bytes; 313 permission skips, 8 source-cooldown skips and 1 per-item retry-cooldown skip. Four GSTAT and one CBIC HSN explorer index failures were recorded; TLS remained enabled.
- Official CBIC Tax Information Portal latest visible dated batch is 28-Oct-2026: Notification 09/2026-Central Tax (Rate) and Notification 10/2026-Central Tax (Rate), Integrated Tax (Rate) and Union Territory Tax (Rate). Four corresponding candidates are already in the queue. The official listing date is retained as an index observation only; issue/effective dates and PDF first-page identities remain unverified.
- eGazette 277668 (04-Nov Ministry of Finance TDS-exemption listing), composite Gazette 277456 and other Gazette candidates remain queued under source cooldown. GST Council 57th-meeting recommendations (08-Oct) remain nonbinding until implemented. ITAT 05-Nov cause/pronouncement lists are not individual judgments. No new SC/HC/ITAT/CESTAT/GSTAT judgment was individually verified.
- DGTR's 05-Nov T-shaped elevator/lift solid guide-rails extension notice is already queued. It is procedural (not a duty-imposition notification); DGTR website policy requires prior email permission before reproduction.
- Live manifest: 2,705 records; 2,704 downloaded; 1 pending (Titanium Dioxide Gazette 277401); 2,694 PDF records and 11 schema JSON records. Total declared bytes 1,815,294,397; downloaded-record declared bytes 1,814,472,529; pending declared bytes 821,868.
- Live queue: 383 unique candidates; 255 with PDF URLs and 128 without; 0 duplicate IDs. Queue file after checkpoint metadata update is 1,474,148 UTF-8 bytes and 1,472,826 Unicode code points; stored counters match.
- Full recursive tree: 4,138 entries, 2,714 PDF paths, 2,447 pointer-sized PDF blobs and 267 raw Git PDF blobs (258,143,183 Git blob bytes). All 2,705 manifest paths exist in the tree; all 2,694 manifest PDF paths match. The 20 additional unmanifested PDF paths are under `samples/`; there are zero unindexed official PDF paths under `documents/official/`.
- The previous stored 278 archived-but-unindexed figure is stale and is not supported by this live path crosswalk. This correction is about file indexing, not legal subject/year coverage. A full underlying LFS payload/hash audit remains incomplete.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded; their 131-byte pointer files match the declared SHA-256 OIDs and payload sizes. Neither was requeued.
- eGazette cooldown ends 06-Nov-2026 07:05:12 UTC; Income Tax headless API cooldown ends 06-Nov-2026 01:38:15 UTC. GSTAT strict-TLS and CBIC HSN explorer certificate errors remain. CESTAT remains CAPTCHA-gated.
- Repository workflow cron remains `21 * * * *` UTC; scheduled run #720 completed successfully. Separate hourly automation remains enabled without an end date. No workflow or backfill-plan change.
- Detailed report: `research/reports/2026/11/05/110824Z-live-first-official-release-actions-720.md`.

## Live coverage checkpoint — 5 November 2026, 21:34 IST / 16:04 UTC

### Live archive and path crosswalk
- Main at checkpoint start: `3072c058dc7644d9d1f16788bf4f59977769b87b`; recursive tree: `a2b25aee8b47e15d4de79a44fadc31a013a74f98` (4,142 entries, not truncated).
- Manifest: 2705 records; 2704 downloaded; 1 pending; 1,815,294,397 declared bytes. Pending record: Titanium Dioxide Gazette 277401 (821,868 declared bytes), awaiting first-page identity verification.
- Queue after update: 414 unique IDs; 268 with PDF URLs; 146 without; 1,558,426 UTF-8 bytes; zero duplicate IDs.
- Tree crosswalk: 2,714 PDF paths; 2,427 official PDF paths; all 2,694 manifest PDF paths exist; zero unindexed official PDF paths. 2,447 pointer-sized Git blobs and 267 raw Git PDF blobs (258,143,183 Git blob bytes). Pointer sizes are not an LFS object count; raw Git blobs are not LFS payload bytes.
- Full LFS payload/hash reconciliation remains incomplete.

### Recent official discovery
- No new statutory instrument or substantive judgment body was verified after the prior checkpoint.
- Added one missing Supreme Court listing candidate: Pushpa Rani v. ACIT, Diary 18165/2026, order date 05-Nov-2026, uploaded 15:56:06 IST. Listing only; viewer/body unresolved; no PDF URL recorded.
- Added CBIC Advisory 09/2026, 10/2026 and 11/2026 as historical official guidance candidates. Official CBIC PDF URLs and first-page text identity were inspected, but reproduction rights remain pending under the CBIC terms. No advisory media was downloaded.
- HSNS Act 35/2025 and Notifications 01/2026, 02/2026 and 03/2026 were already downloaded; no requeue.

### Workflow and source blockers
- Actions #731 and #732: manual dispatches, success; each had 0 attempts, 0 failures, 0 new PDFs and 0 new LFS bytes. Priority LFS checks passed.
- Latest observed scheduled Actions run: #720 at 05-Nov-2026 11:05:56 UTC. No later schedule event appeared in the latest 100-run listing. Workflow YAML still declares `21 * * * *`; enabled-state API flag not independently verified.
- Separate hourly automation is enabled with no end date.
- Last runner probe: 40 pages, six index failures (four GSTAT strict-TLS, one CBIC HSN strict-TLS, one Income Tax TLS timeout). eGazette and legacy Income Tax cooldowns remain active; CESTAT CAPTCHA-gated. No bypass.
- No subject/year catalogue is complete. Historical priorities remain original Income-tax Act 1961 and amendments, Act 2025/Rules, Finance Acts/Bills, GST Acts/amendments, CBIC/customs, treaties, forms/schemas, and substantive tax judgments.
- Detailed report: `research/reports/2026/11/05/160405Z-live-first-court-listing-and-cbic-guidance-rights-review.md`.


## Live coverage update — 5 November 2026, 23:32 IST / 18:02:26 UTC

### Current manifest and queue
- Manifest: 2,705 records; 2,704 downloaded; 1 pending; 1,815,294,397 declared bytes. The pending record is Titanium Dioxide Gazette 277401 (821,868 declared bytes), awaiting first-page identity verification. Manifest blob remains `5775ac24a389cff5a9d2777d4b931af684e6b797`.
- Queue: 413 unique IDs; 266 with PDF URLs; 147 without; zero duplicates; 1,565,573 UTF-8 bytes / 1,564,095 Unicode code points. Queue blob `7a3280a83a284756a0d8eb3a977d417c49853774`.
- Four existing CBIC candidates now carry official Tax Information Portal index metadata confirming publication date 28-Oct-2026: 09/2026-Central Tax (Rate), 10/2026-Central Tax (Rate), 10/2026-Integrated Tax (Rate), and 10/2026-Union Territory Tax (Rate). Direct PDFs, first-page identities and effective dates remain unverified; collection permission remains pending.


- Actions #736 priority LFS audit: 31 existing PDFs verified at first-page issue/document identity; 0 media/first-page failures; 2 constituent-instrument mappings pending; 1 explicit recheck pending and not counted as verified. This is existing-media re-verification, not new ingestion.

### Fresh tree/path crosswalk
- Main at tree read: `4571daf42d9bbe4e992b1b0140fb3234fe4f0c6a`; tree `fcce5f04325df772238e190b5831f573c582b689` (4,146 entries, untruncated).
- 2,714 PDF paths; 2,427 under `documents/official/`; 2,694 manifest PDF records; zero missing manifest paths; zero unindexed official PDF paths; 20 unmanifested sample PDFs.
- 2,447 pointer-sized PDF paths and 267 raw Git PDF paths (258,143,183 Git-blob bytes) are path/blob-size observations, not a verified LFS object count or LFS payload total. Full LFS payload/hash reconciliation remains incomplete.

### Live legal coverage gaps
1. Original Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda; six 2009–2013 components remain rights-held.
4. Original CGST, IGST, UTGST and Compensation Acts and post-2017 amendments.
5. CBIC notifications, circulars, customs and central-excise instruments.
6. DTAA/TIEA/MoU treaty texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. Full LFS payload/hash/path reconciliation.

No subject/year catalogue is declared complete. Detailed checkpoint: [180226Z live-first CBIC index reconciliation and Actions #736 audit](reports/2026/11/05/180226Z-live-first-cbic-index-reconciliation-and-actions-736.md).


## HSNS Cess subseries — 6 November 2026 audit

The live official CBIC-GST `advisories-hsns.html` catalogue was added to the collector's live-first seed list. The manifest contains the Health Security se National Security Cess Act, 2025; Notifications 01/2026, 02/2026 and 03/2026; and HSNS-related Advisories 01/2026, 02/2026, 04/2026, 06/2026, 07/2026 and 11/2026. Advisory 09/2026 is already queued. Form HSNS CE-01 (see Rule 10) was not found in the pre-run queue or manifest and is now covered by a tested collector path; Actions #786 must confirm actual queue insertion.

**Media-verification limitation:** these existing HSNS manifest records do not contain per-item `media_verification` fields and were not among the 31 priority LFS objects reverified in Actions #785. Their manifest status/bytes/SHA are not, by themselves, proof of current PDF signature, first-page identity and LFS payload integrity. Add them to a targeted LFS revalidation batch before describing them as independently verified.

**Rights limitation:** CBIC-GST [terms](https://cbic-gst.gov.in/terms.html) permit direct linking but do not grant a general reproduction licence. The new Form HSNS CE-01 candidate is metadata-only and `terms_review_pending`; do not retrieve or archive its media until written permission or a documented lawful reproduction basis is established.


## State electricity-duty and other state fiscal-levy case law — 7 November 2026

Include Supreme Court, High Court and relevant tribunal decisions where a statutory electricity duty or comparable state fiscal levy is the subject of the dispute. A recent candidate is **M/S Birla Jute and Industries Ltd. v. State of Madhya Pradesh**, Supreme Court Diary No. 28083/2024, order date 5-Nov-2026 and listing upload 6-Nov-2026. The official Madhya Pradesh High Court/Supreme Court Special Lok Adalat roster cross-references WA 301/2006 and RP 947/2022 and lists the Chief Engineer (ED) and Chief Electrical Inspector among respondents. The Supreme Court order body and direct PDF remain unresolved; tax relevance is provisional. No subject/year catalogue sweep or substantive judgment archive for this subfamily is complete.

## Legacy archive integrity gap — 7 November 2026

The current main tree contains 267 legacy PDF records under archive/colab-v2.2/. All 267 are marked downloaded in the manifest, but none has modern media_verification metadata or first_page_identity_verified=true. A downloaded-status flag alone is not proof of a verified official archive document.

- 187 legacy SHA-256 values match current documents/official/ records.
- 80 distinct legacy hashes remain for source, rights, identity and year/subject review.
- Five legacy records lack source/final URL; four are exact duplicates of official archive files and one is the Finance Bill, 2026 (a Bill, not enacted law).
- These legacy records are counted in manifest bytes but must not be described as modern-verified until actual PDF signature, parsed first-page identity, official source/final URL, byte count, SHA-256 and LFS pointer are reconciled.
- The current documents/official/ tree has 2,429 PDF paths and the manifest has exactly 2,429 matching official PDF path records, with zero missing/unindexed official paths. The 20 PDFs under samples/ are outside the official archive manifest.

This legacy corpus is a separate historical migration backlog. Preserve files and duplicate evidence; do not delete or promote items on filename/title alone.



## GSTAT anti-profiteering case-law inventory — 7 November 2026, 17:12:13Z UTC

The official Principal Bench, GSTAT Anti-Profiteering Division Final Orders catalogue page 3 was reconciled with the live queue. It lists 30 records; seven overlap with page 2, leaving 23 unique historical order candidates. These are historical case-law records, not new November 7 statutory releases.

**Official PDF URL discovery (not archival):** seven direct official NAA/GSTAT PDF URLs were found and their first-page text identities observed:

- NAPA/99/PB/2025 — C.G. Foods; order dated 03-Feb-2026.
- NAPA/105/PB/2025 — Prateek Infraprojects India; order dated 03-Feb-2026. The PDF's final-order heading uses NAPA/105/PB/2025, while the summary table separately prints NAPA/105A/PB/2025; preserve both.
- NAPA/110/PB/2025 — Bollineni Developers; order dated 16-Jan-2026. A separate official detail page uses the same case number for Pyramid Infratech (order dated 15-Jan-2026); the Pyramid PDF remains unresolved. Do not merge these records.
- NAPA/136/PB/2025 — Shrivision Towers; order dated 29-Jan-2026.
- NAPA/125/PB/2025 — Pan Realtors; order dated 22-Jan-2026.
- NAPA/1/PB/2025 — Shree Sai Kripa Marketing; order dated 27-Jan-2026.
- NAPA/137/PB/2025 — Pivotal Infrastructure; order dated 14-Jan-2026. The PDF first page confirms the slash-separated number despite the listing's compact NAPA137PB2025 spelling.

**Media status:** zero local PDF binaries downloaded, zero new verified PDFs, zero SHA-256/LFS objects and zero LFS payload bytes. All seven are official URL-resolved candidates only. Sixteen other unique page-3 records remain metadata-only without a direct PDF URL.

**Copyright control:** the official NAA/GSTAT copyright policy permits accurate reproduction with prominent source acknowledgement but excludes material identified as third-party copyright. The collector now blocks records with `third_party_copyright_review_required=true` unless `third_party_copyright=false`. Seven linked PDFs received a text-layer review with no identified third-party-copyright notice; the actual binary must still be rechecked before archival. Sixty-three other NAA records remain review-gated.

**SETU listing-date reconciliation:** the official SETU Notifications table lists the Montelukast AD/OI/053/2026 extension on 07-Nov-2026, while the matching DGTR PDF is dated 04-Nov-2026 and extends questionnaire responses to 21-Nov-2026. The existing candidate retains the instrument date and now records the separate SETU listing date; no duplicate candidate was created. SETU rows dated 08-Nov and 12-Nov are future-dated at this checkpoint and were not treated as published releases.

The live queue now has 569 unique records (319 direct PDF URLs, 10 candidate-only URLs, 240 with neither). The manifest remains 2,708 records, 2,707 downloaded-status and one pending identity-verification record, declaring 1,816,515,074 bytes. No subject/year catalogue is complete; original Acts and amendment histories, year-wise Finance Acts/Bills, GST/CBIC instruments, treaties, annual forms/schemas and substantive SC/HC/ITAT/CESTAT/GSTAT decisions remain incomplete.


# GSTAT/NAA page-6 catalogue reconciliation — 8 November 2026, 03:08 IST

Official [Principal Bench GSTAT Anti-Profiteering Final Orders page 6](https://www.naa.gov.in/news.php?cat=2&page=6&pagesize=30) lists 30 historical NAA orders, Nos. 66/2022–37/2022. The page footer reports last update 16-Oct-2026. Live queue comparison found no exact order-number duplicates; all 30 are now represented as metadata-only candidates.

**Page-6 delta**
- 30 historical order candidates added: NAA 66/2022 through NAA 37/2022.
- 2 official direct PDF candidate URLs: NAA 65/2022 (Siva Rama Constructions) and NAA 57/2022 (K D Lite Developers).
- 1 official PDF link returned HTTP 404: NAA 51/2022 (L&T); no unchanged retry is planned.
- 27 records expose detail-page metadata only.
- NAA 65/2022 first-page visual screenshot shows Case No. 65/2022, Date of Order 31.08.2022 and M/s Siva Rama Constructions. This is not raw-binary or parser verification.
- All 30 records remain `third_party_copyright_review_required=true` under the [NAA Copyright Policy](https://www.naa.gov.in/page.php?id=copyright-policy), which permits accurate reproduction with prominent source acknowledgement but excludes third-party-copyright material.

No page-6 PDF binary was downloaded, parsed, hashed or uploaded to LFS. New verified PDFs: 0; new actual LFS bytes: 0. These are catalogue-coverage gains only.

## Income Tax e-Filing FADS guidance coverage

Two distinct HTML-only official guidance pages are now separately indexed: the Form 1 user manual and Form 1 FAQ. The existing Form 3 manual record was enriched to the detailed manual page, and the aggregate guidance record now cross-references the general FADS/ITNS 289 FAQ. No fixed publication dates or direct PDF attachments were exposed. These pages are explanatory guidance, not new legislation; the underlying scheme remains in Chapter IV of the Finance Act, 2026 and Notification 114/2026.

The [Income Tax e-Filing Website Policies](https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies) permit accurate reproduction with acknowledgement subject to third-party exclusions and restrict external linking to the portal without prior permission. The repository is private; the URLs are stored as internal research metadata, not as permission for public external linking.

## Live counts after this metadata update

- Queue: **660 unique records**, zero duplicates.
- Direct PDF URLs: **319**.
- Candidate-only PDF URLs: **36**.
- Neither direct nor candidate PDF URL: **305**.
- Manifest: unchanged at **2,708 records**, **2,707 downloaded-status**, **1 pending identity verification**, **1,816,515,074 manifest-declared bytes**.
- Pending manifest item remains Titanium Dioxide Gazette 277401 (821,868 declared bytes; first-page identity unresolved).

The page-6 and FADS additions do not change the manifest or archived-media totals. GSTAT/NAA case-law coverage remains incomplete; the catalogue still needs page-by-page/year-by-year reconciliation, rights review, official PDF resolution and binary verification.


## 8 November 2026 — DGTR case-page publication-date reconciliation

The SETU [Notifications table](https://setu.dgtr.gov.in/Notifications) now displays 08-11-2026 for four rows: AD/OI/049/2026 (PTOP Formaldehyde Tackifier Resin), AD/OI/046/2026 (T-Shaped Elevator/Lift Solid Guide Rails), AD/OI/057/2026 (Penicillin G) and AD/OI/059/2026 (6-Aminopenicillanic Acid). The case-specific DGTR pages and linked PDFs identify the actual document dates as 05-11-2026 for 049/046 and 04-11-2026 for 057/059. Preserve the later SETU listing date as a separate portal observation; do not overwrite the document date or create a second legal instrument from a duplicate listing.

The official 049 PDF extends questionnaire responses to 22-11-2026; the official 046 PDF extends responses to 28-11-2026 subject to its stated conditional later-period rule. The 057/059 04-Nov clarification PDFs extend responses to 22-11-2026. These are procedural trade-remedy communications, not duty-imposition notifications. The 057/059 candidates were already represented in the last parsed queue. Four DGTR case pages have now been added as priority live seeds so the crawler can reconcile the direct PDFs for 049/046 and deduplicate all four cases.

DGTR website policy still requires prior email permission before reproducing portal material. The new seeds do not grant permission and do not authorize media ingestion. No PDF binary, SHA-256 or LFS object was created in this check. See [the detailed 8-Nov report](reports/2026/11/08/2210Z-live-first-dgtr-case-page-date-reconciliation-and-actions-retry.md).

Source availability in this check: Income Tax e-Filing, CBIC-GST HSNS, GST Council, DGTR case pages/SETU, Supreme Court and ITAT pages were accessible through web research; the CBIC Tax Information Portal timed out. These are web-side observations, not GitHub runner reachability tests. The collector Actions jobs did not allocate a runner.


## Live-first reconciliation — 8 November 2026, 06:35 IST

- No new enacted tax instrument, binding Customs/GST duty notification or new substantive tax-judgment body was confirmed.
- Two 6-Nov DGTR final findings (Medical Examination Rubber Gloves, AD (OI)-38/2025; Untreated Fumed Silica, AD (SSR)-05/2026) were reconciled to exact case pages and first-page text. Both were already queued, remain permission-gated, and are recommendations rather than duty notifications.
- Pentaerythritol extension AD/OI/062/2026 now has one stable queue identity with the direct official PDF URL; one semantic duplicate row was removed. Raw binary verification remains pending.
- NAA/GSTAT page 8 (catalogue last updated 4 November 2026) contains 30 entries. Two were already queued; 28 missing historical order/corrigendum candidates were added. The queue now contains 216 NAA/GSTAT final-order/corrigendum metadata candidates.
- Twenty-seven detail pages expose portal-posted dates; one linked PDF (NAA 02/2022) returned HTTP 404. Posting dates are not order dates. No NAA PDF binary was downloaded.
- Final queue: 717 unique IDs; 319 direct PDF URLs, 47 candidate-only URLs, 351 neither. Manifest unchanged: 2708 records declaring 1816515074 bytes. New verified PDFs: 0; new LFS bytes: 0.
- Actions #859 attempt 2 failed before steps; no runner or collector attempt. Separate hourly automation remains enabled.

Historical coverage is incomplete. Resolve page-8 official order media and rights, then sweep page 9 and continue year/subject catalogue reconciliation.




## 8 November 2026 — NAA detail-page attribution corrected; actual page 10 inventoried

The prior 15/2020–66/2019 batch was misattributed to page 10. Live official pagination establishes that 11 of those records (76/2019–66/2019) are cross-referenced on page 11 (listing footer 14-Aug-2026); the other 19 remain individual official detail-page sources with no page assignment asserted. The four direct official PDF links for orders 70/2019–67/2019 are on page 11.

The actual [page-10 catalogue](https://www.naa.gov.in/news.php?cat=2&page=10&pagesize=30), listing 49/2020–20/2020 and last updated 4-Nov-2026, has now been reconciled. Thirty new metadata candidates were added: 28 official NAA detail pages, one direct official PDF link (NAA 44/2020, first page visually inspected; raw binary not downloaded), and one Nidan third-party link for NAA 20/2020 that returned 404 and was not used. Twenty-five detail-page posting dates were verified; three detail pages did not expose a date. Five detail pages have stale CCI HTML-title metadata, but their body text identifies the NAA order.

Across both NAA batches: 60 metadata candidates; all require item-level third-party-copyright review under the [NAA Copyright Policy](https://www.naa.gov.in/page.php?id=copyright-policy). No PDF binaries were downloaded, hashed or archived; new LFS bytes: 0. Queue: 807 unique records (324 direct PDF URLs, 47 candidate-only URLs, 436 without either). Manifest: 2,708 records declaring 1,816,515,074 bytes, one pending Titanium Dioxide identity record. NAA page 11 still needs orders 65/2019–48/2019 and page 12/earlier pages remain to be reconciled.

**Pipeline gap:** `scripts/queue_official_portal_backfill.py` still does not seed or classify `naa.gov.in`; a dedicated NAA metadata collector is required for automatic continuation.

Correction report: [research/reports/2026/11/08/033100Z-corrected-naa-attribution-and-page10-backfill.md](research/reports/2026/11/08/033100Z-corrected-naa-attribution-and-page10-backfill.md).


## Live NAA pagination recheck — 8 November 2026

The current official NAA/GSTAT Final Orders pagination was re-fetched. Page 10 lists 49/2020–20/2020; page 11 lists 19/2020–70/2019; page 12 lists 69/2019–40/2019; page 13 lists 39/2019–10/2019. This supersedes the 14-Aug-2026 page-11 snapshot that had been used to attribute orders 76/2019–66/2019 to page 11. Orders 76/2019–71/2019 are not present on current pages 10–13 and remain sourced by individual official detail pages without a current page attribution. Order 70/2019 is on page 11; orders 69/2019–66/2019 are on page 12.

Pages 11 and 12 were reconciled against the live queue and manifest. Thirty new metadata-only NAA records were added (19/2020–16/2020 and 65/2019–40/2019); no PDFs were archived. Five official PDF candidate URLs were resolved, 23 official detail pages expose posting dates, and all 30 remain subject to item-level third-party-copyright review. The next catalogue page is page 13 (39/2019–10/2019). Portal posting dates are not order dates.


## 8 November 2026, 10:46 IST — SETU 8-Nov and NAA page-13 update

- Four official SETU-listed DGTR procedural extension letters dated 08-Nov-2026 were added as metadata-only candidates: AD/OI/049/2026, AD/OI/046/2026, AD/OI/057/2026 and AD/OI/059/2026. These are not duty-imposition notifications; exact 08-Nov PDF URLs, document dates and revised deadlines remain unresolved.
- Thirty historical NAA page-13 records (39/2019–10/2019) were added after live queue/manifest/registry dedup. Twenty-eight detail pages and 27 portal-posted dates were checked. No raw PDF was archived; item-level third-party-rights review remains required.
- Four ITAT pronouncement-list leads uploaded 06-Nov were recorded as discovery leads only; no individual judgments were identified.
- Queue: 871 unique records, 0 duplicate IDs; 324 direct PDF URLs, 53 candidate-only PDF URLs, 494 without either. Serialized UTF-8: 3,873,941 bytes; 3,870,021 Unicode code points.
- Manifest unchanged: 2,708 records, 1,816,515,074 declared bytes; 0 new verified PDFs and 0 new LFS bytes.
- Full tree at start: 4,232 entries, not truncated; 2,697 manifest PDF paths all present; 21 extra PDF-named paths (20 samples and one unverified raw Finance Act 2025 Git blob).
- Actions #865 (manual) and #854 (last scheduled) failed before steps; no runner. The separate hourly automation remains active.
- Detailed report: `research/reports/2026/11/08/051634Z-live-first-setu-nov8-naa-page13-backfill.md`.


## Live-tree reconciliation — 9 November 2026, 11:04 UTC

The full recursive main tree was fetched before the documentation updates: tree SHA `93ad54e1da4d9ab46930af39897b7152c6d87581`, 4,272 entries, not truncated. The current queue/manifest blob SHAs at that snapshot were `b77d91577d043d2745f5db5b91ec50e3460b9a9b` and `3f389eb1327888cea12e2c3be9ae41f119cf7ae6`. Their 3.96 MB / 5.24 MB content responses were empty in the authenticated connector. Counts below are carried forward from the last complete checkpoint and confirmed unchanged by the intervening 10:32 UTC commit diff; a complete JSON parse is not claimed.

- Queue: 888 unique records, zero duplicate IDs; 338 direct PDF URLs; 58 candidate URLs (53 candidate-only); 497 with no PDF URL.
- Manifest: 2,708 records; 2,707 downloaded-status; 1 pending identity verification; 2,697 PDF-path records; 1,816,515,074 total declared bytes and 1,811,249,274 PDF-path declared bytes. These are manifest claims.
- Tree: 2,718 PDF-named paths; 2,451 pointer-sized LFS blobs (321,223 bytes of pointer text); 267 ordinary-Git PDF blobs totalling 258,143,183 bytes. Twenty-one PDF-named paths remain outside the manifest PDF-path count. The pointer-text total is not LFS payload size; manifest-declared LFS bytes are not a fresh payload/hash audit.
- Notification 121/2026 pointer OID/size: `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` / 421,278 bytes. DGIT(Systems) Notification 3 of 2026 pointer OID/size: `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` / 929,515 bytes. These match previously reconciled manifest values; neither payload was re-downloaded and neither was requeued.
- The unmanifested Finance Act 2025 path remains a 132-byte LFS pointer declaring 1,280,178 payload bytes. Its binary, identity and manifest association remain unverified.

### New-release and historical delta

- New confirmed tax-law releases since the 10:28:41 UTC portal checkpoint: zero; new queue IDs: zero; new verified PDFs: zero; actual LFS bytes added: zero.
- Income Tax e-Filing and CBIC-GST pages responded in web research; their latest dated visible items were already represented. ITAT's latest visible uploads were dated 06-Nov and consisted of pronouncement/cause-list material; no individual order body was verified. Web access does not establish Actions-runner reachability.
- An official Meghalaya Gazette republication of the Central Finance Act, 2010 (Act 14 of 2010) was identified at `https://megpolice.gov.in/sites/default/files/Meghalaya_Finance_Act_2010.pdf`. The Gazette of Meghalaya first page says the Act was republished for general information; the document contains sections 1–87 and schedules through the Twelfth Schedule. It is not the original Gazette of India issue. Site terms and raw binary/hash were not verified, so this remains a historical source lead, not an archived document or a confirmed queue change.
- The current manifest summary at 10:29:17 UTC records zero attempts, zero new files, zero bytes and zero failures; this is not an Actions result.

### Actions execution status

Latest inspectable manual run #909 failed before visible steps; job-log retrieval returned 404 `BlobNotFound`. Scheduled run #903 and manual run #908 attempt 2 also failed before visible steps with missing log blobs. No collector attempt or runner-side source test occurred. The workflow YAML still declares discovery-first hourly cron `21 * * * *` UTC. No coverage family/year sweep is complete; all historical gaps above remain open.

Detailed evidence: [9 November 2026 11:04 UTC live-first release and historical-source audit](reports/2026/11/09/20261109T1104Z-live-first-release-and-finance-act-2010-republication-audit.md).


## 13 November 2026 16:14 UTC — live-first source and archive coverage audit

This checkpoint is a source-discovery and repository-state audit, **not a claim of complete coverage**.

### Current inventory and media state

- Live main at audit start: `3548ee2184e9cf36eafa6206476418f7a74e212d`; tree contained 4,367 entries and 2,724 PDF-named paths.
- Queue: 905 records, 905 unique IDs, no duplicate IDs; 355 direct PDF URLs, 58 candidate PDF URLs (53 candidate-only), 497 with neither a direct nor candidate PDF URL. The top-level `queue_without_any_pdf_url_count` alias is stale (496); the nested integrity recount and live document recount both give 497. A queue update attempt failed at the HTTP/2 transport layer and a fresh read confirmed that no queue commit occurred.
- Manifest: 2,714 records, 2,712 unique document IDs, 2,713 downloaded-status records, 1 pending identity verification, 2,703 PDF-path records; 1,819,848,171 total declared bytes (1,819,026,303 downloaded-status bytes; 821,868 pending bytes). These are manifest declarations.
- Tree/LFS crosswalk: 2,457 pointer-sized PDF blobs totalling 322,010 bytes of pointer text; 2,436 matched to manifest records; 21 unmanifested pointer paths (one Finance Act 2025 official path and 20 sample paths). There are 267 ordinary-Git PDF blobs totalling 258,143,183 bytes. Manifest-declared matched LFS payload is 1,556,439,188 bytes. Pointer-text bytes are not payload bytes; a full LFS payload rehash was not performed.
- New verified PDFs and actual LFS bytes added in this checkpoint: **0 / 0**. The latest manifest ingestion summary at 15:35:06Z records 0 attempts, 0 new files, 0 bytes and 0 failures; it also records 787 permission skips and 9 item retry-cooldown skips.

### New official release discovery

No new binding income-tax/CBIC/GST Council instrument, DTAA/TIEA/protocol or substantive tax judgment body was verified in the 14:20:18–16:14:30 UTC window. Four new DGTR SETU rows were identified, but remain **discovered, not queued** because the queue update did not commit:

- AD/OI/055/2026 — 13-Nov extension/clarification row, Internally Grooved Copper Tubes and Pipes.
- AD/SSR/011/2026 — 13-Nov extension/clarification row, Toluene Di-Isocyanate.
- AD/OI/079/2026 — 11-Nov post-initiation intimation row, Aluminium Extrusion Profiles.
- AD/OI/063/2026 — 12-Nov extension/clarification row, Isopropyl Alcohol.

These are procedural customs trade-remedy notices, not operative duty-imposition instruments. Exact new PDF URLs and document contents were not exposed on the current case pages. DGTR's website policy requires prior email permission before reproduction; no reproduction was attempted. Three 13-Nov DGTR e-mail-update PDFs (Acetone, HRC and Phenol) and the 12-Nov IGT/TDI case-page letters are already represented in the queue. SETU rows dated 14/15-Nov were future-dated and excluded.

### Source coverage and blockers

- Income Tax e-Filing responded; latest dated visible items remain Notifications 141/2026 (06-Nov) and 139/2026 (03-Nov), already represented/downloaded. The 27-Oct Seventh Amendment Rules item is a proposal, not enacted law.
- CBIC-GST responded; visible HSNS notification/advisory items were already represented. CBIC Tax Information Portal direct catalogue open timed out; Circulars 265/11/2026-GST and 266/12/2026-GST remain metadata-only candidates without verified binary media.
- GST Council responded; 57th Meeting recommendations and FAQs dated 08-Oct remain the latest substantive release visible. Recommendations are nonbinding until implemented by operative instruments.
- DGTR and SETU responded. New SETU rows remain metadata-only and permission-gated.
- eGazette search results responded through 12-Nov, but direct open timed out; the prior runner `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved. No TLS verification was disabled.
- Supreme Court latest-orders page responded; the latest visible Rita Tikku order had no established tax nexus. ITAT search results exposed 13-Nov pronouncement/cause lists, but direct open timed out and no individual order body was verified.
- India Code direct open was not accessible through the web reader; MEA treaty database returned HTTP 403. CESTAT remains CAPTCHA-gated in the prior observation; GSTAT has a prior strict-TLS certificate-chain failure. No bypass was attempted.
- Web-reader responses do not establish Actions-runner reachability. Actions run #939 attempt 7 failed before visible steps (0 steps; log retrieval 404 `BlobNotFound`), so no runner-side source probe occurred.

### High-value catalogue gaps remain open

1. Original/as-enacted Income-tax Act, 1961 and full amendment-by-amendment history; original text, commencement and version history for Income-tax Act, 2025.
2. Finance Acts, Finance Bills and memoranda by year, with enacted Acts separated from Bills/explanatory documents. The unmanifested Finance Act 2025 pointer (132-byte Git LFS pointer text declaring 1,280,178 payload bytes) still requires identity/hash/manifest reconciliation.
3. Income-tax Rules, 1962 and 2026, amending notifications and corrigenda; annual forms, instructions, FAQs, schemas and validation rules.
4. CGST/IGST/UTGST and Compensation Acts with post-2017 amendments; CBIC notifications, circulars, orders, forms and validation materials.
5. DTAAs, TIEAs, protocols and MoUs with version/effective-date histories.
6. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders. Pronouncement lists, cause lists and HTML viewer shells are not decision bodies.

Subject/year catalogues remain unreconciled; coverage is **incomplete**. Full evidence: [13 November 2026 16:14 UTC live-first release and Actions audit](reports/2026/11/13/20261113T161430Z-live-first-official-release-and-actions-audit.md).


---

# Live-first source coverage update — 14 November 2026, 17:09:25 UTC

## Current release sweep

The source sweep from 16:20:42 to 17:09:25 UTC verified **zero new binding tax instruments, zero new dated legal-guidance versions, zero new substantive tax decision bodies, and zero new queue IDs**. No subject/year catalogue is complete.

- Income Tax e-Filing Latest News: latest dated statutory entries remain Notification 141/2026 (04-Nov instrument, listed 06-Nov) and Notification 139/2026 (30-Oct instrument, listed 03-Nov). The 27-Oct Seventh Amendment Rules item remains a proposal. https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC-GST homepage: visible HSNS Notifications 03/2026, 02/2026, 01/2026, HSNS Act 35/2025 and Advisory 09/2026 are already represented. https://cbic-gst.gov.in/
- CBIC Tax Information Portal: latest visible update remains 10/2026-Central Tax (Rate), 28-Oct-2026; direct open returned 502. https://taxinformation.cbic.gov.in/
- GST Council press-release index: latest substantive release remains 57th Meeting recommendations dated 08-Oct-2026; recommendations are nonbinding until implemented by operative instruments. https://gstcouncil.gov.in/press-release
- eGazette official index: visible 14-Nov extraordinary entries are BIS/Railways/MoRTH/TRAI/administrative matters; weekly issues 277905–277907 remain multi-ministry and unclassified. The 13-Nov Ministry of Finance IDs 277892, 277893 and 277899 remain queued metadata-only. Direct official PDF first-page verification was unavailable. https://egazette.gov.in/
- Supreme Court/ITAT/CESTAT checks surfaced no new signed substantive tax decision body. ITAT cause lists and CESTAT display boards are not judgments; CESTAT final-order search remains CAPTCHA-gated.

## Live queue/archive figures

- Queue: 934 records, 934 unique IDs, no duplicates; 360 direct URLs, 79 candidate URLs (74 candidate-only), 500 with no direct or candidate URL.
- Manifest: 2,714 records, 2,712 unique IDs, 2 duplicates; 2,713 downloaded-status records and 1 pending identity record; 2,703 PDF paths and 11 non-PDF schema records; 1,819,848,171 declared bytes.
- Stored 16:21:34 UTC run summary: 0 attempts, 0 new files, 0 bytes downloaded/archived, 0 collector failures; 816 permission skips and 9 item retry-cooldown skips.
- New verified PDF binaries: 0; actual LFS payload bytes added: 0.
- Notification 121/2026 and Notification 3 of 2026 remain downloaded/media-verified in the live manifest and were not requeued; no fresh payload rehash was performed.
- Last documented tree audit (16:14 UTC) recorded 4,377 entries, 2,724 PDF paths, 2,457 LFS pointer texts, 2,436 manifest-matched pointers, 267 ordinary-Git PDFs and 21 unmatched pointer paths. Full LFS payload rehash remains outstanding. The recursive tree could not be independently re-enumerated through the exposed authenticated connector in this pass.

## Operational blockers

- Latest recorded Actions run #944 attempt 3 failed before visible steps; no runner allocated; logs returned 404 BlobNotFound. It produced no collector attempts or runner-side source probes. https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43603825248
- eGazette direct PDF retrieval remains unavailable; the prior strict-TLS certificate-verification failure remains unresolved. TLS verification was not disabled.
- CBIC Tax Information Portal direct open returned 502; no runner test.
- Latest portal refresh reported four GSTAT TLS handshake failures; no bypass or retry evasion.
- www.incometaxindia.gov.in remains under manual HTTP 403 cooldown until 2026-11-15T04:20:21Z after 11 prior failures; no retry made.
- MEA treaty database prior HTTP 403 remains unresolved. CESTAT final-order search remains CAPTCHA-gated.

Historical coverage remains incomplete: original as-enacted Income-tax Act 1961 and its amendment history; year-wise Finance Acts/Bills/memoranda (especially 2009–2014 and complete Finance Act 2010); Income-tax Rules 1962 amendment chain; GST Act/Rules amendment chains; treaties/protocols; signed substantive tax decisions; and unmatched LFS pointer/payload verification.

Detailed pass record: `research/reports/2026/11/14/20261114T170925Z-live-first-tax-law-sweep.md`.


## Live-first checkpoint — 16 November 2026, 00:35 IST

- Release sweep window: 15-Nov 18:24–19:07 UTC. No new in-scope binding instrument, dated statutory-guidance version, substantive signed tax judgment body, queue ID or verified PDF was surfaced by the official listings checked.
- Live queue: 941 records / 941 unique IDs; 365 direct PDF URLs, 83 candidate-PDF URL records (75 candidate-only), 501 without direct or candidate PDF URL.
- Live manifest: 2,714 records / 2,712 unique IDs; 2,713 downloaded, 1 pending identity verification; 1,819,848,171 declared bytes.
- Current tree: 2,724 PDF paths; 2,457 LFS pointer files, 2,436 manifest matches, 21 unmatched; 267 ordinary Git PDF blobs (258,143,183 bytes). Detailed media evidence remains 33 records / 36,369,157 bytes. No full LFS payload rehash was performed.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded; their current pointer OIDs/sizes match manifest records. No requeue.
- Official web surfaces that worked: Income Tax e-Filing/latest-news and Notifications 139/141 PDFs; CBIC-GST home/HSNS PDF; GST Council press-release catalogue; India Code Income-tax Act 1961 PDF. eGazette homepage and direct weekly PDFs 277905–277907 timed out/inaccessible; CBIC Tax Information Portal timed out. These are web-reader results, not runner tests.
- Actions #955 and #956 failed with no visible steps and 404 BlobNotFound log retrieval; the underlying startup cause is not exposed. The latest manifest collector summary records 0 attempts, 0 new PDFs, 0 bytes and 0 download failures, alongside 823 permission skips and 10 item retry-cooldown skips.
- The 1961 Act India Code PDF is a later amended compilation (footnotes through at least Act 7 of 2019), not the original as-enacted text; exact cutoff and reuse terms remain unresolved.
- Full coverage is not established. See [the detailed live-first report](reports/2026/11/15/20261115T190518Z-live-first-official-release-and-archive-audit.md).

## 18-Nov-2026 08:06 UTC coverage checkpoint

This is a live evidence checkpoint, **not a coverage-complete declaration**.

### Live counts and media status

- Queue: **983 records / 983 unique IDs** after the 18-Nov live-first discovery update.
- Queue URL inventory: 367 direct PDF URLs; 102 candidate PDF URLs (97 candidate-only); 616 records have no direct PDF URL; 519 have neither a direct nor candidate PDF URL.
- Manifest: **2,715 records / 2,713 unique IDs**; 2,714 marked downloaded; 1 pending identity verification; **1,820,048,742 declared bytes**.
- New verified PDFs this run: **0**. New LFS payload bytes this run: **0**. No media ingestion was run by this research pass.
- Current LFS pointer text for Notification 121/2026 matches manifest OID and size (421,278 bytes); Notification 3 of 2026 also matches (929,515 bytes). Both remain downloaded and were not requeued.

### New catalogue entries

- **Current releases:** Supreme Court Rajasthan Metals customs-order listing (order 17-Nov-2026; listing uploaded 18-Nov; order body unresolved); DGTR Counterbalance Forklifts procedural notice (17-Nov-2026; prior reproduction permission required); FADS 2026 Form 3 online-only availability (no dated form version or public blank PDF).
- **Historical:** Delhi High Court W.P.(C) 11126/2025 judgment (28-Apr-2026; AIFTA preferential customs duty, Rules of Origin, CAROTAR and Customs Act s.28DA; prior reproduction permission required); original Income-tax Rules 1962 promulgation target S.O. 969(E) (26-Mar-1962; original Gazette binary not located).
- The DGTR 18-Nov interested-parties list was screened but excluded as a non-operative party list, not a tariff instrument or substantive order.

### Evidence limits and unresolved gaps

- Latest repository integrity result (18-Nov 05:41:47 UTC): 2,506 LFS-tracked files; 2,449 archive files on disk; 80 hash-checked; full hash audit false; 1 pending manifest file on disk; 1 Finance Act 2025 alias on disk without a manifest path; 278 archived documents not indexed.
- Last full tree snapshot (18-Nov 01:40:02 UTC): 2,725 PDF paths; 2,458 LFS pointer texts (322,141 Git pointer-text bytes); 267 ordinary Git PDF paths (258,143,183 bytes); 21 unmatched LFS pointer paths. Pointer text size is not LFS payload size. No archive-wide LFS payload rehash was performed.
- The last snapshot's purported tree SHA equals its commit SHA and is not accepted as a verified Git tree SHA. The current recursive tree could not be fetched through the private-repository connector; current queue and manifest blobs were fetched and verified separately.
- eGazette remains unavailable through the official host and has prior TLS certificate verification failures in Actions. No TLS verification was disabled. Exact alternate official PDFs for pending Gazette candidates were not found. CBIC Tax Information Portal and ITAT judicial page timed out; CESTAT remained CAPTCHA-gated; GSTAT has prior runner-side SSL handshake failures.
- DGTR and Delhi High Court PDF candidates remain permission-held. SCI viewer did not expose a PDF binary. No archive status is claimed for any of these candidates.

### Coverage work still required

1. Original as-enacted Income-tax Act 1961 and full amendment/commencement history; do not substitute the consolidated India Code text.
2. Original Income-tax Rules 1962 (S.O. 969(E)) and complete Rules 1962/2026 amendment and corrigenda history.
3. Finance Acts, Bills and memoranda by year, with enacted law and explanatory/bill material kept distinct.
4. CGST, IGST, UTGST and Compensation Acts and all post-2017 amendments; CBIC Rules, notifications, circulars, orders and forms/schema/validation material.
5. Treaty, DTAA, TIEA, protocol and MoU inventory with versions and effective dates.
6. Substantive SC, HC, ITAT, CESTAT and GSTAT decisions/orders, searchable by subject and year.
7. Resolve 21 unmatched LFS pointer paths, index 278 archived documents, reconcile the pending manifest file and unmanifested Finance Act 2025 alias, and complete a full LFS payload hash audit.

**No subject/year catalogue family is declared complete.**


### 18-Nov-2026 integrity alias clarification

A read-only comparison of live manifest entries and Git LFS pointer text resolved the two duplicate manifest IDs and the Finance Act 2025 alias:

- `tree-5a319ea84870e380` occurs at two legacy `archive/colab-v2.2` paths. Both records have the same title prefix, SHA-256 `5a319ea84870e380d4a40c13c1144d90e6e7c7565464553eb0cc0112f790312d` and size **329,260 bytes**.
- `tree-62e34ef5e8c82fcd` occurs at two legacy `archive/colab-v2.2` paths. Both records have the same title prefix, SHA-256 `62e34ef5e8c82fcd12342cfd0aa28ed723aa90a141620117dff7017962ab2cda` and size **169,428 bytes**.
- The unmanifested Finance Act 2025 alias path `documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf` has the exact same Git LFS pointer OID and size as the canonical manifest path `finance-act-2025-enacted-gazette-6eb45d58a185.pdf`: SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`, size **1,280,178 bytes**. It is a duplicate path alias, not a separately verified document or additional payload.
- The Titanium Dioxide Gazette candidate has a Git LFS pointer with OID `0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84`, size **821,868 bytes**, but its manifest status remains pending identity verification. It is not counted as downloaded/verified.

These are pointer/path reconciliations only. No LFS payload was materialized or rehashed in this pass, no alias was deleted, and no manifest status was changed.

### 18-Nov-2026 11:15 UTC — current-release candidate reconciliation

- No new in-scope tax-law publication was verified in the 10:04–11:15 UTC discovery window. The 16-Nov eGazette items below are carry-forward catalogue reconciliations, not new publications in this window.
- Gazette ID CG-DL-E-16112026-277959 now has an exact official PDF URL and parsed official text identifying Notifications 57/2026 and 58/2026-Central Excise. The queue records the Copyright Act 1957 section 52(1)(q)(i) Official Gazette exception for these notifications, while retaining raw-binary validation as pending. No `%PDF-` signature, actual byte count, SHA-256 or LFS payload was verified; this is **not archived coverage**.
- Gazette ID CG-DL-E-16112026-277958 (Ministry of Finance, “Appointment of Common Adjudication Authority”) is a listing-only metadata candidate. It remains unclassified because the exact PDF, statutory basis and tax/customs scope are unresolved.
- Queue now has 986 unique records and zero duplicate IDs. The manifest remains 2,715 records, 2,714 downloaded and one pending; declared bytes remain 1,820,048,742. No new PDF was verified and no LFS bytes were added.
- Existing historical gaps remain unchanged. No subject/year family is complete, and the 21 unmatched pointer paths, 278 unindexed archived documents, pending manifest file/Finance Act 2025 alias and full LFS payload hash audit remain open.


---

## 19-Nov-2026 01:33 IST — current-release and media checkpoint

### New official discovery

The official eGazette Recent Extra Ordinary Gazettes listing surfaced Gazette ID `CG-DL-E-18112026-278035`, titled “Corrigenda to CGST Amendment rules 2026 dated 26 October 2026”, issued and published 18-Nov-2026 by the Ministry of Finance, Department of Revenue, GST Policy Wing, CBIC. The listing displays 0.73 MB. No direct PDF URL, instrument number, operative text or effective date was verified; the entry remains a metadata-only candidate. Do not infer a verified PDF or legal effect from the listing.

No new CBDT statutory update was surfaced beyond Notification 141/2026 (dated 04-Nov; portal update 06-Nov) and Notification 139/2026 (dated 30-Oct; portal update 03-Nov). CBIC's official Tax Information Portal currently surfaces the 28-Oct batch. The GST Council press-release catalogue still lists the 57th-meeting recommendations dated 08-Oct; recommendations remain nonbinding until implemented by operative instruments.

The ten Supreme Court tax/customs/GST/excise order listings added in the 18-Nov 13:56 UTC check remain the latest tax-title matches. No new tax-title order was found after the 18:23:57 IST Joint Commissioner of Income Tax v. Ashok Kumar Manish Kumar HUF listing. Delhi High Court's latest 18-Nov judgment list showed no new tax decision; ITAT notice-board results were cause/pronouncement lists, not signed orders.

### Queue, manifest and LFS evidence

- Queue: 997 records / 997 unique / 0 duplicates; 4,389,169 bytes; 369 direct PDF URLs; 97 candidate-only URLs; 530 without a direct or candidate URL (last embedded integrity audit 18-Nov 18:43:20 UTC).
- Manifest: 2,715 records / 2,713 unique; 2,714 downloaded-status records; 1 pending identity record; 1,820,048,742 declared bytes (last reconciled document count, unchanged by the latest metadata-only manifest update).
- Current tree: 4,429 entries; 2,726 PDF paths; 2,459 LFS pointer texts (322,272 Git-tree bytes); 267 ordinary-Git PDF blobs (258,143,183 bytes). Pointer-text bytes are not LFS payload bytes.
- New verified PDFs: 0. Actual LFS payload bytes added: 0. Full LFS payload rehash: not performed.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 pointer OIDs/sizes still match the manifest; neither was requeued.

### Operational blockers

Actions #977 attempt 4 failed before the first visible step; job 135097282130 had no steps and its log endpoint returned 404 `BlobNotFound`. The collector made zero attempts. No host was runner-tested. eGazette strict-TLS runner failure remains unresolved; TLS verification was not bypassed. The separate hourly task remains enabled.

Historical coverage remains incomplete: original/as-enacted Income-tax Act 1961 and amendment/commencement chain; original S.O. 969(E) Income-tax Rules 1962 and full amendment chain; year-wise Finance Acts/Bills/memoranda; Income-tax Rules 2026; GST Acts/Rules and amendments; treaties/protocols; substantive signed tax decisions; 21 unmatched LFS pointer paths; 278 unindexed archived documents; and full LFS payload hash reconciliation. No subject/year family is complete.

Detailed record: [19-Nov live-first report](reports/2026/11/19/20261119T0133IST-live-first-gazette-corrigendum-and-runner-audit.md).


---

# Coverage audit — 19-Nov-2026 12:42 IST (live-first run and integrity correction)

## New-release delta

No new official tax-law publication was confirmed after the 19-Nov 01:33 IST checkpoint. Gazette ID `CG-DL-E-18112026-278035`, “Corrigenda to CGST Amendment rules 2026 dated 26 October 2026”, remains a carry-forward metadata-only candidate. The official eGazette listing shows issue/publication date 18-Nov-2026 and 0.73 MB; the direct official PDF, instrument number, operative text and effective date remain unverified. Do not count it as archived media or assume its queue membership.

No new dated CBDT item surfaced beyond Notification 141/2026 (dated 04-Nov; displayed 06-Nov) and Notification 139/2026 (dated 30-Oct; displayed 03-Nov). No new CBIC/Council/treaty instrument or substantive tax judgment was verified in this window. ITAT search results were cause/pronouncement lists; CESTAT's latest surfaced Order Nos. 156 and 157 were uploaded 17-Nov and were not established as substantive tax decisions.

## Current inventory and media

- Queue: 997 entries in the 06:59:23 UTC manifest summary; 0 attempted and 997 remaining. Last full queue integrity snapshot: 997 unique IDs, 0 duplicates. Current queue blob: `9aad68ac1db1958235f66c1d765ddd0a8b0419a6`.
- Manifest: 2,715 records / 2,714 downloaded / 1 pending; 1,820,048,742 total declared bytes. Current manifest blob: `0feef7a7848ce955aea8e662be69b02f1357c828`. The intervening manifest commits changed timestamps, run-summary and cooldown metadata, not document records. Declared bytes are not a fresh remote payload sum.
- Live tree: 4,431 entries; 2,726 PDF paths; 2,459 LFS pointer-text PDFs (322,272 Git-tree bytes); 267 ordinary Git PDFs (258,143,183 bytes). No new verified PDF or LFS payload byte was added in this run.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 pointer OIDs/sizes remain consistent with the previously verified manifest records. Neither was requeued or re-downloaded.

## Integrity report interpretation

The local `eval/results/integrity.json` at 2026-11-19T06:59:48Z reports 2,715 downloaded manifest records, `hash_checked=2715`, `full_hash=true`, 2,507 LFS-tracked paths and 0 pointer-only document files in that checkout. The inspected `neurotrom/integrity.py` confirms that full mode hashes every downloaded manifest record present locally and compares SHA-256. This is a meaningful local manifest-record rehash, not an archive-wide verification of unmanifested pointers, source rights or first-page identity for every record. The `on_disk=2450` count is limited to the `documents/official/` subtree, not the total manifest count.

The report remains `warn` and identifies:
- 278 downloaded documents not yet in the search index (2,442 indexed; 0 stale).
- One pending manifest file: the Titanium Dioxide ADD Gazette 277401 candidate (821,868 declared bytes; identity remains pending).
- One on-disk PDF with no manifest path: the Finance Act 2025 official-Gazette PDF.
- The 21 unmatched LFS pointer paths identified by the prior pointer crosswalk remain unresolved; the local full-hash run does not close that gap.

## Actions and source blockers

Run [#979](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44452713977) failed on attempts 1–4 before runner allocation. All four jobs had runner_id=0 and zero steps; log retrieval returned 404 `BlobNotFound`. Attempt 4 was retried and failed identically. No collector code, source tests, downloads or LFS writes occurred.

Income Tax e-Filing and CBIC-GST web surfaces responded; eGazette listing metadata was visible but direct PDF retrieval failed in the research reader and the prior runner TLS certificate-verification failure remains unresolved. The last repository-recorded portal probe checked 60 pages, queued 0 new candidates, enriched 1 existing metadata candidate and recorded 6 index failures: legacy Income Tax RSS HTTP 403, four GSTAT TLS handshake failures and a DGTR contact-page timeout. The manual cooldown for `www.incometaxindia.gov.in` remains active until 2026-11-19T18:43:20Z. No cooldown was bypassed.

## Highest-value unreconciled coverage

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement/savings chain.
2. Income-tax Act 2025 commencement and amendment history.
3. Year-wise enacted Finance Acts and original Gazette texts; Bills and memoranda remain separately classified and terms review is pending for the 2011–2014 tranche.
4. Income-tax Rules 1962/2026, amending notifications/corrigenda, annual forms, instructions, FAQs, schemas and validation rules.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts and CBIC Rules, notifications, circulars, orders and corrigenda.
6. DTAA/TIEA/MoU texts and protocols with signature, notification and entry-into-force dates.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments and orders, not cause lists.
8. Reconcile 21 unmatched LFS pointers, the unmanifested Finance Act 2025 PDF, the pending Titanium Dioxide candidate and 278 search-index gaps.

No subject/year catalogue family is complete. Detailed evidence: [19-Nov live-first run report](reports/2026/11/19/20261119T0712Z-live-first-no-new-release-actions-runner-integrity.md).


## Live-first checkpoint — 20 November 2026, 02:54 IST

**Discovery window:** 19-Nov-2026 20:47:40–21:08:04 UTC. **Report:** [20261119T210804Z live-first tax-law release sweep](reports/2026/11/19/20261119T210804Z-live-first-tax-law-release-sweep.md).

- Three new official Gazette candidates were added idempotently: Gazette 278064 (CBDT Notification No. 148/2026, S.O. 6290(E), text identity and deemed effective date 01-Apr-2023 confirmed from official PDF text extraction, raw binary not verified); Gazette 278059 and 278062 (official index-only, still unclassified). Existing Gazette 278058 remains queued and was not duplicated.
- Current queue: 1,015 records, 1,015 unique IDs, 0 duplicates; 370 direct PDF URLs, 103 candidate PDF URLs, 98 candidate-only URLs, 547 records without either URL.
- Current manifest: 2,716 records, 2,714 unique IDs, 2,715 downloaded, 1 pending identity verification; 1,820,669,294 total manifest-declared bytes, of which 1,819,847,426 are on downloaded-status records and 821,868 belong to the pending record.
- New verified PDF binaries: 0. Actual LFS payload bytes added: 0. Manifest and PDF/LFS objects were not changed.
- Last full tree snapshot remains 19-Nov-2026 17:06:48 UTC and is stale relative to current main. It recorded 2,726 PDF paths, 2,459 LFS pointer-text paths and 21 unmatched LFS pointer paths; no archive-wide LFS payload re-hash was performed. Do not treat pointer-text sizes or manifest-declared sizes as fresh payload verification.
- Source checks were web-reader/search only; no runner-side host tests occurred. eGazette strict-TLS retrieval remains unresolved; legacy Income Tax host 403 cooldown remains active until 20-Nov-2026 19:43:12 UTC; prior GSTAT TLS handshake failures and CESTAT CAPTCHA gating remain.
- Historical coverage remains **incomplete**: subject/year catalogues are not reconciled; original/as-enacted Income-tax Act 1961 and 2025 texts and amendment chains, Finance Acts/Bills by year, Income-tax Rules 1962/2026, post-2017 GST legislation/instruments, treaty protocols, substantive tribunal/court decisions, annual forms/schemas and 21 unmatched pointer paths remain open.

This checkpoint is a live manifest/queue reconciliation, not a declaration of complete coverage. Current main at checkpoint start was `ca7a4046d2725691f6454a84f233d4c0eb5c1be0`; no current recursive tree SHA is claimed.


## Live-first checkpoint — 21-Nov-2026 08:55 IST / 03:25:23Z

Four official Income Tax Department PDF sources were newly resolved and text-identity checked in this research pass: CBDT Notifications 142/2026 (S.O. 6239(E)), 143/2026 (S.O. 6240(E)) and 144 of 2026-CBDT (S.O. 6241(E)) are instrument-dated 16-Nov-2026; the FAST-DS Supplementary FAQ filename/title carries 20.11.2026 as document date. Separate publication dates for 143/144/FAQ were not verified; 142's existing Gazette 277953 metadata candidate is retained but its direct Gazette PDF timed out. The first three are delegated-legislation notifications with different applicability periods; the FAST-DS document is explanatory FAQ guidance, not an amendment. The 142/2026 metadata-only Gazette 277953 candidate is staged for enrichment; 143/2026, 144/2026 and the FAQ are staged as three new candidates in the live-first portal crawler. These are **not yet persisted in the live queue** because Actions failed before runner allocation.

The Department-hosted PDF text is identity-matched, but the raw binary has not been downloaded or validated. The legacy host's all-rights-reserved terms remain unresolved, so all four candidates are held with `terms_review_pending`; no media is archived on this basis. The eGazette direct endpoint timed out, and its prior strict-TLS runner failure remains unresolved. CBIC Tax Information Portal retrieval also timed out. GST Council's official press-release page responded and lists 08-Oct-2026 recommendations of the 57th meeting; recommendations remain nonbinding until implemented by an operative instrument.

The live queue and manifest blobs remain unchanged from the prior parsed snapshots. Last parsed queue: 1,018 records / 1,018 unique / 0 duplicates; 373 direct URLs, 103 candidate URLs (98 candidate-only), 547 without URL. Last parsed manifest: 2,716 records / 2,714 unique / 2 duplicates; 2,715 downloaded, 1 pending; 1,820,669,294 manifest-declared bytes. The oversized JSON files were not freshly parsed in this checkpoint. New verified PDF binaries: 0; actual LFS payload bytes added: 0.

Actions #990, #991 and #992 failed before runner allocation, with `runner_id=0` and zero steps; no collector, host tests or historical media batch ran. Historical coverage remains incomplete. Unreconciled priorities remain the original/as-enacted Income-tax Act 1961 and amendment chain, Income-tax Act 2025 commencement history, original Income-tax Rules 1962 and the 2026 Rules chain, year-wise Finance Acts/Bills/memoranda, post-2017 GST legislation and CBIC instruments, treaty protocols, substantive signed tax judgments/orders, 21 unmatched LFS pointers, the unmanifested Finance Act 2025 PDF, pending Titanium Dioxide 277401 and 278 unindexed records.

Report: [Live-first release discovery and runner-allocation blocker](reports/2026/11/21/20261121T032523Z-live-first-income-tax-releases-runner-allocation-blocker.md). No subject/year catalogue family is complete.


## Supplemental historical catalogue check — 21-Nov-2026 09:00 IST

The official e-Filing downloads catalogue exposes AY 2026-27 ITR-1 through ITR-7 utilities, schemas, schema-change documents and validation PDFs. The ITR-2 Validation Rules PDF is version 1.0 dated 26-May-2026 (51 pages); the ITR-2 Schema Change Document is version 1.2 dated 13-Aug-2026 (5 pages, revisions 1.0/1.1/1.2 dated 26-May/26-Jun/13-Aug). The ITR-2 utility v1.5 was released 12-Nov-2026 but is a ZIP utility, not a PDF legal publication. Earlier audit evidence says the ITR-1–7 validation PDFs are already represented in the manifest and ten schema/validation pointers remain to be materialized and identity-checked; do not requeue these two without a fresh manifest/pointer match. Both e-Filing downloads pages are already in the crawler's live seed list. No raw binary or LFS payload was verified in this cross-check.

The Income Tax Department's official Act 2025, Rules 2026, Forms 2026, Act 1961, Rules 1962, Finance Acts, Finance Bills and DTAA catalogue pages were checked. The Act/Rules/Forms/Finance/Treaty pages responded but their dynamic document lists were not visible to the web reader; the Rules 1962 page returned 403. Historical coverage remains incomplete.

# Live-first release checkpoint — 25 November 2026, 19:08 IST

This checkpoint stages five newly discovered metadata candidates: CBDT Notifications 151/2026 and 152/2026; CBIC Notification 96/2026-Customs (N.T.); eGazette Ministry of Finance item 278149 pending instrument/scope identity; and the Delhi High Court Sterlite Power W.P.(C) 2966/2024 connected GST corporate-guarantee judgment. Exact candidate records are in [the queue-addendum shard](download-queue-addenda/2026-11-25-1338Z-live-first-new-release-candidates.json). The shard is staged but has not been merged into the authoritative queue because the 3,988,111-byte queue file is unreadable through the current GitHub file connector; do not treat these candidates as authoritative queue count additions.

- Official eGazette recent listing showed Ministry of Finance items 278150 (section 536 CBDT notification), 278152 (tariff value notification) and 278149 (alkaloid-import notification) published 24-Nov-2026. Direct PDF reader retrieval failed; binaries remain unverified.
- No new verified PDF binary, manifest record or LFS payload bytes were added. New verified PDFs = 0; actual LFS bytes = 0.
- Existing queue and manifest blob SHAs remain unchanged from the prior live checkpoint. Queue remains 1,038 unique / 0 duplicates; manifest remains 2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending. Declared bytes remain 1,819,847,426 total / 1,819,348,738 unique, manifest-only claims.
- No historical subject/year catalogue family was reconciled. Historical gaps remain active and coverage is incomplete.
- Source outcomes are recorded in [the source-registry addendum](source-registry-addenda/20261125T1338Z-live-first-source-check.json). No runner-side TLS or host probe occurred. Latest accessible Actions evidence remains run #1016 attempt 4, which failed before runner assignment; the expected 18:51 IST run could not be listed and is unverified.

The above items remain candidates and not archived legal media until official binary, first-page identity, final URL, size, SHA-256, LFS payload and applicable rights checks pass.


# Live-first source delta — 26 November 2026, 00:41 IST

- Two 25-Nov official eGazette listing candidates staged: Gazette IDs 278172 (CBIC corrigenda to Notification 05/2026-Central Tax) and 278173 (CBIC Notification 08/2026-Central Tax). G.S.R. 1005(E)/1006(E) and detailed text remain secondary-transcription leads until exact official PDFs and first pages are validated.
- Gazette ID 278168 is a secondary-only lead for an Income-tax (Removal of Difficulties) Order, 2026; official listing and binary not independently confirmed in this run.
- Candidate shard: [2026-11-25 1911Z](download-queue-addenda/2026-11-25-1911Z-live-first-gazette-candidates.json). Source observation: [1911Z source check](source-registry-addenda/20261125T1911Z-live-first-source-check.json). Run report: [1911Z discovery report](reports/2026/11/26/20261125T1911Z-hourly-live-first-gazette-discovery.md).
- PDF binaries verified / actual LFS bytes added / new manifest records: **0 / 0 / 0**. No runner-side host test was performed. Official eGazette listing search was available; exact PDF media was not validated.
- Queue and manifest blobs remain unchanged at `b9a1c4519618373d9d3a99e660603f16ebf1cdde` and `5a430f0357cffd7fc773a3e4df1f08ffd103b866`. Last reconciled counts remain 1,038 unique queue IDs and 2,716 manifest records (2,714 unique; 2 duplicates). Manifest byte totals are claims only.
- Historical catalogue families reconciled this run: **0**. Coverage remains incomplete.


# Live-first release/coverage check — 28 November 2026, 00:44 IST

- Four 27-Nov official eGazette tax-related listing candidates surfaced: 278237 (Income-tax Ninth Amendment Rules), 278238 (Common Adjudication Authority / Customs), 278212 (ONGC Energy Centre Trust / Income-tax Act 2025), 278190 (tariff-value notification; number/S.O. still secondary). Five additional 20–25 Nov candidates staged for catch-up; Gazette 278168 was already staged as a secondary lead in the 25-Nov shard and was not duplicated. All remain metadata-only; no PDF binary validation or LFS payload occurred.
- Queue and manifest were re-fetched from live main; blob SHAs unchanged. Last reconciled queue 1,038 unique; manifest 2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending. Latest prior live report (27-Nov 17:04Z) records manifest-declared bytes of 1,820,669,294 total. The older total/unique figures in LATEST were stale; unique-byte sum is not independently re-calculated here, and no LFS payload audit was performed.
- Candidate shard is explicitly staged, not authoritative queue. Queue connector returns no content for the 3.99 MB JSON, so no safe replacement was made. Current workflow does not automatically merge addenda; this remains a pipeline gap.
- Verified PDFs / actual LFS bytes / catalogue families reconciled this run: **0 / 0 / 0**. Actions run #1025 attempts 1–2 failed before runner assignment; no runner-side TLS/source checks.
- Highest-value historical gaps unchanged: 1961 Act/1962 Rules amendment history, annual Finance Acts/Bills, 2025 Act/2026 Rules, post-2017 GST/CBIC instruments, treaties/protocols, annual forms/schemas, substantive signed tax judgments, and LFS/duplicate reconciliation. No completeness claim.


## Live-first status — 29 November 2026, 12:05 IST

- New official statutory tax instruments confirmed in this check: **0**. One newly discovered official Supreme Court GST/central-excise judgment is staged as metadata only: *CGST and Central Excise Commissioner, Indore v. Indore Treasure Market City Pvt. Ltd.*, CA 14942/2026, decision 28-Nov-2026. Official Supreme Court Latest Orders listing verified; signed official PDF locator and first-page media validation pending.
- Candidate shard: [2026-11-29 0705Z](download-queue-addenda/2026-11-29T0705Z-sci-gst-judgment-and-gstat-listing-recheck.json). It is not merged into the canonical queue. Queue/manifest full content could not be parsed via the authorized connector; blob SHAs unchanged. Carried-forward counts are not fresh reconciliation.
- Verified PDFs / actual LFS bytes added / new manifest records: **0 / 0 / 0**. Actions #1031 attempt 6 failed before steps; log endpoint 404 BlobNotFound. No runner-side source reachability was tested.
- Historical catalogue families reconciled this check: **0**. No coverage-completion claim. The Income-tax Act 1961 and Rules 1962 amendment chain, annual Finance Acts/Bills, Act 2025/Rules 2026 transition, GST/CBIC amendments, treaty/protocol versions, annual forms/schema, substantive signed judgments, and LFS duplicate/unmatched reconciliation remain open.




## Live-first checkpoint — 29 November 2026, 13:38 IST

- New distinct tax-law publications confirmed since the 08:34 IST checkpoint: **0**. 27-Nov Gazette IDs 278190, 278212, 278237 and 278238 remain previously surfaced candidates with official text identity evidence; no duplicates added.
- 28-Nov weekly Gazette IDs 278240, 278241, 278242 and 278254 are multi-subject index leads; complete contents were not parsed, so no tax classification was inferred.
- Supreme Court's official Latest Orders and Judgments listings confirm the previously staged 28-Nov CGST/Central Excise v. Indore Treasure Market City judgment (C.A. 14942/2026, Diary 55662/2024). Official signed PDF locator/binary remains pending. Metadata shard updated; canonical queue not updated.
- Newly verified PDF binaries / actual LFS payload bytes / new manifest records: **0 / 0 / 0**. No collector execution confirmed.
- Queue and manifest were re-fetched, but their large contents returned empty through the authorized connector. Blob SHAs remain queue `b9a1c4519618373d9d3a99e660603f16ebf1cdde` and manifest `5a430f0357cffd7fc773a3e4df1f08ffd103b866`; carried-forward counts are not a fresh parse or LFS audit.
- Actions run [#1031](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46214713486) failed-job rerun was accepted; latest jobs query is empty, so runner execution is not yet confirmed. Official listings are reachable through web research; runner-side host tests were not performed. eGazette TLS issue remains; TLS verification was not disabled.
- No subject/year catalogue family reconciled. Coverage remains incomplete.
- Report: [20261129T0838IST live-first recheck](reports/2026/11/29/20261129T0838IST-live-first-recheck.md). Metadata commit: `1d4952c1854227c25603e08627389733368ef4d9`; report commit: `2902e768ee877c6c63795635271468aa42f1d58e`.


## Live-first checkpoint — 2 December 2026, 01:37 IST

- New Gazette publication candidates surfaced: **6** (IDs 278355, 278347, 278344, 278345, 278349, 278352). Discovery metadata is recorded in [the 01:37 IST addendum](download-queue-addenda/2026-12-02/20261202T0137IST-live-first-tax-law-discovery.json) and [run report](reports/2026/12/02/20261202T0137IST-hourly-live-first-tax-law-report.md). These are not canonical queue insertions or archived PDFs.
- New verified PDF binaries / manifest records / actual LFS bytes: **0 / 0 / 0**. Queue/manifest bodies could not be parsed through the authorized connector; no overwrite was attempted.
- No subject/year catalogue family was reconciled. Highest-value gaps remain the Income-tax Acts/Rules and amendment chains, year-wise Finance Acts/Bills, post-2017 GST/CBIC instruments, treaties, forms/schemas and substantive signed tax judgments. Coverage remains incomplete.
