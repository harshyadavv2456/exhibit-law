# Hourly live-first tax-law collector report — 1 December 2026, 21:36 IST

## Discovery delta

- **New official tax instruments confirmed since the 20:00 IST checkpoint: 0.** The current official eGazette listing for 1-Dec shows central extraordinary entries for unrelated ministries; no Ministry of Finance tax instrument was visible in the latest central listing. The latest tax Gazette candidates remain the 30-Nov records already staged/reported.
- Gazette **278311** is confirmed by official PDF text as CBDT **Notification 155/2026**, Income-tax (Ninth Amendment) Rules, 2026, dated 27-Nov and published 30-Nov; it takes effect on publication. It was already identified in the 15:40 checkpoint as the same legal item previously catalogued as 278237. No duplicate was created.
- Six Supreme Court income-tax/revenue docket entries were caught up in an official latest-orders listing shard: ACIT v Manoj Kumar Agarwal; DD of IT v Someshwar Darshan Co-operative Housing Society; Narayan Rao Hebri v ACIT; CIT-2 v Punjabi Co-operative House Building Society; DCIT Circle 1(4) v Sunil Kumar Sharma; and ITO Ward 30(1)(1) Mumbai v Kokan Vaibhav Sahakari Patpedhi Maryadit. Their displayed upload timestamps are 1-Dec 16:27–17:18 IST, all before the prior 20:00 checkpoint. They are metadata-only listing records, not newly published since that checkpoint, not verified signed order bodies, and not archived judgments.
- The shard is committed as metadata-only: `research/download-queue-addenda/2026-12-01/20261201T2136IST-sci-latest-orders-catchup.json`. It explicitly does not alter the canonical queue.

## Ingestion and workflow

- New verified PDF binaries this run: **0**
- Actual new LFS payload bytes uploaded this run: **0**
- New manifest records this run: **0**
- Canonical queue insertions/mutations: **0**
- Historical PDF binaries newly verified / subject-year catalogue families reconciled: **0 / 0**

Latest collector run [#1045](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46574490331) (push-triggered) completed discovery, backfill, priority-LFS validation, ingestion and commit steps, but failed in the final integrity/progress check: **4 attempts, 4 failures, 0 new verified PDFs, 0 new LFS bytes, 1,054 pending, 919 permission skips**. Failures: two eGazette first-page identity mismatches (Customs Notification 37/2026 and 94/2026-Customs (N.T.)); one SCI candidate endpoint returned non-PDF content (Diary 10607/2023); one NAA candidate endpoint returned non-PDF content (Bollineni Developers). The priority LFS step succeeded and verified 33 existing objects totaling 36,369,157 bytes read for verification; this is not new upload volume.

The latest scheduled Actions run in the live event-filtered list is [#1039](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46561097535), created 1-Dec 02:26:39 UTC. It failed in collector tests before source discovery. The observed failures were: backlog eligibility expected 1 but got 0; an existing Gazette metadata test expected the eGazette root source URL but only the Income Tax Department URL was present; Notification 142/2026 lacked `official_gazette_id_source_note`. No runner source checks or ingestion occurred in #1039. No later scheduled run was returned by the live Actions schedule filter; the workflow YAML still contains hourly cron `21 * * * *` UTC. The scheduled workflow has not been disabled.

## Live repository evidence

At run start, live `main` SHA: **615e59e75ce077dd6a059d47e969267c2eeb20b4**; tree SHA: **7c0393e853103f60b820e9cd49c03f7c81c9b1f0**.

Current blob SHAs and sizes:
- Queue: `fddcf7b1264a0afbcbb2eb38f8d716461878479b` — 4,627,688 bytes
- Manifest: `112f004e24afe797c43fa0ffde008b11fba70928` — 5,312,188 bytes
- Source registry: `7b164880eb5a55d87ef77d8dd49fad4a789867f4` — 3,558,710 bytes
- Workflow: `0739c35bcdef02cc511fc8e47218dba91e8b0df8` — 19,260 bytes

Queue and manifest bodies again returned empty through the authorized connector, so current full counts cannot be freshly parsed. Carry-forward snapshot only: queue **1,054**; manifest **2,716 records / 2,714 unique**; declared bytes **1,820,669,294**. These are manifest claims, not fresh totals or actual LFS payload accounting.

Live tree: **2,439** official PDF paths; **319,680 bytes** of Git LFS pointer text. Pointer text is not PDF media. The two protected files were re-fetched as LFS pointers and still match the known OIDs/sizes:
- Notification 121/2026: SHA-256 OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size **421,278** bytes.
- DGIT(Systems) Notification 3 of 2026: SHA-256 OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size **929,515** bytes.
The priority-LFS verifier in #1045 passed for its configured set; these two were not requeued.

## Source status

- **eGazette:** official listing and 278311 PDF text accessible through search; 1-Dec central listing surfaced unrelated latest entries, no new tax instrument confirmed. Runner download attempts in #1045 reached PDF responses but two failed first-page identity matching. TLS was not disabled.
- **Income Tax Department/e-Filing:** official portal accessible; latest dated statutory news remains 6-Nov (Notification 141/2026) and 3-Nov (Notification 139/2026).
- **CBIC Tax Information Portal:** accessible/indexed; latest dated update remains 28-Oct (10/2026-Central Tax (Rate)).
- **GST Council:** official press-release archive remains 57th-meeting recommendations dated 8-Oct; recommendations/FAQs are nonbinding until implemented.
- **ITAT:** official What's New lists 1-Dec cause/revised cause and pronouncement lists; these are procedural listings, not verified substantive signed decisions.
- **Supreme Court:** official latest-orders list accessible and surfaced the six catch-up tax/revenue dockets; order PDFs and dispositions were not validated in this pass.
- **Runner blockers carried forward:** Income Tax RSS/headless search 403; GSTAT routes TLS certificate verification failures; SCI and NAA candidate endpoints sometimes returned non-PDF content. No runner probe was executed by #1039.

## Historical backfill

Subject/year catalogue families reconciled: **0**. Highest-value open families remain the original/as-enacted and amendment/commencement chains for Income-tax Acts 1961/2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts and CBIC instruments; treaty/protocol/TIEA/MoU versions; annual forms/instructions/FAQs/schema/validation rules; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and manifest-to-LFS object reconciliation.

No completeness claim. The hourly monitoring task remains enabled; no automation was disabled.


## Follow-up correction — 21:42 IST

The official eGazette homepage also lists two **1-Dec-2026 weekly Gazette issues**: CG-DL-W-01122026-278336 and CG-DL-W-01122026-278337, described as containing multiple ministries/subjects. Their direct PDF URLs could not be opened by the current web reader, so the full issues have **not** been scanned. Consequently, the earlier statement of 0 confirmed tax instruments is provisional for these two weekly issue contents; a tax instrument inside either issue cannot yet be ruled out. They are now recorded as unclassified metadata-only scan candidates in the addendum. No tax-law classification, queue insertion, PDF verification or archive claim was made. The next runner should scan these issue PDFs over strict TLS or use a verified alternate official endpoint.
