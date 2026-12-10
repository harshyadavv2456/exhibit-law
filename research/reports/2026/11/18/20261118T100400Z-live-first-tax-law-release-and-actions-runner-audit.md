## Actions attempt audit correction — 18-Nov-2026 10:18 UTC

A per-attempt API check confirms that collector run #975 had **three failed job attempts**:
- Attempt 1 — job 134680110980; 0 steps; log retrieval 404 `BlobNotFound`.
- Attempt 2 — job 134680518710; 0 steps; log retrieval 404 `BlobNotFound`.
- Attempt 3 — job 134730035787; 0 steps; log retrieval 404 `BlobNotFound`.

All three failed before a workflow step/runner-side probe. The one authorized rerun initiated during this run became attempt 3 and failed the same way. These are **Actions infrastructure/log-blob failures**, not downloader attempts or official-host failures. Downloader attempts remain 0.

---

# Live-first run report — 18-Nov-2026 15:34 IST (2026-11-18T10:04:05Z)

## Executive delta

- New binding Acts, enacted Finance Acts, Rules/amendments, CBDT/CBIC notifications/circulars/orders, dated guidance/form versions, GST Council publications, treaties/protocols, and new substantive tax-judgment bodies confirmed in the 08:50–10:04 UTC window: **0**.
- New tax-relevant official court-order listing uploaded in the window: **1** — *South Delhi Municipal Corporation v. Sports and Leisure Apparel Ltd.*, SLP(C) No. 18215/2015, Diary No. 20171/2015. The order is dated 27-Oct-2026 and the Supreme Court listing shows upload on 18-Nov-2026 at 15:12:14 IST. The order body and direct PDF remain unresolved. It is queued as metadata-only and is **not** classified as a substantive holding or archived media.
- Carry-forward current-law candidate added: *M/s. Sterling and Wilson Pvt. Ltd. v. Union of India and others*, 2026 INSC 1222, judgment dated 16-Nov-2026. The official Supreme Court PDF text preview identifies the case and substantive GST holdings; the direct official PDF URL is stored as `candidate_pdf_url`, while `pdf_url` remains blank pending raw-binary, final-URL, signature, first-page, size, SHA-256 and item-level third-party-rights checks. This is a carry-forward from the prior checkpoint, not a new publication in this window.
- New verified PDFs: **0**. Actual LFS payload bytes uploaded: **0**. Collector download attempts: **0** (no runner allocated).

## New-release discovery

Official source surfaces checked for current releases:
- Income Tax e-Filing Latest News: portal responded; latest dated statutory entries remain Notification No. 141/2026 (dated 04-Nov, displayed 06-Nov) and Notification No. 139/2026 (dated 30-Oct, displayed 03-Nov). Undated FADS/Form 3 availability and payment-module notices were not counted as dated publications.
- CBIC/CBIC-GST: the CBIC-GST source surface responded, but no later dated CBIC instrument was surfaced. The Tax Information Portal direct PDF endpoint timed out.
- GST Council: official 57th-meeting press release and FAQ remain dated 08-Oct-2026 and are already present in the manifest as explanatory/nonbinding material. No newer Council publication was verified.
- eGazette: recent-upload search/index results exposed 18-Nov entries, but no new tax-relevant instrument was identified in the visible current rows. Direct catalogue/PDF access remains unreliable; the known GitHub Actions TLS certificate-verification blocker is unchanged.
- Supreme Court: Latest Orders and homepage panels responded. One new in-window tax-relevant listing upload was queued metadata-only. The official PDF text preview for 2026 INSC 1222 was available through search indexing, but raw bytes were not retrieved.
- India Code and treaty sources: no new current instrument or tax-treaty protocol was surfaced in this check. Direct India Code handle retrieval timed out.
- ITAT: current results exposed cause/pronouncement-list material, not a new substantive signed decision. CESTAT remains CAPTCHA-gated; no bypass was attempted. GSTAT retains the previously recorded TLS-handshake blocker.

## Queue and manifest

- Queue: **985 records / 985 unique IDs / 0 duplicates**. Direct PDF URLs: 367; candidate PDF URLs: 103; candidate-only URLs: 98; records without any direct/candidate PDF URL: 520.
- Manifest: **2,715 records / 2,713 unique IDs / 2 duplicate IDs / 2,714 downloaded / 1 pending identity verification**. Manifest-declared bytes: **1,820,048,742**. Downloaded-status declared bytes: **1,819,226,874**. The pending Titanium Dioxide candidate accounts for 821,868 declared bytes but is not counted as downloaded.
- Notification No. 121/2026 remains downloaded: 421,278 bytes, SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. DGIT(Systems) Notification No. 3 of 2026 remains downloaded: 929,515 bytes, SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Current LFS pointer files match those manifest byte counts and OIDs; neither record was requeued.
- Live main tree: 4,424 entries; 2,725 PDF paths; 2,458 LFS-pointer PDF texts (322,141 Git pointer-text bytes); 267 ordinary Git PDF blobs (258,143,183 bytes). The 2,447 manifest-listed `documents/official/` records declare 1,561,083,691 payload bytes. Pointer-text bytes are not PDF payload bytes. No archive-wide LFS payload re-download/re-hash was performed in this run.
- Manifest paths missing from the live tree: 0. The prior unmatched-pointer audit remains open (21 paths, including a Finance Act 2025 alias and sample/synthetic/manual references); full payload re-hash remains outstanding.

## Actions and ingestion

- Authoritative workflow: `.github/workflows/ingest-official-pdfs.yml`, unchanged; it still declares hourly cron `21 * * * *` and orders current eGazette discovery, official portal discovery and Supreme Court discovery before queue processing/ingestion.
- Latest observed collector run #975, attempt 3, failed before any workflow step. The job has zero visible steps; log retrieval returned **404 BlobNotFound**. The one authorized rerun was accepted but failed again before steps. Scheduled run #974 also failed before steps. No runner allocation, host probes, collector attempts, PDF downloads, manifest changes or LFS uploads occurred. This is an Actions execution/log-storage blocker, not evidence of an official-host TLS result.
- No workflow or schedule file was modified. Do not infer successful ingestion from the failed run or from manifest totals.

## Source access and blockers

All observations below are from web-reader/search access only; **no source host was tested from a GitHub Actions runner in this run**.

- Responded at the research layer: `www.sci.gov.in` homepage/latest-orders listing; `www.incometax.gov.in` portal; `www.gstcouncil.gov.in` Council pages/PDF links; `cbic-gst.gov.in` source surface; eGazette search-index results.
- Search-index text only / direct raw media not retrieved: `api.sci.gov.in` judgment PDF preview for 2026 INSC 1222.
- Direct timeout/unavailable in this pass: `taxinformation.cbic.gov.in` PDF endpoint; `indiacode.nic.in` handle page; eGazette direct catalogue/PDF retrieval; ITAT judicial notice-board page. Prior GitHub Actions eGazette `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; keep affected items pending and seek exact official alternate URLs.
- Other recorded blockers: `www.incometaxindia.gov.in` remains on an active HTTP 403 cooldown until 18:27:04 UTC; CESTAT search is CAPTCHA-gated; prior GSTAT runner TLS-handshake failures remain. No bypass or TLS-verification disablement was used.
- Rights holds: item-level third-party-content review remains pending for the Sterling and Wilson judgment; DGTR and Delhi High Court reproduction restrictions remain as previously recorded.

## Historical backfill

No historical media batch ran because the Actions job did not allocate a runner. No historical candidates or PDFs were added in this run. The 22 Finance Bill/memorandum records (21 official PDF component candidates plus one HTML-only record) remain queued with reproduction-terms review pending.

Highest-value unresolved work remains:
1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement/savings chain; the available India Code text is a later consolidated/annotated version, not the original Act.
2. Income-tax Act, 2025 commencement/amendment/version history and reconciliation of the 1961-to-2025 transition.
3. Finance Acts and original Gazette binaries by year; the 2011–2014 Bill/memorandum component records do not close enacted-Act gaps.
4. Original Income-tax Rules, 1962 (S.O. 969(E), 26-Mar-1962), exact version cut-offs, amendments and corrigenda; annual forms, instructions, schemas and validation rules.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders, including pending official PDF/rights resolution.
6. DTAA/TIEA/MoU texts and protocols.
7. A substantive searchable corpus of signed SC/HC/ITAT/CESTAT/GSTAT decisions, not cause lists or case-title metadata.
8. Reconciliation of the unmatched LFS pointer paths and archive-wide payload re-hash.

Coverage remains incomplete; no subject/year catalogue-complete status is asserted.

## Live repository identities

- Main commit at report creation: `260b0dfa140c18ad80da4bb0788116a5cff32ffb`
- Main tree: `a5b7254b7b6943b63ab8a2250b159b5ae318e860`
- Queue blob after the candidate update: `62a84b9d58247879dc75d9ef09b2c30200a00aa7`
- Manifest blob (unchanged): `6fbe4447cad638495646edbc45a3b1964473dd5d`
- Workflow blob (unchanged): `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
- Collector run: [#975](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44268865464)

