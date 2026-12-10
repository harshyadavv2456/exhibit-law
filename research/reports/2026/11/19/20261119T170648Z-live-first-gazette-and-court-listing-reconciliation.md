# NeuroTrom live-first run — 19 November 2026, 22:36 IST

## Discovery window and result

- Previous persisted official-release check: **2026-11-19T14:51:12Z**.
- Current check: **2026-11-19T17:06:48Z**.
- One new official eGazette listing was observed: Ministry of Finance, **“Tariff Value Notification”**, published 19-Nov-2026, Gazette ID **CG-DL-E-19112026-278058**. The official homepage displays a catalogue size label of 0.67 MB. This is a listing-only candidate: the direct PDF URL, exact instrument number, issuing wing, statutory basis, operative text, effective date and reproduction basis were not resolved. It remains unclassified and is not counted as a verified binding tax instrument.
- New binding instruments verified from the official binary/document body: **0**.
- New substantive tax judgment/order bodies verified: **0**.
- No later dated CBDT/Income Tax statutory item, CBIC instrument, GST Council publication or treaty protocol was verified in the targeted official-source checks.
- The current Supreme Court Latest Orders index exposed **10 tax/revenue-related listings absent from the live queue**. Their listing-upload timestamps all precede the previous persisted check at 2026-11-19T14:51:12Z; they were added as missed-catalogue reconciliation candidates, not misreported as new releases in this window. Every one remains metadata-only with no direct PDF URL or holding inferred:
  - The Commissioner of Customs v. M/s Nitta Gelatin India Ltd. — C.A. Nos. 8989–8990/2026; Diary 50472/2025; order date 2026-11-19; uploaded 19-Nov-2026 19:19:19 IST.
  - Gujarat State Cooperative Marketing Federation Ltd. v. C.I.T., Gujarat — C.A. No. 1620/2012; Diary 2891/2011; order date 2026-11-19; uploaded 19-Nov-2026 19:19:15 IST.
  - Thermax Ltd. through its Deputy General Manager v. Commissioner of Customs (Import) — C.A. No. 5454/2011; Diary 9552/2011; order date 2026-11-19; uploaded 19-Nov-2026 19:19:10 IST.
  - Commissioner of Income Tax, Patiala v. Haryana State Counselling Society — C.A. No. 9364/2011; Diary 4523/2011; order date 2026-11-19; uploaded 19-Nov-2026 19:19:05 IST.
  - M/s Mitsubishi Corporation v. Commissioner of Income Tax — C.A. Nos. 7437–7439/2012; Diary 32952/2011; order date 2026-11-19; uploaded 19-Nov-2026 17:56:37 IST.
  - Principal Commissioner of Income Tax, Delhi 4 v. Nestle India Ltd. — SLP(C) No. 2423/2024; Diary 616/2024; order date 2026-11-17; uploaded 19-Nov-2026 16:44:10 IST.
  - M/s Emami Agrotech Limited v. Commissioner of Customs (Port), Kolkata — SLP(C) No. 31153/2025; Diary 61410/2025; order date 2026-11-19; uploaded 19-Nov-2026 17:02:57 IST.
  - Bank of Baroda v. The State Tax Officer — C.A. No. 8724/2026; Diary 35429/2026; order date 2026-11-18; uploaded 19-Nov-2026 17:08:09 IST.
  - M/s Giri Transport Company v. Appellate Authority for Advance Ruling, Rajasthan — SLP(C) No. 22714/2026; Diary 34736/2026; order date 2026-11-18; uploaded 19-Nov-2026 16:41:03 IST.
  - Commissioner of Central Excise, Panchkula v. M/s Chaque Jour Outsourcing Solutions Pvt. Ltd. — C.A. Nos. 7400–7401/2025; Diary 24940/2025; order date 2026-11-16; uploaded 19-Nov-2026 13:58:32 IST.
- ITAT's 19-Nov What's New page showed pronouncement/cause-list PDFs. Those are lists, not signed individual orders, and were not treated as substantive judgments.

## Live queue and manifest

- Queue after reconciliation: **1012 records / 1012 unique IDs / 0 duplicates**; 369 direct PDF URLs; 103 candidate PDF URLs (98 candidate-only); 545 records with neither. New queue IDs added this run: **11** (10 missed Supreme Court listing candidates and 1 Gazette listing candidate). Queue blob after update: `e7d5ebe549da5121cbd0826917bfe4adb712a633`.
- Manifest remains unchanged: **2716 records / 2714 unique IDs / 2 duplicate IDs / 2715 downloaded / 1 pending identity verification**; **1,820,669,294 declared bytes** (1,819,847,426 downloaded-status bytes).
- Pending manifest record(s): `egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate` (pending_identity_verification, 821868 bytes).
- Manifest blob was not changed. No PDF binary or LFS object was created.

## PDF/LFS integrity snapshot

- Live tree: 4,433 entries; 2,726 PDF paths.
- Pointer-sized PDF paths: 2,459 (Git pointer text totals 322,272 bytes).
- Ordinary Git PDFs: 267 paths (258,143,183 bytes).
- Manifest PDF paths missing from tree: 0; unmatched pointer paths: 21.
- Manifest-declared bytes on pointer-sized paths: 1,557,260,311; this is not a fresh LFS payload verification.
- New verified PDFs: **0**. Actual LFS payload bytes uploaded: **0**. Full archive payload re-hash: **not performed**.
- Protected records were rechecked against the live manifest and current pointer text:
  - `income-tax-notification-121-2026-fifth-amendment-rules`: downloaded; 421278 bytes; SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size/OID match: **true**.
  - `dgit-systems-notification-3-2026-form-98-registration`: downloaded; 929515 bytes; SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size/OID match: **true**.
  Neither protected record was requeued.

## Official source and execution observations

- **eGazette:** the official homepage listing surfaced Gazette ID CG-DL-E-19112026-278058, title “Tariff Value Notification”, dated 19-Nov-2026. The official page open failed in the web reader with `DisabledError`; no direct PDF URL or binary was obtained. The previously recorded runner-side `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved because no runner was allocated.
- **Supreme Court of India:** `www.sci.gov.in/latest-orders/` responded and exposed the case metadata above. Individual viewer routes returned an HTML loading shell; no direct PDF binary or substantive order body was exposed.
- **Income Tax:** official search surfaced Notification 141/2026 dated 04-Nov-2026; no later dated statutory item surfaced. The manifest records an active `www.incometaxindia.gov.in` cooldown until 2026-11-19T18:43:20Z after 11 HTTP 403 failures; it was respected and not retried.
- **CBIC:** targeted official-domain searches for the Gazette ID / alleged tariff notification identifier did not surface an official alternate URL. No exact CBIC PDF was verified.
- **GST Council:** targeted November 2026 search surfaced no new official release.
- **MEA:** the official Indian Treaties Database page responded; no new treaty/protocol release surfaced.
- **ITAT:** official What's New/Notice Board listings showed 19-Nov pronouncement/cause-list material. No individual signed order body was verified.
- Runner-tested, runner-worked and runner-failed hosts: **none**. All source observations above are web-reader/search observations, not GitHub Actions runner tests.

## GitHub Actions

- Latest inspectable run: [run #980, attempt 4](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44532970070).
- Run ID: `44532970070`; job ID: `135719152470`; conclusion: **failure before runner allocation**; job steps: **0**.
- Job log retrieval returned **404 `BlobNotFound`**. No collector attempts, download attempts, source probes or LFS writes are evidenced. This is not evidence of a source-host TLS failure.
- Workflow file remains configured for hourly `21 * * * *` UTC, and its YAML orders eGazette/portal/Supreme Court discovery before queue ingestion. The separate hourly automation remains enabled. No workflow or schedule file was modified.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act 1961 and the complete amendment, commencement and savings chain.
2. Original Income-tax Rules 1962 (including S.O. 969(E)), version cut-offs, amending notifications and corrigenda.
3. Finance Acts, Bills and memoranda by year, with enacted law separated from non-enacted Bills and explanatory memoranda.
4. Income-tax Act 2025 and Rules 2026 commencement/version/amendment history.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders.
6. Year-wise DTAA/TIEA/MoU protocols and treaty effective-date history.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; listing pages, pronouncement lists and viewer HTML do not count as judgments.
8. Reconcile 21 unmatched LFS pointer paths and perform an archive-wide payload re-download/re-hash.

**Coverage remains incomplete.** No media was archived in this run. The main SHA at start was `87df6fa674a60a97f952beee706261f524c3fae9`; live repository writes are limited to the queue and research/audit metadata described in this report.
