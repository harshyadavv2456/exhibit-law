# Live-first official-source sweep and Actions #654 runtime validation

**Checkpoint:** 3 November 2026, 09:35 IST (04:05 UTC)  
**Discovery window:** 03:22:51–04:05:00 UTC  
**Repository at start:** `f08aa65d0267cc6cd423736a6874ecc71f01deda`  
**Tree:** `af41315fe989b8e753e29173a9a9d93dcfca8334`

## 1. Publication discovery

No new official tax-law publication was verified in this discovery window.

| Delta | Result |
|---|---:|
| New primary-verified tax-law instruments | 0 |
| New official guidance candidates | 0 |
| New historical candidates | 0 |
| Existing candidates enriched | 0 |
| New verified PDF binaries | 0 |
| Actual new LFS bytes | 0 |

Official-source checks:

- **Income Tax:** The official e-Filing news page references Notification No. 22/2026 dated 20 March 2026 and the phased rollout of forms under the Income-tax Act, 2025 from 1 April 2026. This is not a new 3-Nov publication. The live manifest already contains Notification 22/2026 (9,530,203 bytes; SHA-256 `35d24654acbbb489dcfaf24d66632c5f2c9bea7a1698972dccd7c40ed0ccf5d6`) and the notified Income-tax Rules, 2026 (10,111,559 bytes; SHA-256 `f565e0f5ff3bf8f717daeb507f5e8569e720abc3309e6719f6f085889c9b802f`). Neither was requeued.
- **CBIC:** The official CBIC-GST homepage's “What's New” panel shows Notification No. 03/2026-HSNS CESS and older advisories; no new 3-Nov tax instrument was identified. The Tax Information Portal's latest previously verified dated batch remains 28 October and is already queued.
- **GST Council:** The official press-release catalogue still lists the 57th-meeting recommendations dated 8 October 2026. These recommendations are nonbinding until implemented through an operative notification, rule or order.
- **eGazette:** Targeted official-domain searches for 3 November Ministry of Finance/Department of Revenue tax publications returned no matching new instrument. This is not a claim of exhaustive Gazette enumeration: runner binary retries remain under cooldown and known TLS certificate-verification failures persist.
- **ITAT:** The official Special Bench Orders listing confirms four existing queued cases: M D Sons (13 July 2026), Kanwaldeep Kaur Sahney (2 June 2026), Malwa Gramin Bank connected appeals (5 May 2026), and Shreyas Naynish Modi (23 January 2026). The direct page returned HTTP 502 in this pass; no case-specific order PDF URL was resolved.
- **Supreme Court / High Courts / ITAT / CESTAT / GSTAT:** No new substantive tax judgment body was verified. Cause lists and pronouncement schedules were not treated as judgments.
- **India Code / MEA:** No new tax Act, amendment, treaty or protocol was identified.

Official references:
- Income Tax Notification 22/2026 and phased forms rollout: https://www.incometax.gov.in/iec/foportal/latest-news/11637
- Notification 22/2026 PDF: https://www.incometaxindia.gov.in/documents/20117/13428530/notification-22-2026%2B1.pdf/4fb75298-2d6d-e61d-bf57-1a7195245db3?t=1773992643469
- CBIC-GST homepage: https://cbic-gst.gov.in/
- GST Council press releases: https://gstcouncil.gov.in/press-release
- ITAT Special Bench Orders: https://itat.gov.in/judicial/sborders

## 2. Actions #654 — corrected workflow runtime result

[GitHub Actions run #654](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41571362229)

- Event: push, not schedule.
- Conclusion: success.
- Run interval: 03:17:57–03:22:55 UTC.
- Download attempts: **0**.
- Download failures: **0**.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- Permission skips: **256**.
- eGazette per-item retry-cooldown skips: **9**.
- DGTR official catalogue timeouts: **3**.
- Existing priority PDFs verified: **30**.
- Existing LFS payload bytes materialized and verified: **34,807,855**.
- Priority media failures: **0**.

The 34,807,855 bytes are existing archived media, not new uploads.

The corrected YAML parsed and the workflow completed through its commit step. The step printed “No new PDF bytes or manifest changes to commit.” Because no files were staged, neither of the two commit-message branches was exercised. The runtime validation therefore confirms the corrected workflow runs successfully, but not the branch-specific messages under actual media/metadata changes.

The earlier malformed first patch was restored from the previous valid workflow blob. No PDF media, queue records or manifest records were lost.

## 3. Protected notification checks

The live manifest and Git LFS pointers were re-read.

| Document | Bytes | SHA-256 | Pointer |
|---|---:|---|---|
| CBDT Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | OID and size match |
| DGIT(Systems) Notification 3/2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | OID and size match |

Actions #654's priority LFS audit reverified both actual payloads and first-page identity. Neither was requeued.

## 4. Live queue and manifest

### Queue

- 326 candidates; 326 unique IDs; zero duplicate IDs.
- 213 candidates have PDF URLs; 113 do not.
- Queue last updated: 02:37:45 UTC.
- Queue blob SHA: `7550990f6afd7d0edb0e9afcdc10c76a886f108a`.
- Queue size: 1,052,528 bytes.

Permission metadata:
- 111 permission-required.
- 121 terms-review-pending.
- 85 unspecified.
- 1 pending scope/terms review.
- 1 official source unresolved.
- 1 pending primary-source/terms review.
- 3 pending source-reuse review.
- 2 commercial-reproduction permission pending.
- 1 permission-granted candidate, but it is an HTML-only FADS 2026 FAQ/manual entry with no PDF attachment.

Thus the sole permission-granted record does not provide an eligible PDF. The 256 permission skips in #654 did not represent 256 failed downloads.

### Manifest

| Metric | Live value |
|---|---:|
| Records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| PDF records | 2,693 |
| Downloaded PDFs | 2,692 |
| Declared PDF-path bytes | 1,809,708,566 |
| Downloaded PDF-path bytes | 1,808,886,698 |
| Total declared bytes | **1,814,974,366** |

- Manifest blob SHA: `30d325f397cf4da678cdd5f73e595b18d08cff41`.
- Manifest last updated: 01:20:42 UTC.
- Its stored run summary predates Actions #651 and #654; the newer Actions metrics are reported from their logs, not invented into the manifest.
- Gazette 277401 (Titanium Dioxide) remains pending first-page identity verification; its 821,868 declared bytes are not counted as a verified archived PDF.

## 5. Full recursive tree crosswalk

- Main tree entries: 4,069.
- PDF paths: 2,713.
- Tree truncated: false.
- Manifest PDF paths: 2,693.
- Missing manifest PDF paths: 0.
- Additional sample/fixture PDFs: 20.

The full LFS hash audit remains incomplete. The last recorded audit checked 80 object hashes; recent snapshots differ by one on tracked-object count (2,488 vs 2,489). No exact fresh total is asserted.

## 6. Source blockers

| Host | Exact observation |
|---|---|
| eGazette | 9 per-item retry-cooldown skips in #654; known strict-TLS certificate-verification failures. No bypass. |
| Income Tax legacy API | Active cooldown through 20:15:24 UTC after 11 prior HTTP 403 failures. #654 reported the host active and did not perform a new document sweep. |
| DGTR | Three official catalogue-page timeouts in #654. |
| GSTAT | Four strict-TLS issuer/handshake failures in the latest recorded runner discovery #651; not freshly probed in #654. |
| CBIC Tax Information Portal | Prior direct runner retrieval timeout; no fresh probe in #654. |
| CESTAT | CAPTCHA-gated case-law search; no bypass. |
| ITAT | Official Special Bench listing search result is accessible, but direct page retrieval returned HTTP 502; case-specific PDF URLs remain unresolved. |
| JNCH | Public Notices 136/2026 and 137/2026 remain under rights review due the site's all-rights-reserved notice. |
| Bombay High Court | Official signed Aegon interim-order copy remains unresolved. |

## 7. Historical coverage

Historical coverage remains incomplete. Highest-value gaps:

1. Original/as-enacted Income-tax Act 1961 and full amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Finance Acts, Bills and explanatory memoranda by year.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols, including Indian-notified treaty texts.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

The last recorded audit lists 278 archived-but-unindexed documents. Subject/year catalogues are not reconciled; no coverage family is declared complete.

## 8. Scheduling

- Separate NeuroTrom Tax-Law Hourly Updates automation: enabled, hourly, no end date.
- Repository workflow cron: `21 * * * *` UTC.
- Latest scheduled Actions event in the current 20-run list: #651 at 02:55:57 UTC.
- #654 was a push event, not scheduled.
- The 03:21 UTC scheduled slot was not present in the current run list.
- Repository workflow enabled-state API flag remains unverified; absence of a scheduled event is not proof that the workflow is disabled.

## 9. Repository changes in this checkpoint

- Queue: unchanged.
- Manifest: unchanged.
- Workflow: unchanged.
- Source registry: updated with this run, Actions #654 runtime result, current tree/blob snapshot and blockers.
- LATEST.md: updated.
- COVERAGE.md and backfill-plan.md: unchanged because no new subject/year catalogue gap was reconciled.
- New report: this file.

No PDF binary or LFS object was added. No empty commit was created.
