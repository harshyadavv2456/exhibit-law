# Live-first source recheck and Supreme Court order backlog — 2026-11-27T20:14Z

Checked at approximately 2026-11-27 20:14 UTC / 2026-11-28 01:44 IST. The preceding automation result completed at 19:17:58Z. This report separates new publications in this interval from older listings newly reconciled during this pass.

## Current-interval delta

- **New distinct official tax-law publications confirmed since the preceding run: 0.**
- **New verified PDF binaries: 0.**
- **New manifest records: 0.**
- **Actual LFS payload bytes added: 0.**
- **Collector download attempts: 0** because the GitHub Actions job did not reach a runner.
- No new queue IDs or manifest records were persisted in this pass.

The 27-Nov eGazette entries already staged in the 19:11Z candidate shard were rechecked, not counted as new this interval. The GSTAT pages continue to show the same two previously identified candidates. The ITR-3 FAQ page reports a 27-Nov review date, but its visible content date is 10-Dec-2025; it is not a newly published FAQ.

## Official-source checks and unresolved media

### eGazette / Ministry of Finance

The official eGazette listing search still identifies the 27-Nov entries:

- [Gazette 278237 PDF locator](https://egazette.gov.in/WriteReadData/2026/278237.pdf) — Income-tax (Ninth Amendment) Rules, 2026.
- [Gazette 278238 PDF locator](https://egazette.gov.in/WriteReadData/2026/278238.pdf) — appointment of a Common Adjudicating Authority under the Customs Act.
- [Gazette 278212 PDF locator](https://egazette.gov.in/WriteReadData/2026/278212.pdf) — ONGC Energy Centre Trust notification candidate under the Income-tax Act, 2025.
- [Gazette 278190 PDF locator](https://egazette.gov.in/WriteReadData/2026/278190.pdf) — Customs tariff-value notification candidate.

These four candidates are already present in the staged shard [2026-11-27-1911Z-live-first-official-release-candidates.json](../../../download-queue-addenda/2026-11-27-1911Z-live-first-official-release-candidates.json). That shard remains `merge_on_main:false`; it is not the authoritative queue. Direct eGazette PDF URLs were not readable through the web reader in this pass. No raw binary, final redirect URL, `%PDF-` signature, first-page identity, actual byte count or SHA-256 was obtained.

**Identity collision warning:** the official Income Tax Department also has a Notification No. 52/2026 dated 30-Mar-2026 titled *Income-tax (Ninth Amendment) Rules, 2026* under the Income-tax Act, 1961. That is a separate, earlier notification. Do not merge it with Gazette 278237 or infer the 27-Nov instrument's Act, notification number or operative text from the shared title. The 278237 PDF first page must establish identity.

### CBIC alternate official locators

A third-party customs index was used only as a discovery lead; it links to CBIC's official download endpoints. The official endpoint requests below timed out or returned 502 in the web reader. These are locator leads, not verified official PDF media, and the third-party site is not an archive source:

| Candidate | Secondary index detail | Official CBIC endpoint observed | Result |
|---|---|---|---|
| Gazette 278238 / reported Notification 98/2026-Customs (N.T.) | Actia Automotive India Pvt. Ltd.; Common Adjudicating Authority | [CBIC download 1010841](https://taxinformation.cbic.gov.in/api/cbic-notification-msts/download/1010841/ENG) | Timeout |
| Gazette 278190 / reported Notification 97/2026-Customs (N.T.) | Tariff values for edible oils, brass scrap, areca nut, gold and silver | [CBIC download 1010840](https://taxinformation.cbic.gov.in/api/cbic-notification-msts/download/1010840/ENG) | Timeout |
| Circular 50/2026-Customs | FTP paragraph 4.49 consequential amendments | [CBIC download 1003362](https://taxinformation.cbic.gov.in/api/cbic-circular-msts/download/1003362/ENG) | Timeout / 502 |
| Circular 49/2026-Customs | Legal Metrology declarations by AEO Tier-2/Tier-3 and other importers | [CBIC download 1003361](https://taxinformation.cbic.gov.in/api/cbic-circular-msts/download/1003361/ENG) | Timeout / 502 |
| Notification 37/2026-Customs | Diamond Imprest Authorisation Scheme | [CBIC download 1010834](https://taxinformation.cbic.gov.in/api/cbic-notification-msts/download/1010834/ENG) | 502 |
| Circular 48/2026-Customs | Implementation of Diamond Imprest Authorisation Scheme | [CBIC viewer 1003360](https://taxinformation.cbic.gov.in/view-pdf/1003360/ENG/Circulars) | Timeout / 502 |

The corresponding candidates are already in the staged 27-Nov shard. No duplicate candidates were created. Do not mark any as downloaded until the official binary is fetched and identity-validated.

### GSTAT

The official [GSTAT Latest Updates table](https://www.gstat.gov.in/Whats-new) shows the BharatKosh circular and bench-reconstitution/reclassification entry dated 27-Nov-2026. The [BharatKosh detail page](https://gstat.gov.in/whats-new/36) and [bench-reconstitution detail page](https://gstat.gov.in/whats-new/35) timed out. The bench page's search metadata also shows a 28-Nov calendar date, while the Latest Updates table shows 27-Nov. These are the same previously recorded candidate families; treat the date variation as an index/detail-page discrepancy, not proof of a new or revised instrument. No attachment identity or substantive judgment was verified.

### Income Tax Department

The [ITR-3 FAQ page](https://www.incometax.gov.in/iec/foportal/help/all-topics/videos/frequently-asked-questions-faqs-itr-3) shows a 27-Nov review/update stamp in search metadata, while its visible body still shows the content date 10-Dec-2025 and no new substantive FAQ text. It was not added as a new publication. The official [Notification 52/2026 page](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.52_2026.pdf) confirms the separate 30-Mar instrument noted above.

## Supreme Court order-listing backlog

The official [Supreme Court Latest Orders index](https://www.sci.gov.in/latest-orders/) exposes the following tax-related case-order listings from 27-Nov (the upload timestamps are displayed in IST). These are **listing-level candidates from the preceding 48-hour window, not newly published in the interval covered by this report**. They were not confirmed as substantive decisions because the official `view-pdf` pages rendered only a dynamic “Loading…” shell in the web reader.

| Case shown on official index | Case / diary identifier | Order date | Official viewer locator |
|---|---|---|---|
| Assistant Commissioner of Income Tax v Hitesh SajjanKumar Agarwal | Diary 64881/2026 | 27-Nov-2026 | [SCI viewer](https://www.sci.gov.in/view-pdf/?diary_no=648812026&from=latest_judgements_order&order_date=2026-11-27&type=o) |
| Principal Commissioner of Income Tax v Samir N. Bhojnani | Diary 67578/2026 | 27-Nov-2026 | [SCI viewer](https://www.sci.gov.in/view-pdf/?diary_no=675782026&from=latest_judgements_order&order_date=2026-11-27&type=o) |
| Principal Commissioner, GST Commissionerate v M/s B.B.F. Home Care Products Ltd. | SLP(C) 41603/2026; Diary 68038/2026 | 27-Nov-2026 | [SCI viewer](https://www.sci.gov.in/view-pdf/?diary_no=680382026&from=latest_judgements_order&order_date=2026-11-27&type=o) |
| Income Tax Officer Ward 1 and TPS v Begur Sinappa Venkatesh | SLP(C) 29114/2026; Diary 41446/2026 | 27-Nov-2026 | [SCI viewer](https://www.sci.gov.in/view-pdf/?diary_no=414462026&from=latest_judgements_order&order_date=2026-11-27&type=o) |
| M/s Orient Paper Mills v Commissioner of Central Goods and Service Tax, Customs and Central Excise, Jabalpur | C.A. 4559/2025; Diary 8518/2025 | 26-Nov-2026 | [SCI viewer](https://www.sci.gov.in/view-pdf/?diary_no=85182025&from=latest_judgements_order&order_date=2026-11-26&type=o) |
| Kapil Jain v Commissioner of Income Tax | C.A. 3797-3798/2012; Diary 12482/2011 | 25-Nov-2026 | [SCI viewer](https://www.sci.gov.in/view-pdf/?diary_no=124822011&from=latest_judgements_order&order_date=2026-11-25&type=o) |
| Assistant Commissioner of State Taxes v M/s Madeena Steels | Diary 69012/2026 | 27-Nov-2026 | [SCI viewer](https://www.sci.gov.in/view-pdf/?diary_no=690122026&from=latest_judgements_order&order_date=2026-11-27&type=o) |
| Commissioner of Customs v M/s IBM India Pvt. Ltd. | Diary 62933/2026 | 27-Nov-2026 | [SCI viewer](https://www.sci.gov.in/view-pdf/?diary_no=629332026&from=latest_judgements_order&order_date=2026-11-27&type=o) |
| Commissioner of Customs v M/s Standard Cartons Private Limited | Diary 43450/2026 | 26-Nov-2026 | [SCI viewer](https://www.sci.gov.in/view-pdf/?diary_no=434502026&from=latest_judgements_order&order_date=2026-11-26&type=o) |

The existing `scripts/queue_supreme_court_tax_orders.py` already parses the official Latest Orders index, captures the viewer URL and diary/order date, and deliberately leaves `pdf_url` empty until a direct official PDF is resolved. Its 48-hour recent window should retain these candidates when the next runner starts. Do not classify them as substantive judgments from party names alone.

## Actions and runner

Run [#1025](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46050567595), attempt 3, failed before the first workflow step:

- Job ID: `140717827524`
- `runner_id=0`
- `steps=[]`
- Started and failed within approximately three seconds.
- Authorized job-log retrieval returned Azure `BlobNotFound` (404), so the exact platform-side cause is unavailable.

One authenticated rerun of the failed job was accepted during this pass; attempt 3 also failed before runner assignment. No collector or LFS transfer ran. No further retry was started in this run. The automation remains enabled; this report does not change or pause its schedule.

## Live repository state

- Live `main` SHA: `52ca61a01e7eb9084c162c3044afcdb23669ca49`.
- Queue blob: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`, 3,988,111 bytes. Last parsed snapshot: **1,038 unique candidates**. The 3.99 MB JSON again returned no content through the authorized connector, so no fresh full parse or queue mutation is claimed.
- Manifest blob: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`, 5,310,878 bytes. Last parsed snapshot: **2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending**. Declared bytes remain **1,820,669,294**, a manifest claim last calculated from the prior parsed checkpoint, not a fresh LFS payload audit.
- Source-registry blob: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`, 3,558,710 bytes.
- The queue and manifest blobs are unchanged from the prior live checkpoint. No queue additions, manifest changes or repository writes were made before this report.

### Protected notifications

The current main-branch LFS pointer files were re-fetched:

- Notification 121/2026: OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, pointer size **421,278** bytes.
- DGIT(Systems) Notification 3 of 2026: OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, pointer size **929,515** bytes.

These pointer values match the previously recorded manifest metadata. The oversized live manifest could not be re-parsed record-by-record in this pass, and the underlying LFS payloads were not re-downloaded or re-hashed. Neither notification was requeued.

## Historical coverage

No subject/year catalogue family was reconciled in this pass. Highest-value open gaps remain:

1. Original/as-enacted Income-tax Act, 1961 and the complete amendment/commencement chain.
2. Original Income-tax Rules, 1962 (including S.O. 969(E)) and all amending notifications/corrigenda.
3. Year-wise Finance Acts, Finance Bills and memoranda.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 transition and amendment history.
5. CGST/IGST/UTGST and Compensation Acts; post-2017 CBIC rules, notifications, circulars and orders.
6. Treaty/DTAA/TIEA/protocol versions and effective dates.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions and unresolved manifest/LFS duplicate or unmatched-pointer reconciliation.

Coverage remains incomplete. No full-coverage claim is made.
