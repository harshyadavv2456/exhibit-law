# NeuroTrom official-source discovery and archive audit — 2026-11-01 23:07:54Z

## Executive result

- New unrepresented, primary-verified official tax-law publications since the previous persisted sweep (2026-10-31T20:06:58Z): **0**.
- New historical candidates added: **4** substantive ITAT Special Bench order leads.
- Additional historical scope-review lead: **1** draft Customs regulation (Warehouse Licensing Regulations, 2026). The separate Draft Warehousing Operations Regulations lead was rechecked.
- New verified PDF binaries: **0**.
- Actual new Git LFS bytes: **0**.
- Queue: **274 → 278 unique candidates**.
- Manifest: **2,700 records; 2,699 downloaded; 1 pending; 1,812,055,070 declared bytes**.
- Repository writes were not blocked during this run; queue and research-file blob objects were created for one fast-forward commit. No PDF/LFS media was written.

## Live state fetched at start

- Main SHA: `ea8f9fe7c9c7b83b6ffd48a6f4f5a2378f7a17bd`
- Root tree SHA: `f37ab9db2e9296028a37dd59184a916e5a4951f1`
- Recursive tree: 4,018 entries; 2,709 PDF paths; not truncated.
- Tree/manifest path crosswalk: 0 missing manifest PDF paths; 20 sample/fixture extras; 0 unmanifested non-sample PDFs.
- Manifest blob: `de8b95bbbd7e57d1e5b0f31b6561b6cb984b715c`, 5,123,871 bytes, updated 2026-10-31T22:24:53Z.
- Queue blob before update: `6f228aa673f93e7e2cd42825cc5153d41cc50b6b`, 274 unique IDs.
- Source-registry blob before update: `8c0b4cd5c81b6e01d8dc7964a7981fa5e9e29328`.

### Manifest counts

| Metric | Value |
|---|---:|
| Total records | 2,700 |
| Downloaded records | 2,699 |
| Pending records | 1 |
| PDF records | 2,689 |
| Downloaded PDFs | 2,688 |
| Declared PDF-path bytes | 1,806,789,270 |
| Downloaded PDF-path bytes | 1,805,967,402 |
| Total declared bytes | 1,812,055,070 |

The one pending manifest record remains Gazette 277401 (Titanium Dioxide), with 821,868 declared bytes and identity/scope verification pending.

## New official-release discovery

No new unrepresented primary-verified instrument was found since the 20:06:58Z checkpoint.

### eGazette

The official catalogue search result continues to list Gazette 277559 (Ministry of Finance, Central Excise Notifications), dated 31-Oct-2026. It is already in the queue; no duplicate was created. The prior strict-TLS cooldown expired at 03:35Z on 1-Nov. A fresh direct web open returned `DisabledError`; exact official binary URL and first-page identity remain unresolved. This is not a fresh TLS error and not a runner-side probe. TLS verification was not bypassed.

Official listing: https://egazette.gov.in/RecentUploads.aspx?Category=1

### CBIC Customs draft consultations

Official CBIC search results show:
- Draft Warehousing Operations Regulations, 2026 — already tracked in `pending_scope_review`.
- Draft Warehouse Licensing Regulations, 2026 — added to `pending_scope_review` in this run.

Official CBIC customs listing: https://www.cbic.gov.in/entities/customs

Direct CBIC page retrieval timed out. No official attachment URL or primary issue/publication date was resolved. Secondary sources report date references around 19–20 August for the Warehouse Licensing draft and 21 September for the Operations draft; these are retained only as secondary leads. Neither draft is treated as notified or in force. Neither was added to the PDF download queue because no official direct binary URL was resolved. No third-party media was downloaded or archived.

### CBIC Tax Information Portal

Search-index results continue to surface:
- Circular 256/02/2026-GST — 25-Jul-2026.
- Circular 255/01/2026-GST — 25-Jun-2026.

Direct portal retrieval returned HTTP 502. No new CBIC PDF was verified.

Official portal: https://taxinformation.cbic.gov.in/

### Income Tax Department — FADS 2026

The official FADS FAQ and user-manual pages were rechecked and remain HTML guidance pages without a static PDF attachment exposed by the page parser. They are already represented in source-registry `pending_scope_review`; no duplicate PDF candidate was added.

Official HTML page: https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%20assets%20of%20small%20taxpayers

CBDT Notification 114/2026 (G.S.R. 732(E), dated 14-Aug-2026) notifying the FADS Rules is already downloaded in the manifest. Its existing record declares 1,128,161 bytes. No new media was added.

### GST Council

The official press-release index still shows the 57th-meeting recommendations dated 08-Oct-2026. Recommendations remain nonbinding until implemented by competent legal instruments.

Official listing: https://gstcouncil.gov.in/press-release

### ITAT Special Bench orders

Official listing: https://itat.gov.in/judicial/sborders

Four substantive order candidates were not found in the queue or manifest and were added idempotently:

| Candidate | Case number(s) | Order date | Listing outcome |
|---|---|---:|---|
| `itat-special-bench-order-ita-1413-bang-2025-md-sons-2026-07-13` | ITA 1413/BANG/2025 — M D SONS | 13-Jul-2026 | Reference answered in the negative; issue concerns section 143(2) notice format and section 292B |
| `itat-special-bench-order-ita-1586-mum-2017-kanwaldeep-kaur-sahney-2026-06-02` | ITA 1586/MUM/2017 — Kanwaldeep Kaur Sahney | 02-Jun-2026 | Allowed; issue concerns extended section 149(1)(c) limitation and non-residents |
| `itat-special-bench-order-malwagraminbank-section-36-1-viia-2026-05-05` | ITA 425/CHANDI/2017; 156/CHANDI/2017; 1181/CHANDI/2018; 283/CHANDI/2019 | 05-May-2026 | Reference answered in the affirmative; issue concerns section 36(1)(viia) |
| `itat-special-bench-order-ita-4453-mum-2024-shreyas-naynish-modi-2026-01-23` | ITA 4453/MUM/2024 — Shreyas Naynish Modi | 23-Jan-2026 | Reference answered in the affirmative; issue concerns the 10% safe-harbour adjustment over DVO value for section 56(2) |

The official search-index listing provides case identifiers, dates and listed reference outcomes. Direct page retrieval returned HTTP 502 and no case-specific PDF URL was resolved. All four candidates have blank `pdf_url`, `instrument_identity_verified=false` and `direct_pdf_binary_verified=false`. No order text, ratio, first-page identity, byte count, SHA-256 or LFS pointer is claimed. Do not use third-party case PDFs.

The ITAT Notice Board / What's New search index shows pronouncement and cause lists uploaded 30-Oct-2026. These are discovery aids only, not individual judgment media.

Official notice board: https://itat.gov.in/judicial/notice_board

### Supreme Court, CESTAT and GSTAT

No new substantive Supreme Court tax judgment PDF was verified. Existing tax-case leads remain queued. CESTAT case-level final-order search remains CAPTCHA-gated; no bypass was attempted. No new substantive GSTAT order PDF was verified.

## Priority LFS pointer audit

Freshly fetched and parsed the three pointer files. Their OIDs and sizes match the live manifest records:

| Document | OID | Size |
|---|---|---:|
| Notification 121/2026 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | 421,278 |
| DGIT(Systems) Notification 3/2026 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | 929,515 |
| Notification 137/2026 | `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b` | 2,070,763 |

All three pointer files use the Git LFS v1 pointer format. The underlying payloads were not downloaded again. These are existing pointer sizes, not new LFS uploads. Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded and were not requeued.

## Collector telemetry and Actions

Latest stored manifest `last_run_summary`: 2026-10-31T22:24:53Z.
- Attempts: 0
- Failures: 0
- New files: 0
- Bytes downloaded/archived: 0/0
- Source cooldown skips: 56
- Manual cooldown skips: 9
- Permission skips: 28
- Item retry cooldown skips: 112

This is stored collector telemetry, not a fresh runner execution.

Latest relevant GitHub Actions runs:
- Manual #581, attempt 2 (rerun accepted after this research commit): https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41248847466 — failed again before visible steps; job 124686588021 has no steps and no logs URL; log retrieval HTTP 404 BlobNotFound.
- Latest scheduled run #578: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41236827345 — failed before visible steps.
- No runner-side discovery, downloader execution or source-host probes occurred.
- Workflow YAML retains cron `21 * * * *` UTC. No schedule-triggered run after #578 appears in the latest 12 runs; cause unknown. The workflow enabled state was not directly verified by the available connector.
- The separate NeuroTrom automation was independently checked and is enabled, hourly, with no end date.

## Metadata corrections retained as pending

Two PDF-supported date corrections remain uncommitted in the manifest:
- DGIT(Systems) Notification 3/2026: issue/effective date 15-Sep-2026; portal listing date 21-Sep-2026.
- Notification 137/2026: issue/publication/effective date 19-Oct-2026.

No PDF, SHA-256, byte count or LFS pointer needs changing. The manifest was not rewritten outside the authoritative collector reconciliation path, to preserve the `updated_at_utc` / `last_run_summary` consistency invariant.

## Historical coverage

Coverage remains incomplete:
- Tracked LFS objects: 2,485.
- Hash-checked files: 80.
- `full_hash=false`.
- Archived-but-unindexed records: 278.

Highest-value gaps:
1. Original as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, particularly 1995–2014.
4. Post-2017 GST Acts, Rules, notifications, circulars and orders.
5. DTAA/TIEA treaties and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. Reconciliation of archived-but-unindexed records and full-hash verification beyond 80 files.

## Persisted research updates

The following blob objects were created for the run's single fast-forward commit:
- Queue: `6be805df3993ebb70fc4faccee2a8eab756f13e9` (798,177 bytes).
- Source registry: `76d9430548f84f77f65ee751a720ebf2cc2cb62b` (includes the failed attempt-2 retry and Notification 138/2026 scope-review lead).
- LATEST: `c35f58352a3d959fe7a6f57cd199f08aa9dffb94`.
- COVERAGE: `2378eb371714dd2c9a76123f1f0c9c27bc578d76`.
- Backfill plan: `e5c6048067770344edc0cc39c4e8005f2fdb6f7c`.

No manifest or LFS media blob was changed. No claim of new PDF ingestion or complete coverage is made.

## Follow-up official publication triage — 2026-11-01T23:17:51Z

### Gazette 277540 — Notification 139/2026 identity lead

The official eGazette search result confirms:
- Gazette ID: `CG-DL-E-30102026-277540`.
- Ministry: Finance.
- Publication date: 30-Oct-2026.
- Subject: “Amendment of the Income tax Rules, 2026”.

This candidate was already present in the queue as `egazette-live-cg-dl-e-30102026-277540-candidate`; no duplicate was added. Its exact official PDF URL is already recorded in the queue: https://egazette.gov.in/WriteReadData/2026/277540.pdf. A direct web open returned “not accessible via this tool”. No binary was retrieved, no first page was parsed, and no byte count/SHA-256/LFS pointer is claimed.

Secondary full-text transcriptions identify the instrument as Notification No. 139/2026, G.S.R. 961(E), dated 30-Oct-2026, introducing Rule 189A and Form 112A under the Income-tax Rules, 2026, with commencement on publication in the Official Gazette. These details remain secondary-only; the candidate stays pending official PDF identity validation. Sources used only for discovery:
- https://taxguru.in/income-tax/income-tax-eighth-amendment-rules-2026-cbdt-prescribes-merger-conditions-registered-non-profit-organisations.html
- https://a2ztaxcorp.net/cbdt-notifies-new-rules-for-merger-of-registered-non-profit-organisations-form-112a-mandatory-5-year-restriction-on-change-of-objects-and-transfer-of-tax-liabilities/
- https://gazettetracker.com/g/CG-DL-E-30102026-277540

### Notification 138/2026 — secondary lead only

Secondary sources report CBDT Notification No. 138/2026, S.O. 5855(E), dated 28-Oct-2026, concerning payments received by the International Rice Research Institute (IRRI) and the non-application of Chapter XIX of the Income-tax Act, 2025 under section 400(1), subject to the stated UN privileges/immunities conditions. The reported commencement is the date of Gazette publication.

No exact official eGazette listing or current Income Tax portal PDF/listing was found in this pass. The legacy `www.incometaxindia.gov.in` URL reported by a secondary page remains under HTTP 403 cooldown until 2026-11-01T14:49:00Z; it was not retried. This lead was added to source-registry `pending_scope_review` only, not the PDF queue. No third-party text or media was archived.

Secondary discovery references:
- https://taxguru.in/income-tax/cbdt-exempts-irri-payments-chapter-xix-income-tax-act-2025.html
- https://thetaxcorp.in/article/cbdt-notification-no-1382026-irri-granted-exemption-from-chapter-xix-tds-and
- https://www.caclubindia.com/notice_circulars/cbdt-notification-dated-28-october-2026-tax-exemption-for-payments-received-by-irri-11664.asp

**Follow-up delta:** one existing official Gazette candidate re-triaged; one secondary-only notification lead added to scope review; no new queue entry, no new verified PDF, and no new LFS bytes. Queue remains 278 unique candidates.

