# NeuroTrom live-first source and runner audit — 20-Nov-2026 05:11 UTC

## Window and result

- Rechecked live `main` metadata after the persisted portal-discovery checkpoint at **2026-11-20T04:19:58Z**.
- **New official publications first published in this window:** 0 verified.
- **New queue candidates:** 0 verified.
- **New verified PDF binaries:** 0.
- **Actual LFS payload bytes added:** 0.
- **Collector download attempts / document-level failures:** 0 / 0. The latest observed Actions job did not execute any workflow steps.

This is a bounded discovery check, not a complete Gazette catalogue sweep.

## Official-source findings

### Existing Gazette candidate 278059 — identity enriched, not archived

The official eGazette PDF text layer is now readable for:

- Gazette ID: `CG-DL-E-19112026-278059`
- Official PDF URL: https://egazette.gov.in/WriteReadData/2026/278059.pdf
- Publication/instrument date: **19-Nov-2026**
- Instrument: **CBDT Notification No. 146/2026, S.O. 6292(E)**.
- Subject: notification under section 10(46) of the Income-tax Act, 1961, read with the repeal/savings provisions in section 536(2) of the Income-tax Act, 2025, for the Kerala Abkari Workers Welfare Fund Board.
- Specified income: employer/employee contributions and bank-deposit interest.
- Application period: FY 2024-25 and FY 2025-26, corresponding to AY 2025-26 and AY 2026-27. The Gazette explanatory memorandum describes retrospective effect from the year of application before the Board/Income-tax Department.
- Priority: entity-specific exemption; lower than general legislation, Rules, circulars and broadly applicable notifications.

This Gazette ID was already present as an index-only candidate in the prior queue/report, so it is **not counted as a new publication or a new queue item**. The official PDF text extraction establishes document identity, but no raw PDF binary was obtained in this run. The `%PDF-` signature, parsed binary first page, final redirect URL, actual byte count, SHA-256, LFS pointer and item-specific reproduction basis remain unverified. **Do not mark archived or move to verified media status.**

Gazette IDs 278062, 278058 and 278035 remain unclassified/metadata-only in the absence of accessible identity-bearing binary text in this check.

### Other official listings

- Income Tax e-Filing Latest News: the latest dated statutory cards still surfaced were Notification 141/2026 (dated 04-Nov-2026, displayed 06-Nov) and Notification 139/2026 (dated 30-Oct-2026, displayed 03-Nov). No later dated direct-tax instrument was surfaced.
- CBIC Tax Information Portal: the search result still showed 10/2026-Central Tax (Rate), dated 28-Oct-2026. Opening the portal returned 502/timeout; no later CBIC instrument was verified.
- GST Council: the latest substantive press release surfaced remains the 57th Meeting recommendations dated 08-Oct-2026. These recommendations are nonbinding until implemented through operative legal instruments.
- Supreme Court Latest Orders: the surfaced latest tax/revenue-related listings were uploaded on 19-Nov-2026; no 20-Nov substantive tax order body was identified. Listing metadata is not a judgment body.
- ITAT: the official site lists 20-Nov cause/pronouncement lists uploaded 19-Nov. These are lists, not signed individual orders, and are not counted as substantive judgments.
- MEA treaty database was not accessible in the web reader; no new protocol was verified.

## Live repository state observed

Latest commit on `main` at the time of this check:

- Main SHA: `32ec497dd5258b89be12bd638fa33c04b36e9171`
- Commit: https://github.com/harshyadavv2456/NeuroTrom-legal/commit/32ec497dd5258b89be12bd638fa33c04b36e9171

Live file blob SHAs fetched from `main`:

- `research/download-queue.json`: `07db84ad63009389056f9f3b2a4b45b54043b28e`
- `research/download-manifest.json`: `acafbfe61bd1913aafa4ea57ee1de1e5fd4770be`
- `research/source-registry.json`: `e31f6e207f5636cdde82376f8b139c5f5766ab60`
- `research/COVERAGE.md`: `7162d0494458c0cf77256547b0db3514adac95d2`
- `research/backfill-plan.md`: `b92be13ecb4ce63dda2efef93f9e89f15ccfd53c`
- `research/LATEST.md`: `78f9246c52038e67c01fae6af1aa60e5511c48f2`

The large queue and manifest JSON contents were returned empty by the connected file reader, so their records could not be independently re-parsed here. The most recent persisted coverage checkpoint (20-Nov-2026 01:04:19Z), together with the subsequent main-branch commit diff (which changed queue/manifest timestamps and run-summary metadata but no document records), reports:

- Queue: **1,015 records; 1,015 unique IDs; 0 duplicate IDs**; 370 direct PDF URLs; 103 candidate URLs (98 candidate-only); 547 without either URL.
- Manifest: **2,716 records; 2,714 unique IDs; 2 duplicate IDs; 2,715 downloaded; 1 pending identity verification**; **1,820,669,294 declared bytes** (1,819,847,426 downloaded-status bytes; 821,868 pending).
- Last recorded tree crosswalk: 2,726 PDF paths; 2,459 LFS pointer-text files (322,272 Git-tree bytes); 267 ordinary Git PDFs (258,143,183 bytes); 21 unmatched pointers; 0 manifest paths missing from tree. Manifest-declared bytes on pointer paths: 1,557,260,311. These are not fresh LFS payload hashes.
- A recursive current-tree enumeration and archive-wide LFS payload re-hash were not available through the connected GitHub reader in this run.

### Protected notifications

Fetched both current `main` LFS pointer files directly:

- CBDT Notification 121/2026: OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size **421,278** bytes.
- DGIT(Systems) Notification 3 of 2026 / Form 98: OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size **929,515** bytes.

The latest manifest checkpoint records both as downloaded, and their current pointer OIDs/sizes match. Neither was requeued. This is a pointer/manifest continuity check, not a fresh payload download or first-page revalidation.

## Actions and source blockers

- Workflow `.github/workflows/ingest-official-pdfs.yml` remains scheduled hourly at `21 * * * *` UTC. It performs live-source discovery before queue ingestion and retains strict TLS verification.
- Actions run [#982](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44626585143): latest observed job ID `136056239749`, conclusion `failure`, **0 steps**. Log retrieval returned 404 `BlobNotFound`. The two previously inspected attempts also failed before runner allocation with `runner_id=0` and zero steps. No collector, source probe, PDF validation, LFS transfer or commit step ran.
- Web-reader surfaces that responded: Income Tax e-Filing, Supreme Court Latest Orders, ITAT, GST Council, and eGazette PDF text extraction for Gazette 278059. These are not Actions-runner connectivity tests.
- Web-reader failures: CBIC Tax Information Portal 502/timeout; eGazette homepage timeout; direct opens for 278062 and 278058 inaccessible; MEA treaty page inaccessible. The 278059 PDF text extraction does not prove raw binary access.
- Respect the existing `www.incometaxindia.gov.in` HTTP 403 cooldown through **2026-11-20T19:43:12Z**. Do not retry before expiry. Prior eGazette runner TLS certificate-verification failures remain unresolved; do not weaken TLS.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment, commencement and savings history.
2. Original Income-tax Rules, 1962 (S.O. 969(E), 26-Mar-1962), version cut-offs, amending notifications and corrigenda.
3. Finance Acts, Bills and memoranda by year, including unresolved 2009–2014 coverage; keep Bills/memoranda separate from enacted law.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 commencement, transitional provisions, amendments, forms, schemas and validation versions.
5. CGST/IGST/UTGST and Compensation Acts, amendments, Rules and CBIC notifications/circulars/orders from 2017 onward.
6. DTAA/TIEA/MoU texts and protocols with signature, entry-into-force and effective dates distinguished.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; listings and cause lists do not close this gap.
8. Reconcile the 21 unmatched LFS pointers and complete an archive-wide payload re-download/re-hash.

**Coverage remains incomplete.** No PDF media was added in this run. No queue or manifest record was changed. The new 278059 identity evidence is recorded here for the next runner-backed queue reconciliation; it must remain pending media verification.
