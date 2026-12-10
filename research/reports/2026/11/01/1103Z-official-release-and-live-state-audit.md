# NeuroTrom official-release and live-state audit — 1 November 2026, 11:03 UTC

## Delta

- New unrepresented official tax-law releases verified: **0**.
- New official candidates added by this pass: **0**.
- New verified PDFs: **0**; actual new LFS bytes: **0**.
- Live queue: **307**, up from 282. The 10:40:35 UTC portal-discovery checkpoint added 25 records: 24 historical Customs/ECCS/GST Council candidates and one GST Council FAQ URL alias. These are not 25 new statutory releases.
- Latest inspected Actions run #605 was push-triggered: 0 download attempts, 0 failures, 0 new PDFs/bytes. It verified 27 existing priority LFS payloads, 0 failures, 1 pending recheck.

## Live state

- Main: e946e90317ccdb45d0926a83b0fb7ab2eda5d693; root tree: 8986fb20101f63360893dcfa764cbda365d0e70f; 4030 entries, not truncated.
- Tree PDF paths: 2,710; manifest PDF paths: 2,690; missing manifest paths: 0; extra sample/fixture PDFs: 20; unmanifested non-sample PDFs: 0.
- Manifest: 2,701 records; 2700 downloaded; 1 pending; 2,690 PDF records; 2,689 downloaded PDFs.
- Declared PDF-path bytes: 1,80,70,20,809; downloaded PDF-path bytes: 1,80,61,98,941; total declared bytes: 1,81,22,86,609.
- Queue: 307; 64 recent-release priority; 204 historical flag; 226 historical flag/priority union.
- Pending manifest item: Gazette 277401, Titanium Dioxide ADD candidate; 8,21,868 declared bytes; SHA-256 0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84; first-page identity false. Not counted as downloaded.

## New-release discovery

- **eGazette:** Actions #605 parsed 4 official listing rows using strict verified TLS; 0 relevant rows and 0 new candidates. The official recent-uploads listing shows Gazette 277559 dated 31 October 2026, Ministry of Finance, Central Excise Notifications (listed 1.23 MB); 277558 Civil Aviation; 277557 Road Transport and Highways; weekly Gazettes 277560, 277554 and 277553. Gazette 277559 remains catalogue-only: underlying notification numbers, operative clauses, direct PDF URL and first-page identity are unverified. No URL was guessed.
- **Income Tax Department:** latest-news page still shows 27 October. Notification 137/2026 is a promulgated Seventh Amendment Rules instrument introducing Rule 281A and Form 173A, notwithstanding “proposed” wording in the news card; it is already archived. FADS Form 1/Form 3 portal availability is a service update, not a new instrument.
- **CBIC:** the 1 November maintenance notice is operational. Public Tax Information Portal evidence surfaces Circulars 256/02/2026-GST (25 July) and 255/01/2026-GST (25 June); 257–266 remain unverified leads. No secondary text was promoted to verified law.
- **GST Council:** latest visible press release remains 57th-meeting recommendations dated 8 October; recommendations are not independently operative law.
- **Courts:** Supreme Court homepage shows 1 November e-services downtime and week-of-2-November listing notices; no new substantive tax judgment PDF. ITAT 30 October cause/pronouncement lists are procedural. No new CESTAT/GSTAT final-order PDF verified.

## Queue additions and rights holds

The 10:40:35 UTC portal scan checked 30 pages, added 25 candidates, recorded one DGTR homepage index timeout and two manual cooldown skips; the Income Tax headless API was skipped under its HTTP 403 cooldown.

The 24 historical candidates comprise 21 Customs notices/circulars/instructions dated 2003–2025, one ECCS escalation-matrix reference and two GST Council references (older E-Way Bill FAQ and Rules for Conduct of Business). All are permission-held. The official [ECCS website policy](https://courier.cbic.gov.in/website-policy.jsp) allows direct linking but requires email permission before reproducing portal material; third-party material needs separate rights-holder authorisation. The [GST Council copyright policy](https://gstcouncil.gov.in/copyright-policy) also requires email permission. These are metadata candidates only; no media was retrieved or archived.

The additional 57th GST Council FAQ URL ending in _0.pdf appears to be an alias of the already archived non-_0 FAQ: both official URLs render 47 pages with matching extracted text and the index displays 550.63 KB; the existing manifest record is 563,840 bytes. No raw SHA comparison was made, so this is a probable alias, not a cryptographically proven duplicate. It remains permission-held.

## Actions and LFS

[Actions #605](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41298012569) (push event, success): eligible backlog 0; attempts 0; failures 0; new PDFs 0; new LFS bytes 0; permission skips 214; per-item retry-cooldown skips 11; 27 priority LFS payloads verified, 0 failures, 1 pending recheck. eGazette parsed 4 rows, 0 relevant; portal crawler checked 30 pages, 0 new direct PDFs, 0 index failures, 2 cooldown skips.

The separate stored manifest summary at 10:40:46 UTC reports 307 queued, 0 attempts, 0 new files/bytes, 0 failures, 239 permission skips and 11 item retry-cooldown skips. This is not the #605 10:35:33 UTC post-run log.

Notification 121/2026 remains downloaded: 421,278 bytes; LFS pointer OID and size match manifest SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f. DGIT(Systems) Notification 3 of 2026 remains downloaded: 929,515 bytes; pointer OID and size match SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15. These are pointer-text checks, not fresh payload downloads; neither was requeued.

## Source blockers

- taxinformation.cbic.gov.in: strict-TLS CERTIFICATE_VERIFY_FAILED, missing local issuer; cooldown until 2 November 01:17:20 UTC.
- www.incometaxindia.gov.in: HTTP 403; cooldown until 1 November 14:49 UTC.
- egazette.gov.in: runner listing works with strict TLS; direct PDF retrieval in web research timed out/returned gateway errors; 11 queue items skipped under per-item retry cooldown.
- DGTR: one homepage index timeout in the 10:40 scan.
- CESTAT final-order search remains CAPTCHA-gated; no bypass attempted.
- No TLS verification was disabled and no third-party mirror was used.

## Historical coverage

Coverage remains incomplete. Highest-value gaps: as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Income-tax Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST instruments; DTAA/TIEA treaties and protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments. Last recorded integrity figures (not recomputed here): 278 archived-but-unindexed records; 2,485 tracked LFS objects; 80 hash-checked; full_hash=false.

The source registry has future-dated 20:06Z, 23:07Z and 23:17Z timestamps relative to this 11:03Z audit. They are preserved but not used as current checkpoints pending provenance review.

## Schedule health

- The separate NeuroTrom Tax-Law Hourly Updates automation remains enabled with no end date.
- Repository workflow YAML still declares cron 21 * * * * UTC.
- Latest scheduled Actions event among the latest 100 runs: #599, created 2026-11-01T06:13:31Z, conclusion success; no later scheduled event appears in that listing. Latest observed workflow run is #605 (push).
- Repository workflow enabled state was not directly exposed by the connector; do not claim it was verified enabled. The separate hourly automation is enabled.

## Final delta

**0 new official releases; 0 new verified PDFs; 0 actual LFS bytes; 0 download attempts in #605; 0 failures; 27 existing priority LFS payloads verified; 307 queue candidates; 2,701 manifest records; 1,812,286,609 total declared bytes.** Coverage remains incomplete.
