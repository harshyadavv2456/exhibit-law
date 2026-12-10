# Live-first official-source sweep and GSTAT case-law portal discovery

**Checked:** 4 November 2026, 02:36:10 IST (2026-11-03T21:06:10Z)  
**Discovery window:** 2026-11-03T20:19:35Z–2026-11-03T21:06:10Z  
**Repository at start:** `ee7971b7df000c9c421fe7c4e675be1b10c2b12f`  
**Tree at start:** `65ed2d027b043ed73e89dea33ea9fbe67ee209a6`

## Executive result

No new primary-verified Indian tax-law instrument or substantive tax judgment was identified. No new queue ID, verified PDF binary or LFS byte was added. One existing GSTAT case-law discovery candidate was enriched with an official alternative portal route.

## Official release checks

- **CBDT / Income Tax e-Filing:** The official [Latest News page](https://www.incometax.gov.in/iec/foportal/latest-news) continues to identify Notification 139/2026, G.S.R. 961(E), dated 30 October 2026, introducing Rule 189A and Form 112A. It remains queued, not archived. Its next eligible retry is 4 November 2026 at 09:23:34 UTC. The separate `www.incometaxindia.gov.in` headless API remains under cooldown until 4 November 20:29:16 UTC after 11 HTTP 403 responses.
- **CBIC:** The search-indexed [Tax Information Portal](https://taxinformation.cbic.gov.in/) still shows 28 October 2026 as the latest dated update. Direct portal retrieval timed out; no new notification or circular was verified.
- **eGazette:** The latest indexed 3 November row observed was Gazette 277630, Ministry of Railways, not tax. Actions #667's strict-TLS eGazette discovery found no new tax candidate. The runner-side portal discovery logged seven index failures: four GSTAT handshake failures and three DGTR timeouts.
- **GST Council:** The official [press-release index](https://www.gstcouncil.gov.in/press-release) still shows the 57th-meeting recommendations dated 8 October 2026. These remain nonbinding until implemented by operative instruments.
- **GSTAT:** The official [Latest Updates index](https://www.gstat.gov.in/Whats-new) shows “Reconstitution of Benches and revised classification of categories of cases in GSTAT” dated 3 November. The official [Public Announcements archive](https://www.gstat.gov.in/announcements) shows the same title dated 1 August with a 749 KB attachment. The existing queue candidate retains the conflicting dates. Without retrieving and comparing the official attachment, no distinct instrument, revision, issue date or effective date is asserted.
- **GSTAT case-law portal lead:** The official, NIC-developed [GSTAT e-Filing Portal](https://www.efiling.gstat.gov.in/mainPage.drt) exposes “Judgement” / “Orders/Judgement” navigation and states that orders are passed and uploaded on the website. Search-indexed page content confirms the portal route. Direct page retrieval timed out; runner-side TLS/access, case-specific result URLs, binary PDFs and reproduction terms remain unverified. The existing GSTAT E-Journal candidate was enriched with this route. It remains a discovery-source lead, not an individual judgment.
- **Supreme Court / High Courts:** No new substantive tax judgment body was verified. Current Supreme Court All Updates results are procedural notices/listings.
- **ITAT:** Official What's New results are cause/pronouncement lists; no new case-specific substantive order PDF was verified.
- **CESTAT:** Case-law retrieval remains CAPTCHA-gated; no bypass was attempted.
- **MEA / India Code:** No new treaty/protocol or central tax Act surfaced in this window. Original/as-enacted Income-tax Act 1961 remains an unresolved historical source gap.

## Actions and media evidence

[Actions #667](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41713923388) completed successfully as a **manual `workflow_dispatch`**, not a scheduled event.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 258 |
| Per-item retry-cooldown skips | 9 |
| Existing priority PDFs first-page verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |
| Constituent-instrument mappings pending | 2 |
| Explicit rechecks pending | 1 |

The 34,807,855 bytes are existing payloads reverified, not new uploads. The workflow's own log classifies this as a no-progress retrieval run, not a download success. The latest manifest `last_run_summary` is timestamped 20:44:10Z and records 328 queued, 0 attempts, 0 new files, 0 bytes and 0 failures; 258 permission skips and 9 per-item cooldown skips.

The latest observed scheduled Actions event remains [#666](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41694125196), which also completed with zero attempts and zero new media. Run #667 is manual. The repository workflow declares cron `21 * * * *` UTC; no scheduled event is present at the 19:21Z or 20:21Z slots. The repository workflow's enabled-state API flag remains unverified. The separate hourly automation remains enabled with no end date.

## Live repository reconciliation

| Measure | Live value |
|---|---:|
| Manifest records | 2704 |
| Downloaded records | 2703 |
| Pending records | 1 |
| PDF records | 2693 |
| Downloaded PDF records | 2692 |
| Manifest-declared total bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Queue candidates | 328 |
| Unique queue IDs | 328 |
| Duplicate queue IDs | 0 |
| Queue with PDF URLs | 216 |
| Queue without PDF URLs | 112 |
| Queue serialized UTF-8 bytes | 1,147,844 |
| Recursive tree entries | 4089 |
| Tree PDF paths | 2713 |
| Missing manifest PDF paths | 0 |

The recursive tree is untruncated. All manifest PDF paths are present. The last recorded full LFS audit remains 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed documents; full payload reconciliation is incomplete.

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded; their pointer/manifest matches and actual payload/first-page verification were recorded in scheduled run #666. Neither was requeued. Notification 139/2026 remains queued and is not represented as archived.

## Historical gaps

1. Original/as-enacted Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Rules 1962 and 2026, including amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and explanatory memoranda, especially original 2010–2014 texts.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols with effective-date reconciliation.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.

No subject/year catalogue family is complete.

## Repository updates

- Enriched existing queue candidates `gstat-e-journal-launch-2026-09-24-case-law-index-candidate` and `gstat-reconstitution-benches-classification-2026-11-01-listing-candidate`.
- Recorded the official GSTAT e-Filing portal as a case-law discovery route, without inventing case-specific URLs or media.
- Updated the source registry, LATEST, COVERAGE and backfill checkpoints.
- Left `research/download-manifest.json`, the ingestion workflow, PDF binaries and LFS objects unchanged.

No collection permission was granted or inferred. No TLS verification was disabled, no CAPTCHA was bypassed, and no third-party media was archived.
