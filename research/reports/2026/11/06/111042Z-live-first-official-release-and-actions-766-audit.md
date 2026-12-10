# Live-first official release and Actions #766 audit

**Checked:** 2026-11-06 16:40:42 IST (2026-11-06T11:10:42Z)  
**Discovery window:** 2026-11-06T10:47:40Z–2026-11-06T11:10:42Z  
**Main SHA at start:** f61d2c4dd1ce1369bf145fcc64280dc93e9d364b  
**Tree SHA at start:** 91c0cd35039fb7b018859385cf0a8c6cc6681ded (4,167 entries; not truncated)

## Executive result

No new unrepresented official Indian tax-law publication, substantive tax judgment or historical catalogue candidate was found in this discovery window. Existing high-priority items were rechecked idempotently. No new queue ID was added.

**Media delta:** 0 new verified PDFs; 0 actual LFS payload bytes added; 0 download attempts; 0 retrieval/validation failures. The latest Actions run concluded successfully but did not perform an eligible download. A successful workflow conclusion is not treated as ingestion.

## 1. Official-source discovery

### Income Tax Department
The official e-Filing Latest News/download indexes were checked. The latest identified item remains CBDT Notification No. 141/2026, S.O. 6016(E), with the portal entry dated 06-Nov-2026, instrument dated 04-Nov-2026 and deemed effective date 01-Apr-2026. It is already in the queue as incometax-notification-no-141-2026-50653d77, correctly classified as a statutory notification and permitted for accurate reproduction with source acknowledgement. The official PDF text identifies the notification and S.O. number, but the runner has not yet validated the raw binary. Respect the existing per-item cooldown until 2026-11-07T08:46:29Z. It is not in the manifest.

Notification 139/2026 is already archived. The live manifest records 320,031 bytes, SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a, first_page_identity_verified=true, the official source/final URL and the archive path. The live Git LFS pointer has the same SHA-256 OID and size 320,031. Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and were not requeued.

Official links: [Income Tax Department Latest News](https://www.incometax.gov.in/iec/foportal/latest-news); [Notification 141/2026 PDF](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf); [Notification 139/2026 PDF](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-No-139-2026.pdf).

### CBIC and GST Council
The official Tax Information Portal's latest visible dated batch remains 28-Oct-2026. Actions #766 reached the CBIC-GST sitemap/home and CBIC Courier advisory/news indexes; no new candidate was identified. A successful direct runner retrieval of the Tax Information Portal itself was not established in #766; prior direct attempts had TLS/timeout problems.

The GST Council's latest visible press release remains the 57th meeting recommendations dated 08-Oct-2026. Its latest listed newsletter is the 85th edition for April 2026. Recommendations/FAQs remain nonbinding until implemented by operative instruments. No new candidate was added.

Official links: [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/); [CBIC-GST sitemap](https://cbic-gst.gov.in/sitemap.html); [GST Council press releases](https://gstcouncil.gov.in/press-release); [GST Council newsletters](https://gstcouncil.gov.in/gst-council-newsletter).

### DGTR / SETU
The 06-Nov Ceramic Tablewares PUC/PCN methodology communication is already queued as dgtr-puc-and-pcn-of-ceramic-c2a62548. The 05-Nov CPVC, PTOP and T-shaped guide-rails procedural notices and the 04-Nov Penicillin G, 6-APA, Caprolactam, Pentaerythritol, Soda Ash and Copper Tubes items are also already represented. The Penicillin G and 6-APA records preserve the discrepancy between DGTR case-page dates of 04-Nov and SETU's displayed future date of 08-Nov; the future date is not treated as already published. DGTR's website policy requires prior email permission for reproduction; affected media remain held. The 06-Nov Aluminium Wire entry is a hearing scheduled for 15:30 IST, not a newly published substantive tax-law instrument.

Official links: [DGTR](https://www.dgtr.gov.in/en); [SETU Notifications](https://www.setu.dgtr.gov.in/Notifications).

### Supreme Court
The official Latest Orders page was checked through the 06-Nov-2026 15:48:50 IST upload batch. Commissioner of Sales Tax, Odisha v. Adhunik Metaliks Ltd. (order date 28-Oct; uploaded 06-Nov at 12:09:40 IST) remains queued as metadata-only. The viewer exposes a loading HTML shell; no direct official PDF or substantive order body was resolved. No other tax-related title was identified in the visible latest batch.

Official link: [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/).

### eGazette and India Code
The Actions #766 eGazette listing step completed with strict TLS verification: 0 new candidates, 3 already-queued skips. This confirms listing reachability only, not successful binary retrieval. The India Code homepage responded; no new Act or amendment candidate was identified.

Official links: [eGazette](https://egazette.gov.in/); [India Code](https://www.indiacode.nic.in/).

## 2. Latest GitHub Actions run

[Actions run #766](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42203861672)

- Event: push; run head SHA: be5c7c5229a3cb3cf7c2cfa0df769a9ff37c51e7.
- Conclusion: success.
- Started: 2026-11-06T10:35:39Z; completed: 2026-11-06T10:47:42Z.
- Official portal crawler: 50 pages checked; 35 responded; 15 index failures; no new direct PDF candidate.
- eGazette: strict TLS succeeded; 0 new candidates; 3 already queued.
- Download attempts: 0; download failures: 0; new verified PDFs: 0; actual new LFS bytes: 0.
- Permission skips: 359; per-item retry-cooldown skips: 10 (egazette.gov.in and www.incometax.gov.in).
- Portal crawler manual cooldown skips: 1 for www.incometaxindia.gov.in; the headless API was not called because its manual cooldown runs until 2026-11-07T01:47:53Z after 11 prior HTTP 403 responses.
- Existing priority LFS objects reverified: 31, totalling 35,470,260 existing payload bytes; 0 priority-media failures.

The 35,470,260 bytes are existing payloads reverified, not new uploads. The manifest's latest run summary at 2026-11-06T10:53:40Z independently records 0 attempts, 0 new files, 0 bytes, 0 failures, 359 permission skips and 10 item cooldown skips.

## 3. Runner host observations

Responded in Actions #766: www.incometax.gov.in, indiacode.gov.in, cbic-gst.gov.in, courier.cbic.gov.in, gstcouncil.gov.in, www.gstcouncil.gov.in, dgtr.gov.in (general/case pages), setu.dgtr.gov.in / www.setu.dgtr.gov.in, www.sci.gov.in, and egazette.gov.in listing.

Failed: four gstat.gov.in endpoints returned CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate; eleven selected dgtr.gov.in/en/node/... pages timed out while other DGTR pages responded.

Cooldown / unresolved: www.incometaxindia.gov.in headless API is on manual cooldown until 07-Nov-2026 01:47:53 UTC; the Notification 141 PDF item is on cooldown until 07-Nov-2026 08:46:29 UTC. CESTAT remains CAPTCHA-gated from prior checks; no bypass. The CBIC Tax Information Portal direct fetch remains unresolved. No TLS verification was disabled.

## 4. Live repository state

### Manifest
- Records: 2,706; downloaded: 2,705; pending identity verification: 1.
- Manifest-declared bytes: 1,815,976,514; downloaded-record declared bytes: 1,815,154,646; pending declared bytes: 821,868.
- Pending record: egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate; first-page identity remains unresolved.

### Queue
- Records / unique IDs: 450 / 450; duplicate IDs: 0; blank IDs: 0.
- Direct PDF URLs: 302; candidate-only PDF URLs: 10; neither URL: 138.
- Reconciled serialized size: 1,725,851 UTF-8 bytes / 1,724,267 Unicode code points.

### Tree and media integrity
- Recursive tree: 4,167 entries, not truncated; PDF paths: 2,715; manifest PDF records: 2,695.
- Missing manifest PDF paths: 0; unindexed documents/official PDF paths: 0.
- Priority LFS audit: 31 existing payloads reverified (35,470,260 bytes); full LFS payload/hash audit remains incomplete.

### Protected records
- Notification 121/2026: 421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f; LFS pointer OID/size match.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15; LFS pointer OID/size match.
- Notification 139/2026: 320,031 bytes; SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a; first-page identity and LFS pointer OID/size match.
- Notification 141/2026: queued, not in manifest, raw runner binary validation pending.

## 5. Historical backfill

No historical candidate or PDF was added in this pass. The highest-value unresolved areas remain:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules, 1962/2026 with amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially missing or rights-held 2009–2013 components.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC GST/customs/central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty texts, protocols and effective dates.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court/High Court/ITAT/CESTAT/GSTAT judgments and orders.
9. Full LFS payload/hash/path-to-manifest reconciliation.

Coverage is not complete. Rights, source reachability and catalogue gaps remain documented blockers.

## 6. Schedule and repository update

The repository workflow still declares the hourly cron 21 * * * * UTC and supports manual dispatch. The separate hourly automation was directly observed enabled, with no end date. The workflow's enabled-state API flag was not independently queried in this pass.

The queue, source registry, coverage snapshot, backfill plan and latest-run index were reconciled against the live state. The manifest and workflow were left unchanged because no media or workflow-code change was justified. The report is committed with the documentation checkpoint; its commit SHA is recorded in the Git history.
