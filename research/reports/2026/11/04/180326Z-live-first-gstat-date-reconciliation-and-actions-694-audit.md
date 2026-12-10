# Live-first GSTAT date reconciliation and Actions #694 audit

**Checkpoint:** 4 November 2026, 18:03:26 UTC (23:33:26 IST)  
**Live main at start:** c7d12efe249c591bdf6c4168245374e520f5f829  
**Tree:** d2c29ba7c5092e02d3746b61d369f7090732a616

## Executive result

- New primary-verified tax-law instruments: **0**.
- New substantive tax judgments/orders: **0**.
- New queue IDs: **0**; existing GSTAT and Income Tax candidates were reconciled in place.
- New verified PDFs: **0**.
- Actual new LFS payload bytes: **0**.
- Current manifest: **2,704 records; 2,703 downloaded; 1 pending; 1,814,974,366 declared bytes**.
- Current queue: **374 records / 374 unique IDs; 251 with PDF URLs; 123 without**.
- Manifest and all PDF/LFS media were left unchanged.

## Current-release discovery

The official GSTAT Latest Updates table lists the BharatKosh circular and reconstitution notice with date 04-11-2026. The BharatKosh homepage card shows 03-Nov-2026. The reconstitution homepage and Public Announcements archive retain 01-Aug-2026 with a 749 KB attachment. Neither item has a verified attachment or binary identity; publication dates remain blank and no new version is asserted.

The official Income Tax e-Filing four-page PDF confirms Notification No. 139/2026, G.S.R. 961(E), dated 30-Oct-2026, Income-tax (Eighth Amendment) Rules 2026, Rule 189A and Form 112A. Rule 1(2) makes it effective on Gazette publication, 30-Oct-2026. The official copyright policy permits accurate reproduction with source acknowledgement, excluding third-party material. A separate-sandbox binary report remains 320,031 bytes, %PDF-1.7, SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a. No repository LFS pointer or manifest record exists; next eligible retry is 2026-11-05T10:33:31Z.

Other sources: Income Tax Latest News 3-Nov; CBIC latest dated batch 28-Oct; GST Council latest visible press release 8-Oct; DGTR 4-Nov items already queued; no new substantive Supreme Court/ITAT/CESTAT/GSTAT judgment verified. CESTAT search remains CAPTCHA-gated. eGazette 277657/277668 leads remain unresolved.

## Actions #693/#694

Both were manual dispatches and concluded successfully. #694 log summary: 0 attempts, 0 failures, 0 new PDFs, 0 new LFS bytes, 303 permission skips, 9 per-item cooldown skips, 30 existing priority PDFs verified, 34,807,855 existing payload bytes reverified, zero media failures, 2 mappings pending and 1 explicit recheck pending. Existing payload bytes are not uploads. Runner checked 40 pages and discovered zero new candidates; four GSTAT strict-TLS failures and three DGTR timeouts. The legacy Income Tax headless API was skipped under its existing cooldown. TLS remained enabled.

## Archive/LFS crosswalk

The live tree has 4,119 entries and 2,713 PDF paths. The manifest has 2,693 PDF records (2,692 downloaded, 1 pending); 20 additional PDF paths are sample files. There are 2,426 official PDF paths with pointer-sized blobs and 267 legacy PDF Git blobs over 200 bytes totaling 258,143,183 bytes. A sample LFS pointer and both protected notification pointers were parsed; the protected pointer OIDs/sizes match the manifest. The 267 legacy PDFs are ordinary Git blobs, not LFS pointers. This corrects the earlier misdescription of 258,463,750 aggregate PDF Git blob bytes as pointer-file bytes. Full per-file pointer/payload hash reconciliation remains outstanding; no migration was attempted.

## Scheduling and historical priorities

The workflow file declares 21 * * * * UTC. Latest observed scheduled run #683 completed 15:33:44Z; #693/#694 were manual. Slots 16:21Z and 17:21Z were not observed; next configured slot 18:21Z. Workflow enabled-state API flag was not directly verified. Separate hourly automation remains enabled without end date.

Historical coverage is incomplete. Priorities: original Income-tax Acts/Rules and amendment history; Finance Acts 2010–2014; original GST Acts and amendments; CBIC instruments; DTAA/TIEA/protocol texts; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; full LFS/path/manifest crosswalk.

Repository scope: queue, source registry, LATEST, COVERAGE, backfill plan and this report updated. Manifest, PDF binaries, LFS objects and authoritative workflow YAML unchanged.
