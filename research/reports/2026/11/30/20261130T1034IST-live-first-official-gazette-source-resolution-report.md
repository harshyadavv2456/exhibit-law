# Live-first tax-law collector report — 30 November 2026, 10:34 IST / 05:04 UTC

## Discovery and source resolution

- Confirmed new publication dated after the previous hourly checkpoint (09:34 IST): **0**.
- Newly resolved official source identities for **3 previously staged candidates**; these are not new queue IDs and not newly published today.
- Official eGazette PDFs for Gazette IDs **278237, 278190 and 278238** were text-parsed and identity-matched through the web research reader. No binary was downloaded to the collector runtime, so no PDF signature, local first-page parse, final HTTP redirect, byte count, SHA-256 or LFS OID is claimed.

### Income-tax (Ninth Amendment) Rules, 2026

- Gazette ID: **CG-DL-E-27112026-278237**; G.S.R. 1011(E); Notification No. **155/2026**.
- Publication/date: 27 November 2026; effective on Gazette publication (rule 1(2)).
- Official PDF: https://egazette.gov.in/WriteReadData/2026/278237.pdf
- Official parsed PDF text confirms rule 288A and Form 180A for the New Development Bank's Schedule VII, Table 49 exemption reporting. The form is annual, electronically filed with digital signature and CA/authorised-signatory verification; DGIT(Systems) will prescribe data structure and filing procedure.
- Notification 155/2026 was already staged in the 30-Nov 05:39 metadata shard. This is source resolution, not a duplicate candidate or media archive.

### CBIC Customs notifications

- **Notification 97/2026-Customs (N.T.)**, S.O. 6393(E), Gazette ID **CG-DL-E-27112026-278190**. Dated 26 November; published 27 November; effective 27 November 2026. It substitutes tariff-value Tables 1–3 under Notification 36/2001-Customs (N.T.) for palm oils, soybean oil, brass scrap, gold, silver and areca nut. Official PDF: https://egazette.gov.in/WriteReadData/2026/278190.pdf
- **Notification 98/2026-Customs (N.T.)**, S.O. 6428(E), Gazette ID **CG-DL-E-27112026-278238**. Dated/published 27 November 2026. It appoints a common adjudicating authority for specified show-cause notices involving Actia Automotive India Pvt. Ltd. This is a case-specific administrative notification, lower priority than general rules/circulars. Official PDF: https://egazette.gov.in/WriteReadData/2026/278238.pdf
- Both document IDs were already staged as source leads in the 29-Nov 22:05 shard; official source URL and identity are now resolved. No duplicate queue record was added.

## Ingestion delta

| Metric | Verified result |
|---|---:|
| New verified PDF binaries | 0 |
| Actual LFS payload bytes added | 0 |
| New manifest records confirmed | 0 |
| Canonical queue writes | 0 |
| Historical subject/year catalogue families reconciled | 0 |

The three official Gazette documents remain **pending binary media validation and LFS ingestion**. Official parsed text is source evidence, not a locally validated PDF binary.

## Live repository state

- Main SHA at start: `40c9d303b9b545c74dfc2cf1cd0c287b933b9cc1`.
- Canonical queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`, size **3,988,111 bytes**.
- Canonical manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`, size **5,310,878 bytes**.
- The authorized GitHub file connector returned empty content for both large JSON files. Current queue membership/count and manifest count/declared bytes cannot be freshly parsed. Last reconciled snapshots remain queue **1,038**, manifest **2,716 records / 2,714 unique**, declared bytes **1,820,669,294**; these are stale snapshots, not fresh totals or LFS payload verification.
- Metadata-only source-resolution shard was committed and re-fetched:
  - [Source-resolution addendum](../download-queue-addenda/2026-11-30T1033IST-official-gazette-source-resolution-278237-278238.json)
  - Blob SHA: `dcbef4b24cb3394ec03c9cca246da1bbdac0261d`
  - Commit: `11bea3d31d9301a127d5d2cac12625536b21d546`
- The shard explicitly leaves `merge_on_main=false`, `canonical_queue_updated=false`, and all three archive statuses pending.

## Actions and source hosts

- Collector workflow [run #1035](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46338027305) failed. I retried the failed job through the authenticated Actions API; attempt 2 also failed. Job ID **141644183467** returned no step details (`steps=null`, `logs_url=null`), so runner assignment, failure point, download attempts and LFS activity are not evidenced.
- Workflow remains configured with hourly cron `21 * * * *` UTC and discovery-before-ingestion; strict TLS is retained.
- Web-reader checks succeeded for official eGazette PDF text, Income Tax Department pages, CBIC Tax Information Portal, GST Council press-release pages, Supreme Court listings and ITAT listings. These are **web-reader checks only**, not runner-side host tests.
- Known eGazette GitHub Actions TLS certificate-chain failure remains unresolved. No TLS bypass was used.
- Supreme Court's 28-Nov Indore Treasure Market City GST judgment remains a previously staged metadata-only candidate; official signed binary validation is still pending. ITAT's newest visible entries remain mostly cause/pronouncement lists rather than verified substantive orders.

## Highest-value remaining gaps

1. Income-tax Act 1961 and Income-tax Rules 1962 original texts plus amendment/commencement/corrigenda history.
2. Finance Acts, Finance Bills and memoranda by year.
3. Income-tax Act 2025, Rules 2026, forms, schemas and validation versions.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC notifications, circulars, orders and corrigenda.
5. Treaty/protocol history and signed substantive SC/HC/ITAT/CESTAT/GSTAT tax judgments.
6. Manifest-to-LFS reconciliation: binary signature, first-page identity, final official URL, byte count, SHA-256, pointer OID and actual payload availability.

No subject/year catalogue is marked complete. Notification 121/2026 and Notification 3/2026 were not requeued or altered.

## Final repository state

- Report path: `research/reports/2026/11/30/20261130T1034IST-live-first-official-gazette-source-resolution-report.md`.
- Main after metadata shard: `11bea3d31d9301a127d5d2cac12625536b21d546`.
- This report does not claim archive completeness or successful ingestion.
