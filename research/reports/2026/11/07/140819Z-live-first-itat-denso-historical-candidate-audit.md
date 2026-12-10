# Live-first official discovery and ITAT historical candidate audit

**Checked:** 7 November 2026, 19:38 IST / 14:08 UTC  
**Run-start main:** 3c54ce157d33ea045bee852d1385bb1d824a993e  
**Queue before:** f65cbd5c3ad6e7dd7aa594ba84b468265a2cdcb8  
**Manifest before/after:** 862ab0af11cab03d89e43ca2bd98be5709b2101c

## Executive result

- Newly published, previously unrepresented statutory tax instruments confirmed: **0**.
- Newly confirmed substantive tax judgment bodies in the current-release window: **0**.
- New historical candidate added: **1** — an official ITAT Delhi order, Denso International India Private Limited v. DCIT, ITA No. 6688/Del/2025, pronounced 13 March 2026.
- New verified PDFs: **0**.
- Actual new Git LFS payload bytes: **0**.
- The Denso PDF is queued only; reproduction terms, runner-side binary validation, final URL, actual byte count, SHA-256 and LFS pointer remain pending.

## 1. Current official-release discovery

Discovery window: 7 November 2026 13:03:27–14:08:19 UTC.

| Official source | Current observation | Treatment |
|---|---|---|
| [Income Tax Department — Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Latest dated entry is 6 Nov: Notification 141/2026, dated 4 Nov, effective 1 Apr 2026. Notification 139/2026 is dated 30 Oct / listed 3 Nov. The 27 Oct Seventh Amendment Rules item is expressly a proposal. | All represented; no new instrument. |
| [CBIC-GST](https://cbic-gst.gov.in/) | What's New lists HSNS Notifications 03/2026, 02/2026, 01/2026 and HSNS Act 35/2025. | Existing items; no new dated tax instrument confirmed. |
| [GST Council press releases](https://www.gstcouncil.gov.in/press-release) | Latest visible substantive release remains the 57th-meeting recommendations dated 8 Oct 2026. | Recommendations remain nonbinding until implemented through operative instruments. |
| [Supreme Court — Latest Orders](https://www.sci.gov.in/latest-orders/) | Latest visible list upload is 7 Nov 2026 at 14:47 IST, earlier than this discovery window. Tax/customs matches identified in the list are already represented; no new substantive tax order body was resolved. | No new queue ID. |
| [ITAT — What's New](https://itat.gov.in/page/whatsnew) | Official homepage/search listing shows the Mumbai pronouncement list for 5–6 Nov, uploaded 6 Nov. The list is an index, not the underlying judgments. Direct What's New page timed out. | No list-only item treated as a judgment. |
| [eGazette](https://egazette.gov.in/) | Direct web retrieval timed out. | Existing weekly-issue scope candidates remain pending; no new item inferred. |
| GSTAT | No new order attachment or verified judgment body resolved. | Existing pending candidates retained. |

No new current statutory instrument or substantive judgment candidate was added.

## 2. Historical ITAT candidate added

**Denso International India Private Limited v. DCIT, Circle 7(1), Delhi**  
**ITA No. 6688/Del/2025**  
**Date of hearing:** 9 March 2026  
**Date of pronouncement:** 13 March 2026

Official primary-source PDF:
https://itat.gov.in/public/files/upload/1773399416-wb25jh-1-TO.pdf

The official PDF text preview identifies the case on its first page and states the hearing and pronouncement dates. Its substantive discussion concerns:
- employer PF/ESI contribution treatment under section 43B, with the AO directed to allow the deduction if the contribution was deposited before the return-filing due date; and
- a refund of excess Dividend Distribution Tax claimed under the India–Japan DTAA, with the AO to quantify the amount.

This is a case-specific ITAT order, not legislation and not a binding rule for all taxpayers.

**Chronology anomaly preserved:** paragraph 2.1 of the official PDF cites Intertek India ITA Nos. 2903 and 2904/Del/2025 as an order dated 07.11.2026, which is later than the Denso order's 13.03.2026 pronouncement. A separate public case listing reports the Intertek order date as 07.01.2026:
https://indiankanoon.org/doc/21585926/

That secondary listing suggests a possible typographical error, but the official Intertek order itself was not resolved in this pass. The source text was not altered and the discrepancy is not treated as resolved.

**Queue treatment:** historical-backfill candidate, official URL resolved, primary source identified, but collection/reproduction terms are pending review. The queue explicitly keeps direct_pdf_binary_verified=false and instrument_identity_verified=false. The scheduled runner must not archive media until the applicable ITAT terms/permission basis is confirmed and all binary checks pass.

## 3. Live queue and manifest

| Metric | Live value after queue update |
|---|---:|
| Queue records | 499 |
| Unique queue IDs | 499 |
| Duplicate IDs | 0 |
| Direct pdf_url records | 311 |
| Candidate-only URLs | 10 |
| Records with neither direct nor candidate PDF URL | 178 |
| Manifest records | 2,708 |
| Downloaded-status records | 2,707 |
| Pending manifest records | 1 |
| Total manifest-declared bytes | 1,816,515,074 |
| Downloaded-status declared bytes | 1,815,693,206 |
| Pending declared bytes | 821,868 |

The single pending manifest record remains Titanium Dioxide Gazette 277401, with unresolved first-page identity. It is not counted as verified media.

The manifest was not modified. Its last persisted run summary is dated 13:24:25 UTC and reports zero attempts, zero new files, zero downloaded/archived bytes and zero failures. That summary predates this discovery pass and is not represented as a current ingestion run.

## 4. Media ingestion and Actions

No ingestion workflow executed to completion during this pass. No new PDF or LFS payload was added.

Latest accessible Actions observations from the preceding checkpoint:
- [Manual run #835](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42373393001): failed; job metadata exposes no steps or logs.
- [Manual run #834](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42373113873): failed; no visible steps or logs.
- [Scheduled run #828](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42357391715): failed; no visible steps or logs.
- Latest runner-reaching collector run #825: 4 download attempts, 4 failures, 0 new verified PDFs, 0 new LFS bytes; 382 permission skips and 5 item cooldown skips. One explicit diagnostic was an empty response from the legacy Income Tax headless API; the other three failures were aggregated and not individually exposed.

Run #825 also reverified 33 existing priority LFS objects representing 36,369,157 existing payload bytes. Those are not new uploads.

The current connector did not expose a private-repository workflow-run enumeration endpoint, so no claim is made that #835 is the newest run after this check.

## 5. Protected documents

Live manifest records and LFS pointer OIDs/sizes remain consistent:

| Document | Payload bytes | SHA-256 / LFS OID |
|---|---:|---|
| Notification 121/2026 | 421,278 | 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15 |
| Notification 141/2026 | 323,675 | 384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061 |

The first two retain nested materialized-binary verification records. Notification 141/2026 retains first-page verification and matching pointer metadata; its binary was not rematerialized in this pass. None was requeued.

## 6. Source health and blockers

Latest runner-side sweep is still run #825 (7 Nov 07:48:22 UTC): 50 pages checked, 36 responded, 14 failed.

- **GSTAT:** four strict-TLS certificate-chain failures (CERTIFICATE_VERIFY_FAILED, unable to get local issuer certificate).
- **DGTR:** ten selected catalogue-node timeouts; general pages responded.
- **Legacy Income Tax headless API:** manual cooldown through 8 Nov 02:36:15 UTC after eleven HTTP 403 responses.
- **India Code:** homepage responded but returned zero parseable links in the last runner sweep.
- **CESTAT:** CAPTCHA-gated; no bypass attempted.
- **eGazette:** last runner listing success was 6 Nov 17:24:55 UTC; current web retrieval timed out. No fresh runner probe in this pass.
- **Tax Information Portal:** runner access remains unconfirmed after prior TLS/502 problems.

Current web-side pages opened: Income Tax Latest News, CBIC-GST homepage, GST Council press-release page and Supreme Court Latest Orders. ITAT homepage/search listing was visible; its What's New direct page timed out; the official Denso PDF text preview was accessible. Web-side access is not treated as runner reachability.

No TLS verification was disabled, no CAPTCHA was bypassed, and no reproduction restrictions were overridden.

## 7. Historical coverage priorities

The latest full legacy audit (7 Nov 04:08:28 UTC) identified 267 PDFs without modern per-file verification metadata:
- 187 exact SHA matches with current official archive PDFs;
- 80 distinct hashes still requiring source, rights, identity and LFS review.

Highest-value subject/year gaps remain:
1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, particularly unresolved 2009–2013 components.
4. CGST, IGST, UTGST and Compensation Acts and post-2017 amendments.
5. CBIC GST/customs/central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC, HC, ITAT, CESTAT and GSTAT judgments/orders.

Historical subject/year coverage remains incomplete. COVERAGE.md and backfill-plan.md were not changed because no subject/year catalogue was reconciled in this pass.

## 8. Workflow and automation

The live workflow YAML still declares a schedule of 21 * * * * UTC, plus workflow_dispatch and push triggers. The workflow-enabled-state API flag remains unverified.

The separate NeuroTrom automation was directly checked and remains enabled, hourly, with no end date. Its current execution was recorded as in progress. No pause or cancellation was made.

## 9. Repository changes

- Queue updated with one official ITAT historical candidate; no manifest change.
- Source registry updated with the current official-source observations, runner-vs-web distinction, queue/manifest snapshot, historical candidate and automation status.
- No PDF binary or LFS media was written through the GitHub Contents API.

The private repository's full recursive tree was not retrievable through the connected GitHub read action. Relevant files and blob SHAs were fetched by path; no recursive tree SHA is claimed.

**Queue after update:** 7e727f2bc074cd9a085f4aa55b93b02238343f6e  
**Manifest:** 862ab0af11cab03d89e43ca2bd98be5709b2101c  
**Source registry after update:** 7588e880ce65dfbae94e23c54b833c2aca9c05ad
