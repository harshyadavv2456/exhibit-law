# Live-first Supreme Court order discovery and runner-allocation checkpoint

**Checkpoint:** 2026-11-21 07:17:48 UTC (12:47:48 IST)  
**Main snapshot before this report:** `8e7e75a594c76ff8e55ff607b5f8433f09a07062`  
**Previous reported checkpoint:** 2026-11-21 04:11:24 UTC (09:41:24 IST)

## New official listings discovered

The Supreme Court of India Latest Orders search index now shows four tax/revenue-related order listings uploaded on 21-Nov-2026, between 10:17:59 and 10:18:54 IST. Each carries an order date of 20-Nov-2026:

| Matter | Diary / case identifier | Portal upload time (IST) | Status |
|---|---|---:|---|
| The Principal Commissioner of Income Tax 25 v. Sunil Babulal Doshi | Diary 62229/2026 | 10:18:54 | New metadata-only order candidate |
| The Principal Commissioner of Income Tax 3 v. Spice Island Apparel Limited | Diary 32159/2026 | 10:18:09 | New metadata-only order candidate; official supplementary cause list says it is to be taken up with Diary 62229/2026 |
| Rakesh Dhamir v. Commissioner of Customs (Export) | Diary 60217/2026 | 10:18:28 | New metadata-only order candidate |
| Dr Smitas Herbal Laboratories v. Commissioner of Central Excise | C.A. 7937/2022; Diary 25788/2022 | 10:17:59 | New 20-Nov order listing; the repository already has a separate 16-Nov order candidate for this diary, so retain the order-date distinction |

Official evidence:
- Supreme Court Latest Orders: https://www.sci.gov.in/latest-orders/
- 20-Nov daily cause list, Court 9: https://api.sci.gov.in/jonew/cl/2026-11-20/M_J_1.pdf (confirms Diary 62229/2026 and 60217/2026)
- 20-Nov supplementary daily cause list, Court 9: https://api.sci.gov.in/jonew/cl/2026-11-20/M_J_2.pdf (confirms Diary 32159/2026 is listed with Diary 62229/2026)

**Classification and media gate:** these are official listing records, not verified substantive order bodies. The Supreme Court Latest Orders search result exposed the entries, but opening the dedicated page returned “No records found”; individual viewer-page opens were inaccessible through the web reader. No direct official PDF binary URL, raw `%PDF-` signature, parsed first page, final binary URL, byte count or SHA-256 was verified. Keep `pdf_url` empty, legal classification pending, and archive status metadata-only. Do not describe these as newly archived judgments.

The existing `scripts/queue_supreme_court_tax_orders.py` already builds case keys from diary number plus order date and deliberately leaves `pdf_url` empty until a direct official PDF is verified. That design can distinguish the new 20-Nov Dr Smitas order from the existing 16-Nov candidate. **Queue insertion of these four new order-date candidates is not confirmed in this checkpoint**: the current oversized queue could not be parsed through the connector, and the Actions runner did not start.

## Other official-source checks

- **Income Tax e-Filing:** Latest News page opened successfully. Latest dated statutory cards remain Notification 141/2026 (posted 06-Nov; instrument date 04-Nov) and Notification 139/2026 (posted 03-Nov; instrument date 30-Oct). No newer statutory release was verified. https://www.incometax.gov.in/iec/foportal/latest-news
- **CBIC Tax Information Portal:** search result still surfaces 10/2026-Central Tax (Rate), dated 28-Oct; opening the portal returned HTTP 502. No newer notification/circular was verified. https://taxinformation.cbic.gov.in/
- **GST Council:** press-release catalogue opened successfully; latest listed item remains the 08-Oct-2026 recommendations of the 57th meeting, nonbinding until implemented. https://gstcouncil.gov.in/press-release
- **ITAT:** search results show 20-Nov pronouncement lists and cause lists, not signed individual decisions; direct notice-board open timed out. No substantive judgment body was verified. https://itat.gov.in/judicial/notice_board
- **CESTAT:** final-order search page opened, but the results area was empty and the search is CAPTCHA-gated; no new signed tax order was verified. https://cestat.gov.in/final-order-status
- **eGazette:** no 21-Nov tax instrument was verified. Prior direct-host timeout and GitHub Actions TLS certificate failures remain unresolved; keep affected candidates pending and do not relax TLS.
- **MEA treaty sources and India Code:** not re-tested in this bounded window.

These are web-reader/search checks, not GitHub Actions runner tests.

## Live repository and archive state

- Main snapshot: `8e7e75a594c76ff8e55ff607b5f8433f09a07062`; recursive tree SHA matches the main commit; 4,458 tree entries.
- PDF paths: 2,726 total; 2,459 pointer-sized PDF entries and 267 ordinary Git PDF blobs. This is a tree inventory, not a payload re-hash.
- Current queue blob: `bd2df4dc9e1c5c106b3448044673358e70083e9a`, 4,512,042 bytes.
- Current manifest blob: `43c75e6ba480db3cd1c1482e3d1fe4629492ccda`, 5,310,878 bytes.
- The manifest's 06:19:10Z `last_run_summary` reports 1,022 queued and 1,022 remaining entries; attempted entries 0; new files 0; downloaded/archived bytes 0; failures 0. The same summary reports 890 permission skips, two item-retry cooldown skips (`www.naa.gov.in`, `www.sci.gov.in`), and an active `www.incometaxindia.gov.in` cooldown until 2026-11-22T05:11:04Z after 11 HTTP 403 failures.
- The portal discovery summary at 06:17:31Z reports 60 pages checked, zero new candidates, one existing metadata candidate enriched, and six index failures. The legacy Income Tax headless API sweep was skipped under cooldown.
- The current manifest document array was unchanged in the 06:25:05Z main commit compared with the last parsed snapshot. Last parsed counts therefore remain **2,716 records / 2,714 unique IDs / 2 duplicate IDs; 2,715 downloaded / 1 pending; 1,820,669,294 manifest-declared bytes**. The current multi-megabyte JSON was not fully re-parsed through the connector, and these remain manifest claims, not fresh binary verification.
- Protected Notification 121/2026 pointer was re-read on main: OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, pointer size 421,278 bytes. DGIT(Systems) Notification 3 of 2026 pointer: OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, pointer size 929,515 bytes. Both pointer texts match the last parsed manifest records; neither was requeued. The LFS payloads were not rematerialized or rehashed.

## Workflow result

- Existing authoritative workflow: `.github/workflows/ingest-official-pdfs.yml`; YAML still declares hourly `21 * * * *` UTC, strict TLS, new-release discovery before ingestion, and historical backfill after discovery.
- Actions run [#994](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44861729677), attempt 4, failed again before runner allocation. Job 136771469463 had **zero steps**; log retrieval returned **404 BlobNotFound**. The authorized failed-job rerun was accepted, but no runner-side tests, source-host probes, collector attempts, downloads or LFS writes occurred.
- **New verified PDF binaries: 0. Actual LFS payload bytes added: 0. Collector attempts: 0. Document retrieval/validation failures: 0 because the runner never started.** The workflow failure is an infrastructure/runner-allocation failure, not a document-level download failure.
- No workflow schedule or automation setting was changed. The workflow's enabled state was not independently confirmed through a workflow-state endpoint.

## Historical gaps still open

Highest-value gaps remain: original/as-enacted Income-tax Act 1961 and its amendment/commencement chain; original Income-tax Rules 1962 and S.O. 969(E); year-wise Finance Acts, Bills and memoranda (especially 2009–2014); Income-tax Act 2025 and Rules 2026 versions/transitions; post-2017 GST Acts, Rules and CBIC instruments; DTAA/TIEA/MoU texts and protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; 21 unmatched LFS pointers; the unmanifested Finance Act 2025 PDF pointer; pending Titanium Dioxide Gazette 277401 identity; and 278 unindexed archived documents. No subject/year family is complete.
