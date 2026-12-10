# NeuroTrom live-first NAC catalogue and case-law backfill checkpoint

**Checkpoint:** 6 November 2026, 06:13 IST / 00:43:30 UTC  
**Main at start:** `a9ddea69118ff2258865689d5466c9fefbd04144`  
**Latest workflow run:** [Actions #745](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42137905714)

## Delta

- New publications since #745: **0** statutory instruments and **0** substantive judgment bodies.
- Six recent NAC portal postings newly queued (five CAAR rulings dated 29-Oct; one High Court order listed 28-Oct).
- Twenty historical catalogue candidates added.
- Total new queue IDs: **26** (25 CAAR/AAAR candidates, one High Court judgment).
- New verified PDFs: **0**; actual new LFS bytes: **0**.
- Existing priority payloads reverified in #745: **31 objects / 35,470,260 existing bytes** (not new uploads).

## NAC inventory

Official sources: [NAC homepage](https://naccustoms.gov.in/), [Annexure B](https://naccustoms.gov.in/annexureb_external.php), [Annexure C](https://naccustoms.gov.in/annexurec_external.php), [website policy](https://www.naccustoms.gov.in/website_policy.php).

Annexure B has 28 rows across three pages; deduplication gives 24 unique references (23 CAAR, one KAR/AAAR). The 58/2025-26 reference has two PDF URLs; one logical candidate retains the alternate for later hash comparison. The five 29-Oct postings are Sanmina (101/2025-26), Samsung/Heater Metal Sheath (102/2025), Niko Tools/Laser Sources (58/2025-26), Excalibur (93/2026-27), and Digital Cinema Projector (214/2024-25). Four overlap Annexure B; Sanmina is additional. Total CAAR/AAAR candidates: 25.

Annexure C lists 25 legal-fora records. One was queued: Additional Director General, DRI v. M/s Credence International & Ors., Calcutta High Court Division Bench, APO 45/2026 and APOT 159/2026, pronounced 15-Oct and listed 28-Oct. The remaining 24 are not yet queued.

## Credence order and rights

[Official 23-page order](https://www.naccustoms.gov.in/uploads/annexureC/nac_1/2026/10/a3a1c130a53d6d3754ecf0af7e0a1c0f.pdf). The first page identifies court, bench, case numbers, parties and date. The full order holds that the Customs Act 1962 and FSS Act 2006 operate concurrently; Customs proper officers may sample under section 144 for Customs examination, classification, valuation and investigation. The Single Judge directions were set aside to the extent described in paragraphs 28–30.

NAC permits direct linking without prior permission but says reproduction is subject to appropriate permission wherever required; it is not a blanket reproduction licence. All 25 CAAR/AAAR candidates are `terms_review_pending`. The Credence order is marked under Copyright Act 1957 section 52(1)(q)(iv), because the complete order contains no court prohibition; this is a statutory exception, not a written permission grant. Raw binary signature, actual byte count, SHA-256 and LFS pointer remain unverified.

NAC runner reachability is not tested. The crawler seed list and both crawler/downloader policy maps now include NAC; default status is `terms_review_pending`. The verified court-order exception is evaluated before the host policy. Unit tests were added but not executed in this run.

## Live archive and queue

Manifest: 2705 records; 2704 downloaded; 1 pending. Declared bytes 1,815,294,397; downloaded 1,814,472,529; pending 821,868. Queue 413 → 439; 292 PDF URLs; 147 metadata-only; zero duplicate IDs; 1,678,859 UTF-8 bytes; 1,677,275 code points. Manifest unchanged; queue candidates are not archived records.

## Actions #745

Manual dispatch completed successfully: 0 download attempts, 0 failures, 0 new PDFs, 0 new LFS bytes; 324 permission skips, 8 source cooldown skips, 1 item retry skip; 31 priority objects reverified (35,470,260 existing bytes), 0 priority failures; 40 pages checked, 5 HTML index failures; 16 Supreme Court candidates examined, 0 new IDs.

Runner hosts responding: Income Tax e-Filing, CBIC-GST, CBIC Courier, GST Council, DGTR and SETU-DGTR. Blockers: CBIC HSN/cess strict-TLS failure; eGazette cooldown to 07:05:12 UTC; legacy Income Tax India API cooldown to 01:38:15 UTC after HTTP 403; GSTAT had four strict-TLS failures in prior run and was not retested; CESTAT CAPTCHA-gated. NAC runner reachability not tested.

Historical gaps remain: original Income-tax Act 1961 and amendment chain; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; GST Acts and CBIC instruments; treaty protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT/CAAR decisions; full LFS reconciliation.

Files to commit: queue, source registry, LATEST, COVERAGE, backfill plan, downloader, portal crawler, permission tests, and this report. Manifest, workflow YAML and PDF/LFS media remain unchanged.

## Post-checkpoint classification correction

The single KAR/AAAR/07/2019-20 record was corrected from Customs/CAAR to GST/AAAR. Catalogue code 8421 is now stored separately from any CTH; the erroneous alternate URL value "AAAR" was removed. The displayed 10-Jan-2020 order date and April-2020 catalogue period are retained but not treated as reconciled. No media or rights status was changed.

## Queue integrity correction — alternate PDF URL retained

The Niko Tools CAAR/Mum/ARC/58/2025-26 record now stores the second official NAC PDF URL in `alternate_pdf_urls` and keeps the two URLs as one logical candidate. Hash comparison remains pending; neither PDF binary was fetched. The GST AAAR classification correction for KAR/AAAR/07/2019-20 remains in force.
