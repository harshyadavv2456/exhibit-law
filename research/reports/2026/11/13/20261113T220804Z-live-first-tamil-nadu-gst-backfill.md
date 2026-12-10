# 13-Nov-2026 22:08 UTC — live-first discovery and Tamil Nadu GST historical backfill

## Run result

- Discovery window: **2026-11-13 21:17:00–22:08:04 UTC**.
- Newly published in-scope central tax instruments: **0**.
- New dated official tax-guidance versions: **0**.
- New substantive tax judgment/order bodies: **0**.
- New current-release queue IDs: **0**. The three 13-Nov Ministry of Finance eGazette rows (277899, 277893, 277892) were already present in the live queue; no duplicates were added. The adjacent IFSCA commodity-trading rows 277890/277891 were not treated as tax instruments.
- Historical official state-tax candidates added: **4** (three Gazette bundles and one commencement notification), all with official PDF URLs. These are historical backfill, not new publications in this discovery window.
- New verified PDFs: **0**. Actual LFS payload bytes added: **0**. No PDF was archived in this pass.

## Historical candidates added to the queue

The official Tamil Nadu Stationery and Printing Department catalogue and linked Government Gazette PDFs were opened and parsed by the web reader. The following records are queued with separate publication/effective dates:

1. `tamil-nadu-tax-acts-22-24-2026-gazette-397` — Extraordinary Gazette No.397, 15-Sep-2026, Part IV—Section 2. One official PDF contains enacted Tamil Nadu Act 22/2026 (GST Amendment; deemed effective 01-Oct-2023), Act 23/2026 (GST Second Amendment; section 5 deemed effective 01-Apr-2026, sections 2–4 commenced 01-Nov-2026 by later G.O. Ms. No.161), and Act 24/2026 (VAT Second Amendment; effective on publication, 15-Sep-2026). This is enacted legislation, not a Bill. Official PDF: https://www.stationeryprinting.tn.gov.in/extraordinary/2026/397_Ex_IV_2_2026.pdf
2. `tamil-nadu-gst-notifications-138-146-2026-gazette-422` — Extraordinary Gazette No.422, 30-Sep-2026, Part II—Section 2. Seven Commercial Taxes and Registration Department notifications: G.O.Ms.Nos.138, 139, 140, 141, 143, 144 and 146. Effective dates vary across 01-Oct-2023, 20-Oct-2023, 22-Sep-2025 and 01-Feb-2026; each is retained separately. Official PDF: https://www.stationeryprinting.tn.gov.in/extraordinary/2026/422_Ex_II_2_2026.pdf
3. `tamil-nadu-gst-rules-amendment-2026-gos-142-145-gazette-432` — Extraordinary Gazette No.432, 03-Oct-2026, Part III—Section 1(a). SRO A-17(C-1)/2026 (G.O.Ms.No.142), Tamil Nadu GST (Amendment) Rules, 2026, deemed effective 01-Oct-2023; and SRO A-17(C-2)/2026 (G.O.Ms.No.145), Second Amendment Rules, 2026, effective 01-Feb-2026. Official PDF: https://www.stationeryprinting.tn.gov.in/extraordinary/2026/432_Ex_III_1a_2026.pdf
4. `tamil-nadu-gst-second-amendment-act-2026-commencement-go-ms-161-gazette-464` — Extraordinary Gazette No.464, 27-Oct-2026, Part II—Section 2. G.O. Ms. No.161 / Notification II(2)/CTR/842(e)/2026 appoints **01-Nov-2026** for sections 2, 3 and 4 of Tamil Nadu Act 23/2026 to commence. Official PDF: https://www.stationeryprinting.tn.gov.in/extraordinary/2026/464_Ex_II_2_2026.pdf

Catalogue: https://www.stationeryprinting.tn.gov.in/extra_ordinary_lists.php?id=MjAyNg%3D%3D

## Rights and media controls

All four candidates have `collection_permission_status=terms_review_pending`, `permission_granted=false`, and `media_archived=false`. The official site footer links a Web Portal Policies PDF at https://www.stationeryprinting.tn.gov.in/portalpolicies.pdf, but that URL returned HTTP 404. No reproduction licence or written permission was located. The official PDFs were parsed by the web reader, but **no local binary download or %PDF- signature, final-URL, byte-count, SHA-256 or LFS-pointer validation was performed**. The ingestion workflow must skip these candidates until a lawful reuse basis or permission is documented. No third-party mirror was used.

## Live repository state

- Main SHA at start: `34de919688b8194adcd0e6a3c54259f0a054e5b4`.
- Queue commit: `5537635e1c22a50cdad8d964d6c2846f011fda16`; queue blob: `aa58b37358a42f9b4c3234c59b9bf0a9f3315b66`.
- Queue: **913 records / 913 unique / 0 duplicate IDs**; 360 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 500 records with neither direct nor candidate PDF URL.
- Manifest (unchanged): **2,714 records / 2,712 unique IDs / 2 duplicates**; 2,713 downloaded-status records and 1 pending identity-verification record; **1,819,848,171 total declared bytes** (1,819,026,303 downloaded-status bytes).
- Tree/media crosswalk: 4,369 entries; 2,724 PDF-named paths; 2,457 LFS pointer-text files (322,010 Git bytes); 2,436 pointers match manifest paths and declare 1,556,439,188 LFS payload bytes; 21 pointer paths remain unmatched (one Finance Act 2025 path and 20 sample fixtures); 267 ordinary-Git PDFs total 258,143,183 Git bytes. Pointer text is not payload. Full LFS payload rehash was not performed.
- Protected records: CBDT Notification 121/2026 (421,278 bytes; SHA/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`) and DGIT(Systems) Notification 3/2026 (929,515 bytes; SHA/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`) remain downloaded; their current 131-byte LFS pointer texts match manifest OID and size. Neither was requeued. This is a pointer cross-check, not a fresh payload rehash.

## Workflow and source status

- Latest scheduled Actions run #940: failed before visible steps; job runner ID 0 and zero steps.
- Latest observed Actions run #941 (workflow_dispatch, attempts 1–3): failed before visible steps; runner ID 0, zero steps; job-log retrieval returned 404 `BlobNotFound`. No collector execution, runner-side source probe, download attempt or LFS upload is evidenced. The exact platform startup cause is not exposed.
- Run #941: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43484054669
- Workflow YAML retains discovery-first hourly cron `21 * * * *` UTC. The separate hourly automation remains enabled with no end date; no pause or disable action was taken.
- Web-only sources that responded: Tamil Nadu official Gazette catalogue/PDFs; Income Tax e-Filing Latest News; eGazette search index; ITAT pronouncement listings; Delhi High Court pronouncement list. These do **not** establish GitHub Actions runner reachability.
- Web/direct-access blockers: Tamil Nadu Gazette policy PDF returned 404 (rights unresolved); eGazette direct open is unavailable in the web reader and prior runner TLS certificate verification failure persists; CBIC Tax Information Portal direct open timed out and prior runner TLS issuer-chain failure/502 remains; CESTAT final-order search is CAPTCHA-gated; GSTAT prior runner TLS handshake failure persists. No CAPTCHA or TLS bypass was attempted.
- ITAT and Delhi High Court 13-Nov surfaces exposed pronouncement lists, not signed substantive tax decision bodies.

## Highest-value gaps still open

Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history; original Income-tax Act 2025 and section-wise commencement/version history; full enacted Finance Act 2010 and year-wise Finance Act/Bill/memorandum series; Income-tax Rules 1962/2026 amendment chains, corrigenda, annual forms and schemas; as-enacted CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; state GST Acts/rules/notifications across all States (Tamil Nadu is only an initial catalogue); treaty texts/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies; and the 21 unmatched LFS pointer paths.

**Coverage remains incomplete.** No subject/year catalogue is declared reconciled.
