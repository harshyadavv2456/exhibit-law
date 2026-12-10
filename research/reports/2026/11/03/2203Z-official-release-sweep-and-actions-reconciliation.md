# Official-release sweep and Actions reconciliation — 3 November 2026, 03:33 IST

**Check time:** 2026-11-02 22:03:24 UTC  
**Previous checkpoint:** 2026-11-02 21:04:14 UTC  
**Main SHA at start:** `5a0f880c2c99c1741992bca1ab76d775f83d4869`  
**Tree SHA at start:** `540be6eda9ed7de086e9a548a35876083605a1e7`

## 1. New-release discovery

**New primary-verified tax-law instruments: 0.**

- New statutory/rule/notification/circular/order candidates: 0.
- New official guidance candidates: 0.
- New substantive tax judgments/orders: 0.
- New historical candidate IDs: 0.
- Existing candidates materially enriched: 0.
- New verified PDF binaries: 0.
- Actual new LFS bytes uploaded: 0.

### Official listings reviewed

- **eGazette:** The latest visible extraordinary entry was Gazette ID 277575, published 2 November 2026, concerning Rural Development grievance-redressal rules and outside tax scope. The latest visible Ministry of Finance row was Gazette ID 277574, published 1 November 2026; it is already in the queue. The official index title is truncated and the exact instrument identity/direct official PDF remain unresolved. No classification was inferred from the index alone. Official portal: https://egazette.gov.in/
- **Income Tax e-Filing:** The FADS landing page, FAQ, payment user manual and Form 1 user manual were reviewed. These are HTML pages; no direct PDF attachments or fixed publication/revision dates were found. The existing candidate `incometax-fads-2026-official-guidance-pack-html` already covers this material. The 27 October update resolving to Notification 137/2026 is already represented in the manifest and was not requeued.
  - https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%20assets%20of%20small%20taxpayers
  - https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%20assets%20of%20small%20taxpayers-faqs
  - https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%2520assets%20of%20small%20taxpayers-um
  - https://www.incometax.gov.in/iec/foportal/newdownloads/form%201%20of%20fads-um
- **CBIC:** The latest visible dated Tax Information Portal item remains Notification 10/2026-Central Tax (Rate), dated 28 October 2026, already queued. No new instrument was verified.
- **GST Council:** The latest visible recommendations remain those of the 57th meeting dated 8 October 2026. They remain nonbinding until implemented through operative instruments.
- **Delhi High Court:** The 3 November combined pronouncement schedule (14 pages) and supplementary schedule (one page) were inspected. No substantive tax judgment was identified. The supplementary schedule concerns W.P.(C) 13167/2025, Suvan Yaduvanshi v. University of Delhi, not a tax matter. Schedules were not treated as judgments.
  - https://delhihighcourt.nic.in/files/2026-11/announcements/combined_pro_03.11.2026.pdf
  - https://delhihighcourt.nic.in/files/2026-11/announcements/03112026.pdf
- **Supreme Court:** Cause-list/latest-information material was distinguished from judgment text. No new substantive tax order or direct judgment PDF was verified.
- **ITAT:** No new substantive judgment PDF was verified; administrative/bench/cause-list material was not promoted to case law.
- **CESTAT/GSTAT:** No new substantive judgment PDF was verified. Known CESTAT search CAPTCHA and GSTAT strict-TLS issues remain.
- **DGTR:** No new dated substantive instrument was verified.

No new candidate was added. Gazette 277574 remains an already queued, unclassified official-index lead pending exact primary identity and binary retrieval.

## 2. Latest repository Actions run

[Actions #646](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41529686033)

- Event: `workflow_dispatch` (manual), not `schedule`.
- Conclusion: `success`.
- Created: 2026-11-02 21:35:11 UTC.
- Completed: 2026-11-02 21:38:37 UTC.
- Head SHA: `158498972dbe474bd79cf9eeb7e355ddb0ce5488`.

| Metric | Actual result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes uploaded | 0 |
| Permission skips | 253 |
| Ingestion-stage source cooldown skips | 0 |
| Ingestion-stage manual cooldown skips | 0 |
| eGazette per-item retry-cooldown skips | 9 |
| Remaining queue | 323 |

**Interpretation:** the workflow completed successfully, but no eligible download was attempted. This is not a successful media-ingestion run.

### Existing LFS priority verification

The priority verifier materialized and checked 30 existing PDFs totalling **34,807,855 bytes**, with zero media/first-page failures. This is existing media re-verification, not new upload. Two constituent mappings and one explicit recheck remain pending.

The protected files were included in this verification:
- Notification 121/2026 — 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3/2026 — 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.
- Notification 137/2026 / Rule 281A and Form 173A — 2,070,763 bytes; SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`.

For all three, the current LFS pointer OID and size match the manifest. None was requeued.

## 3. Runner discovery and source health

The official portal discovery job checked **40 pages** and found zero new candidates. It recorded seven index failures:

- GSTAT: four strict-TLS issuer-chain failures (`SSL: CERTIFICATE_VERIFY_FAILED`); TLS verification was not disabled.
- DGTR: three request timeouts.

One portal-discovery manual cooldown skip prevented the Income Tax headless API check. The 24-hour HTTP 403 cooldown for `www.incometaxindia.gov.in` is recorded through 2026-11-03 20:15:24 UTC. The headless API was not retried.

Successful page retrievals included:
- `incometax.gov.in`: latest news, ITR/downloads, FADS landing page, FAQ and user manuals.
- `indiacode.gov.in`: homepage (the crawler exposed zero links/PDF links in this pass).
- `cbic-gst.gov.in`: homepage and sitemap.
- `courier.cbic.gov.in`: advisory and news pages.
- `gstcouncil.gov.in`: press-release and homepage.
- `dgtr.gov.in` and `setu.dgtr.gov.in`: some pages retrieved; three DGTR timeouts remain.

The eGazette live discovery added zero candidates and skipped three already queued. The ingestion stage skipped nine items under per-item eGazette retry cooldown. No binary download attempt occurred in this run.

Other known blockers:
- `egazette.gov.in`: prior strict-TLS certificate-verification failure; nine per-item cooldown skips.
- `gstat.gov.in`: four latest strict-TLS issuer-chain failures.
- `dgtr.gov.in`: three latest timeouts; reproduction permission remains a separate hold for restricted material.
- `www.mea.gov.in`: HTTP 403 cooldown recorded through 2026-11-02 23:30:05 UTC.
- `cestat.gov.in`: Final Order Search is CAPTCHA-gated; no bypass attempted.

No TLS checks were disabled, no CAPTCHA was bypassed, and no reproduction-permission hold was bypassed.

## 4. Live archive and queue

### Manifest

| Metric | Live value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending records | 1 |
| PDF records | 2,692 |
| Downloaded PDFs | 2,691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total declared bytes | **1,814,315,486** |

The one pending manifest PDF is Gazette 277401, Titanium Dioxide, awaiting identity verification.

### Queue

- 323 candidates.
- 323 unique IDs.
- 0 duplicate IDs.
- 211 have a PDF URL; 112 do not.
- Queue blob SHA: `dd4a02ea59aacc30ea272e762d0e575cd3d6c0e7`; queue was unchanged.

### Full recursive main-tree crosswalk

- Tree entries: 4064; truncated: false.
- PDF paths: 2712.
- Manifest PDF paths missing from tree: 0.
- Extra PDF paths: 20; all 20 extras are sample/fixture paths.
- Unmanifested non-sample PDF paths: 0.

This is a complete path crosswalk, not a full rehash of every LFS object.

## 5. Historical backfill

No new historical candidate or PDF was added in this pass.

The consolidated Income-tax Act 1961 India Code bitstream URL is already present in the queue, but reproduction terms remain unresolved. It is not the original as-enacted Act; the exact consolidated cutoff remains unknown. The original Gazette text and full amendment chain remain open.

Historical integrity backlog:
- 278 archived-but-unindexed documents.
- 2,488 tracked LFS objects.
- Only 80 objects hash-checked in the last recorded audit.
- Full LFS hash audit incomplete.
- Subject/year catalogue reconciliation incomplete.

Highest-value gaps:
1. Original/as-enacted Income-tax Act 1961 and full amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Year-wise Finance Acts, Bills and explanatory memoranda.
4. Post-2017 CGST/IGST/UTGST/Compensation Acts and CBIC rules/notifications/circulars/orders.
5. DTAA/TIEA/MoU texts and protocols, including the India–USA Indian-notified PDF, reproduction terms and effective-date discrepancy.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

No subject/year family is complete.

## 6. Scheduling observation

The separate **NeuroTrom Tax-Law Hourly Updates** automation is directly confirmed enabled, hourly, with no end date. It was not paused or cancelled.

The repository workflow YAML declares `21 * * * *` UTC. The latest scheduled Actions event in the current run list is #645 at 20:49:16 UTC; #646 at 21:35:11 UTC is a manual dispatch. No 21:21 UTC schedule event appears in the latest 20-run listing. The next 22:21 UTC slot had not yet occurred at this check. The repository workflow's independent enabled-state API flag was not directly verified; this is an observability warning, not proof that it is disabled.

## 7. Repository reconciliation

The queue and manifest were not changed because no new candidate or PDF was verified. This report and the latest/coverage/backfill/source-registry checkpoints record the fresh evidence. No PDF or LFS media was written.

**Bottom line:** no new primary-verified tax-law publication or PDF this pass; 0 new LFS bytes. Thirty existing priority PDFs (34,807,855 bytes) were re-materialized and verified. The live archive remains 2703 manifest records and 1,814,315,486 declared bytes; queue 323 unique candidates. Historical coverage remains incomplete.
