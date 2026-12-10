# Live-first Indian tax-law release discovery — 21-Nov-2026 08:55 IST / 03:25:23Z

## Executive result

- **New publications dated after the previous 07:46 IST check: 0 verified.** The current official e-Filing Latest News page still lists Notification 141/2026 (dated 04-Nov, posted 06-Nov) and Notification 139/2026 (dated 30-Oct, posted 03-Nov) as its latest statutory entries.
- **Four official Income Tax Department PDFs were newly resolved and text-identity checked.** Notifications 142/2026, 143/2026 and 144/2026 are instrument-dated 16-Nov-2026; the FAST-DS FAQ filename/title carries 20.11.2026 as its document date. Separate publication dates for 143/2026, 144/2026 and the FAQ were not independently verified. Notification 142/2026 retains an existing Gazette 277953 metadata candidate, but its direct eGazette PDF timed out, so its publication date is not revalidated in this pass. No release with a verified publication date after the previous checkpoint was found.
- The existing metadata-only Gazette 277953 candidate for Notification 142/2026 is staged for enrichment with its official Department-hosted PDF URL. Notifications 143/2026 and 144/2026 and the FAST-DS FAQs are staged as three new idempotent queue candidates.
- The official Income Tax Department PDFs were parsed by the web reader and their first-page instrument identity/date matched. **No raw PDF binary was downloaded or validated by the collector.** The legacy Department host displays an all-rights-reserved notice and no reproduction licence is recorded; the collector code explicitly keeps all four candidates on `terms_review_pending` with `permission_granted=false`. No media archival is attempted until rights review resolves.
- **New verified PDF binaries: 0. Actual LFS payload bytes added: 0. Collector attempts: 0.** The current queue has not yet been updated: the push-triggered Actions jobs failed before runner allocation.
- Two source-code commits successfully added the idempotent candidate enrichment and tests, and removed an unverified direct eGazette media URL. Current `main`: `632a1c55f33ed1fe5e47eee4ee6d5c289c842d50`.

## Newly resolved official documents

| Document | Instrument/document date; publication-date status | Official identity / effect | Official PDF source |
|---|---|---|---|
| CBDT Notification 142/2026, S.O. 6239(E) | Instrument date 16-Nov-2026; Gazette ID 277953 metadata candidate retained, publication date not revalidated | Joint Plant Committee specified-income exemption under section 10(46) of the 1961 Act, preserved through section 536(2) of the 2025 Act; deemed applicable FY 2022-23 through FY 2025-26 | https://www.incometaxindia.gov.in/documents/d/guest/notification-no-142-2026-pdf |
| CBDT Notification 143/2026, S.O. 6240(E) | Instrument date 16-Nov-2026; separate publication date not verified | Joint Plant Committee exemption under Schedule III, Table Sl. No. 36 read with section 11 of the 2025 Act; applicable tax year 2026-27 | https://www.incometaxindia.gov.in/documents/d/guest/notification-no-143-2026-pdf |
| CBDT Notification 144 of 2026-CBDT, S.O. 6241(E) | Instrument date 16-Nov-2026; separate publication date not verified | Tata Memorial Centre approved for scientific research under sections 45(3)(a)(i) and 45(4)(b), read with rules 32 and 34; effective tax years 2026-27 to 2030-31 | https://www.incometaxindia.gov.in/documents/d/guest/notification-no-144-2026-pdf |
| FAST-DS Supplementary FAQs, Q.51 onward | Document date 20-Nov-2026 from filename/title; separate publication date not verified | Official explanatory FAQ continuation for the Foreign Assets of Small Taxpayers Disclosure Scheme, 2026; guidance, not an amendment | https://www.incometaxindia.gov.in/documents/d/guest/supplementary-faqs-fast-ds-pdf |

The PDFs contain 2, 1, 1 and 11 pages respectively in the web-reader extraction. Notification 142's text states the retrospective FY/AY application; Notification 143 states tax year 2026-27; Notification 144 states tax years 2026-27 through 2030-31. No single `effective_date` is invented for the notifications whose applicability is expressed as a tax-year range.

## Queue and manifest

The live `main` tree was fetched at this checkpoint: **4,453 entries**, root tree SHA `b9c50f29cf09acca5ccfa077afe0e6ed6287e72f`.

- Queue blob SHA: `a49133babaed99e7837a475bb12c6c19bb29dd9c`, file size 4,496,392 bytes. The authenticated connector returned blank content for this oversized JSON file; its last successfully parsed unchanged snapshot reports **1,018 records / 1,018 unique IDs / 0 duplicate IDs**, 373 direct PDF URLs, 103 candidate PDF URLs (98 candidate-only), and 547 records without either URL. Last parsed `updated_at_utc`: 2026-11-20T14:52:35Z. These counts are the last parsed snapshot, not a fresh parse of the 4.5 MB blob.
- Manifest blob SHA: `66e9d68372efdd89abf30183679bfa7c59648fb8`, file size 5,309,966 bytes. The connector returned blank content for this oversized JSON file; its last successfully parsed unchanged snapshot reports **2,716 records / 2,714 unique IDs / 2 duplicate IDs**, 2,715 downloaded-status records and 1 pending identity-verification record. Manifest-declared bytes: **1,820,669,294 total**, comprising 1,819,847,426 downloaded-status bytes and 821,868 pending bytes. Last parsed `updated_at_utc`: 2026-11-20T14:53:26Z. The stored `last_run_summary` is stale and is not used as this run's metrics.
- The queue and manifest blobs are unchanged from the last parsed snapshot. The four new source records are in the collector's idempotent priority-candidate function, but **not yet persisted to the live queue** because no Actions runner executed.
- Manifest and media files were not written.

## Protected LFS pointers

The two protected pointer files were re-read from live `main`:

- Notification 121/2026: pointer blob SHA `cd61e18ad863141661ab7238091f61e42a061fd5`; LFS SHA-256/OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size **421,278 bytes**.
- DGIT(Systems) Notification 3 of 2026: pointer blob SHA `3bc7db17bcd420a878545d2899ceeaee2df54d09`; LFS SHA-256/OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size **929,515 bytes**.

Both remain marked downloaded in the last parsed unchanged manifest snapshot and were not requeued. Their LFS payloads were not materialized or rehashed in this run; pointer size is not fresh payload verification.

## Official-source checks

- **Income Tax Department legacy host:** all four direct official PDF URLs resolved and their PDF text was readable. This is a web-reader check, not a GitHub Actions runner test. The host's all-rights-reserved notice means reproduction permission remains unresolved; all four candidates are rights-held.
- **Income Tax e-Filing:** `https://www.incometax.gov.in/iec/foportal/latest-news` responded. Its latest dated statutory entries remain 141/2026 and 139/2026; no 21-Nov tax-law publication was listed.
- **GST Council:** the official press-release page responded; its latest listed press release is dated 08-Oct-2026 and concerns recommendations of the 57th GST Council meeting. Treat recommendations as nonbinding until implemented by a competent legal instrument.
- **eGazette:** homepage and direct 277953 PDF retrieval timed out through the web reader. The previously recorded GitHub Actions `SSL: CERTIFICATE_VERIFY_FAILED` remains the last runner-side eGazette result. The direct eGazette PDF URL is not stored as a verified media URL.
- **CBIC Tax Information Portal:** direct homepage and candidate PDF paths timed out through the web reader. The third-party leads for Customs Notification 37/2026 and Circular 48/2026 remain unverified and were not added or legally classified.
- **India Code:** homepage retrieval failed through the web reader; search results did not yield the original Income-tax Act 1961/2025 or original Income-tax Rules binary in this check.
- **Courts/tribunals:** no new signed substantive tax judgment/order body was verified. ITAT pronouncement/cause lists and a CESTAT administrative adjournment notice are not counted as decisions.

No runner-side source host tests occurred because the Actions jobs did not allocate a runner.

## Actions and workflow

- Scheduled run **#990** (`44855798600`) failed at 02:25:25Z before runner allocation; job `136697596726`, `runner_id=0`, zero steps.
- Push run **#991** (`44860825781`) failed at 03:22:58Z before runner allocation; job `136713555631`, `runner_id=0`, zero steps.
- Latest push run **#992** (`44861015623`) failed at 03:25:10Z before runner allocation; job `136714167045`, `runner_id=0`, zero steps. No collector logs, downloads or LFS transfers were produced.
- The workflow YAML remains unchanged (blob SHA `0739c35bcdef02cc511fc8e47218dba91e8b0df8`) with its hourly cron `21 * * * *` UTC and discovery-before-ingestion order. No schedule was disabled or modified.
- Code/test commits: `6cd8e7b134a361b35fc6824ada18203cafd7ed37` (priority candidate enrichment) and `632a1c55f33ed1fe5e47eee4ee6d5c289c842d50` (remove unverified eGazette media URL). The latest commit is the current main head.

## Highest-value historical gaps

No historical media batch ran. The next backfill priorities remain:

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement/savings chain; Income-tax Act, 2025 commencement and transition history.
2. Original Income-tax Rules, 1962 (S.O. 969(E), 26-Mar-1962), amending notifications/corrigenda, and the 2026 Rules with annual forms, instructions, schemas and validation rules.
3. Year-wise Finance Acts, Finance Bills and explanatory memoranda, especially the 2009-2014 gap and original Finance Act 2010 text.
4. As-enacted CGST, IGST, UTGST and Compensation Acts and all post-2017 amendments; CBIC Rules, general notifications, circulars, orders and corrigenda.
5. DTAA/TIEA/MoU texts and protocols with signature, notification, entry-into-force and effective dates.
6. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders, excluding cause lists and pronouncement notices.
7. Reconcile 21 unmatched LFS pointer paths, the unmanifested Finance Act 2025 PDF, the pending Titanium Dioxide Gazette 277401 identity record and 278 archived-but-unindexed documents.

**Historical coverage remains incomplete.** No subject/year catalogue family is declared complete.


## Supplemental historical catalogue check — 21-Nov-2026 09:00 IST

The official e-Filing downloads catalogue responded and exposes the AY 2026-27 ITR-1 to ITR-7 utilities, schemas, schema-change documents and validation PDFs with version/release dates. The ITR-2 Excel utility is version 1.5, latest released 12-Nov-2026 (ZIP utility, not a PDF legal publication). The ITR-2 Validation Rules PDF is version 1.0, dated 26-May-2026, 51 pages: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/CBDT__e-Filing_ITR%202_Validation%20Rules_AY%202026-27_V1.0.pdf. The ITR-2 Schema Change Document is version 1.2, dated 13-Aug-2026, 5 pages, with revision history 1.0 (26-May), 1.1 (26-Jun) and 1.2 (13-Aug): https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-08/ITR%202_Schema%20change%20document_AY2026-27_V1.2.pdf.

Earlier archive audits say ITR-1 through ITR-7 validation PDFs are already represented in the manifest and identify ten additional ITR schema/validation pointers requiring binary/first-page verification. Therefore these ITR-2 items are recorded as catalogue reconciliation targets, **not requeued** without a fresh manifest/pointer match. The existing crawler already seeds both e-Filing downloads pages, so no additional seed-code change is needed. No raw binary, SHA-256 or LFS payload was verified in this historical cross-check.
