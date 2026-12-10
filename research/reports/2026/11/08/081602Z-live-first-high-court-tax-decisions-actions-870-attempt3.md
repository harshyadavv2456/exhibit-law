# Live-first tax-law discovery and High Court case-law delta — 8 November 2026, 13:50 IST

## Executive result

- **No newly published binding tax instrument** was confirmed in the 07:13:57–08:19:59 UTC check window.
- Two recent, previously unqueued High Court tax/customs records were discovered from official court sources and added idempotently to the queue.
- **New verified PDF binaries: 0. Actual LFS bytes uploaded: 0.**
- The manifest was not changed because no media was ingested. Its embedded run summary remains stale at 2026-11-07T14:16:57Z.
- GitHub Actions run #870 attempt 3 again failed before any workflow step; no collector attempt occurred.

## Live repository state

At run start, `main` was `5ca7a5ec443895e6e4c6869adb33eed132f57e75`. The current queue, manifest, source registry and workflow blob SHAs were fetched before updates.

| Item | Live value |
|---|---:|
| Queue records | **874** |
| Unique queue IDs | **874** |
| Duplicate IDs | **0** |
| Direct PDF URLs | 325 |
| Candidate PDF URLs | 58 |
| Candidate-only PDF URLs | 53 |
| No direct/candidate PDF URL | 496 |
| Queue UTF-8 bytes | 3,895,822 |
| Manifest records | **2,708** |
| Downloaded-status records | 2,707 |
| Pending identity-verification records | 1 |
| Manifest PDF records | 2,697 |
| Manifest-declared total bytes | **1,816,515,074** |

Queue updates were committed in two non-empty commits:
- [Add the two High Court records](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/ab7a65e230f424edfdcdd12ca35f56eadc29083b)
- [Reconcile queue counters and integrity fields](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/e2bf543b6e91fea2c6f09f899f14e6f655b9f66b)

The manifest blob SHA remained `e238eb461c60365066294b7d55cb9f8f06e3770e`; no summary timestamp was fabricated.

## Newly discovered official High Court records

### 1. Delhi High Court — Harish Goyal v. Commissioner of Customs

- Case: **CUSAA 132/2022**, CNR **DLHC010333192022**
- Judgment pronounced: **6 November 2026**
- Official listing: https://www.delhihighcourt.nic.in/web/
- Official PDF: https://delhihighcourt.nic.in/app/showFileJudgment/75906112026CUSAA1322022_152450.pdf
- The official eight-page PDF text identifies an appeal under section 130 of the Customs Act, 1962. The substantial question concerned penalty under section 112(b)(i). The Court answered in favour of the appellant, set aside the impugned order and penalty, and allowed the appeal.
- **Media status:** the official PDF was opened and its text layer inspected by the web reader. No local binary was downloaded; `%PDF-`, actual byte count, SHA-256 and LFS pointer were not verified.
- **Rights hold:** the Delhi High Court's [Terms & Conditions](https://delhihighcourt.nic.in/web/term-conditions) limit copying to personal/non-commercial use and prohibit systematic downloading/storage in a database or retrieval system, and reproduction/storage on another website, without prior written permission. The candidate is therefore metadata-only and permission-blocked. Do not archive the PDF without written permission.

Queue ID: `delhi-hc-cusaa-132-2022-harish-goyal-v-commissioner-customs-2026-11-06`.

### 2. Bombay High Court — Everest Kanto Cylinder Ltd. v. Deputy Commissioner of Income Tax-Circle 3(4)

- Matter: **ITXAL/39/2026**
- Order date: **5 November 2026**
- Official listing: https://bombayhighcourt.gov.in/bhc/front/recentjudgment?page=1
- The official Recent Reported Orders/Judgments page identifies the parties, coram and date. Its legend distinguishes **O = Reported Orders** and **J = Reported Judgements**; the listing marks this matter as **O**. It is retained as an order, not silently reclassified as a judgment.
- No direct official order PDF was resolved. No holding is inferred and no third-party mirror is used as the archive source. Reproduction terms remain under review; no media retrieval is authorized yet.

Queue ID: `bombay-hc-itxal-39-2026-everest-kanto-cylinder-v-dcit-2026-11-05`.

These are newly discovered recent court records, not documents published within the last hour. They were absent from the live queue and are now represented.

## New-release sweep

| Official source family | Result |
|---|---|
| Income Tax Department/CBDT | Notification 141/2026 (published 6-Nov) and 139/2026 (published 3-Nov) are already represented. The 27-Oct Seventh Amendment Rules item remains a proposal, not enacted law. |
| CBIC | Latest surfaced binding item remains Notification 10/2026-Central Tax (Rate), dated 28-Oct. No later instrument confirmed. |
| GST Council | 57th-meeting recommendations/FAQs dated 8-Oct remain the latest surfaced substantive material; recommendations are nonbinding until implemented. |
| DGTR/SETU | Four 8-Nov procedural extension letters were already queued. PTBP and R-134a case-page dates conflict with linked PDFs dated 9-Sep-2025 and 9-Jul-2025 respectively; they are not treated as new releases. The Soda Ash SGQR final findings are already represented; the 7-Nov Gazette publication is the same instrument, not a second document. |
| eGazette | 7-Nov weekly Gazette candidates remain represented. No new Income Tax/CBIC/GST instrument was identified. Runner TLS was not tested because no runner-side step executed. |
| Supreme Court | 6-Nov tax/customs-titled listing candidates remain metadata-only until exact order bodies and official PDF binaries are resolved; no new substantive order body confirmed. |
| ITAT | 6-Nov pronouncement lists were visible, but no individual substantive tax order body was resolved. |
| CESTAT/GSTAT | No new substantive order body confirmed. |

## Actions and ingestion

The live workflow remains `.github/workflows/ingest-official-pdfs.yml`, with schedule `21 * * * *` UTC. Its declared order is discovery (eGazette, Income Tax/CBIC/GST Council/DGTR, Supreme Court), historical queue expansion, archive reconciliation, priority LFS verification, then PDF ingestion.

Run #870:
- [Actions run #870](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42459406390)
- Latest retry: attempt 3; job **128674451400**.
- Job completed as failure with **zero steps** and no log blob; log retrieval returned `404 BlobNotFound`.
- Exact infrastructure cause is unavailable. The collector did not execute, so collector download attempts and downloader failures are both zero. This is not a successful ingestion run.
- The latest 20-run listing showed #868 as the most recent scheduled event (6:12:58 UTC); #870 was a manual dispatch. The YAML schedule is still present, but a later scheduled event was not visible at this checkpoint.

GitHub Status lists the latest Actions incidents on 5-Nov as resolved; that does not establish the cause of this repository job's zero-step failure.

## Protected LFS pointers

The two requested protected pointers were re-read from the live tree and match their manifest OIDs/sizes:

| Document | Pointer OID | Pointer size |
|---|---|---:|
| CBDT Notification 121/2026 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | 421,278 bytes |
| DGIT(Systems) Notification 3 of 2026 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | 929,515 bytes |

These are pointer/manifest consistency checks, not fresh binary downloads. No new LFS payload was added.

## Remaining high-value gaps

1. Income-tax Act 1961 original text and complete amendment history; Income-tax Act 2025 as-enacted text, amendments and commencement history.
2. Year-by-year Finance Acts, Bills and explanatory memoranda.
3. Income-tax Rules 1962/2026, amending notifications and corrigenda.
4. CGST/IGST/UTGST/Compensation Acts, post-2017 amendments, Rules and CBIC notifications/circulars/orders.
5. DTAA/TIEA/MoU treaties and protocols.
6. Substantive searchable SC/High Court/ITAT/CESTAT/GSTAT corpus. The workflow has a dedicated Supreme Court discovery step but no dedicated High Court discovery step; Delhi and Bombay records above were found manually. Add a terms-aware High Court discovery module without bypassing CAPTCHA or access controls.
7. NAA/GSTAT page 14 remains inaccessible; do not infer its entries.
8. The unmanifested ordinary-Git Finance Act 2025 PDF path remains an archive-hygiene exception pending binary signature/hash reconciliation.

Coverage is not complete. Metadata candidates, index entries and manifest-declared bytes are not verified media.

## Evidence links

- Delhi High Court official listing: https://www.delhihighcourt.nic.in/web/
- Delhi High Court official judgment PDF: https://delhihighcourt.nic.in/app/showFileJudgment/75906112026CUSAA1322022_152450.pdf
- Delhi High Court Terms & Conditions: https://delhihighcourt.nic.in/web/term-conditions
- Bombay High Court official recent orders: https://bombayhighcourt.gov.in/bhc/front/recentjudgment?page=1
- DGTR official Soda Ash final findings: https://dgtr.gov.in/sites/default/files/2026-11/NCV_English_Soda%20Ash%20FF.pdf
- Income Tax Department latest updates: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/
- GST Council What's New: https://gstcouncil.gov.in/what-s-new
- ITAT notice board: https://itat.gov.in/judicial/notice_board
- GitHub Status: https://www.githubstatus.com/
