# NeuroTrom hourly live-first release check and High Court case-law backfill

**Checked:** 8 November 2026, 12:43 IST (07:13:57 UTC)  
**Discovery window:** 8 November 2026, 10:46:34–12:40:17 IST (05:16:34–07:10:17 UTC)  
**Main at start:** `7e7a44a99c8ad1e795cbc32629c81b8b5b4423b9`  
**Main after queue update:** `8f2ef432267026413a61bb5c8345265862fdbb9b`

## Result

- New binding tax instruments: **0** confirmed.
- New substantive tax-judgment/order bodies: **0** confirmed.
- New current-release queue IDs: **0**.
- Historical metadata candidates added: **1** (Allahabad High Court VAT ROP lead; no PDF URL).
- New verified PDFs: **0**; actual new LFS bytes: **0**.
- Collector download attempts/failures: **0 / 0**. The collector did not start because Actions failed before steps.

## Live repository state

| Metric | Value |
|---|---:|
| Queue records | **872** |
| Unique queue IDs / duplicates | **872 / 0** |
| Direct PDF URLs | 324 |
| Candidate PDF URLs / candidate-only URLs | 58 / 53 |
| No PDF URL | 495 |
| Manifest records | **2,708** |
| Downloaded-status / pending identity | 2,707 / 1 |
| Manifest PDF records | 2,697 |
| Manifest-declared bytes | **1,816,515,074** |

The queue now contains one metadata-only High Court case-order lead; this does not change archived PDF count or bytes. The manifest's document records remain unchanged. A metadata-only manifest summary refresh was attempted twice but did not commit: both calls ended with an HTTP/2 response-body transport error. The live manifest blob SHA remains unchanged and its embedded last-run summary is still dated 7-Nov-2026 14:16:57 UTC. This report supersedes that stale summary for the current research-only run; no ingestion success is implied.

## Current-release discovery

1. **Income Tax Department:** latest visible entries were Notification 141/2026 (instrument dated 4-Nov, published 6-Nov; effective 1-Apr-2026), Notification 139/2026 (30-Oct, published 3-Nov), and the 27-Oct Seventh Amendment Rules proposal. Notifications 141/2026 and 139/2026 are already in the manifest; the proposal remains a proposal.
2. **CBIC:** the Tax Information Portal search surface showed Notification 10/2026-Central Tax (Rate), dated 28-Oct, as latest surfaced. Direct portal opening returned 502; no later 7–8 November instrument was verified.
3. **GST Council:** the 57th-meeting recommendations and FAQs dated 8-Oct remain latest visible substantive material; already represented and nonbinding until implemented.
4. **Supreme Court:** three orders uploaded 8-Nov, all dated 6-Nov—*Bar Council of the State of Telangana v. Bar Council of India*, *Lt. Col. (Dr.) Deep Shikha v. Union of India*, and *Rishabh Duggal v. Bar Council of India*. No apparent tax nexus; excluded.
5. **ITAT:** 6-Nov pronouncement lists for Mumbai, Ahmedabad, Jodhpur and Kolkata surfaced; no individual order body or PDF resolved.
6. **CESTAT:** accessible notice/circular index showed administrative notices/orders, not a new substantive tax decision.
7. **eGazette:** direct web access timed out. The previously recorded runner-side `CERTIFICATE_VERIFY_FAILED` remains unresolved; no runner was available to retest it. TLS verification was not disabled.
8. **NAA/GSTAT:** page 14 remained inaccessible; no order numbers, parties or PDF URLs were inferred.

## Historical case-law backfill

Added one metadata-only candidate:

- **Case:** *Commissioner Commercial Taxes v. S/S Sri Traders Galla Vyapari through proprietor Nitin Agrawal*
- **References:** AC/11359/2011; TTR/229/2010; TTR/230/2010
- **Date of decision:** 29-Oct-2026; case status: disposed
- **Order-list label:** “ROP - of Main Case”
- **Official case-status page:** https://www.allahabadhighcourt.in/apps/status_ccms/index.php/case-status/6022011

The direct case-status page timed out in the reader. No PDF URL, order text, first page, SHA-256, byte count or LFS pointer was obtained. Substantive status and court reproduction terms remain unresolved. This is not yet a verified substantive judgment.

A second Allahabad High Court case-status lead for *Principal Officer LG Electronics India Pvt. Ltd. v. Assistant Commissioner of Income Tax, Noida & Commissioner of Income Tax* showed a 7-Oct-2026 decision date and direct-tax category, but only an ROP listing; no separate candidate was added.

## Media and LFS integrity

The live tree had 4,239 entries and was not truncated; 2,718 PDF-named paths were present. All 2,697 manifest PDF paths were present. There were 21 extra PDF-named paths (20 samples and one ordinary Git blob at `documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf`). That extra Finance Act path is not an LFS pointer and its raw binary was not decoded for a `%PDF-` signature or SHA-256; it remains an integrity exception, not verified media.

The following live pointer files match the manifest OIDs/sizes:

| Document | LFS SHA-256 OID | Pointer size |
|---|---|---:|
| Notification 121/2026 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | 421,278 |
| DGIT(Systems) Notification 3 of 2026 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | 929,515 |
| Notification 141/2026 | `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061` | 323,675 |

These are pointer/manifest checks, not fresh downloads or fresh binary re-parses. None was requeued.

## GitHub Actions

- Manual run **#869**, attempt 1: failed before steps.
- Manual run **#869**, attempt 2 (retry): failed before steps; job `128660773645`, empty steps; log retrieval returned `404 BlobNotFound`.
- Scheduled run **#868**, attempt 2: also failed before steps.
- Collector attempts/failures: **0/0**. These are downloader counters only; the Actions jobs themselves failed.
- Workflow YAML declares hourly cron `21 * * * *` UTC. The repository workflow's enabled-state flag is not directly exposed. The separate NeuroTrom hourly automation remains enabled with no end date.

[Run #869](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42455355966) · [Scheduled run #868](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42453820525)

## Highest-value gaps

- NAA/GSTAT page 14 onward; page-14 access blocker and item-level third-party-rights review.
- Original/as-enacted Income-tax Acts 1961 and 2025 amendment histories; Finance Acts/Bills/memoranda by year; Income-tax Rules 1962/2026 and amendments.
- CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC notifications, circulars, orders and corrigenda.
- Treaties/protocols; annual forms, guides, FAQs, schemas and validation rules.
- A substantive searchable Supreme Court, High Court, ITAT, CESTAT and GSTAT corpus with case-specific PDFs and source-term clearance.

No subject/year catalogue is complete.
