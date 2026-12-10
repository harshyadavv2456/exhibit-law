# NAA catalogue attribution correction and actual page-10 backfill — 8 November 2026

**Checked:** 2026-11-08 09:01 IST (2026-11-08T03:31:00Z)  
**Main at start:** `248852745049672b95f2ab3731ac57d6888d8c05`; recursive tree: 4228 entries, not truncated.

## 1. Correction to the previous report

The prior report incorrectly described the NAA 15/2020–66/2019 detail-page batch as coming from catalogue page 10. I re-fetched the live official NAA catalogues and corrected every affected queue/source-registry record.

The current official pages establish:
- **Page 10:** NAA Orders 49/2020 through 20/2020; listing footer last updated 4-Nov-2026.
- **Page 11:** NAA Orders 76/2019 through 48/2019; listing footer last updated 14-Aug-2026.

The earlier 30 candidates remain valid official NAA records, but their source attribution is now:
- 11 records (76/2019–66/2019) cross-referenced to page 11.
- 19 records (15/2020–1/2020 and 80/2019–77/2019) retained as individual official detail-page sources; no current catalogue page number is asserted.
- Four direct official PDF URLs for orders 70/2019–67/2019 are correctly tied to page 11.
- The previous page-10 label and 16-Jun-2026 page-date attribution were removed.

The earlier report/addendum are marked superseded rather than silently erased.

## 2. Actual page-10 catalogue batch

Official source: [NAA/GSTAT Principal Bench — page 10](https://www.naa.gov.in/news.php?cat=2&page=10&pagesize=30). It lists 30 orders, 49/2020 through 20/2020, and the footer says last updated **4-Nov-2026**.

- 28 official NAA detail pages.
- One direct official PDF link: NAA 44/2020, Lite Bite Travel Foods Pvt. Ltd.; the PDF viewer exposed 80 pages. A first-page visual render shows the NAA heading, case 44/2020, date of institution 30-Oct-2019, order date 17-Aug-2020 and respondent name. This is not raw-binary/parser verification.
- One external link for NAA 20/2020 points to a third-party Nidan PDF that returned 404. It was not used or retained as an archive URL.
- 25 detail-page “Posted on” dates were verified; three detail pages did not expose a posting date. The direct-PDF and third-party-link rows have no catalogue posting date established.
- Five detail pages have stale HTML title metadata referring to the Competition Commission of India, but their body text on the official NAA domain explicitly identifies the NAA order number, party and posting date. Classification follows body text, not HTML title.

All 30 exact IDs were absent from the live queue and manifest and have been added as metadata candidates.

## 3. Rights and media status

The [NAA Copyright Policy](https://www.naa.gov.in/page.php?id=copyright-policy) permits accurate reproduction with prominent source acknowledgement but excludes third-party-copyright material. All 60 NAA candidates across the two batches retain an item-level third-party-copyright review gate. The downloader guard blocks copying while that review remains pending.

No raw PDF binary was downloaded in this run. No new %PDF- signature, archive-grade first-page parser verification, SHA-256 or LFS object was created.

**New verified PDFs: 0. Actual LFS bytes added: 0.**

## 4. Current official-law discovery

No new, previously unrepresented binding tax instrument or substantive tax judgment body was verified after the previous checkpoint. Income Tax Notifications 141/2026 and 139/2026, the 27-Oct proposal, existing CBIC late-October candidates, the 57th GST Council recommendations (nonbinding until implemented), and DGTR's relevant 6-Nov documents remain represented.

## 5. Live queue and manifest

| Metric | Final value |
|---|---:|
| Queue records | **807** |
| Unique IDs | **807** |
| Duplicate IDs | **0** |
| Direct official PDF URLs | 324 |
| Candidate-only PDF URLs | 47 |
| Neither URL type | 436 |
| Manifest records | **2,708** |
| Manifest-declared bytes | **1,816,515,074** |

The manifest remains unchanged. One pending identity-verification record remains Titanium Dioxide Gazette 277401 (821,868 declared bytes). Notification 121/2026, DGIT(Systems) Notification 3 of 2026 and Notification 141/2026 were not requeued. Their live LFS pointer OIDs and sizes still match the manifest; payloads were not rematerialized.

## 6. Actions and remaining gaps

[Actions run #862](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42439177094), attempt 2, failed before visible steps (job 128611440107; logs 404 BlobNotFound; runner identity not exposed). Collector attempts: 0; collector failures: 0; new PDFs: 0; new LFS bytes: 0. Root cause remains unknown.

Continue NAA page 11 from orders 65/2019 through 48/2019, then page 12 and earlier; add a dedicated NAA metadata-discovery path because the current backfill script does not seed `naa.gov.in`. Continue resolving Titanium Dioxide Gazette 277401, the extra raw Finance Act 2025 PDF path, the 267 legacy PDF verification gaps, and the subject/year catalogues for Acts, Finance Acts/Bills, Rules, GST/CBIC instruments, treaties, forms/schemas and substantive court/tribunal decisions.

The separate NeuroTrom hourly automation remains enabled with no end date. The repository workflow file declares `21 * * * *` UTC; its enabled-state flag is not exposed by the available read endpoint.
