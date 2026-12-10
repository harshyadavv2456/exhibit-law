# Live-first Supreme Court order discovery and archive reconciliation

**Checkpoint:** 5 November 2026, 19:36 IST (14:06 UTC)  
**Repository at checkpoint start:** `dc81d82bc290fa17e7f2f4229502cff3b52828c8`  
**Queue blob before update:** `1bce84e9d4e7319412cfa1592698f7e317b5fc18`  
**Manifest blob:** `4b52096e6dc3cb81d7de3a776ee152049c1a5ecb`

## Executive result

- New primary-verified tax-law instruments: **0**.
- New substantive tax judgment/order bodies verified: **0**.
- New Supreme Court order-list observation since the prior 18:12 IST sweep: **1**, already represented in the queue.
- New queue IDs: **0**.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- Download attempts/failures in this research checkpoint: **0 / 0**.

## New Supreme Court order-list observation

The official [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) page now lists **Pr. Commissioner of Income Tax v. PowSol Advisoors Ltd.**, Diary No. 52259/2024, order date 5 November 2026, uploaded at 18:29:31 IST. The metadata candidate already exists as `sc-order-diary-52259-2024-2026-11-05`.

The linked [official viewer](https://www.sci.gov.in/view-pdf/?diary_no=522592024&type=o&order_date=2026-11-05&from=latest_judgements_order) rendered an HTML shell with “Loading”; it exposed no direct PDF link or order body. This is therefore a metadata-only order-list candidate, not a verified substantive judgment. No media was fetched or archived.

The live queue contains 16 Supreme Court tax-relevant order-list candidates dated 3–5 November and 63 Supreme Court candidate records overall. These include income-tax, customs, central-excise and GST matters such as PowSol Advisoors, SVP South West Industries, Smruti Waghdhare, Adani Enterprises, Naresh Aggarwal, POSCO India, Airbus Group India, Face It Systems, Danish Impex, Om Siddh Vinayak Impex, SKG Metal Trading, SLMG Beverages, De-Diamond Electric and Balamurugan Chemicals. Their case bodies and substantive holdings remain unverified; the viewer links are not PDF media.

## Other official-source checks

- [Income Tax Department Latest News](https://www.incometax.gov.in/iec/foportal/latest-news): latest dated item remains 3 November. Notification 139/2026 (G.S.R. 961(E), dated 30 October; Rule 189A and Form 112A) is already downloaded.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/): latest visible dated batch remains 28 October, including 09/2026-Central Tax (Rate) and 10/2026-Central/Integrated/UT Tax (Rate). Direct portal retrieval timed out.
- [GST Council Press Releases](https://www.gstcouncil.gov.in/press-release): 57th-meeting recommendations dated 8 October remain nonbinding until implemented.
- [Delhi High Court pronouncements](https://www.delhihighcourt.nic.in/web/announcements): 5 November combined pronouncement schedule (681.41 KB) is a listing, not an individually identified judgment.
- ITAT 5 November cause/pronouncement listings are procedural; no individual substantive tax order body was verified.
- GSTAT homepage/catalogue shows a BharatKosh payment circular dated 3 November; attachment and date reconciliation remain unresolved.
- CESTAT case-law search remains CAPTCHA-gated; no bypass was attempted.
- DGTR 5 November T-shaped guide-rails deadline-extension lead remains queued and subject to prior reproduction permission.
- eGazette was not retried during its active cooldown.

### Customs SCMTR leads — not promoted to primary-verified records

Secondary sources report CBIC Circular 47/2026-Customs and Notification 90/2026-Customs (N.T.), both dated 1 November, concerning phased SCMTR transition and a 31 January 2027 date substitution. The queue already has a separate secondary-only Circular 47 lead. Its candidate official URL, `https://taxinformation.cbic.gov.in/view-pdf/1003359/ENG/Circulars`, timed out when opened. No official text or binary was inspected. Notification 90/2026's exact official binary/source was not resolved. Neither instrument was promoted, classified as enacted law in the archive, or treated as verified.

## Runner source observations

The latest runner discovery summary (13:45:36 UTC) checked 40 portal pages, found zero new candidates and recorded six endpoint failures:

- GSTAT: four `CERTIFICATE_VERIFY_FAILED` errors on announcements, What's New, explore-service and orders.
- CBIC HSN explorer: one `CERTIFICATE_VERIFY_FAILED` on `/explore-hsns-cess`.
- Income Tax downloads page: one TLS handshake timeout on `/iec/foportal/downloads/income-tax-returns`.

Active cooldowns remain:
- `egazette.gov.in`: through 6 November 2026, 07:05:12 UTC.
- `www.incometaxindia.gov.in`: through 6 November 2026, 01:38:15 UTC.

TLS verification remained enabled; no CAPTCHA or access restriction was bypassed.

## Live archive and queue

- Manifest: **2705** records; **2704** downloaded; **1** pending; **1,815,294,397** declared bytes.
- Queue: **410** unique candidates; **265** with PDF URLs; **145** without.
- Pending manifest record: Titanium Dioxide Gazette 277401, 821,868 declared bytes, awaiting first-page identity verification.
- Queue integrity: actual UTF-8 byte count and Unicode code-point count are recalculated in the updated queue metadata. The manifest's last-run summary remains stale at 13:22:37 UTC and says 409 queued, while the live queue has 410; it was not rewritten as a false ingestion summary.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded in the manifest and are absent from the queue. Their live LFS pointers match the declared OIDs and payload sizes.
- Notification 139/2026 is downloaded: 320,031 bytes, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`, matching 131-byte LFS pointer.

## Actions evidence and limits

The live manifest's last detailed run summary remains Actions #723 (run ID `42028409305`): success, zero attempts, zero failures, zero new PDFs, 30 priority PDFs verified and 34,807,855 existing payload bytes reverified. The last verified media addition is Actions #719: Notification 139/2026, 320,031 actual LFS bytes. The current `LATEST.md` mentions runs #722–#726, but the connected GitHub actions-run listing did not expose run IDs/logs for #726; no new media or success metrics are attributed to it.

The repository workflow still declares `21 * * * *` UTC. The last independently detailed scheduled run in the source registry is #720 (11:05:56 UTC), successful with no media delta. The next configured slot after this checkpoint is 14:21 UTC. The workflow's independent enabled-state API flag is not directly verified. The separate hourly automation was confirmed enabled with no end date and was in progress; it was not paused or cancelled.

## Historical backfill

No new historical catalogue candidate or PDF was added. Priority gaps remain: the original Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Income-tax Rules 1962/2026; year-wise Finance Acts/Bills/memoranda (six 2009–2013 items remain rights-held); original GST Acts and post-2017 amendments; CBIC notifications/circulars/orders; treaty texts and protocols; annual forms/schemas/validation rules; and substantive SC/HC/ITAT/CESTAT/GSTAT decisions. No subject/year catalogue is declared complete.

## Tree-read limitation

The current connector exposed commit, file and blob reads but no recursive tree-list operation. The last recorded recursive tree snapshot remains 12:42:28 UTC, tree `65f58ef9599a9f7d3571cbd61cbe3d8062f9ff10`, 4,140 entries and 2,714 PDF paths. It recorded zero unindexed official PDF paths and 20 unmanifested sample PDFs. Those are prior-snapshot figures, not a fresh audit of the current main tree.

The backfill plan and manifest were reviewed and left unchanged: no new historical media or manifest record was created in this checkpoint.
