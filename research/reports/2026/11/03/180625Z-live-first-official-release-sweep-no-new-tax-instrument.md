# Live-first official-release sweep — 3 November 2026, 18:06:25 UTC

**Local checkpoint:** 2026-11-03 23:36:25 IST  
**Discovery window:** 2026-11-03T17:15:29Z–2026-11-03T18:06:25Z  
**Repository:** `harshyadavv2456/NeuroTrom-legal`, branch `main`

## Executive result

No new primary-verified Indian tax-law instrument, substantive tax judgment, or historical candidate was established in this discovery window. No new queue ID was added, no PDF binary was verified in this run, and no new LFS bytes were uploaded. The latest official items found are either already queued or are outside tax-law scope. One eGazette IFSCA row could not be classified from its full instrument text and was not promoted into the tax queue.

## Current-release discovery

### CBDT / Income Tax Department

The official Income Tax Department search-indexed Latest News result lists Notification No. 139/2026 on **3 November 2026**, dated **30 October 2026**. It identifies the Income-tax (Eighth Amendment) Rules, 2026, Rule 189A and Form 112A. This is the same existing queue candidate; no duplicate was created. The official page's direct open snapshot was stale and showed only the 27 October entry, so the newer search-index observation is recorded separately rather than treating the stale page rendering as a fresh full-page read.

- Candidate: `incometax-notification-no-139-2026-4b14f8d1`
- Status: queued, **not archived**
- Gazette/effective date: 30 October 2026 (as already recorded from the instrument)
- Last attempt: 2026-11-03T09:23:34Z
- Next eligible retry: **2026-11-04T09:23:34Z**
- Previously verified separate-sandbox binary: 320,031 bytes, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`; no LFS pointer or manifest record exists. Do not count it as archived.

Official source: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC / CBIC-GST

The official Tax Information Portal's latest visible dated batch remains **28 October 2026**, including Notification 10/2026-Central Tax (Rate) and related rate notifications. These existing candidates are already in the queue. The direct Tax Information Portal page timed out in web retrieval; the CBIC-GST homepage and sitemap were reachable in the latest Actions crawler, which found no new candidate.

Official sources:
- https://taxinformation.cbic.gov.in/
- https://cbic-gst.gov.in/

### eGazette / Department of Publication

The official search-indexed Recent Extraordinary Gazette results show 3 November rows including:
- Gazette 277630 — Ministry of Railways;
- Gazette 277629 — Food Safety and Standards Authority of India draft regulations;
- Gazette 277627 — Ministry of Petroleum and Natural Gas;
- Gazette 277626 — International Financial Services Centres Authority (IFSCA);
- Gazette 277624 — Ministry of Road Transport and Highways.

The exact body/title for Gazette 277626 was not available from the current eGazette page fetch. IFSCA's official website's latest-updates panel showed a 2 November conference item, a 30 October tender, 29 October public comments and 27 October circulars; no tax-specific IFSCA instrument was identified. Because the Gazette PDF/body could not be inspected and no tax connection was established, 277626 was **not** added as a tax-law candidate. This remains a scope uncertainty, not a verified tax instrument.

The 2 November weekly Gazette 277581 remains an existing scope-review candidate. Its official listing identifies a multi-ministry/multi-subject weekly issue; the exact PDF URL and constituent instruments remain unresolved. The queue correctly leaves `pdf_url` blank. Do not synthesize a `/WriteReadData/` URL from the Gazette ID.

Official source: https://egazette.gov.in/

### GST Council

The official press-release archive still shows the 57th GST Council meeting recommendations dated **8 October 2026** as the latest release. These are recommendations and remain nonbinding until implemented through operative notifications or other instruments. No new release was found.

Official source: https://www.gstcouncil.gov.in/press-release

### Courts and tribunals

- Supreme Court: the official 3 November index/cause-list pages are listing material, not judgments. The current decisions/orders panel showed no records. No new substantive tax judgment/order was verified.
- High Courts: no new substantive tax judgment body was verified in the current window.
- ITAT: no new case-specific substantive order PDF was verified.
- CESTAT: case-law retrieval remains CAPTCHA-gated; no bypass attempted.
- GSTAT: no new case-level order was verified; the existing E-Journal announcement remains a discovery lead, not a judgment.
- The existing Chetan Sabharwal v. ACIT Supreme Court candidate remains pending because the official viewer has not exposed a direct judgment PDF.

Official Supreme Court sources:
- https://www.sci.gov.in/index/
- https://www.sci.gov.in/cause-list/

## Latest GitHub Actions evidence

Latest Actions run inspected: [#665](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41685683197). It was a manual `workflow_dispatch`, not a scheduled run. Job and full log were fetched.

| Metric | Actual result |
|---|---:|
| Workflow conclusion | success |
| eGazette live-index new candidates | 0 |
| Official portal pages checked | 40 |
| Portal index failures | 7 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 258 |
| Per-item retry-cooldown skips | 9 |
| Existing priority PDFs verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |

The 34,807,855 bytes are **existing LFS payloads reverified**, not new uploads. The 258 permission skips reflect missing or expressly required reproduction permission. The nine per-item cooldown skips affect `egazette.gov.in` and `www.incometax.gov.in`. The 11x-403 manual cooldown for `www.incometaxindia.gov.in` remains active through 2026-11-03T20:15:24Z.

The seven portal index failures comprise four GSTAT strict-TLS certificate-issuer failures and three DGTR catalogue timeouts. TLS verification remained enabled. The eGazette runner discovery step itself completed with strict TLS and queued zero new candidates. A successful Actions conclusion is therefore recorded as a **no-progress retrieval run**, not as new ingestion.

## Live repository snapshot at run start

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| PDF records | 2,693 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Manifest-declared total bytes | 1,814,974,366 |
| Queue documents | 328 |
| Unique queue IDs | 328 |
| Duplicate queue IDs | 0 |
| Queue items with PDF URL | 216 |
| Queue items without PDF URL | 112 |
| Recursive tree entries | 4,085 |
| Tree truncated | false |
| Manifest PDF paths missing from tree | 0 |

Manifest blob SHA: `752f52042b77d48ae9f8fe37421f2b8fb612a399`  
Queue blob SHA: `191232853d53e9f7a084f4621e40173cca4e8580`  
Source-registry blob SHA before this checkpoint: `30f55aa9590cdce8edf758769f9b5d480ab63c66`

The manifest's `updated_at_utc` and `last_run_summary.time_utc` remain **2026-11-03T16:14:24Z**. The current Actions #665 log is the source of truth for its 17:35–17:43Z execution metrics. The workflow normalizes away a summary-only manifest delta when no meaningful archive metadata changed; the stale summary is not presented as a current-run summary.

### Protected notifications

Both protected records remain downloaded and were included in Actions #665's actual payload/first-page verification:

| Document | Actual bytes | SHA-256 |
|---|---:|---|
| CBDT Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3/2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |

The current Git LFS pointer blobs were independently fetched: each pointer OID and size match its manifest record. Neither document was requeued. Pointer verification and the Actions payload verification are distinguished from a full archive-wide LFS rehash.

## Historical backfill

No new historical candidate ID or historical PDF was added in this interval. Highest-value gaps remain:

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Rules 1962 and 2026, including amending notifications and corrigenda.
3. Finance Acts, Finance Bills and explanatory memoranda by year, especially original 2010–2014 material.
4. CGST, IGST, UTGST and Compensation Acts and the post-2017 CBIC instrument chain.
5. DTAA/TIEA/MoU texts and protocols with commencement/effective dates.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

The last recorded LFS integrity audit has 2,490 tracked objects, only 80 payload hashes checked, and 278 archived-but-unindexed documents. Full payload-hash reconciliation and subject/year catalogue reconciliation remain incomplete. No coverage family is declared complete.

## Automation and workflow health

- Separate NeuroTrom Tax-Law Hourly Updates automation: enabled, hourly, no end date; current run remains active and has not been paused or cancelled.
- Repository workflow cron in `.github/workflows/ingest-official-pdfs.yml`: `21 * * * *` UTC.
- Latest observed scheduled Actions run remains #660 (11:00:48Z–11:04:38Z). Runs #664 and #665 were manual dispatches. The repository workflow enabled-state API flag remains unverified.
- Next repository cron slot after this checkpoint: 18:21:00Z, if GitHub schedules the workflow.

## Safety and write status

No repository media write was attempted. No PDF/LFS object, manifest record or workflow file was changed. No TLS verification was disabled, no CAPTCHA was bypassed, no third-party binary was archived, and no alternate write route was used. Research checkpoint files and this report were committed separately from the media archive.

**Coverage remains incomplete.**
