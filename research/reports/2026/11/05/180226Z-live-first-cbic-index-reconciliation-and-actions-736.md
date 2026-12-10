# Live-first CBIC index reconciliation and Actions audit — 5 November 2026

**Checkpoint:** 2026-11-05 18:02:26 UTC / 23:32 IST  
**Main at initial read:** `4e713029c441d87c3317991380cc02fd6f138f26`  
**Tree at initial read:** `a04b9feec945151db33993549d593feade659c08`

## Executive result

- New primary-verified statutory instruments since the previous successful official-release check (17:48:49 UTC): **0**.
- New substantive tax judgment bodies: **0**.
- New queue IDs: **0**.
- Four existing CBIC candidates were enriched with exact publication-date and title metadata from the official CBIC Tax Information Portal index.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- The manifest was not changed. No media was fabricated, no TLS checks were disabled, and no cooldown or CAPTCHA was bypassed.

## Official release discovery

### Income Tax

The official Income Tax e-Filing Latest News page still shows 3 November 2026 as its latest dated update. Notification 139/2026 (G.S.R. 961(E), 30 October 2026) remains already downloaded. No newer CBDT instrument was primary-verified.

### CBIC — four existing candidates enriched

The official Tax Information Portal at https://taxinformation.cbic.gov.in/ lists the following four notifications dated **28 October 2026**:

| Instrument | Official index description | Queue treatment |
|---|---|---|
| 09/2026-Central Tax (Rate) | Amendment to Notification 17/2017-Central Tax (Rate), linked to the 57th GST Council recommendations | Publication date and official index identity recorded; PDF/effective date pending |
| 10/2026-Central Tax (Rate) | Section 148 special procedure for the Toll-Operate-Transfer model | Publication date and official index identity recorded; PDF/effective date pending |
| 10/2026-Integrated Tax (Rate) | Corresponding section 148 special procedure | Publication date and official index identity recorded; PDF/effective date pending |
| 10/2026-Union Territory Tax (Rate) | Corresponding section 148 special procedure | Publication date and official index identity recorded; PDF/effective date pending |

Existing official PDF endpoint candidates remain:
- https://taxinformation.cbic.gov.in/view-pdf/1010786/ENG/Notifications
- https://taxinformation.cbic.gov.in/view-pdf/1010787/ENG/Notifications
- https://taxinformation.cbic.gov.in/view-pdf/1010792/ENG/Notifications
- https://taxinformation.cbic.gov.in/view-pdf/1010797/ENG/Notifications

The official index establishes the instrument identifiers and publication date only. Direct page/PDF retrieval timed out. No PDF binary, final response body, first-page identity, byte count, SHA-256 or effective date was verified. Secondary sources report 1 November 2026 for the section 148 procedure; that date was deliberately not promoted.

The queue records retain `collection_permission: terms_review_pending`. The CBIC portal footer says “All Rights Reserved”; the Department of Revenue policy and CBIC-GST terms do not provide a verified general reproduction licence. Direct linking is not treated as permission to reproduce. No download attempt was authorized.

The queue update commit is `4571daf42d9bbe4e992b1b0140fb3234fe4f0c6a`; new queue blob SHA is `7a3280a83a284756a0d8eb3a977d417c49853774`. No document IDs were added or removed.

### eGazette

The official eGazette index search results show 4 November entries already represented in the queue:
- Gazette 277657 — Ministry of Finance corrigendum with an APERC subject excerpt. The queue correctly retains it as a secondary discovery lead; the exact CBDT instrument identity is not verified from the PDF.
- Gazette 277668 — Ministry of Finance TDS-exemption subject excerpt; exact instrument identity remains pending.
- Weekly issues 277635 and 277634 — multiple ministries and subjects; issue-level scope review only.

Direct eGazette page/PDF retrieval timed out. The runner cooldown remains in force until 6 November 2026, 07:05:12 UTC. No index title was promoted into a verified legal classification.

### GST Council, courts and tribunals

- GST Council: the 57th-meeting recommendations dated 8 October remain the latest identified press release. They are nonbinding until implemented through operative instruments.
- Supreme Court: the Latest Orders page was rechecked. No new in-scope tax/customs/GST order body was identified after the previous 17:48:49 UTC check. Existing order-list candidates remain metadata-only and queued.
- ITAT: 5 November cause/pronouncement lists are procedural listings, not individual judgments.
- Gujarat High Court: current 4–5 November announcements are administrative sitting/non-availability notices; no new substantive tax judgment was identified.
- GSTAT: no new substantive judgment was verified; the 3 November BharatKosh circular attachment remains unresolved.
- DGTR: 5 November procedural notices are already queued. The official website policy requires prior permission for reproduction; no media attempt was made.

## Live repository state

### Manifest (unchanged)

| Metric | Value |
|---|---:|
| Records | 2,705 |
| Downloaded | 2,704 |
| Pending identity verification | 1 |
| Declared bytes | 1,815,294,397 |
| Downloaded-record declared bytes | 1,814,472,529 |
| Pending-record declared bytes | 821,868 |

The sole pending manifest record is Titanium Dioxide Gazette 277401, awaiting first-page identity verification. Its declared size is not counted as verified downloaded media.

Manifest blob SHA: `5775ac24a389cff5a9d2777d4b931af684e6b797`.

### Queue (after metadata reconciliation)

| Metric | Value |
|---|---:|
| Candidates | 413 |
| Unique IDs | 413 |
| Duplicate IDs | 0 |
| With PDF URLs | 266 |
| Metadata-only | 147 |
| UTF-8 serialized bytes | 1,565,573 |
| Unicode code points | 1,564,095 |

Queue blob SHA: `7a3280a83a284756a0d8eb3a977d417c49853774`.

The top-level and latest nested integrity counters were recalculated after the four metadata updates. The manifest summary was left unchanged because it is a genuine time-bounded 17:43:14 UTC ingestion summary, not a current-run result.

### Tree and PDF path crosswalk

Fresh recursive main-tree read after the queue update:
- Main: `4571daf42d9bbe4e992b1b0140fb3234fe4f0c6a`
- Tree: `fcce5f04325df772238e190b5831f573c582b689`
- 4,146 entries; 2,714 PDF paths; 2,427 under `documents/official/`.
- 2,694 manifest PDF records; zero manifest PDF paths missing from the tree.
- Zero unindexed PDF paths under `documents/official/`.
- 20 unmanifested PDF paths remain under `samples/`.

The tree contains 2,447 pointer-sized PDF blobs and 267 raw Git PDF blobs (258,143,183 Git-blob bytes). These are path/blob-size classifications, not a verified LFS payload count. Full LFS payload/hash reconciliation remains incomplete.

## Actions and actual media

Latest inspected push-triggered workflow run:
- Actions #736: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42078437321
- Conclusion: success.
- Attempts: 0.
- Failures: 0.
- New verified PDFs: 0.
- Actual new LFS bytes: 0.
- Permission skips: 324.
- Source cooldown skips: 8.
- Per-item retry cooldown skips: 1.
- Priority LFS audit: **31 existing PDFs** verified at first-page issue/document identity; **0 media/first-page failures**; 2 constituent-instrument mappings remain pending; 1 explicit recheck remains pending and is not counted as verified. This is re-verification of existing media, not new ingestion.

The latest independently inspected scheduled run remains Actions #720: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42016142537 (success, zero new media). The workflow YAML retains cron `21 * * * *` UTC, but no later scheduled event was present in the latest schedule-event listing and the workflow enabled-state API flag is not directly verified. The separate hourly automation is confirmed enabled with no end date; its current execution was in progress at the checkpoint.

Last runner discovery summary (17:53:24 UTC): 40 pages checked, zero new candidates, five index failures:
- Four GSTAT endpoints: strict-TLS certificate/issuer-chain failures.
- CBIC HSN/cess explorer: strict-TLS certificate failure.

Other blockers:
- eGazette cooldown until 6 November 07:05:12 UTC.
- Legacy Income Tax headless API cooldown until 6 November 01:38:15 UTC.
- CESTAT case-law search is CAPTCHA-gated.
- CBIC direct PDF retrieval timed out/returned gateway errors.
No TLS verification was disabled and no CAPTCHA was bypassed.

The last actual media addition remains Notification 139/2026 in Actions #719: 320,031 PDF bytes uploaded to LFS, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`. No new LFS object was added in this checkpoint.

## Historical backfill and source-resolution notes

Highest-value unresolved coverage:
1. Original Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda; six 2009–2013 components remain rights-held.
4. Original CGST, IGST, UTGST and Compensation Acts and post-2017 amendments.
5. CBIC notifications, circulars, customs and central-excise instruments.
6. DTAA/TIEA/MoU treaty texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. Full LFS payload/hash/path reconciliation.

A non-queued customs backfill lead was reviewed: New Zealand Customs' 42-page India–New Zealand FTA Rules of Origin Implementation Guide. The official NZ Customs copyright page states CC BY 4.0, but this foreign government host is not yet in the collector's explicit allowlist and the guide is nonbinding partner-country guidance rather than an Indian legal instrument. It was not added to the queue or archive. The guide's signing-date statement also differs from the MFAT timeline; it should not be treated as authoritative treaty text. The full MFAT treaty-text site has separate automated-access restrictions.

No subject/year catalogue is declared complete.

## Repository changes

- Updated only `research/download-queue.json` to enrich four existing CBIC candidates with official index publication-date/title metadata and exact audit counters.
- `research/download-manifest.json` unchanged.
- PDF media and LFS objects unchanged.
- Workflow YAML unchanged.
- `research/backfill-plan.md` reviewed; no new historical candidate justified a plan change.
- No claim of complete coverage or successful new media ingestion is made.
