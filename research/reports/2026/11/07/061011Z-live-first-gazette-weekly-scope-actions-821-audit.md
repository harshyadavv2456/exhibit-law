# NeuroTrom live-first run — 7 November 2026, 11:40 IST

Checked at 2026-11-07T06:10:11Z against live `main`.

## Live repository snapshot

- Main commit: `b83e91cd425631685a5f854324b6506fe6bbb515`
- Main tree: `679e151f1d330287afd10c4886cec43669328ade`
- `research/download-queue.json`: blob `3f7680fe6abe9ae26e12237635bc98bfb6aa156f`
- `research/download-manifest.json`: blob `f162696ed4a3d740bcae57a3402b45d4f2e9a061`
- `research/source-registry.json`: blob `af6a3ce9762840dbd183f0fc82defce3b30280d9`
- `research/LATEST.md`: blob `c8fd0d09a201365cde2e4c18e5daaa8c74e5356f`
- `research/COVERAGE.md`: blob `8d177b54b6f01ae6db628f5aff539eda5611b4cd`
- `research/backfill-plan.md`: blob `f74e8f7f0fe716331a7078349b5ae207e70f25b7`
- `.github/workflows/ingest-official-pdfs.yml`: blob `61c0968cde5001f7bba0e2ddeae02926a46642f3`

## New-release discovery

No new, previously unrepresented statutory tax instrument or substantive tax judgment was confirmed in this check.

### Income Tax Department / CBDT

The official e-Filing Latest Updates page still lists:

- Notification 141/2026, dated 4 November, portal publication 6 November, effective 1 April 2026. It concerns TDS exemption for qualifying dividends between IFSC aircraft-leasing units subject to Form 1(N). Its queue record is already present; official PDF text identity is confirmed, but runner-side binary/LFS validation remains pending. Retry is not eligible before 2026-11-07T08:46:29Z.
- Notification 139/2026, dated 30 October and published 3 November, is already archived and remains in the manifest.

The homepage also advertises Form 3 under FADS 2026 as available online. The existing Form 3 user-manual candidate and FADS guidance-pack candidate are already queued; no duplicate was added. The new Integrated Payment Module announcement is an operational portal feature, not a new legal instrument.

Official source: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC / CBIC-GST / GSTN

The runner's CBIC-GST sitemap, homepage and HSNS advisory page responded; no new candidate was found. Existing 2026 Central/Integrated/UT Tax (Rate) notifications, including the 27 October batch (Nos. 06–10/2026), remain queued. The related CBIC circular candidates 257–266 also remain represented. They were not treated as newly discovered in this run.

The CBIC Tax Information Portal PDF viewer remains a retrieval/rights blocker: the runner has not established a reusable reproduction licence for these records, and prior strict-TLS/HTTP retrieval problems remain. No CBIC PDF was downloaded.

GSTN Advisory candidates 681–687 remain metadata-only; their primary detail pages have not been reliably retrieved. No later advisory number was confirmed.

### GST Council

The official press-release catalogue still shows the 57th GST Council meeting material dated 8 October 2026 as the latest substantive release. Recommendations remain nonbinding until implemented through the relevant statutory instrument. No new release was identified.

Official source: https://www.gstcouncil.gov.in/press-release

### eGazette

Actions #821's strict-TLS eGazette listing check succeeded. The dedicated live-discovery script added zero new tax-law candidates.

The historical Gazette issue expander added three new issue-level scope-review records dated 7 November:

| Gazette ID | Displayed catalogue size | PDF URL | Treatment |
|---|---:|---|---|
| CG-DL-W-07112026-277773 | 3.57 MB | Unresolved | Scope review only |
| CG-DL-W-07112026-277774 | 0.35 MB | Unresolved | Scope review only |
| CG-DL-W-07112026-277776 | 1.76 MB | Unresolved | Scope review only |

All three are labelled by the official homepage as multi-ministry/multi-subject weekly issues. Their direct PDF URLs and issue dates are unresolved; instrument identity and tax relevance are unverified; collection terms remain pending. Displayed catalogue sizes are not actual downloaded byte counts. These are not classified as tax-law instruments and are not archived.

Official listing: https://egazette.gov.in/

### Courts and tribunals

- Supreme Court Latest Orders was reachable. New 7 November uploads were visible, but no new substantive tax judgment/order body was resolved. A title containing “Revenue and Forest Department” was not treated as tax law on the word “Revenue” alone.
- ITAT 6 November pronouncement/cause lists remain indexes, not individual judgment/order PDFs.
- GSTAT's four checked endpoints failed strict TLS certificate-chain verification.
- CESTAT remains CAPTCHA-gated; no bypass was attempted.

Official Supreme Court listing: https://www.sci.gov.in/latest-orders/

### Other official sources

- CBIC Courier advisory/news pages responded; no new candidate.
- DGTR general/case pages and SETU responded, but ten selected DGTR catalogue nodes timed out. The 6 November DGTR items found were already queued. Reproduction permission remains required for affected DGTR media.
- India Code's live homepage timed out in the runner check; no new Act or amendment was confirmed.
- The legacy Income Tax headless host remains on manual cooldown through 2026-11-08T02:36:15Z after eleven prior HTTP 403 responses. A separate empty-response diagnostic was logged; no PDF download was attempted.

## Actions #821 — actual workflow result

Run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42343361425

- Event: `workflow_dispatch` (not a scheduled event).
- Conclusion: success; all workflow steps completed successfully.
- Official source pages checked: 50.
- Pages responding: 36.
- Index failures: 14 (four GSTAT strict-TLS certificate failures; ten DGTR node timeouts).
- Raw live queue after discovery: 488 records, 488 unique IDs, zero duplicates.
- Download attempts: 0.
- Download failures: 0.
- New verified PDFs: 0.
- Actual new LFS payload bytes: 0.
- Permission skips in final post-run log: 382.
- Per-item cooldown skips: 9.
- Existing priority LFS objects reverified: 33.
- Existing LFS payload bytes reverified: 36,369,157 (not new uploads).
- Priority LFS verification failures: 0.

The manifest's embedded `last_run_summary` reports 485 queued entries and 379 permission skips, while the final workflow post-run line reports 488 raw pending records and 382 permission skips. The three-count difference aligns with the three issue-level Gazette scope-review records added by the historical issue expander. Preserve the distinction between raw queue records and the downloader's summary counters; do not silently overwrite either figure.

The post-run line also reports zero source-cooldown skips while listing `www.incometaxindia.gov.in` as an active manual source-cooldown host. The portal crawler separately records the manual cooldown skip. This counter/telemetry distinction should be reviewed in a future code audit.

## Current queue and manifest

### Queue

- 488 records; 488 unique IDs; zero duplicates; zero blank IDs.
- 311 populated direct `pdf_url` fields.
- 10 candidate-only PDF URL fields.
- 167 records with neither direct nor candidate PDF URL.
- The three 7 November weekly Gazette issue records above are scope-review-only and have no direct PDF URL.

### Manifest

- 2,707 records.
- 2,706 `downloaded` status records.
- One pending identity-verification record.
- Manifest-declared bytes: 1,816,191,399.
- Pending item: Titanium Dioxide Gazette 277401, 821,868 declared bytes; first-page identity remains unresolved.

Manifest declarations are not a substitute for a complete independent LFS payload/hash audit.

### Protected records

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain `downloaded`; neither was requeued. The live manifest has `media_verification.status=verified`, `%PDF-` signature, parsed first-page identity, actual byte count, SHA-256 and matching LFS pointer OID/size:

- Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Actions #821 re-materialized and re-parsed both existing LFS payloads and logged matching first-page identities. Date reconciliation corrected DGIT(Systems) Notification 3/2026 issue/effective date to 15 September 2026 and publication date to 21 September 2026. These are metadata corrections, not new media.

Notification 139/2026 remains archived: 320,031 bytes; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`.

## Historical backfill

No new historical PDF was verified in #821. The Finance (No. 2) Act, 2009 remains a metadata-only candidate; the original enacted Gazette/Act PDF, Gazette publication date and provision-specific commencement remain unresolved.

The latest legacy archive audit remains open: 267 legacy PDFs lack modern per-item media-verification metadata; 187 hashes match current official PDFs and 80 distinct hashes require separate source, rights, identity and LFS review. The official archive path inventory previously reconciled at 2,429/2,429 paths, but subject/year catalogues remain incomplete.

Priority gaps remain:
1. Original Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2013.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC notifications, circulars, instructions, customs and central-excise instruments.
6. DTAA/TIEA/MoU texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.
9. Full LFS payload/hash/path-to-manifest reconciliation and the 80 distinct legacy files.

## Automation and workflow schedule

The separate NeuroTrom automation was privately checked: `is_enabled=true`, hourly recurrence, no end date, and the current automation execution is in progress. No pause/cancellation was made.

The repository workflow YAML still declares cron `21 * * * *` UTC. The latest observed scheduled Actions event remains #812 (created 2026-11-07T01:59:03Z). Actions #819–#821 were `workflow_dispatch` runs; #821 is not evidence that the schedule fired. The workflow's enabled/disabled state was not directly available through the current GitHub tool endpoint, so no claim is made that it was independently verified as active.

## Final status

No new tax-law instrument or substantive tax judgment was confirmed. Three new official Gazette weekly issue-level scope-review candidates were added to the raw queue, but no constituent tax instrument was identified. Actions #821 added zero PDF media and zero LFS payload bytes. The two protected notifications remain verified and were not requeued. Historical coverage remains incomplete.
