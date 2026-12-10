# Live-first tax-law discovery and Actions runner retry — 16 November 2026

## Run boundary and live repository state

- Research check: approximately 2026-11-16 22:06 UTC / 2026-11-17 03:36 IST.
- Run-start `main` commit: `14976fb4093dd034ba90f9f3e90c7ec8b42d949b`.
- Run-start Git tree: `5de05c29192cebe6d75c8e0c35bd4bb717406c94`.
- Queue blob: `0b256ec8bb29eb7562f74eed3efc26abb6cd9eac` (4,144,984 bytes).
- Manifest blob: `f887388d78c92e88edf6e2515435dd77c30c5dec` (5,299,494 bytes).
- Source registry blob: `2f7b4657241a80d8d7f953ad73fb3cd1397acc78`.
- Coverage blob: `057940cad376463f26d97238970372c8b5c01aff`.
- Backfill plan blob: `2cef18a12bd098af8d0274e9f8b308c559ee941d`.
- Latest checkpoint blob: `f42ede80fcea1cd0e274a5ec8581dc4859810832`.
- Workflow blob: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`.
- eGazette discovery script blob: `2c508f3efde5fa80bd6f1a1bb3c57998a768e237`.
- Ingestion script blob: `199b7b4003446c9684de2db2365bb1f5f6c2adf3`.

The queue and manifest are large live blobs. The authenticated file reader returned their current blob SHAs and sizes but no file content, so they were not rewritten from a partial/stale snapshot. The latest committed manifest/queue checkpoint confirms the document inventories remained unchanged in commit `14976fb`.

## New-release discovery first

Official eGazette homepage: https://egazette.gov.in/

Two additional 16-Nov-2026 Ministry of Finance listing leads are now visible on the official eGazette homepage:

1. Gazette ID `CG-DL-E-16112026-277959` — “Central Excise Notifications”. This is a tax-relevant catalogue subject, but the exact notification number(s), statutory text, effective date, direct PDF URL, final URL and first-page identity remain unverified.
2. Gazette ID `CG-DL-E-16112026-277958` — “Appointment of Common Adjudication Authority”. The index title alone does not establish the governing statute or tax relevance; keep it as an unclassified scope-review lead until the official PDF is inspected.

The official index exposes the issue date (16-Nov-2026), not an exact posting timestamp. Therefore these are **newly surfaced official catalogue leads**, but it cannot be proven from the index alone that they were posted after the previous 18:12 UTC check. They are not counted as verified tax-law instruments or verified PDF media.

Previously surfaced Gazette ID `CG-DL-E-16112026-277953` remains a known candidate and was not treated as new or requeued. The 16-Nov weekly issues `CG-DL-W-16112026-277932` and `277933` remain multi-ministry/multi-subject containers; their contents are not classified from the index title.

No direct official PDF binary was obtained for 277958 or 277959. The eGazette index is readable through the research search layer, but direct PDF access is unavailable in this run. No guessed URL was stored, no binary was archived, and no legal effect/effective date was inferred.

Other official discovery checks:

- Income-tax e-Filing latest-news page: https://www.incometax.gov.in/iec/foportal/latest-news — Notification 141/2026 (issued 04-Nov, listed 06-Nov) remains the newest visible statutory update; no later item surfaced.
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/ — latest visible update remains 28-Oct-2026; no later notification/circular was verified from this catalogue.
- GST Council: https://gstcouncil.gov.in/ — the 57th-meeting recommendations remain the latest visible substantive set; recommendations remain nonbinding until implemented by an operative instrument.
- Supreme Court latest orders: https://www.sci.gov.in/latest-orders/ — the 16-Nov tax-related case listings were already surfaced before the previous checkpoint. The individual `view-pdf` route is an HTML viewer; no standalone signed order PDF or new substantive holding was verified.
- ITAT, CESTAT and GSTAT: no new substantive signed decision PDF was verified. Cause/pronouncement lists, display boards and e-Journal landing metadata are not treated as decision media.

## Queue and manifest — unchanged

- Queue: **941 entries / 941 unique IDs / 0 duplicates** (last reconciled live checkpoint; current main commit changed queue metadata only, not document records).
- Manifest: **2,714 records / 2,712 unique document IDs / 2,713 downloaded-status records / 1 pending identity**.
- Manifest-declared bytes: **1,819,848,171 bytes**. This is a manifest declaration, not a fresh payload rehash.
- Latest committed collector summary: 2026-11-16T18:31:26Z; 941 queued, 0 attempted, 941 remaining. It records 8 source-cooldown skips, 8 manual cooldown skips and 823 permission skips.
- No new candidate ID was persisted to the authoritative queue in this run. The collector runner did not start, and the 4.1 MB queue blob could not be safely read/replaced through the available file reader. The next successful workflow run must re-fetch live queue/manifest state and let the idempotent official discovery step merge these listing leads.

## PDF and Git LFS accounting

- PDF paths in the live Git tree: **2,724**.
- LFS pointer-text files: **2,457** (322,010 Git-stored pointer-text bytes).
- Ordinary Git PDF blobs: **267 files / 258,143,183 Git-stored bytes**.
- Last documented pointer-to-manifest crosswalk: **2,436 matched pointers / 21 unmatched pointers**.
- Matched pointer-declared payload total: **1,556,439,188 bytes**; this is pointer metadata, not a fresh payload download or rehash.
- New PDFs verified this run: **0**.
- Actual LFS payload bytes added this run: **0**.

Protected items were re-fetched from the live main tree and remain unchanged:

- Notification 121/2026 pointer: 421,278 bytes; SHA-256/OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026 pointer: 929,515 bytes; SHA-256/OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Both pointers still match the previously verified manifest records. Their underlying LFS payloads were not re-downloaded or rehashed in this run. Neither item was requeued.

## Workflow and source blockers

The authoritative workflow still declares `cron: '21 * * * *'` and runs eGazette discovery, official-portal discovery, Supreme Court tax-order discovery, Gazette backfill, metadata reconciliation, then PDF ingestion. The ingestion script retains verified TLS, PDF signature checks, first-page identity checks, final-URL capture, SHA-256 calculation and permission/cooldown guards.

- Latest Actions run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43930379265 — manual dispatch, attempt 2, failed before runner allocation.
- Job `133647792327` had no steps and no runner logs; log retrieval returned 404 `BlobNotFound`. This is a workflow/runner startup failure, not a collector download failure.
- Previous scheduled run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43859119010 — attempt 5 also failed before runner allocation; job had no steps and log retrieval returned 404.
- The Actions run list showed no newer scheduled event after the 11:35 UTC 16-Nov scheduled run. The workflow YAML still declares the hourly cron, but the workflow's enabled state could not be independently confirmed through the available read endpoint.
- Collector download attempts observed in this run: **0**. Collector failures: **not measurable because the collector did not execute**. Do not report this as a successful zero-failure ingestion run.

Last recorded runner-side source status:

- `egazette.gov.in`: prior DNS resolution failure; earlier `SSL: CERTIFICATE_VERIFY_FAILED` also remains documented. Its recorded cooldown expired at 18:54:43 UTC on 16-Nov, but no runner was available for a fresh probe.
- `www.incometaxindia.gov.in`: manual cooldown remains active until 2026-11-17T17:56:55Z after 11 HTTP 403 failures. Do not retry before expiry.
- `www.sci.gov.in`: recent item-level retry cooldowns remain documented; current viewer HTML does not establish a direct PDF endpoint.
- No runner-side host reachability test was possible in the failed Actions attempts. Browser/search-layer access to official listing pages is not reported as runner success.

TLS verification was not disabled. No third-party mirror was used as an archive source.

## Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act, 1961 and complete amendment history; Income-tax Act, 2025 commencement and amendment history.
2. Finance Acts, Finance Bills, memoranda and explanatory documents by year, kept distinct from enacted law.
3. Income-tax Rules, 1962 and 2026, including amending notifications, corrigenda, annual forms and validation/schema versions.
4. CGST/IGST/UTGST and Compensation Acts and post-2017 amendments; Rules; CBIC notifications, circulars and orders.
5. DTAA/TIEA/MoU treaty texts and protocols with signature, entry-into-force and effective dates.
6. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders with official binary PDFs and identity validation.
7. Reconcile the 21 unmatched LFS pointers and the one pending manifest identity record.

Historical backfill did not advance in this run because the Actions runner never started. No coverage-completeness claim is made.

## Next run priorities

1. Re-fetch live main tree, queue and manifest; do not use this report's blob SHAs as future write preconditions.
2. Run official eGazette discovery first and idempotently triage 277958/277959; preserve them as metadata-only until direct official PDFs and first-page identities are verified.
3. Continue Income Tax e-Filing, CBIC, GST Council and official court/tribunal discovery without waiting for historical backfill.
4. Respect the active `www.incometaxindia.gov.in` cooldown; do not retry it until expiry.
5. After new-release triage, use remaining runner capacity for historical backfill and the LFS pointer reconciliation.

No completeness or archival-success claim is made.
