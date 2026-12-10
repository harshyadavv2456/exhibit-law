# Live-first official discovery and archive integrity reconciliation — 6 November 2026, 10:42 IST (05:12 UTC)

## Executive result

- Discovery window: 2026-11-06 04:51:39–05:12:10 UTC, following the latest completed collector run.
- Newly verified official tax-law instruments: **0**.
- Newly verified substantive tax judgments/orders: **0**.
- New queue IDs in this discovery window: **0**.
- New verified PDF binaries: **0**.
- Actual new LFS payload bytes: **0**.
- The latest queue contains **438** unique candidates. The latest manifest contains **2,706** records: 2,705 downloaded and one pending.
- The separate hourly automation is enabled, has no end date, and this run is in progress. No schedule or automation setting was changed.

## Official-source discovery

### Income Tax Department / e-Filing

The official [News & e-Campaigns listing](https://www.incometax.gov.in/iec/foportal/latest-news) currently shows 3-Nov-2026 as its latest dated statutory update: Notification 139/2026 dated 30-Oct-2026, already represented in the archive. The 27-Oct entry for Notification 137/2026 is labelled “proposed”, but its linked PDF is the final G.S.R. 901(E), dated 19-Oct-2026, making the Income-tax (Seventh Amendment) Rules, 2026 (Rule 281A/Form 173A). It is already archived; do not requeue it. The portal's 24-Sep entry for Notification 121/2026 and its 21-Sep entry for DGIT(Systems) Notification 3/2026 are also existing protected records.

### CBIC / GST Council

- The CBIC Tax Information Portal root timed out in this web check. The latest runner discovery (Actions #755) successfully checked CBIC-GST and CBIC Courier indexes but found no new candidate. The last confirmed dated Tax Information Portal batch remains 28-Oct-2026.
- The [GST Council What's New listing](https://www.gstcouncil.gov.in/what-s-new?page=0) currently lists the 57th-meeting recommendations and related FAQs as its newest substantive GST items. The recommendations remain recommendations until implemented by the competent instrument; they are not independently operative law.

### Gazette

The [eGazette host](https://egazette.gov.in/) timed out in web access and remains under the existing runner cooldown until 2026-11-06 07:05:12 UTC. No new Ministry of Finance/CBDT/CBIC instrument was independently verified in this window. Do not retry the host before cooldown expiry and do not disable TLS verification.

### Courts and tribunals

The [Supreme Court Latest Orders listing](https://www.sci.gov.in/latest-orders/) was updated on 6-Nov-2026 at approximately 10:26 IST. The 20 visible latest entries contain no identifiable income-tax, GST, customs or excise matter. The collector's latest Supreme Court crosswalk examined 16 earlier candidates and resolved zero new IDs and zero direct order-PDF URLs. The latest ITAT cause/pronouncement lists are schedules, not substantive judgments. No new substantive tax judgment was added.

## Latest completed ingestion evidence

[Actions #755](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42163397541) completed successfully as a **manual workflow_dispatch**, not a scheduled event.

| Metric | Result |
|---|---:|
| Official index pages checked | 50 |
| Pages responding | 35 |
| Index failures | 15 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Existing priority LFS payloads verified | 31 |
| Actual existing payload bytes reverified | 35,470,260 |
| Priority-media failures | 0 |
| Permission skips | 349 |
| Source/manual cooldown skips | 8 |
| Per-item retry cooldown skips | 1 |

The 15 index failures comprised four GSTAT strict-TLS certificate-chain failures and eleven DGTR case-node timeouts. The eight source/manual cooldown skips concern eGazette and the legacy Income Tax host; they are not additive counts. One ITR-7 FAQ candidate remained under per-item retry cooldown. Two constituent-instrument mappings and one explicit identity recheck remain pending in the priority audit.

Actions #754 was also a successful manual dispatch with no download attempts. The latest scheduled repository-workflow event is still [Actions #744](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42136400537), created 2026-11-06 00:22:56 UTC. No scheduled event after #744 appears in the latest 100-run list. The workflow YAML still declares `21 * * * *` UTC, but its independent enabled-state flag could not be directly verified through the available connector. The separate hourly automation is independently confirmed enabled and has no end date.

### Manifest/Actions timestamp discrepancy

The live manifest's `last_run_summary.time_utc` is 04:58:42 UTC, while Actions #755's log summary is timestamped 04:51:34 UTC. Their counts agree (438 queued, zero attempts, zero failures, zero new files and zero bytes), but the later manifest timestamp cannot be mapped to a later Actions run: #755 is the latest workflow run in the repository list. Preserve this as an unresolved provenance/timestamp discrepancy; do not invent a run ID.

## Live main/tree/queue/manifest reconciliation

- Main at the start of this pass: `6d4339ce7b3fe5059fca44ec95100d2197bdd392`.
- Main tree: `d60ace9c9d34607d460b85524ff0b36422f20a40`, 4,156 entries, not truncated.
- Queue blob: `7c467e3ffe2da3040d1e44762b2be7f232f92756`, 1,676,711 bytes.
- Manifest blob: `7d834dfffbd29e4f8895ddf51721a12a4a02e468`, 5,207,685 bytes.
- Source-registry blob at read: `0d5310d1e70438b2462a5883d8d2e7b80135e00f`.
- Queue: 438 records, 438 unique IDs, zero duplicate IDs, 291 with PDF URLs and 147 metadata-only. Exact serialized size: 1,676,711 UTF-8 bytes and 1,675,137 Unicode code points.
- Manifest: 2,706 records, 2,705 downloaded, one pending; 1,815,976,514 manifest-declared bytes (1,815,154,646 downloaded; 821,868 pending). The pending record is Titanium Dioxide Gazette 277401, awaiting first-page identity verification.

### Path crosswalk

- 2,715 PDF paths in the recursive tree; 2,428 under `documents/official/`.
- 2,695 manifest PDF records and 11 manifest JSON-schema records.
- Zero manifest paths missing from the tree.
- Twenty unmanifested PDF paths are sample artifacts outside `documents/official/`; no unindexed official PDF path was found.
- 2,448 PDF Git blobs are pointer-sized (<200 bytes), including all 2,428 official PDF paths and 20 sample PDFs.
- 267 non-pointer-sized PDF Git blobs total 258,143,183 Git bytes. These are raw Git blobs, not LFS payload bytes.
- Pointer shape is not proof that an LFS payload is retrievable. The full LFS payload/hash audit remains incomplete; only the 31 priority objects above were actually pulled and verified in Actions #755.

### Protected notification checks

The live manifest and pointer files still match the previously verified payloads:

| Instrument | PDF payload bytes | SHA-256 |
|---|---:|---|
| Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3/2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |
| Notification 137/2026 | 2,070,763 | `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b` |

Each pointer is 131 bytes and carries the matching OID and payload size. Actions #755 included the three objects in its 31-object priority verification. They were not requeued. Pointer size is not counted as payload size.

## Historical backfill finding: Income-tax Act, 1961

The official India Code catalogue identifies Act 43 of 1961, enacted 13-Sep-1961, with general commencement on 1-Apr-1962. The official [India Code PDF route](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=a1961-43.pdf&type=actfile) was opened for text inspection. It identifies the Act, but the extracted document is only 200 pages / 9,633 text lines and ends mid-section 35AD at printed page 200. The first-page text also carries the caveat “Subject to verification and confirmation by the Department.” Its body contains later amendment footnotes (including amendments effective through at least 2018), so it is a later amended/partial text, not the original as-enacted Act and not a complete consolidation.

This is a discovery/identity observation only. No raw PDF bytes were downloaded, no `%PDF-` signature was checked, no runner final URL/byte count/SHA-256 was obtained, no LFS pointer was created, and reproduction permission remains unresolved. Do not archive it as the complete Act or use it as a substitute for the original 1961 Gazette. The separate original-as-enacted candidate and consolidated-text candidate remain pending.

Official source URLs:
- [India Code Act catalogue](https://www.indiacode.nic.in/handle/123456789/2435?col=123456789%2F1362&view_type=search)
- [India Code bitstream candidate](https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf)
- [Official upload-domain text route](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=a1961-43.pdf&type=actfile)

## Source blockers and reachability

Runner-confirmed responding sources in Actions #755: Income Tax e-Filing, CBIC-GST, CBIC Courier, GST Council, DGTR (partial) and SETU-DGTR. The Supreme Court listing was examined by the crosswalk but no direct PDF was resolved.

- `egazette.gov.in`: active cooldown until 2026-11-06 07:05:12 UTC after repeated strict-TLS failures and direct retrieval timeout.
- `www.incometaxindia.gov.in`: manual cooldown until 2026-11-07 01:47:53 UTC after eleven HTTP 403 responses.
- `www.incometax.gov.in`: one ITR-7 FAQ per-item retry cooldown remains; do not bypass it.
- `taxinformation.cbic.gov.in`: web root timed out; prior runner strict-TLS certificate-chain failure remains documented.
- `gstat.gov.in`: four strict-TLS certificate-chain failures in the latest runner sweep.
- `dgtr.gov.in`: host partly reachable; eleven individual catalogue nodes timed out.
- CESTAT final-order search remains CAPTCHA-gated. No CAPTCHA was bypassed.
- NAC web access is available, but runner reachability and item-level reproduction rights remain unverified.

## Queue-integrity correction

The live queue's latest integrity audit listed `dgtr-pty-rescheduled-oral-hearing-2026-10-23-6-57-2025` in `queue_ids_added`, but no matching `document_id` exists in the current 438-record `documents[]` array. No matching candidate was found by exact ID. The live array is authoritative; the unsupported audit delta is being cleared and recorded as a stale/phantom audit entry. Do not claim that candidate is queued or archived.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, with amending notifications and corrigenda.
3. Finance Acts, Bills and memoranda by year; enacted Finance Acts 1995–2014 and complete Finance Bill media for 2010–2013 remain major gaps.
4. CGST/IGST/UTGST and Compensation Acts with post-2017 amendments; CBIC rules, notifications, circulars and orders.
5. DTAA/TIEA texts, protocols, MoUs and effective-date histories.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. NAC CAAR/AAAR decisions, subject to item-level reproduction-rights review.
9. Complete LFS payload/hash/path reconciliation.

No subject/year catalogue is declared complete. No PDF media was added or removed in this pass.


## Repository reconciliation updates

The live queue was not expanded: it remains 438 records with 438 unique IDs, 291 PDF URLs and 147 metadata-only candidates. I enriched the two existing Income-tax Act 1961 queue records with the partial India Code extract finding and corrected the unsupported `queue_ids_added` audit delta. The claimed ID `dgtr-pty-rescheduled-oral-hearing-2026-10-23-6-57-2025` has no matching record in the current `documents[]` array; it is no longer reported as an addition. The post-update queue blob is `dd26674d8eab959f5c2664bdd990467efa4cfb7f`, 1,681,632 UTF-8 bytes / 1,680,060 Unicode code points.

The following research records were refreshed from the fetched live state: `research/source-registry.json`, `research/download-queue.json`, `research/backfill-plan.md`, `research/COVERAGE.md` and `research/LATEST.md`. The source registry was first updated at commit `b18ff672b8e550bef5d33648ebcf9a37b174c276`; the queue correction was committed at `54c066934de0b385aa1759f96f0af22f875ca1b0`; backfill-plan at `007785805486f44ef2049b35e74c43116ba49e0e`; coverage at `73c6f8a7cb9ca5e429b5d6d2c931dc867239532f`; and LATEST at `7df59f11cac7149c362896b9f9ff00d2a49514f0`. The source registry receives a final snapshot refresh after these documentation updates.

No manifest record, PDF binary or LFS object was changed. The manifest remains the source of truth for archived media; the full LFS payload audit remains incomplete.
