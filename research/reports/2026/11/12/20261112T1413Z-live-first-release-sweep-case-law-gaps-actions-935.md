# 12 November 2026 — live-first official release sweep and court-corpus gap audit

Checked at **2026-11-12 14:13 UTC (19:43 IST)**. Previous checkpoint: **13:04:23 UTC**.

## Executive delta

- **New binding Indian tax instruments verified:** 0.
- **New dated official guidance/form/schema versions verified:** 0.
- **New substantive tax judgment/order bodies with an official primary document verified:** 0.
- **New queue IDs added by this audit:** 0.
- **New verified PDFs:** 0. **Actual LFS payload bytes added:** 0.
- **Download attempts / media failures:** 0 / 0. There were no media attempts in the current manifest summary; do not interpret zero failures as successful ingestion.
- The live queue already reflects one post-13:04 discovery from the 13:16 portal sweep: `dgtr-rock-breaker-interested-party-final-4323a72a`. It is a DGTR procedural interested-party list, not a duty-imposition instrument, and remains permission-gated. It was not added again.

## Live main and file state

- Main commit at start: `ee3cac1c707b7bab81d042cb90d681a9b2ee02f3`.
- A recursive private-repository Git tree SHA was **not available** through the connected read interface. Individual live main files and their blob SHAs were fetched; no full-tree snapshot is claimed.
- Live blob SHAs:
  - `research/download-queue.json`: `66c803f0173ac867dd26fc805ce6ad086977f6d0`
  - `research/download-manifest.json`: `ecd5abd9aa9ed2978a20a0f20feee9a9d742ffad`
  - `research/source-registry.json`: `6f6de09419ed7735ab53edbf018a416b391e7c84`
  - `research/COVERAGE.md`: `7d7dcc7a5604052ced96a8792a6767581a0b0705`
  - `research/backfill-plan.md`: `dfd5b7d2e5ced7229750f87596c272cec87f990c`
  - `research/LATEST.md`: `66329fb6289576defcba42fbb35ba7f0f277ff4e`
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

## Official new-release sweep

### Income tax

The official Income Tax Department latest-news page currently shows:
- **Notification 141/2026**, dated 4 November and listed 6 November, effective 1 April 2026;
- **Notification 139/2026**, dated 30 October and listed 3 November;
- the **27 October Seventh Amendment Rules proposal**, which remains a proposal, not enacted rules.

No later dated statutory release was visible. The 121/2026 record is not the latest notification: its official PDF is dated 22 September, is the Fifth Amendment Rules, and comes into force on 1 October 2026. The official page also identifies Notification 3 of 2026 as the Form 98/rule 160 procedure.

### CBIC, GST Council and Gazette

- CBIC / Tax Information Portal direct retrieval timed out; no newer CBIC notification, circular, instruction or order could be verified from the direct catalogue.
- The GST Council press-release page still shows the **57th Meeting recommendations dated 8 October 2026** as its latest release. Recommendations remain nonbinding until implemented by an operative instrument.
- The visible 12 November eGazette extraordinary entries were from Road Transport and Highways, Railways and FSSAI, not the Ministry of Finance / Department of Revenue. Mixed weekly Gazette issues dated 7 November remain scope-review items; no tax instrument was established from an official binary in this pass.

### Courts and tribunals

- ITAT's current "What's New" list shows 11 November pronouncement/cause lists and administrative notices; no individual signed substantive order body was verified.
- GSTAT's homepage advertises its e-Journal as reporting judgments/orders only up to 31 August 2026; its latest visible circular is dated 3 November. The queue's 13:16 portal-discovery summary records four `SSLV3_ALERT_HANDSHAKE_FAILURE` errors for GSTAT announcement, Whats-new, explore-service and orders paths.
- The Supreme Court's latest-judgments page returned "No Documents found"; the latest-orders page showed orders through 5 November, uploaded 10 November. The case-status search requires a CAPTCHA; no bypass was attempted.
- Bombay High Court's official unified search page loaded but requires a security code before case-specific retrieval. No signed order PDF was resolved.
- CESTAT final-order search remains CAPTCHA-gated; no bypass was attempted.
- No new treaty/protocol was verified: the MEA treaty route returned its 404/error page. India Code's new official homepage returned no readable lines, so the catalogue/API route remains unresolved.

## Historical case-law leads — discovery only, not archived

1. **Arjun Flour Mills v State of Orissa**, Civil Appeal Nos. 8763 and 8909 of 1994. Secondary legal/news sources report a seven-judge decision on 4 November 2026 holding the reference academic after GST and leaving *S. Kodar* (1974) undisturbed. An official Supreme Court office report confirms the underlying appeal numbers and parties, but the current official latest-judgments page did not expose the 2026 judgment PDF and the official case-status workflow is CAPTCHA-protected. This is a high-value primary-source retrieval gap; it was not added to the media queue because the official final judgment URL/binary was not resolved.
2. **Nilesh Ramesh Modi v Income Tax Officer**, Bombay High Court Writ Petition No. 4898 of 2026, dated 2 November 2026, is a secondary-index lead concerning section 54F and computation of the recovery pre-deposit. The official Bombay High Court search requires a security code and no official PDF was found. It was not queued or archived.

Secondary indexes and press reports above are discovery leads only; they are not archive sources and were not used as substitutes for official binaries.

## Live queue and manifest

### Queue

- **908 records; 908 unique IDs; 0 duplicate IDs.**
- 358 direct PDF URLs.
- 58 candidate/alternate PDF URLs, of which 53 are candidate-only.
- 497 records have no PDF URL at all (550 lack a direct URL when candidate-only records are included).
- The queue's integrity record is timestamped 13:16:33 UTC.

The 13:16 portal-discovery summary records 50 pages checked, 1 new candidate queued, 1 existing metadata candidate enriched and 4 GSTAT TLS handshake failures. The one new DGTR item is permission-required before reproduction and remains unarchived.

### Manifest

- **2,708 records:** 2,707 `downloaded`, 1 `pending_identity_verification`.
- 2,697 PDF records.
- Total manifest-declared bytes: **1,816,515,074**.
- PDF-path declared bytes: **1,811,249,274**.
- The latest manifest summary is **13:16:33 UTC**, not this audit's time: 0 attempts, 0 new files, 0 downloaded/archived bytes, 0 media failures, 784 permission skips, 15 item retry-cooldown skips and 1 manual source-cooldown skip.
- The manual cooldown for `www.incometaxindia.gov.in` remains active until **19:21 UTC on 12 November**; it was not retried.

### Protected notifications rechecked

- **Notification 121/2026**: manifest status `downloaded`; 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. Current LFS pointer OID and size match the manifest. The official e-Filing PDF's first page identifies G.S.R. 830(E), the Income-tax (Fifth Amendment) Rules, 2026, dated 22 September and effective 1 October.
- **DGIT(Systems) Notification 3 of 2026**: manifest status `downloaded`; 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Current LFS pointer OID and size match the manifest. The official e-Filing PDF's first page identifies the Form 98/rule 160 procedure and its commencement date.

The official PDFs and first-page text were re-opened for identity confirmation, but the existing LFS payloads were not re-downloaded in this pass. No new LFS payload was added.

## Tree / LFS caveat

The last verified tree inventory from the 13:04 checkpoint recorded 2,718 PDF paths, 2,451 pointer-text paths and 267 ordinary-Git PDF paths (258,143,183 Git bytes). Those are **last-known** tree figures, not a newly re-audited tree snapshot. Pointer sizes and manifest-declared LFS bytes are not evidence of new payload transfer.

## Workflow and source blockers

- The workflow file still declares `21 * * * *` UTC and orders eGazette/portal/Supreme Court/Gazette discovery and metadata reconciliation before priority-LFS verification and PDF ingestion. No workflow change was made.
- The last directly inspectable Actions run was **#935**: [run 43221705551](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43221705551), job 131194562083. It failed with no visible steps; step retrieval returned an empty list and log retrieval returned `404 BlobNotFound`. Runner allocation and exact platform cause were not exposed. No runner-side source probes are evidenced. A newer private-repository Actions run list could not be enumerated through the available read interface.
- eGazette's prior runner-side `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; TLS verification was not disabled.
- CBIC / Tax Information direct retrieval timed out; GSTAT portal paths recorded TLS handshake failures; MEA treaty page returned 404; India Code has no readable catalogue content; CESTAT and Supreme Court/Bombay High Court case-search paths require CAPTCHA/security codes.
- The legacy Income Tax host remains on HTTP 403 cooldown. No blocked host was repeatedly retried.

## Highest-value historical gaps still open

1. As-enacted Income-tax Act 1961 and complete amendment history.
2. Original/as-enacted Income-tax Act 2025 and commencement history.
3. Finance Acts, Bills and memoranda by year, especially the 2009–2014 catalogue and Finance Act 2010.
4. Income-tax Rules 1962 and 2026, amending notifications and corrigenda.
5. CGST/IGST/UTGST and Compensation Acts, post-2017 amendments, CBIC notifications/circulars/orders.
6. Indian-notified DTAAs, TIEAs, protocols and MoUs.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions, including the unresolved Arjun Flour Mills and Bombay High Court leads above.
8. Annual forms, instructions, FAQs, schemas and validation utilities.

No subject/year family is complete. No media is claimed archived from an index title alone.
