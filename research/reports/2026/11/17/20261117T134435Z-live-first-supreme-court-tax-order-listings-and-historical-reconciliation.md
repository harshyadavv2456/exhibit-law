# NeuroTrom AI Tax-Law Collector — live-first run report

**Checked:** 2026-11-17T13:44:35Z (2026-11-17 19:14:35 IST)  
**Previous full release check:** 2026-11-17T10:14:38Z  
**Run-start main:** `2750db42435c741736394f3e0215e14eaddf04dd`  
**Run-start Git tree:** `40c045c49c5ff6105756cd4da7284d1853217a32`

## New official release discovery

Nine new tax-relevant Supreme Court order-listing candidates were discovered on the official [Latest Orders](https://www.sci.gov.in/latest-orders/) page. Their displayed order dates are 16–17 November 2026 and their upload timestamps fall between 16:37:36 and 18:02:31 IST on 17 November, all after the previous full check. They have been added idempotently to `research/download-queue.json` as metadata-only candidates:

| Case | Case / diary number | Order date | Official listing upload |
|---|---|---:|---:|
| Additional Director, DGGI Nagpur v. Umakant Gopalrao Modak | SLP(C) 34951/2026; Diary 40286/2026 | 16-Nov-2026 | 17:34:51 IST |
| ITC Ltd. v. Assistant Commissioner of Commercial Taxes (LTU and INT) | SLP(C) 28364–28369/2026; Diary 48635/2026 | 16-Nov-2026 | 17:13:17 IST |
| Commissioner of Central Excise, Thane II v. ICICI Bank Ltd. | C.A. 4784/2024; Diary 47314/2023 | 17-Nov-2026 | 16:37:36 IST |
| M/s Credence International v. ADG, DRI Kolkata | SLP(C) 38953/2026; Diary 69158/2026 | 16-Nov-2026 | 18:02:31 IST |
| Assistant Commissioner, CGST & Central Excise Coimbatore IV v. M/s Akshaya Building Solution | Diary 59765/2026 | 16-Nov-2026 | 17:27:20 IST |
| Commissioner of Trade and Taxes, Delhi v. H.G. International | Diary 44400/2026 | 17-Nov-2026 | 17:46:38 IST |
| Deputy Commissioner of Income Tax v. Zydus Infrastructure Pvt. Ltd. | SLP(C) 30763/2026; Diary 43572/2026 | 17-Nov-2026 | 16:48:16 IST |
| Principal Commissioner of Income Tax (Central) v. Waterline Hotels Pvt. Ltd. | SLP(C) 1580/2026; Diary 68418/2025 | 16-Nov-2026 | 17:07:37 IST |
| M/s Johnson Lifts Pvt. Ltd. v. Commissioner of Income Tax | SLP(C) 6295/2025; Diary 5735/2025 | 17-Nov-2026 | 16:51:51 IST |

The Supreme Court page is an official listing, not the signed order body. No direct PDF binary or first-page identity was resolved for these nine items; their `pdf_url` fields remain blank, and no holding/substantive disposition is inferred. The Supreme Court website policy permits accurate reproduction with prominent source acknowledgement but excludes third-party material; item-level third-party review remains required before any media retrieval/reproduction.

**No new binding tax instrument, notification, circular, dated guidance/form version, GST Council material or treaty protocol was verified in this check.** The Income Tax Department still lists Notification 141/2026 (06-Nov) and Notification 139/2026 (03-Nov) as its newest statutory items; both are already downloaded in the live manifest. CBIC's Tax Information Portal shows 28-Oct notification entries and a 13-Nov last-updated date. GST Council's 03-Nov Office Memorandum was already queued in the previous check under a prior-written-permission hold.

Other court/tribunal checks:
- GSTAT homepage shows the 03-Nov BharatKosh circular and 01-Aug bench reconstitution; its official `/orders` table returned zero rows. The e-Journal page reports coverage through 31-Aug-2026.
- CESTAT surfaced a 17-Nov administrative adjournment notice for Division Bench matters listed on 17–18 Nov. It is not a substantive tax judgment/order; final-order search remains CAPTCHA-gated.
- ITAT surfaced 17-Nov cause/pronouncement lists only, not signed individual decisions.
- Allahabad High Court's 17-Nov consolidated cause list includes tax-writ categories; it is a hearing schedule, not a decision body.
- eGazette direct opening timed out. No Gazette instrument was classified from an index row alone.
- Canonical India Code could not be opened in the web reader. No new Act/amendment or treaty protocol was verified.

## Queue and manifest

- Queue before this run: **946 / 946 unique**.
- New queue IDs: **9**; queue after this run: **955 / 955 unique**, zero duplicate/blank IDs.
- Direct PDF URLs: **367**; candidate PDF URLs: **79**; candidates with neither direct nor candidate PDF URL: **514**.
- Live manifest: **2715 records / 2713 unique IDs / 2714 downloaded-status / 1 pending**; declared bytes **1820048742**.
- New PDFs verified by this run: **0**. Actual LFS payload bytes added by this run: **0**. The nine new case records are listing-only; no media was attempted.
- Since the previous full check, the live manifest gained one historical record: **Finance Act, 2010 (Act No. 14 of 2010)** from an official Meghalaya Gazette republication, archived at 12:27:30Z. The manifest records 200,571 actual bytes, SHA-256 `b4bf6284a7526563eb916229b9b32a8fcb10bad14aec827fb89f66ebfa3eab75`, strict-TLS/PDF-signature/first-page verification, and the live LFS pointer has the same OID and `size 200571`. This is a prior/intervening archive operation, not an upload performed by this run; the payload was not re-fetched/rehashed now. It is a State Gazette republication, **not** the original Gazette of India binary.
- Live tree: **2725 PDF paths**, **2458 LFS pointer-text files**, **267 ordinary Git PDFs**. The new Finance Act 2010 pointer was individually checked against its manifest record. The last archive-wide crosswalk still had 21 unmatched pointers; no full payload rehash/crosswalk was run here.
- Notification 121/2026, DGIT(Systems) Notification 3/2026, Notification 141/2026 and Notification 139/2026 remain downloaded. The 121/2026 and 3/2026 live LFS pointer OIDs/sizes still match their manifest SHA-256/byte counts; neither was requeued.

## Source hosts and blockers

**Responded at the web-research layer:** Supreme Court latest orders, Income Tax e-Filing latest news, GSTAT home/orders, CESTAT home/notice, ITAT notice board, Allahabad High Court cause list, GST Council press-release surface, and CBIC Tax Information Portal search/index.

**Blocked or limited:** eGazette direct page timed out; CBIC Tax Information Portal direct retrieval timed out despite the index being visible; canonical `indiacode.gov.in` could not be opened; CESTAT final-order search is CAPTCHA-gated. Legacy `www.incometaxindia.gov.in` remains on an 11-failure HTTP 403 cooldown until 17:56:55Z and was not retried. Prior runner-side eGazette SSL certificate-verification/DNS failures and GSTAT/India Code TLS failures remain recorded.

These are web-reader observations only. **No runner-side host test occurred** because the Actions job did not allocate a runner.

## GitHub Actions

Scheduled workflow [run #965](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44018057682) had **8 failed attempts (1–8)**. Every attempt's `download-and-commit` job had `runner_id=0` and zero visible steps; the latest job was `134074059291`. The latest log retrieval returned 404 `BlobNotFound`, so the underlying runner-allocation error is not exposed. Collector attempts: **0**; downloader attempts: **0**; downloader failures: **0**. Push-triggered download jobs #966 and #967 also failed with zero steps. The workflow YAML still declares hourly cron `21 * * * *` and discovery-first steps; the separate hourly automation remains enabled with no end date. No schedule was paused or disabled.

## Highest-value historical gaps remaining

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history; the accessible India Code text is a later partial/consolidated compilation.
2. Income-tax Act, 2025 commencement and amendment chain.
3. Finance Acts/Bills/memoranda by year, especially 2011–2014 and original Gazette binaries; Finance Act 2010 now has a Meghalaya Gazette republication, but the original Gazette of India binary remains unresolved.
4. Income-tax Rules, 1962 and 2026, amending notifications/corrigenda, annual forms, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC notifications/circulars/orders.
6. DTAA/TIEA/treaty protocols and substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions.
7. Reconciliation of the 21 previously unmatched LFS pointers and archive-wide payload rehash.

**Coverage remains incomplete.** Subject/year catalogues are not reconciled, and no completeness claim is made.
