# Live-first official-release sweep — 4 November 2026, 03:41 IST

**Run window:** 2026-11-03T21:06:10Z–2026-11-03T22:11:24Z  
**Main SHA at start:** `265a14bc4571590882858c23dab0e3b1beea7792`

## Outcome

No new primary-verified Indian tax-law instrument, substantive tax judgment, or new candidate ID was found in this window. No queue item or PDF binary was added. No LFS bytes were uploaded.

## Official-source checks

- **Income Tax Department:** The official [Latest News page](https://www.incometax.gov.in/iec/foportal/latest-news) currently lists Notification 139/2026 on 03-Nov-2026 (instrument dated 30-Oct-2026), and the 27-Oct proposal for the Seventh Amendment Rules. No later item is shown. Notification 139/2026 (G.S.R. 961(E), Rule 189A, Form 112A) remains queued, not archived. Its previously verified standalone PDF is 320,031 bytes with SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`; no LFS pointer exists. Next eligible retry: 2026-11-04T09:23:34Z.
- **CBIC:** Actions #668 fetched `cbic-gst.gov.in` homepage and sitemap, plus the CBIC courier advisory/news pages; all returned links/PDF links but zero new candidates. The Tax Information Portal direct page timed out in the independent web check. Existing CBIC Notifications 02–10/2026 and related circular candidates remain queued with media/permission status unchanged.
- **eGazette:** Actions #668 parsed five official listing rows, three relevant rows, zero new candidates and three already-queued candidates. Strict TLS was verified. The final official listing URL was an eGazette session URL. This is listing access, not proof that any queued PDF binary was retrieved.
- **GST Council:** The official [Press Release index](https://www.gstcouncil.gov.in/press-release) shows the 57th-meeting recommendations dated 08-Oct-2026 as its latest press release. These are recommendations, not operative law until implemented by notifications or other instruments.
- **Supreme Court:** The official [All Updates page](https://www.sci.gov.in/all-updates/) shows 04-Nov oral-mentioning and listing notices, not substantive judgments. The workflow's Supreme Court order discovery resolved zero direct PDF URLs and added zero candidates. Chetan Sabharwal v. ACIT remains pending an official judgment PDF.
- **GSTAT:** The official [GSTAT e-Filing portal](https://www.efiling.gstat.gov.in/mainPage.drt) is indexed with Orders/Judgement navigation, but direct page retrieval timed out. No case-specific order PDF was resolved. The four `gstat.gov.in` listing pages failed in Actions #668 with strict-TLS certificate verification errors; TLS verification was not disabled.
- **ITAT:** The official notice-board search result's latest dated entries are 30-Oct cause/pronouncement lists. No new substantive order body was verified; cause lists were not treated as judgments.
- **DGTR:** The main DGTR and SETU notifications pages were accessible in Actions #668. Three specific catalogue nodes timed out. No new tax-law candidate was verified.
- **India Code:** The runner's India Code homepage returned no links in the crawl; no new enactment was discovered.

The Income Tax e-Filing headless API was not checked because its existing 11x HTTP 403 cooldown remains active until 2026-11-04T20:29:16Z. The workflow also recorded seven portal index failures: four GSTAT certificate-verification failures and three DGTR timeouts.

## Actions and ingestion evidence

[Actions run #668](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41723138455) completed successfully, but it was a **manual workflow_dispatch**, not a scheduled run.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 258 |
| Per-item retry-cooldown skips | 9 |
| Existing priority LFS objects reverified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media verification failures | 0 |

The 34,807,855 bytes are existing payloads reverified, not new uploads. The collector reported zero eligible downloadable backlog items (328 raw queue entries). No permission was broadened and no cooldown was bypassed.

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded. Their manifest metadata and LFS pointer OIDs/sizes match, and Actions #668 reverified their payloads and first-page identities. Neither was requeued.

## Live repository snapshot

- Manifest: 2,704 records; 2,703 downloaded; 1 pending.
- PDF records: 2,693; downloaded PDF records: 2,692.
- Manifest-declared total bytes: 1,814,974,366.
- Downloaded-record declared bytes: 1,814,152,498.
- Queue: 328 documents, 328 unique IDs, zero duplicates.
- Queue entries with PDF URLs: 216; without PDF URLs: 112.
- Queue serialized UTF-8 bytes: 1,147,844 (independently recomputed and matches the stored field).
- Manifest blob SHA at start: `8892eedb5421c11924cb243ec809c6376701e50c`.
- Queue blob SHA at start: `d4e785334558fb5177701433adae23b2b456934b`.
- Source-registry blob SHA at start: `7896e1ed75fc0ed73ca97c4917ec7493f2d1fa04`.

The manifest's last collector summary is 2026-11-03T21:43:44Z: 0 attempts, 0 new files, 0 downloaded/archived bytes and 0 failures. The counts and declared bytes above are manifest claims; they are not a fresh full rehash of every LFS object.

The live main ref was fetched. The root listing and the `research/`, `.github/workflows/`, `scripts/`, and `documents/official/` directory listings were fetched. The recursive tree endpoint was not available through the connected GitHub actions; no alternate write/read route was used. The workflow file is present at `.github/workflows/ingest-official-pdfs.yml`, blob SHA `a22d9ce90950876d916e6e5de9695d65ccb3a2fa`, with cron `21 * * * *` UTC.

## Historical coverage

No historical candidate or PDF was added. Highest-value gaps remain:

1. Original/as-enacted Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Rules 1962 and 2026, including amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially original 2010–2014 material.
4. CGST, IGST, UTGST and Compensation Acts and the post-2017 CBIC instrument chain.
5. DTAA/TIEA/MoU texts and protocols.
6. Annual forms, instructions, schemas, FAQs and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

Coverage remains incomplete. `research/COVERAGE.md` and `research/backfill-plan.md` were read and reconciled against the live counts; no coverage-status change justified editing them in this run. The last recorded full LFS audit remains 80 of 2,490 tracked objects hash-checked, with 278 archived-but-unindexed documents.

## Scheduler observation

The repository workflow YAML still declares `21 * * * *` UTC. The latest observed scheduled Actions run is #666 (started 18:28:18Z, completed 18:32:00Z). Runs #667 and #668 are manual dispatches; no scheduled event for the 19:21Z, 20:21Z or 21:21Z slots appeared in the latest 25-run list. The repository workflow enabled-state API flag remains unverified. The separate hourly automation remains enabled without an end date.

## Changes

No queue, manifest, PDF, LFS object, or workflow file was changed. This report and the refreshed latest/source-registry checkpoint document the no-progress run without claiming new ingestion.
