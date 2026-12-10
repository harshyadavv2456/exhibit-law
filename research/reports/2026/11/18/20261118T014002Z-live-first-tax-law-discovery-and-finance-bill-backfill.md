# Live-first tax-law discovery and historical Finance Bill backfill — 18-Nov-2026

## Current-release discovery (primary)

Discovery window: **2026-11-18 00:05:28–01:40:02 UTC**. No new binding tax instrument, enacted Finance Act, Rules amendment, CBDT/CBIC notification or circular, nonbinding GST Council publication, signed substantive tax judgment body, or dated official guidance/form version was verified in this window. Supreme Court tax-title listings uploaded on 17-Nov were already represented by metadata-only queue records before this window; they are not counted as new releases or substantive decision bodies.

Official surfaces checked:
- [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news): latest dated statutory item remains Notification 141/2026 (listed 06-Nov); Notification 139/2026 (listed 03-Nov) is already archived.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/): official search/index results still surface the 28-Oct batch; direct page retrieval timed out. No later instrument identity was verified.
- [CBIC-GST](https://cbic-gst.gov.in/): targeted official-domain search surfaced no newer dated tax instrument.
- [GST Council press releases](https://gstcouncil.gov.in/press-release): latest visible release remains the 57th-meeting recommendations dated 08-Oct-2026; recommendations are nonbinding until implemented by an operative instrument.
- [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/): page responded; 17-Nov tax-title listings were already queued as metadata-only candidates. The latest visible 17-Nov upload at 19:22:50 IST was not tax-related.
- [eGazette](https://egazette.gov.in/): direct reader timed out and targeted 18-Nov Ministry of Finance searches did not resolve a new tax instrument. Prior runner-side certificate-verification and DNS failures remain unresolved; TLS checks were not weakened.
- [India Code](https://www.indiacode.nic.in/): the official Act 43/1961 PDF text is discoverable, but it is a consolidated/annotated excerpt with later amendment references, an uncertain cutoff and no verified raw binary; it is not the original as-enacted Gazette text.
- [MEA Indian Treaties Database](https://www.mea.gov.in/indian-treaties-database.htm): no new tax treaty/protocol publication surfaced.

These are web-search/web-reader observations, not runner-side HTTP tests.

## Historical backfill added and corrected

The queue now contains **22 historical Finance Bill/memorandum records** added or expanded in this run: **21 official PDF component candidates plus one HTML-only full-text record**.

### Finance Bill, 2011 — 8 official components

The official [2011 Finance Bill catalogue](https://www.indiabudget.gov.in/budget2011-2012/bill.asp) splits Bill No. 8 of 2011 (introduced 28-Feb-2011) into eight PDF components. All eight component URLs are queued: `bill1.pdf`, `bill2.pdf`, `bill31.pdf`, `bill32.pdf`, `bill41.pdf`, `bill42.pdf`, `bill5.pdf` and `bill6.pdf`. The earlier queue label “complete Bill” was corrected: `bill1.pdf` is Part 1 (Chapters I–II opening), not the complete Bill. Continuation components are separately identified by the official catalogue's chapter links and their extracted content.

### Finance Bill, 2012 — 9 official components

The official [2012 Finance Bill catalogue](https://www.indiabudget.gov.in/budget2012-2013/bill.asp) splits Bill No. 11 of 2012 (introduced 16-Mar-2012) into nine PDF components. All nine component URLs are queued: `bill1.pdf`, `bill2.pdf`, `bill31.pdf`, `bill32.pdf`, `bill41.pdf`, `bill42.pdf`, `bill5.pdf`, `bill6.pdf` and `bill7.pdf`. The earlier queue label “complete Bill” was corrected: `bill1.pdf` is Part 1 (Chapters I–II opening), not the complete Bill. Continuation components are separately identified by official chapter links and extracted content.

### Other historical records

- **Finance Bill, 2013**, Bill No. 18 — official Income Tax Department [full-text HTML page](https://wm.incometaxindia.gov.in/w/finance-bill-173); no PDF compilation resolved. The CMS upload date 11-Nov-2025 is not treated as the Bill's publication date.
- **Finance Bill, 2013 Memorandum, Part 1** — direct-tax explanatory document; nonbinding; official PDF candidate.
- **Finance Bill, 2013 Memorandum, Part 2** — customs/excise/service-tax explanatory document; nonbinding; official PDF candidate.
- **Finance Bill, 2014 (Interim Budget)**, Bill No. 7 — complete 9-page Bill as introduced on 17-Feb-2014; distinct from the later Finance (No. 2) Bill.
- **Finance (No. 2) Bill, 2014**, Bill No. 35 — complete 75-page Bill as introduced on 10-Jul-2014; distinct from the enacted Finance (No. 2) Act, 2014.

The 21 PDF links are **candidate URLs only**. The official [2011](https://www.indiabudget.gov.in/budget2011-2012/terms.asp), [2012](https://www.indiabudget.gov.in/budget2012-2013/terms.asp), [2013](https://www.indiabudget.gov.in/budget2013-2014/terms.asp), [2014](https://www.indiabudget.gov.in/budget2014-2015/terms.asp) and [2014 Interim](https://www.indiabudget.gov.in/budget2014-2015%28i%29/terms.asp) Union Budget Terms of Use pages contain general disclaimers but no express reproduction licence. No blanket permission was inferred: all 21 PDF candidates remain `terms_review_pending` with `pdf_url` blank. The 2013 full Bill record is HTML-only and has no PDF URL. Bills are not classified as enacted Acts; memoranda are nonbinding explanatory documents.

No raw PDF binary was downloaded or archived.

## Live repository and media state

- **main SHA after queue component expansion:** `28ddf7ee58050d83431d541509e20fed34c06599`
- **Queue:** 978 records / 978 unique IDs; 367 direct PDF URLs; 100 candidate PDF URLs (95 candidate-only); 516 with neither a direct nor candidate PDF URL. Queue blob SHA: `70819461a6ae65692c06b17c8e88999077920cd1`.
- **Manifest:** 2,715 records / 2,713 unique IDs; 2,714 downloaded-status records and 1 pending; **1,820,048,742 total manifest-declared bytes**. Manifest unchanged; blob SHA: `efbc04ab03bee1fd03b18e038a8d30b91ae470d8`.
- **Tree media metadata:** 2,725 PDF paths; 2,458 LFS pointer text files (322,141 Git-stored pointer bytes); 267 ordinary Git PDFs (258,143,183 bytes). No manifest path was missing from the tree. The last full crosswalk found 21 pointer paths not mapped to manifest paths: one Finance Act 2025 alias with matching SHA/size, plus 20 sample/synthetic/manual reference PDFs. Archive-wide payload re-download/re-hash remains outstanding.
- **New PDFs verified:** 0. **Actual LFS payload bytes added:** 0. Candidate URLs and pointer-text sizes are not PDF payload bytes.

### Protected records rechecked

- Notification 121/2026: manifest status downloaded; 421,278 bytes; SHA-256/LFS pointer OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size matches.
- DGIT(Systems) Notification 3 of 2026: manifest status downloaded; 929,515 bytes; SHA-256/LFS pointer OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size matches.

Neither was requeued. The live LFS pointer text was re-read, but the underlying PDF payloads were not re-downloaded/re-hashed in this run.

## Actions execution

Scheduled workflow [run #973](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44194902036), attempt 3, ended **failure**. Job ID `134509534742` had zero visible steps and runner ID 0; job-log retrieval returned **404 BlobNotFound**. The authorized rerun was accepted, but the replacement attempt failed before runner allocation. No runner-side host probes, downloader attempts, PDF downloads or LFS writes occurred. No later run number was visible in the live Actions list at the 01:40 UTC check. The workflow file still declares `21 * * * *`; it was not disabled or modified. This is an Actions execution blocker, not proof that any official host failed from a runner.

## Highest-value historical gaps remaining

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement/savings chain. The India Code PDF candidate remains a consolidated/annotated excerpt with an uncertain cutoff, not the original Act.
2. Income-tax Act, 2025 commencement, amendments and version history.
3. Enacted Finance Acts and original Gazette binaries by year. The 2011/2012 Bill component sets and 2013/2014 Bill/memorandum records do not close the enacted-Act gaps.
4. Income-tax Rules 1962/2026, amendment notifications/corrigenda, annual forms, instructions, schemas and validation rules.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU treaty texts and protocols.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; cause lists and case-title listings are not decision bodies.
8. Reconciliation of the 21 unmatched pointer paths and archive-wide LFS payload re-hash.

**Coverage remains incomplete.** No subject/year catalogue-complete claim is made.
