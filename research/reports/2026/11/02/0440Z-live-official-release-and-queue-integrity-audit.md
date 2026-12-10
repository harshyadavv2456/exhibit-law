# Live official-release and queue-integrity audit — 2 November 2026, 10:10 IST

## Executive result

No new primary-verified tax-law publication was found since the latest completed collector check. One additional **secondary-only constituent lead** was added under an already-listed official Gazette issue. Four existing CBIC notification candidates were enriched with official portal search-index display-date evidence. Two possible duplicate candidate pairs were flagged without merging. No PDF was archived and no LFS bytes were added.

## 1. Official release discovery

### New constituent lead

The official eGazette issue candidate CG-DL-E-28102026-277456 is already in the queue with exact official PDF URL:

`https://egazette.gov.in/WriteReadData/2026/277456.pdf`

The Gazette Tracker page reports Notification No. 06/2026-Central Tax (Rate), G.S.R. 936(E), dated 27 October 2026, with reported commencement on 1 November 2026. It describes amendments to Notification 11/2017-Central Tax (Rate), including ITC conditions and EV-related service entries. These are secondary-source details only. The direct official PDF link timed out; the parent issue is on per-item retry cooldown until 3 November 2026, 03:47:15 UTC. No standalone CBIC URL was guessed.

A child queue record was added:
`cbic-notification-06-2026-central-tax-rate-gsr-936e-gazette-277456-secondary-lead`

It has no `pdf_url`, no verified publication/effective date, no binary identity and no download attempt. It points to the parent official Gazette issue and exists only to ensure constituent page mapping is not lost. The parent issue's title mentions GST Council recommendations, but secondary full text indicates operative notifications; do not classify it as merely nonbinding recommendations until the official issue PDF is retrieved and parsed.

Secondary discovery: https://www.gazettetracker.com/g/CG-DL-E-28102026-277456
Official parent PDF URL: https://egazette.gov.in/WriteReadData/2026/277456.pdf

### CBIC portal search-index enrichment

The official CBIC Tax Information Portal search-index result displays 28-Oct-2026 for:
- Notification 10/2026-Central Tax (Rate)
- Notification 10/2026-Integrated Tax (Rate)
- Notification 10/2026-Union Territory Tax (Rate)
- Notification 09/2026-Central Tax (Rate)

The four existing queue records now store this as `official_portal_search_index_date`. The field explicitly says it is a portal display date, not the instrument date, Gazette publication date or effective date. The existing `publication_date` and `effective_date` fields were not promoted. No primary PDF binary or first-page identity was verified.

Official portal: https://taxinformation.cbic.gov.in/

### Other source checks

- Income Tax e-Filing latest dated news remains 27-Oct-2026; no newer statutory instrument found. FADS 2026/portal notices are operational or HTML guidance.
- CBIC-GST homepage/sitemap accessible; the 01-Nov ACES maintenance notice is operational.
- GST Council latest identified release remains the 57th-meeting recommendations dated 08-Oct-2026; recommendations remain nonbinding until implemented by operative instruments.
- Supreme Court latest page shows updates dated 26-Oct-2026 and no records in the displayed Decisions/Orders sections; no new substantive tax judgment PDF.
- ITAT recent visible material is procedural cause/pronouncement lists; no new substantive case PDF.
- GSTAT bench-reconstitution notice has a 01-Nov What's New listing and a same-title 01-Aug Public Announcements attachment; duplicate/revision status unresolved.
- India Code's canonical host is `indiacode.gov.in`; the runner certificate expired.
- CESTAT final-order search remains CAPTCHA-gated.

## 2. Queue and data-quality changes

Queue before: 309 unique IDs. Queue after: 310 unique IDs. Duplicate IDs: 0.

Changes:
- Added one secondary constituent lead for 06/2026-Central Tax (Rate), G.S.R. 936(E).
- Added official portal search-index date/title evidence to four existing 09/10-2026 CBIC candidates.
- Flagged 06/2026-Central Tax regular candidate and its secondary lead as a possible duplicate because they share the same official CBIC endpoint but carry different descriptions.
- Flagged 07/2026-Central Tax regular candidate and its secondary lead as a possible duplicate because they share the reported number, while one remains without a resolved PDF URL.
- No candidate was deleted or merged; primary binary identity is required first.

## 3. Live manifest and tree reconciliation

Main at run start: `769ad626407c57b458ff8b6d1ca44003e3032c4e`.
Manifest blob SHA: `484a46e6283e8802fae81dbca41004b24ad525f1`.
Queue blob SHA before this update: `2d4fac80e1c4530a479e13361c6252ecad118968`.
Source registry blob SHA before this update: `8aa863c62b967952f362c67f4bb5d48e5bd63770`.

| Metric | Value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending records | 1 |
| PDF records | 2,692 |
| Downloaded PDFs | 2,691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total declared bytes | 1,814,315,486 |
| Recursive tree entries | 4,044 |
| PDF paths in tree | 2,712 |
| Missing manifest PDF paths | 0 |
| Extra sample/fixture PDFs | 20 |
| Unmanifested non-sample PDFs | 0 |
| Tree truncated | No |

The single pending manifest PDF is Gazette 277401 (Titanium Dioxide), 821,868 declared bytes, first-page identity unresolved. These are manifest/tree figures; no new binary was added.

The protected records remain downloaded:
- CBDT Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.
Neither was requeued.

## 4. Actions and LFS

### Latest push ingestion — Actions #633

https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41387936704

- Conclusion: success.
- Attempts: 0.
- New verified PDFs: 0.
- New LFS bytes: 0.
- Failed download attempts: 0.
- Permission skips: 243.
- Per-item retry-cooldown skips: 9 (egazette.gov.in).
- Priority LFS objects verified: 30.
- Priority media failures: 0.
- Constituent mappings pending: 2.
- Explicit rechecks pending: 1.

### Latest scheduled ingestion — Actions #630

https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41378399914

- Conclusion: success.
- Attempts: 0.
- New verified PDFs: 0.
- New LFS bytes: 0.
- Failed download attempts: 0.
- Permission skips: 239.
- Source cooldown skips: 2.
- Per-item retry-cooldown skips: 9.

The last separately byte-counted priority LFS materialization (Actions #631) was 34,807,855 bytes of existing objects, not new uploads. #633 verified 30 existing priority objects with zero failures.

### Earlier failure — Actions #632

https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41387430867

Failed while parsing an empty source-registry JSON file in `reconcile_archive_metadata.py`. No downloader, priority-LFS or commit step ran. The source registry is valid on current main and #633 completed successfully.

## 5. Source terms and blockers

The Department of Revenue Website Policies say material on its portal may be reproduced after proper permission. CBIC-GST terms permit direct linking but do not grant a general reproduction licence. No separate Tax Information Portal reproduction grant was located; keep those PDFs on rights hold. Links:
- https://dor.gov.in/website-policies
- https://cbic-gst.gov.in/terms.html

Runner/source status:
- eGazette: strict-TLS listing discovery worked; 4 rows parsed; 0 new candidates; 9 item retries held until 3-Nov 03:47:11–31 UTC.
- Income Tax e-Filing: portal pages accessible; no newer dated release; legacy Income Tax India host remains HTTP 403 cooldown through 2-Nov 19:42:39 UTC.
- CBIC-GST: homepage/sitemap accessible.
- Tax Information Portal: official search-index evidence available; direct retrieval timed out; no post-cooldown runner probe; reproduction permission not established.
- GST Council: press-release index accessible; 57th meeting 8-Oct remains latest identified.
- India Code: canonical `indiacode.gov.in` runner probe failed because certificate expired.
- GSTAT: four strict-TLS handshake failures across announcements, What's New, explore-service and orders.
- DGTR: three index timeouts.
- MEA: HTTP 403 cooldown through 2-Nov 23:30:05 UTC; reproduction permission not granted.
- CESTAT: final-order search CAPTCHA-gated.
No TLS checks or CAPTCHA controls were bypassed.

## 6. Historical gaps

- Original/as-enacted Income-tax Act 1961 and complete amendment history.
- Income-tax Act 2025 and Income-tax Rules 1962/2026, including amending notifications and corrigenda.
- Year-wise Finance Acts, Bills and memoranda.
- Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders.
- DTAA/TIEA treaty texts and protocols.
- Annual forms, instructions, FAQs, schemas and validation rules.
- Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments.
- 278 archived-but-unindexed documents.
- Full LFS hash verification beyond 80 of 2,488 tracked objects.

No subject/year catalogue is declared complete.

## 7. Schedule health

The separate NeuroTrom Tax-Law Updates automation is confirmed enabled, hourly and without an end date; this run was in progress at the time of the check.

Repository workflow YAML still declares cron `21 * * * *` UTC. Latest observed scheduled repository run is #630 (02:33:52 UTC). No schedule event after #630 appears in the latest 30-run listing; expected 03:21 and 04:21 UTC slots were not observed. The repository workflow enabled-state API flag is not directly exposed, so no claim that it is enabled or disabled is made.

---
