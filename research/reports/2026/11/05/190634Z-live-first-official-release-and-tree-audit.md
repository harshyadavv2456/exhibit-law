# Live-first official release, court/tribunal sweep and main-tree reconciliation

**Checked:** 2026-11-05 19:06:34 UTC / 2026-11-06 00:36:34 IST  
**Previous successful official-release check:** 2026-11-05 18:02:26 UTC  
**Main at audit start:** `ef95b761e2c8dda5bfc9b0de1d6f7488bf27afd3`  
**Tree at audit start:** `b827d515f70a6f846668302261644638ba18d115` (4,147 entries; recursive response not truncated)

## Executive result

- Newly published primary-verified statutory instruments: **0**
- New substantive tax judgment/order bodies: **0**
- New queue IDs: **0**
- New verified PDFs: **0**
- Actual LFS bytes uploaded: **0**
- Download attempts/failures in the inspected Actions run: **0 / 0**

No index title, secondary report, hearing schedule or nonbinding recommendation was promoted into an archived legal instrument.

## Official-source discovery

### Income Tax Department

The official e-Filing Latest News page still shows 3 November 2026 as the latest dated news item. Notification 139/2026 (G.S.R. 961(E), dated 30 October 2026) is already downloaded in the manifest.

The [Form 3 FADS 2026 user-manual page](https://www.incometax.gov.in/iec/foportal/newdownloads/form3) was re-opened. It is HTML guidance, has no displayed publication/revision date, and no direct PDF attachment URL was resolved from the visible PDF-icon links. It remains metadata-only; no PDF was attempted or claimed.

### CBIC

The official [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) search index still surfaces the 28 October 2026 rate-notification batch:

- Notification 09/2026-Central Tax (Rate)
- Notification 10/2026-Central Tax (Rate)
- Notification 10/2026-Integrated Tax (Rate)
- Notification 10/2026-Union Territory Tax (Rate)

All four candidates already exist in the queue. The publication date is confirmed as 28 October; direct binary media and operative/effective dates remain unverified. Secondary reports of 1 November effectiveness were not promoted.

Circulars 263/09/2026-GST and 264/10/2026-GST remain secondary-only; no matching primary official circular was located in this sweep. CBIC Advisories 09/2026, 10/2026 and 11/2026 remain queued under reproduction-rights review. No download was attempted.

### GST Council

The official [57th-meeting FAQ PDF](https://www.gstcouncil.gov.in/sites/default/files/2026-10/faqs_on_recommendations_made_in_57th_gst_council_meeting.pdf) is 47 pages and already represented in the queue. Its first page is titled “Frequently Asked Questions (FAQs) on GST Law and procedures”; the body contains sections addressing 57th-meeting recommendations. Page 32 states that answers are educational/guidance only and have no legal validity. Treat this as nonbinding explanatory guidance, not law. The page does not establish a publication date. Reproduction/rights review remains pending; no new candidate or media record was created.

### Supreme Court

The official [Latest Orders page](https://www.sci.gov.in/latest-orders/) was reconciled against the queue. Seventeen in-scope tax/customs/GST order-list candidates were already present. No new queue ID was required and no direct order-body PDF was verified. HTML viewer shells and listing metadata are not archived judgments.

### ITAT, GSTAT and CESTAT

- ITAT's latest visible cause/pronouncement materials are procedural schedules, not individual substantive orders.
- GSTAT's 3 November BharatKosh payment circular is already queued; its attachment remains unresolved. The official E-Journal announcement reports coverage of judgments through 31 August 2026; individual judgment media/index routes remain an outstanding gap.
- CESTAT's [notice/status catalogue](https://cis.cestat.gov.in/noticestatus) lists Order No. 154 of 2026 uploaded 4 November, but its subject was not established as a substantive tax adjudication. The [daily-order](https://cestat.gov.in/order-status) and [final-order](https://cestat.gov.in/final-order-status) search pages are CAPTCHA-gated. No bypass was attempted and no unverified order was queued as a judgment.

### DGTR, India Code, treaties and eGazette

The DGTR listing shows an Aluminium Wire/Wire Rods above 7 mm oral hearing scheduled for 6 November 2026 at 15:30 IST. The underlying notice is dated 22 October and already queued; it is procedural, not a duty-imposition notification. Other recent DGTR procedural items remain subject to the existing reproduction-rights hold.

No new tax Act/Rules entry was identified in India Code and no new treaty/protocol publication was identified in the official treaty search. eGazette was not retried from the runner during its active cooldown through 07:05:12 UTC on 6 November.

## Live archive and queue

| Measure | Live value |
|---|---:|
| Manifest records | 2,705 |
| Downloaded records | 2,704 |
| Pending manifest records | 1 |
| Manifest-declared bytes | 1,815,294,397 |
| Downloaded-record declared bytes | 1,814,472,529 |
| Pending-record declared bytes | 821,868 |
| Queue candidates | 413 |
| Queue candidates with PDF URLs | 266 |
| Metadata-only queue candidates | 147 |
| Queue UTF-8 bytes | 1594123 |
| Queue Unicode code points | 1592647 |
| Queue blob SHA | `6e5debd1359b744c1737f992520b3b9b6ddd2f44` |

The pending manifest record is Titanium Dioxide Gazette 277401, awaiting first-page identity verification. Manifest SHA at audit start: `5775ac24a389cff5a9d2777d4b931af684e6b797`. The manifest was not modified; its `last_run_summary` remains an older workflow summary and was not rewritten as if this research pass were an ingestion run.

## Recursive main-tree reconciliation

- Tree entries: 4,147; recursive response not truncated.
- PDF paths: 2,714.
- Official PDF paths under `documents/official/`: 2,427.
- Manifest PDF records: 2,694.
- Missing manifest PDF paths: 0.
- Unindexed official PDF paths: 0.
- Unmanifested sample PDFs: 20.
- Pointer-sized PDF paths: 2,447.
- Raw Git PDF blobs: 267, totalling 258,143,183 Git-blob bytes.

The 2,447 pointer-sized Git blobs are not a verified count of retrievable LFS objects. Raw Git PDF blob bytes are not LFS payload bytes. The full LFS payload/hash/path reconciliation remains incomplete.

## Actions and protected media

The latest job whose logs were independently inspected is [Actions #736](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42078437321), event `push`, conclusion `success`:

- Attempts: 0
- Failures: 0
- New verified PDFs: 0
- Actual new LFS bytes: 0
- Permission skips: 324
- Source cooldown skips: 8
- Per-item retry-cooldown skips: 1
- Existing priority PDFs verified at first-page identity: 31
- Priority media/identity failures: 0
- Constituent-instrument mappings pending: 2
- Explicit rechecks pending: 1

The 31 objects are existing media re-verifications, not new uploads.

Protected records were rechecked in the live manifest and pointer files:

| Document | Actual payload declared by manifest | Pointer |
|---|---:|---|
| Notification 121/2026 | 421,278 bytes | 131 bytes; OID and size match |
| DGIT(Systems) Notification 3/2026 | 929,515 bytes | 131 bytes; OID and size match |
| Notification 139/2026 | 320,031 bytes | 131 bytes; OID and size match |

Actions #736 independently verified the first-page identities and SHA-256 values for Notifications 121/2026 and DGIT(Systems) Notification 3/2026. Notification 139/2026's last actual upload remains Actions #719: 320,031 LFS bytes, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`. None was requeued.

## Runner blockers

The latest runner-side portal probe stored in the live queue is 18:36:41 UTC on 5 November:

- 40 pages checked.
- 0 new candidates.
- 5 index failures: 4 GSTAT strict-TLS issuer-chain failures and 1 CBIC HSN/cess strict-TLS failure.
- Income Tax legacy headless API skipped under cooldown through 01:38:15 UTC on 6 November.
- eGazette cooldown through 07:05:12 UTC on 6 November.

No runner-side network probe was performed in this automation turn. Web-accessible official listings do not prove GitHub Actions runner reachability. TLS verification remained enabled; no CAPTCHA was bypassed.

## Historical coverage still open

1. Original Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 version history, amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2014.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC GST/customs/central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. GSTAT E-Journal route/API and individual judgment index.
10. Full LFS payload/hash/path reconciliation and legacy raw-Git PDF review.

No subject/year catalogue is declared complete.

## Scheduling and repository changes

The separate hourly automation was checked and remains enabled with no end date. The repository workflow YAML still declares `21 * * * *` UTC; its discovery steps precede ingestion. The workflow's independent enabled-state API flag is not directly verified. The workflow YAML, manifest, media and backfill plan were left unchanged.

This checkpoint updates the queue's run/integrity metadata, source registry, LATEST and COVERAGE, and adds this report. It does not add a document ID, alter a legal classification, modify the manifest, or claim a PDF upload.
