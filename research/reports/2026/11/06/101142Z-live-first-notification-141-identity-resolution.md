# Live-first checkpoint — Notification 141/2026 identity resolution

**Checked:** 6 November 2026, 15:41 IST / 10:11:42 UTC  
**Previous live checkpoint:** 6 November 2026, 14:36 IST / 09:06:16 UTC  
**Repository:** `harshyadavv2456/NeuroTrom-legal`

## Executive result

One existing official Income Tax release candidate was resolved at the source-document level: **CBDT Notification No. 141/2026, S.O. 6016(E)**. Its identity, instrument date, portal release date, effective date and reproduction basis are now recorded in the queue. This did not add a new queue ID.

This is **not an archive event**. The raw PDF binary has not yet been retrieved and validated by the runner, so no manifest record, byte count, SHA-256 or LFS pointer was created for Notification 141/2026.

- Newly identified official release: 1 (existing queue record corrected)
- New queue IDs: 0
- New verified PDF binaries: 0
- Actual new LFS payload bytes: 0
- Historical candidates/PDFs added: 0

## 1. Notification 141/2026 — official identity resolved

Official sources:

- [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) — entry dated **06-Nov-2026**.
- [Official PDF: Notification-No-141-2026.pdf](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf) — two-page PDF text view.
- [Income Tax e-Filing Website Policies](https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies) — Copyright Policy, section 2.

The official PDF text identifies:

- Notification No. **141/2026**
- Gazette reference **S.O. 6016(E)**
- Notification date **4 November 2026**
- File No. **275/17/2026-IT(B)**
- Issuer: Central Board of Direct Taxes, Department of Revenue, Ministry of Finance
- Enabling provision: section 400(1) read with Schedule VI [Table S.No. 11] of the Income-tax Act, 2025
- Subject: no deduction of tax under section 393(1) [Table S.No. 7] on qualifying dividend paid by one IFSC unit primarily engaged in aircraft leasing to another such IFSC unit, subject to the payee's Form No. 1(N) declaration and payer reporting
- Effective date: clause 3 deems it effective from **1 April 2026**
- The PDF explanatory memorandum states that no person is adversely affected by the retrospective effect.

The queue record `incometax-notification-no-141-2026-50653d77` was corrected from `unclassified-pending-identity` to a statutory-notification candidate. It now records portal publication date 6-Nov, notification/instrument date 4-Nov, effective date 1-Apr, three required first-page identity groups (141/2026, S.O. 6016(E), Income-tax Act 2025), and the official PDF/source-page URLs.

### Reproduction basis

The e-Filing Copyright Policy permits free reproduction of portal material when reproduced accurately and in its true context, with prominent source acknowledgement; it excludes third-party intellectual property. The PDF identifies an official CBDT notification uploaded by the Directorate of Printing and published by the Controller of Publications, with no third-party material identified. The queue now records `public_reproduction_licence`, `permission_granted=true` and `third_party_copyright=false`, with the policy URL as evidence. The source attribution and accuracy conditions remain mandatory.

### Binary retry remains pending

The previous runner attempt at 08:46:29 UTC was recorded as a first-page identity mismatch. The per-item 24-hour cooldown was **not bypassed** and remains until **7 November 2026, 08:46:29 UTC**. After expiry, the runner must fetch the exact official URL with strict TLS and independently validate:

1. Raw `%PDF-` signature.
2. Parsed first page matching all three identity groups.
3. Official source URL and actual final URL.
4. Actual byte count and SHA-256.
5. Git LFS pointer OID and pointer size matching the actual binary.

Until those checks pass, Notification 141/2026 remains queued and is not in the manifest.

## 2. Other official release checks

### Supreme Court

The [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) page now shows 6-Nov uploads through 15:00 IST. The newly uploaded batch did not reveal another tax/customs/GST matter by title.

**Commissioner of Sales Tax, Odisha v. Adhunik Metaliks Ltd.**, Diary No. 35397/2024, order date 28-Oct-2026, was uploaded on 6-Nov at 12:09:40 IST. It is already represented by queue record `sc-order-diary-35397-2024-2026-10-28`. Its official `view-pdf` page remains an HTML loading shell; no order body or direct PDF binary was obtained. Keep it metadata-only until the official order is actually available and identity-checked.

### DGTR

The official [DGTR homepage](https://www.dgtr.gov.in/en) shows the Ceramic Tablewares/Kitchen wares PUC/PCN communication dated 6-Nov; it was already queued as `dgtr-puc-and-pcn-of-ceramic-c2a62548` and remains blocked from reproduction pending written permission under the DGTR Website Policy.

The Aluminium Wire/Wire Rods above 7 mm oral hearing listed for 6-Nov at 15:30 IST is based on an underlying notice published 22-Oct and is already queued as `dgtr-oh-aluminum-wire-344debe9`. The hearing date is not a new publication date.

### CBIC and GST Council

- CBIC-GST and Courier indexes responded in the runner. No new in-scope notification/circular was identified. The Tax Information Portal's latest visible dated entry remains 28-Oct-2026 (Notification 10/2026-Central Tax (Rate)); direct web retrieval timed out.
- The official [GST Council press-release catalogue](https://www.gstcouncil.gov.in/press-release) still shows the 57th-meeting recommendations dated 8-Oct-2026 as its latest press release. Recommendations remain nonbinding until implemented by competent instruments.

### eGazette and other official catalogues

The runner's eGazette discovery step responded with strict TLS enabled: three relevant rows were checked, all were already queued, and no new candidate was added. This verifies listing reachability only; it does not verify a new binary download. Direct web retrieval of the eGazette homepage timed out.

No new tax treaty/protocol, India Code tax Act/Rules publication, or substantive ITAT/CESTAT/GSTAT judgment body was verified in this interval.

## 3. Live repository state

The live main branch was fetched before the Notification 141 queue write. The current tree is untruncated.

| Item | Live value |
|---|---:|
| Queue records | 450 |
| Unique queue IDs | 450 |
| Duplicate/blank IDs | 0 / 0 |
| Direct PDF URLs | 302 |
| Candidate-only URLs | 10 |
| No URL | 138 |
| Queue UTF-8 bytes | 1,711,819 |
| Manifest records | 2,706 |
| Downloaded manifest records | 2,705 |
| Pending manifest records | 1 |
| Manifest-declared bytes | 1,815,976,514 |
| Downloaded-record declared bytes | 1,815,154,646 |
| Pending declared bytes | 821,868 |

The single pending manifest record is Titanium Dioxide Gazette 277401, still awaiting first-page identity/scope verification. Manifest totals are declared record metadata; they are not a fresh full-LFS payload audit.

The live manifest blob was unchanged during this pass. Its committed `last_run_summary` remains timestamped 08:46:53 UTC because the workflow intentionally removes timestamp-only summary deltas. Current-run ingestion metrics below are taken from the current Actions log, not from that stale manifest field.

### Protected records

Notification 121/2026 remains downloaded at 421,278 bytes with SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.

DGIT(Systems) Notification No. 3 of 2026 / Form 98 remains downloaded at 929,515 bytes with SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Neither was requeued.

## 4. Actions run #764

[GitHub Actions run #764](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42196171930)

- Event: `workflow_dispatch`
- Conclusion: `success`
- Summary: **0 attempted, 0 failures, 0 new PDFs, 0 new bytes**
- Permission skips: 360
- Source cooldown skips: 0; the legacy IncomeTaxIndia manual cooldown remained recorded
- Per-item retry cooldown skips: 9 (eGazette and Income Tax e-Filing hosts)
- Priority LFS audit: 31 existing PDF objects reverified, totalling **35,470,260 existing payload bytes**, with zero media/first-page failures
- The 31-object audit is re-verification, not new ingestion.

The workflow checked 50 official portal pages and recorded 15 index failures: four GSTAT strict-TLS certificate failures and 11 DGTR node-page timeouts. It continued checking other sources rather than retrying blocked hosts repeatedly.

## 5. Source host status

### Runner-side responses

- `www.incometax.gov.in`: latest-news/download indexes responded; raw Notification 141 binary remains pending.
- `cbic-gst.gov.in`, `courier.cbic.gov.in`: homepage/sitemap/advisory/news indexes responded.
- `gstcouncil.gov.in`: press-release and What's New indexes responded.
- `dgtr.gov.in`, `setu.dgtr.gov.in`: general indexes responded; selected DGTR case nodes timed out.
- `www.sci.gov.in`: Latest Orders listing responded; case viewer remains a loading shell.
- `egazette.gov.in`: strict-TLS listing discovery responded; three rows, all already queued; no new binary retrieval.

### Exact blockers

- `gstat.gov.in`: four `CERTIFICATE_VERIFY_FAILED` errors, unable to get local issuer certificate. TLS verification remains enabled.
- `dgtr.gov.in`: 11 node-page timeouts.
- `cestat.gov.in`: CAPTCHA-gated; no bypass attempted.
- `www.incometaxindia.gov.in`: HTTP 403 cooldown until 2026-11-07 01:47:53 UTC.
- `taxinformation.cbic.gov.in`: current web fetch timed out; prior runner strict-TLS issuer-chain failure remains unresolved. CBIC-GST/Courier indexes responded as alternate official sources.
- eGazette direct web retrieval timed out; runner listing discovery did respond under strict TLS.

## 6. Historical backfill

No historical candidate or PDF was added. Highest-value gaps remain:

1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules, 1962/2026 with amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, particularly 2009–2013 components still held for rights review.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC GST/customs/central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. Full LFS payload/hash/path-to-manifest reconciliation.

No subject/year catalogue is declared complete.

## 7. Repository references

- Main at queue correction: `62b15fe10e97eb3b6ccdf6c5b150d16197e60014`.
- Tree at queue correction: `2609844edc62b3cb54abfed236d1e19379ce1661`.
- Queue blob after Notification 141 metadata correction: `0986058feadbf1859128e42a3a4d752be04a6583`.
- Manifest blob remained unchanged: `eaa8a64687254ec72426b60a19bc93b9e9247df8`.

