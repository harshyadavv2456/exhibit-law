# Live-first official release and integrity audit — 2 November 2026, 10:38 IST

## Executive result

- New primary-verified tax-law publications discovered since the previous successful runner sweep: **0**.
- New queue IDs from this check: **0**; the existing queue already contains the relevant recent CBIC and Gazette candidates.
- New verified PDF binaries: **0**.
- Actual new Git LFS bytes: **0**.
- No repository media or manifest records were changed in this audit.
- The separate hourly NeuroTrom automation was directly checked: enabled, hourly, no end date; this execution was recorded in progress at the check.

## Live state at start

- Main SHA: `a1d94b03dd36361521ae661438c5e0b8a93ac524`.
- Queue blob: `44a8b112b50a87e32b254aca8143044fe4cddf1b`; manifest blob: `9bec37835e06e734035de5487dcb07b0cce19020`.
- Source-registry blob: `6e6b3b39aac1f3bf855a1163036f7d9d14337e7d`.
- Queue: 310 candidates, 310 unique IDs, 0 duplicate IDs; 65 recent-release/triage items and 206 historical-reference flags.
- Manifest: 2703 records (2702 downloaded, 1 pending); 2692 PDF records (2691 downloaded).
- Declared PDF-path bytes: 1,809,049,686; downloaded PDF-path bytes: 1,808,227,818; total declared bytes: 1,814,315,486.
- Recursive tree: 4045 entries, 2712 PDF paths, not truncated. Crosswalk: 0 missing manifest paths, 20 extra paths; all 20 extras are the existing sample/fixture set.

## Official release checks

### CBIC / GST

The official Tax Information Portal search result currently displays 28-Oct-2026 index entries for:
- Notification 10/2026-Central Tax (Rate);
- Notification 10/2026-Integrated Tax (Rate);
- Notification 10/2026-Union Territory Tax (Rate);
- Notification 09/2026-Central Tax (Rate).

These are already represented by existing queue candidates. The portal's displayed date is not promoted to an issue date, Gazette publication date or effective date. The direct portal page timed out during web retrieval; no new binary or first-page identity was obtained. Official index: https://taxinformation.cbic.gov.in/. Search result: https://taxinformation.cbic.gov.in/.

Secondary GST update pages list Circulars 257/03/2026 through 266/12/2026, dated 26–29 October in those secondary indexes. All ten are already represented in the queue: 257–264 as secondary leads; 265–266 with official Tax Information Portal URL candidates but binary/rights checks pending. No duplicate IDs were added and no secondary-host PDF was used.

The CBIC-GST homepage shows a 1-Nov-2026 ACES maintenance notice. It is operational maintenance, not a tax-law instrument. Homepage: https://cbic-gst.gov.in/.

### Supreme Court and ITAT

The official Supreme Court latest-information page lists administrative updates/notices through 30-Oct-2026 and currently shows no records in the displayed Decisions/Orders sections. No new tax judgment PDF was verified. https://www.sci.gov.in/

The official ITAT Notice Board / What's New index shows pronouncement lists uploaded 30-Oct and cause/constitution lists for 2–5 November. These are procedural discovery aids, not individual substantive judgment PDFs. No new case-specific judgment was verified. https://itat.gov.in/judicial/notice_board

### eGazette

The latest runner discovery in Actions #633 parsed four official listing rows with strict TLS and found zero new candidates. The exact Gazette 277456 PDF URL was separately tested through web retrieval and returned 502 Bad Gateway; no binary was obtained. Existing Gazette 277456 / reported Notification 06/2026-Central Tax (Rate), G.S.R. 936(E), remains a constituent-identity lead only. Do not promote its reported dates or provisions until the parent official PDF is retrieved and mapped.

## Latest completed ingestion evidence

[Actions #633](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41387936704) was a **push-triggered** run, not a scheduled run. Its workflow conclusion was success, but it made no download attempts:

- Portal pages checked: 40; HTML index failures: 8.
- eGazette listing: four rows parsed; zero new candidates; strict TLS remained enabled.
- Supreme Court order discovery: zero candidates.
- New PDFs: 0; actual LFS bytes added: 0.
- Download attempts: 0; failed download attempts: 0.
- Permission skips: 243.
- Per-item retry-cooldown skips: 9, all eGazette.
- Existing priority LFS payloads verified: 30; materialized payload bytes: 34,807,855 (existing objects, **not** new uploads).
- Priority media/first-page failures: 0.
- Constituent-instrument mappings pending: 2.
- Explicit identity recheck pending: 1.

The 30-object verification included:
- CBDT Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Both remain downloaded and were not requeued.

## Source blockers

Runner observations from Actions #633:
- `indiacode.gov.in`: strict-TLS certificate expired.
- `gstat.gov.in`: four strict-TLS issuer failures (announcements, What's New, explore-service and orders).
- `dgtr.gov.in`: three index timeouts in this sweep; other DGTR indexes have worked in earlier runs.
- `www.incometaxindia.gov.in`: HTTP 403 cooldown through 2-Nov-2026 19:42:39 UTC; headless API was skipped rather than retried.
- `www.mea.gov.in`: HTTP 403 cooldown through 2-Nov-2026 23:30:05 UTC and reproduction-permission hold.
- `egazette.gov.in`: listing discovery worked with strict TLS; nine item-level identity retries remain on cooldown until 3-Nov-2026 03:47:11–03:47:31 UTC.
- `cestat.gov.in`: final-order search remains CAPTCHA-gated; no bypass.
- `taxinformation.cbic.gov.in`: official search-index discovery is visible, but direct binary retrieval timed out; reproduction permission remains unresolved.

No TLS verification was disabled, no CAPTCHA was bypassed and no third-party PDF mirror was archived.

## Historical coverage

Current integrity snapshot:
- 2,488 tracked LFS objects.
- 80 hash-checked files.
- Full LFS hash audit: false.
- 278 archived-but-unindexed documents.
- One pending manifest PDF: Gazette 277401 (Titanium Dioxide), 821,868 declared bytes, first-page identity unresolved.

Highest-value remaining gaps:
1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and explanatory memoranda.
4. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC subordinate instruments.
5. DTAA/TIEA treaties, protocols and Indian implementing notifications.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. Reconciliation of the 278 archived-but-unindexed records and full LFS hash verification.

No subject/year catalogue is declared complete.

## Scheduling and workflow status

- Separate NeuroTrom Tax-Law Updates automation: directly checked enabled, hourly, no end date.
- Repository workflow YAML retains `cron: '21 * * * *'` UTC.
- Latest scheduled repository run visible in the Actions listing: #630. Actions #633 is push-triggered. The repository workflow's enabled-state flag is not directly exposed by the available GitHub interface; do not claim it was independently verified.
- No automation was paused or cancelled.

## Main checkpoint

This audit updates only the source registry and research checkpoints. The download queue and manifest remain unchanged because no new primary-verified candidate or PDF justified a media/queue mutation.
