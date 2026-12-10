# NeuroTrom live-first tax-law collector checkpoint — 18 November 2026

**Checked:** 2026-11-18 13:56:33 UTC (19:26:33 IST)  
**Discovery window:** after the previous successful release sweep at 2026-11-18 11:15:00 UTC through this check.  
**Repository:** `harshyadavv2456/NeuroTrom-legal`, branch `main`.

## Executive delta

- **New enacted/binding tax instruments verified:** 0.
- **New official Supreme Court tax-relevant order listings discovered:** 10. All are **metadata-only candidates**, not verified decision bodies. Ten idempotent queue records were added at 13:37:05 UTC.
- **New substantive tax judgment/order bodies verified:** 0.
- **New PDF binaries verified:** 0.
- **Actual LFS payload bytes added:** 0.
- **Collector/downloader attempts:** 0; the GitHub Actions jobs failed before runner allocation, so these are not downloader failures.
- No new CBDT/e-Filing, CBIC, Gazette, GST Council, treaty or India Code instrument was verified in this window.

The Supreme Court listing was rechecked at 19:00:53 IST. It showed later non-tax uploads, but no additional tax-title case after the 18:23:57 IST Ashok Kumar Manish Kumar HUF listing.

## New Supreme Court listing candidates

Official source: [Supreme Court of India — Latest Orders](https://www.sci.gov.in/latest-orders/). The order date and the listing-upload timestamp are recorded separately because an order can be uploaded after its order date.

| Case shown on official listing | Proceeding / diary number | Order date | Listing upload (IST) |
|---|---|---:|---:|
| Pr. Commissioner of Income Tax v. SVP Industries Limited | SLP(C) 40083/2026; Diary 64504/2026 | 17-Nov-2026 | 16:51:29 |
| Belve Vyavasaya Seva Sahakari Sangha Ltd. v. Commissioner of Income Tax (Appeals) | Diary 60850/2026 | 17-Nov-2026 | 16:50:01 |
| Income Tax Officer v. Crescent Amity Realtors Private Limited | Diary 23633/2024 | 17-Nov-2026 | 16:54:03 |
| Principal Commissioner of Customs v. M/s Samsung India Electronics Pvt. Ltd. | C.A. 8412–8425/2026; Diary 502/2026 | 18-Nov-2026 | 16:57:14 |
| Commissioner Trade and Taxes v. Garg Roadlines | C.A. 9421/2017; Diary 17928/2017 | 18-Nov-2026 | 17:02:32 |
| Pernod Ricard India Pvt. Ltd. v. Excise Department | Diary 52487/2026 | 16-Nov-2026 | 17:05:49 |
| Commissioner of Customs, Nhava Sheva-V v. M/s BenQ India Private Limited | Diary 47151/2026 | 17-Nov-2026 | 17:28:31 |
| CGST and Central Excise v. M/s Indore Treasure Market City Pvt. Ltd. | SLP(C) 576/2025; Diary 55662/2024 | 17-Nov-2026 | 17:49:58 |
| Commissioner of Income Tax v. Maruti Suzuki India Ltd. | C.A. 3953/2017; Diary 21840/2016 | 18-Nov-2026 | 17:55:06 |
| Joint Commissioner of Income Tax v. Ashok Kumar Manish Kumar HUF | SLP(C) 40264/2026; Diary 67250/2026 | 18-Nov-2026 | 18:23:57 |

Queue records added (10, unique, metadata-only):
- `sc-order-diary-64504-2026-2026-11-17`
- `sc-order-diary-60850-2026-2026-11-17`
- `sc-order-diary-23633-2024-2026-11-17`
- `sc-order-diary-502-2026-2026-11-18`
- `sc-order-diary-17928-2017-2026-11-18`
- `sc-order-diary-52487-2026-2026-11-16`
- `sc-order-diary-47151-2026-2026-11-17`
- `sc-order-diary-55662-2024-2026-11-17`
- `sc-order-diary-21840-2016-2026-11-18`
- `sc-order-diary-67250-2026-2026-11-18`

**No PDF URL was invented.** Each record has `pdf_url` blank, `official_pdf_binary_verified=false`, direct-PDF resolution pending, and case-body/reproduction review pending. The Supreme Court viewer URLs tested for Diary 67250/2026 and Diary 21840/2016 returned only a generic/loading HTML shell, not a decision PDF or order text. Do not cite a holding or treat these as substantive precedent until the exact official order is retrieved and its first page and body are checked.

## Official source checks

| Official surface | Result in this run |
|---|---|
| [Income Tax e-Filing — Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Page responded. Latest dated statutory entries remain 06-Nov-2026 (Notification 141/2026, dated 04-Nov) and 03-Nov-2026 (Notification 139/2026, dated 30-Oct). No newer dated instrument appeared. |
| [Supreme Court — Latest Orders](https://www.sci.gov.in/latest-orders/) | Page responded and was refreshed through 19:00:53 IST. Ten in-window tax/customs/excise/GST case listings were queued metadata-only. No individual decision PDF body was resolved. |
| eGazette | Search/index results exposed 18-Nov uploads, but no CBDT/CBIC/Ministry of Finance tax item was identified among the visible latest entries. Direct page opening returned a reader DisabledError. The prior GitHub Actions `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; TLS was not weakened. |
| CBIC / CBIC Tax Information | No new instrument verified. Direct `taxinformation.cbic.gov.in` retrieval timed out in this pass. |
| GST Council | No new dated Council publication verified; direct news-page retrieval was unavailable in this pass. |
| ITAT | Search-visible 18-Nov noticeboard/What's New material was cause-list or pronouncement-list metadata, not a signed substantive decision body. Direct What's New retrieval timed out; no cause list was queued as a judgment. |
| Delhi High Court | Search-visible 18-Nov pronouncement/cause-list material did not provide a signed tax judgment body. Cause lists were not queued as decisions. |
| CESTAT / GSTAT | CESTAT final-order search remains CAPTCHA-gated; no bypass attempted. Prior GSTAT runner TLS-handshake failures remain untested in this run. |
| Legacy Income Tax host | `www.incometaxindia.gov.in` was not retried while its recorded HTTP 403 cooldown remained active until 18:27:04 UTC. |

**Runner distinction:** these are web-reader/search observations. No GitHub Actions runner was allocated, so there were no runner-side DNS/TLS/HTTP probes. Do not label any host as runner-tested, runner-working or runner-failing from these observations.

## Historical backfill recheck

- Official India Code text search again exposed **THE INCOME-TAX ACT, 1961, Act No. 43 of 1961**, dated 13-Sep-1961; section 1(3) states general commencement on 1-Apr-1962. The body contains later amendment footnotes, including Act 7 of 2019, section 8 (effective 1-Apr-2020). The exact last amendment incorporated and binary completeness remain unverified. This is a consolidated/annotated text candidate, **not** the original as-enacted Act. The web text preview is not a raw PDF download, signature check, byte count, SHA-256 or LFS verification. Reproduction terms remain unresolved.
- Official CBDT amendment notifications dated 19-Aug-2016 and 24-May-2018 confirm that the principal Income-tax Rules, 1962 were published by **S.O. 969(E), 26-Mar-1962**. Those later amendment notifications are references only; the original S.O. 969(E) Gazette binary was not located. The original Rules candidate remains separate from the consolidated Rules candidate.
- No historical candidate was archived and no historical PDF was verified in this run. The existing historical queue remains active; coverage is not complete.

## Live repository and media state

- Start main SHA: `02200260868614812b856cfc561931f561cdee9d`.
- Queue-update commit: `1d888bfab37de2ced2e15eb715f979b6b8b01b3b`.
- Tree immediately after the queue update: `224e4acc71dd1b29ca1c803f4d5c109ebe895a6f` (4,426 entries).
- Queue: **996 records, 996 unique IDs, 0 duplicate IDs**; queue blob `fe85a91cc968488827622ff7c31358b8a351ac1b`.
- Manifest: **2,715 records, 2,713 unique IDs, 2 duplicate IDs**; 2,714 marked downloaded and 1 pending identity verification. Manifest-declared bytes: **1,820,048,742** (downloaded-declared 1,819,226,874; pending-declared 821,868). Manifest blob `6fbe4447cad638495646edbc45a3b1964473dd5d` was unchanged.
- Manifest-declared bytes are not a fresh re-download or archive-wide rehash. No PDF payload or LFS object changed in this run.
- Notification 121/2026 remains `downloaded` (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`). Notification 3 of 2026 / Form 98 remains `downloaded` (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`). Their live Git LFS pointer text OIDs and sizes match the manifest records. Neither was requeued. The actual LFS payloads were not re-downloaded or rehashed in this run.
- Last full pointer crosswalk remains 2,458 LFS pointer paths, 267 ordinary Git PDF paths and 21 unmatched pointer paths; no fresh full payload rehash was performed. New LFS payload bytes added in this run: **0**.

## GitHub Actions execution

The current workflow file `.github/workflows/ingest-official-pdfs.yml` remains unchanged at blob `0739c35bcdef02cc511fc8e47218dba91e8b0df8`. It declares `21 * * * *` UTC and orders current-release discovery before queue processing and ingestion.

- Latest observed scheduled run: [#974](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44237650609), live API reports attempt 2, conclusion `failure`, job 134641122789, zero visible steps.
- Latest observed push run: [#975](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44268865464), attempt 3, conclusion `failure`, job 134730035787, zero visible steps.
- Both job-log retrievals returned 404 `BlobNotFound`. No runner allocation, discovery script, downloader, manifest update or LFS upload occurred. No Actions run for this workflow was observed after the 08:39 UTC push run; no scheduled run was observed after the 04:29 UTC scheduled run. The workflow's enabled flag was not directly readable through the available API response; its YAML schedule remains present.
- The separate hourly automation remains enabled with no end date. Do not pause or disable it.

## Highest-value open gaps

1. Original/as-enacted Income-tax Act, 1961 and a year-by-year amendment/commencement chain.
2. Original Income-tax Rules, 1962 promulgation (S.O. 969(E)) and complete amendment/corrigendum history; exact-version reconciliation for the 2026 Rules.
3. Finance Acts, Bills and memoranda by year, including the remaining 22 Bill/memorandum records (21 PDF components plus one HTML-only record) with rights and source verification.
4. Post-2017 CGST/IGST/UTGST/Compensation Act amendments, Rules, CBIC notifications/circulars/orders, and annual forms/schema/validation rules.
5. DTAA/TIEA/MoU texts and protocols, subject to each official source's reuse terms.
6. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; listing metadata and cause lists are not substitutes.
7. Resolve the 21 unmatched LFS pointer paths and complete a payload-level archive rehash. Do not claim full coverage.

**Status:** queue discovery advanced by 10 metadata-only Supreme Court candidates; no verified media ingestion. Historical coverage remains incomplete.
