# Live-first Supreme Court, DGTR and queue reconciliation

**Run time:** 6 November 2026, 18:36:14 IST / 13:06:14 UTC  
**Repository:** harshyadavv2456/NeuroTrom-legal  
**Latest observed main commit before this report:** 368582a47754638fe61ed9e549a0b534c0b9dc12

## Executive result

- New official-source queue records committed after the 18:04 IST checkpoint: **9** (5 current-release candidates and 4 historical DGTR candidates).
- These records were already present in live main before this scheduled pass; this pass did not add duplicate queue IDs.
- Newly confirmed high-value tax judgment: **Arjun Flour Mills v. State of Odisha Finance Department Secretary & Ors.**, Supreme Court judgment dated 4 November 2026, listed on the official homepage and uploaded 6 November at 16:19:01 IST. Its existing queue record was already promoted to recent priority on 5 November. The official viewer still returns an HTML loading shell, not a verified PDF.
- New verified PDFs in the latest manifest summary: **0**.
- Actual new LFS payload bytes: **0**.
- Latest manifest run summary (12:58:07 UTC): 473 queued, 0 attempted, 0 new files, 0 bytes downloaded, 0 bytes archived, 473 remaining. The exact failures_this_run field was not exposed by the large-file reader; no download attempt is reported.
- Latest portal-discovery summary (12:57:52 UTC): 50 pages checked, 0 new candidates, 16 index failures.
- Historical candidates added in the same recent queue commits: 4. No historical PDF was archived.

## 1. Live repository state

### Main and blob SHAs

- Main commit observed: 368582a47754638fe61ed9e549a0b534c0b9dc12.
- download-queue.json blob: acae434c2216bcdb8811caa77df6f77209792089.
- download-manifest.json blob: 1f0401f7fffa2382ccbda0eed4c563219f8af1c3.
- source-registry.json blob: 9872e6fc0f9a0632e325861f3f9fb5e1c91775da.
- LATEST.md blob: 39ec89ad2193de29268e01bd7adb7e52e9bb56e1.
- COVERAGE.md blob: d9a3b374fead27e30c0fd2cd46632b2608bd4dc5.
- backfill-plan.md blob: 9abc7ad335e929df8256be766d5b5726cf089a69.
- ingest-official-pdfs.yml blob: af2cc2dcef11e9cbecd332df238a211e47ec56ac.

The connected private-repository reader returned the current blob SHAs but did not return the contents of the large queue, manifest or source-registry JSON files. A fresh recursive tree SHA/count was also not available. No full-tree or full-array reconciliation is claimed.

### Queue

The latest live integrity audit records:
- 473 queue records and 473 unique candidate IDs.
- 0 duplicate IDs and 0 blank IDs.
- 1,790,396 UTF-8 bytes and 1,788,738 Unicode code points.

The compatibility queue_count field embedded in the manifest remains stale at 450. The latest queue integrity audit and manifest last_run_summary both report 473; use 473 as the current queue count. URL subtype counters were not independently recomputed from the full queue array in this pass.

### Manifest

The latest verified manifest checkpoint remains:
- 2,706 records.
- 2,705 downloaded.
- 1 pending identity-verification record.
- 1,815,976,514 manifest-declared bytes.

The pending record is Titanium Dioxide Gazette 277401, with 821,868 declared bytes and unresolved first-page identity. Declared bytes are manifest claims, not a fresh independent LFS payload total.

Protected records remain unchanged:
- CBDT Notification 121/2026: 421,278 bytes, SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes, SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15.
- CBDT Notification 139/2026: 320,031 bytes, SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a.

Notification 141/2026 remains queued and is not counted as archived.

## 2. Official-source discovery and queue delta

The 18:04 IST LATEST checkpoint stated 450 queue records, but that count was stale: the live queue had already reached 464 by the 12:27 UTC parent state. Two subsequent queue commits then added 6 and 3 records respectively, bringing the current audited queue to 473.

### Five current-release candidates added after the 18:04 checkpoint

1. **Supreme Court — Commissioner of Income Tax (Judicial)-3, New Delhi v. Standard Operating Procedure of the Income Tax Department through its Commissioner**; SLP(C) No. 13113/2017, Diary 9871/2017, order date 6 November 2026. Official listing metadata only; order body/direct PDF unresolved.
2. **Supreme Court — M/s ABB India Limited v. Commissioner of Customs**; Diary 61284/2026, order date 5 November 2026. Official listing metadata only; order body/direct PDF unresolved.
3. **DGTR — Medical Examination Rubber Gloves final findings**; publication 6 November 2026. This is a DGTR final finding/recommendation, not itself a Department of Revenue duty-imposition notification. DGTR reproduction permission is required; media remains held.
4. **DGTR — Isopropyl Alcohol PUC/PCN clarification and extension of questionnaire-response time**; publication 6 November 2026. Procedural investigation communication, not a duty-imposition instrument. DGTR reproduction permission is required; media remains held.
5. **DGTR — Untreated Fumed Silica NCV final findings**; publication 6 November 2026. Final finding/recommendation, not itself a duty-imposition notification. DGTR reproduction permission is required; media remains held.

The additions are recorded in commits:
- 12bb36c64c01e42b93dd811cb2f2dffdee162484 (12:40:58 UTC).
- d39790206e6e077200815d719c55cd6aace6e9fc (12:47:19 UTC).

### Four historical candidates added

- Medical Examination Rubber Gloves oral-hearing rescheduling notice dated 22 April 2026.
- Medical Examination Rubber Gloves initiation notification dated 30 September 2025.
- Untreated Fumed Silica oral-hearing notice dated 1 July 2026.
- Untreated Fumed Silica NCV final findings dated 20 September 2021.

These are historical inventory leads, not newly published 6 November instruments. DGTR reproduction permission remains required before copying media into the archive.

### Arjun Flour Mills — high-priority existing tax judgment

The official Supreme Court homepage lists Arjun Flour Mills v. The State of Odisha Finance Department Secretary, C.A. No. 8763/1994, judgment dated 4 November 2026, uploaded 6 November at 16:19:01 IST. The official viewer URL is:

https://www.sci.gov.in/view-pdf/?diary_no=718521994&from=latest_judgements_order&order_date=2026-11-04&type=j

The viewer returned an HTML loading shell. Secondary legal digests identify the matter as 2026 INSC 1192 and describe a seven-judge sales-tax surcharge reference, but that secondary material is discovery context only. No holding, neutral citation or legal classification is imported into the official archive without the court's own judgment text. The existing queue record was already promoted to recent priority on 5 November; no duplicate was added.

Other new Supreme Court listings were screened. Rohith Nathan concerns OBC creamy-layer/reservation criteria, not tax law; State of Himachal Pradesh v. Union of India concerns hydropower allocation; neither was added as a tax case. Alagawadi Bireshwar Sugars was not classified from its party name alone.

## 3. Other official catalogue checks

The official SETU Notifications catalogue currently shows:
- Pentaerythritol questionnaire-response extension, AD/OI/062/2026, published 6 November.
- CPVC Resin and Compound further questionnaire-response extension, AD/AC/006/2026, published 5 November.
- Pentaerythritol PUC/PCN methodology, published 4 November.
- Soda Ash final findings, published 4 November.
- Plain Copper Tubes and Pipes CVD questionnaire-response extension, published 4 November.
- Aluminium Wire oral hearing, published 6 November.

The 6 November Pentaerythritol extension and Aluminium Wire hearing were already represented in the queue. Membership of the 5 November CPVC extension could not be conclusively reconciled against the large queue blob; treat it as a possible queue-membership gap, not as a confirmed omission. The SETU table also displays 7–8 November future-dated entries; they were not treated as already published.

Official catalogue: https://setu.dgtr.gov.in/Notifications

Other official pages checked:
- Supreme Court homepage and Latest Orders: https://www.sci.gov.in/ and https://www.sci.gov.in/latest-orders/
- Income Tax Department e-Filing: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/
- GST Council press releases: https://gstcouncil.gov.in/press-release
- DGTR: https://dgtr.gov.in/en
- eGazette: https://egazette.gov.in/

No additional unrepresented CBDT/CBIC statutory instrument was verified in this pass. The GST Council's latest visible press release remains 8 October 2026; recommendations are nonbinding until implemented through operative instruments.

## 4. Runner status and blockers

Latest portal-discovery summary at 12:57:52 UTC:
- 50 pages checked.
- 0 new candidates queued in that sweep.
- 16 index failures: one CBIC-GST root handshake timeout, four GSTAT SSL handshake failures, and eleven DGTR node timeouts.
- The four GSTAT errors were SSLV3_ALERT_HANDSHAKE_FAILURE under strict TLS.
- No TLS verification was disabled.

Previously recorded runner-success hosts include Income Tax e-Filing, CBIC-GST/Courier, GST Council, DGTR/SETU and Supreme Court listing pages. Current web research also reached the official Supreme Court and SETU listings. CESTAT remains CAPTCHA-gated; no bypass was attempted. The Supreme Court viewer remains an HTML shell for the identified orders/judgment.

The latest 12:58:07 UTC manifest summary reports zero download attempts and zero new files/bytes. Because no download was attempted, this is a no-ingestion run, not a successful archive run.

The 12:58 manifest checkpoint could not be mapped to a specific Actions run URL using the available private-repository run-list reader. The last independently inspectable run remains Actions #766:
https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42203861672
Do not treat #766 as the 12:58 execution.

## 5. Historical backfill priorities

No historical PDF was added in this pass. Highest-value remaining gaps:
1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules, 1962/2026, including amending notifications and corrigenda.
3. Finance Acts, Bills and memoranda by year, particularly 2009–2013 rights-held components.
4. Original CGST, IGST, UTGST and Compensation Acts, with post-2017 amendments.
5. CBIC GST, customs and central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC, HC, ITAT, CESTAT and GSTAT judgments/orders.
9. Full LFS payload/hash/path reconciliation and searchable case-law indexing.

No subject/year catalogue is declared complete.

## 6. Repository actions and limitations

- No queue or manifest write was made: all nine recent candidate records were already committed in live main, and no PDF passed media validation.
- No LFS media was uploaded.
- The large queue, manifest and source-registry JSON bodies were not returned by the connected reader; their live blob SHAs were recorded, but the files were not rewritten.
- LATEST.md, COVERAGE.md and backfill-plan.md were eligible for factual checkpoint updates.
- The workflow YAML was not modified. Its current cron declaration is 21 * * * *; workflow_dispatch is declared. The independent workflow enabled-state API flag was not queried.
- The separate hourly automation remains active; no pause or cancellation was made.
