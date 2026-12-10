# NeuroTrom AI Tax-Law Collector — live-first run 11

**Checked:** 4 November 2026, 22:41:19 IST (17:11:19 UTC)  
**Main at run start:** `4ca3e2b4a9c20e45b6ce5d9973accdb2e04f6e55`  
**Recursive tree:** `997e32035114751b081cd134d80ac71498295955` (4,118 entries; untruncated)

## Executive result

- New primary-verified tax-law instruments: **0**.
- New substantive tax judgments/orders: **0**.
- New queue IDs added in this run: **0**.
- New verified PDF binaries: **0**.
- Actual new Git LFS payload bytes: **0**.
- Existing queue and media were reconciled; no repository media or workflow code was changed.
- Historical coverage remains incomplete.

This run confirmed four already-queued 4-November DGTR SETU entries against the current official Notifications table. It also rechecked the unresolved Gazette candidates 277657 and 277668 without upgrading either to a verified legal instrument.

## 1. New-release discovery

### DGTR SETU — four 4-November entries confirmed

The current official [SETU Notifications table](https://www.setu.dgtr.gov.in/Notifications) displays:

| Case ID | Official listing | Published date | Existing queue ID | Classification |
|---|---|---:|---|---|
| AD/OI/052/2026 | Caprolactam PUC/PCN methodology | 4 Nov 2026 | `dgtr-puc-pcn-caprolactam-993f9ab6` | Procedural methodology |
| QR/OI/001/2026 | Soda Ash safeguard final findings | 4 Nov 2026 | `dgtr-ncv-english-soda-ash-ff-665d96b9` | Final finding/recommendation; not an operative duty-imposition notification |
| AD/OI/062/2026 | Pentaerythritol PUC/PCN methodology | 4 Nov 2026 | `dgtr-pentaerythritol-puc-pcn-notice-9aec8bec` | Procedural methodology |
| CVD/SSR/001/2026 | Plain Copper Tubes and Pipes questionnaire-response extension | 4 Nov 2026 | `dgtr-extension-copper-tubes-plain-dd8c8879` | Procedural extension |

The same table lists Copolymer Polyol AD/OI/067/2026 on 2 November; it is already queued as `dgtr-puc-pcn-notification-5-b7b05ae8`.

This current rendering resolves the earlier date/mapping ambiguity recorded in the 16:07Z checkpoint for Caprolactam, Soda Ash and Pentaerythritol. The 7–8 November rows displayed elsewhere on the page are future-dated and were not treated as already published on 4 November.

All five items remain in the queue. DGTR's website policy requires prior permission before reproducing site material; direct linking is permitted. No PDF was downloaded or copied. These documents are not themselves Central Government customs-duty imposition notifications.

### Income Tax

The official [Income Tax Department Latest News page](https://www.incometax.gov.in/iec/foportal/latest-news) still shows 3 November 2026 as its latest dated item: Notification No. 139/2026, G.S.R. 961(E), dated 30 October 2026, notifying the Income-tax (Eighth Amendment) Rules, 2026 and Form 112A.

Notification 139/2026 remains queued and **not archived**. Its per-item retry remains held until **5 November 2026, 10:33:31 UTC**. The separate legacy `www.incometaxindia.gov.in` headless API cooldown remains active until **4 November 2026, 20:29:16 UTC**, following 11 HTTP 403 responses. No cooldown was bypassed.

### CBIC, GST Council and courts

- CBIC's latest dated Tax Information Portal batch visible in current source records remains 28 October 2026, including Central Tax (Rate) Notifications 09/2026 and 10/2026 and corresponding IGST/UTGST entries. The runner fetched CBIC-GST sitemap/homepage and Courier advisory/news indexes but found no new direct PDF candidates. Existing CBIC media candidates remain subject to reproduction-permission and, for the Tax Information Portal, strict-TLS cooldown holds.
- The official [GST Council press-release page](https://www.gstcouncil.gov.in/press-release) still shows the 57th-meeting recommendations dated 8 October 2026 as the latest visible meeting material. Recommendations and FAQs remain nonbinding until implemented by operative instruments.
- The official [Supreme Court latest-orders page](https://www.sci.gov.in/latest-orders/) returned no new tax-order candidate; its current updates are procedural/listing material. The collector's Supreme Court discovery step resolved zero direct PDF URLs.
- ITAT current listings are cause/pronouncement schedules, not individual judgment bodies. No new substantive ITAT order was verified.
- GSTAT's four runner-side catalogue paths failed strict TLS certificate verification. CESTAT final-order search remains CAPTCHA-gated; no bypass was attempted.

### Gazette candidates — keep identity status separate

**Gazette 277668** (`egazette-live-cgdle04112026277668-candidate`) remains an official-listing metadata candidate already in the queue. The official listing excerpt is “Exemption of TDS from any income in nature of...”; exact title, instrument number, statutory authority, effective date and direct PDF URL remain unresolved. The displayed 0.7 MB is not an actual byte count. It is not archived.

**Gazette 277657** (`egazette-cg-dl-e-04112026-277657-aperc-corrigendum-secondary-lead`) remains a secondary-index lead only. A secondary index reports CBDT Notification No. 140/2026, S.O. 6011(E), concerning the English text of Notification 24/2019 for Andhra Pradesh Electricity Regulatory Commission. The linked official PDF URL is:

https://egazette.gov.in/WriteReadData/2026/277657.pdf

Direct retrieval timed out in the current web check; the official eGazette listing/binary was not independently identity-verified. The secondary description says the assessment-year range is corrected, but that description is not treated as legal authority and no effective date is inferred. The underlying original Notification 24/2019 is separately available on the official Income Tax Department domain at [Notification24_2019.pdf](https://incometaxindia.gov.in/Communications/Notification/Notification24_2019.pdf); this verifies only the 2019 instrument, not the 2026 corrigendum.

No third-party PDF/text was copied into the official archive. Both candidates remain metadata-only and unarchived.

## 2. GitHub Actions #692 — actual log results

[Actions run #692](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41868916218) completed successfully. It was a **manual workflow dispatch**, not a scheduled run.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| New LFS payload bytes | 0 |
| Permission skips | 303 |
| Per-item retry-cooldown skips | 9 |
| Source-cooldown skips counted by ingester | 0 |
| Existing priority LFS PDFs independently verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media/first-page failures | 0 |
| Constituent-instrument mappings still pending | 2 |
| Explicit identity recheck still pending | 1 |

The 34,807,855 bytes are existing LFS payloads reverified, **not new uploads**. The 30 checks included PDF identity, recorded byte count, SHA-256 and first-page identity. The two constituent mappings and one explicit recheck were not counted as verified documents.

The official portal crawler checked 40 pages, queued zero new candidates and recorded seven index failures:
- Four GSTAT paths failed with `SSL: CERTIFICATE_VERIFY_FAILED` / unable to get local issuer certificate.
- Three DGTR catalogue nodes (1832, 1834 and 908) timed out.
- The legacy Income Tax headless API was skipped under the active manual cooldown.
- The eGazette live-discovery step used strict TLS, added zero candidates and skipped three already-queued rows.
- The Supreme Court discovery step found zero listing candidates and zero direct PDF URLs.
- The eGazette historical backfill step found no new eligible PDF.

The workflow conclusion is not treated as ingestion progress: its own summary reports 0 attempts and 0 new files.

## 3. Live repository state at run start

| Measure | Live value |
|---|---:|
| Main commit | `4ca3e2b4a9c20e45b6ce5d9973accdb2e04f6e55` |
| Recursive tree entries | 4,118 (untruncated) |
| PDF-named paths in tree | 2,713 |
| Manifest records | 2,704 |
| Downloaded manifest records | 2,703 |
| Pending manifest records | 1 |
| PDF manifest records / downloaded PDF records | 2,693 / 2,692 |
| Manifest-declared total bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Queue records / unique IDs | 374 / 374 |
| Queue duplicate or missing IDs | 0 / 0 |
| Queue candidates with / without PDF URL | 251 / 123 |
| Queue UTF-8 bytes | 1,382,335 |

The one pending manifest record is Titanium Dioxide Gazette 277401, status `pending_identity_verification`, with 821,868 declared bytes and SHA-256 `0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84`. It is not counted as downloaded.

The manifest blob SHA is `ab8c609b5516a6d844ce8cea2196b07f755fa0ed`; the manifest was not changed by Actions #692. Its embedded `last_run_summary` is timestamped 15:20:55Z and is stale relative to #692. The current #692 metrics above come from its actual job log, not that stale embedded summary.

The last full LFS audit recorded 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed records. The full raw-payload and path-to-manifest crosswalk remains incomplete.

## 4. Protected notifications and priority media

The live manifest records and LFS pointers for both protected notifications were rechecked. Actions #692 also reverified their payloads and first-page identities:

| Document | Payload bytes | SHA-256 |
|---|---:|---|
| Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |

Their 131-byte LFS pointer files match the manifest OIDs and sizes. Neither was requeued or modified.

## 5. Highest-value historical gaps

Historical backfill remains secondary to new-release monitoring and is not complete. Highest-value gaps:

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules 1962/2026, including version history, amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2010–2014.
4. Original Gazette texts and amendment history for CGST, IGST, UTGST and GST Compensation Acts.
5. CBIC GST, customs and central-excise notifications, circulars, instructions and orders.
6. Primary Gazette DTAA/TIEA/protocol instruments.
7. Annual forms, schemas, validation rules and filing instructions.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. GSTAT E-Journal route/API and individual judgment index.
10. Full LFS payload-hash and path-to-manifest reconciliation.

No historical candidate was added by the 16:50Z portal backfill pass. Rights/terms holds remain on India Code consolidated Acts, GST Council material, CBIC ECCS, DGTR, treaty sources and multiple Income Tax Department-hosted documents. No reproduction permission was inferred from public availability.

## 6. Scheduling and workflow health

The separate NeuroTrom automation was directly checked and remains enabled, recurring hourly, with no end date.

The repository workflow file remains present at `.github/workflows/ingest-official-pdfs.yml` with cron `21 * * * *` UTC. The latest observed scheduled run is [#683](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41858365618), created 15:30:01Z and completed successfully at 15:33:44Z. Run #692 is manual. No 16:21Z scheduled run appears in the current schedule-event listing; the next configured cron slot is 17:21Z. The repository workflow enabled-state API flag was not readable through the available connector, so it is not certified as enabled.

## Final delta

**0 new verified PDFs; 0 new LFS bytes; 0 downloader attempts; 0 download failures.** Four current DGTR SETU entries were confirmed against the official table and retained in the queue; Gazette 277657 remains a secondary lead and 277668 remains listing metadata only. Actions #692 verified 30 existing LFS payloads totalling 34,807,855 bytes without failures. The queue and coverage snapshot remain incomplete; no completeness claim is made.
