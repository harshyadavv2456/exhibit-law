# Live-first official release sweep and Gazette 277588 source resolution

**Checked:** 2026-11-03T07:12:43Z (2026-11-03 12:42 IST)  
**Main at start:** 6d714852262a971871907f599f83d4b9e4efbed5  
**Report:** research/reports/2026/11/03/20261103_071243Z-live-first-sweep-and-gazette-277588-url-resolution.md

## Outcome

- New primary-verified Indian tax-law instruments: **0**.
- New queue IDs: **0**; existing candidates enriched: **1** (Gazette 277588).
- New verified PDF binaries: **0**.
- Actual new LFS bytes: **0**.
- The current queue remains **326 unique candidates**.

## Gazette 277588 — official URL resolved, media still pending

Existing candidate: `egazette-live-cg-dl-e-02112026-277588-candidate`.

The exact official target URL is now recorded as [https://egazette.gov.in/WriteReadData/2026/277588.pdf](https://egazette.gov.in/WriteReadData/2026/277588.pdf). It was obtained by following the “Official source” link exposed on a separate discovery catalogue. Direct retrieval returned **HTTP 502 Bad Gateway**. No binary was received, parsed, hashed or archived; no runner-side binary attempt was made in this pass.

A third-party discovery page reports the underlying instrument as the **Special Economic Zones (Fifth Amendment) Rules, 2026**, G.S.R. 962(E), issued 30 October and published 2 November 2026. It describes a substitution of rule 24(2) of the SEZ Rules, 2006, concerning Bill of Export drawback claims and a disclaimer where the Unit/Developer does not claim the benefit. This is a potentially relevant customs/drawback rule, but the text remains **secondary-only** until the official PDF is accessible.

Secondary discovery reference (not an archive source): [Gazette Tracker record](https://www.gazettetracker.com/g/CG-DL-E-02112026-277588). The official eGazette listing confirms the Gazette ID, Ministry and publication date; it does not expose the full instrument text in the accessible index.

- `pdf_url` added to the existing queue record.
- `official_pdf_url_resolved=true`.
- `direct_pdf_binary_verified=false`.
- `instrument_identity_verified=false`.
- Category remains `unclassified`; no legal classification change.
- Permission status remains pending; no reproduction gate was changed.
- No PDF bytes, SHA-256 or LFS pointer were created.

## Notification 137/2026 — correction to source-page attribution

The direct official PDF [https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-no-137-2026.pdf](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-no-137-2026.pdf) was text-inspected. It identifies Notification No. 137/2026, the Income-tax (Seventh Amendment) Rules, 2026, rule 281A and Form 173A, under the Income-tax Act, 2025. The extracted G.S.R. number and date are not fully legible; do not repeat an unverified G.S.R. number.

The previously cited landing page `/latest-news/11637` currently renders an unrelated 01-Apr-2026 item about Notification 22/2026. It must not be cited as evidence for Notification 137/2026. The existing Gazette 277288 record remains the archive source of record: 2,070,763 bytes, SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`. Actions #655 reverified that existing LFS payload and first-page identity; no requeue or new LFS object.

## Actions run #655

[GitHub Actions #655](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41590821228) completed successfully. It was a `workflow_dispatch` event, not a scheduled event.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| New LFS bytes | 0 |
| Permission skips | 256 |
| Per-item eGazette cooldown skips | 9 |
| Existing priority LFS payloads verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Pending priority identity reviews | 1 (Gazette 277401) |

The portal crawler separately checked 40 pages, found 7 HTML index failures, and logged one manual cooldown skip for `www.incometaxindia.gov.in`; the ingester summary records zero manual cooldown skips while listing the same host as active. This reporting discrepancy is preserved rather than silently normalised.

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded. Their LFS pointer OIDs and sizes match the manifest, and Actions #655 reverified actual payloads and first-page identities:

- Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3/2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

## Live archive snapshot

| Metric | Value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Unique queue candidates | 326 |

Manifest last updated: 2026-11-03T06:45:23Z. Queue last updated before this metadata enrichment: 2026-11-03T06:45:12Z.

Recursive tree read:

- 4,075 entries; truncated=false.
- 2,713 PDF paths; 2,693 manifest PDF paths.
- Missing manifest PDF paths: 0; extra sample/fixture PDFs: 20; extra non-sample PDFs: 0.
- This is a path crosswalk, not a full LFS payload hash audit. Only 30 priority payloads were reverified in Actions #655.

## Source hosts and blockers

- `www.incometax.gov.in`: official pages and direct Notification 137/2026 PDF text accessible; no new release. The legacy `www.incometaxindia.gov.in` API remains under 11-failure HTTP 403 cooldown until 20:15:24 UTC.
- `egazette.gov.in`: index discovery completed; 277588 official PDF URL resolved, but web retrieval returned HTTP 502. Nine item retry cooldown skips in Actions #655; prior runner strict-TLS failures remain. TLS verification was not bypassed.
- `cbic-gst.gov.in`, `courier.cbic.gov.in`, `gstcouncil.gov.in`: official index pages accessible; no new candidate. Courier reproduction terms remain a hold.
- `gstat.gov.in`: four strict-TLS issuer/handshake failures.
- `dgtr.gov.in`: three catalogue-page timeouts; the 02-Nov PUC/PCN communication is already queued and reproduction permission remains required.
- `taxinformation.cbic.gov.in`: previous direct timeout; no new runner probe in #655.
- `itat.gov.in`: direct listing HTTP 502 in the latest recorded observation; no case-specific order PDF resolved.
- `cestat.gov.in`: CAPTCHA-gated final-order search; no bypass.
- `indiacode.gov.in`: homepage crawler returned zero links; original Act source and terms gaps remain.

## Historical coverage priorities

Historical catalogue reconciliation remains incomplete. Highest-value gaps:

1. Original/as-enacted Income-tax Act, 1961 and complete amendment history.
2. Income-tax Act, 2025 and Income-tax Rules 1962/2026 with amendments and corrigenda.
3. Full original Finance Acts/Bills/memoranda by year; six original-text candidates for Finance Acts 2010–2014 remain unresolved.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC amendments, circulars and rules.
5. DTAA/TIEA/MoU treaty texts and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.

The last recorded count of archived-but-unindexed documents is 278. The full LFS hash audit is incomplete; the latest fully reported hash audit checked 80 objects. No historical family is declared complete.

## Repository changes

- Enriched the existing Gazette 277588 queue record with the exact official PDF URL and a separately labelled secondary discovery lead.
- Corrected Notification 137/2026 source-page attribution in the source registry; the direct official PDF remains a text-only alternate, not a new archive object.
- Updated the official-source checkpoint, source registry and `research/LATEST.md`; added this run report.
- `research/download-manifest.json`, `research/COVERAGE.md`, `research/backfill-plan.md` and the workflow YAML were not changed.
- No media was uploaded and no LFS payload was pushed through the Contents API.

## Automation

The separate hourly NeuroTrom automation remains enabled with no end date. Repository workflow YAML still declares `21 * * * *` UTC. The latest observed scheduled Actions run remains #651 at 02:55:57 UTC; #655 was manual dispatch. The workflow enabled-state flag could not be directly verified through the available API. Do not infer that the repository schedule is reliably firing hourly.
