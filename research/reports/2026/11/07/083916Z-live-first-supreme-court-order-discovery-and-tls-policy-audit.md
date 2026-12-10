# Live-first Supreme Court order discovery and TLS-policy audit

**Checked:** 2026-11-07 14:09:16 IST (08:39:16 UTC)

## Live repository state at start

- Latest main commit before this run's queue write: `35bbb721ac9ea2dba531900f50044926e61b7a19`.
- Current tree enumeration was not exposed by the connected GitHub reader. Commit metadata and critical live file blobs were fetched individually.
- Queue blob SHA before update: `f344bbaab526331bf718573e08fb236267ba6a49`.
- Manifest blob SHA: `d2d483da496bb8149e2f28af6b8e866ac88445f7`.
- Source-registry blob SHA before update: `67aa5c4b972f1cde128954ca9f84e6ae5980a74e`.
- LATEST blob SHA before update: `f08c7fd8fc783feb926595b6084d9f5774c45126`.
- Coverage blob SHA: `de1c12ea15df77f3bf7ed0d89159adddb4eca8b6`.
- Backfill-plan blob SHA: `17f4d715bcd4e316262c47c880442257e1154613`.
- Workflow blob SHA: `61c0968cde5001f7bba0e2ddeae02926a46642f3`.

The 08:35 UTC LATEST checkpoint said 491 queue records, but the actual live queue blob had already grown to 497 records (updated 07:56:38 UTC). The six records missing from that stale checkpoint were six Supreme Court candidates: Wipro Enterprises (Diary 10241/2023), Blackberry India (13521/2024), Provimi Animal Nutrition (45078/2026), Sahani Electricals (37821/2026), Flowmore Ltd. (42365/2026), and Pepsico India Holding (40314/2026). All six were already present in live main before this run's write; none had a direct PDF binary URL.

## Official-source discovery

The official Supreme Court homepage's Orders section displayed two additional clearly tax-related orders uploaded on 7 November:

1. **The Income Tax Officer, Ward 1 Nalgonda v. Veeravelly Srinivas**
   - Diary No. 48662/2026; M.A. No. 3337/2026.
   - Order date: 6 November 2026.
   - Listing upload: 7 November 2026, 13:42:20 IST (08:12:20 UTC).
   - Official viewer: https://www.sci.gov.in/view-pdf/?diary_no=486622026&from=latest_judgements_order&order_date=2026-11-06&type=o
   - Viewer rendered an HTML loading shell; no direct PDF binary was resolved.

2. **Commissioner of Income Tax v. City Managers Association Orissa**
   - Diary No. 7607/2019.
   - Order date: 6 November 2026.
   - Listing upload: 7 November 2026, 13:41:47 IST (08:11:47 UTC).
   - Official viewer: https://www.sci.gov.in/view-pdf/?diary_no=76072019&from=latest_judgements_order&order_date=2026-11-06&type=o
   - Viewer rendered an HTML loading shell; no direct PDF binary was resolved.

The official homepage listing is at https://www.sci.gov.in/ . The two case rows appear in the Orders section. The viewer pages were opened and confirmed as HTML shells, not PDFs. Both candidates were added to the live queue as metadata-only records with blank `pdf_url`, `official_pdf_binary_verified=false`, and substantive classification pending. No legal holding was inferred.

The same homepage's Judgments section lists **State of Karnataka v. M/s Marico Industries Ltd.**, Diary 61704/2026, order/judgment date 4 November, uploaded 7 November 12:49:27 IST. The official case body was not resolved in this pass, and the title alone does not establish the subject. It was not queued as tax law or classified from secondary-source descriptions.

The Income Tax Department homepage currently lists:
- Notification 141/2026, instrument date 4 November, portal publication 6 November, effective 1 April 2026; already queued.
- Notification 139/2026, dated 30 October, published 3 November; already archived.
- FADS rollout and integrated payment-module notices; these are operational HTML announcements, not newly verified PDF instruments.

Official source: https://www.incometax.gov.in/iec/foportal/

The ITAT official notice-board search index shows pronouncement lists uploaded 6 November for Mumbai, Ahmedabad, Jodhpur and Delhi. These are index/list documents, not individual substantive judgments. Direct notice-board retrieval timed out. Official source: https://itat.gov.in/judicial/notice_board

The GST Council's latest visible substantive press release remains the 57th meeting recommendations dated 8 October 2026; recommendations remain nonbinding until implemented through competent legal instruments. Official source: https://www.gstcouncil.gov.in/press-release

No new, previously unrepresented statutory tax instrument or substantive judgment body was verified in this bounded check. The two new Supreme Court order candidates are official listing records, not archived judgment media.

## Queue update

A single authenticated GitHub Contents API text-file update succeeded. No PDF/LFS media was sent through the Contents API.

- Added IDs:
  - `sc-order-diary-48662-2026-2026-11-06`
  - `sc-order-diary-7607-2019-2026-11-06`
- Queue count before: 497.
- Queue count after: 499.
- Unique IDs after: 499.
- Duplicate IDs after: 0.
- Direct PDF URLs: 311.
- Candidate-only PDF URLs: 10.
- No direct/candidate PDF URL: 178.
- Queue updated_at_utc: 2026-11-07T08:39:16Z.
- New queue blob SHA: `e1c31e11e1b2dc5b0bc0a2f4aa5fd4db7fe6f713`.
- Queue update commit: `5aef9102d86113ac90d8cf6ec3b4ce4d925b45ec`.

## Manifest and media

The manifest was not modified.

- Manifest records: 2,707.
- Downloaded-status: 2,706.
- Pending: 1.
- Manifest-declared bytes: 1,816,191,399.
- Manifest updated_at_utc: 2026-11-07T07:56:54Z.
- Manifest blob SHA: `d2d483da496bb8149e2f28af6b8e866ac88445f7`.
- Last persisted downloader summary: 0 attempts, 0 new files, 0 bytes downloaded/archived, 0 failures, 382 permission skips, 9 item cooldown skips; manual source cooldown host `www.incometaxindia.gov.in`.
- Pending item: Titanium Dioxide Gazette 277401, 821,868 declared bytes, first-page identity unresolved.

The 33 `media_verification.status=verified` records in the current manifest represent 36,369,157 existing payload bytes in the priority audit subset. These are not new uploads and are not a full archive-wide LFS audit.

Protected records remain downloaded and verified:
- Notification 121/2026: 421,278 bytes; SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Neither protected notification was requeued. No new PDF was verified and no new LFS payload bytes were uploaded in this run.

## TLS policy incident found in prior checkpoint

The 08:35 UTC report `0835Z-finance-act-2025-live-reverification-and-workflow-trigger.md` explicitly records that its Finance Act 2025 re-fetch used `curl -k` after a certificate error. That bypasses TLS verification and is prohibited by collector policy. That particular re-fetch is not accepted as compliant verification evidence, and it must not be repeated.

The existing Finance Act 2025 manifest record remains unchanged. It has a separate prior scheduled LFS materialized-binary audit dated 2026-11-01T23:17:11Z recording:
- %PDF- signature;
- parsed first-page identity;
- actual byte count 1,280,178;
- SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`;
- matching LFS pointer OID and size.

That prior manifest verification is distinct from the later `curl -k` re-fetch. The insecure re-fetch does not invalidate the previously recorded LFS audit, but it is not independent TLS-verified evidence. This run did not use `curl -k`, `verify=False`, or any TLS bypass. No code-level `curl -k` use was identified in the bounded repository code search; the explicit occurrence is in the 08:35 report.

## Source health and limitations

Latest persisted runner probe (06:54:25 UTC) checked 50 pages: 36 responded, 14 failed.
- GSTAT: four strict-TLS certificate-chain/handshake failures.
- DGTR: ten individual catalogue-node timeouts; general pages responded.
- Legacy Income Tax API: manual cooldown through 2026-11-08T02:36:15Z after eleven HTTP 403 failures.
- CESTAT: last recorded CAPTCHA gate; no bypass.
- India Code: homepage responded, zero parseable links.
- eGazette: last runner strict-TLS listing check succeeded.
- CBIC Tax Information Portal: separate web retrieval returned HTTP 502; runner reachability not confirmed.
- ITAT: search index visible; direct page open timed out.

This run's fresh official-source checks were web-side. No new GitHub Actions runner probe was completed in this session, so the persisted runner status is not represented as a fresh runner test.

## Actions and scheduling

The workflow file still declares cron `21 * * * *` UTC and has workflow_dispatch. The latest persisted schedule observation in the source registry is scheduled run #812 (success). The 08:35 UTC LATEST checkpoint says a workflow_dispatch was queued, but it does not provide the new run ID. The connected GitHub reader did not expose the private repository's current Actions run list or a run ID for that dispatch, so no newer Actions conclusion is claimed here.

The separate hourly NeuroTrom automation remains enabled with no end date. No pause or cancellation was made.

## Historical coverage

Historical coverage remains incomplete. Priority gaps:
1. Original/as-enacted Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Finance Acts/Bills/memoranda by year, especially 2009–2013.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC notifications, circulars, orders and customs instruments.
6. DTAA/TIEA/MoU texts and protocols.
7. Annual forms, FAQs, instructions, schemas and validation rules.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments.
9. Legacy archive media verification: last audited 267 PDFs without modern per-file verification metadata; 187 exact hash matches with current official archive objects and 80 distinct hashes still requiring source, rights, identity and LFS review.

No subject/year catalogue is declared complete.

## Current main

Queue update commit: `5aef9102d86113ac90d8cf6ec3b4ce4d925b45ec`.

The main branch head was rechecked through recent commit search after the queue write. No manifest or PDF/LFS object was changed in this run.
