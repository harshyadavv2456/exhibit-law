# NeuroTrom live-first official-release and queue-integrity audit

> **Correction recorded 7 November 2026, 23:47:36 IST:** The official Income Tax Department News & e-Campaigns page confirms Notification 141/2026 (06-Nov) is the latest dated entry; Notification 139/2026 (03-Nov) is next. Both were already represented in the manifest. No queue or manifest change was required.

**Checked:** 7 November 2026, 23:42:06 IST / 18:12:06 UTC  
**Previous successful checkpoint:** 7 November 2026, 23:04:49 IST / 17:34:49 UTC  
**Repository:** `harshyadavv2456/NeuroTrom-legal`

## Executive result

- No new, previously unrepresented statutory tax instrument or substantive tax judgment body was confirmed in the current-release window.
- No new queue IDs were required.
- Two existing official-source records were enriched: DGTR CPVC extension AD/AC/006/2026 and the Soda Ash SGQR final-finding Gazette cross-reference.
- New verified PDFs: **0**.
- Actual new LFS payload bytes: **0**.
- New downloader attempts by this orchestration: **0**.
- The latest GitHub Actions retry failed before runner assignment; no collector or test steps executed.

## 1. Current-release discovery

### Income Tax

The official e-Filing News & e-Campaigns page was opened and shows **Notification 141/2026 dated 6 November 2026** as the latest dated entry. The instrument itself is dated 4 November and takes effect from 1 April 2026. It is followed by Notification 139/2026 dated 3 November and the 27 October draft Seventh Amendment Rules proposal. Both notifications are already represented; no newer dated tax instrument was confirmed.

Official source: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC / GST

The CBIC-GST What's New material lists HSNS Notifications 03/2026, 02/2026 and 01/2026 and HSNS Act 35/2025. All are already represented in the live manifest. No new dated CBIC tax instrument was confirmed.

Official source: https://cbic-gst.gov.in/

### GST Council

The 57th GST Council meeting recommendations dated 8 October remain the latest visible substantive release. These are recommendations and remain nonbinding until implemented through operative instruments.

Official source: https://www.gstcouncil.gov.in/press-release

### Supreme Court and ITAT

The Supreme Court Latest Orders page shows uploads through 7 November 2026, 14:47 IST. Tax/customs matters visible in that batch are already represented in the queue; no new substantive tax order body was resolved.

Official source: https://www.sci.gov.in/latest-orders/

The latest visible ITAT pronouncement material is a 6 November list. It is an index/schedule, not an individual judgment body; no new order PDF was verified.

Official source: https://itat.gov.in/

### DGTR / SETU

The official SETU Notifications page was refreshed. It shows:

- AD/AC/006/2026 — CPVC Resin and Compound questionnaire-response extension, published 5 November.
- AD/OI/062/2026 — Pentaerythritol questionnaire-response extension, published 6 November.
- AD/OI/053/2026 — Montelukast Sodium listing observation dated 7 November, already represented.
- Rows dated 8 November and 12 November are future-dated relative to this check and were not treated as already published.

Official source: https://setu.dgtr.gov.in/Notifications

#### Existing CPVC candidate enriched

Existing queue ID: `dgtr-nofication-qr-extension-cpvc-b3475145`.

The official detail page identifies case AD/AC/006/2026. The linked official PDF first-page text identifies F. No. 7/29/2026-DGTR, dated 5 November 2026, and grants further time for questionnaire responses through **2 December 2026** (the prior response date was 11 November).

- Detail page: https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-chlorinated-polyvinyl-chloride
- Official PDF: https://dgtr.gov.in/sites/default/files/2026-11/Nofication%20QR%20Extension_CPVC.pdf

The queue now records the SETU case ID, exact case-detail URL, date evidence, deadline and first-page text observation. The item remains `permission_required`; DGTR's website policy requires prior email permission before reproduction. The PDF was not downloaded or archived in this run. This is a metadata enrichment, not a new queue candidate or a duty-imposition notification.

### eGazette — Soda Ash cross-reference

The official eGazette home/search listing shows:

- Gazette ID: `CG-DL-E-07112026-277795`
- Publication date: 7 November 2026
- Ministry: Ministry of Commerce and Industry
- Subject: “Final Finding of Soda Ash SGQR”

This listing was cross-referenced to existing queue candidate `dgtr-ncv-english-soda-ash-ff-665d96b9`, which already represents the DGTR Soda Ash safeguard final finding (SETU case QR/OI/001/2026, listed 4 November).

The exact Gazette binary identity could not be verified. No second queue record was created. The candidate remains a DGTR final finding/recommendation, **not itself an operative Customs duty-imposition notification**. A separate Department of Revenue/Gazette duty notification must be verified before treating a duty as imposed.

Official listing host: https://egazette.gov.in/

The eGazette direct binary could not be retrieved in this check. Gazette weekly issues 277773, 277774 and 277776 remain scope-review leads; titles/index entries alone are not archived instruments.

## 2. Live queue and integrity correction

Live `documents[]` was parsed from main. The array contained 569 records and 569 unique nonblank IDs, with no duplicates. Several top-level counters and the 16:10Z integrity objects still said 546, even though the later 17:19Z queue update and LATEST checkpoint correctly reported 569.

The queue's counters and current integrity objects were reconciled to the live array.

| Metric | Verified after update |
|---|---:|
| Queue records | 569 |
| Unique IDs | 569 |
| Duplicate IDs | 0 |
| Direct `pdf_url` records | 319 |
| Candidate-only PDF URL records | 10 |
| No direct or candidate PDF URL | 240 |
| UTF-8 bytes | 2,298,791 |
| Unicode code points | 2,296,587 |

The queue file's final blob SHA after the update is `eab483825a371f11dc015e6c86e22dac85c4e09d`.

No queue IDs were added or removed in this run. The update corrects stale counts and enriches the two existing DGTR records.

## 3. Live manifest and media status

The manifest was fetched live and left unchanged.

| Metric | Live manifest |
|---|---:|
| Records | 2,708 |
| Downloaded-status records | 2,707 |
| Pending identity-verification records | 1 |
| Total manifest-declared bytes | 1,816,515,074 |
| Downloaded-status declared bytes | 1,815,693,206 |
| Pending declared bytes | 821,868 |

The sole pending record remains Titanium Dioxide Gazette 277401. Its first-page identity is unresolved; it is not counted as verified media.

The manifest's last persisted run summary is dated 7 November 2026, 14:16:57 UTC. It reports zero attempts, zero new files, zero bytes and zero failures, with permission and cooldown skips. This is stale summary metadata, not evidence of a fresh ingestion run.

### Protected notifications

The live manifest entries and actual Git LFS pointer files were checked:

| Document | Pointer OID / SHA-256 | Pointer size |
|---|---|---:|
| Notification 121/2026 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | 421,278 |
| DGIT(Systems) Notification 3 of 2026 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | 929,515 |
| Notification 141/2026 | `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061` | 323,675 |

Each pointer's OID and size match the live manifest record. The first two retain nested materialized-binary verification records; Notification 141 retains its recorded first-page verification. Payloads were not rematerialized in this run. None was requeued.

## 4. GitHub Actions and collector execution

The latest known ingestion workflow run was manually retried.

- Run [#844, attempt 2](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42397040835): failed at 18:11:25 UTC.
- Job runner ID: `0`.
- Steps executed: `0`.
- Logs: unavailable.
- The rerun API accepted the retry, but the job again failed before runner assignment. The exact infrastructure cause is not exposed.

Other recent failures:

- [#843](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42395991828), push: failed before steps; logs unavailable (previous job-log request returned 404 BlobNotFound).
- [#842](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42395989498), push: failed before steps.
- [#841](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42392064313), manual: failed before steps.
- [#840](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42387809892), scheduled: failed before steps.

The last known runner-reaching collector execution remains [#825](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42351899842): four attempts, four failures, zero new verified PDFs and zero new LFS bytes. Its explicit diagnostic was an empty response from the legacy Income Tax headless API; the other three failures were aggregated. That run reverified 33 existing priority LFS objects representing 36,369,157 existing payload bytes; those bytes were not new uploads.

The repository workflow declares `21 * * * *` UTC. Its enabled-state API flag remains unverified. The separate hourly automation is enabled and has no end date.

## 5. Source health and blockers

Web-side pages responded for Income Tax, CBIC-GST, GST Council, Supreme Court, DGTR/SETU and eGazette listing/search. These observations do **not** establish GitHub Actions runner reachability.

The last persisted runner sweep remains 50 pages checked, 36 responding and 14 failing:

- GSTAT: four strict-TLS certificate-chain failures. TLS verification was not disabled.
- DGTR: ten selected catalogue-node timeouts; general pages had responded.
- Legacy Income Tax API: eleven prior HTTP 403 failures; cooldown through 8 November 2026, 02:36:15 UTC.
- CESTAT: CAPTCHA-gated; no bypass.
- India Code: zero parseable links in the last runner sweep.
- eGazette: last recorded runner listing success 6 November 2026, 17:24:55 UTC; no fresh runner probe in this run. Direct web binary retrieval also remained unavailable.

No third-party mirror was used.

## 6. Historical coverage

The last full legacy archive audit (7 November 2026, 04:08:28 UTC) identified 267 PDFs without modern per-file verification metadata:

- 187 exact SHA matches with current official archive PDFs.
- 80 distinct hashes still requiring source, rights, identity and LFS review.

Highest-value gaps remain original/as-enacted Income-tax Acts and amendment history, Finance Acts/Bills/memoranda by year, Income-tax Rules 1962/2026 and corrigenda, GST Acts and post-2017 amendments, CBIC instruments, treaty texts/protocols, annual forms/schemas, and substantive SC/HC/ITAT/CESTAT/GSTAT decisions. No subject/year catalogue is complete.

## 7. Repository changes

- Queue counters, integrity objects and DGTR cross-references: commit `e617f93dc7b09e6e0e72d46587679579967a0f3d`; queue blob `eab483825a371f11dc015e6c86e22dac85c4e09d`.
- Source-registry live audit: commit `176ba37c603960862ee09cf5ec4320a5ce813fc6`; source-registry blob `9016b43b1319b2ab74a00bf0c70ab7885294af27`.
- Manifest blob unchanged: `e238eb461c60365066294b7d55cb9f8f06e3770e`.
- Main SHA at run start: `86b7bb23a5189a2859367c93e8559510e1204d6d`.
- Main tree at run start: `a859252107318a6bbda8d7bb5ef09994cfbf2854`, 4,209 entries, not truncated.

The manifest, coverage plan and backfill plan were not changed: no new binary passed the archival gate and no full subject/year catalogue was reconciled. The queue and source registry were read back after their updates. The final LATEST checkpoint records the report and final commit state.

## 8. Automation

The separate NeuroTrom task was directly checked: enabled=true, hourly recurrence, no end date, current run in progress. It was not paused or cancelled.

**Bottom line:** zero new unrepresented current-law publications, zero new queue IDs, two existing candidates enriched, zero verified PDFs and zero new LFS bytes. The live queue is 569 unique records; the manifest remains 2,708 records declaring 1,816,515,074 bytes. The queue counter mismatch is corrected. The collector workflow retry still fails before runner assignment, so the new collector code and tests have not been exercised by that run.
