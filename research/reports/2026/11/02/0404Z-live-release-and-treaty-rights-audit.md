# NeuroTrom AI Tax-Law Collector — live release, treaty-rights and integrity audit

**Run timestamp:** 2026-11-02 04:04:31 UTC (09:34:31 IST)  
**Main at start:** `47d4c412b2c385118fd644fbc53c470899870f4a`  
**Manifest blob:** `bb4265cb259b4add649565d325e7049efc7c0da0`  
**Queue blob:** `015208ea99be078c2c472cf2fd1d0c0bd898f02d`  
**Source registry blob:** `44e80a750946086cb2dedc88d540e33918ac8c6e`

## Executive result

- New primary-verified 2026 tax-law publications: **0**.
- New recent-release queue candidates: **0**.
- New verified PDF binaries: **0**.
- Actual new LFS bytes uploaded: **0**.
- Two historical treaty-implementation notification candidates added to the queue, both held pending source terms and the existing HTTP 403 cooldown.
- Existing Notification S.O. 5611(E) / Gazette 277118 was found already archived and independently verified in Actions #631. A prior run's statement that it was absent was incorrect.
- The MEA reproduction-permission gap is now enforced in both the downloader and portal candidate builder.
- Nine recent Gazette attempts failed strict first-page identity; their 24-hour retry timestamps are now aligned.

## 1. New-release monitoring

No new primary-verified publication was found since the preceding official portal sweep.

Official checks:
- Income Tax e-Filing: latest visible dated news remains 27 October 2026.
- CBIC: latest visible circulars remain 256/02/2026-GST and 255/01/2026-GST.
- GST Council: 57th-meeting recommendations dated 8 October remain the latest identified recommendations; nonbinding until implemented by operative instruments.
- Supreme Court: no new substantive tax judgment PDF verified.
- ITAT: latest visible 30 October items are primarily procedural cause/pronouncement lists, not individual judgments.
- CESTAT: final-order search remains CAPTCHA-gated.
- GSTAT: the 1 November bench-reconstitution notice is already queued; the same title also appears in an older 1 August announcement, so no duplicate PDF is assumed.
- Gazette 277574 (1 November) is already queued as listing-only; its direct PDF is unresolved.

## 2. Notification S.O. 5611(E) — existing archived media verified

The live manifest already contains:
- Document ID: `cbdt-notification-so-5611e-2026-india-mauritius-protocol`
- Gazette ID: `CG-DL-E-13102026-277118`
- Official URL and final URL: `https://egazette.gov.in/WriteReadData/2026/277118.pdf`
- Archive path: `documents/official/notifications/income-tax/2026/cbdt-notification-so-5611e-2026-india-mauritius-protocol-0501ae60287f.pdf`
- Actual bytes: **554,833**
- SHA-256 / LFS OID: `0501ae60287f3525d1debb28ebc3bb26290ae9656b9c4351f334800c8a9fc523`
- LFS pointer size: **554,833**
- First-page identity: S.O. 5611(E), India–Mauritius DTAA Protocol.

Actions #631 materialized and verified this object as one of 30 existing priority PDFs. The pointer SHA/size matches the manifest. It was not a new upload in this run.

**Metadata issue:** the existing `legal_status_note` incorrectly describes the notification as being under section 90. The Gazette transcription identifies section 159(1) of the Income-tax Act, 2025; the 2024 Protocol entered into force on 10 August 2026 and Article 3(2) gives effect from that date. The first-page identity and binary are verified, but full-document identity groups are now required before correcting the legal note and promoting the effective date. The next priority LFS audit will check section 159(1), the 2024 Protocol, Article 27B and both relevant dates.

## 3. Historical treaty candidates added

1. **Notification No. 18/2017, S.O. 935(E)** — Third Protocol to the India–Singapore DTAA.
   - Publication: 23 March 2017.
   - Protocol signed: 30 December 2016.
   - Entry into force: 27 February 2017.
   - Article 13 paragraphs 4A–5 and Article 24A: 1 April 2017.
   - Article 28A: 27 February 2017.
   - Official Income Tax Department PDF URL recorded; binary not verified.

2. **Notification No. 68/2016, S.O. 2680(E)** — 2016 Protocol to the India–Mauritius DTAA.
   - Publication: 10 August 2016.
   - Protocol signed: 10 May 2016.
   - Entry into force: 19 July 2016.
   - Articles 1, 2, 3, 5 and 8: fiscal years beginning on/after 1 April 2017.
   - Article 4: AY 2018-19 onwards.
   - Articles 6 and 7: 19 July 2016.
   - Official Income Tax Department PDF URL recorded; binary not verified.

Both candidates have `terms_review_pending` and the legacy Income Tax India HTTP 403 cooldown through 2 November 19:42:39 UTC. No third-party mirror is accepted.

## 4. MEA rights correction

MEA Copyright Policy: `https://www.mea.gov.in/copyright-policy-mea.htm` states that site contents may not be reproduced partially or fully without due permission.

Both MEA-hosted treaty candidates now carry explicit written-permission holds:
- `dtaa-mauritius-protocol-2024-mea`
- `dtaa-singapore-third-protocol-2016-mea`

The India–Mauritius 2024 protocol text is already present in the archived Gazette S.O. 5611(E) PDF; the standalone MEA copy is metadata-only and must not be retrieved from Box or reproduced without permission. The Singapore 2016 MEA copy is held while the separate Income Tax Department implementing notification is pursued.

A host-level MEA permission guard was added to both `scripts/ingest_official_pdfs.py` and `scripts/queue_official_portal_backfill.py`, including apex/www cooldown normalization and regression tests.

## 5. Live archive and tree

| Metric | Verified value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending records | 1 |
| PDF records | 2,692 |
| Downloaded PDFs | 2,691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total declared bytes | 1,814,315,486 |
| Queue candidates after update | 309 |
| Unique queue IDs | 309 |
| Recursive tree entries | 4,043 |
| PDF paths in tree | 2,712 |
| Missing manifest PDF paths | 0 |
| Extra sample/fixture PDFs | 20 |
| Unmanifested non-sample PDFs | 0 |

The one pending manifest PDF remains Gazette 277401 (Titanium Dioxide), 821,868 declared bytes, first-page identity unresolved.

## 6. Collector attempts and Actions — keep the two sources distinct

The latest manifest `last_run_summary` at **03:47:40 UTC** records:
- Attempts: **9**
- Failures: **9**
- New files: **0**
- Bytes downloaded/archived in summary: **0**
- Source cooldown skips: 2
- Manual source cooldown skips: 2
- Permission skips: 239

All nine attempt errors are strict first-page identity mismatches, not successful archive events:
- Gazette 277540 — required Income-tax / Eighth Amendment Rules / G.S.R. 961(E).
- Gazette 277542 — Customs / cotton.
- Gazette 277456 — 57th GST Council services recommendations.
- Gazette 277441 — CGST Act / Finance Act 2026 commencement.
- Gazette 277451 — CGST Rules / e-invoice.
- Gazette 277454 — 57th GST Council recommendations.
- Gazette 277401 — Titanium Dioxide / customs anti-dumping.
- Gazette 277417 — seamless tubes / anti-dumping sunset review.
- Gazette 268972 (2025) — S.O. 6153(E) / HSNS Cess Act commencement.

The queue now sets each next-eligible retry to 24 hours after its actual attempt (3 November 03:47:11–03:47:31 UTC). Do not relax identity groups; inspect the actual page-1 image/text and exact official source first.

This manifest summary is distinct from GitHub Actions:
- [Scheduled Actions #630](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41378399914): success; 0 download attempts, 0 failures, 0 new PDFs, 0 new LFS bytes.
- [Manual Actions #631](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41378515750): success; 0 download attempts, 0 failures; 30 existing priority PDFs materialized and verified, **34,807,855 existing bytes**, 0 priority failures, 1 constituent mapping pending, 1 explicit recheck pending.

The 34,807,855 bytes were existing LFS payloads materialized, not new uploads. Notification 121/2026, DGIT(Systems) Notification 3/2026 and S.O. 5611(E) were among the verified objects.

## 7. Source hosts and blockers

Runner observations from the latest portal sweep:
- eGazette: listing discovery works; nine individual PDF attempts failed first-page identity.
- Income Tax e-Filing: latest news accessible.
- CBIC-GST, Courier CBIC and GST Council: public indexes accessible.
- India Code `.gov.in`: runner reported expired TLS certificate at 03:47:08 UTC; keep candidates pending.
- GSTAT: four strict-TLS handshake failures across announcements/What's New/explore/orders.
- DGTR: three specific case-page timeouts; other indexes worked.
- Income Tax India: 11 HTTP 403 responses; cooldown through 19:42:39 UTC.
- MEA: HTTP 403; cooldown through 23:30:05 UTC and written permission required regardless of cooldown.
- CBIC Tax Information Portal: previous TLS issuer cooldown expired at 01:17:20 UTC, but no fresh runner probe is evidenced; web retrieval timed out.
- CESTAT: case-status pages discoverable; final-order search CAPTCHA-gated.

## 8. CESTAT status conflict — not archived or queued

Official CESTAT search-index snippets report Sodexo connected appeals as disposed with Final Order A/86223-86232/2026 dated 8 October 2026. Directly opened official case-status pages for diaries 87549/2018 and 88219/2018 still show Pending and next hearing 18 August 2026. The final-order search is CAPTCHA-gated.

This is a source conflict. It is recorded in the source registry, not queued as a verified judgment, and no secondary copy is used as official media.

## 9. Historical gaps remain

- Original/as-enacted Income-tax Act 1961 and complete amendment history.
- Income-tax Act 2025 and Rules 1962/2026 with amendments/corrigenda.
- Year-wise Finance Acts, Bills and memoranda.
- Post-2017 GST Acts, Rules and CBIC subordinate instruments.
- Treaty texts and implementing notifications by country/year.
- Annual forms, instructions, FAQs, schemas and validation rules.
- Substantive SC/HC/ITAT/CESTAT/GSTAT decisions.
- 278 archived-but-unindexed documents.
- Full LFS hash audit beyond the last 80 checked files.

No subject/year catalogue is declared complete.

## 10. Automation and workflow status

The separate NeuroTrom Tax-Law Updates automation was directly checked: enabled, hourly, no end date, current execution in progress.

Repository workflow YAML retains cron `21 * * * *` UTC. Latest observed scheduled repository run is #630 at 02:33:52 UTC; #631 was manual. No later scheduled event appears in the latest 20 runs. The repository workflow's enabled flag is not directly exposed, so no independent enabled-state claim is made.

## Next actions

1. Let push-triggered validation and ingestion run after this checkpoint.
2. Inspect the full-document mapping for S.O. 5611(E); only then correct the manifest section and effective date.
3. Keep MEA treaty PDFs permission-held.
4. Retry Income Tax India candidates only after the 403 cooldown and terms resolution.
5. Retry the nine identity-mismatch Gazette items only after 3 November 03:47 UTC and after page-1 inspection.
6. Continue new-release discovery before historical backfill on every run.


## Execution correction — 2 November 2026, 04:18 UTC

The first code/documentation commit `3e17f44dbeeb52d0bffe0ba77abe21bb35216268` did not persist the two queue additions. It also wrote an empty `research/source-registry.json` blob because the large-file fetch result was not copied into the Git tree content. This caused push-triggered ingestion Actions #632 to fail at `scripts/reconcile_archive_metadata.py` while parsing the empty registry. The run stopped before priority LFS verification, downloads or media commit; **0 PDFs and 0 LFS bytes** were added. The source registry is restored from its prior verified blob in this follow-up, and the two historical treaty candidates are now persisted. The queue count is 309 after this correction.

Actions #632 completed official portal discovery before the reconciliation failure: 40 pages checked, 0 new direct PDFs, 8 index failures, one manual Income Tax India cooldown skip; Supreme Court discovery added 0 candidates; eGazette historical expansion added 0 candidates. The 8 index failures were India Code expired TLS, four GSTAT TLS issuer failures and three DGTR timeouts.

The Notification S.O.5611(E) full-document verifier group now matches the Gazette wording “sub-section (1) of section 159”, rather than assuming the compact form “section 159(1)”.
