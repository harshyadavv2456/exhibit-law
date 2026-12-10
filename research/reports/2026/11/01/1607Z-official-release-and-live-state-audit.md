# NeuroTrom AI Tax-Law Collector — 1 November 2026, 16:07 UTC

## Executive result

- New unrepresented, primary-verified official tax-law publications: **0**.
- New queue IDs: **0**.
- New PDFs verified in this audit: **0**.
- Actual new LFS bytes in this audit: **0**.
- One useful queue improvement: exact official eGazette PDF URL resolved for Gazette ID CG-DL-E-30102026-277530. The direct PDF retrieval timed out; the candidate remains pending and is not archived.
- Repository metadata checkpoints updated successfully. No repository write was blocked.

## 1. Live state fetched

### Blob identifiers

| Path | Live blob SHA |
|---|---|
| research/download-manifest.json | `a6b07df38adaa2008a21da796fcbfc4f2c27fc5c` |
| research/download-queue.json (after update) | `e9264f8491c14bfa03c4a6d0bb849db86460736d` |
| research/source-registry.json (before checkpoint update) | `29d10b0ae04b3b33cef1ffbef327abcaa8ef6861` |
| .github/workflows/ingest-official-pdfs.yml | `9535c8d190da908cf7d0c8af7419b73e5f6bafae` |

The manifest was fetched by its live blob SHA because the authenticated file-content endpoint returned an empty body for this large file. It parsed successfully as 5,127,640 UTF-8 characters. The queue was fetched and parsed directly.

### Manifest counts

| Metric | Live value |
|---|---:|
| Manifest records | 2,702 |
| Downloaded records | 2,701 |
| Pending identity-verification records | 1 |
| PDF records | 2,691 |
| Downloaded PDF records | 2,690 |
| Declared PDF-path bytes | 1,808,315,434 |
| Downloaded PDF-path bytes | 1,807,493,566 |
| Total declared bytes | 1,813,581,234 |
| Manifest updated_at_utc | 2026-11-01T15:42:59Z |

The single pending manifest item remains Gazette 277401 (Titanium Dioxide), 821,868 declared bytes, SHA-256 `0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84`; first-page identity remains false.

### Queue counts

- 306 unique candidates.
- 63 recent-official-release.
- 3 new-release-triage.
- 2 recent-official-release-primary-source-retrieval.
- 204 candidates with the historical-reference flag.
- 185 historical-priority labels; 226 in the previously reconciled historical flag/priority union.
- The queue was updated at 16:07:10 UTC to record the exact official PDF URL for Gazette 277530. No new candidate was added.

## 2. Official release discovery

### Income Tax Department / CBDT

The official Income Tax Department latest-news page still displays 27 October 2026 as its latest visible news entry. Notification 137/2026 (Seventh Amendment Rules, 2026) is already in the manifest. The linked official portal material and FADS 2026 operational pages do not constitute a newly promulgated instrument in this pass.

Gazette 277540 remains queued. Secondary sources identify Notification 139/2026, G.S.R. 961(E), the Income-tax (Eighth Amendment) Rules, 2026, reported Rule 189A and Form 112A. The official PDF is not yet verified; keep issue/effective dates and instrument identity pending until the official PDF first page and operative text are parsed.

Official source: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC / GST

The CBIC Tax Information Portal's visible latest circulars are Circular 256/02/2026-GST (25 July 2026) and Circular 255/01/2026-GST (25 June 2026). The queued Circulars 257–266/2026-GST and Notifications 02–10/2026 remain pending primary-media retrieval. The Tax Information Portal host remains under a strict-TLS issuer-error cooldown.

The CBIC-GST homepage displays HSNS CESS Notification 03/2026 and related advisories. No new primary-verified tax-law publication was identified there in this pass.

Official sources:
- https://taxinformation.cbic.gov.in/
- https://cbic-gst.gov.in/

### GST Council

The latest visible press release remains the 57th GST Council meeting recommendations dated 8 October 2026. These are recommendations and remain nonbinding until implemented through the relevant legislation or operative instrument.

Official source: https://gstcouncil.gov.in/press-release

### Courts and tribunals

ITAT's latest visible 30 October entries include cause lists, pronouncement lists and administrative notices. They are not newly verified substantive decisions. No new case-specific Supreme Court, High Court, ITAT, CESTAT or GSTAT judgment PDF was verified in this pass. Previously identified Supreme Court and tribunal candidates remain in the queue; no duplicate was added.

Official source: https://itat.gov.in/page/whatsnew

## 3. Gazette 277530 — exact official URL resolved, media pending

The existing candidate is:

- Gazette ID: CG-DL-E-30102026-277530.
- Official catalogue subject: Tariff Value Notification.
- Gazette publication date: 30 October 2026 (recorded from the official eGazette listing evidence already in the queue).
- Exact official PDF URL now recorded: https://egazette.gov.in/WriteReadData/2026/277530.pdf.

The URL was resolved by following the link labelled “Official source” on the Gazette Tracker page:
https://www.gazettetracker.com/g/CG-DL-E-30102026-277530

The clicked target resolved to the exact eGazette PDF URL. Direct retrieval timed out in the web retrieval layer. No PDF bytes, final response URL, first-page identity, actual byte count, SHA-256 or LFS pointer were obtained.

Secondary-source text reports:
- Notification No. 89/2026-Customs (N.T.).
- S.O. 5914(E), dated 30 October 2026.
- Section 14(2) of the Customs Act, 1962.
- Amendment of Notification 36/2001-Customs (N.T.), replacing Tables 1–3.
- Reported commencement: 31 October 2026.
- Reported tariff-value changes for specified palm oils, crude soya bean oil, brass scrap, gold, silver and areca nuts.

These details remain secondary-source leads only. The queue's verified issue_date and effective_date remain blank; primary_source_verified, instrument_identity_verified and direct_pdf_binary_verified remain false. No media is claimed archived.

The queue metadata update was committed:
https://github.com/harshyadavv2456/NeuroTrom-legal/commit/c3bd5dae0c005c905ab7458c2334e9a5838b528e

## 4. Actions and actual LFS evidence

Latest directly inspected scheduled ingestion run remains [Actions #610](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41311572343), completed 1 November 2026 at 13:32:34 UTC.

The job and complete decoded job log were re-fetched. Actual log-derived results:

| Metric | Result |
|---|---:|
| Download attempts | 1 |
| New verified PDFs | 1 |
| Actual bytes downloaded and archived to LFS | 1,294,625 |
| Failed attempts | 0 |
| Permission skips | 238 |
| Per-item retry-cooldown skips | 11 |
| Priority LFS payloads verified | 27 |
| Priority LFS verification failures | 0 |
| Explicit pending rechecks | 1 |

The one new PDF was Gazette CG-DL-E-31102026-277559:
- Official URL: https://egazette.gov.in/WriteReadData/2026/277559.pdf
- Actual size: 1,294,625 bytes.
- SHA-256: `71b19ae6e81b2f077d3b89ebdd40c8be45be7d69eac0bc8fa7a46c2675024572`.
- The workflow verified the PDF signature, parsed Gazette issue first-page identity, actual byte count, SHA-256 and committed LFS pointer.

The archive verifies the Gazette issue identity. It does not independently map constituent Notifications 55/2026 and 56/2026 to page ranges or verify each as a separate instrument.

The later stored manifest summary at 15:42:59 UTC is a separate zero-activity summary: 0 attempts, 0 failures, 0 new files and 0 bytes, with 238 permission skips and CBIC manual cooldown. It is not substituted for Actions #610's actual log metrics.

### Pointer-text checks performed in this audit

The following four LFS pointer files were fetched from main and their OIDs/sizes compared with the live manifest:

| Document | Pointer size | OID/manifest SHA match |
|---|---:|---|
| CBDT Notification 121/2026 | 421,278 | Yes |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | Yes |
| Gazette 277559 | 1,294,625 | Yes |
| Gazette 277478 | 393,005 | Yes |

These pointer-text checks are not fresh payload downloads. Notifications 121/2026 and DGIT(Systems) Notification 3 of 2026 were also included in Actions #610's 27-document priority payload verification and remain downloaded; neither was requeued. Gazette 277559 was downloaded and verified by the ingestion step in #610. Gazette 277478's pointer matches its manifest, but no fresh payload re-download was performed in this audit.

No new LFS bytes were added by this audit itself.

## 5. Source hosts and blockers

Last runner-verified working hosts, based on Actions #610 (13:32:34 UTC):
- egazette.gov.in — strict-TLS listing and Gazette 277559 PDF retrieval.
- www.incometax.gov.in — latest-news/download pages.
- cbic-gst.gov.in — homepage, sitemap and FAQ pages.
- courier.cbic.gov.in — advisory/news pages.
- gstcouncil.gov.in — press-release index.
- dgtr.gov.in and setu.dgtr.gov.in — public listings.

Blockers:
- taxinformation.cbic.gov.in — strict-TLS certificate verification failure, missing local issuer; cooldown until 2 November 2026 01:17:20 UTC.
- www.incometaxindia.gov.in and incometaxindia.gov.in — previous HTTP 403 cooldown expired 1 November 2026 14:49 UTC; no post-expiry runner probe.
- egazette.gov.in — direct retrieval of several queued PDFs times out; 11 per-item retry-cooldown skips were recorded in Actions #610.
- CESTAT final-order search — CAPTCHA-gated; no bypass attempted.
- GSTAT order endpoint — previous 502/timeout.

No TLS verification was disabled, no CAPTCHA was bypassed, and no third-party mirror was used for official archival.

## 6. Historical coverage and tree audit

Coverage remains incomplete.

Last reported integrity audit:
- 278 archived-but-unindexed documents.
- 2,487 tracked LFS objects.
- 2,435 materialized files.
- 80 files hash-checked.
- Full LFS hash audit: false.
- Search index records: 2,426; stale index records: 0.

A fresh recursive tree was not available through the authenticated connector in this pass. The last full recursive audit (15:06:25 UTC) reported 4,033 entries, 2,711 PDF paths, zero missing manifest paths, 20 sample/fixture extras and zero unmanifested non-sample PDFs. These are last-audit figures, not a current tree count.

Highest-value remaining gaps:
1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, including pre-2024 years.
4. Post-2017 CGST, IGST, UTGST and Compensation Acts, Rules and CBIC instruments.
5. DTAA/TIEA agreements, protocols and entry-into-force instruments.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.
8. Reconciliation of the 278 archived-but-unindexed records.
9. Full LFS payload hashing and path/manifest/index reconciliation.

No subject/year catalogue is declared complete.

## 7. Repository changes

Successful commits in this audit:
- Queue source URL resolution: [c3bd5dae](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/c3bd5dae0c005c905ab7458c2334e9a5838b528e).
- Source registry checkpoint: [4edd9613](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/4edd96134a5d6ff011a05589b01eb82a3f45f7d4).
- LATEST checkpoint: [23f9dfdb](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/23f9dfdb2b0dc45c47dd5d02169552ed70dd80b8).
- COVERAGE checkpoint: [3b21d732](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/3b21d7324128e05df0a26ee5bd1344861122b5a1).
- Backfill-plan checkpoint: [ea01796a](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/ea01796ae55931741e4c7fab931fa552b8e960ef).

The manifest and LFS media were not modified. No empty commit was created.

## 8. Automation health

The separate NeuroTrom Tax-Law Hourly Updates automation remains enabled, hourly and without an end date. Its current run was recorded in progress.

The repository workflow YAML retains cron `21 * * * *` UTC. Its enabled/disabled state was not independently exposed by the available authenticated interface; the YAML schedule alone does not prove that GitHub has the workflow enabled.

## Final delta

- New primary-verified releases: 0.
- New queue IDs: 0.
- New verified PDFs in this audit: 0.
- Actual new LFS bytes in this audit: 0.
- Queue improvement: 1 existing candidate (Gazette 277530) now has an exact official PDF URL; binary and instrument identity remain pending.
- Manifest: 2,702 records; 1,813,581,234 total declared bytes.
- Queue: 306 unique candidates.
- Latest directly verified Actions run: #610, 1 PDF and 1,294,625 actual LFS bytes, 0 failures.
- Historical coverage remains incomplete.


---

## Addendum — later stored portal-discovery counters

The live queue's portal_discovery_summary (checked 2026-11-01 15:42:26 UTC) records:
- 30 portal pages checked.
- 0 new candidates queued.
- 0 HTML index failures.
- Headless search API checked; 11 search terms returned HTTP 403 Forbidden.
- 1 manual source-cooldown skip for taxinformation.cbic.gov.in; cooldown until 2026-11-02 01:17:20 UTC due to strict-TLS missing-local-issuer failure.

These portal-discovery counters are separate from Actions #610's ingestion-step metrics (1 download attempt, 1 verified PDF, 1,294,625 bytes, 0 failures, 238 permission skips, 11 per-item cooldown skips) and separate from the manifest's later 15:42:59 UTC zero-activity summary (0 attempts, 0 files, 0 bytes, 0 failures). Do not combine these counters into one run total.
