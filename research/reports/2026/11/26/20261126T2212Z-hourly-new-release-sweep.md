# Hourly live-first source audit — 26 November 2026, 03:41 IST / 2026-11-25T22:11:49Z

## Live repository snapshot

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main commit at snapshot: `30731741886da182220a16b4313a8ab8dff042fc`.
- Live tree SHA: `30731741886da182220a16b4313a8ab8dff042fc`.
- Live queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`.
- Live manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`.
- The queue and manifest are multi-megabyte JSON files; the connected file reader returned empty content for these blobs, including bounded line reads. Therefore their exact current counts could not be independently reparsed in this pass. Last successfully parsed snapshot (25-Nov 17:41 IST): queue 1,038 unique / 0 duplicate IDs; manifest 2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending; downloaded-byte declarations 1,819,847,426 total / 1,819,348,738 unique by ID. These are prior manifest claims, not current media validation.
- Actual new PDF binaries verified: **0**. Actual LFS payload bytes added: **0**. No PDF was archived or identity-validated in this pass.

## New-release discovery leads

The following instruments appeared in recent secondary tax/customs indexes and were not visible in the latest official CBIC portal page returned by search (whose latest surfaced dated entries were 28-Oct). Treat them as **new candidate leads pending official primary-document retrieval and queue de-duplication**, not as archived or fully primary-source verified:

1. **CBIC Circular No. 49/2026-Customs**, dated 25-Nov-2026, F. No. 450/25/2009-Cus IV (Pt.III), concerning the facility for affixing Legal Metrology declarations by AEO Tier-2/3 and other importers. Secondary sources reproduce the circular text and identify CBIC as issuer. Official primary PDF/final URL, binary, hash and queue membership remain unverified.
2. **CBIC Circular No. 50/2026-Customs**, dated 25-Nov-2026, DGEP/GnJ/9/2026-O/o Pr DG-DGEP-Delhi I/4951409/2026, updating Customs Circulars 17/2015 and 44/2026 after DGFT FTP paragraph 4.49 revision concerning eligible foreign entities and rough diamonds in Special Notified Zones. This intersects Income-tax Act, 2025 Schedule IV terminology. Official primary PDF/final URL, binary, hash and queue membership remain unverified.
3. **CBIC Notification No. 96/2026-Customs (N.T.)**, dated 23-Nov-2026, tariff-value amendment under Customs Act section 14, effective 24-Nov-2026. Secondary copies report tariff values for edible oils, brass scrap, areca nut, gold and silver. Exact Gazette/CBIC official PDF and queue membership remain unverified; lower priority than the two general circulars.

A substantive judgment lead was also found: **Sterlite Power Transmission Ltd. & Ors. v. Union of India & Ors., Delhi High Court, W.P.(C) 2966/2024 and connected matters, pronounced/uploaded 17-Nov-2026**, on GST treatment and valuation of corporate guarantees under CGST Rule 28(2). IndiaKanoon/secondary sources provide the judgment text; an official Delhi High Court PDF and archive/queue status were not verified in this pass. It is a high-priority judgment candidate, not a verified official binary.

## Official source checks

- Income Tax Department latest-news page: official page search result still showed Notification 141/2026 (posted 06-Nov, notification dated 04-Nov) and Notification 139/2026 (posted 03-Nov, dated 30-Oct) as latest dated statutory cards. No newer CBDT release surfaced there.
- CBIC Tax Information Portal: official portal search result responded and showed latest dated items on 28-Oct-2026 (including 10/2026-Central Tax (Rate) and related rate notifications). Direct portal open returned HTTP 502 in the web reader; exact Circular 49/50 primary PDFs were not retrieved.
- eGazette direct PDF access remains unverified in this pass; prior Actions runner TLS certificate verification failure remains unresolved. TLS was not weakened.
- No runner-side source-host probe was performed.

## Actions / pipeline

- Latest scheduled run observed: [#1017](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45648366045), scheduled, failed before runner assignment (runner_id 0, no steps).
- A normal authenticated retry of that failed job was started. Retry attempt 2 was **queued** at 22:12:58Z with job ID 139546055157; it had not been assigned a runner at the last check. Monitor this run and inspect logs/manifest/queue/LFS after it completes.
- Latest separate manual run [#1018](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45676654765) also failed before runner assignment (runner_id 0, no steps).
- Workflow file blob SHA: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`; its declared cron remains `21 * * * *` UTC and discovery-before-ingestion order is present.
- No repository queue/manifest update was attempted because the live multi-megabyte queue content could not be retrieved to perform a safe idempotent merge. This is a retrieval limitation, not a safety denial. Candidates remain pending for the scheduled collector or a later run with readable queue state.

## Highest-value historical gaps

No subject/year catalogue family was reconciled in this pass. Highest-value open gaps remain: original Income-tax Act, 1961 and Rules, 1962/S.O. 969(E) plus amendment/corrigendum chain; Finance Acts/Bills/memoranda by year (especially 2009–2014); Income-tax Act, 2025 and Rules, 2026 transition/version history; post-2017 GST Acts and amendments; treaties/protocols; annual forms/schemas/validation rules; and official searchable signed SC/HC/ITAT/CESTAT/GSTAT decisions. Archive-wide duplicate/unmanifested LFS pointer reconciliation also remains open.

Coverage is incomplete. New-release monitoring remains first priority; historical backfill remains secondary.
