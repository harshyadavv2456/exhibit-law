# NeuroTrom live-first collector checkpoint — 25 November 2026, 09:38 IST (04:08 UTC)

## Discovery and verification

- **New tax-law publications dated after the previous 25-Nov check:** 0 confirmed from the official listings reviewed. The Income Tax Department's latest-news surface still displays 06-Nov Notification 141/2026 and 03-Nov Notification 139/2026; the CBIC Tax Information Portal's latest-update panel surfaced 28-Oct entries; the Supreme Court homepage's latest judgment card was dated 23-Nov and no new substantive tax decision body was verified.
- **Carry-forward official items re-verified from government Gazette PDFs (not newly published in this run):**
  - Gazette ID `CG-DL-E-20112026-278098`: **Notification No. 37/2026-Customs, S.O. 6337(E)**, Ministry of Finance/CBIC, dated 20-Nov-2026. Official Gazette PDF: https://egazette.gov.in/WriteReadData/2026/278098.pdf. It grants conditional customs-duty and related import-tax exemptions for qualifying natural cut and polished diamonds under the Diamond Imprest Authorisation scheme; effective on Gazette publication (20-Nov-2026). Gazette PDF text and identity were parsed by the web reader, but this run did not download and byte-validate the binary locally or verify its LFS pointer.
  - Gazette ID `CG-DL-E-19112026-278058`: **Notification No. 94/2026-Customs (N.T.), S.O. 6293(E)**, dated 19-Nov-2026, tariff-value tables under Customs Act section 14. Official Gazette PDF: https://egazette.gov.in/WriteReadData/2026/278058.pdf. Official text verified; no binary/LFS archival validation performed in this run.
  - Gazette ID `CG-DL-E-18112026-278035`: **Corrigendum G.S.R. 1001(E)**, dated 18-Nov-2026, correcting the Hindi and English text of the CGST (Amendment) Rules, 2026 published as G.S.R. 919(E) on 26-Oct-2026. Official Gazette PDF: https://egazette.gov.in/WriteReadData/2026/278035.pdf. This resolves the prior listing-only identity lead; no local PDF bytes or LFS object were verified.
- A secondary CBIC update index lists **Circular 48/2026** dated 20-Nov-2026, “Implementation of the Diamond Imprest Authorisation (DIA) Scheme” referencing Notification 37/2026-Customs. The exact official CBIC circular PDF/source URL was not independently resolved, so it remains a lead only—not verified ingestion.
- Official eGazette pages also show a 21-Nov weekly Gazette entry; no tax-law instrument identity was verified from that weekly index in this check.

## Repository and media status

- Live main commit observed via authenticated GitHub commit search: `21db29eb19d9b346500913bc3777ede124b65bcb` (25-Nov 02:17:47 UTC), prior to this report.
- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`. Manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`. GitHub file retrieval returned empty content for both large JSON files, so their current records could not be parsed and queue membership/deduplication could not be confirmed. No queue or manifest write was made.
- Last parsed queue snapshot remains **1,038 unique IDs**; last parsed manifest snapshot remains **2,716 records / 2,714 unique / 2 duplicates; 2,715 downloaded-status / 1 pending; 1,820,669,294 declared bytes**. These are stale snapshots and manifest claims, not current reconciled counts or fresh media validation.
- **New verified PDF binaries: 0. Actual LFS payload bytes added: 0.** No new download attempt, first-page local check, SHA-256 computation, LFS upload, or manifest entry was performed. Gazette text extraction/search is not archival media validation.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 were not requeued. Their previous pointer/manifest checks remain the last evidence; this run did not re-download their payloads.

## Workflow, sources, and blockers

- Workflow YAML still declares cron `21 * * * *` UTC and strict-TLS discovery before ingestion. Latest Actions run list and current runner-side job status were not retrievable through the connected GitHub Actions reader; therefore this run cannot report the current workflow outcome, number of runner attempts, or actual runner source-host success. The last repository checkpoint reported Actions runner allocation failures; this was not re-tested here.
- **Web source checks that worked:** official Income Tax e-Filing news/home, official CBIC Tax Information Portal, official eGazette listings and the direct eGazette PDFs for 278098, 278058 and 278035, and the Supreme Court homepage. These are web-reader checks only, not GitHub Actions runner connectivity tests.
- **Unresolved source blockers:** previously recorded eGazette TLS certificate verification failure on GitHub Actions; no current runner probe; CBIC Circular 48 direct official PDF not found in this pass; exact binary/LFS verification remains unperformed. TLS was not weakened and no CAPTCHA/security controls were bypassed.

## Historical coverage

No subject/year catalogue family was reconciled. Highest-value gaps remain the original/as-enacted Income-tax Act 1961 and amendment/commencement chain; original Income-tax Rules 1962/S.O. 969(E) and 1962/2026 rules history; year-wise Finance Acts/Bills/memoranda; Income-tax Act 2025/Rules 2026 transition; post-2017 GST Acts, Rules, CBIC instruments and State/UT GST; treaty/protocol history; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas; and unmatched LFS pointers, duplicate/unindexed records and full payload audit.

**Status:** monitoring remains active; archive completeness is not claimed. Queueing/ingestion must resume from parsed live state in the authoritative workflow, with new releases checked before historical batches.
