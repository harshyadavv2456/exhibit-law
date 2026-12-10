# NeuroTrom official-source sweep and historical backfill checkpoint

**Checked:** 31 October 2026, run start 18:11:55 UTC (23:41:55 IST)  
**Previous successful automation checkpoint:** 17:13:04 UTC  
**Main at automation start:** `cd5e2226d6170a337270d93c12306287bd0efed3`  
**Main immediately before this update:** `2ba7eb926a8be2e10298635d5b55a577900f6089`

## 1. Official releases since the previous check

**New unrepresented, primary-verified tax-law instruments: 0.**

- eGazette catalogue continues to list Gazette 277559 (Ministry of Finance, Central Excise Notifications, 31-Oct-2026). It is already in the queue. Reported Notifications 55/2026 and 56/2026 remain secondary-only until the official PDF is identity-verified. Direct eGazette retrieval was not attempted during its strict-TLS cooldown.
- The Income Tax Department's payment-gateway and top-ten taxpayer FAQ pages were inspected. Their parser-rendered review label is dynamic (“current time”); the search index's 31-Oct label does not establish a distinct publication/revision date or legal change. The FAQ PDF remains under terms review.
- CBIC Tax Information search results still surface Circular 256/02/2026-GST (25-Jul) and 255/01/2026-GST (25-Jun); direct portal open timed out. Circulars 265/266 and Instruction 02/2026-GST are already queued.
- GST Council's latest visible press release remains 57th-meeting recommendations dated 8-Oct; recommendations are nonbinding until implemented through competent instruments.
- Supreme Court Latest Orders page currently says “No records found”. The three 28–29 October tax-order leads are already queued; no new substantive order PDF was verified.
- ITAT results were procedural pronouncement/cause lists. CESTAT case-level search remains CAPTCHA-gated. GSTAT bench retrieval returned HTTP 502. No new substantive tribunal decision was verified.

## 2. Historical backfill candidate added

**Central Goods and Services Tax Act, 2017 — India Code consolidated text as on 11 June 2026**

- Official PDF: https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00042_201712_1517807328102&filename=a2017-12.pdf&type=actfile
- Alternate India Code bitstream URL: https://www.indiacode.nic.in/indiacode/bitstream/123456789/15689/1/A2017-12.pdf
- Official extracted first-page text identifies Act No. 12 of 2017 and the as-on date 11-Jun-2026. Its amending-Acts list includes Finance Act 2026 (Act 4 of 2026).
- This is a consolidated reference edition, not the original as-enacted 2017 text. The as-on date is a consolidation cutoff, not publication or commencement.
- It was absent from the live manifest and queue. Added once as `indiacode-cgst-act-2017-consolidated-as-on-2026-06-11`, priority `historical-backfill-high-value`.
- India Code's homepage announces migration to `indiacode.gov.in`; the legacy official upload host resolved in web research.
- Reuse terms were not established, so the candidate is `terms_review_pending`. No binary download was made. No `%PDF-` signature, actual byte count, SHA-256 or LFS pointer is claimed.

## 3. Live manifest and tree

The full manifest blob was fetched through the authenticated Git blob endpoint and parsed.

| Metric | Current live value |
|---|---:|
| Manifest records | 2,700 |
| Downloaded records | 2,699 |
| Pending records | 1 |
| PDF records | 2,689 |
| Downloaded PDF records | 2,688 |
| Declared PDF-path bytes | 1,806,789,270 |
| Downloaded PDF-path bytes | 1,805,967,402 |
| Total declared bytes | 1,812,055,070 |
| Manifest blob | `d576b14139eb0d4e417d1bdf601b32fceb41380a` (5,114,414 bytes) |

The recursive main tree has 4,014 entries and 2,709 PDF paths, with no truncation. All manifest paths exist; 20 extra PDF paths are sample/fixture files; there are zero unmanifested non-sample PDF paths.

The one pending manifest record remains Gazette 277401, Titanium Dioxide, pending first-page identity verification.

## 4. Queue and protected notifications

- Queue before this update: 273 unique candidates; blob `db1ede970bb9eb48a2a22482160c05f35e782836`.
- Queue after this update: 274 unique candidates (one historical CGST consolidation candidate).
- Notification 121/2026 remains downloaded: 421,278-byte LFS pointer, OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3/2026 remains downloaded: 929,515-byte LFS pointer, OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.
- Notification 137/2026 remains downloaded: 2,070,763-byte LFS pointer, OID `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`.
- All three pointer OIDs and sizes match the current manifest records. Payloads were not re-downloaded. Notifications 121/2026 and 3/2026 were not requeued.

## 5. Collector and Actions

Latest stored collector summary (15:41:02 UTC):
- Attempts: 0
- Failures: 0
- New PDFs: 0
- Bytes downloaded/archived: 0/0
- Source cooldown skips: 56
- Manual source cooldown skips: 9
- Permission skips: 27
- Item retry cooldown skips: 112

This is stored collector telemetry, not a fresh runner execution.

- Manual [run #575](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41225253076) failed before visible steps; log retrieval returned HTTP 404 `BlobNotFound`.
- Manual [run #574](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41225241360) also failed before visible steps.
- Latest observed scheduled [run #572](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41216343587) failed before runner allocation.
- No downloader execution or runner-side source probes occurred.
- Workflow YAML still contains hourly cron `21 * * * *` UTC. The workflow's enabled state was not independently verified through the API.

## 6. Source blockers

- eGazette direct retrieval: strict-TLS cooldown through 1-Nov-2026 03:35 UTC.
- Old Income Tax host `www.incometaxindia.gov.in`: HTTP 403 cooldown through 1-Nov-2026 14:49 UTC; the newer `incometax.gov.in` pages are accessible.
- CBIC Tax Information: direct timeout, prior HTTP 502/TLS issuer-chain/non-PDF responses; item cooldowns respected.
- Courier CBIC: previous TLS handshake timeout; ten candidates remain permission-blocked.
- CESTAT case-level search: CAPTCHA-gated; no bypass.
- GSTAT bench page: HTTP 502.
- GitHub Actions: pre-step failures and missing log blobs; no runner-side host connectivity evidence.

Accessible web research is not proof of GitHub runner connectivity.

## 7. Historical gaps

Still outstanding: original as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts/Rules/CBIC instruments; DTAA/TIEA treaties; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments; 278 archived-but-unindexed documents; full-hash verification beyond 80 files.

Latest known integrity state: 2,485 tracked LFS objects, 80 hash-checked files, `full_hash=false`. Historical coverage remains incomplete.

## 8. Media delta

- New verified PDFs: **0**
- Actual new LFS bytes: **0**
- Manifest records added: **0**
- Queue candidates added: **1 historical reference only**
- No PDF binary was downloaded or archived in this run.

