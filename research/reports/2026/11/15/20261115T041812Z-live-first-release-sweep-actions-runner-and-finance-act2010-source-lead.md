# NeuroTrom AI Tax-Law Collector — live-first release sweep, Actions retry and Finance Act 2010 source lead

**Checked:** 15-Nov-2026 04:18:12 UTC (09:48:12 IST)  
**Discovery window:** 15-Nov-2026 00:09:31–04:18:12 UTC  
**Main at run start:** `ca3459a7e8083744920e6a06e9cc6c4ae1fb48f3`  
**Main before documentation refresh:** `776a10c18c7f81c774a750b206f92a62f51ba35e`

## 1. New official releases — primary workstream

- Newly verified binding tax instruments: **0**
- New dated statutory guidance/form/schema versions: **0**
- New substantive tax judgment/order bodies: **0**
- New current-release queue IDs: **0**
- New verified PDFs: **0**
- Actual LFS payload bytes uploaded: **0**

Official catalogue checks:

- [Income Tax Department — Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) responded. Latest dated items remain 06-Nov-2026 Notification 141/2026 (instrument dated 04-Nov; effective 01-Apr-2026), 03-Nov Notification 139/2026 (dated 30-Oct), and the 27-Oct Seventh Amendment Rules proposal. No new item in this window.
- [CBIC-GST](https://cbic-gst.gov.in/) responded. What's New remains HSNS Cess Notification 03/2026, Advisory 09/2026, Notifications 02/2026 and 01/2026, and HSNS Act 35/2025. No new item in this window.
- [GST Council — What's New](https://gstcouncil.gov.in/what-s-new) responded. Latest substantive material remains the 57th GST Council meeting recommendations and FAQs dated 08-Oct-2026. Recommendations remain nonbinding until implemented by operative instruments.
- [eGazette](https://egazette.gov.in/) search indexing surfaced 13 recent 14-Nov rows with visible subjects including Road Transport, Railways, BIS, TRAI, Rajya Sabha and Chemicals/Fertilizers. None of the returned titles identified a Finance/Revenue/CBDT/CBIC tax instrument. Weekly issues CG-DL-W-14112026-277905, 277906 and 277907 remain already-queued scope-review candidates; their PDFs were not inspected.
- [ITAT Notice Board](https://itat.gov.in/judicial/notice_board) search results show 13-Nov pronouncement/cause lists, not individual signed order bodies. Direct page open timed out.
- [CESTAT](https://cestat.gov.in/) homepage responded; final-order search remains CAPTCHA-gated.
- [GSTAT](https://www.gstat.gov.in/) search results report its E-Journal through 31-Aug-2026 and a 03-Nov BharatKosh circular; direct open timed out. No new substantive judgment body was verified.
- [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) direct open timed out. No new tax decision body was verified.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) search indexing still surfaces 28-Oct-2026 Notification 10/2026-Central Tax (Rate); direct open timed out.

No index title was treated as proof of PDF media or substantive legal content.

## 2. Historical backfill — alternate Finance Act 2010 source

An existing historical queue record was enriched (no new queue ID) with an official State Gazette republication:

- Candidate: `central-finance-act-2010-act-14-2010-original-text-pending`
- Alternate official PDF: https://megpolice.gov.in/sites/default/files/Meghalaya_Finance_Act_2010.pdf
- First-page text identifies **The Gazette of Meghalaya, No. 3, Part VII, 16-Feb-2012**. A notification dated 14-Oct-2011 republishes the Central Act for general information.
- The republication identifies **Finance Act, 2010 (Act No. 14 of 2010)** and states the original Gazette of India publication date as **10-May-2010**.
- Section 1(2) states sections 2–56 are deemed to have come into force on 01-Apr-2010, save as otherwise provided. No single commencement date is assigned to the entire Act.
- [Meghalaya Police Terms of Use](https://megpolice.gov.in/terms-use) reserve copyright and permit reproduction for non-commercial research, private study, review and news reporting with attribution; other reproduction is not permitted without authorization. No written permission is recorded. The candidate remains metadata-only: `pdf_url` is blank, `primary_source_verified=false`, and no media is archived.
- The previously referenced Legislative Department static PDF was inspected and rejected: it is a 589-page 2014 Committee report on Central Acts, not Finance Act 2010.

The exact original Gazette of India binary remains unresolved. This is an official republication lead, not the original issue and not an archived PDF.

## 3. Live repository state

- Queue: **938 records / 938 unique IDs / 0 duplicates**; **361** direct PDF URLs; **79** candidate PDF URLs (74 candidate-only); **503** without either direct or candidate PDF URL. Current queue UTF-8 size: **3,585,795 bytes**.
- Manifest: **2,714 records / 2,712 unique IDs / 2 duplicate IDs**; **2,713 downloaded-status** and **1 pending identity**; **1,819,848,171 manifest-declared bytes**. These are declarations, not a fresh full binary rehash.
- Manifest's last collector summary is stale at **2026-11-14 20:17:38 UTC**. No current collector summary exists.
- Latest complete PDF/LFS crosswalk: **2,724 PDF paths**, **2,457 LFS pointer texts / 322,010 Git bytes**, **2,436 manifest-matched pointers declaring 1,556,439,188 payload bytes**, **267 ordinary-Git PDFs / 258,143,183 Git bytes**, and **21 unmatched pointer paths**. Full LFS payload rehash was not performed.
- Notification 121/2026 remains downloaded and manifest-media-verified: 421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; its current LFS pointer OID and size match.
- DGIT(Systems) Notification 3 of 2026 remains downloaded and manifest-media-verified: 929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; its current LFS pointer OID and size match.
- Neither protected notification was requeued. Their prior binary-verification records are retained; underlying LFS payloads were not rehashed in this run.

## 4. Actions and runner status

[Workflow run #948](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43669262359), attempt 3, failed before visible steps:

- Job: `132696250906`
- `runner_id=0`, empty runner name, **0 steps**
- Job-log retrieval returned **404 BlobNotFound**
- No runner allocation, collector execution, source probes, ingestion attempts or collector failures occurred.

The workflow YAML still declares hourly cron `21 * * * *` UTC. The separate hourly automation remains enabled with no end date. The GitHub reader does not expose a reliable workflow enabled-state flag. No schedule was paused or disabled.

## 5. Source-host observations

- Web-research access worked: `www.incometax.gov.in`, `cbic-gst.gov.in`, `www.gstcouncil.gov.in`, CESTAT homepage, and the official Meghalaya Police PDF/terms pages.
- Search-index only: `egazette.gov.in`, `taxinformation.cbic.gov.in`, ITAT notice board and GSTAT.
- Direct web timeouts: Supreme Court latest-orders, ITAT notice board, GSTAT, CBIC Tax Information Portal and eGazette.
- CESTAT final-order search remains CAPTCHA-gated.
- Runner-side host checks: **none** because no runner was allocated. Previously observed eGazette strict-TLS certificate failure remains; TLS verification was not disabled.
- Legacy `www.incometaxindia.gov.in` HTTP 403 cooldown remains active until **2026-11-15 04:20:21 UTC** and was respected.

## 6. Highest-value unfinished coverage

1. Original/as-enacted Income-tax Act 1961 and its amendment/commencement chain; provenance and amendment history for the Income-tax Act 2025.
2. Finance Acts, Bills and memoranda 2009–2014, especially the original Gazette of India binary for Finance Act 2010.
3. Income-tax Rules 1962 and 2026, amending notifications, corrigenda, annual forms, schemas and validation rules.
4. CGST/IGST/UTGST and Compensation Acts, Rules, CBIC notifications/circulars/orders and post-2017 amendment chains.
5. DTAA/TIEA/MoU/protocol texts and effective-date histories.
6. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions. Historical candidate 2026 INSC 536 still needs raw PDF signature, final URL, actual size, SHA-256 and LFS validation.
7. Full LFS payload rehash and resolution of 21 unmatched pointer paths.

**No subject/year catalogue is complete. Coverage remains incomplete.**


## Addendum — 15-Nov-2026 04:27 UTC: India Code excerpt and 2010-11 Budget archive reconciliation

- [India Code legacy upload — PDF text extract](https://upload.indiacode.nic.in/showfile?actid=AC_DL_64_854_00004_00004_1552646831403&filename=noti_cst_act_2010.pdf&type=notification) identifies **Finance Act, 2010 (Act No. 14 of 2010)** and Gazette of India Extraordinary No. 18, Part II, Section 1, dated **10-May-2010**. It contains only **sections 78–82** (Central Sales Tax Act amendments), not the complete Act. The URL parameter `type=notification` is misleading: the PDF is an Act extract, not a separate notification. No raw binary signature, final URL, byte count, SHA-256, LFS pointer or reuse permission was verified. It remains metadata-only.
- The official [Union Budget 2010-11 Key Documents page](https://www.indiabudget.gov.in/budget_archive/ub2010-11/keybud/keybud2010.htm) confirms the Finance Bill and Memorandum Explaining the Provisions were separate parliamentary documents. The [Finance Bill component index](https://www.indiabudget.gov.in/budget_archive/ub2010-11/bill.htm) enumerates chapters, schedules, Statement of Objects and Reasons, Notes on Clauses and delegated-legislation memorandum; the [Memorandum index](https://www.indiabudget.gov.in/budget_archive/ub2010-11/memo.htm) lists Parts 1–3. Those Bill-stage/explanatory candidates already exist in the queue and remain terms-review-pending; no duplicate IDs were added. `bill1.pdf` is Chapter I preliminary only, while `bill2.pdf` is a four-page Chapters I–II component, not the complete Bill.
- The queue record now links both the Meghalaya State Gazette republication and the India Code partial extract. `pdf_url` remains blank. Neither source is archived; the original Gazette of India binary remains unresolved.



## Addendum — 15-Nov-2026 04:31 UTC: all Actions attempts inspected

Run [#948](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43669262359) had **three** failed attempts, not just the latest retry:

| Attempt | Job ID | Started–completed (UTC) | Runner | Steps | Log retrieval |
|---|---:|---|---|---:|---|
| 1 | 132675427216 | 02:45:35–02:45:37 | `runner_id=0`, no runner name | 0 | 404 `BlobNotFound` |
| 2 | 132680516546 | 03:07:31–03:07:34 | `runner_id=0`, no runner name | 0 | 404 `BlobNotFound` |
| 3 | 132696250906 | 04:16:19–04:16:22 | `runner_id=0`, no runner name | 0 | 404 `BlobNotFound` |

All three failed before runner allocation. The precise upstream cause cannot be determined because no runner logs exist. No collector step ran, so this run had zero collector download attempts and zero collector-level failures. No runner-side source host was tested.


## Addendum — 15-Nov-2026 04:31 UTC: Meghalaya source terms clarified

The [Meghalaya Police Terms of Use](https://megpolice.gov.in/terms-use) contain two relevant provisions: the Copyright Policy permits certain non-commercial research/private-study/review/news-reporting reproductions with attribution, while the Legal Notice Policy says downloads are only for personal non-commercial use and that no further reproduction is permitted. These clauses are ambiguous for an archival/rehosting workflow. The conservative status is **written clarification/authorization required before downloading, copying or redistributing** the Meghalaya Gazette republication. The queue remains metadata-only; no PDF media was downloaded or archived.
