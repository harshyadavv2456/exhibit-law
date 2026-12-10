# Live-first official publication and archive audit — 6 November 2026, 01:33 IST

Run window: previous successful automation check at 19:22:24 UTC on 5 November through this source sweep at approximately 20:03 UTC. All repository state below was fetched from live `main`, not taken from earlier snapshots.

## 1. New-release discovery

- New primary-verified Acts, Rules, notifications, circulars or orders: **0**.
- New individually verified substantive tax judgment bodies: **0**.
- New queue IDs: **0**.
- New verified PDF binaries: **0**.
- New LFS payload bytes: **0**.

Official-source checks:

- **Income Tax e-Filing:** the latest dated “Latest Updates” item remains 3 November 2026 and refers to Notification 139/2026, dated 30 October 2026 (G.S.R. 961(E)), the Income-tax (Eighth Amendment) Rules, 2026. It is already archived. The portal also shows FADS 2026 guidance and the integrated payment module; neither is a new statutory instrument.
- **CBIC:** the Tax Information Portal’s latest visible dated notification batch remains 28 October 2026. The four existing rate-notification candidates (09/2026-Central Tax (Rate), and 10/2026-Central, Integrated and Union Territory Tax (Rate)) remain metadata-only: direct PDF identity and effective dates are not verified. Reproduction permission remains unresolved.
- **GST Council:** the latest visible press release remains the 57th-meeting recommendations dated 8 October 2026. Recommendations remain nonbinding until implemented through operative instruments. The FAQ is explanatory guidance and expressly disclaims legal validity.
- **eGazette:** the latest search-visible recent extra-ordinary entry was the 2 November Grievance Redressal Rules 2026 of the Ministry of Rural Development, outside tax scope. No new tax instrument was identified.
- **Supreme Court:** the official cause-list page now shows the 6 November cause list. A cause list is a hearing schedule, not a judgment/order body; no new tax order PDF was verified.
- **ITAT:** the visible 5 November revised cause and pronouncement lists are procedural schedules, not individual judgments.
- **GSTAT:** the official announcement register records the E-Journal launch on 24 September 2026, reporting GSTAT judgments up to 31 August 2026. This is an important historical corpus source, not a new publication in this run. The public Orders page currently renders zero records, and the runner’s four GSTAT catalogue endpoints fail strict TLS.
- **CESTAT:** official case-status pages identify Final Order No. 86223–86232/2026 dated 8 October 2026 in a group of service-tax appeals involving Sodexo entities. The final-order search page requires CAPTCHA and no direct order-body PDF was resolved. This is a metadata-only historical lead, not a newly published judgment in this run; no CAPTCHA was bypassed.
- No new treaty/protocol publication or new India Code Act/Rules publication was verified.

Official URLs reviewed:
- https://www.incometax.gov.in/iec/foportal/
- https://taxinformation.cbic.gov.in/
- https://www.gstcouncil.gov.in/press-release
- https://egazette.gov.in/
- https://www.sci.gov.in/cause-list/
- https://itat.gov.in/
- https://www.gstat.gov.in/announcements
- https://www.gstat.gov.in/orders
- https://cestat.gov.in/final-order-status

## 2. Live repository state

- Main SHA at read: `868ae4c7bc62359d362f9584caa861998c1dad08`.
- Main tree SHA: `e9a185fac0dfe77b6cb61e36e28069f9036de43f` (recursive tree complete, not truncated; 4,148 entries).
- Queue blob SHA: `6e5debd1359b744c1737f992520b3b9b6ddd2f44`, 1,594,123 bytes.
- Manifest blob SHA: `82b3fcb4693cb39b758c0cc28d3cde4278634e81`, 5,205,746 bytes.
- Source-registry blob SHA: `6af291e6ece72369b7923381209b352f73e922ba`, 2,347,726 bytes.

The queue remains **413 unique candidates**: 266 with PDF URLs and 147 metadata-only; zero duplicate IDs. No queue record was added or removed.

The manifest remains **2,705 records**: 2,704 downloaded and one pending. Declared bytes remain **1,815,294,397** (downloaded records 1,814,472,529; pending 821,868). The pending record is Titanium Dioxide Gazette 277401, still awaiting first-page identity and legal-classification review.

The current manifest blob differs from the previous checkpoint because two later autopilot commits changed only `updated_at_utc` and `last_run_summary` timestamps/queue counters (17:43 → 17:53 → 18:09 UTC). The document records and media were not changed by those diffs. The current manifest summary is not a substitute for this run’s live discovery or Actions result.

## 3. Tree/media crosswalk

- PDF paths: 2,714.
- Official PDF paths: 2,427.
- Manifest PDF records: 2,694.
- Missing manifest PDF paths: 0.
- Unindexed official PDF paths: 0.
- Unmanifested sample PDFs: 20.
- Pointer-sized PDF paths (129–133-byte Git blobs): 2,447.
- Raw Git PDF blobs: 267, totalling 258,143,183 bytes.

Pointer-sized Git blobs are not proof that their LFS payloads are retrievable. The complete LFS payload/hash audit remains open; the 258,143,183 raw-Git bytes are not LFS payload bytes.

## 4. Latest ingestion workflow evidence

[Actions #739 — manual workflow dispatch](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42095292273) completed successfully at 19:43:22 UTC.

Its actual post-run summary:

- Queue pending: 413.
- Download attempts: 0.
- New verified PDFs: 0.
- Actual LFS bytes added: 0.
- Retrieval/validation failures: 0.
- Permission skips: 324.
- Source cooldown skips: 8 (eGazette and legacy Income Tax host).
- Per-item retry cooldown skips: 1 (Income Tax host).
- Existing priority LFS media independently re-fetched and verified: **31**.
- Priority media/first-page failures: 0.
- Titanium Dioxide Gazette 277401 remains pending.

The 31 existing objects include Notification 121/2026 and DGIT(Systems) Notification 3 of 2026. Their first-page identities, payload sizes and SHA-256 values were checked. Their live 131-byte LFS pointers are:
- Notification 121/2026: OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, payload 421,278 bytes.
- DGIT(Systems) Notification 3/2026: OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, payload 929,515 bytes.

Notification 139/2026’s 131-byte pointer also matches OID `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`, payload 320,031 bytes. Its actual upload was recorded in Actions #719. None of the three protected documents was requeued.

This is existing-media verification, not new ingestion.

## 5. Runner discovery and blockers

Actions #739’s runner-side discovery checked 40 official pages and found zero new candidates. Its log shows successful checks of Income Tax e-Filing pages, CBIC-GST sitemap/home, ECCS advisory/news pages, GST Council press-release/what’s-new pages, DGTR pages and SETU pages.

Five index failures were recorded:
- GSTAT announcements, what’s-new, explore-service and orders: four strict-TLS certificate-chain failures.
- CBIC HSN/cess explorer: one strict-TLS certificate-chain failure.

Other blockers:
- eGazette source cooldown remains active until 6 November 07:05:12 UTC; the discovery step explicitly skipped the host under cooldown and retained strict TLS.
- Legacy Income Tax headless API cooldown remains active until 6 November 01:38:15 UTC; the headless API was not checked in this run.
- CESTAT final-order search remains CAPTCHA-gated.
- 324 candidates were skipped by the reproduction-permission guard. These include CBIC/ECCS, Income Tax, GST Council, DGTR, MEA/India Code and other sources whose terms do not establish automated reproduction permission or require prior permission.

No TLS verification was disabled, no CAPTCHA was bypassed, and no cooldown was circumvented. Web-accessible official pages do not establish runner reachability.

## 6. Historical coverage priorities

No historical PDF was added in this interval. Highest-value gaps remain:
1. Original Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2014 rights-held items.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC GST, customs and central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders, including the GSTAT E-Journal back-catalogue.
9. Full LFS payload/hash/path reconciliation and legacy raw-Git PDF review.

No subject/year catalogue is declared complete.

## 7. Scheduling observation

The repository workflow YAML still declares `21 * * * *` UTC. The latest scheduled event visible in the first 100 Actions runs is #738 at 18:48 UTC; the preceding scheduled event is #720 at 11:05 UTC, with earlier multi-hour gaps. The workflow YAML therefore expresses an hourly schedule, but observed schedule-event history does not demonstrate reliable hourly delivery. The connected GitHub reader did not expose the workflow’s independent enabled-state flag.

The separate NeuroTrom hourly automation is confirmed enabled with an hourly recurrence and no end date. It has not been paused or cancelled.

## 8. Checkpoint changes

This checkpoint adds only the audit/report documentation. No queue candidate, manifest record, PDF binary or LFS object was added. The source-registry and backfill-plan files were not rewritten; the source-registry is a 2.35 MB JSON blob whose complete contents are not returned by the connected file reader, so it was not safely modified from a partial view.
