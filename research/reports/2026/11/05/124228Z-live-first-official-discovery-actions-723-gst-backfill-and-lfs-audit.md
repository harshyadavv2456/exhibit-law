# Live-first official discovery, Actions #721–#723, GST backfill and LFS audit

**Checked:** 5 November 2026, 18:12 IST (12:42 UTC).
**Main SHA at read:** `cab2c80099935fb20d7010e32caa3de2de2a669c`.
**Tree SHA at read:** `65f58ef9599a9f7d3571cbd61cbe3d8062f9ff10` (4,140 entries; untruncated).

## 1. New official publication discovery

**New primary-verified tax-law instruments: 0. New substantive tax judgments: 0. New verified PDF binaries: 0.**

Actions #722's Supreme Court catalogue pass examined 14 order-list candidates and added 14 new queue IDs. The candidates include income-tax, customs, central-excise/service-tax and GST party names, including PCIT v POSCO India, Airbus Group India v Commissioner of Central Excise/Customs/Service Tax, Commissioner of Customs v Face It Systems, Commissioner of Customs v Danish Impex, Om Siddh Vinayak Impex v Commissioner of Customs, DCIT v Naresh Aggarwal and SKG Metal Trading v Commissioner CGST. The official viewer links are HTML shells; no direct official PDF URL or order binary was resolved. They remain metadata-only candidates and are not classified as substantive judgments from titles alone.

Actions #723 checked 40 official portal pages and found no new direct PDF candidates. Latest authority observations:
- Income Tax Department: latest dated news item checked was 3 November; Notification 139/2026, G.S.R. 961(E), dated 30 October, introducing Rule 189A/Form 112A, is already archived by Actions #719.
- CBIC: latest confirmed dated Tax Information Portal batch was 28 October; the 09/2026 and 10/2026 rate-notification candidates remain queued, with PDF identity/effective-date checks pending.
- eGazette: Gazette 277668 dated 4 November remains queued; direct binary validation is held by active source cooldown.
- GST Council: 57th meeting recommendations dated 8 October remain nonbinding until implemented through operative instruments.
- ITAT: 5 November cause/pronouncement lists are procedural listings, not individually verified judgments.
- GSTAT: no new judgment binary verified; E-Journal catalogue currently reports judgments through 31 August.
- CESTAT: CAPTCHA-gated search; no bypass attempted.

## 2. Actions results and actual media delta

| Run | Trigger/result | New verified PDFs | Actual new LFS bytes | Other verified work |
|---|---|---:|---:|---|
| [#719](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42011933836) | Manual, success | 1 | 320,031 | Notification 139/2026 archived; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9` |
| [#720](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42016142537) | Scheduled, success | 0 | 0 | No ingestion attempts |
| [#721](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42020155319) | Manual, success | 0 | 0 | 30 priority PDFs verified; 34,807,855 existing payload bytes reverified |
| [#722](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42028343306) | Manual, success | 0 | 0 | 14 new Supreme Court order-list candidates added; no direct PDF URLs |
| [#723](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42028409305) | Manual, success | 0 | 0 | 40 pages checked; 30 priority PDFs verified; 34,807,855 existing payload bytes reverified |

Actions #723 exact ingestion counters: 0 download attempts, 0 download failures, 0 new PDFs, 0 new LFS bytes. It skipped 313 permission-held candidates, 8 source-cooldown candidates, 8 manual-cooldown candidates and 1 per-item retry-cooldown candidate. Cooldown counts overlap and must not be summed as unique items. The 30-object priority LFS audit had 0 media/first-page failures, 2 constituent-instrument mappings pending and 1 explicit identity recheck pending.

The `ITD-HEADLESS FAIL ... empty response` string in #721/#723 appears inside a passing unit-test block and is a simulated test diagnostic, not a live source request. Runtime portal discovery correctly reported the headless API as unchecked under the active cooldown.

Notification 139/2026 is now a manifest `downloaded` record with a 320,031-byte payload, SHA-256 above and a 131-byte LFS pointer matching its OID/size. The 320,031 bytes were uploaded by #719, not #721–#723.

## 3. Live manifest, queue and tree

| Metric | Live value |
|---|---:|
| Manifest records | 2,705 |
| Downloaded records | 2,704 |
| Pending records | 1 |
| Manifest-declared bytes | 1,815,294,397 |
| Downloaded-record declared bytes | 1,814,472,529 |
| Pending-record declared bytes | 821,868 |
| Queue candidates | 397 |
| Queue IDs unique | 397 |
| Queue candidates with PDF URLs | 255 |
| Queue candidates without PDF URLs | 142 |

The only pending manifest record remains Titanium Dioxide Gazette 277401 (821,868 declared bytes), awaiting first-page identity verification.

Queue counter correction: the serialized queue is now 1,511,647 UTF-8 bytes after the new discovery/audit metadata. `scripts/queue_io.py` defines `queue_character_count` as a compatibility alias for UTF-8 byte length, not Unicode code points. Both `queue_character_count` and `queue_utf8_bytes` are now synchronized to the actual serialized byte count, and regression tests cover this.

Tree crosswalk: 4,140 entries, 2,714 PDF paths, 2,694 manifest PDF records, 0 missing manifest PDF paths and 0 unindexed official PDF paths. Twenty unmanifested PDFs are under `samples/`. There are 2,447 pointer-sized PDF Git blobs and 267 raw Git PDF blobs totalling 258,143,183 Git-blob bytes. Pointer-sized counts are not a verified LFS object count; raw Git PDF bytes are not LFS payload bytes. Full LFS payload/hash audit remains incomplete.

Protected pointer checks: Notification 121/2026 (421,278-byte payload; 131-byte pointer), DGIT(Systems) Notification 3/2026 (929,515; 131), Finance Act 2025 (1,280,178; 132) and Notification 139/2026 (320,031; 131) all have pointer OIDs/sizes matching manifest declarations. The 30-object Actions priority audit independently reverified 34,807,855 existing payload bytes; these are not new uploads.

## 4. India–Brazil DTAA metadata — now scheduled for actual LFS verification

The official 14-page Income Tax Department PDF for Notification No. 39/2026, S.O. 1647(E), dated 30 March 2026, states:
- Protocol signed at Brasilia: 24 August 2022.
- Entry into force: 18 October 2025.
- Article 22(2)(a): provisions have effect in India for income arising in any previous year on or after 1 April immediately following the calendar year in which the Protocol enters into force; this yields 1 April 2026.

Existing manifest record `cbdt-notification-39-2026-india-brazil-protocol` declares 662,405 bytes and SHA-256 `68bf5c69c906acf1d6815fbff869275c7992456908be84759f4941c6e8bb536c`. Its committed 131-byte LFS pointer matches the OID and size. However, the manifest has no fresh `media_verification` object for this record, and it was not in the 30-object priority list. The effective-date field remains blank; this report does not promote it to verified.

This commit adds the existing record to `scripts/verify_priority_lfs.py` with first-page and full-document identity groups, including Notification 39/2026, S.O. 1647(E), the signature date, entry-into-force date and Article 22(2)(a) rule. It extends metadata reconciliation to record `effective_date`, `protocol_signed_date`, `entry_into_force_date` and their legal bases only after the actual materialized LFS PDF passes `%PDF-`, pointer OID/size, SHA-256, PDF parsing, first-page identity and full-document mapping. A regression test covers the date logic. The next workflow run will perform the actual payload audit.

A separate queue candidate `cbdt-notification-39-2026-india-brazil-dtaa-protocol` remains `terms_review_pending` and is not removed until the existing manifest media passes that audit.

## 5. Historical GST metadata crosswalk

| Act | Enactment | Commencement |
|---|---|---|
| CGST Act 12/2017 | 12 April 2017 | 22 June 2017 for sections 1–5, 10, 22–30, 139, 146, 164 (G.S.R. 605(E)); 1 July 2017 for remaining specified provisions (G.S.R. 658(E)) |
| IGST Act 13/2017 | 12 April 2017 | 22 June 2017 for sections 1–3, 14, 20, 22 (G.S.R. 603(E)); 1 July 2017 for sections 4–13, 16–19, 21, 23–25 (G.S.R. 662(E)) |
| Compensation Act 15/2017 | 12 April 2017 | All provisions 1 July 2017 (G.S.R. 700(E)) |
| UTGST Act 14/2017 | 12 April 2017 | Unresolved from an official source in this run; no inference |

These are metadata-only checks. India Code reproduction terms remain under review; no new GST Act PDF was downloaded or uploaded.

## 6. Source blockers and cooldowns

- GSTAT: four strict-TLS issuer-chain failures on `/announcements`, `/Whats-new`, `/explore-service` and `/orders`.
- CBIC Tax Information Portal HSN explorer: one strict-TLS issuer-chain failure on `/explore-hsns-cess`.
- eGazette: active cooldown until 6 November 2026, 07:05:12 UTC.
- Income Tax headless document API host: active cooldown until 6 November 2026, 01:38:15 UTC after repeated HTTP 403s; not queried while active.
- Per-item retry cooldown: one skip on the older ITR-7 post-processing FAQ PDF (source path 2023-11; last attempt 5 November 03:21:26 UTC), not Notification 139/2026; 24-hour retry window ends 6 November 03:21:26 UTC.
- CESTAT case-law search remains CAPTCHA-gated; no bypass.
- India Code direct catalogue retrieval timed out in web research and the runner's India Code seed yielded no extractable links; official search-index metadata was used only for metadata, not PDF media.

Runner-accessible hosts during the 40-page sweep included Income Tax e-Filing, CBIC-GST, CBIC courier advisories, GST Council, DGTR and SETU-DGTR. TLS verification remained enabled throughout.

## 7. Schedule and historical gaps

The repository workflow YAML declares `21 * * * *` UTC. Latest scheduled run observed in the latest 20 runs is #720 (5 November 11:05:56 UTC); #721–#723 were manual dispatches. No later scheduled event was visible in that run window. The independent GitHub workflow enabled-state API flag was not directly retrievable, so its state is not asserted. The separate hourly automation is confirmed enabled with no end date.

Highest-value historical gaps remain: Income-tax Act 1961 as enacted and amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda (six 2009–2013 items remain rights-held); original GST Acts and amendments; CBIC notifications/circulars/orders; DTAA/TIEA/MoU texts and protocols; annual forms/schemas/validation rules; and substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders.

**No subject/year catalogue is declared complete.**
