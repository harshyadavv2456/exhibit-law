# Live-first tax-law release and archive audit — 9 November 2026, 05:21 UTC (10:51 IST)

## Executive delta

- **New official releases confirmed since the 04:12:21Z check:** 0 binding tax instruments, 0 substantive tax-judgment/order bodies, 0 new dated guidance candidates, and 0 new queue IDs.
- **Existing-candidate improvement:** 1 Gazette candidate was enriched with a verified alternate official Income Tax Department PDF reference. Gazette ID `CG-DL-E-04112026-277668` is a probable match to CBDT Notification No. 141/2026 / S.O. 6016(E), but the Gazette-ID mapping is not independently confirmed from the eGazette PDF. The existing Gazette candidate remains metadata-only and pending; no duplicate media was created.
- **New verified PDFs this check:** 0.
- **Actual LFS bytes uploaded this check:** 0.
- **Collector attempts/failures:** 0 collector attempts because no Actions runner reached a workflow step. This is not a successful zero-failure ingestion run.

## Live repository state

- Main before the queue metadata update: `3974472b98c29c4432c28155e21b6b4a86734335`.
- Queue cross-reference update commit: `c091950d8383413f055633b24d5b3842a3cc5d63`.
- Queue: **886** records, **886** unique IDs, **0** duplicates; 336 direct PDF URLs, 58 candidate PDF URLs (53 candidate-only), and 497 with neither direct nor candidate PDF URL. The queue-integrity aliases were recalculated and agree with the 886 live objects.
- Manifest: **2,708** records; 2,707 `downloaded`, 1 `pending_identity_verification`; 2,697 PDF-path records. Manifest-declared bytes: **1,816,515,074 total**, of which **1,811,249,274** are declared for PDF paths.
- The manifest's `last_run_summary` is timestamped 04:39:32Z and records 0 attempts, 0 new files, 0 bytes and 0 failures. It is a metadata refresh, not evidence that the collector ran in this check.

## PDF and Git LFS reconciliation

- Live tree: 2,718 PDF paths; 2,451 pointer-sized LFS blobs containing 321,223 bytes of pointer text; 2,430 pointer paths match manifest records; 21 pointer paths are not represented in the manifest.
- The 2,430 manifest-matched LFS pointers declare **1,553,106,091 payload bytes**. These payloads were not freshly materialized or fully SHA/first-page audited in this check.
- 267 PDFs remain ordinary Git blobs, totalling **258,143,183 bytes**. Do not migrate them through the GitHub Contents API; use an authorized LFS workflow.
- Of the 21 unmanifested pointer paths, 1 is the official-looking Finance Act 2025 path `documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf` (LFS pointer OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`, pointer size 1,280,178 bytes). It is **not** counted as a verified manifest record because the LFS payload was not materialized and identity-checked. The other 20 unmanifested pointers are sample/e-tutorial/synthetic files, not official archive instruments.
- Notification 121/2026 remains `downloaded`: 421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; manifest media-verification fields and the LFS pointer OID/size match.
- DGIT(Systems) Notification 3 of 2026 remains `downloaded`: 929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; manifest media-verification fields and the LFS pointer OID/size match. Neither item was requeued.

## New-release source checks

No new release was confirmed in the check window:

- Income Tax e-Filing latest-news listing: latest entries remain 6-Nov (Notification 141/2026), 3-Nov (Notification 139/2026) and 27-Oct (a proposed rules amendment). These are already represented.
- CBIC-GST homepage responded; its visible “What’s New” items include HSNS Cess Notifications 01–03/2026 and related advisories, already represented. This is not a substitute for the unavailable CBIC Tax Information Portal notification/circular catalogue.
- GST Council archive responded; its latest press release is dated 8-Oct-2026 and concerns the 57th Council meeting. Treat recommendations/press material as nonbinding unless and until implemented by a binding instrument.
- Supreme Court latest-orders page shows 6-Nov-2026 orders uploaded 8-Nov; the visible latest matters are not tax cases. The latest-judgments page returned “No Documents found.”
- DGTR/SETU and ITAT listing searches responded; visible latest entries are dated 6-Nov or earlier and already represented in the queue. A listing/pronouncement sheet is not an individual judgment body.
- MEA Indian Treaties Database search result says the page was last updated 10-Mar-2025; no new 2026 tax treaty/protocol was surfaced in this window.
- India Code direct open timed out and the official search did not surface a new central Finance Act or amendment in this window.

### Verified alternate source cross-reference

The official Income Tax e-Filing PDF at:

`https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf`

has a parsed two-page identity: Notification No. 141/2026, S.O. 6016(E), New Delhi, 4-Nov-2026. It exempts qualifying dividends between IFSC aircraft-leasing units, prescribes Form 1(N), and deems itself effective from 1-Apr-2026. The existing manifest record is `incometax-notification-no-141-2026-50653d77`, 323,675 bytes, SHA-256 `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061`; its live LFS pointer OID and size match the manifest. The official e-Filing latest-news listing dates the posting 6-Nov-2026.

This strongly matches the 4-Nov Gazette listing excerpt for ID `CG-DL-E-04112026-277668`. The queue now records this alternate official source, but the eGazette PDF itself remains unverified and the Gazette-ID cross-reference remains **probable, not confirmed**. No classification, effective date, or archive status was inferred from the Gazette title/index alone.

## Host access and exact blockers

**Accessible in web research (not a runner-side test):** `www.incometax.gov.in`, `cbic-gst.gov.in`, `gstcouncil.gov.in`, `www.sci.gov.in`, `dgtr.gov.in`, `setu.dgtr.gov.in`, and ITAT listing pages. MEA treaty metadata was surfaced through search, but its direct page open did not complete.

**Unavailable or restricted:** `egazette.gov.in` direct retrieval timed out; previous GitHub Actions attempts recorded `SSL: CERTIFICATE_VERIFY_FAILED`, so TLS was not weakened and affected items remain pending/cooldown. `taxinformation.cbic.gov.in` timed out/returned HTTP 502 in direct access. `gstat.gov.in` has prior TLS-handshake/direct-access failures. CESTAT final-order search remains CAPTCHA-gated. India Code direct open timed out. The legacy host `www.incometaxindia.gov.in` remains under the existing 24-hour 403 cooldown until **2026-11-09 17:51:15Z**; it was not retried. eGazette per-item retry cooldowns were respected.

These web checks do **not** establish which hosts are reachable from GitHub Actions. No runner-side source probe occurred.

## Actions and pipeline status

- `.github/workflows/ingest-official-pdfs.yml` still declares `cron: '21 * * * *'` and its code order is discovery-first: eGazette discovery, official portal discovery, Supreme Court discovery, Gazette backfill, metadata reconciliation, priority-LFS verification, then PDF ingestion.
- Latest visible scheduled Actions event remains run **#903**: failure before visible steps. No later scheduled event is visible in the current Actions run list.
- Manual runs **#905** and **#906** failed within about five seconds; run #906 had zero visible steps and its job-log retrieval returned 404 `BlobNotFound`. The minimal runner test (run #1) also failed within five seconds with zero steps.
- Therefore the collector did not execute, no runner-side reachability test occurred, and no post-run manifest/queue/LFS verification was possible. The exact GitHub-side runner/provisioning cause is not exposed by the available job details. Do not attribute this to PDF-source failures or collector code.
- The hourly monitoring automation remains enabled; it was not paused or cancelled.

Actions: [run #906](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42562648393) · [minimal runner test](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42562695578) · [latest visible scheduled run #903](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42552435234).

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and amendment/commencement history; reconcile all Income-tax Act, 2025 versions and effective dates.
2. Original central Finance Acts, Bills and memoranda by year, especially 2009–2014; keep enacted Acts, introduced Bills, components and explanatory memoranda separate.
3. Income-tax Rules 1962/2026, amending notifications/corrigenda, annual forms, instructions, FAQs, schemas and validation rules.
4. CGST/IGST/UTGST/Compensation Acts and amendments; CBIC Rules, notifications, circulars and orders.
5. DTAA/TIEA/MoU protocols, Indian notification counterparts, versions and entry-into-force dates under lawful source terms.
6. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions; resolve the Arjun Flour Mills Supreme Court order lead, Delhi CUSAA 132/2022 permission blocker, Bombay ITXAL/39/2026 official-PDF gap, and older NAA/GSTAT catalogues.
7. Reconcile the one unmanifested official Finance Act 2025 LFS pointer, complete the full LFS payload/hash/first-page audit, and migrate the 267 ordinary-Git PDFs only through an authorized Git LFS workflow.

Coverage is **not complete**. The zero-PDF result is a blocked-run status, not evidence of full coverage or a successful ingestion cycle.
