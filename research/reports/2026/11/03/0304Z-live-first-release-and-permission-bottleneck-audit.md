# NeuroTrom AI Tax-Law Collector — live-first release sweep and permission-bottleneck audit

**Checked:** 2026-11-03T03:04:31Z (2026-11-03 08:34:31 IST)  
**Discovery window:** 2026-11-03 02:05:00Z–03:04:31Z  
**Repository:** https://github.com/harshyadavv2456/NeuroTrom-legal  
**Main SHA at run start:** 9aebc3b3fb59d39d16cf47891c4438ddc8850dd9  
**Tree SHA at run start:** b6d7f8462b4276ff39f2da509acb47063cd2724a

## Executive result

- New primary-verified tax-law publications: **0**.
- New queue candidates: **0**; existing queue candidates enriched: **0**.
- New verified PDF binaries: **0**.
- Actual new Git LFS bytes: **0**.
- Actions #651 completed successfully, but attempted **0** downloads.
- Thirty existing priority PDFs totalling **34,807,855 bytes** were reverified. These are previously archived bytes, not new uploads.
- Queue and manifest were not changed in this pass.
- One meaningful pipeline fix was made: workflow commit messages now distinguish PDF media changes from queue/metadata-only changes.

## 1. Official-source discovery

### Income Tax / CBDT

The official e-Filing latest-news page still showed the 27-Oct-2026 item concerning Rule 281A and Form 173A. That item is already represented by the existing Gazette 277288 archive record; it was not requeued. No independently dated 3-Nov CBDT publication was verified.

The runner's legacy www.incometaxindia.gov.in headless API remains under cooldown until **2026-11-03T20:15:24Z**, following 11 prior HTTP 403 responses. One empty-response diagnostic was logged; the subsequent portal sweep was skipped under the active cooldown. No cooldown was bypassed.

### CBIC / GST

The latest visible dated CBIC Tax Information Portal batch remains 28-Oct-2026, including Notification 10/2026-Central Tax (Rate), already in the queue. The Tax Information Portal was not freshly probed by runner #651; prior direct retrieval timed out.

The CBIC-GST root/sitemap and courier news pages were reachable in the runner sweep. No new dated central GST instrument or Customs advisory was added.

The GST Council site continues to expose the 57th-meeting recommendations and FAQs dated 8-Oct-2026. These remain recommendations/guidance, not operative law unless implemented through separate notifications, rules or orders.

### eGazette

The scheduled discovery/index refresh completed and reported:
- New candidates: 0.
- Already queued: 3.
- Skipped as complete in the manifest: 0.
- Per-item retry cooldown skips: 9 for egazette.gov.in.

No new tax instrument was verified. No TLS verification was disabled. Direct binary retries remained subject to cooldown.

### DGTR / Customs House sources

The official DGTR homepage and 2-Nov PUC/PCN communication remain visible. The communication for File 6/66/2026-DGTR / SETU Case AD/OI/067/2026 is already queued. It is procedural trade-remedy material, not a duty-imposition notification. Three DGTR catalogue pages timed out in the runner.

The official JNCH Public Notice catalogue currently lists:
- PN 137/2026 — 29-Oct-2026, India–New Zealand FTA implementation in the Customs EDI System for exports.
- PN 136/2026 — 27-Oct-2026, Bombay High Court interim stay in the Aegon Shipping matter.

Both are already queued. No newer 3-Nov JNCH public notice surfaced. PN136/PN137 remain subject to the source's reproduction restrictions; no binary was downloaded in this pass.

### Courts and tribunals

- **Supreme Court:** the official Latest Orders page returned “No records found” during this browser check. The scheduled Supreme Court discovery step completed; no new substantive tax judgment/order body or PDF was verified. An empty listing is not treated as proof that no judicial activity exists.
- **Delhi High Court:** 3-Nov pronouncement schedules are listing documents, not judgment bodies; no tax matter was identified.
- **Bombay High Court:** the Aegon interim order remains a source-resolution lead. The official signed court copy is unresolved; the JNCH notice is not a substitute for the Court order.
- **ITAT:** no new substantive order body was verified. Direct notice-board retrieval timed out in this browser pass; cause/pronouncement lists are not treated as judgments.
- **CESTAT:** final-order search remains CAPTCHA-gated; no bypass was attempted.
- **GSTAT:** no new primary judgment/order verified. Four official catalogue paths failed in runner #651 with strict-TLS certificate verification errors.

### India Code / treaties

No new tax Act or amendment was identified on India Code. Existing Income-tax Act 1961 original and consolidated candidates remain distinct and under terms review. No newly dated DTAA/TIEA/protocol or Indian-notified treaty text was verified; no fresh runner-side MEA probe was recorded.

## 2. Scheduled GitHub Actions run #651

[Actions run #651](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41569115085)  
Event: schedule  
Created: 2026-11-03 02:55:57Z  
Completed: 2026-11-03 02:59:07Z  
Job ID: 125697620074  
Conclusion: success

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 256 |
| eGazette per-item cooldown skips | 9 |
| Existing priority PDFs verified | 30 |
| Existing LFS payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |

The priority check included:
- Notification 121/2026 — 421,278 bytes; LFS pointer/manifest and actual payload/first-page verification passed.
- DGIT(Systems) Notification 3 of 2026 — 929,515 bytes; LFS pointer/manifest and actual payload/first-page verification passed.

Neither document was requeued. The 34,807,855 bytes are existing media checked again, not new LFS uploads.

The runner's portal discovery checked 40 pages and found zero new candidates. Seven index failures were recorded:
- Four GSTAT failures: SSL: CERTIFICATE_VERIFY_FAILED — unable to get local issuer certificate.
- Three DGTR request timeouts.

No TLS bypass was used. The Income Tax headless API was skipped under its existing cooldown. The current manifest last_run_summary remains dated 01:20:42Z; current #651 metrics above come from the Actions logs and are not inferred from that stale manifest summary.

## 3. Live main, tree, queue and manifest

The live main tree was fetched at run start.

- Main SHA: 9aebc3b3fb59d39d16cf47891c4438ddc8850dd9
- Tree SHA: b6d7f8462b4276ff39f2da509acb47063cd2724a
- Tree entries: 4068
- PDF paths: 2713
- Tree truncated: false
- Manifest PDF paths missing from tree: 0
- Additional sample/fixture PDF paths: 20

### Queue

| Metric | Value |
|---|---:|
| Candidates | 326 |
| Unique IDs | 326 |
| Duplicate IDs | 0 |
| With PDF URL | 213 |
| Without PDF URL | 113 |
| Queue updated | 2026-11-03T02:37:45Z |
| Queue blob SHA | 7550990f6afd7d0edb0e9afcdc10c76a886f108a |
| Queue blob size | 1052528 bytes |

### Manifest

| Metric | Value |
|---|---:|
| Records | 2704 |
| Downloaded records | 2703 |
| Pending records | 1 |
| PDF records | 2693 |
| Downloaded PDFs | 2692 |
| Total manifest-declared bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Manifest updated | 2026-11-03T01:20:42Z |
| Manifest blob SHA | 30d325f397cf4da678cdd5f73e595b18d08cff41 |

Declared PDF-path bytes: 1,809,708,566. Downloaded PDF-path bytes: 1,808,886,698.

The one pending manifest PDF remains Gazette 277401 (Titanium Dioxide), 821,868 bytes, awaiting first-page identity verification. Its manifest record is not treated as a verified archived PDF.

The manifest was not modified because there was no new verified media or integrity correction. Its 01:20:42Z run summary is older than Actions #651; the current run's metrics are recorded in this report and source registry instead.

## 4. Permission and reproduction-rights bottleneck

The queue has 326 candidates, of which 213 have PDF URLs and 113 do not. Actions #651 skipped 256 candidates on permission/rights checks and attempted zero downloads.

Current queue permission-status counts:
- permission_required: 111.
- terms_review_pending: 121.
- Explicit permission status missing: 85.
- Other pending/review states: 9.

The permission_granted field is true for only 1 candidate, false for 235 and unspecified for 90. These fields are not a legal conclusion; they show why the conservative workflow has no eligible downloadable backlog.

### Statutory review lead — not an automatic permission grant

The official Copyright Office's text of the Copyright Act, 1957, section 52(1)(q) records:
- clause (i): reproduction/publication of matter published in an Official Gazette, except an Act of a Legislature;
- clause (ii): an Act of a Legislature may be reproduced/published under this clause only together with commentary or other original matter;
- clause (iv): a court/tribunal/judicial-authority judgment or order may be reproduced/published unless that authority prohibits it.

Official source: https://copyright.gov.in/Copyright_Act_1957/chapter_xi.html

This is a document-specific legal-review lead, not a blanket licence and not legal advice. It does not automatically clear an entire PDF layout, third-party content, source-host terms, court restrictions or non-Gazette guidance.

Additional host-specific policies located:
- DLA-CBIC Copyright Policy: https://www.dlacbic.gov.in/copyright-policy — requires prior written permission for distribution/reuse of DLA website materials. This is not treated as a blanket policy for every CBIC portal.
- Department of Commerce Copyright Policy: https://commerce.gov.in/wp-content/uploads/2022/01/Copyright.pdf — states that Department website contents may not be reproduced without due permission; applicability to individual DGTR subdomain documents must be checked.
- JNCH catalogue: https://jawaharcustoms.gov.in/information.aspx?PageID=3899 — displays an all-rights-reserved footer.

No collection_permission or permission_granted flags were changed. A legal reviewer must assess exact document class, official Gazette publication, host terms, third-party content and any prohibition before the collector changes eligibility.

## 5. Workflow reporting accuracy fix

Commit 9aebc3b3fb59d39d16cf47891c4438ddc8850dd9 (Actions #650) changed only research/download-queue.json: its updated timestamp, portal discovery summary and queue-size metadata. It changed no PDF path, no manifest and uploaded zero LFS bytes. Its commit message nevertheless said “Archive official PDFs selected by NeuroTrom research”.

The workflow now chooses:
- Archive verified official PDF media only when the staged diff contains a PDF under documents/official;
- Update official-source queue and verified archive metadata for queue/metadata-only commits.

The same distinction is applied to conflict-recovery commits. This edit has been read back from the committed workflow; it has not yet been exercised by a subsequent Actions run.

## 6. Historical coverage

No new historical candidate or PDF was added in this pass. The backfill plan was read and left unchanged because no historical catalogue gap was newly reconciled.

Highest-value remaining gaps:
1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Finance Acts, Bills and memoranda by year.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders.

The last recorded full LFS audit checked 80 objects. Recent snapshots disagree by one on the tracked-object total (2,488 vs 2,489); no fresh full enumeration was performed, so no exact current total is asserted. Subject/year catalogue reconciliation remains incomplete.

## 7. Scheduling and automation

The repository workflow cron remains 21 * * * * UTC. Scheduled run #651 is now directly observed, correcting the earlier statement that no later schedule event existed. However:
- #651 was created at 02:55:57Z, 34m57s after the 02:21Z cron slot.
- The previous observed scheduled event #645 was at 20:49:16Z on 2-Nov.
- The gap between those scheduled events was 6h06m41s.
- The repository workflow's enabled-state API flag remains unverified.

The separate NeuroTrom Tax-Law Hourly Updates automation was directly inspected and remains enabled, hourly and without an end date. Its current execution was in progress when checked. It was not paused or cancelled.

## 8. Repository changes in this pass

Updated:
- research/source-registry.json
- research/LATEST.md
- research/COVERAGE.md
- .github/workflows/ingest-official-pdfs.yml
- This report

Not changed:
- research/download-queue.json — no new candidate.
- research/download-manifest.json — no new verified media.
- research/backfill-plan.md — no new historical coverage evidence.

Main SHA at run start: 9aebc3b3fb59d39d16cf47891c4438ddc8850dd9. The final commit SHA is reported in the run response after read-back verification.


## 9. Immediate correction to the workflow patch

The first commit in this execution introduced malformed workflow YAML in the commit-message replacement. Immediate read-back caught the defect before any Actions run executed against that intermediate file. I restored the workflow from its last valid parent blob (c9feda9f9987cef0f1072a9a1d782ad9b58a0c0a) and reapplied both commit-message branches using literal-safe replacement.

Static read-back after correction confirms:
- Exactly two complete conditionals checking staged PDF paths under documents/official.
- Two “Archive verified official PDF media” branches.
- Two “Update official-source queue and verified archive metadata” branches.
- Zero occurrences of the old generic archive commit message.
- No workflow runtime test has yet run against the corrected file; the next scheduled Actions run must validate it.

The intermediate malformed workflow blob was 235c6dd0407e3406061cc6731d539fd624030087; the corrected workflow blob is 0c400d996df048d62d7c8cb5200aa81396febc14. No PDF binaries, queue records, manifest records, or LFS objects were changed by this correction.


## 10. Workflow indentation follow-up

A final static review normalized indentation in both conditional commit-message branches. The primary branch is aligned at 10/12 spaces; the nested conflict-recovery branch is aligned at 14/16 spaces. Static assertions show exactly two complete PDF-path conditionals, two media-specific commit messages, two metadata-only commit messages and no old generic archive message. The next Actions run remains the runtime validation step.
