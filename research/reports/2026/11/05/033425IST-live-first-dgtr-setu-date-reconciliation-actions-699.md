# Live-first DGTR SETU date reconciliation and scheduled Actions #699 — 5 November 2026, 03:34 IST

## Executive result

- New primary-verified tax-law instruments: **0**.
- New substantive tax judgments individually identified: **0**.
- New queue IDs: **0**.
- Existing DGTR candidates reconciled against the current official SETU Notifications table: **3** (Caprolactam, Soda Ash, Pentaerythritol).
- New verified PDFs: **0**.
- Actual new LFS payload bytes: **0**.
- Repository metadata changes: queue, source registry, this report, LATEST and COVERAGE. The manifest, PDF binaries, LFS objects and authoritative workflow were not changed.

## 1. Official current-release discovery

The current [DGTR SETU Notifications catalogue](https://www.setu.dgtr.gov.in/Notifications) now exposes these exact rows:

| Case ID | Published | Type | Product | Queue record |
|---|---|---|---|---|
| AD/OI/052/2026 | 04-Nov-2026 | PUC/PCN METHODOLOGY | Caprolactam | dgtr-puc-pcn-caprolactam-993f9ab6 |
| QR/OI/001/2026 | 04-Nov-2026 | Final Findings | Soda Ash | dgtr-ncv-english-soda-ash-ff-665d96b9 |
| AD/OI/062/2026 | 04-Nov-2026 | PUC/PCN METHODOLOGY | Pentaerythritol | dgtr-pentaerythritol-puc-pcn-notice-9aec8bec |
| CVD/SSR/001/2026 | 04-Nov-2026 | Extension of Last date | Plain Copper Tubes and Pipes | dgtr-extension-copper-tubes-plain-dd8c8879 |
| AD/OI/067/2026 | 02-Nov-2026 | PUC/PCN METHODOLOGY | Copolymer Polyol | dgtr-puc-pcn-notification-5-b7b05ae8 |

The Caprolactam case ID also has a distinct **14-Oct-2026 extension** row. The 04-Nov methodology row is a separate publication; the two are not conflated.

The Soda Ash entry is a DGTR final finding/recommendation. It is **not itself an operative Central Government customs-duty imposition notification**. Any separate Department of Revenue/Gazette instrument must be independently identified before claiming that a duty has been imposed.

The queue's three stale listing-status records were corrected to reflect the live SETU rows. Their PDF binaries and first-page identity remain unverified, and DGTR's reproduction-permission hold remains in force. Direct linking is permitted under the DGTR website policy, but reproduction requires prior permission. No media was downloaded or archived.

Future-dated SETU rows for 7–8 November were not treated as already published.

## 2. Other official source checks

- **Income Tax:** [Official e-Filing portal](https://www.incometax.gov.in/iec/foportal/) still shows 03-Nov-2026 as its latest dated update: Notification 139/2026, G.S.R. 961(E), dated 30-Oct-2026. Notification 139 remains queued and unarchived. Its next eligible retry is 2026-11-05 10:33:31 UTC (16:03:31 IST).
- **CBIC:** [Tax Information Portal](https://taxinformation.cbic.gov.in/) shows 28-Oct-2026 as the latest dated batch, including Notifications 09/2026 and 10/2026 Central Tax (Rate) and corresponding IGST/UTGST instruments. No newer dated release was found.
- **GST Council:** the 57th-meeting recommendations dated 08-Oct-2026 remain the latest visible press-release material; recommendations remain nonbinding until implemented through operative instruments.
- **Delhi High Court:** the [Latest Pronouncement page](https://delhihighcourt.nic.in/web/announcements) now lists a 05-Nov-2026 daily pronouncement document (681.41 KB). It is a daily list, not an individually identified tax judgment. No judgment PDF was retrieved. The previously observed CUSAA 92/2025 item remains a limited metadata watchlist item under the Court's storage/reproduction restrictions.
- **ITAT:** current 04–05 November material is cause/revised lists and schedules, not newly verified individual substantive tax orders.
- **Supreme Court:** no new substantive tax judgment was individually identity-verified.
- **GSTAT:** four runner-side strict-TLS certificate failures remain documented; TLS was not weakened.
- **CESTAT:** case-law search remains CAPTCHA-gated; no bypass was attempted.
- **eGazette:** no new tax-specific instrument was verified. Gazette 277657 remains a secondary-only lead with official PDF retrieval timeout; Gazette 277668 remains unresolved for exact title/instrument identity.

## 3. Scheduled GitHub Actions #699

[Actions #699](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41920856483) was a scheduled run, created 2026-11-04 21:57:22 UTC and completed 22:04:11 UTC. Conclusion: success.

| Metric | Actual result |
|---|---:|
| Portal pages checked | 40 |
| Index failures | 8 |
| GSTAT strict-TLS failures | 4 |
| DGTR catalogue timeouts | 4 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| New LFS bytes | 0 |
| Permission skips | 309 |
| Per-item retry-cooldown skips | 9 |
| Source-cooldown skips | 0 |
| Existing priority PDFs verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media/first-page failures | 0 |
| Constituent-instrument mappings pending | 2 |
| Explicit rechecks pending | 1 |

The 34,807,855 bytes were **existing** LFS payloads reverified, not new uploads. The job log explicitly reports zero eligible download attempts and 380 queue records still pending. The successful workflow conclusion is not ingestion progress.

## 4. Live archive and integrity snapshot

Live main was fetched before changes. At the start of this run:

- Main SHA: ef5b094b4362258a91ed523ea93158039f5ca52f.
- Recursive tree: 4,123 entries, untruncated.
- Queue: 380 records, 380 unique IDs, 251 with pdf_url, 129 without; zero duplicates and zero missing IDs.
- Manifest: 2,704 records; 2,703 downloaded; 1 pending.
- Manifest-declared bytes: 1,814,974,366.
- Sum of downloaded-record declared bytes: 1,814,152,498.
- The one pending record is Titanium Dioxide Gazette 277401, 821,868 bytes, pending_identity_verification.

The manifest's updated_at_utc and embedded last_run_summary remain at 2026-11-04 15:20:55 UTC; that embedded summary still says 373 queue entries and is stale relative to the current 380-record queue. The current queue and Actions #699 log are authoritative for this checkpoint. No timestamp-only manifest commit was made.

The current tree contains 2,713 PDF paths: 2,446 pointer-sized blobs and 267 legacy raw PDF Git blobs totalling 258,143,183 Git blob bytes. Those raw Git blob sizes are not LFS payload bytes. Twenty PDF paths outside the manifest are sample/fixture files; no manifest path is missing from the tree. The last full LFS audit had 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed records. Full LFS payload/path/manifest reconciliation remains incomplete.

## 5. Protected notifications

Both protected records remain downloaded. Their live manifest records and actual 131-byte pointer files match:

- Notification 121/2026: payload 421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f.
- DGIT(Systems) Notification 3 of 2026: payload 929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15.

Actions #699 also reverified both payloads and their first-page identity. Neither was requeued.

## 6. Historical coverage and blockers

No new historical candidate was added in this checkpoint. Highest-value gaps remain:

1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Year-wise enacted Finance Acts, Bills and memoranda.
4. Original CGST, IGST, UTGST and GST Compensation Acts and post-2017 amendments.
5. CBIC notifications, circulars, orders, customs and central-excise instruments.
6. DTAA/TIEA/MoU primary texts and protocols.
7. Annual forms, schemas, validation rules and filing instructions.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions, subject to source terms.
9. Full LFS pointer/payload SHA-256 and manifest crosswalk, including legacy raw Git PDFs.

No subject/year catalogue is declared complete.

## 7. Repository changes

- Queue metadata correction commit: 2b08033c2a143a0caa7054d6df3519935d17aa2f.
- Source-registry reconciliation commit: d42d9e0886ed84257e03ec7a0c96a46e528e80c3.
- Manifest blob unchanged: ab8c609b5516a6d844ce8cea2196b07f755fa0ed.
- PDF binaries, LFS objects and authoritative workflow YAML unchanged.

The separate NeuroTrom hourly automation remains enabled with no end date. The repository workflow YAML still declares 21 * * * * UTC; Actions #699 confirms that this scheduled slot did run. The workflow enabled-state API flag was not directly verified.

**Media delta: 0 new verified PDFs and 0 new LFS bytes.** Three existing DGTR queue records now have corrected official listing metadata; no legal classification was upgraded beyond what the official listing establishes.
