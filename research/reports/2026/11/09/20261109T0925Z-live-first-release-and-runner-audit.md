# Live-first release and runner audit — 9 November 2026, 09:25 UTC

## Executive delta

- **New official tax-law releases confirmed since the 08:43:42 UTC queue discovery checkpoint:** 0.
- **New queue IDs:** 0. The 50-page runner-side discovery summary at 08:43:42 UTC recorded 0 new candidates and enriched 2 existing records.
- **New verified PDFs / actual LFS payload bytes added:** **0 / 0**.
- **Collector attempts / retrieval failures in the current manifest run:** **0 / 0**. The manifest refresh at 08:44:12 UTC attempted no entries; it is not a successful media-ingestion run.
- **Actions:** the latest manual run (#908) and latest scheduled run (#903) failed before any visible job step. Job logs return 404 `BlobNotFound`; the underlying runner failure is not exposed. No collector or runner-side source probe executed.
- Coverage remains incomplete. No historical catalogue gap is closed in this check.

## Live main state at audit start

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main commit: `2bfb6a33b74e533c4516087c040e001e3436e514` (committed 08:47:00 UTC).
- Recursive tree: `75799e5381e2c8bbeb2f871bf8e1261a3e4e887b`; 4,269 entries; not truncated.
- Live blob SHAs:
  - `research/download-queue.json`: `8ada4af20e2e56dac76646c1d85438cde2817ca5`
  - `research/download-manifest.json`: `4231c25f0c6491fa74d9eb40c4b82cbd53fe81cb`
  - `research/source-registry.json`: `6bcf7ab93c499c10a9427a4240f692154a882f37`
  - `research/COVERAGE.md`: `cfefa7eed345d6c57a5257c4f26f6e7420937634`
  - `research/backfill-plan.md`: `42b6bfe064b34d762caddaccec7e8fb624ba71ab`
  - `research/LATEST.md`: `19ca6c4dbb6c601038f9ff5d6a159fd3803addd6`
  - `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`
  - `scripts/ingest_official_pdfs.py`: `bedac706e0372bad5888121b642f1d094cd56bb2`

## Queue and manifest

- Queue: **886 records, 886 unique IDs, 0 duplicate IDs**; 336 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 497 with neither a direct nor candidate PDF URL. Queue size: 3,951,637 UTF-8 bytes.
- Latest portal discovery metadata (08:43:42 UTC): 50 pages checked; 0 new candidates; 2 existing candidates enriched; 4 index failures, all on GSTAT endpoints with `SSLV3_ALERT_HANDSHAKE_FAILURE`. The Income Tax India headless API was not checked because its existing cooldown remains active.
- Manifest (08:44:12 UTC): **2,708 records**; 2,707 `downloaded`; 1 `pending_identity_verification`; 2,697 PDF records. Total declared bytes: **1,816,515,074**; PDF-path declared bytes: **1,811,249,274**.
- The 08:44:12 UTC manifest summary records 0 attempted entries, 0 new files, 0 downloaded/archived bytes, 0 failures, 762 permission skips, 15 per-item cooldown skips, and one manual source-cooldown host (`www.incometaxindia.gov.in`, until 17:51:15 UTC after 11 HTTP 403 responses). These are current manifest declarations, not evidence of an ingestion run.
- Tree/media crosswalk: 2,718 PDF paths; 2,451 LFS pointer files (321,223 bytes of pointer text); 2,430 manifest-matched LFS pointers; 21 unmanifested pointers; 267 ordinary-Git PDFs totalling 258,143,183 bytes. Manifest-matched pointers declare 1,553,106,091 bytes of LFS payload.
- Of the 21 unmanifested pointers, one is the official Finance Act 2025 Gazette path (OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`, pointer size 1,280,178 bytes); the other 20 are sample/tutorial/synthetic PDFs. The Finance Act 2025 pointer payload has not been materialized and identity-verified. The 267 ordinary-Git PDFs still require migration only through an authorized Git LFS workflow. A full LFS payload/hash/first-page audit is not complete.

## Protected notification checks

- **CBDT Notification 121/2026:** live manifest status `downloaded`; 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; `%PDF-` signature and first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)” recorded; current tree pointer OID and size match.
- **DGIT(Systems) Notification 3 of 2026:** live manifest status `downloaded`; 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; `%PDF-` signature and first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98” recorded; current tree pointer OID and size match.
- Both media-verification records are dated 1 November 2026 23:17:11 UTC. Their payloads were not re-materialized in this audit, but the live manifest and current LFS pointer text agree. Neither item is in the live queue. **Do not requeue either unless a future actual-media audit proves its existing record invalid.**

## Fresh official release discovery

The following official listings were checked. No new binding instrument, substantive judgment body, or separately dated guidance document was confirmed after the 08:43 UTC checkpoint.

- Income Tax Department/e-Filing: the latest dated “Latest Updates” entry is 6 November 2026, Notification 141/2026 (dated 4 November); the preceding dated item is Notification 139/2026 (30 October). Both are already represented in the manifest. The homepage also surfaces FADS 2026 Form 3 availability and the integrated payment module, but those are undated portal notices, not new enacted instruments. The FADS FAQ/user-manual records are already queued.
- CBIC-GST homepage: visible HSNS Cess Notifications 01–03/2026 and Advisory 09/2026 are already represented; no newer dated instrument was confirmed.
- GST Council: the press-release listing still shows the 57th Meeting recommendations dated 8 October 2026 as its latest release. The 47-page FAQ on those recommendations is nonbinding explanatory guidance and is already queued; it must not be classified as enacted law.
- DGTR/SETU: the listing shows 8 November, 7 November and 6 November items already represented in the queue. AD/OI/063/2026 displays a future publication date of 12 November 2026; do not treat it as published on 9 November or ingest it early.
- Supreme Court: latest visible orders are dated 6 November and uploaded 8 November; the visible list did not show a tax order. The latest-judgments page returned “No Documents found.”
- Delhi High Court: the official homepage reports an update on 9 November. The 6 November CUSAA 132/2022 judgment is already queued but is on a written-permission hold for reproduction. A 16 November pronouncement is future-dated and is not a judgment body yet.
- CESTAT: official homepage and order-search pages respond, but daily/final-order search forms require CAPTCHA; no new individual tax order body was verified.
- ITAT, GSTAT, eGazette and the CBIC Tax Information Portal: direct web opens timed out in this audit. GSTAT runner history records TLS handshake failures; eGazette runner history records `SSL: CERTIFICATE_VERIFY_FAILED`; CBIC Tax Information Portal runner history records certificate-verification failure. No TLS bypass was used.
- India Code: the old `indiacode.nic.in` site announces migration to `indiacode.gov.in`; the new-domain item route was not accessible through this audit's web fetch. The official India Code Finance Act 2010 result is only a partial excerpt (sections 78–82); CBDT Circular 1/2011 is explanatory guidance, not the enacted Finance Act. Neither closes the original Finance Act 2010 media gap.

## Runner and workflow status

- Workflow YAML still declares `cron: '21 * * * *'` and runs eGazette/portal discovery before queue processing, then Supreme Court/Gazette discovery, metadata reconciliation, priority LFS checks, and `scripts/ingest_official_pdfs.py`. Strict TLS remains enabled in the downloader.
- Latest manual Actions run: [#908](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42587435260), created 08:38:35 UTC, failed 08:38:39 UTC. Its only job has no visible steps; log retrieval returns 404 `BlobNotFound`.
- Latest scheduled Actions run: [#903](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42552435234), created 02:42:53 UTC, failed with no visible steps; log retrieval returns 404 `BlobNotFound`. No later scheduled event appeared in the current schedule-filtered run listing. The workflow's enabled-state API field was not directly available, so enabled state is not asserted from YAML alone.
- No runner-side host reachability test or collector execution occurred. The precise underlying GitHub runner/job failure is not exposed by the available job details. Do not interpret the Actions conclusion as a document-retrieval failure or as successful ingestion.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history; the accessible India Code text remains a partial amended extract, not the original Act.
2. Original enacted central Finance Acts 2009–2014 (six tracked candidates, including Finance Act 2010); partial excerpts and explanatory circulars are not substitutes for complete Acts. Keep Bills and memoranda separate.
3. Income-tax Rules 1962/2026, amending notifications, corrigenda, annual forms, instructions, FAQs, schemas and validation rules.
4. CGST/IGST/UTGST/Compensation Acts and amendments; year-wise CBIC Rules, notifications, circulars and orders.
5. DTAA/TIEA/MoU protocols, Indian notification counterparts, versions and effective dates, subject to source reproduction terms.
6. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions. Current blockers include DHC reproduction permission, ITAT timeout, CESTAT CAPTCHA, GSTAT TLS handshake failures and older NAA/GSTAT catalogue reconciliation.
7. Resolve the unmanifested official Finance Act 2025 LFS pointer; audit all LFS payload hashes/first pages; migrate 267 ordinary-Git PDFs only through authorized Git LFS.

**Coverage is not complete.** No catalogue-by-subject-and-year reconciliation is established by this run.
