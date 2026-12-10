# Live-first official release sweep and queue integrity — 4 November 2026, 18:42 IST

**Discovery window:** 2026-11-04T12:07:54Z–2026-11-04T13:12:49Z  
**Main SHA at audit start:** `35d668f85cece7e5d33ab90cfd9cd4cc3a9bdae9`  
**Tree SHA at audit start:** `35d668f85cece7e5d33ab90cfd9cd4cc3a9bdae9`

## Outcome

- New primary-verified tax-law instruments: **0**.
- New substantive tax judgments: **0**.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- One new official listing candidate was observed in live main since the previous checkpoint: `dgtr-pentaerythritol-puc-pcn-notice-9aec8bec`. It was already queued; no duplicate was added.
- Queue integrity corrected from a stale stored unique count of 370 to the verified 371.

## New official candidate observed

**DGTR — PUC/PCN methodology notice for Pentaerythritol originating in or exported from the Russian Federation**

- Publication date in queue: 04-Nov-2026.
- Official source page: https://dgtr.gov.in/en
- Official-host PDF URL: https://dgtr.gov.in/sites/default/files/2026-11/Pentaerythritol_PUC_PCN_Notice.pdf
- Classification: trade-remedy procedural proceeding document, not a customs duty-imposition notification or operative tax amendment.
- Collection permission: required; no reproduction permission recorded.
- PDF binary and first-page identity: not verified.
- Status: queued, not archived.

Other 04-Nov DGTR procedural notices already in queue include the Copper Tubes CVD questionnaire extension, Penicillin G/6-APA/Montelukast PUC/PCN clarifications, and the Soda Ash safeguard final-finding lead. A DGTR finding/recommendation is not itself a CBIC duty-imposition notification.

## Official-source sweep

| Source | Finding |
|---|---|
| Income Tax Department | Official Latest News search result shows 03-Nov-2026 as latest: Notification 139/2026, instrument dated 30-Oct. Already queued, not archived. |
| CBIC Tax Information Portal | Latest dated batch 28-Oct-2026: Notifications 09/2026 and 10/2026 Central Tax (Rate), plus IGST/UTGST counterparts. Already queued. Direct page open returned 502. |
| eGazette | Actions #679 strict-TLS listing discovery succeeded; no new eligible PDF was queued. Existing weekly issue containers remain scope-review/permission-held. |
| GSTAT | BharatKosh circular remains date-discrepant: 04-Nov Latest Updates/detail listing vs 03-Nov homepage tile. Circular number, attachment and operative date unresolved. Direct page timed out. |
| GST Council | Official homepage opened; 57th-meeting recommendations and FAQ remain latest visible. Recommendations/FAQ are nonbinding until implemented by operative instruments. |
| Supreme Court | Official homepage opened. 04-Nov notices are procedural; homepage shows no current Judgments or Orders records. |
| ITAT | Search result shows 04-Nov cause/revised lists and 03/04-Nov pronouncement schedule. These are schedules, not individual decisions; direct homepage timed out. |
| CESTAT | Last observed case-law search remains CAPTCHA-gated; no bypass attempted. |
| India Code | Last runner observation was homepage timeout; consolidated Act candidates remain permission-held. |

Actions #679 runner-side discovery recorded four GSTAT strict-TLS certificate-verification failures and four DGTR catalogue-node timeouts. The legacy Income Tax headless API was not called because its manual cooldown remains active through 2026-11-04T20:29:16Z after 11 HTTP 403 responses.

## Actions and media verification

[Actions #679](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41830562379) completed successfully but was a **manual workflow_dispatch**, not a scheduled run.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 301 |
| Source cooldown skips | 0 |
| Per-item retry cooldown skips | 9 |
| Priority LFS verification step | Success |

The job log contains five explicit existing-media verification lines totalling **4,056,791 payload bytes**. These are existing media, not new uploads. One Central Excise Gazette object passed issue-level identity only; constituent notification mapping remains pending.

The live manifest's last-run summary is timestamped 2026-11-04T12:45:07Z and records 371 queued, 0 attempts, 0 new files, 0 archived bytes, 0 failures, 301 permission skips and 9 per-item retry skips. Do not attribute that summary timestamp to an Actions event without a matching run record.

## Live main archive snapshot

| Metric | Value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| PDF records / downloaded PDF records | 2,693 / 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Queue records | 371 |
| Unique non-empty document IDs | 371 |
| Duplicate IDs / missing IDs | 0 / 0 |
| Queue candidates with PDF URLs | 250 |
| Queue candidates without PDF URLs | 121 |
| Queue UTF-8 bytes after this update | 1,341,678 |
| Recursive tree entries | 4,112 (untruncated) |
| PDF paths in tree | 2,713 |

The last full LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked, 278 archived-but-unindexed records. Full LFS reconciliation is not claimed.

## Queue correction

The live queue had 371 records and 371 distinct non-empty `document_id` values, but `unique_candidate_count` still said 370. There were no duplicate IDs and no missing IDs. The stale metadata field was corrected to 371. No candidate was removed, duplicated or reclassified.

## Protected notification records

Both protected records remain downloaded. Their live 131-byte LFS pointers exactly match the manifest SHA-256 and size:

- Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

These were pointer/manifest checks; no new payload was downloaded for either record.

## Retry eligibility

- Eight eGazette candidates: 2026-11-05T06:19:04Z–06:19:23Z.
- Notification 139/2026: 2026-11-05T10:33:31Z.
- Legacy `www.incometaxindia.gov.in` headless API cooldown: 2026-11-04T20:29:16Z.

No cooldown was bypassed.

## Historical coverage priorities

Original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 2026; Finance Acts/Bills/memoranda by year (especially 2010–2014); original and amended IGST/UTGST/Compensation Acts; CBIC Rules/notifications/circulars/customs instruments; DTAA/TIEA/protocol primary Gazette instruments; annual forms/schemas/validation rules; and substantive SC/HC/ITAT/CESTAT/GSTAT decisions remain open.

The three India Code consolidated GST Act candidates remain permission-held; no raw PDF binary, hash or LFS pointer was created. DHC systematic media collection remains subject to rights review. Historical coverage is incomplete.

## Repository state and schedule

- Queue blob before correction: `3f7ae6783cc01bf346cca4a8a76a3ab8eb6cf615`.
- Queue blob after correction: `864194b6b834c6f70c5452ebe11ca15afd65a3a4`.
- Manifest blob unchanged: `c64e10a6083eec8a9cbaaaf17957c77ae6c70591`.
- The separate hourly automation remains enabled without an end date.
- Workflow YAML cron remains `21 * * * *` UTC. Latest observed scheduled run is #675 at 06:36:34Z; #679 was manual. Next expected slot at this checkpoint: 13:21:00Z. The workflow enabled-state API flag was not directly readable, so uninterrupted Actions scheduling is not claimed.

**No PDF binary or LFS object was added in this run.**
