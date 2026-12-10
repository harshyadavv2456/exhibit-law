# Live-first official-release sweep and Notification 139/2026 binary-state correction

**Run checkpoint:** 3 November 2026, 17:34:47 IST (2026-11-03T12:04:47Z)  
**Discovery window:** 2026-11-03T11:04:38Z–2026-11-03T12:04:47Z  
**Main SHA at run start:** a982e41fe815b63522132acfb2971daccbc20fd1

## Executive delta

- New primary-verified current tax-law instruments: **0**.
- New queue candidates: **0**.
- New historical candidates: **0**.
- New verified PDFs added to the archive: **0**.
- Actual new Git LFS bytes: **0**.
- Existing candidate enriched: Notification No. 139/2026 now records a previously completed raw-binary verification, without being marked archived.
- Queue: **328 unique candidates**, 0 duplicate IDs.
- Manifest: **2,704 records**, 2,703 downloaded, 1 pending identity review; **1,814,974,366 declared bytes**.

## 1. Current-release discovery

### Income Tax Department

The official latest-news page still shows its 03-Nov-2026 row for CBDT Notification No. 139/2026, G.S.R. 961(E), dated 30-Oct-2026. It was already in the queue, so no duplicate was created.

Official four-page PDF text was inspected. It confirms:
- Income-tax (Eighth Amendment) Rules, 2026.
- Rule 189A, setting conditions for mergers of registered non-profit organisations having the same or similar objects.
- Form No. 112A, to be filed within one month after the end of the month in which the merger takes effect.
- Commencement on Gazette publication, 30-Oct-2026.
- Statutory basis: sections 533, 352(4) (Table Sl. No. 8) and 354A of the Income-tax Act, 2025.

Sources:
- https://www.incometax.gov.in/iec/foportal/latest-news
- https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-No-139-2026.pdf

### eGazette

The visible latest extraordinary listing shows a 03-Nov Ministry of Railways row and a 02-Nov Ministry of Finance government-security auction. The latter is not a tax instrument. No new tax-related instrument was identified in the visible latest rows.

Source: https://egazette.gov.in/

### CBIC

The latest visible dated CBIC batch remains 28-Oct-2026, including Notification 10/2026-Central Tax (Rate), already queued. Direct Tax Information Portal retrieval timed out in this check. No new official circular or notification was verified.

Sources:
- https://cbic-gst.gov.in/sitemap.html
- https://taxinformation.cbic.gov.in/

### GST Council

The official FAQ index lists “FAQs on recommendations of GST Council made in its 57th meeting on 08.10.2026” (550.63 KB). This candidate is already queued. It is explanatory/nonbinding material, not an operative notification. The Council copyright notice requires prior permission for reproduction; the candidate remains on its existing rights hold.

Source: https://gstcouncil.gov.in/faq

### Courts and tribunals

- Supreme Court Latest Orders page returned “No records found”; the 03-Nov oral-mentioning list is not a judgment.
- Delhi High Court’s 03-Nov pronouncement PDFs were inspected. The 14-page combined list and one-page supplementary list contain no tax, GST, customs, income-tax or excise matches. The listed W.P.(C) 13167/2025 concerns Suvan Yaduvanshi v. University of Delhi, not tax.
- No new substantive SC/HC/ITAT/CESTAT/GSTAT judgment or order was verified.

Sources:
- https://www.sci.gov.in/latest-orders/
- https://www.delhihighcourt.nic.in/web/announcements
- https://www.delhihighcourt.nic.in/files/2026-11/announcements/combined_pro_03.11.2026.pdf

## 2. Notification 139/2026 — binary verification versus archival

A prior separate-sandbox verification report dated 10:34Z records:
- Official source URL and final URL: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-No-139-2026.pdf
- HTTP 200; Content-Type application/pdf.
- Actual byte count: **320,031**.
- PDF signature: **%PDF-1.7**.
- SHA-256: **0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a**.
- First-page identity matched to Notification 139/2026, G.S.R. 961(E), Income-tax (Eighth Amendment) Rules, 2026, dated 30-Oct-2026.

Evidence report:
- research/reports/2026/11/03/1035Z-verified-notification-139-2026-direct-download.md

This verification occurred in a separate sandbox, not the GitHub Actions runner. The downloaded artifact was not persisted in the repository or Git LFS. The current orchestration-container re-fetch also failed. No LFS pointer or manifest entry exists.

The queue record was corrected to distinguish:
- raw PDF binary verified: **true**;
- first-page identity verified: **true**;
- actual bytes and SHA-256 recorded: **true**;
- LFS pointer verified: **false**;
- media archived: **false**;
- manifest record: **absent**.

The prior failed 10:05Z probe was retained in the candidate's verification history. The original per-item retry cooldown was preserved: next eligible retry **2026-11-04T09:23:34Z**. The next eligible Actions run must re-fetch with strict TLS, compare the byte count/SHA, then validate the LFS pointer OID/size and create the manifest record. No PDF was uploaded through the Contents API.

## 3. GitHub Actions evidence

### Scheduled run #660

https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41623983732

Event: schedule. Conclusion: success. Completed 2026-11-03T11:04:38Z.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Failed download attempts | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 258 |
| Per-item retry-cooldown skips | 9 |
| Existing priority PDFs verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media/first-page failures | 0 |

The 34,807,855 bytes were existing payloads re-materialized and verified, not new uploads. The run's successful conclusion is not evidence of useful new ingestion because no download attempt was eligible.

### Manual run #658

https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41620464544

This run also made zero download attempts and added zero bytes. It skipped Notification 139/2026 under the existing item cooldown. It did not consume the separate-sandbox binary artifact.

## 4. Live archive reconciliation

| Measure | Value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared total bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Queue candidates | 328 |
| Unique queue IDs | 328 |
| Duplicate queue IDs | 0 |
| Populated PDF URL fields | 216 |
| Blank PDF URL fields | 112 |

The sole pending manifest identity review remains Gazette 277401, Titanium Dioxide. The 139/2026 candidate is not in the manifest.

Protected records were not requeued:
- Notification 121/2026: 421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f.
- DGIT(Systems) Notification 3/2026: 929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15.

Both retain matching manifest/LFS pointer OIDs and sizes and passed the Actions #660 actual-payload/first-page checks.

The manifest totals are declared metadata; a full archive-wide LFS payload rehash was not performed in this run.

## 5. Source hosts and blockers

| Source | Observation |
|---|---|
| Income Tax e-Filing | Latest-news page and official PDF text view reachable via web. Prior separate-sandbox binary download succeeded; current orchestration-container re-fetch failed. Runner ingestion skipped the candidate under cooldown. |
| eGazette | Homepage reachable via web; visible latest rows yielded no new tax item. Direct media remains on per-item cooldown; no TLS bypass. |
| CBIC-GST | Existing runner checks reached sitemap/home, but no new candidate; direct Tax Information Portal retrieval timed out. |
| GST Council | FAQ index reachable; existing 57th-meeting FAQ candidate remains on prior-permission rights hold. |
| Supreme Court | Latest Orders page accessible but returned no records. |
| Delhi High Court | 03-Nov pronouncement index and PDFs accessible; no tax-related matches in the published lists. |
| GSTAT | Runner endpoints continue strict-TLS issuer/handshake failures. |
| DGTR | Three runner catalogue timeouts. |
| Legacy Income Tax API | Eleven previous HTTP 403 failures; cooldown through 2026-11-03T20:15:24Z. |
| India Code | No new source resolution this interval; prior upload-host reproduction-terms review remains open. |
| ITAT / CESTAT | No new substantive individual order verified; ITAT source mapping unresolved and CESTAT search remains CAPTCHA-gated. |

No TLS checks or CAPTCHA protections were bypassed. No third-party mirror was used for official archival media.

## 6. Historical coverage

No historical candidate or historical PDF was added in this interval. Outstanding high-value families remain:
1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 with amendments/corrigenda.
3. Finance Acts, Bills and memoranda by year, especially original 2010–2014 texts.
4. CGST, IGST, UTGST and Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

The last recorded inventory identified 278 archived-but-unindexed documents. The last full LFS hash audit checked 80 of 2,488 tracked objects. Full LFS hash reconciliation and subject/year catalogue reconciliation remain incomplete. No family is declared complete.

## 7. Repository changes

- Updated research/download-queue.json with the verified Notification 139/2026 raw-binary metadata, while explicitly retaining media_archived=false and lfs_pointer_verified=false.
- Updated research/LATEST.md with this checkpoint.
- Updated research/COVERAGE.md with current live metrics and blockers.
- research/download-manifest.json was unchanged.
- research/backfill-plan.md was unchanged because no historical candidate was added.
- .github/workflows/ingest-official-pdfs.yml was unchanged; live cron remains 21 * * * * UTC.
- No PDF media or LFS object was added.

Queue blob after update: 9842830ef79bd1e50d54b475c069fb78d90ee788. Manifest blob: 2d46f71fc4d92477c213f915736fadfc783b6138. The main head at run start was b6c35c84fe9b018039ac8346fc2d278d1c2a41d5.

The private-repository connector exposed main commit, file and blob reads but did not expose a recursive tree endpoint in this run. The main head and critical blob SHAs were verified; a fresh full-tree SHA/count is not asserted.

## 8. Automation status

The separate NeuroTrom Tax-Law Hourly Updates automation remains enabled, hourly and without an end date. The repository workflow YAML still declares cron 21 * * * * UTC. Latest observed scheduled run is #660; its workflow-enabled-state API flag was not directly verified. The 12:21Z slot had not occurred at the 12:04:47Z checkpoint.

**Final status:** no new tax-law PDF or LFS bytes. One already-queued current notification now has verified raw-binary metadata, but still requires an LFS ingestion and manifest record. Archive and historical coverage remain incomplete.
