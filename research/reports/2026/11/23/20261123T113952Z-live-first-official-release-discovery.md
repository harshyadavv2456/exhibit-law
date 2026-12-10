# NeuroTrom — live-first official tax-law discovery report

**Checked:** 23 November 2026, 17:09 IST / 2026-11-23T11:39:52Z  
**Discovery window:** 23 November 2026 10:21:05 UTC to 11:39:52 UTC.  
**Priority:** current official releases first; historical catalogue work remains secondary.

## Executive delta

- **New publications dated inside this window and verified from an official primary source:** 0.
- **New official PDF binaries verified:** 0.
- **Actual LFS payload bytes added:** 0.
- **New pending official-source resolution lead added to the queue:** 1 — CBIC Circular 48/2026-Customs. Its official Tax Information Portal URL was located, but the official endpoint timed out; primary identity remains unverified.
- **Existing candidates enriched:** 3 — CBDT Notifications 143/2026 and 144/2026 now have verified publication/effective-date metadata from official Income Tax Department PDF text; Gazette 278085 / claimed Notification 95/2026-Customs (N.T.) now has its exact official PDF URL recorded as a candidate, but the official endpoint timed out and instrument identity/media remain pending.
- No third-party PDF/media was used or archived. Secondary indexing was used only to locate official source URLs and remains separately labelled.

## Official current-release checks

### Income Tax

The official Income Tax Department PDFs for Notifications 142, 143 and 144 of 2026 were opened and their text identity checked.

- **142/2026 — S.O. 6239(E):** dated 16-Nov-2026; Joint Plant Committee specified-income exemption under section 10(46) of the 1961 Act, preserved for legacy proceedings under section 536 of the 2025 Act. The notification states retrospective application for FY 2022-23 through FY 2025-26. Official PDF: https://www.incometaxindia.gov.in/documents/d/guest/notification-no-142-2026-pdf
- **143/2026 — S.O. 6240(E):** dated 16-Nov-2026; Joint Plant Committee specified-income notification under Schedule III, Table 36, read with section 11 of the 2025 Act; applicable to Tax Year 2026-27. Official PDF: https://www.incometaxindia.gov.in/documents/d/guest/notification-no-143-2026-pdf
- **144/2026 — S.O. 6241(E):** dated 16-Nov-2026; Tata Memorial Centre scientific-research approval under sections 45(3)(a)(i) and 45(4)(b), read with Rules 32 and 34 of the 2026 Rules; effective for Tax Years 2026-27 through 2030-31. Official PDF: https://www.incometaxindia.gov.in/documents/d/guest/notification-no-144-2026-pdf

The official e-Filing Latest News page still shows 6-Nov-2026 / Notification 141/2026 as its latest dated statutory item, followed by 3-Nov-2026 / Notification 139/2026. No later dated CBDT item was found on that listing. The three department PDFs were text-parsed by the web reader, **not downloaded as raw PDF binaries**; their raw %PDF- signature, byte count, SHA-256 and LFS payload remain unverified.

### CBIC / Customs

- **Notification 95/2026-Customs (N.T.), S.O. 6328(E), Gazette ID CG-DL-E-20112026-278085:** an existing scope-review candidate. The exact official PDF URL was identified from the Gazette record's original-source link: https://egazette.gov.in/WriteReadData/2026/278085.pdf. Direct official retrieval timed out. The queue now stores it only as a candidate URL; no first-page identity, raw binary, size or hash is claimed. Legal classification remains pending.
- **Circular 48/2026-Customs, dated 20-Nov-2026:** a secondary discovery index linked to the official CBIC Tax Information Portal endpoint https://taxinformation.cbic.gov.in/view-pdf/1003360/ENG/Circulars. Direct official retrieval timed out. A pending source-resolution lead was added with primary-source verification false, no document identity assertion, no archive status and no media.
- **Notification 37/2026-Customs, S.O. 6337(E), Gazette 278098, and Notification 94/2026-Customs (N.T.), S.O. 6293(E), Gazette 278058, remain existing queued candidates.** No raw binary or new manifest record was created for either.

### GST Council, courts and tribunals

- The official GST Council archive still lists the 57th Meeting recommendations dated 08-Oct-2026 as its latest press-release entry. Recommendations remain nonbinding until implemented by operative instruments.
- ITAT's 23-Nov material surfaced as cause lists, not signed substantive orders.
- CESTAT's 23-Nov notice list includes adjournment/procedural material and Tour Orders 100/101; these are not substantive tax judgments.
- No new signed Supreme Court, High Court, ITAT, CESTAT or GSTAT tax-judgment body was verified in this window. Cause lists, pronouncement schedules and adjournment notices were not promoted as judgments.

## Queue and manifest — live state

| Measure | Value |
|---|---:|
| Queue records / unique IDs | 1038 / 1038 |
| Queue direct PDF URLs | 380 |
| Queue candidate PDF URLs | 105 |
| Candidate-only PDF URLs | 100 |
| Queue records without any PDF URL | 558 |
| Manifest records | 2716 |
| Unique manifest IDs | 2714 |
| Duplicate manifest IDs | 2 |
| Downloaded / pending | 2715 / 1 |
| Manifest-declared total bytes | 1,820,669,294 |
| Downloaded-status declared bytes | 1,819,847,426 |
| Pending-status declared bytes | 821,868 |

### PDF tree and LFS crosswalk

- Current tree: 4479 entries; 2726 PDF paths.
- 2459 small PDF pointer-like blobs (322,272 Git-stored pointer-text bytes); 267 ordinary Git PDFs (NaN Git-stored bytes).
- 2449 manifest records match pointer-like paths; those records declare 1,562,526,111 LFS payload bytes. 10 pointer-like paths are not matched to manifest records.
- Manifest-declared LFS payload bytes plus ordinary Git PDF bytes reconcile to the manifest-declared total. These are **manifest claims**, not a fresh payload rehash.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded. Their pointer OIDs and pointer-declared sizes match their manifest SHA-256/byte counts (421,278 and 929,515 bytes respectively). The underlying LFS payloads were not fetched or rehashed in this run.

## Actions, runner and automation

- Latest visible Actions run: [#1007](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45102727516), attempt 6, job 137666740815.
- Job conclusion: failure; **0 steps**; authorized job-log retrieval returned **404 BlobNotFound**. The failure occurred before the collector ran. Exact infrastructure cause is unavailable.
- Collector attempts and document-level failures: **not observed / not measurable** because no runner step executed. No GitHub Actions source-host probe occurred.
- Web-reader results are not runner results. Runner-tested, runner-working and runner-failed host lists are all empty for this run.
- The ChatGPT automation was directly observed enabled with an hourly recurrence and no end date. The repository workflow YAML still declares cron `21 * * * *` UTC and places official discovery before ingestion. Do not disable or pause either schedule because of the transient Actions failure.

## Source reachability (web research only)

**Official pages/PDF text that responded:** incometaxindia.gov.in Notifications 142–144; incometax.gov.in Latest News; gstcouncil.gov.in archive; itat.gov.in cause-list PDFs; cestat.gov.in notice list. The eGazette search-indexed PDF text for Gazette 278058 identifies Notification 94/2026, but no raw binary was fetched.

**Official endpoints that timed out:** eGazette PDF 278085 and CBIC Tax Information Portal PDF/view endpoint for the Circular 48 lead. These are web-reader observations, not runner-side TLS results. Prior Actions-side eGazette certificate-verification failure remains unresolved; TLS verification was not weakened.

## Historical backfill

No historical subject/year catalogue family was reconciled in this run and no historical PDF was archived. Highest-value gaps remain:

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Original Income-tax Rules, 1962 — S.O. 969(E), 26-Mar-1962 — and amendment/corrigendum chain. Official Notification 31/2016 confirms the original notification identifier/date but is not the original Rules text.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014 and the complete original Finance Act 2010.
4. Income-tax Act, 2025 and Rules, 2026 version/commencement/transition history.
5. CGST/IGST/UTGST/Compensation Acts, post-2017 CBIC instruments and state GST instruments.
6. DTAA/TIEA/MoU texts, protocols and effective-date/version history.
7. Signed substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Reconciliation of unmatched LFS pointer paths and duplicate manifest IDs.

Coverage remains incomplete; no subject/year catalogue is declared complete.

## Repository checkpoints

- Main before this run's queue update: `e6249022082d8278d64c409ca0de7f8452f4bbf0`; tree: `8530fb10ad95701c8a626ae32ada49314fe2e80f`.
- Main after queue update: `f6bfb85fddff1304af47ac1b428faad3983ce279`; tree: `f862533769b0e98ac893b4454d73d753f83594ec`.
- Queue blob after update: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`; manifest blob unchanged: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`.
- Queue update commit: https://github.com/harshyadavv2456/NeuroTrom-legal/commit/f6bfb85fddff1304af47ac1b428faad3983ce279
- Queue update persisted one new pending source-resolution lead and three candidate enrichments. No manifest or LFS media was changed.

**Conclusion:** discovery-first work continued and the queue metadata was successfully updated. No new publication was verified inside the monitoring window, no PDF media was added, Actions did not allocate a runner, and historical coverage remains incomplete.
