# Live-first official-source sweep and Gazette TDS candidate — 4 November 2026, 21:54 IST

## Executive result

- New primary-verified tax-law instruments: **0**.
- New substantive tax judgments: **0**.
- New official Gazette listing candidates: **1**, Gazette ID `CG-DL-E-04112026-277668`; exact instrument identity and PDF remain unresolved.
- New historical customs/trade-remedy metadata candidates: **1**, DGTR Mica Pearlescent Pigment Final Findings, case `AD/SSR/28112025/01`, dated 21-Oct-2026; direct PDF URL unresolved.
- New verified PDFs: **0**.
- Actual new Git LFS payload bytes: **0**.
- Historical coverage: **incomplete**.

## 1. Live repository state

The current main branch was re-read through main-ref file/blob and latest-commit operations. The full Git tree could not be independently refreshed because the available connector exposed no tree-list operation; the last full tree snapshot remains 4,112 entries at 13:12:49 UTC on main `b0213cc554bb28037d2c523a158dabf8c7e8bed2`.

| Item | Live value |
|---|---:|
| Queue records | 373 |
| Unique queue IDs | 373 |
| Duplicate/missing IDs | 0 / 0 |
| Queue candidates with PDF URLs | 250 |
| Queue candidates without PDF URLs | 123 |
| Queue serialized UTF-8 bytes | 1,377,041 |
| Manifest records | 2,704 |
| Downloaded manifest records | 2,703 |
| Pending manifest records | 1 |
| Manifest-declared bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |

The single pending manifest record is the eGazette Titanium Dioxide candidate for Gazette 277401. Notification 139/2026 is separate: it remains queue-only and is not a manifest-downloaded record.

The manifest blob remained `ab8c609b5516a6d844ce8cea2196b07f755fa0ed`. The live queue blob after the latest queue metadata update is `abe151652ac8460bb53f8cad403a32fd65934429`.

## 2. New eGazette TDS-exemption listing candidate

The collector bot committed a new queue candidate at 16:23:59 UTC:

- Gazette ID: `CG-DL-E-04112026-277668`.
- Ministry: Ministry of Finance.
- Listing date: 04-Nov-2026.
- Title excerpt: “Exemption of TDS from any income in nature of...”.
- Queue ID: `egazette-live-cgdle04112026277668-candidate`.
- Priority: recent official release.
- Displayed size: “0.7 MB” — catalogue label only, not actual binary bytes.

**Still unverified:** the full instrument title, notification/order number, statutory authority, operative text, effective date, final PDF URL and first-page identity. No direct PDF URL was resolved. No URL was synthesized from the Gazette ID. The candidate remains metadata-only and is not archived.

The queue update is associated with bot commit [b8e3b51](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/b8e3b51b6c66f954ff53e1243453ed476d1bbfcb). The connector did not expose its Actions run ID, URL or logs. Consequently, download-attempt and failure counts for that bot commit are unknown. The manifest was not updated by the queue commit.

The official eGazette direct RecentUploads page was unavailable in web retrieval during this run. The queue row records official listing metadata, but that metadata is not a substitute for the PDF.

## 3. DGTR SETU crosswalk and Mica candidate

The official [DGTR SETU Notifications table](https://setu.dgtr.gov.in/Notifications) was checked against current queue and manifest records.

### Reconciled rows

| Case | Product/document | Listing date | Live status |
|---|---|---|---|
| CVD/SSR/001/2026 | Plain Copper Tubes and Pipes extension | 04-Nov-2026 | Queued |
| AD/OI/067/2026 | Copolymer Polyol PUC/PCN methodology | 02-Nov-2026 | Queued |
| AD/SSR/28112025/01 | Mica Pearlescent Pigment Final Findings | 21-Oct-2026 | Newly queued metadata-only |
| AD/SSR/004/2026 | Seamless Tubes Final Findings | 23-Oct-2026 | Already in manifest |
| CVD/OI/15122025/01 | PVC Suspension Resin preliminary finding | 26-Oct-2026 | Already in manifest |
| AD/SSR/010/2026 | Decor Paper interested-party list | 23-Oct-2026 | Already in manifest |
| AD/ABS/22122025/03 | Insoluble Sulphur Final Findings | 18-Sep-2026 | Already in manifest |

The Mica candidate has no direct PDF URL, no first-page identity and no reproduction permission. It is metadata-only and not archived. DGTR final findings are recommendations; a separate Ministry of Finance/CBIC notification is needed for an operative customs-duty imposition.

### Dates and mappings deliberately left unresolved

- **Pentaerythritol AD/OI/062/2026:** one opened official page rendering lists a 04-Nov PUC/PCN methodology item; a separate official search-result rendering omits it and shows only the 06-Oct post-initiation and 25-Sep initiation entries. Its 04-Nov date remains provisional.
- **Soda Ash QR/OI/001/2026:** the DGTR homepage has a “New” Final Findings lead, but the current SETU table has no matching dated Final Findings row. The crawler's 04-Nov page date is not treated as the instrument publication date.
- **Caprolactam AD/OI/052/2026:** SETU shows a 14-Oct extension row; it is not the same title/document as the separate 04-Nov homepage methodology candidate.
- Penicillin G AD/OI/057/2026 and 6-APA AD/OI/059/2026 show 08-Nov dates; Montelukast AD/OI/053/2026 shows 07-Nov. Those dates are future relative to 04-Nov and are not treated as already published.

These are trade-remedy/customs records, not operative duty notifications. Reproduction permission remains pending for DGTR media.

## 4. Other official-source discovery

- [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news): latest dated batch remains 03-Nov-2026. Notification 139/2026, G.S.R. 961(E), instrument dated 30-Oct-2026, remains queue-only.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/): latest dated search result remains 28-Oct-2026; no newer dated circular/notification identified.
- [GST Council press releases](https://www.gstcouncil.gov.in/press-release): 57th-meeting recommendations dated 08-Oct-2026 remain latest visible; recommendations are nonbinding until implemented.
- [Official eGazette](https://egazette.gov.in/): 04-Nov weekly issues 277634/277635 and extra-ordinary issues 277646-277649 were visible. The four extra-ordinary rows are MoRTH Section 3A land-acquisition notices, not tax instruments. Weekly issue contents remain unidentified.
- [GSTAT announcements](https://gstat.gov.in/announcements): E-Journal launch announcement dated 24-Sep-2026 reports judgments through 31-Aug-2026. It is a catalogue lead only; route/API and individual judgment media remain unresolved. BharatKosh circular attachment/date discrepancy remains unresolved.
- [Supreme Court](https://www.sci.gov.in/): current 04-Nov updates were procedural; no new substantive tax judgment body verified.
- [ITAT](https://itat.gov.in/): 04-Nov cause lists and 03/04-Nov pronouncement schedules are procedural listings, not individual judgment media.
- CESTAT case-law search remains CAPTCHA-gated; no bypass was attempted.

## 5. Ingestion and Actions evidence

The last inspectable Actions run is [#682](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41849986839), a manual `workflow_dispatch` with successful workflow conclusion.

Its job log records:

- Download attempts: 0.
- Failed download attempts: 0.
- New verified PDFs: 0.
- Actual new LFS bytes: 0.
- Permission skips: 303.
- Per-item cooldown skips: 9.
- Existing priority LFS objects verified: 30, totalling 34,807,855 existing payload bytes.
- Runner failures: four GSTAT strict-TLS handshake failures and four DGTR catalogue timeouts.
- Legacy `www.incometaxindia.gov.in` headless API cooldown remained active through 20:29:16 UTC on 04-Nov after HTTP 403 responses.

The manifest's embedded last-run summary remains timestamped 15:20:55 UTC and is stale relative to the later queue bot commit. It reports zero attempts, zero new files, zero bytes and zero failures. Do not attribute those counts to the later bot commit, whose run log was not exposed.

### Protected notifications

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 were checked against the live manifest and repository pointer files:

| Document | Pointer file | Manifest payload size |
|---|---:|---:|
| Notification 121/2026 | 131 bytes | 421,278 bytes |
| DGIT(Systems) Notification 3 of 2026 | 131 bytes | 929,515 bytes |

Both pointer OIDs and sizes match their manifest records. Neither was requeued. This was a pointer/manifest check, not a fresh download of the payloads in this run.

Notification 139/2026 has a separate sandbox PDF verification record of 320,031 bytes and SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`, but no repository/LFS pointer. Next eligible retry: 05-Nov-2026 10:33:31 UTC.

## 6. Pipeline fixes and repository updates

- Removed two verified out-of-scope recruitment/vacancy records from the queue.
- Added exact URL/source-page exclusions for the DGTR interview-result PDF and GST Council Consultant Grade-1 vacancy PDF in `scripts/queue_official_portal_backfill.py`, preventing broad discovery from re-adding them.
- Updated `scripts/queue_io.py` to derive `unique_candidate_count` from distinct non-empty document IDs.
- Added tests for the exact scope exclusions and unique-count derivation.
- Updated queue, source registry, LATEST, COVERAGE and backfill-plan records.
- No repository write was blocked.
- The new tests are committed, but no post-change Actions test result was exposed; they are not claimed to have passed.
- `research/download-manifest.json`, all PDF binaries, all LFS objects and the authoritative workflow YAML were left unchanged.

## 7. Remaining high-value gaps

1. Resolve Gazette 277668's full title, instrument number, statutory authority, effective date and official PDF.
2. Retry Notification 139/2026 after its recorded cooldown, then verify actual LFS persistence.
3. Resolve the eight eGazette first-page identity failures without weakening identity validation.
4. Resolve GSTAT E-Journal route/API and build a substantive individual-judgment index.
5. Obtain original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
6. Version Income-tax Act 2025 and Income-tax Rules 1962/2026, including all amendments and corrigenda.
7. Reconcile Finance Acts/Bills/memoranda by year, especially 2010–2014.
8. Obtain original GST Acts and post-2017 amendment history.
9. Expand CBIC, treaty, annual forms/schema and substantive SC/HC/ITAT/CESTAT/GSTAT coverage.
10. Complete the LFS payload-hash and archive-path-to-manifest crosswalk.

No subject/year catalogue is complete. The last full tree snapshot is stale relative to current main; no current tree-completeness claim is made.

## 8. Main-branch state

- Main SHA before this report: `6b4ad02fe4cf4c6f050c7b1d34ec1935628dfdc8`.
- Queue blob: `abe151652ac8460bb53f8cad403a32fd65934429`.
- Manifest blob: `ab8c609b5516a6d844ce8cea2196b07f755fa0ed`.
- Source registry blob before final report creation: `acffb2194b7e1f3fc05f9aa35552999175cd263b`.

The separate hourly automation remains enabled with no end date. The repository workflow YAML still declares cron `21 * * * *` UTC; its enabled-state API flag was not directly verified. The latest inspectable Actions run remains #682; the later collector bot commit has no exposed run URL.


## Post-report integrity finalization

After this report was first created, the queue's latest integrity-audit fields were normalized so the current audit no longer retained the earlier 371-record values alongside the later 373-record final state.

- Final queue: 373 records / 373 unique IDs, 0 duplicates, 0 missing IDs.
- Final queue UTF-8 size: 1,377,041 bytes.
- Final queue blob: `cc407b7d12ff9b266a9ca6e84b01308164da4607`.
- Source registry was updated to reference that final queue blob and the same 373/373 counts.
- Manifest remains unchanged at blob `ab8c609b5516a6d844ce8cea2196b07f755fa0ed`; no PDF/LFS media was modified.
- Main SHA immediately before this addendum: `3f997426004b6e2edaa65f17b1b67a3f65e54d65`.
