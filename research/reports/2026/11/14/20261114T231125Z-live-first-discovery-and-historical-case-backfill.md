# Live-first release discovery and historical case-law backfill — 14 November 2026, 23:11:25 UTC

Previous official-source checkpoint: 14 November 2026, 22:10:50 UTC.

## New-release discovery

- **New binding tax instruments verified:** 0.
- **New dated statutory guidance versions verified:** 0.
- **New substantive tax-decision bodies published in this window:** 0.
- **New current-release queue IDs:** 0.
- Three newly surfaced eGazette extraordinary index rows were reviewed: **CG-DL-E-14112026-277910** (Bureau of Indian Standards), **CG-OR-E-14112026-277909** (Ministry of Railways), and **CG-DL-E-13112026-277903** (Ministry of Chemicals and Fertilizers, orthopaedic-device ceiling prices). These are not tax-law instruments and were not queued as tax candidates. The 14-Nov weekly issues **277905–277907** remain the existing unclassified scope-review queue records; their constituent instruments and direct PDF binaries remain unresolved.
- The Income Tax e-Filing latest-news surface still shows Notification **141/2026** (dated 4-Nov, listed 6-Nov, effective 1-Apr-2026) and Notification **139/2026** (dated 30-Oct, listed 3-Nov). Both are already present in the live manifest with status `downloaded`. The 27-Oct Seventh Amendment Rules entry is a proposal, not notified Rules.
- The CBIC Tax Information search surface still shows **10/2026-Central Tax (Rate)** dated 28-Oct as its latest visible notification update. GST Council's last recorded substantive release remains the 57th Meeting recommendations dated 8-Oct, nonbinding until implemented by law.
- No new Supreme Court, High Court, ITAT, CESTAT or GSTAT tax-decision body was verified as newly published in the discovery window.

Official discovery surfaces checked: https://www.incometax.gov.in/iec/foportal/latest-news ; https://taxinformation.cbic.gov.in/ ; https://egazette.gov.in/ ; https://www.gstcouncil.gov.in/ ; https://www.sci.gov.in/ ; https://www.gstat.gov.in/ .

## Historical backfill — one substantive Supreme Court judgment added

Added queue candidate `sc-commissioner-customs-kandla-v-reliance-industries-ca-569-2012-2026-05-25`:

- **Case:** *Commissioner of Customs, Kandla, Gujarat v. M/s Reliance Industries Limited*.
- **Court/citation:** Supreme Court of India, **2026 INSC 536**, Civil Appeal No. 569 of 2012.
- **Judgment date:** 25-May-2026.
- **Official PDF:** https://api.sci.gov.in/supremecourt/2011/36041/36041_2011_15_1501_71505_Judgement_25-May-2026.pdf
- The official PDF text extraction identifies the first page and parses the judgment body. The Court dismissed the Revenue appeal and affirmed CESTAT: n-Hexane was classifiable under CTH 2901.10 and CETH 2901.90 on the record; the Revenue had not proved suitability as motor spirit.
- **Media remains pending.** This run did not download raw PDF bytes or verify the raw `%PDF-` signature, final redirect URL, actual byte count, SHA-256 or LFS pointer. The candidate explicitly records those checks as outstanding. It is not in the manifest and is not claimed archived.

## Live repository and archive state

- Main at run start: `e47d73984f05f1c2a13e4f70400a0a2e74ba8819`; tree SHA: `c983f42833d5e4940e43fda5816f40d09efb23d3`; 4,386 entries, recursive tree not truncated.
- Queue update commit: `d022f2688c53aa4ad20512f444b7b2c504a676b5`; post-update tree SHA: `f77f9b3ead1a406a6d0408951414e45ecbffe4df`.
- **Queue:** 938 records / 938 unique IDs / 0 duplicates; 361 direct PDF URLs; 79 candidate-URL records; 503 records with neither direct nor candidate URL.
- **Manifest:** 2714 records / 2712 unique IDs; 2713 downloaded-status records and 1 pending-identity record; 2,703 PDF paths and 11 non-PDF schema records; **1,819,848,171 manifest-declared bytes**. This is a manifest declaration, not a fresh binary rehash.
- The manifest's last collector summary is timestamped **2026-11-14T20:17:38Z**: 934 queued, 0 attempted, 0 new files, 0 bytes archived, 0 collector failures, 816 permission skips and 9 item retry-cooldown skips. It predates this run and is not presented as a current collector execution.
- The last 22:10 crosswalk found 2,457 LFS pointer texts / 322,010 Git bytes; 2,436 manifest-matched pointers declaring 1,556,439,188 payload bytes; 267 ordinary-Git PDFs / 258,143,183 Git bytes; and 21 unmatched pointer paths (one Finance Act 2025 alias and 20 sample fixtures). Full LFS payload rehash remains outstanding.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain `downloaded`, each with structured `media_verification.status=verified`, raw `%PDF-` signature, byte count and SHA-256 matching the recorded LFS pointer. Neither was requeued. Notification 141/2026 and Notification 139/2026 also remain downloaded.
- No manifest, PDF binary or LFS object was changed in this run; **0 verified PDFs and 0 actual LFS payload bytes were added**.

## Workflow and source-host observations

- Last directly inspectable scheduled Actions run remains **#946**, attempt 3: failed before visible steps (0 steps); job 132605585622; log retrieval returned 404 `BlobNotFound`; no runner allocation and no collector execution. The connected reader did not expose a current Actions run listing for this private repository, so no newer run ID or conclusion is asserted.
- The workflow YAML still declares discovery-first hourly cron `21 * * * *` UTC. Its enabled state is not directly exposed by the current reader; no workflow pause, disable or cancellation was made. The separate hourly automation remains enabled with no end date.
- Web research could read/parse the official `api.sci.gov.in` judgment PDF. The Income Tax e-Filing latest-news search surface, CBIC Tax Information search surface, eGazette recent-issue search surface and GSTAT index search surface returned results; these are web-research observations, not runner reachability tests.
- Direct web opens failed for eGazette (`DisabledError`), the CBIC Tax Information Portal (timeout) and GSTAT (timeout). Prior runner blockers remain: eGazette `SSL: CERTIFICATE_VERIFY_FAILED`; CBIC Tax Information strict-TLS/502; GSTAT strict-TLS handshake failures; ITAT direct-page timeout; CESTAT CAPTCHA gate.
- `www.incometaxindia.gov.in` remains under manual HTTP 403 cooldown until **2026-11-15T04:20:21Z**; it was not retried. No TLS verification was disabled and no Gazette-ID PDF URL was guessed.

## Highest-value historical gaps still open

Original/as-enacted Income-tax Act, 1961 and amendment/commencement chain; Income-tax Act, 2025 provenance and amendments; year-wise Finance Acts/Bills/memoranda 2009–2014 (especially enacted Finance Act, 2010); Income-tax Rules, 1962/2026 and amending notifications/corrigenda/forms/schemas; CGST/IGST/UTGST/Compensation Acts and post-2017 amendment chains; CBIC notification/circular/order series; DTAA/TIEA/MoU/protocol texts; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; full LFS payload rehash and reconciliation of the 21 unmatched pointer paths.

**Coverage remains incomplete.** No subject/year catalogue is marked complete.
