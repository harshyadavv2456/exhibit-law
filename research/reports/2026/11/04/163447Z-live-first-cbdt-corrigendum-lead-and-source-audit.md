# Live-first CBDT corrigendum lead and source audit

**Checkpoint:** 4 November 2026, 16:34:47 UTC (22:04:47 IST)  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Run mode:** scheduled research/maintenance pass; no GitHub Actions workflow was dispatched by this automation turn.

## Executive result

- New primary-verified tax-law instruments: **0**.
- New substantive tax judgments/orders: **0**.
- New metadata-only secondary discovery leads added to the queue: **1**.
- New verified PDF binaries: **0**.
- Actual new Git LFS payload bytes: **0**.
- Manifest unchanged: 2,704 records, 2,703 downloaded, one pending; 1,814,974,366 manifest-declared bytes.
- Queue after the update: 374 records / 374 unique IDs, 251 with PDF URLs and 123 without; 1,382,335 UTF-8 bytes.
- No PDF binary, LFS pointer, manifest record or workflow file was changed.

The newly added candidate is deliberately held as metadata-only. The secondary discovery index was used solely to resolve a hyperlink to the exact official eGazette PDF URL; the secondary site was not used as an archive source.

## 1. Newly surfaced CBDT corrigendum lead

A secondary Gazette index page for [Gazette ID CG-DL-E-04112026-277657](https://www.gazettetracker.com/g/CG-DL-E-04112026-277657) reports:

- Ministry: Finance / Department of Revenue / CBDT.
- Title: “CORRIGENDUM in the case of Andhra Pradesh Electricity Regulatory Commission Hyderabad”.
- Reported date: 4 November 2026.
- Reported instrument: S.O. 6011(E), Notification No. 140/2026.
- The secondary page's text says it corrects the English version of Notification No. 24/2019 concerning Andhra Pradesh Electricity Regulatory Commission under section 10(46) of the Income-tax Act, 1961, invoking section 536 of the Income-tax Act, 2025.

**Primary-source status:** unverified. The secondary page's “Official source” hyperlink resolved to:

`https://egazette.gov.in/WriteReadData/2026/277657.pdf`

The direct fetch timed out. Targeted searches found no matching official Income Tax Department copy. No runner-side download was attempted in this automation run. No first page, full text, actual PDF bytes, effective date, SHA-256 or LFS pointer was verified.

The queue now contains:

`egazette-cg-dl-e-04112026-277657-aperc-corrigendum-secondary-lead`

The candidate is explicitly marked:
- `primary_source_verified=false`
- `official_listing_verified=false`
- `direct_pdf_binary_verified=false`
- `collection_permission_status=terms_review_pending`
- `source_resolution_status=secondary_index_linked_exact_official_pdf_url_primary_fetch_timed_out`

The secondary index is recorded as discovery provenance only, not as the primary legal source or archive medium. Do not rely on its legal summary until the official Gazette PDF is retrieved and identity-matched.

**Do not merge this with Gazette 277668.** The separate queue candidate `egazette-live-cgdle04112026277668-candidate` remains a truncated Ministry of Finance TDS-exemption listing (“Exemption of TDS from any income in nature of...”) with no direct PDF URL or instrument identity. Its identity is still unresolved.

## 2. Fresh official-source discovery

### Income Tax Department

The official [Latest News page](https://www.incometax.gov.in/iec/foportal/latest-news) currently shows 3 November 2026 as its newest entry: Notification No. 139/2026 dated 30 October 2026, notifying the Income-tax (Eighth Amendment) Rules, 2026 and introducing Rule 189A/Form 112A.

Notification 139 remains queue-only and is not in the downloaded manifest. The official portal did not expose a Notification 140/2026 copy in targeted searches.

### CBIC

The official [Tax Information Portal](https://taxinformation.cbic.gov.in/) shows 28 October 2026 as the latest dated batch in the current index result:
- 09/2026-Central Tax (Rate) and IGST/UTGST counterparts.
- 10/2026-Central Tax (Rate) and IGST/UTGST counterparts.

No later CBIC publication was primary-verified in this check.

### GST Council

The official [Press Release catalogue](https://www.gstcouncil.gov.in/press-release) shows the 57th GST Council meeting recommendations dated 8 October 2026 as the latest press release. Recommendations remain nonbinding until implemented through operative instruments. The related FAQ is guidance, not an amendment to the law.

### DGTR SETU

The official [SETU Notifications table](https://www.setu.dgtr.gov.in/Notifications) shows:
- CVD/SSR/001/2026 — extension for questionnaire responses concerning Plain Copper Tubes and Pipes, published 4 November 2026.
- AD/OI/067/2026 — Copolymer Polyol PUC/PCN methodology, published 2 November 2026.

Both candidates were already in the live queue. They are trade-remedy procedural communications, not Central Government duty-imposition notifications.

The current SETU page also renders rows with future publication dates of 7 and 8 November 2026 despite this checkpoint being 4 November. Those future-dated rows were not treated as already-published releases or added to the queue.

### Courts and tribunals

Targeted official searches did not verify a new substantive tax judgment/order. Procedural notices, cause lists and pronouncement schedules are not individual judgment media.

The GSTAT BharatKosh circular still has a 3/4 November date discrepancy and an unresolved attachment, circular number, effective date and reproduction basis.

## 3. Live repository state

### Queue

| Metric | Live result |
|---|---:|
| Records | 374 |
| Unique IDs | 374 |
| Duplicate IDs | 0 |
| Missing IDs | 0 |
| Candidates with PDF URLs | 251 |
| Candidates without PDF URLs | 123 |
| Serialized UTF-8 bytes | 1,382,335 |

The queue increased by one metadata-only candidate. No existing candidate was removed or reclassified.

### Manifest

| Metric | Live result |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| Manifest-declared bytes | 1,814,974,366 |

The single pending manifest record remains Titanium Dioxide Gazette 277401, status `pending_identity_verification`. Notification 139/2026 is a separate queue-only candidate and is not the manifest's pending record.

The manifest blob was unchanged at:

`ab8c609b5516a6d844ce8cea2196b07f755fa0ed`

The manifest's embedded run summary is timestamped 15:20:55 UTC and predates the current queue update. It is not presented as this run's ingestion summary.

## 4. Protected notification checks

The live manifest and actual Git LFS pointer files were re-read for both protected notifications.

| Document | Manifest status | Pointer size | Payload size | Pointer OID matches |
|---|---|---:|---:|---|
| Notification 121/2026 | downloaded | 131 bytes | 421,278 bytes | Yes |
| DGIT(Systems) Notification 3 of 2026 | downloaded | 131 bytes | 929,515 bytes | Yes |

- Notification 121/2026 pointer blob SHA: `cd61e18ad863141661ab7238091f61e42a061fd5`; OID: `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- Notification 3/2026 pointer blob SHA: `3bc7db17bcd420a878545d2899ceeaee2df54d09`; OID: `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Neither was requeued or modified. This checkpoint verifies manifest/pointer agreement; it does not claim fresh downloads of those payloads.

## 5. Latest inspectable GitHub Actions run

[Actions #682](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41849986839) was independently inspected through its jobs and decoded job log. It was a manual `workflow_dispatch` run, not a scheduled run.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Retrieval/validation failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 303 |
| Per-item retry-cooldown skips | 9 |
| Source-cooldown skips | 0 |
| Existing priority PDFs verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority-media failures | 0 |

Two constituent-instrument mappings remained pending and one explicit recheck remained pending. The 34,807,855 bytes were already archived payloads; they are not new uploads.

Runner observations in #682:
- Four GSTAT strict-TLS certificate verification failures.
- Four DGTR catalogue timeouts.
- Income Tax headless API returned an empty response and was then skipped under its existing manual cooldown through 20:29:16 UTC.
- TLS verification remained enabled.

This automation turn did not dispatch a new GitHub Actions run. Web retrieval is not runner reachability.

## 6. Historical backfill priorities

No historical candidate was added in this checkpoint. Highest-value remaining gaps are:

1. Original/as-enacted Income-tax Act, 1961 and full amendment history.
2. Income-tax Act, 2025 and Income-tax Rules, 1962/2026 version history, amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2010–2014.
4. Original CGST, IGST, UTGST and GST Compensation Acts, followed by all post-2017 amendments and dated consolidations.
5. CBIC GST/customs/central-excise notifications, circulars, instructions, orders and corrigenda.
6. Primary DTAA/TIEA/protocol instruments and treaty amendment history.
7. Annual forms, schemas, validation rules and filing instructions.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

The last full LFS audit remains 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed records. The full raw-payload and path-to-manifest crosswalk is incomplete. No subject/year catalogue is declared complete.

## 7. Source and scheduling limitations

- The full live main tree could not be enumerated: the available GitHub connector exposes file/blob/commit reads but no tree-list operation. The last full tree snapshot is 4 November 2026 13:12:49 UTC (4,112 entries, untruncated) and is stale relative to this run.
- Latest visible commit before this run's writes: `e3c524dd0c826dd9aaa1bda0756d72823041e257`; the main branch ref itself was not directly exposed.
- Repository workflow YAML still declares cron `21 * * * *` UTC. The workflow enabled-state API flag and a fresh scheduled-run listing were not available through the current connector. The last recorded scheduled run remains #675; #682 was manual.
- The separate NeuroTrom hourly automation remains enabled with no end date. No schedule changes were made.

## 8. Repository writes

Successful normal authenticated GitHub contents-API writes:
- Queue: `cd527ac62b77e07fe6645f8f3cd61d56bb0ed900`; blob `b64db2e171ce3bf09c03e89723e0f5e70ebf47e1`.
- Source registry: `ecb006953c2d92aceb6546206b03ef4bb8992a63`; blob `93453efc3f648de876be8c36fc685d813d2115df`.
- LATEST.md: `4c032ea1f52fec3c3d9289d02f028993bedfbebd`; blob `f02e89e361530cb42640fa4b7e411477d8ac33b7`.
- COVERAGE.md: `b3ef0f9d9872d21cc410dc200c6dabb3f23e5674`; blob `b9e4ca6104e368fff3aa9884134fed389a23e26f`.
- backfill-plan.md: `7745933e79d83d0826926b7bd9aaafbbc34a3049`; blob `7ad94dcf206d209ab7ad40f678aac53e9f141f7f`.

Unchanged:
- `research/download-manifest.json`.
- All PDF binaries and LFS objects.
- `.github/workflows/ingest-official-pdfs.yml`.

**Final media delta: zero new verified PDFs and zero new LFS bytes.** The run's useful result is a carefully permission-held, metadata-only CBDT corrigendum lead, a queue count increase to 374, protected-pointer rechecks, fresh official-source reconciliation, and updated coverage documentation.
