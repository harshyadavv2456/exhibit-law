# Live-first official Indian tax-law discovery checkpoint — 14 November 2026, 03:11 UTC

## Executive delta

- Discovery window: **02:14–03:11 UTC, 14-Nov-2026**.
- New in-scope official tax-law publications verified: **0**.
- New dated guidance versions: **0**; new substantive tax judgment/order bodies: **0**; new queue IDs: **0**.
- New archive-grade PDF binaries verified: **0**.
- Actual PDF payload bytes uploaded to Git LFS: **0 bytes**.
- Collector download attempts / collector retrieval-validation failures: **0 / 0**.
- GitHub Actions #942 attempt 5 failed before visible steps; one additional workflow attempt failed in this run, five attempts have now failed for this run ID. No runner-side source checks or collector execution occurred.

This is a no-ingestion discovery checkpoint, not a successful collector run. The separate hourly automation remains enabled with no end date.

## 1. Live repository state at run start

- Repository: `harshyadavv2456/NeuroTrom-legal`; branch: `main`.
- Main commit SHA: `04e2775fe6648c8a1e20cf611ccdaa82f52f276e`.
- Root tree SHA: `c33da6eea4a16fc8071ed3ad69ac8c62fb58f058`; entries: **4375**.
- Live pre-update blob SHAs:
  - Queue: `aa58b37358a42f9b4c3234c59b9bf0a9f3315b66`
  - Manifest: `d6257839648bb2369a4d1ceaee7a24eb9493c968`
  - Source registry: `c4f67fb162fee568c553fa823d6593222de6da35`
  - Coverage: `e8e0cc0a350a38761da28fc34e142444a64e771f`
  - Backfill plan: `80ccad2539554a062928c63739dd9610cb7b0c0b`
  - Latest: `9b30e047770833fe00c03ba7dfa9d182162fe219`
  - Workflow: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

## 2. New-release discovery — first priority

**No new in-scope item met the official-source evidence threshold in the 02:14–03:11 UTC window.**

- **Income Tax e-Filing:** the official Latest News page still shows 06-Nov-2026 Notification 141/2026 (instrument dated 04-Nov; effective 01-Apr-2026), 03-Nov Notification 139/2026 (instrument dated 30-Oct), and a 27-Oct proposal for the Seventh Amendment Rules. The proposal is not enacted law. No later dated statutory item was visible. [Official Latest News](https://www.incometax.gov.in/iec/foportal/latest-news)
- **CBIC-GST:** the official homepage/What's New page still surfaces HSNS Notifications 03/2026, 02/2026 and 01/2026, HSNS Act No.35 of 2025 and Advisory 09/2026. The three HSNS notifications and Act are already manifest-downloaded; Advisory 09/2026 is already queued as procedural guidance with rights review pending. No new instrument was surfaced. [CBIC-GST](https://cbic-gst.gov.in/)
- **CBIC Tax Information Portal:** the search surface continues to expose 28-Oct-2026 Notification 10/2026-Central Tax (Rate). Direct page opening timed out; the earlier runner-side issuer-chain TLS failure/502 remains untested in this run. [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/)
- **GST Council:** the official press-release catalogue still lists the 57th Meeting recommendations dated 08-Oct-2026 as the latest substantive meeting release. These recommendations are nonbinding until implemented through operative instruments. [Press releases](https://www.gstcouncil.gov.in/press-release)
- **eGazette:** the current official search result shows 13-Nov rows 277893 (amendment to Notification 4/2018-Customs), 277892 (Tariff Value Notification) and adjacent row 277891 (commodity-trading notification). The first two were already queued metadata-only; 277891 was not added because instrument-level tax scope was not established. The earlier 277899 candidate remains queued from a prior official-index observation but was not reverified on the current page. Direct PDF opening was inaccessible; no first page, exact instrument identity or effective date was verified. [eGazette](https://egazette.gov.in/)
- **eGazette reproduction terms:** the official About Us text states that Gazette notifications are freely accessible to the public and also says the Controller of Publications holds copyright. Public access is not a blanket reproduction licence; keep media pending item-level terms/permission review. [Official About Us search result](https://egazette.gov.in/)
- **Supreme Court:** the official Latest Orders page shows Rita Tikku v. State of Haryana, W.P.(C) No.640/2026, dated 05-Nov-2026 and uploaded 12-Nov-2026. No tax nexus was established. No new substantive tax decision body was verified. [Latest Orders](https://www.sci.gov.in/latest-orders/)
- **ITAT:** 13-Nov pronouncement/cause lists and administrative notices surfaced in search, but the direct notice-board page timed out. No signed individual substantive order body was verified. [Notice Board](https://itat.gov.in/judicial/notice_board)
- **CESTAT:** the official final-order search page responds but displays a CAPTCHA field. No bypass was attempted and no new decision body was verified. [Final Order Search](https://cestat.gov.in/final-order-status)
- **GSTAT:** the search surface exposed statistics and service navigation, not an individual decision body; direct page opening timed out. Prior runner strict-TLS failure was not retested.

Discovery outcome: no new candidate was added, no title-only legal classification was made, and no third-party mirror was promoted to an official archive source.

## 3. Queue and manifest

**Queue (live before checkpoint update)**
- **913 records / 913 unique IDs / 0 duplicates**.
- Direct `pdf_url`: **360**.
- Candidate PDF URL: **58** (candidate-only: **53**).
- No direct or candidate PDF URL: **500**.
- The three 13-Nov Gazette candidates remain metadata-only; no new queue ID was added.

**Manifest (unchanged by this run)**
- **2714 records / 2712 unique IDs / 2 duplicate IDs**.
- Downloaded-status records: **2713**; non-downloaded/pending: **1**.
- Manifest-declared total bytes: **1,819,848,171**; downloaded-status declared bytes: **1,819,026,303**.
- PDF-path records: **2703**.
- The manifest blob was not changed because no new PDF passed binary validation.

## 4. Git LFS metadata and protected notifications

The current tree has **2,724 PDF-named paths**: **2,457 LFS pointer-text files** occupying **322,010 Git bytes**, and **267 ordinary Git PDFs** occupying **258,143,183 Git bytes**. The latest full crosswalk on this unchanged tree matched **2,436** pointers to manifest records and left **21 unmatched pointer paths**; no manifest PDF path was missing from the tree.

The matched LFS pointers previously declared **1,556,439,188 payload bytes**. This is pointer metadata, not a fresh payload rehash. No archive-wide LFS payload rehash was performed in this run. Actual LFS bytes added in this run: **0**.

**Notification 121/2026** remains `downloaded` and `media_verification.status=verified`; the live LFS pointer OID and size match its manifest SHA-256 and 421,278-byte record. **DGIT(Systems) Notification 3 of 2026** remains `downloaded` and verified; its LFS pointer matches its SHA-256 and 929,515-byte record. Neither was requeued. The pointer checks do not constitute a fresh payload download or rehash.

## 5. Actions and runner status

- Authoritative workflow: `.github/workflows/ingest-official-pdfs.yml`; YAML still declares hourly cron `21 * * * *` UTC and strict TLS.
- [Actions run #942](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43528616529), attempt **5**, completed with failure before visible steps.
- Job ID: `132294436292`; job step metadata was null; log retrieval returned **404 BlobNotFound**.
- This run added one failed workflow retry; five attempts for run #942 have now failed. Collector attempts/failures remain **0 / 0**; no runner-side source reachability test occurred.
- The precise GitHub Actions startup cause is not exposed. Do not interpret the failure as evidence that any source host failed from the runner.

## 6. Historical backfill — secondary workstream

No new historical candidate met the exact-official-source, identity and rights threshold in this pass. CBIC HSNS Act No.35 of 2025 and HSNS Notifications 01/02/03 of 2026 are already manifest-downloaded; they were not requeued. Advisory 09/2026 remains guidance, not a statutory notification, with rights review pending.

Highest-value gaps remain:
1. Original as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Strict-TLS provenance and section-wise commencement reconciliation for the Income-tax Act, 2025.
3. Year-wise Finance Acts, Bills and explanatory memoranda, especially 2009–2014 and the complete Finance Act 2010.
4. Income-tax Rules 1962/2026, amendment notifications, corrigenda, annual forms, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC Rules, circulars and orders.
6. DTAA/TIEA/MoU/protocol texts with signature, notification, commencement and effective dates.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions, not cause lists or pronouncement lists.
8. Reconciliation of 21 unmatched LFS pointer paths and a full archive-wide payload hash audit.

Coverage remains incomplete; no subject/year catalogue is declared complete.

## 7. Automation and repository update

- The separate automation was checked through its task record: `is_enabled=true`, hourly, `Asia/Calcutta`, with no end date. It was not paused or disabled.
- Repository workflow enabled/disabled state is not directly exposed by the available read endpoint; the YAML cron remains present.
- Queue checkpoint metadata and research status files were updated to record this verified no-new-release result. The manifest and all PDF/LFS media were left unchanged.
- Main SHA at run start: `04e2775fe6648c8a1e20cf611ccdaa82f52f276e`; root tree SHA at run start: `c33da6eea4a16fc8071ed3ad69ac8c62fb58f058`.
- Report path: `research/reports/2026/11/14/20261114T031110Z-live-first-discovery-and-actions-retry.md`.

