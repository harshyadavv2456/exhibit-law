# Live-first tax-law collection checkpoint — 17 November 2026

**Checked:** 2026-11-17T18:09:30Z (2026-11-17 23:39:30 IST)  
**Previous full collector check:** 2026-11-17T13:44:35Z (19:14:35 IST)  
**Repository at check start:** 29202b52d458c467f1bbe9176d6e796f76b01a12  
**Result:** no new official tax-law publication was verified in the interval; no new PDF was ingested in this check.

## 1. New-release discovery

- **Income Tax Department/e-Filing:** the official Latest News surface still shows Notification No. 141/2026 (dated 4 November; portal update 6 November) and Notification No. 139/2026 (dated 30 October; portal update 3 November) as its latest dated statutory updates. The 27 October draft Seventh Amendment Rules remain a proposal, not enacted rules. The live Form 3 FADS 2026 manual is already represented in the queue as an HTML guidance item with no publication date and no resolved PDF attachment; it was not duplicated or promoted to a new dated release.
  - https://www.incometax.gov.in/iec/foportal/latest-news
  - https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um
- **GST Council:** the official 3 November 2026 Office Memorandum on re-constitution of officers’ committees is already in the queue. It is administrative/nonbinding material, not an amendment to GST law. No later dated tax-law release was verified in this pass.
  - https://gstcouncil.gov.in/sites/default/files/2026-11/document_8_1.pdf
- **Supreme Court:** the official Latest Orders search surface showed uploads through 17 November 2026 at 17:45 IST. The tax-relevant orders in that visible batch pre-date the previous 19:14 IST full check and are already represented by the nine metadata-only Supreme Court queue entries. A direct page open returned “No records found”; no new tax-relevant order or verified order PDF was added.
  - https://www.sci.gov.in/latest-orders/
- **CBIC:** direct retrieval of the Tax Information Portal timed out in the current research pass; no newer dated CBIC notification/circular PDF was verified. The existing queue remains the source of pending candidates.
  - https://taxinformation.cbic.gov.in/
- **eGazette:** no official alternate PDF endpoint was found for Gazette candidates CG-DL-E-16112026-277953 and CG-DL-E-16112026-277959. They remain pending; Gazette index/title metadata is not treated as proof of PDF identity or legal classification. The previously observed GitHub Actions TLS certificate failure remains unresolved; no runner-side host probe occurred in this check.
  - https://egazette.gov.in/
- **India Code historical source:** the official CGST Act, 2017 PDF states “As on the 11th June, 2026” and lists the Finance Act, 2026 among its amending Acts. This is the same 11 June 2026 consolidated reference already in the queue, not a new release. Its collection permission remains terms_review_pending; no binary was retrieved or archived.
  - https://www.indiacode.nic.in/indiacode/bitstream/123456789/15689/1/A2017-12.pdf

**New verified queue IDs:** 0.  
**New verified PDFs:** 0.  
**Actual LFS bytes added in this check:** 0.

## 2. Live repository and media state

- Queue: **955 records, 955 unique IDs, 0 duplicate IDs**; 367 direct PDF URLs, 79 candidate PDF URLs (74 candidate-only), 588 without a direct PDF URL, and 514 without any PDF URL.
- Manifest: **2,715 records, 2,713 unique IDs** (two duplicate IDs), 2,714 marked downloaded and one pending identity verification; manifest-declared total: **1,820,048,742 bytes**.
- Main tree: 4,416 entries; 2,725 PDF paths, comprising 2,458 Git LFS pointer files and 267 ordinary Git PDFs. Ordinary Git PDF blobs total 258,143,183 bytes.
- The aggregate LFS payload byte total was **not recomputed** in this check. The last full pointer/payload snapshot is dated 15 November 2026 and is stale; do not present it as a current total.
- The manifest’s latest ingestion summary (17:25:43Z) records 955 queued, **0 attempted**, 0 new files, 0 bytes downloaded/archived, 0 downloader failures and **835 permission skips**. The permission guard was not bypassed.

### Protected documents rechecked

- Notification No. 121/2026: manifest status downloaded, media verification verified, first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)”, PDF signature recorded as %PDF-, 421,278 actual bytes, SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f. The live LFS pointer contains the same OID and size.
- DGIT(Systems) Notification No. 3 of 2026: manifest status downloaded, media verification verified, first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98”, PDF signature recorded as %PDF-, 929,515 actual bytes, SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15. The live LFS pointer contains the same OID and size.
- Neither notification was requeued. Pointer/manifest metadata was checked now; the binaries were not re-downloaded or re-parsed in this check.
- Historical Finance Act 2010 record: manifest says downloaded and first-page identity verified; its current LFS pointer matches SHA-256 b4bf6284a7526563eb916229b9b32a8fcb10bad14aec827fb89f66ebfa3eab75 and size 200,571 bytes. The source is an official Meghalaya Gazette republication, not the original Gazette of India binary; the original remains a gap.

## 3. Actions and source execution

- Workflow: .github/workflows/ingest-official-pdfs.yml; the YAML retains an hourly schedule at minute 21 UTC, with live discovery before queue processing.
- Actions run #965, run ID 44018057682: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44018057682
- Eight attempts were recorded as failing before runner allocation. The latest job 134106069630 concluded failure with no visible steps; log retrieval returned 404 BlobNotFound. Therefore there were no runner-side source probes, collector attempts, downloader attempts or downloader-level failures in that run.
- Web-research access is not runner access: Income Tax e-Filing, GST Council, Supreme Court search results and the India Code CGST PDF text reader responded; CBIC direct retrieval timed out; Supreme Court direct open returned no records; eGazette has no verified alternate in this pass.
- The source cooldown for www.incometaxindia.gov.in was recorded until 17:56:55Z and had expired by this check. The legacy host was not re-probed; the current www.incometax.gov.in e-Filing host responded in web research.

## 4. Highest-value historical gaps still open

1. Original as-enacted Income-tax Act, 1961 and a reconciled amendment/version history; the currently indexed India Code PDF is a later consolidated/annotated text, not proven as-enacted media.
2. Finance Acts, Bills and memoranda by year, especially the missing early-year catalogue/binary coverage; distinguish enacted Acts from Bills and explanatory memoranda.
3. Income-tax Rules, 1962 and Income-tax Rules, 2026, with every amending notification, corrigendum, form, instruction, schema and validation-rule version.
4. CGST/IGST/UTGST and Compensation Acts, Rules and CBIC notifications/circulars/orders across 2017–present; the 11-Jun-2026 India Code CGST consolidation remains blocked pending reuse-terms clearance.
5. DTAA/TIEA/MoU treaty texts and protocols, with official MEA source/version/effective-date reconciliation.
6. Substantive searchable Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; distinguish judgments/orders from cause lists and metadata-only listings.
7. Original Gazette of India media for the 2010 Finance Act and other items currently represented only by official state-gazette republications or unresolved Gazette listings.
8. Full manifest-to-tree/LFS crosswalk and aggregate LFS payload rehash; the 15-Nov snapshot is stale, and the manifest still contains two duplicate IDs.

**Coverage remains incomplete.** No historical catalogue sweep by subject and year has been reconciled, and the current run produced no new media.
