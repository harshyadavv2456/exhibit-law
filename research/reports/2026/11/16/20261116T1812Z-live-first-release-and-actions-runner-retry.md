# Live-first official tax-law sweep and Actions retry — 16 November 2026

## Outcome

No additional new official tax-law instrument beyond the previously surfaced 16-Nov Gazette candidate was verified during this pass. No new candidate ID was persisted because the authoritative GitHub Actions job again failed before runner allocation. No PDF was newly verified and no LFS payload bytes were added.

## Current repository snapshot

- Main before this report: `af69655dcbdebf5fbe788ce57efbc3d0ab7f2a1e`
- Queue blob: `28476c686f6ff6b6e99c56983966d62c11b58b18`
- Manifest blob: `7bc39d563d923236b4826e043f9db98c82362423`
- Source registry: `2f7b4657241a80d8d7f953ad73fb3cd1397acc78`
- COVERAGE: `057940cad376463f26d97238970372c8b5c01aff`
- Backfill plan: `2cef18a12bd098af8d0274e9f8b308c559ee941d`
- Workflow: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

## New-release discovery

### eGazette

Official landing index: https://egazette.gov.in/

The index shows Gazette ID `CG-DL-E-16112026-277953`, dated 16-Nov-2026, Ministry of Finance / CBDT, titled “Notification u/s 536(1) of the Income-tax Act, 2025”, with a catalogue size of 0.59 MB. This is an index-only candidate. No direct official binary URL, final URL, first-page identity, byte count or SHA-256 was verified. It was already surfaced in the preceding run and is not counted as newly discovered here.

The same landing page shows weekly issues `CG-DL-W-16112026-277932` and `277933`; their multi-ministry contents were not inspected. They remain unclassified.

### Income Tax Department

Official latest-news page: https://www.incometax.gov.in/iec/foportal/latest-news

The latest visible item remains Notification 141/2026, issued 04-Nov-2026 and listed 06-Nov-2026. No newer item was present on this feed.

### Supreme Court

Official latest-orders page: https://www.sci.gov.in/latest-orders/

The tax-related 16-Nov case leads already surfaced in the preceding run remain listing/viewer metadata. The `view-pdf` route renders an HTML viewer in the research reader; no standalone PDF binary or first-page identity was verified. No new substantive order body was archived.

### Other official indexes

- CBIC-GST circulars/orders page: https://cbic-gst.gov.in/hindi/circulars.html — visible dated series remains historical through 2022; not a complete current CBIC listing.
- ITAT: https://itat.gov.in/ — new items are cause/pronouncement lists, not individual signed decision PDFs.
- GSTAT: https://gstat.gov.in/ — homepage reports the E-Journal through 31-Aug-2026; no newer judgment listing verified.
- CESTAT direct access remained unavailable in this pass.

## Historical backfill leads and blockers

1. **Income-tax (Amendment) Ordinance, 2026, No. 2 of 2026.** Official Gazette PDF: https://www.legislative.gov.in/static/uploads/2026/05/61eb3f0307259c025404ddeaa563b08e.pdf. Gazette ID `CG-DL-E-05062026-273164`; published 05-Jun-2026; deemed effective 01-Apr-2026; amends Schedule IV of Act 30 of 2025. The PDF combines two ordinances; its first instrument is the Supreme Court (Number of Judges) Amendment Ordinance and the Income-tax Ordinance begins later. Do not archive the combined file as a standalone Income-tax Ordinance without a valid document-level identity strategy. `legislative.gov.in` is not in the current ingestion host allowlist; review source terms and host policy first.
2. **Finance Bill archives.** Official Union Budget pages for 2009-10 and 2010-11 expose Bill chapters, Statements of Objects and Reasons, Notes on Clauses and Memoranda Regarding Delegated Legislation:
   - https://www.indiabudget.gov.in/budget_archive/ub2009-10/bill.htm
   - https://www.indiabudget.gov.in/budget_archive/ub2009-10/memo.htm
   - https://www.indiabudget.gov.in/budget_archive/ub2010-11/bill.htm
   - https://www.indiabudget.gov.in/budget_archive/ub2010-11/keybud/keybud2010.htm
   These must be catalogued as Bills/explanatory documents, separate from enacted Finance Acts.
3. **Income-tax Act 1961 historical text.** Official CBDT page https://www.incometaxindia.gov.in/w/section-1-43 shows section 1 “as amended by the Finance Act, 1979” and identifies Taxmann Publications copyright. It is not the original as-enacted text and must not be archived without permission.

## Queue and manifest

- Queue: 941 entries / 941 unique IDs / 941 remaining.
- Manifest: 2,714 records / 2,712 unique IDs / 2,713 downloaded-status / 1 pending identity.
- Manifest-declared bytes: 1,819,848,171.
- Last manifest summary: 2026-11-16T17:57:25Z; attempted 0; new files 0; bytes downloaded 0; bytes archived 0; failures 0; source cooldown skips 8 (eGazette); manual cooldown skips 8 (eGazette); item retry cooldown skips 2 (NAA and Supreme Court); permission skips 823.
- Queue diffs since the 16:04 IST checkpoint contained no new `document_id` additions; changes were source/retry metadata and GSTAT source-page metadata.
- Manifest document records were unchanged in the subsequent commits; only failed-attempt history and run summaries changed. Declared totals are not a fresh payload rehash.

## PDF/LFS accounting

- Current Git tree: 4,404 entries.
- PDF paths: 2,724.
- LFS pointer text files: 2,457; pointer-text Git bytes: 322,010.
- Ordinary Git PDF blobs: 267; Git-stored PDF bytes: 258,143,183.
- Last documented pointer/manifest crosswalk: 2,436 matched, 21 unmatched.
- Last matched pointer-declared payload total: 1,556,439,188 bytes; not rehashed in this pass.
- New verified PDFs: 0.
- Actual LFS payload bytes added: 0.

### Protected documents

Current main pointer text for Notification 121/2026: SHA-256/OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278 bytes.

Current main pointer text for DGIT(Systems) Notification 3/2026: SHA-256/OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515 bytes.

Both pointers match their previously verified manifest records. Neither was requeued. Underlying LFS payloads were not downloaded or rehashed during this pass.

## Runner and source failures

[GitHub Actions run #959](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43859119010), attempt 5, failed at 2026-11-16T18:16:38Z before runner allocation. Job `133509373491` had `runner_id=0`, empty runner name, zero steps and log retrieval returned 404 `BlobNotFound`. The collector did not execute; this is not a collector retrieval failure.

Last recorded direct eGazette retrieval failure for Gazette 277456 was DNS resolution failure at 16:54:43Z; the 17:57Z manifest summary shows eGazette cooldown skips. Earlier runner-side `SSL: CERTIFICATE_VERIFY_FAILED` remains documented. TLS verification was not disabled.

The last portal-discovery summary recorded 49/49 page failures due DNS resolution at 14:51Z. GSTAT direct requests timed out in the research reader; CESTAT remained inaccessible. No runner-side host tests could run in Actions attempt 5.

## Next priorities

1. Keep new-release discovery first on the next successful runner allocation.
2. Queue and resolve the exact 16-Nov Gazette 277953 PDF from an official source; do not treat the catalogue size as media.
3. Resolve direct official Supreme Court order PDFs/eSCR records for the already identified tax cases; keep viewer HTML separate.
4. Review legislative.gov.in as an official source and obtain a document-level PDF for the June Income-tax Ordinance.
5. Continue Finance Acts/Bills/memoranda 2009-2014 and the Income-tax Act 1961/2025 amendment histories.
6. Continue GST Acts/Rules/CBIC circulars, treaties, and substantive tribunal/court decisions.
7. Reconcile the 21 unmatched LFS pointers and update coverage only after subject/year catalogues are actually reconciled.

No completeness claim is made.