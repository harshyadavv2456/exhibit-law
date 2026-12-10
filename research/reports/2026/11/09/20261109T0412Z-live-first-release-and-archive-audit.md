# Live-first official release and archive audit — 9 November 2026, 04:12 UTC (09:42 IST)

## New-release discovery first

- Newly confirmed, previously unrepresented binding tax instruments: **0**.
- Newly confirmed substantive tax-judgment/order bodies: **0**.
- New dated official guidance candidates: **0**.
- New queue IDs: **0**. The four 08-Nov SETU/DGTR procedural extension records and the 07-Nov Montelukast extension were already queued. No title or Gazette issue number was promoted to a verified PDF.
- Income Tax e-Filing Latest News still shows Notification 141/2026 (portal publication 06-Nov; instrument dated 04-Nov; effective 01-Apr-2026), Notification 139/2026 (03-Nov), and the 27-Oct Seventh Amendment Rules proposal. The first two are already represented; the Seventh Amendment remains a proposal, not enacted Rules. Source: https://www.incometax.gov.in/iec/foportal/latest-news.
- CBIC-GST homepage responds. Its visible “What’s New” items are HSNS Notification 03/2026, Advisory 09/2026, Notifications 02/2026 and 01/2026, and HSNS Act 35/2025; all are already represented. The Tax Information Portal direct page was not accessible in this check; the last surfaced dated batch remains 28-Oct-2026, with no later instrument primary-verified.
- GST Council press-release listing still shows the 57th Meeting recommendations dated 08-Oct-2026 as its latest substantive release. These recommendations are nonbinding until implemented by operative instruments.
- SETU/DGTR lists AD/OI/046, 049, 057 and 059/2026 dated 08-Nov, plus AD/OI/053/2026 dated 07-Nov; all are already queued as procedural trade-remedy records, not customs-duty imposition notifications. AD/OI/063/2026 is displayed with a 12-Nov-2026 publication date; it is future-dated and was not queued or treated as published.
- Supreme Court Latest Orders shows 06-Nov orders uploaded on 08-Nov; the newly surfaced cases are non-tax. Existing tax/customs/GST leads remain queued, including unresolved official order PDFs.
- ITAT’s latest visible notice-board batch is uploaded 06-Nov and includes pronouncement/cause-list indexes. These are not the substantive order bodies; no new decision body was verified. CESTAT’s homepage and order-search pages respond, but the search requires CAPTCHA; no CAPTCHA bypass was attempted.
- eGazette and GSTAT direct pages timed out. eGazette’s previously observed GitHub Actions certificate-verification failure remains unresolved; TLS verification was not weakened. Delhi High Court listing URL was not accessible in this web check; Bombay High Court recent-judgment page timed out.
- Official India Budget archive confirms that `bill2.pdf` is a Finance Bill 2010 direct-tax component, as introduced in Lok Sabha on 26-Feb-2010 (Bill No. 10 of 2010). The matching candidate `indiabudget-finance-bill-2010-direct-tax-component-chapters-i-ii-as-introduced` already exists in the queue with `candidate_pdf_url` set and `pdf_url` blank. It remains a Bill component, not an enacted Finance Act, and its media remains pending source-reuse terms review. No duplicate was added. The current India Budget website policy requires due permission for reproduction: https://www.indiabudget.gov.in/budget2022-23/website-policies.php.

## Live repository state at check

- Repository: `harshyadavv2456/NeuroTrom-legal`; branch: `main`.
- Main commit/tree SHA: `5c123c2772550856d4e4afa1d69ed1d13d118dd0` (recursive tree: 4,263 entries; not truncated).
- Start-of-check blob SHAs:
  - `research/download-queue.json`: `94a2c1e2004719d1b118cdc307f9373b7163d1a2`
  - `research/download-manifest.json`: `f31d1430b2a41edf6a4ed750da36de54d8f53818`
  - `research/source-registry.json`: `ac28fa570af241e91f5b97ac1779df8e8a9c8134`
  - `research/COVERAGE.md`: `b135acf9aaa2e7e38d4d9eb696d5f802adad539b`
  - `research/backfill-plan.md`: `99804859d201ef4660b341697616507a115869ab`
  - `research/LATEST.md`: `aeb700f44aee84444ed47f398ef50fc94a49f3aa`
  - `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`
  - `scripts/ingest_official_pdfs.py`: `bedac706e0372bad5888121b642f1d094cd56bb2`
- Queue: **886 records, 886 unique IDs, 0 duplicates**; 336 direct PDF URLs, 53 candidate-only PDF URLs, 497 records with no direct or candidate PDF URL. The queue’s current integrity audit is marked verified.
- Manifest: **2,708 records** (2,707 downloaded-status; 1 pending identity verification); **2,697 PDF records**; total declared bytes **1,816,515,074**, including **1,811,249,274** declared bytes across PDF records. These are manifest declarations, not a fresh full-payload hash audit.
- PDF/LFS tree inventory: **2,718 PDF paths**; **2,451 LFS-pointer-sized blobs** containing **321,223 bytes of pointer text**; **267 ordinary-Git PDF blobs** totalling **258,143,183 bytes**. All 2,697 manifest PDF paths match tree paths. There are 2,430 manifest-matched LFS-pointer paths with **1,553,106,091 manifest-declared payload bytes**, plus 21 unmanifested pointer paths. This is a pointer/path crosswalk, not a fresh materialization or payload-hash audit. The 21 unmanifested pointers include the known Finance Act 2025 alias and sample PDFs.
- Notification 121/2026 remains `downloaded` in the manifest (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`). Notification 3 of 2026 remains `downloaded` (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`). Their current LFS pointer text OIDs and sizes match the manifest values. Notification 3’s manifest record also retains structured `%PDF-` and first-page identity verification. This check did not materialize either full LFS payload; neither item was requeued.

## Workflow and media result

- Latest scheduled Actions run observed: [run #903](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42552435234), created 09-Nov-2026 02:42:53 UTC; conclusion: failure. Its job exposed zero steps.
- Latest manual workflow attempt: [run #904](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42557214321), created 09-Nov-2026 03:35:15 UTC; conclusion: failure. Its job exposed zero steps; log retrieval returned HTTP 404 `BlobNotFound`. Collector execution and runner-side source probes were not established.
- The manifest’s 03:35:00Z `last_run_summary` is a metadata/queue refresh, not evidence of a successful collector execution: attempted=0, new_files=0, bytes_downloaded=0, bytes_archived=0, failures=0, 762 permission skips, 15 per-item retry-cooldown skips, and one manual source-cooldown host (`www.incometaxindia.gov.in`). The latest 15 historical attempt records (08-Nov 17:51:40–17:51:43 UTC) comprise 14 first-page identity mismatches and one non-PDF response; these are not failures from this check.
- **New verified PDFs: 0. Actual LFS bytes uploaded: 0. Collector attempts in this orchestration pass: 0.** No binary was downloaded or uploaded in this pass.
- Web-accessible in this check: `www.incometax.gov.in`, `cbic-gst.gov.in`, `gstcouncil.gov.in`, `setu.dgtr.gov.in`, `www.sci.gov.in`, `itat.gov.in` search/index material, `cestat.gov.in` homepage/search forms, and `indiabudget.gov.in`. These are web observations only, not GitHub Actions runner reachability tests.
- Direct web access timed out or failed for `egazette.gov.in`, `gstat.gov.in`, `taxinformation.cbic.gov.in`, the Delhi High Court URL used, and the Bombay High Court recent-judgment URL. CESTAT search is CAPTCHA-gated. No runner was available to verify host reachability during the failed Actions runs.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history; version history and commencement of the Income-tax Act, 2025.
2. Original enacted Finance Acts and year-wise Bills/memoranda, especially 2009–2014; distinguish complete Bills, individual components, memoranda and enacted Acts.
3. Income-tax Rules 1962/2026, amending notifications, corrigenda, forms, instructions, FAQs, schemas and validation rules.
4. CGST/IGST/UTGST/Compensation Acts and amendments; year-wise CBIC notifications, circulars, orders and forms.
5. DTAA/TIEA/MoU protocols, Indian notification counterparts, versions and effective dates, subject to source terms.
6. Substantive Supreme Court/High Court/ITAT/CESTAT/GSTAT decisions; resolve Arjun Flour Mills and older NAA/GSTAT catalogue pages.
7. Reconcile 21 unmanifested LFS pointer paths; complete full LFS payload/hash/first-page audit; migrate 267 ordinary-Git PDF blobs only through an authorized Git LFS workflow.

Coverage remains incomplete. No new release or historical media candidate was added in this check; the 2010 Finance Bill source was identity-checked at the official index/PDF-text level and remains queued with reuse permission pending.

## Additional official e-Filing verification

- The official Form 3 FADS 2026 user manual was re-opened at https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um. It identifies Form 3 as the Rule 7 intimation of payment under Chapter IV of the Finance Act, 2026, explains Form 4 under Rule 8, the ITNS 289 challan and the payment/interest timeline. The page displays no publication/revision date. Its “PDF” icon links resolve to `pdf-icon.svg` and `pdf-icon-dark.svg`, not PDF documents; the manual is HTML guidance. The existing queue record `incometax-fads-2026-form3-user-manual-html-pdf-unresolved` already covers it, so no duplicate was added and no PDF status was asserted.
- The portal’s Form 3 index confirms the user-manual link but exposes no actual PDF attachment URL in the rendered page: https://www.incometax.gov.in/iec/foportal/newdownloads/form3.
- Notification 141/2026 is already in the live manifest as `downloaded` (323,675 bytes; SHA-256 `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061`; publication date 06-Nov-2026; instrument dated 04-Nov-2026; effective 01-Apr-2026). Notification 139/2026 is also already `downloaded` (320,031 bytes; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`). Neither was requeued.

## Repository-write audit

- Substantive writes: this report, the source-registry run record, and the LATEST/COVERAGE/backfill-plan checkpoint updates were committed successfully; the queue and download manifest were left unchanged.
- During a later attempt to insert an additional Form 3 note into LATEST.md and COVERAGE.md, the selected heading was absent. The resulting update calls submitted identical file content and created two no-op commits: `e4a604f14700422024c9a8bce8d9b15a00ff8598` and `fab3d5b50ede2ac325c06e7822c72e74a44b80cd`. Commit inspection confirmed neither changed any files. This was an execution mistake against the no-empty-commit constraint. No history rewrite was attempted; the subsequent report addendum and source-registry record preserve the substantive Form 3/Notification 141 findings. No PDF, queue, manifest or LFS content changed in those no-op commits.
