# Official release discovery and historical trade-remedy audit — 1 November 2026, 05:11 UTC

## Executive delta

- New unrepresented primary-verified statutory releases: 0.
- New recent-release candidates: 0; Gazette 277559 remains queued and unresolved.
- New historical candidates: 2, official DGTR Titanium Dioxide final-findings versions (12-Feb-2025 original; 03-Aug-2026 remand).
- Both candidates are metadata-only and permission-blocked under DGTR Website Policy §1. No PDF binary was downloaded; no PDF signature, byte count, SHA-256 or LFS object is claimed.
- New verified PDFs: 0. Actual new LFS bytes: 0.
- Queue: 281 to 283 unique candidates. Manifest unchanged at 2,700 records / 1,812,055,070 declared total bytes.

## Live state at start

- Main SHA: 1452e02976339a21391b9213eb9cf242e5c62a4f; recursive root tree SHA: f6f3d730da34ada4e477173750ea5c4be1006f33 (4,021 entries, not truncated).
- Queue blob before update: 9f1fd28067ff51984ebf4a4b132f115b477ee8ab (281 unique candidates).
- Manifest blob: 2f891c1d93e8c854a7a1fb194ebb9d09b1d2703a (5,158,519 bytes).
- Manifest: 2,700 records; 2,699 downloaded; 1 pending; 2,689 PDF records; 2,688 downloaded PDFs; 1,806,789,270 declared PDF-path bytes; 1,805,967,402 downloaded PDF-path bytes; 1,812,055,070 total declared bytes.
- Tree crosswalk: 2,709 PDF paths; 0 missing manifest paths; 20 sample/fixture extras; 0 unmanifested non-sample PDFs. Not a full LFS payload hash audit.

## Historical candidates

1. Original DGTR findings, 12-Feb-2025 — https://dgtr.gov.in/sites/default/files/2025-02/TiO2%20FF%20English%20NCV%20Complete%20(1).pdf. Case AD (OI)-03/2024; F. No. 6/03/2024-DGTR. Official case page row 17 and PDF first page identify the date and case. The official 2026 remand findings state that the Calcutta High Court quashed the original findings and Customs Notification 12/2025-Customs (ADD) on 22-Sep-2025 in WPO 148/2025 and remanded the matter.
2. DGTR remand findings, 03-Aug-2026 — https://dgtr.gov.in/sites/default/files/2026-08/Titanium%20eng%20ncv_signed%20(1).pdf. Official case page row 25 lists 03/08/2026; PDF page 1 identifies the remand case and page 4 is dated 03.08.2026. Paragraphs 231–233 recommend definitive anti-dumping duty but require a separate Central Government notification; this finding does not itself impose duty.

Official case catalogue: https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-titanium-dioxide-originating-or. DGTR Website Policy: https://dgtr.gov.in/en/website-policy. Section 1 requires prior email permission before reproduction. Both queue records have permission_required_before_reproduction and permission_granted=false; no raw binary was retrieved. The court's case-specific WPO 148/2025 PDF was not located. eGazette 277401 and reported CBIC Circular 46/2026-Customs remain separate pending records.

## Latest workflow run

Manual Actions run #594: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41273667888. Success, but no ingestion attempts. 30 official HTML pages checked; 0 index failures; 0 download attempts; 0 failures; 0 new PDFs; 0 bytes downloaded/archived; 27 existing priority LFS media objects verified; 0 failures; 1 pending Gazette 277401 recheck; 35 permission skips; 83 source cooldown skips; 85 per-item retry skips.

Seven existing LFS pointer files (Notification 121/2026, Notification 3/2026, Notification 137/2026, Gazette 277478, HSNS Notifications 01/02/03 of 2026) were independently fetched; each OID and size matched the manifest. These are pointer consistency checks, not new uploads.

## Sources and blockers

Runner-accessible official pages: eGazette listing, Income Tax e-Filing, CBIC-GST, ECCS courier, GST Council, DGTR and SETU-DGTR. eGazette listing discovery succeeded over strict HTTPS; direct PDF items remained under per-item cooldown.

- taxinformation.cbic.gov.in: SSL: CERTIFICATE_VERIFY_FAILED; cooldown to 2026-11-02T01:17:20Z. No retry.
- www.incometaxindia.gov.in: HTTP 403; cooldown to 2026-11-01T14:49:00Z. No retry.
- DGTR reproduction requires prior email permission; both new findings remain metadata-only.

No TLS bypass, third-party mirror, PDF media upload or manifest claim was made.

## Schedule and coverage

Workflow YAML cron remains 21 * * * * UTC. Latest scheduled run in the latest 20 runs is #582, failed before runner allocation: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41252464929. Latest observed run #594 was manual; no later scheduled event appeared in that list. GitHub workflow enabled state is not independently verifiable through the available connector. The separate hourly automation remains enabled with no end date.

Historical coverage is incomplete: 278 archived-but-unindexed records; 2,485 tracked LFS objects; 80 hash-checked; full_hash=false. Highest-value gaps remain Income-tax Acts and amendment history, Finance Acts/Bills/memoranda by year, GST Acts/Rules/CBIC instruments, treaties, annual forms/schemas and substantive tax judgments. No subject/year catalogue is declared complete.
