# Live-first official tax-law discovery and Supreme Court PDF-resolution report

**Checked:** 18-Nov-2026 08:40 UTC (14:10 IST)  
**Previous recorded checkpoint:** 18-Nov-2026 01:40:02 UTC  
**Repository:** [NeuroTrom-legal](https://github.com/harshyadavv2456/NeuroTrom-legal)  
**Main at discovery start:** a81f12633eb1d4b1745bd88c0994a3456b0d2386  
**Tree at discovery start:** 87ce584c1bda5b483ce59a34aa779f037490a0c2

## Executive delta

- New dated statutory or binding tax-law publications confirmed since the previous checkpoint: **0**.
- New nonbinding GST Council publications or dated official guidance/form versions confirmed: **0**.
- One previously listed Supreme Court case advanced from listing metadata to an official judgment-body/PDF-text resolution: **2026 INSC 1222, M/s. Sterling and Wilson Pvt. Ltd. v. Union of India and others**. This is not a new publication date; it is a new body-level resolution of a case lead already surfaced.
- New verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- Collector/download attempts: **0**.
- Historical backfill candidates processed by a runner: **0**.

## Current official publication checks

### Income Tax Department / e-Filing

The official [e-Filing homepage](https://www.incometax.gov.in/iec/foportal/) and [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) responded in the web-reader layer.

The latest dated statutory updates visible remain:
- **Notification No. 141/2026**, dated 04-Nov-2026, displayed 06-Nov-2026; the portal summary says no TDS on specified dividend paid between qualifying IFSC aircraft-leasing units, subject to Form 1(N), with effect from 01-Apr-2026.
- **Notification No. 139/2026**, dated 30-Oct-2026, displayed 03-Nov-2026; Income-tax (Eighth Amendment) Rules, 2026, adding Rule 189A and Form 112A.

The homepage also currently displays an undated FADS 2026 rollout/Form 3 availability note and an undated integrated payment-module announcement covering payments under both Income-tax Acts. No standalone dated PDF, versioned form file or direct public user-guide URL was resolved. These remain portal guidance/availability leads, not newly verified legal publications.

### CBIC / GST Council / Gazette

- The CBIC homepage timed out in the web-reader. The Tax Information Portal was inaccessible through the reader; no new CBIC notification/circular/order could be verified in this turn.
- The GST Council source surface responded; no newer publication than the previously recorded 57th-meeting recommendations dated 08-Oct-2026 was surfaced. Council recommendations remain nonbinding until operative instruments are verified.
- Direct eGazette access timed out. The known GitHub Actions certificate-verification failure for egazette.gov.in remains unresolved; no runner was available in this turn to test it. No alternate official URL for a new Gazette tax instrument was confirmed.
- The legacy www.incometaxindia.gov.in host remains on the recorded 24-hour HTTP 403 cooldown until **2026-11-18T18:27:04Z**. It was not retried. The modern www.incometax.gov.in portal responded.

### Courts and tribunals

The [Supreme Court homepage](https://www.sci.gov.in/) currently lists:

- **M/s. Sterling and Wilson Pvt. Ltd. v. Union of India and others**
- C.A. No. 14228/2026; Diary No. 43631/2025
- Judgment date: **16-Nov-2026**
- Homepage upload timestamp: **16-Nov-2026 18:29:09 IST**
- Neutral citation: **2026 INSC 1222**

The official [judgment PDF endpoint](https://api.sci.gov.in/supremecourt/2025/43631/43631_2025_7_1501_75985_Judgement_16-Nov-2026.pdf) is resolved. The web-reader parsed the PDF text as 28 pages. Its first-page text identifies “Reportable”, “2026 INSC 1222”, the Supreme Court of India, and the parties. The official [Latest Orders](https://www.sci.gov.in/latest-orders/) page also responded.

The judgment body concerns CGST/SGST on supply and installation of solar power generating systems under EPC contracts for 01-Jul-2017 to 31-Dec-2018. It holds:
1. The 70:30 deemed goods/services ratio introduced by Notification No. 24/2018-Central Tax (Rate) took effect prospectively from 01-Jan-2019.
2. Circular No. 163/19/2021-GST allowed assessees to opt for the 70:30 ratio for specified pre-2019 supplies; it did not make that ratio compulsory for all taxpayers for 01-Jul-2017 to 31-Dec-2018.
3. The Section 74 extended limitation/fraud premise was unsustainable on these facts.
4. Detachable solar PV systems were not converted into immovable property/works contracts merely because they were fixed to a civil foundation for stability.
5. The appeal was allowed and the CGST orders dated 17-Jan-2025 and 24-Jan-2025 were set aside.

The [ITAT](https://itat.gov.in/) search surface returned cause/pronouncement lists for 19-Nov-2026, not substantive decisions. CESTAT final-order search remains CAPTCHA-gated. GSTAT direct retrieval timed out. No bypass was attempted.

## Copyright and media gate for 2026 INSC 1222

The [Supreme Court Website Policies](https://www.sci.gov.in/website-policies/) state that site content may be reproduced only with due and prominent source acknowledgement, must not be used misleadingly/objectionably, and that the reproduction permission does not extend to material identified as third-party copyright. Item-level third-party review is therefore still required.

The discovery code now stores the direct official URL as candidate_pdf_url only. It deliberately leaves pdf_url blank and keeps the item out of the archive path until all of the following are verified from raw bytes:

- final URL after redirects;
- leading PDF signature;
- successful parser read and binary-level first-page identity;
- actual byte count;
- SHA-256;
- item-level third-party material review and source acknowledgement conditions.

A raw binary download was not obtained in this execution environment. The web-reader's parsed PDF text is discovery/identity evidence only, not proof of the raw binary. No byte count, SHA-256, LFS pointer or archive claim is made.

## Repository changes

Commit [a81f12633eb1d4b1745bd88c0994a3456b0d2386](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/a81f12633eb1d4b1745bd88c0994a3456b0d2386) updates:
- scripts/queue_supreme_court_tax_orders.py: exact diary/date mapping to the official Supreme Court PDF candidate URL; body-based GST classification; explicit binary/rights pending fields; pdf_url remains blank.
- tests/test_queue_supreme_court_tax_orders.py: regression assertions for the candidate URL and the distinction between observed web text and verified raw bytes.

The candidate has **not yet been written to the live queue** because the workflow did not execute its discovery step. The full queue JSON was not replaced or partially reconstructed.

## GitHub Actions execution

- Scheduled [run #974](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44237650609), attempt 2: failure before steps.
- Push-triggered ingestion [run #975](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44268865464), attempts 1 and 2: both failed before steps.
- Push-triggered validation [run #182](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44268865465), attempts 1 and 2: both failed before steps.

The four push-triggered job executions returned zero steps; job-log retrieval returned 404 BlobNotFound. The scheduled job also failed before steps. The available job records did not expose a precise platform-level cause. Consequently:
- no runner-side host/TLS probes;
- no test suite execution;
- no collector or downloader attempts;
- no PDF bytes downloaded;
- no manifest update;
- no LFS upload.

The workflow YAML still has schedule: 21 * * * * and workflow_dispatch; it was not disabled or modified.

## Live repository state

### Main/tree and file blobs at discovery start

| Object | SHA | Size |
|---|---|---:|
| main commit | a81f12633eb1d4b1745bd88c0994a3456b0d2386 | — |
| main tree | 87ce584c1bda5b483ce59a34aa779f037490a0c2 | — |
| research/download-queue.json | 051a0daa8bea65d9c273aa6edcd323cb88ceb109 | 3,759,728 bytes |
| research/download-manifest.json | 6fbe4447cad638495646edbc45a3b1964473dd5d | 5,305,008 bytes |
| research/source-registry.json | 10a9aa230f263ec9f541e63e35e8ee1f5fe11469 | 3,505,064 bytes |
| research/COVERAGE.md | 1255249f2069f1371e99e882344f0880e539925e | 747,402 bytes |
| research/backfill-plan.md | 200140f83f192e11898644c6af7287ecfa528f56 | 270,397 bytes |
| research/LATEST.md | 1a5923e00a079e7bbcc6d1fd8a741e7188cac9ec | 233,686 bytes |
| .github/workflows/ingest-official-pdfs.yml | 0739c35bcdef02cc511fc8e47218dba91e8b0df8 | 19,260 bytes |

### Queue and manifest

- Queue: **978 records / 978 unique IDs**; 367 direct PDF URLs; 100 candidate PDF URLs (95 candidate-only); 516 with neither. The current queue blob SHA is shown above.
- Manifest: **2,715 records / 2,713 unique IDs / 2,714 downloaded / 1 pending**; **1,820,048,742 declared bytes**. Its current blob SHA is shown above. The last persisted collector summary is 2026-11-18T05:41:21Z: 978 queued, 0 attempted, 978 remaining, 0 new files, 0 bytes downloaded/archived, 857 permission skips. This is not a successful collector result from this turn.

### LFS inventory and protected notifications

The live Git tree contains **2,725 PDF paths**: **2,458 LFS pointer texts** (pointer file sizes 129–133 bytes) and **267 ordinary Git PDFs**. Pointer text bytes are not LFS payload bytes. The 21 unmatched pointer paths and archive-wide payload re-hash remain open.

The two protected pointers were re-read from current main:
- Notification 121/2026: pointer blob cd61e18ad863141661ab7238091f61e42a061fd5; LFS OID/SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f; payload size **421,278** bytes.
- DGIT(Systems) Notification 3 of 2026: pointer blob 3bc7db17bcd420a878545d2899ceeaee2df54d09; LFS OID/SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15; payload size **929,515** bytes.

Their OIDs/sizes match the previously verified manifest records. The current manifest blob is 6fbe4447cad638495646edbc45a3b1964473dd5d, but its 5.3MB minified content could not be extracted through the available line-range fetch (the range response was empty). The two latest manifest commits changed only run-summary/cooldown metadata, not document records; therefore the prior pointer/manifest comparison remains the latest available record-level evidence. No fresh per-record manifest read or binary rehash is claimed. Neither notification was requeued or re-downloaded. These are pointer-continuity checks, not new payload downloads.

## Highest-value remaining gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement/repeal/savings history.
2. Income-tax Act, 2025 commencement and amendment/version history.
3. Enacted Finance Acts and original Gazette binaries by year, especially 2011–2014; the 2011/2012 Bill components and 2013/2014 Bills/memoranda do not close enacted-Act gaps.
4. Income-tax Rules 1962/2026, amending notifications/corrigenda, annual forms, instructions, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts, post-2017 amendments, Rules and CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU texts, protocols and amendment/entry-into-force history.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments/orders, with the newly body-resolved Sterling judgment still awaiting raw-binary and rights validation.
8. Reconcile 21 unmatched pointer paths and perform archive-wide LFS payload re-download/re-hash.

Coverage remains incomplete. No subject/year catalogue is marked complete.

## Secondary historical backfill source-resolution

This run also made a read-only historical source pass after the live-release sweep:

1. **Act 43 of 1961 metadata:** the official India Code search/catalogue record identifies the Income-tax Act, 1961 as Act 43 of 1961, enacted 13-Sep-1961 and in force from 01-Apr-1962; it is repealed from 01-Apr-2026 by the Income-tax Act, 2025. The currently surfaced India Code text is consolidated/annotated, not the original as-enacted Gazette text. Direct India Code page retrieval timed out in this check.
2. **Official Department historical section pages:** the legacy Income Tax Department site surfaced section-level versions for 1963, 1969, 1978, 1979, 1980, 1994, 1997 and 2024. These are not a single original Act PDF. The 1994 section page explicitly carries a Taxmann Publications copyright notice; the pages are discovery/reference only and are not eligible for copying or archival without item-level rights clearance. The legacy host remains on its recorded HTTP 403 cooldown until 18:27:04 UTC; no runner retry was made.
3. **Finance Bill 1961:** the Department hosts an HTML Finance Bill 1961, Bill No. 10 of 1961, at https://www.incometaxindia.gov.in/w/finance-bill-131. It is a Finance Bill, not the Income-tax Bill that became Act 43 of 1961. Its displayed 29-Nov-2025 upload date is not the Bill's original publication date. It is HTML-only and remains a separate historical candidate.
4. **Income-Tax Bill 1961:** official Rajya Sabha publications list the Income-Tax Bill, 1961 and describe it as a Money Bill; the official legislative-history publication records recommended amendments to clauses 13, 88 and 288. The primary Bill number and Bill text/PDF were not located. Sources: https://cms.rajyasabha.nic.in/UploadedFiles/ElectronicPublications/Journey_1952.pdf and https://cms.rajyasabha.nic.in/UploadedFiles/ElectronicPublications/Chambe.pdf.
5. The official Union Budget 1960-61 speech PDF at https://www.indiabudget.gov.in/doc/bspeech/bs196061.pdf is contextual evidence about the 1961-62 fiscal proposals, not the Finance Bill, Income-tax Bill or enacted Act.

No historical PDF was downloaded or archived from these sources. No queue/manifest entry was added; the full queue was not reconstructed while the Actions runner remained unavailable. The original Act and primary Income-Tax Bill text remain open historical blockers.


### India Code consolidated Income-tax Act 1961 — existing candidate rechecked (08:50 UTC)

The official [India Code PDF](https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf) was successfully parsed by the web-reader in this follow-up. Its first page identifies “THE INCOME-TAX ACT, 1961”, “ACT NO. 43 OF 1961” and 13-Sep-1961; section 1(3) states general commencement on 01-Apr-1962. The parsed document contains 9,633 text lines. It is not the original as-enacted Gazette text: the body includes modern inserted sections, omitted provisions and amendment footnotes through at least Act 7 of 2019 (effective 01-Apr-2020). The PDF also contains the note “Subject to verification and confirmation by the Department”. No explicit Finance Act 2020 or 2021 amendment reference was found in the inspected text, but the exact consolidation cutoff remains unknown.

This is the existing queue candidate, identified in prior records as indiacode-income-tax-act-1961-official-text-version-status-pending; it was not requeued and no duplicate was created. The separate original-as-enacted candidate remains unresolved. Raw binary downloads were attempted against both the official bitstream URL and the official upload host alternate:
- https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf
- https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=a1961-43.pdf&type=actfile

Both raw binary attempts failed in this execution environment. The web-reader text preview is not a raw binary; no PDF signature, final URL, byte count, SHA-256 or LFS object is claimed.

The separate official Department HTML Finance Bill 1961 page identifies Bill No. 10 of 1961 and is not the Income-Tax Bill 1961. Official Rajya Sabha publications confirm the Income-Tax Bill 1961 was a Money Bill and record recommended amendments to clauses 13, 88 and 288; the primary Bill number and PDF remain unresolved. The Department's historical section pages are section-level reference text, not the original Act; the 1994 page explicitly carries Taxmann copyright and remains rights-held.
