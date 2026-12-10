# NeuroTrom AI Tax-Law Collector — hourly run 11

**Checked:** 1 November 2026, 04:11:25 UTC (09:41:25 IST)  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main at audit start:** `82f9fcfcb483197826fc84cd01190a17acab7a8b`


## Live hourly checkpoint — 1 November 2026, 04:11 UTC (09:41 IST)

### Current live state

- Main SHA at the start of this audit: `82f9fcfcb483197826fc84cd01190a17acab7a8b`; root tree SHA: `bc7dd7918555795d5239d621833c1bf69af2ece4`.
- Recursive tree: **4,020 entries**, **2,709 PDF paths**, not truncated.
- Queue: **281 unique candidates**; blob SHA `9f1fd28067ff51984ebf4a4b132f115b477ee8ab`.
- Manifest: **2,700 records** (2,699 downloaded, 1 pending); 2,689 PDF records (2,688 downloaded PDFs).
- Declared PDF-path bytes: **1,806,789,270**; downloaded PDF-path bytes: **1,805,967,402**; total declared bytes: **1,812,055,070**.
- Path crosswalk: 0 manifest PDF paths missing; 20 extra PDF paths, all sample/fixture files; 0 unmanifested non-sample PDFs. This is not a full LFS payload hash audit.
- Manifest blob SHA: `5368a8e4a389e7cb2dd553e8bf5723d95b894813`; queue blob SHA: `9f1fd28067ff51984ebf4a4b132f115b477ee8ab`.

### New-release discovery

- New unrepresented primary-verified statutory instruments: **0**.
- New verified official queue candidates: **0**; new historical candidates: **0**.
- New verified PDFs: **0**; actual new LFS bytes: **0**.
- Reconfirmed recent queue candidates: Gazette 277559 (31-Oct Central Excise listing; permission/reuse review pending), 277540 (30-Oct Income-tax Rules amendment), 277530 (30-Oct Customs tariff values), 277542 (30-Oct cotton Customs exemption), 277451 (27-Oct CGST Rules/e-invoice), 277454 (27-Oct goods-related GST measures), 277456 (28-Oct services-related GST measures), and 277441 (27-Oct Finance Act 2026 commencement). These are already represented in the live queue; no duplicate entries were added. Binary identity remains pending for the Gazette candidates.
- The Income Tax Department's 27-Oct news card describes proposed Seventh Amendment Rules/Rule 281A/Form 173A. The already archived Notification 137/2026 is the Income-tax (Seventh Amendment) Rules, 2026; the news card was not treated as a second instrument. [Official Income Tax latest updates](https://www.incometax.gov.in/iec/foportal/).
- **Correction:** Gazette 277478 is already present in the live manifest as downloaded: 393,005 bytes, SHA-256 `9d49656929fb871622d797b865620afe98b3ba2506bada2c54bcb6546a0db9c6`, with `first_page_identity_verified=true`. Its live LFS pointer OID and size match. Secondary transcriptions identify it as Notification 138/2026 / S.O. 5855(E), but that title was not independently re-parsed from the archived payload in this pass. The stale source-registry scope-review lead has been marked resolved; do not queue or requeue this record.
- Official Supreme Court latest-order discovery produced no new substantive tax judgment PDF; the current Supreme Court viewer is HTML and no direct PDF URL was resolved. The official ITAT and CESTAT pages checked in this pass did not yield a new substantive judgment PDF.

### Collector and Actions evidence

[Manual Actions run #593](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41269768574) completed successfully, but the success was **no-ingestion success**:

| Metric | Result |
|---|---:|
| Official HTML pages checked | 30 |
| HTML index failures | 0 |
| Download attempts | 0 |
| Download failures | 0 |
| New PDFs verified | 0 |
| Bytes downloaded / archived | 0 / 0 |
| Priority existing LFS PDFs verified | 27 |
| Priority LFS failures | 0 |
| Explicit pending priority rechecks | 1 (Gazette 277401, Titanium Dioxide) |
| Permission skips | 35 |
| Source-cooldown skips | 83 |
| Per-item retry-cooldown skips | 85 |

The 27 priority LFS objects were pulled from existing LFS and checked for PDF signature, parsed first-page identity, actual size and SHA-256. Notification 121/2026, DGIT(Systems) Notification 3/2026 and Notification 137/2026 were among the verified objects; 121/2026 and 3/2026 remain downloaded and were not requeued. These are existing objects, not new LFS uploads.

The portal crawler checked official Income Tax, CBIC-GST, courier CBIC, GST Council and DGTR pages; `www.setu.dgtr.gov.in/Notifications` returned 191 links and 1 PDF link but no new candidate. No HTML index failure was recorded. Historical catalogue expansion was deferred by the current guard because the queue has 281 entries and `MAX_BACKLOG_BEFORE_PAUSING_DISCOVERY=200`; this is a temporary backlog pause, not completion of historical backfill.

### Source blockers

- `taxinformation.cbic.gov.in`: `SSL: CERTIFICATE_VERIFY_FAILED`; cooldown until **2-Nov-2026 01:17:20 UTC**. No retry.
- `www.incometaxindia.gov.in`: HTTP 403 cooldown until **1-Nov-2026 14:49 UTC**. The headless API also returned one empty response at 03:38:54 UTC; no further request during cooldown.
- `egazette.gov.in`: the live listing discovery reached the official host, but queued PDF candidates were skipped by per-item retry cooldown. No direct PDF attempt and no TLS bypass.
- Affected per-item retry cooldowns also covered `cbic-gst.gov.in`, `dgtr.gov.in`, `gstcouncil.gov.in`, `www.mea.gov.in` and `www.setu.dgtr.gov.in`.

### Schedule and coverage

- The workflow YAML still declares `21 * * * *` UTC. The latest scheduled Actions run observed is [#582](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41252464929), which failed before visible runner steps; no later scheduled event appeared in the latest 100 runs. The GitHub workflow enabled state was not independently verified through the workflow-state API.
- The separate NeuroTrom Tax-Law Hourly Updates automation was directly checked and remains enabled, hourly, with no end date.
- Historical coverage remains incomplete: **278 archived-but-unindexed records**, **2,485 tracked LFS objects**, **80 hash-checked files**, and `full_hash=false`. Original/as-enacted Income-tax Act 1961, amendment history, Finance Acts/Bills/memoranda by year, Income-tax Rules 1962/2026, post-2017 GST instruments, treaties/protocols, annual forms/schemas, and substantive SC/HC/ITAT/CESTAT/GSTAT decisions remain priority gaps.

### Repository reconciliation

- Updated `research/source-registry.json` to the live queue/manifest/tree state, corrected the stale 282 queue count to 281, and reconciled the Notification 138 scope-review lead against the existing downloaded Gazette 277478 manifest record and matching LFS pointer.
- Source-registry correction commit: [196169a](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/196169a8fa8053b7cb5e98d50c6878a33d3d2e88).
- Coverage remains incomplete; no claim of full historical coverage is made.

