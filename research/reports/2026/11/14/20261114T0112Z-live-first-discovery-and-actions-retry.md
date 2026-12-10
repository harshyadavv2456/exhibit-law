# Live-first Indian tax-law discovery and archive audit — 14 November 2026, 01:12 UTC

## Executive delta

- New in-scope official publications verified since the 00:12 UTC checkpoint: **0**.
- New dated official guidance versions: **0**. New substantive tax judgment/order bodies: **0**. New queue IDs: **0**.
- New verified PDF binaries: **0**. Actual Git LFS payload bytes added: **0**.
- Collector attempts / collector retrieval-or-validation failures: **0 / 0**. The GitHub Actions job failed before a runner step on all three attempts; no collector code ran.
- The 13-Nov eGazette candidates (IDs 277899, 277893 and 277892) remain in the queue as metadata-only records. They were not re-added or classified from their titles.
- No queue or manifest content was changed. Coverage remains incomplete.

This is a no-ingestion discovery checkpoint, not a successful collector execution.

## 1. Live repository snapshot

- Repository: `harshyadavv2456/NeuroTrom-legal`; branch: `main`.
- Main SHA at start: `7eac18714422c4f3b9cc8a334c4db73e184e7c1a`.
- Recursive tree SHA: `1ca364c45c4ca0ec3673bab51c8955494ac2f82e`; entries: **4374**; truncated: **no**.
- Current blob SHAs:
  - `research/download-queue.json`: `aa58b37358a42f9b4c3234c59b9bf0a9f3315b66`
  - `research/download-manifest.json`: `d6257839648bb2369a4d1ceaee7a24eb9493c968`
  - `research/source-registry.json`: `5270903c0a38bda8bdbf216a51f80e232fb6a15c`
  - `research/COVERAGE.md`: `40bf190677728b79e958e6f6a341f2622ead3878`
  - `research/backfill-plan.md`: `41f53f62cbc657b310c13d703a5e7bda05a30037`
  - `research/LATEST.md`: `e05ac0a5b9e40ff250a3a3463e3c2ed4cc869b77`
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

## 2. New-release discovery — first priority

**No new in-scope publication was verified in the 00:12–01:12 UTC window.**

- **Income Tax e-Filing:** the official Latest News listing still shows 06-Nov-2026 as the latest dated statutory update: Notification 141/2026 (instrument dated 04-Nov; effective 01-Apr-2026). The 03-Nov entry is Notification 139/2026 (dated 30-Oct). The 27-Oct Seventh Amendment Rules item remains a proposal, not enacted law. No 13/14-Nov item surfaced. [Official Latest News](https://www.incometax.gov.in/iec/foportal/latest-news)
- **CBDT notifications page:** the official Income Tax Department page identifies itself as the CBDT site, but the readable page extraction is only the page shell; no new dated item was verified from it. [CBDT notifications](https://www.incometaxindia.gov.in/notifications)
- **CBIC:** the Tax Information Portal search result still exposes Notification 10/2026-Central Tax (Rate), dated 28-Oct-2026. Direct opening timed out in this pass (the prior direct check recorded HTTP 502); no newer notification/circular/order PDF was verified. The CBIC-GST homepage responds and its “What’s New” panel continues to show HSNS Cess Notifications 01/02/03 of 2026 and Advisory 09/2026. [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) · [CBIC-GST](https://cbic-gst.gov.in/)
- **GST Council:** the official press-release catalogue still lists the 57th Meeting recommendations dated 08-Oct-2026 as the latest substantive meeting release. Recommendations are nonbinding until implemented by operative instruments. [Press releases](https://www.gstcouncil.gov.in/press-release)
- **eGazette:** targeted official-domain searches did not surface a 14-Nov Ministry of Finance tax entry. The three 13-Nov Ministry of Finance index candidates (277899/277893/277892) were already queued; their instrument identities and direct PDF binaries remain unverified. The direct Recent Uploads URL was not accessible via the web reader; no runner-side eGazette test occurred. [eGazette](https://egazette.gov.in/)
- **Supreme Court:** the homepage judgment list is dated through 06-Nov-2026; the Latest Orders page lists an order dated 05-Nov and uploaded 12-Nov. No tax-relevant decision body was identified. [Homepage](https://www.sci.gov.in/) · [Latest Orders](https://www.sci.gov.in/latest-orders/)
- **ITAT:** official notice-board search results show 13-Nov pronouncement lists, cause lists and administrative notices; direct page opening timed out in this pass. These are discovery indexes, not signed individual tax judgment/order bodies. No new substantive decision body was verified. [Notice Board](https://itat.gov.in/judicial/notice_board)
- **CESTAT:** the official home page responds and exposes Daily Orders / Final Orders navigation, but order search remains CAPTCHA-gated; no CAPTCHA bypass was attempted. [CESTAT](https://cestat.gov.in/)
- **GSTAT / NAA:** the official NAA/GSTAT Anti-Profiteering Final Orders page 1 opened. Its latest visible order dates are 23-Oct, 22-Oct and 14-Oct-2026; the listing-page footer says last updated 04-Nov-2026. The opened individual detail-page footers show 12-Nov-2026 as the site update timestamp. The 16 NAPA case records checked on that page are already represented in the queue; the readable detail pages did not expose a direct order-body PDF URL. The official copyright policy permits accurate reproduction with prominent source acknowledgement but excludes third-party-copyright material, so item-level review remains necessary. [Final Orders page 1](https://www.naa.gov.in/news.php?cat=2&page=1&pagesize=30) · [Copyright Policy](https://www.naa.gov.in/page.php?id=copyright-policy)
- **GSTAT e-Journal:** the official listing/search result reports decisions through 31-Aug-2026; direct retrieval of the GSTAT home page timed out. [GSTAT](https://gstat.gov.in/)

**Discovery result:** no new candidate met the evidence threshold for a queue addition. No title-only classification, inferred Gazette PDF URL, third-party mirror or nonbinding-to-binding reclassification was used.

## 3. Queue, manifest and media crosswalk

**Queue**
- **913 records / 913 unique IDs / 0 duplicates**.
- 360 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 500 records have neither.
- The recent 13-Nov eGazette candidates remain metadata-only. The NAA/GSTAT case records remain queued; direct order-body URLs were not resolved from the readable listing pages.

**Manifest**
- **2714 records / 2712 unique IDs / 2 duplicate IDs**.
- 2713 downloaded-status records; 1 pending identity-verification record.
- 2703 PDF-path records.
- **1,819,848,171 total manifest-declared bytes**; 1,819,026,303 downloaded-status declared bytes.

**Tree / LFS metadata**
- 2,724 PDF-named paths.
- 2,457 LFS pointer-text files occupying 322,010 Git bytes.
- 2,436 manifest-matched pointers; 21 unmatched pointer paths.
- 267 ordinary-Git PDFs occupying 258,143,183 Git bytes.
- 0 manifest PDF paths missing from the tree.
- 33 structured media-verification records and 202 first-page identity flags in the manifest.
- **No archive-wide LFS payload rehash was performed.** Pointer text bytes, pointer-declared object sizes and manifest-declared bytes are not bytes uploaded in this run.

**Protected notifications rechecked**
- Notification 121/2026: manifest status `downloaded`; LFS pointer OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size **421,278 bytes**; pointer matches the manifest. Not requeued. Payload not rehashed this pass.
- DGIT(Systems) Notification 3 of 2026: manifest status `downloaded`; LFS pointer OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size **929,515 bytes**; pointer matches the manifest. Not requeued. Payload not rehashed this pass.

These are live manifest/pointer consistency checks, not fresh PDF binary downloads.

## 4. Actions and runner status

- Authoritative workflow: [ingest-official-pdfs.yml](https://github.com/harshyadavv2456/NeuroTrom-legal/blob/main/.github/workflows/ingest-official-pdfs.yml). The YAML still declares discovery-first hourly cron `21 * * * *` UTC and strict TLS.
- Latest relevant run: [Actions #942](`https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43528616529`). Attempt 1 failed before visible steps; authorized rerun attempt 2 also failed before steps; a second authorized retry (attempt 3) was accepted and then failed at startup.
- Attempt 3 job ID: `132274943988`; job log URL was null and log retrieval returned **404 BlobNotFound**. The job exposed no runner and no visible steps.
- Workflow startup attempts failed: **3**. Collector attempts/failures: **0 / 0**. New verified PDFs: **0**. Actual LFS payload bytes added: **0**.
- No runner-side host reachability test, PDF download, first-page validation, manifest update or LFS upload occurred. These failures are runner/startup failures, not evidence that any source host failed from the runner.
- No later scheduled run #943 was visible by 01:12 UTC. Workflow enabled/disabled state is not exposed by the available read endpoint; no pause or disable action was taken. The separate hourly automation remains in operation.

## 5. Historical backfill — secondary workstream

1. **Income-tax Act, 1961:** the India Code PDF is an annotated/consolidated text with amendment notes, not proof of the original as-enacted Gazette text. Exact cutoff and reuse terms remain unresolved; the original-as-enacted candidate has no verified binary URL.
2. **Income-tax Act, 2025:** the manifest has a downloaded-status entry for the original Gazette Act (Act 30 of 2025), **6,428,678 declared bytes**, SHA-256 `7acfb16fd7f3db8b4f85fc532b6d6924478ef86fa2e5b7683d282f8825f8017c`, with a matching LFS pointer. The official Gazette search result identifies assent on 21-Aug-2025 and general commencement on 01-Apr-2026. Prior repository reports state that the original Gazette binary was fetched with TLS verification disabled; therefore strict-TLS source-to-binary provenance remains unresolved under the current rule. This run did not download or rehash the payload. [Official Gazette Act PDF](https://egazette.gov.in/WriteReadData/2025/265620.pdf)
3. **Finance Act 2010:** explanatory memorandum Parts 1–3 are already queued with source-reuse review pending; the complete enacted Act and year-wise Finance Act/Bill/memorandum series, especially 2009–2014, remain incomplete.
4. **Income-tax Rules 1962/2026:** amendment notifications, corrigenda, annual forms, instructions, FAQs, schemas and validation-rule versions remain incomplete.
5. **GST:** central CGST/IGST/UTGST/Compensation Acts and post-2017 amendments, plus State/UT GST Acts, Rules and notifications, remain incomplete.
6. **Treaties:** DTAA/TIEA/MoU/protocol texts need signature, notification, commencement and effective-date/version reconciliation.
7. **Judgments:** substantive signed SC/HC/ITAT/CESTAT/GSTAT decision bodies remain incomplete; cause/pronouncement lists are not substitutes.
8. **Media integrity:** 21 unmatched LFS pointer paths and a full archive-wide LFS payload rehash remain open.

Seven older NAA/GSTAT orders have direct official PDF URLs in the queue, but each is still subject to the official policy’s third-party-copyright exclusion and item-level review. No reproduction was attempted without resolving that review.

## 6. Reconciliation and next actions

- Queue and manifest blobs were re-fetched from live `main`; neither was modified.
- The workflow configuration was reviewed; discovery remains before ingestion and strict TLS is retained.
- Source reachability observations in this report are web research only. No GitHub Actions runner was allocated, so no runner-side host result is recorded.
- Continue new-release discovery first on the next run; preserve the 13-Nov eGazette candidates as metadata-only; retry the authoritative workflow on a later scheduled run; use remaining capacity for original 1961 Act provenance, strict-TLS 2025 Act verification, Finance Act 2010, Rules/forms, GST amendment chains, treaties and signed judgments.
- Coverage is **incomplete**. No subject/year catalogue is declared complete.
