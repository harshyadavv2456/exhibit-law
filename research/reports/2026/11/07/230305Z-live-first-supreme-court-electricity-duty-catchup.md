# NeuroTrom live-first run report — 7 November 2026, 04:33 IST / 2026-11-06T23:03:05Z

## Executive result

- No new, previously unrepresented official Indian tax-law publication was confirmed in the interval after the previous manifest checkpoint at 2026-11-06T22:45:50Z.
- One missed, recent Supreme Court order candidate was added to the queue: **M/S Birla Jute and Industries Ltd. v. State of Madhya Pradesh**, Diary No. 28083/2024, order date 5 November 2026, listing upload 6 November 2026 at 17:18:35 IST.
- This is a metadata-only catch-up candidate, not a verified judgment PDF and not a newly published instrument since the previous check.
- New verified PDFs: **0**. Actual new LFS payload bytes: **0**.

## 1. Supreme Court candidate added

The official [Supreme Court Latest Orders listing](https://www.sci.gov.in/latest-orders/) records:

- Case: M/S Birla Jute and Industries Ltd. v. State of Madhya Pradesh.
- Diary No.: 28083/2024.
- Order date: 5 November 2026.
- Uploaded: 6 November 2026, 17:18:35 IST (11:48:35 UTC).

The official [Madhya Pradesh High Court case roster PDF](https://cdnbbsr.s3waas.gov.in/s3ec0490f1f4972d133619a60c30f3559e/uploads/2026/05/2026050436.pdf) identifies the same Diary No. and the linked lower-court references RP 947/2022 (8 May 2024) and WA 301/2006 (16 March 2022). It lists the Chief Engineer (ED) and Chief Electrical Inspector among respondents, indicating an electricity-duty dispute. The official [Supreme Court advance cause list](https://api.sci.gov.in/jonew/cl/advance/2026-04-24/M_J.pdf) also identifies Diary No. 28083/2024.

The Supreme Court order body and direct PDF binary remain unresolved. The candidate is therefore classified as `court-order-pending-classification`, with provisional electricity-duty relevance. No holding or outcome is inferred, and `pdf_url` remains blank.

Queue ID: `sc-order-diary-28083-2024-2026-11-05`.

## 2. Official-release discovery

No new, previously unrepresented official tax-law publication was confirmed.

- Income Tax e-Filing: Notification 141/2026 (dated 4 November, posted 6 November) remains queued; Notification 139/2026 remains archived. No later statutory update was visible.
- DGTR: 6 November final findings and procedural notices were already represented. Findings remain recommendations, not duty-imposition notifications.
- Supreme Court: latest visible uploads remained 6 November; Actions #806 examined 18 candidates (16 from the dedicated latest-orders page and two homepage panels), added zero automatically, and resolved zero direct PDF URLs. The Birla Jute case was identified by a separate crosswalk using the official MPHC roster.
- CBIC-GST and CBIC Courier: runner listings responded, with no new candidate.
- GST Council: latest visible press release remained 8 October 2026.
- eGazette: strict-TLS listing responded, with zero new candidates.
- India Code: homepage responded but exposed zero parseable links.
- GSTAT: no new binary order verified; the runner could not complete strict-TLS requests.
- No new treaty/TIEA publication or substantive ITAT/CESTAT/GSTAT judgment PDF was verified.

## 3. Latest completed ingestion run — Actions #806

[GitHub Actions #806](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42305837719) completed successfully (manual dispatch).

| Metric | Result |
|---|---:|
| Source pages checked | 50 |
| Pages responding | 36 |
| Index failures | 14 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| New LFS payload bytes | 0 |
| Permission skips | 371 |
| Per-item retry-cooldown skips | 10 |
| Existing priority LFS objects reverified | 31 |
| Existing payload bytes reverified | 35,470,260 |
| Priority LFS verification failures | 0 |

The 35,470,260 bytes are previously archived payloads reverified, not new uploads.

The official portal crawler checked 50 pages and found no new direct PDFs. Responding source groups included Income Tax e-Filing (10 pages), India Code (1), CBIC-GST (3), CBIC Courier (2), GST Council (3 across two hostnames), DGTR (15) and SETU (2). Four GSTAT endpoints failed strict TLS certificate-chain verification; ten selected DGTR nodes timed out.

The eGazette listing request completed with strict TLS and returned zero new candidates. The Supreme Court discovery step examined 18 listing candidates and resolved zero direct PDF URLs.

The zero-attempt result is explained by existing holds: the two permission-granted direct-PDF records are Notification 141/2026 and the older ITR-7 post-processing FAQ, both still inside per-item cooldowns at this checkpoint. The FADS guidance record is HTML-only. The remaining skipped candidates lack an established reproduction basis or are explicitly permission-gated.

## 4. Live archive snapshot

- Queue before this update: 477 unique records, zero duplicates.
- Queue after this update: **478 unique records**, zero duplicates.
- Manifest: **2,706 records**, 2,705 downloaded-status and one pending.
- Manifest-declared bytes: **1,815,976,514**.
- Manifest last updated: 2026-11-06T22:45:50Z. Its last-run summary predates this queue-only update and remains at 477 queued records.
- Pending manifest record: Titanium Dioxide Gazette 277401, 821,868 declared bytes, first-page identity unresolved.

The manifest was not modified because no new media passed validation.

### Protected notification records

The live manifest still contains independently verified media records:

- Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; matching LFS pointer size.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; matching LFS pointer size.
- Notification 139/2026 remains downloaded and verified.
- Notification 141/2026 remains queued, not archived.

Notification 121/2026 and Notification 3 of 2026 were not requeued.

## 5. Retry holds and source blockers

- Notification 141/2026: existing per-item retry cooldown until 2026-11-07T08:46:29Z.
- ITR-7 post-processing FAQ: existing per-item retry cooldown until 2026-11-07T03:40:53Z.
- Legacy IncomeTaxIndia headless API: skipped without a request because its manual 24-hour cooldown remains active until 2026-11-07T01:47:53Z after 11 prior HTTP 403 responses.
- GSTAT: four strict-TLS certificate-chain failures; no TLS verification was disabled.
- DGTR: ten individual catalogue-node timeouts; general pages responded.
- CESTAT remains CAPTCHA-gated; no bypass was attempted.
- CBIC Tax Information Portal candidate URL for Circular 47/2026-Customs returned HTTP 502 in separate research. That circular remains secondary-only and unverified from a primary binary.

## 6. Historical backfill

No historical PDF was added. Highest-priority gaps remain:

1. Original Income-tax Act, 1961 and complete amendment history.
2. Income-tax Act, 2025 and Income-tax Rules 1962/2026.
3. Finance Acts, Bills and memoranda by year, especially 2009–2013.
4. Original CGST/IGST/UTGST/Compensation Acts and amendments.
5. CBIC GST/customs/central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty texts and protocols.
7. Annual forms, instructions, FAQs and validation schemas.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.
9. Full LFS payload/hash/path reconciliation.

No subject/year catalogue is declared complete.

## 7. Repository changes

- Added the Birla Jute Supreme Court order candidate once, with blank `pdf_url` and provisional tax relevance.
- Reconciled queue count, unique-ID count, URL counters, and byte/code-point audit fields.
- Updated `research/LATEST.md` and added this report.
- Added the official MPHC/Supreme Court Special Lok Adalat roster to `source-registry.json` as a web-only cross-reference; runner reachability is explicitly `not_tested`.
- Updated `COVERAGE.md` and `backfill-plan.md` to record state electricity-duty and comparable state fiscal-levy case law as an open, uncompleted subfamily.
- Left the manifest unchanged because no new media passed validation; no subject/year catalogue is declared complete.

The separate hourly automation remains enabled with no end date. The repository workflow YAML declares `21 * * * *` UTC. The latest visible scheduled run is #801 (21:34:41Z); no schedule-triggered run at or after the expected 22:21Z slot appears in the latest run list. #806 (22:35:11Z) was a manual dispatch. The cause and workflow enabled-state API flag are not exposed; do not infer that the workflow is disabled. The next expected cron slot is 23:21Z.
