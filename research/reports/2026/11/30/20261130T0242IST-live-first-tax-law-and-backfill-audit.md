# Live-first tax-law and historical catalogue audit — 30 November 2026, 02:42 IST

## Executive result

- No distinct new tax-law instrument or substantive tax judgment was confirmed after the previous checkpoint (29-Nov-2026, 20:40 IST).
- One new eGazette weekly-issue index entry was observed: **CG-DL-W-28112026-278254**, published 28-Nov-2026. The issue contains multiple ministries/subjects; its contents and exact PDF could not be inspected, so it is **unclassified**, not a tax-law candidate and not queued.
- GSTAT's bench-reconstitution listing shows inconsistent display dates (29-Nov/30-Nov). The Public Announcements archive still identifies Office Order No. 4/GSTAT/PB/2026 dated 29-Jul-2026, effective 1-Aug-2026. No new order/version is confirmed.
- New verified PDF binaries: **0**; new manifest records: **0**; actual LFS payload bytes added: **0**.
- Historical work this run: a live-tree inventory audit was completed, but **0 subject/year catalogues were fully reconciled** and no historical PDF binary was newly verified.

## Live GitHub state

Fetched the current `main` branch, commit and recursive tree:

- Main commit: `f32c0e4a6db05771d8beb9b0b1ec7f6b704a6437`
- Tree: `4ce5535fa26556e4f6e0b87a62b8475bcf42fb64`
- Tree entries: 4,595; blobs: 4,092; PDF paths: 2,726.
- PDF paths with LFS-pointer-sized Git blobs: **2,459**, pointer-text bytes **322,272**. All **2,439** PDFs under `documents/official/` are pointer-sized (319,680 pointer-text bytes); 267 PDF paths elsewhere are larger Git blobs. These are Git-tree/pointer statistics, **not** a verification of the underlying LFS payloads or their total actual bytes.

Current canonical research blobs and sizes:

| File | Blob SHA | Git blob bytes |
|---|---|---:|
| `research/download-queue.json` | `b9a1c4519618373d9d3a99e660603f16ebf1cdde` | 3,988,111 |
| `research/download-manifest.json` | `5a430f0357cffd7fc773a3e4df1f08ffd103b866` | 5,310,878 |
| `research/source-registry.json` | `7b164880eb5a55d87ef77d8dd49fad4a789867f4` | 3,558,710 |
| `research/COVERAGE.md` | `51f4b6a5049bb1f25399e084ca8eed528fad609f` | 867,190 |
| `research/backfill-plan.md` | `bba58a002313fb25faa5f75c998aa84d215ebe07` | 360,802 |
| `research/LATEST.md` | `48dfa28c45bad796f207b836a7ab7437ccd388ef` | 461,956 |

The authenticated connector returned empty content for the large canonical queue and manifest and could not provide a complete parse of the large audit documents. Their blob SHAs and sizes were verified from the live tree, but their current membership/totals were **not** freshly parsed. The last reconciled snapshot remains only a carry-forward reference: queue **1,038**; manifest **2,716 records / 2,714 unique IDs / 2 duplicates**, **2,715** downloaded-status records, **33** explicit media-verified records, and **1,820,669,294** manifest-declared bytes. These are not current parsed counts or actual LFS payload totals.

## New-release discovery

Official source checks were made against eGazette, Income Tax Department/CBDT, CBIC Tax Information Portal, DGTR, Supreme Court, ITAT and GSTAT.

### eGazette

- The official home/listing exposes recent 28-Nov extraordinary entries and weekly Gazette issue **CG-DL-W-28112026-278254** (1.95 MB in the listing). It is a multi-ministry/multi-subject issue; no tax content was verified from its contents.
- The 28-Nov DGTR remand final finding for Semi-Finished Ophthalmic Lenses (DGTR publication 20-Nov; Gazette ID 278266) was already staged in the 29-Nov metadata shard. It is not counted again.
- Previously staged Gazette items 278237/278238 and the 25-Nov corrigendum/Notification 08/2026 leads were not duplicated.
- Direct eGazette PDF opens were unavailable through this research path. The known runner-side `SSL: CERTIFICATE_VERIFY_FAILED` issue remains unresolved; no TLS verification was weakened.

### Income Tax Department

The official Income Tax Department home page exposes the current legal catalogue: Income-tax Act, 2025; Income-tax Rules, 2026; 2026 forms; Income-tax Act, 1961; Income-tax Rules, 1962; circulars; notifications; treaties; and transition FAQs.

Useful official catalogue/primary-source URLs for the backfill:
- https://www.incometaxindia.gov.in/
- https://www.incometaxindia.gov.in/income-tax-act-202511
- https://www.incometaxindia.gov.in/income-tax-rule-2026
- https://www.incometaxindia.gov.in/income-tax-act
- https://www.incometaxindia.gov.in/income-tax-rules
- Income-tax Act, 1961 as amended by Finance Act 2026: https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_1961_as_amended_by_fa_act_2026-1-pdf
- Income-tax Act, 2025 as amended by Finance Act 2026: https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf

The official Income-tax Act, 2025 page also exposes Rules 2026, the 1961/2025 comparison utility, the Rules 1962/2026 comparison utility, forms, transition FAQs and guidance notes. These catalogue pages are reachable in web research; this does not establish runner reachability or authorize archival reproduction by itself.

### CBIC/GST

The official CBIC Tax Information Portal exposes the CGST Act, 2017 with PDF, HTML and amendment-history views. Example official act page: https://taxinformation.cbic.gov.in/content-page/explore-act/1000291/1000001. Its indexed content identifies enactment date 12-Apr-2017. The visible Latest Updates index remains older than the 28-Nov Gazette window; no new CBIC instrument was confirmed in this interval.

### Courts and tribunals

- Supreme Court latest orders/judgments lists **CGST and Central Excise Commissioner v. M/s Indore Treasure Market City Pvt. Ltd.**, C.A. No. 14942/2026, dated 28-Nov-2026 and uploaded 28-Nov at 17:18 IST. This was already staged in the 29-Nov source audit; no new judgment ID is created.
- The Supreme Court's other visible 28-Nov order (Hockey India) is not a tax matter.
- ITAT's 27-Nov notice-board additions are pronouncement/cause lists for 27-Nov and 30-Nov onward, not signed substantive judgment bodies. No new substantive decision binary was verified.
- GSTAT Latest Updates shows the BharatKosh circular and bench-reconstitution listing with 29-Nov display dates; a separate /whats-new/35 search result displays 30-Nov. The Public Announcements archive identifies the underlying Office Order No. 4/GSTAT/PB/2026 as dated 29-Jul-2026 and effective 1-Aug-2026, with a 749 KB attachment. The date discrepancy is an index/version lead only; attachment bytes were not compared.
- DGTR's official What's New page shows the already-staged 20-Nov remand finding and 26–27-Nov procedural notices. No distinct new DGTR release after the previous checkpoint was confirmed.

## Historical inventory findings from the live tree

This is a path inventory, not a full catalogue reconciliation or media validation.

### Direct-tax Acts and Rules

- `documents/official/` contains the Income-tax Act, 1961 consolidation amended by Finance Act 2026, the original Income-tax Act, 2025 Gazette text, and the Income-tax Act, 2025 consolidation amended by Finance Act 2026.
- It does **not** contain a distinct as-enacted Income-tax Act, 1961 PDF path. The official India Code index identifies Act No. 43 of 1961, enacted 13-Sep-1961; its direct page timed out in this check.
- The final-notified Income-tax Rules, 2026 PDF path exists, as do 2026 amendment/rule notification paths and several 2025 Income-tax Rules, 1962 amendment/form instruments.
- No consolidated/as-enacted Income-tax Rules, 1962 PDF path was found under `documents/official/`. The visible 1962-related paths are amendment/form instruments, not the original rule set or a reconciled full amendment chain.

### Finance Acts

There are 22 path hits containing Finance Act-related names, but they represent a mix of enacted Acts, related Gazettes, commencement notices, explanatory notes/highlights and duplicate paths—not 22 distinct enacted Finance Acts. The path years represented are **2010 and 2015–2026**. No 2011–2014 Finance Act paths were found in `documents/official/`; 2015–2017 entries include undated-folder paths and require source/version reconciliation. The 2010 filename itself says `original-text-pending`, so it is not treated as a verified original text.

### GST Acts and Rules

- As-enacted CGST, IGST and UTGST Acts (2017) and the GST Compensation to States Act (2017) have paths.
- CGST Act consolidated versions dated 2021 and 2022 have paths; a current 2026 consolidated CGST/IGST/UTGST/Compensation Act chain was not found in `documents/official/`.
- CGST Rules 2017 consolidated Part A and Part B/forms dated 2021 have paths. A current consolidated Rules set and year-wise amendment/corrigendum chain remain unverified.

### Case law and treaties

- `documents/official/case-law/` has **28 PDF paths** spanning 2018 and 2021–2026. The set includes selected Supreme Court/High Court/tribunal decisions and GSTAT/NAA orders, but also an ITAT office manual and an example order. It is not a comprehensive searchable substantive corpus; no 2019/2020 year folders appeared in this path inventory.
- Treaty-related paths: **25**, spanning 2016–2018 and 2024–2026. The set includes some press releases, notifications and synthesised treaty texts. Country/year, protocol, TIEA/MoU and entry-into-force reconciliation remains incomplete.

### LFS pointer samples (pointer metadata only)

Selected live Git LFS pointer files were fetched and their pointer OIDs/sizes parsed:
- Income-tax Act, 1961 consolidation (Finance Act 2026): OID/SHA-256 `ecdd7ea6ef58415848a0bca8f88854c23f52dcb830e9ce7eb42b4520f30db2fc`, pointer size **6,212,350**.
- Income-tax Act, 2025 as amended by Finance Act 2026: OID/SHA-256 `d54a0ed6a91673d1a4fbcef9b5e472c3efe441139fae38f85a5a0c5b2cfc998b`, pointer size **3,299,341**.
- Finance Act 2026 enacted Gazette: OID/SHA-256 `f01136356e61b2534328153941a68f13afd06fe8587d347757c89101d9cc564f`, pointer size **1,600,615**.
- Final-notified Income-tax Rules 2026: OID/SHA-256 `f565e0f5ff3bf8f717daeb507f5e8569e720abc3309e6719f6f085889c9b802f`, pointer size **10,111,559**.
- Notification 121/2026: pointer OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, pointer size **421,278**.
- DGIT(Systems) Notification 3/2026: pointer OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, pointer size **929,515**.

Pointer text does not prove that the underlying LFS object is currently retrievable or that the payload was freshly rehashed. The two protected notifications have prior manifest/media-verification records in earlier live reports; the large current manifest could not be parsed in this run. Neither was requeued.

## Actions workflow and runner

- Workflow: `.github/workflows/ingest-official-pdfs.yml`; schedule remains `21 * * * *` UTC and `workflow_dispatch` is present.
- Latest scheduled run: [#1034](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46300553681), attempt **3**, failed. Job `download-and-commit` completed as failure with **zero steps**; no runner-side collector, download, validation, LFS transfer or host probe ran.
- This run requested one authorized rerun of the failed job; attempt 3 also failed before workflow steps. The job-log endpoint returned Azure `BlobNotFound` (404). This is a runner/log-provisioning failure, not an observed PDF retrieval failure.
- Collector download attempts: **0**; collector retrieval failures: **0 observed** (the collector never started). New verified PDFs/LFS payload bytes: **0 / 0**.
- The hourly automation itself was confirmed enabled. No pause/disable or schedule change was made.

## Blockers and next priorities

1. Runner allocation/log availability for Actions run #1034; the workflow cannot perform ingestion until a runner executes.
2. Large queue/manifest/source-registry/COVERAGE/backfill/LATEST bodies exceed the connector's current content response. Blob SHAs/sizes are verified, but no full content rewrite or queue merge was attempted.
3. eGazette runner TLS certificate verification failure remains unresolved; retain cooldowns and strict TLS. No runner probe was possible this run.
4. DGTR reproduction permission remains a documented rights blocker for DGTR-hosted PDFs; official text/index visibility alone is not a licence to archive.
5. Reconcile original Income-tax Act 1961 and Rules 1962, missing Finance Act years, post-2017 GST Acts/Rules/amendments, treaty/protocol inventory, and substantive judgment corpus.
6. Audit the 2,459 pointer-like PDF paths against actual LFS object availability, first-page identity, byte count and SHA-256. Do not equate pointer size or manifest declarations with verified payload bytes.

No catalogue family is marked complete. No canonical queue or manifest entry was added or modified in this run.
