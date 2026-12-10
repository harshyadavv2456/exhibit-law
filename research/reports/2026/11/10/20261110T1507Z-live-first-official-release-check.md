# Live-first official-release and integrity check — 10 November 2026, 20:37 IST

## Live repository state

- Repository: [harshyadavv2456/NeuroTrom-legal](https://github.com/harshyadavv2456/NeuroTrom-legal)
- `main` at run start: `71df550564cba4523c26bc11c510c46bebea1772`
- Recursive tree: `b3b1396f0693a30a2c4db9146af5f6d2c841aa48` — 4,296 entries, not truncated.
- Live blob SHAs at run start:
  - `research/download-queue.json`: `ae000bf85e718a8b0424bad5e0966d6fbb14d1a0` (3,986,019 bytes)
  - `research/download-manifest.json`: `6f1d0de3fcfed407e5082c9881c7f173167574c5` (5,249,724 bytes)
  - `research/source-registry.json`: `b1eb8e0ff0fb7168f3bd64d414f5279c96a04c6d` (2,847,299 bytes)
  - `research/LATEST.md`: `77aab36b67e989a3f7d8e7e6c8cd605c464a05b0`
  - `research/COVERAGE.md`: `d837c7e88f2fa49af16cd24ea2eac49abcdd64ad`
  - `research/backfill-plan.md`: `314a350f657a8ed84ecf6405cf32b332fa154277`
  - `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`

## New-release discovery

Two official DGTR documents dated **10 November 2026** were re-confirmed from the DGTR homepage, case pages and linked official PDFs. Both were already in the live queue at run start; **0 new queue IDs** were needed.

1. **Copolymer Polyol — questionnaire-response extension**
   - Queue ID: `dgtr-extension-of-timeline-cpp-fc533e9f`
   - File No. `6/66/2026-DGTR`; Case ID `AD/OI/067/2026`
   - Page-1 text identifies the 10-Nov document and extends the questionnaire-response deadline from 17-Nov to **30-Nov-2026**.
   - This is a procedural extension notice, not a duty-imposition notification.
   - [Official DGTR case page](https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-imports-copolymer-polyol-hydroxyl-value-235?blink=9405) · [Official PDF](https://dgtr.gov.in/sites/default/files/2026-11/Extension%20of%20Timeline-CPP.pdf)

2. **Copper Tubes and Pipes — PUC/PCN methodology in CVD sunset review**
   - Queue ID: `dgtr-puc-pcn-notification-acb0c3eb`
   - File No. `7/27/2026-DGTR`; Case ID `CVD (SSR) 001/2026`
   - Page-1 text identifies the 10-Nov document. It settles the product-under-consideration scope at this stage and expressly states that no PCN methodology is being adopted.
   - This is a procedural PUC/PCN communication, not a duty-imposition notification or enacted law. The queue's existing `notification-candidate` class should not be promoted to statutory law.
   - [Official DGTR case page](https://www.dgtr.gov.in/en/countervailing-duty-investigation/initiation-countervailing-duty-investigation-concerning-imports-0?blink=9404) · [Official PDF](https://dgtr.gov.in/sites/default/files/2026-11/PUC%20PCN_notification.pdf)

### Reproduction restriction

The [DGTR Website Policy](https://www.dgtr.gov.in/en/website-policy) says section 1 requires prior permission by email before reproducing website material and excludes third-party-copyright content; section 2 allows direct linking without prior permission. Both items remain `permission_required` and appear in the manifest's permission-skip list. The official web reader exposed page-1 text, but **no raw PDF binary was downloaded or parsed locally**. No PDF signature, local byte count, SHA-256 or LFS payload was established for either item. They are not archived.

## Queue and manifest

| Measure | Live value |
|---|---:|
| Queue records / unique IDs / duplicates | 890 / 890 / 0 |
| Direct PDF URLs | 340 |
| Candidate PDF URL records | 58 |
| Candidate-only PDF URL records | 53 |
| Records with no direct or candidate PDF URL | 497 |
| Queue UTF-8 bytes | 3,986,019 |
| Manifest records | 2,708 |
| Manifest status: downloaded / pending identity | 2,707 / 1 |
| Manifest PDF-path records | 2,697 |
| Total manifest-declared bytes | 1,816,515,074 |
| PDF-path manifest-declared bytes | 1,811,249,274 |
| Structured media-verification records / recorded actual bytes | 33 / 36,369,157 |

The manifest's last collector summary is timestamped **14:46:41Z** and is not a new run: 0 attempts, 0 new files, 0 downloaded bytes, 0 archived bytes, 0 failures, 766 permission skips and 15 per-item retry-cooldown skips. The active manual source cooldown is `www.incometaxindia.gov.in` until **18:38:49Z** after repeated HTTP 403 responses. Per-item cooldown hosts include `egazette.gov.in` and `www.naa.gov.in`.

## PDF/LFS tree crosswalk

The live tree has 2,718 PDF paths: 2,451 pointer-text blobs (321,223 bytes of pointer text) and 267 ordinary Git PDF blobs (258,143,183 bytes). The 2,451 pointer texts include 2,431 under `documents/official/` and 20 sample pointers. Of the official pointers, one Finance Act 2025 pointer is not in the manifest; the other 2,430 are manifest-tracked. All 2,697 manifest PDF paths exist in the tree. There are 21 unmanifested PDF paths: one Finance Act 2025 pointer and 20 sample pointers.

The manifest declares 1,553,106,091 bytes of LFS payload. This is a declared payload measure, not a fresh payload download or full rehash. Pointer-text bytes are not payload bytes. The 267 ordinary Git PDF blobs remain a separate legacy-media workstream. No media was added in this check.

## Protected notifications

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain in the live manifest as `downloaded`, with `media_verification.status=verified`. Their current LFS pointer texts match the manifest OID/size:

- Notification 121/2026: 421,278 bytes; SHA-256/OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256/OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Neither appears in the live queue. Their payloads were not freshly downloaded or rehashed in this pass; pointer-to-manifest consistency was checked. Neither was requeued.

## Actions and runner status

The authoritative workflow remains configured with hourly cron `21 * * * *` UTC. Latest Actions run: [#915](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42825592684), scheduled at 13:33:25Z, conclusion `failure`. Its only job (129861935687) reports no steps; log retrieval returns 404 `BlobNotFound`. The runner did not reach the workflow steps, so there were no runner-side source checks or ingestion attempts. This is not evidence of a collector-code failure or a successful ingestion.

## Source observations

- **Responded:** DGTR official homepage, case pages, linked PDF text extraction and website policy; GST Council press-release index; CBIC-GST homepage.
- **Search-only / direct access limited:** CBIC Tax Information Portal search index still surfaces 28-Oct Notification 10/2026-Central Tax (Rate), while direct open timed out; eGazette search index showed 10-Nov Railways and Road Transport & Highways entries, not tax, while direct open returned `DisabledError`; Income Tax e-Filing latest-news responded (latest dated entries 06-Nov and 03-Nov are already represented; the 27-Oct Seventh Amendment Rules item is a proposal); the legacy www.incometaxindia.gov.in notifications route returned 403.
- **No new decision body confirmed:** Supreme Court/High Court searches did not surface a new substantive tax judgment; Delhi High Court results were cause lists; ITAT direct open timed out.
- **Runner reachability:** not tested this pass because Actions #915 failed before visible steps. Previously recorded strict-TLS blockers for eGazette, CBIC Tax Information Portal and GSTAT remain unresolved; TLS verification was not disabled.

## Historical backfill

No historical candidate or official historical PDF URL was added in this pass. The official India Code search result for Finance Act 2010 resolved only to a Central Sales Tax section-78 extract, not the complete Act. The previously identified Meghalaya state-Gazette republication remains a source lead, not the original Gazette of India issue; rights and raw-binary identity checks remain pending. The India Code eCourtsIndia search result was not used as an official source.

Highest-value gaps remain: original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 as-enacted text and commencement/version history; Finance Acts 2009–2014; complete Income-tax Rules 1962/2026 and corrigenda; original GST Acts and CBIC notification/circular/order series; treaties and protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and the full PDF/LFS payload, signature, first-page, final-URL and SHA-256 audit.

**Run delta:** 2 official DGTR procedural releases reconfirmed and already queued; 0 additional queue IDs; 0 new verified PDFs; **0 actual LFS bytes uploaded**; 0 collector attempts; 0 collector failures recorded in the last manifest summary (which predates this check). Coverage remains incomplete.
