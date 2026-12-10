# Live-first discovery and queue-integrity reconciliation

**Checkpoint:** 6 November 2026, 07:41 IST / 02:11 UTC  
**Main at audit start:** `afdcb279ade5b9492d3ff3931eac2d6369bbcde9`  
**Latest directly inspected Actions run:** [#745](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42137905714)

## Executive delta

- New primary-verified statutory instruments: **0**.
- New substantive tax judgment/order bodies: **0**.
- New queue candidates in this interval: **0**.
- New verified PDF binaries: **0**.
- Actual new LFS payload bytes: **0**.
- The NAC catalogue and its 26 candidates were added in the preceding checkpoint; no additional historical candidate was identified in this interval.

## Official-source discovery

- **Income Tax e-Filing:** the latest dated item visible in the portal inventory remains 3-Nov-2026. Actions #745 checked Latest News, downloads, forms and help pages and found no new direct PDF candidate. Source: https://www.incometax.gov.in/iec/foportal/latest-news
- **CBIC:** the latest visible Tax Information Portal notification batch remains 28-Oct-2026; the existing rate-notification candidates remain queued. CBIC-GST and Courier pages responded in Actions #745. Source: https://taxinformation.cbic.gov.in/
- **GST Council:** the latest press release remains the 57th-meeting recommendations dated 8-Oct-2026. Recommendations remain nonbinding until implemented through operative instruments. Source: https://gstcouncil.gov.in/press-release
- **DGTR:** the homepage lists an Aluminium Wire/Wire Rods above 7 mm oral hearing for 6-Nov-2026 at 15:30 IST. The underlying notice was published on 22-Oct-2026 and is already queued; 6-Nov is the hearing date, not a new publication date. It is procedural, not a duty-imposition instrument. Official page: https://dgtr.gov.in/en; PDF: https://dgtr.gov.in/sites/default/files/2026-10/OH%20Aluminum%20Wire.pdf
- **Supreme Court:** the Latest Orders page continues to show tax/customs/GST-relevant entries uploaded on 5-Nov. The prior 16-candidate check found no missing queue IDs and no direct PDF binary from the HTML viewer. Source: https://www.sci.gov.in/latest-orders/
- **ITAT:** visible 5-Nov cause/pronouncement lists are procedural schedules, not substantive orders.
- **NAC/CBIC:** the latest visible 5-Nov homepage items are periodic-consultation meeting notices; the 29-Oct CAAR rulings and 28-Oct Credence order were already added in the prior historical checkpoint. Runner reachability remains untested. Source: https://naccustoms.gov.in/
- **eGazette:** no new item was promoted to verified status. The host remains under cooldown; no TLS bypass or repeat attempt was made.
- **MEA treaty sources:** no new tax treaty/protocol publication was identified in the current search window.

## Live repository and blob state

| File | Current blob SHA |
|---|---|
| `research/download-queue.json` | `30b73f50cb77d78e2705a632e0c4366f2c350dd1` |
| `research/download-manifest.json` | `811d5258c957d9de945cba570f8ec65024650d1e` |
| `research/source-registry.json` | `3f3b3c67b5df486f254d9636a197c75c3fc00f31` |
| `research/LATEST.md` before this checkpoint | `372a3939c26e3ef0d45f678a8701b5531b201df3` |
| `research/COVERAGE.md` before this checkpoint | `126a7ae101def275dd1fb6450edd666516a40240` |
| `research/backfill-plan.md` | `f30858405f05709ae2a4c0b3b9be68913f63d14a` |
| `.github/workflows/ingest-official-pdfs.yml` | `b091ad7107c6fbce5d71663392c9f0debdd66e4f` |

The latest manifest metadata checkpoint is timestamped **02:05:36 UTC** and declares 438 queued/remaining entries with zero attempted entries. The corresponding queue integrity check at **02:05:22 UTC** declares 438 unique candidates, 291 with PDF URLs and 147 metadata-only; serialized size 1,676,043 UTF-8 bytes / 1,674,469 Unicode code points.

### Queue-count conflict — still open

- The 6-Nov 06:13 IST coverage checkpoint reported 439 candidates / 292 PDF URLs / 147 metadata-only.
- The later manifest and queue integrity check report 438 / 291 / 147.
- A separate nested `latest_queue_integrity_audit` field reports 414 queue records but 438 unique candidates, an internally inconsistent relationship.
- Actions #745, before the NAC additions, reported 413 remaining.
- The connected GitHub reader returned the current large JSON blob SHAs but empty content for the raw queue/manifest, so their arrays could not be independently parsed in this turn.

Use **438 as the latest declared count**, not as a freshly re-parsed count. The next runner should parse the raw queue and recompute array length, unique IDs, PDF URL count, metadata-only count, UTF-8 bytes and code points in one pass. Do not rewrite the queue from partial data.

## Manifest and media

The last reconciled manifest inventory remains 2,705 records, 2,704 downloaded and 1 pending identity-verification record: Titanium Dioxide Gazette 277401. Declared bytes remain 1,815,294,397 total (1,814,472,529 downloaded; 821,868 pending). The latest `afdcb279` main commit updated timestamps/summary and queue discovery metadata, not manifest document records or PDF media.

## Actions #745 — direct log verification

[Actions #745](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42137905714) completed successfully.

| Metric | Result |
|---|---:|
| Official portal pages checked | 40 |
| New candidates from portal crawl | 0 |
| HTML index failures | 5 |
| Supreme Court candidates examined | 16 |
| New Supreme Court IDs | 0 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| New actual LFS bytes | 0 |
| Permission skips | 324 |
| Source cooldown skips | 8 |
| Per-item retry cooldown skips | 1 |
| Existing priority LFS objects verified | 31 |
| Existing priority payload bytes reverified | 35,470,260 |
| Priority media/identity failures | 0 |

The 31-object audit re-fetched real LFS payloads and checked byte counts, SHA-256, PDF parsing and first-page identity. It included Notification 121/2026 (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`) and DGIT(Systems) Notification 3/2026 (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`). Their committed pointers are 131 bytes each. Neither was requeued. Notification 139/2026 remains a previously verified record and was not requeued.

The workflow removed one orphan small LFS pointer for Circular 257 because it was not a PDF. No official PDF payload was added or deleted by that cleanup.

A later repository metadata checkpoint at 02:05:22 UTC reports 50 pages checked, zero new candidates and 15 index failures. It is reflected in the current queue metadata, but no corresponding Actions run URL was exposed; it is not being mislabelled as Actions #745.

## Runner source reachability and exact blockers

**Responding in Actions #745:** Income Tax e-Filing, India Code homepage, CBIC-GST, CBIC Courier, GST Council, DGTR and SETU-DGTR.

**Blocked or deferred:**
- GSTAT: four official catalogue endpoints failed strict TLS. #745 recorded `CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate`; later queue metadata records `SSLV3_ALERT_HANDSHAKE_FAILURE`. No TLS bypass.
- CBIC HSN/cess explorer: strict TLS certificate-chain failure.
- eGazette: manual cooldown through **6-Nov-2026 07:05:12 UTC** following repeated certificate verification failures and direct-PDF timeout.
- `www.incometaxindia.gov.in`: 24-hour manual cooldown through **7-Nov-2026 01:47:53 UTC** after 11 HTTP 403 responses.
- `www.incometax.gov.in`: one candidate remained under its per-item retry cooldown.
- CESTAT: CAPTCHA-gated final-order search.
- NAC: official web pages were reachable in browser research, but runner reachability was not tested.

The latest manifest metadata reports 349 permission skips after the 25 CAAR/AAAR rights-review holds were added. Actions #745 itself reported 324 skips before those candidates were added. Direct-link permission is not treated as reproduction permission.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement chain.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2014.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC GST, customs, central-excise notifications, circulars, instructions and orders.
6. DTAA/TIEA/MoU texts, protocols and effective-date histories.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments; the 25 CAAR/AAAR candidates remain on item-level rights review, and 24 NAC Annexure C legal-fora records remain untriaged.
9. Full LFS payload/hash/path-to-manifest reconciliation and review of unmanifested sample PDFs.

No subject/year catalogue is complete.

## Audit limitations and next safe action

The connected GitHub reader exposed repository metadata, commit diffs and blob SHAs, but did not expose a recursive tree-read operation in this run. Large queue, manifest and source-registry JSON fetches returned empty content despite returning blob SHAs. Accordingly, no recursive tree count or full raw JSON parse is claimed here.

Next safe action: let the authoritative workflow re-fetch main, parse the queue and manifest on the runner, repair the 438/439/414 queue-counter conflict, preserve active source cooldowns, then process newly eligible candidates only after rights and first-page identity checks. Historical backfill remains secondary to new-release discovery.
