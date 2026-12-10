# NeuroTrom live-first official-source sweep — 22-Nov-2026 20:13 IST

## Executive delta

- **New in-scope official releases since the 19:35 IST checkpoint:** 0 verified.
- **New queue IDs:** 0. **New verified PDF binaries:** 0. **Actual LFS payload bytes added:** 0.
- **Collector attempts / document-level retrieval failures:** 0 / 0. The GitHub Actions jobs did not create any steps, so discovery, queue processing, PDF validation and LFS upload did not execute.
- The only new work in this checkpoint is a fresh read-only reconciliation of the live tree, queue and manifest, plus a retry of the failed scheduled and push-triggered Actions jobs.

## Live repository state

Repository: [harshyadavv2456/NeuroTrom-legal](https://github.com/harshyadavv2456/NeuroTrom-legal)

- Main SHA at the start of this checkpoint: `a13e30620fb44d5036a99ab4e75ccb77c11ebf62` (2026-11-22 14:28:47Z).
- Recursive tree: 4,463 entries; 2,726 PDF paths. Of those, 2,459 are pointer-sized Git LFS entries and 267 are ordinary Git PDF blobs. Pointer-file byte sizes are not LFS payload byte sizes.
- Queue blob: `5182bb000bbb5fd08c61481227bd74959fdf5817` (4,512,039 bytes); 1,022 records / 1,022 unique IDs. Queue timestamp: 2026-11-21T09:34:44Z. Latest publication date represented is 2026-11-20; no 21- or 22-Nov publication is present.
- Manifest blob: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes); 2,716 records / 2,714 unique IDs / 2 duplicate IDs; 2,715 marked downloaded and 1 pending identity verification. Manifest timestamp: 2026-11-21T09:35:15Z.
- Manifest-declared bytes: **1,820,669,294** total; **1,819,847,426** marked downloaded; **821,868** pending. These are manifest claims, not a fresh archive-wide payload rehash.
- The one pending manifest item is the Titanium Dioxide ADD Gazette candidate (277401), 821,868 declared bytes, SHA-256 `0dc239f8…`; first-page identity remains pending.
- Two duplicate legacy IDs remain: `tree-5a319ea84870e380` and `tree-62e34ef5e8c82fcd`. Each pair has identical SHA-256 and byte count but different archive paths; retain until the legacy-path reconciliation is completed.
- The persisted `last_run_summary` is stale (2026-11-21T09:35:15Z): 1,022 queued, 0 attempted, 0 new files, 0 bytes archived, 0 failures and 890 permission skips. Do not treat this as current-run metrics.

## New-release discovery and triage

### Income Tax Department / CBDT

The official e-Filing Latest News page responded. Its latest dated statutory item remains Notification 141/2026 (instrument date 04-Nov, posted 06-Nov), followed by Notification 139/2026 (instrument date 30-Oct, posted 03-Nov). The 27-Oct Seventh Amendment Rules item is explicitly a proposal, not enacted law. No new CBDT publication was verified in this checkpoint.

### eGazette

The official Recent Extraordinary Gazettes listing shows the latest Ministry of Finance row dated 19-Nov-2026 as a Tariff Value Notification, Gazette ID `CG-DL-E-19112026-278058`. The queue already contains this as an identity-pending candidate; no direct PDF URL or exact instrument identity is recorded.

Other 19-Nov candidates already in the queue:
- `CG-DL-E-19112026-278064`: CBDT Notification 148/2026, S.O. 6290(E), Sakhalin-1 Unincorporated Joint Venture; the candidate has an official PDF URL but remains `terms_review_pending` and has no raw-binary validation.
- `CG-DL-E-19112026-278059`: income-tax transitional-notification candidate; exact instrument and media unresolved.
- `CG-DL-E-19112026-278062`: income-tax Schedule III candidate; exact instrument and media unresolved.

The 18-Nov candidate `CG-DL-E-18112026-278035` was previously text-identified from the official PDF as Corrigenda G.S.R. 1001(E) to the CGST (Amendment) Rules, 2026 (parent G.S.R. 919(E), dated 26-Oct). It is a carry-forward, not a new publication. The live queue still has blank `pdf_url`, `official_pdf_url_resolved=false` and `instrument_identity_verified=false`; the enrichment code is present in main but has not executed. A direct web-reader attempt to the official PDF returned 502. No raw binary, final URL, %PDF- signature, byte count or SHA-256 was verified. Keep it pending and `terms_review_pending`; do not claim archival.

### CBIC / GST

The CBIC Tax Information Portal's latest visible notification batch remains dated 28-Oct-2026: 10/2026-Central Tax (Rate), 10/2026-Integrated Tax (Rate), 10/2026-Union Territory Tax (Rate), and 09/2026-Central Tax (Rate). No later CBIC tax notification was verified.

The CBIC-GST homepage's What's New list includes Notification No. 03/2026-HSNS Cess. The official PDF identifies it as G.S.R. 381(E), dated 20-May-2026, the Health Security se National Security Cess (Second Amendment) Rules, 2026, effective on Gazette publication. This is a historical cross-check, not a new release: the live manifest already marks it downloaded (578,866 bytes; SHA-256 `062a8542511a587b2c778af42ac3955591b83365c5834da095273375edb90cd7`). No payload rehash was performed in this checkpoint.

### Courts and tribunals

- Supreme Court: the latest visible tax/revenue order listings are dated 20-Nov and uploaded 21-Nov. They remain listing-level candidates; no new signed substantive order body or PDF was verified.
- ITAT: the latest What's New entry is Mumbai WebEx details uploaded 21-Nov; 20-Nov items are pronouncement/cause lists, not signed individual decisions.
- GSTAT: the public E-Journal announcement reports decisions only through 31-Aug-2026; the public orders listing currently returns no records.
- CESTAT: the official homepage reports last updated 14-Oct-2026; no new substantive decision body was retrieved.
- MEA Indian Treaties Database: the public page reports last updated 10-Mar-2025; no new treaty/protocol release surfaced.

## Priority documents that remain pending

1. `CG-DL-E-18112026-278035` / G.S.R. 1001(E) CGST corrigendum — official text identity known from the prior source check, but live queue enrichment, rights review and raw binary validation remain incomplete.
2. `CG-DL-E-19112026-278064` / CBDT Notification 148/2026 — official URL is queued, but terms review and binary identity verification remain pending.
3. `CG-DL-E-19112026-278058` — Ministry of Finance tariff-value listing; exact instrument and PDF unresolved.
4. `CG-DL-E-19112026-278059` and `278062` — income-tax candidates with unresolved instrument identity/media.
5. 20-Nov DGTR trade-remedy documents and recent court listings remain permission-gated or listing-only; do not treat cause lists as substantive judgments.

## Protected notifications: do not requeue

- CBDT Notification 121/2026: manifest status `downloaded`; 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The live Git LFS pointer OID and size match the manifest.
- DGIT(Systems) Notification 3 of 2026: manifest status `downloaded`; 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The live Git LFS pointer OID and size match the manifest.
- Both records retain prior binary-verification metadata dated 2026-11-01. Their payloads were not materialized or rehashed in this checkpoint. Neither was requeued.

## Actions and runner blockers

The authoritative workflow remains configured in `.github/workflows/ingest-official-pdfs.yml` with cron `21 * * * *` (hourly at minute 21 UTC), `workflow_dispatch`, and strict-TLS discovery before queue ingestion.

- Scheduled run [#999](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44996193190), attempt 5: failed at 14:43:07Z. Job 137244574045 has **zero steps**; log retrieval returns 404 `BlobNotFound`.
- Push-triggered run [#1003](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45033030141), attempt 2: failed at 14:39:42Z. Job 137243632731 has **zero steps**; log retrieval returns 404 `BlobNotFound`.
- Both failures occurred before the first workflow step. No runner-side host probes, tests, discovery scripts, collector attempts, PDF validations, manifest updates or LFS uploads occurred. The exact infrastructure cause is not exposed by the missing job-log blobs.
- eGazette's earlier runner-side `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved because no workflow step ran. TLS verification was not weakened.
- The legacy `www.incometaxindia.gov.in` manual cooldown expired at 2026-11-22T05:11:04Z; its expired record remains in the queue and should be cleared by the next collector run. No retry was made here.

## Historical coverage remains incomplete

Highest-value gaps:
1. Original/as-enacted Income-tax Act, 1961 and full amendment, commencement and savings chain.
2. Original Income-tax Rules, 1962 (including S.O. 969(E)) and year-wise amendments/corrigenda.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014, kept separately by legal status.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 commencement/transition and amendment history.
5. CGST, IGST, UTGST and Compensation Acts, post-2017 amendments, Rules and CBIC notifications/circulars/orders/corrigenda.
6. DTAA/TIEA/MoU texts and protocols with signature, entry-into-force and effective dates distinguished.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; listings and cause lists do not close this gap.
8. Reconcile 21 unmatched LFS pointers, the unmanifested Finance Act 2025 pointer, pending Titanium Dioxide 277401 identity, 278 unindexed archived documents and the two duplicate legacy manifest IDs.

**Coverage is not complete.** No new PDF was archived in this checkpoint, and no subject/year family is reconciled.

## Evidence links

- [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news)
- [eGazette Recent Extraordinary Gazettes](https://egazette.gov.in/)
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/)
- [CBIC-GST What's New](https://cbic-gst.gov.in/)
- [Supreme Court latest orders](https://www.sci.gov.in/latest-orders/)
- [ITAT What's New](https://itat.gov.in/page/whatsnew)
- [GSTAT orders](https://gstat.gov.in/orders)
- [CESTAT](https://cestat.gov.in/)
- [MEA Indian Treaties Database](https://www.mea.gov.in/treaty.htm)
