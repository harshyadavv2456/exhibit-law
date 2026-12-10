# NeuroTrom live-first run — 7 November 2026, 02:39 IST

## Executive result

- No new, previously unrepresented official Indian tax-law publication or substantive tax judgment was confirmed in the 20:41:18–21:09:47 UTC window.
- New verified PDFs: **0**. New LFS payload bytes: **0**.
- Latest completed collector workflow: [Actions #800](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42289607474), manual dispatch, success, zero download attempts.
- Live queue: **477 unique records**, not 478. The previous 00:41 checkpoint incorrectly claimed a PTY notice had been restored to the queue. The exact notice was already archived on 24 October under a different manifest ID. The false queue-restoration claim and stale audit fields have been corrected.
- Two GSTAT candidates received new official listing-date observations for 6 November. Their attachments/version identities remain unresolved; no new instrument version is inferred.

## 1. Official-source discovery

- **Income Tax e-Filing:** Notification 141/2026, dated 4 November and published 6 November, remains queued. Notification 139/2026 remains archived. No later 7-Nov statutory item found. [Latest Updates](https://www.incometax.gov.in/iec/foportal/latest-news) · [Notification 141 PDF](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf)
- **CBIC-GST:** HSNS Act 35/2025, Notifications 01–03/2026 and Advisory 09/2026 remain represented. [CBIC](https://cbic-gst.gov.in/)
- **DGTR:** 6-Nov findings/procedural notices, Aluminium Wire hearing listing, PTY and Decor Paper hearing notices were reconciled. PTY and Decor Paper notices are already archived; the other current findings/procedural notices are already queued with applicable rights holds. [DGTR](https://dgtr.gov.in/en)
- **Supreme Court:** newest visible upload remains 6-Nov-2026 19:20:34; existing tax/customs candidates remain represented. [Latest Orders](https://www.sci.gov.in/latest-orders/)
- **GST Council:** latest visible press release remains the 57th GST Council recommendations dated 8-Oct-2026. [Press releases](https://gstcouncil.gov.in/press-release)
- **GSTAT:** official Latest Updates table search results now show 6-Nov-2026 for the BharatKosh circular and bench-reconstitution notice. The circular detail result still shows 4-Nov and homepage tile 3-Nov; the reconstitution archive still shows 1-Aug with a 749 KB attachment. Direct detail pages timed out; attachments remain unresolved. [Latest Updates](https://gstat.gov.in/Whats-new) · [BharatKosh detail](https://gstat.gov.in/whats-new/36) · [Reconstitution detail](https://www.gstat.gov.in/whats-new/35) · [Announcements archive](https://www.gstat.gov.in/announcements)

These are listing observations only where the official attachment/version could not be retrieved. No issue/effective date was inferred.

## 2. Correction: PTY and Decor Paper were already archived

The PTY 23-Oct rescheduling notice is already archived:
- Manifest ID: dgtr-reschedule-oh-notice-23-10-2026-2b131a8e
- Official final URL: https://dgtr.gov.in/sites/default/files/2026-10/Reschedule%20OH%20Notice%2023.10.2026.pdf
- Bytes: 102,420
- SHA-256/LFS OID: 314d5e7fed7806d0707c1d3b30d4db46bf924cc7e334169fac625684b63fd836
- Status: downloaded; first-page identity verified; LFS pointer OID/size matches.

The Decor Paper oral-hearing notice dated 22-Oct is also archived:
- Manifest ID: dgtr-notice-oral-hearing-decor-paper-ssr-604f9696
- Official URL: https://dgtr.gov.in/sites/default/files/2026-10/Notice_Oral_Hearing_Decor_Paper_SSR.pdf
- Bytes: 102,939
- SHA-256/LFS OID: 79ffc640099347a600a640690763e6eb66295454b1d1ceedcead5ee7c83641c7
- Status: downloaded; first-page identity verified; LFS pointer OID/size matches.

No separate PTY queue alias is needed.

## 3. Actual ingestion — Actions #800

- Source pages checked: 50; responding: 36; failures: 14.
- Failures: four GSTAT strict-TLS certificate-chain errors; ten DGTR individual-node timeouts.
- Download attempts: 0; download failures: 0; new verified PDFs: 0; new LFS bytes: 0.
- Permission skips: 371; per-item cooldown skips: 10.
- Existing priority LFS payloads reverified: 31 objects, 35,470,260 existing bytes; zero priority LFS failures.

The 35,470,260 bytes are previously archived payloads, not new uploads.

Five pointer files were independently re-read: PTY, Decor Paper hearing, Notification 121/2026, DGIT(Systems) Notification 3/2026 and Notification 139/2026. Each pointer OID and size matches its manifest record. This is pointer-to-manifest consistency checking, not a fresh payload download.

## 4. Live archive

| Metric | Value |
|---|---:|
| Queue records | 477 |
| Unique queue IDs | 477 |
| Duplicate / blank IDs | 0 / 0 |
| Queue UTF-8 bytes | 1,805,155 |
| Manifest records | 2,706 |
| Downloaded-status records | 2,705 |
| Pending manifest records | 1 |
| Manifest-declared bytes | 1,815,976,514 |
| PDF paths in recursive tree | 2,715 |

The pending record is Titanium Dioxide Gazette 277401, declaring 821,868 bytes with first-page identity unresolved.

Notification 121/2026 (421,278 bytes), DGIT(Systems) Notification 3 of 2026 (929,515 bytes) and Notification 139/2026 (320,031 bytes) remain downloaded with matching LFS pointer metadata. Notification 141/2026 remains queued, not archived.

Queue URL counts are not PDF counts: 313 direct PDF URL fields, 41 HTML viewer routes, 114 listing-page-only URLs and 155 records without direct/candidate PDF URLs.

## 5. Source health and cooldowns

Responding in the latest runner sweep: Income Tax e-Filing, CBIC-GST, CBIC Courier, GST Council, DGTR general pages, SETU, eGazette strict-TLS listing and Supreme Court listing. India Code homepage responded but returned zero parseable links.

Blockers:
- GSTAT: four strict-TLS certificate-chain failures; no verification bypass.
- DGTR: ten selected catalogue-node timeouts; general pages responded.
- CESTAT: CAPTCHA-gated; no bypass.
- IncomeTaxIndia legacy host: prior 11 HTTP 403 responses; manual cooldown until 7-Nov 01:47:53 UTC.
- Notification 141/2026: item retry cooldown until 7-Nov 08:46:29 UTC.
- eGazette: strict-TLS listing succeeded with zero new candidates and three already-queued skips.

## 6. Historical coverage

No subject/year catalogue was reconciled to completion. Outstanding gaps:
1. Original/as-enacted Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Act 2025 and Rules 1962/2026, including amending notifications/corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2013.
4. Original GST Acts and post-2017 amendments.
5. CBIC GST, customs and central-excise notifications/circulars/orders.
6. DTAA/TIEA/MoU texts and protocols.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.
9. Full LFS payload/hash/path-to-manifest reconciliation.

No full-coverage claim is made.

## 7. Scheduling

- Separate hourly automation: directly verified enabled, hourly, no end date; this execution is in progress.
- Repository workflow YAML: cron 21 * * * * UTC plus workflow_dispatch.
- Latest observed scheduled run: #783, success. Latest completed manual run: #800, success with zero downloads.
- GitHub workflow enabled-state API flag was not independently exposed in this check.

Next priorities: continue live-release discovery first; resolve GSTAT listing/attachment/version discrepancies; retry Notification 141 after cooldown; resolve Supreme Court order PDFs; pursue alternate GSTAT endpoints with strict TLS; continue rights-aware DGTR/CBIC and historical catalogue work.

No new PDFs or LFS payload bytes are claimed.
