# NeuroTrom AI Tax-Law Collector — live official-source and archive audit

**Run time:** 1 November 2026, 07:06:51 UTC (12:36:51 IST)  
**Main SHA at start:** `ee9c7100000132521d09383ae83026260eef20d6`  
**Previous checkpoint:** 1 November 2026, 06:16:32 UTC

## Executive delta

- New unrepresented official tax-law publications verified: **0**.
- New official candidates queued: **0**.
- New historical candidates added: **0**.
- New verified PDFs: **0**.
- Actual new Git LFS bytes: **0**.
- Eight existing LFS pointers checked; all eight OIDs and sizes match their manifest records. No payload was re-downloaded in this pass.
- Manifest: **2,700 records**, 2,699 downloaded, 1 pending; 2,689 PDF records, 2,688 downloaded PDFs; **1,812,055,070 total declared bytes**.
- Queue: **283 unique candidates**.

## 1. Official-release discovery

### eGazette — 31 October 2026

The official eGazette search-index result lists:

- **Gazette 277559:** Ministry of Finance, Central Excise notifications, published 31-Oct-2026, listed size 1.23 MB. This candidate is already in the live queue. Its direct PDF URL is not yet resolved and the source/reproduction-terms review remains pending; it is not an archived PDF.
- **Gazette 277567:** Ministry of Textiles PLI scheme modification. No tax-law instrument was established from the listing title.
- **Gazette 277558:** Ministry of Civil Aviation; not identified as tax law.
- **Gazette 277557:** Ministry of Road Transport and Highways; not identified as tax law.
- Weekly Gazettes **277560, 277554 and 277553** remain unclassified pending content review. No tax-law classification was inferred from the issue number or title alone.

Official index: https://egazette.gov.in/  
Direct PDF retrieval for Gazette 277478 timed out during web research; no TLS bypass was attempted.

### Income Tax Department

The official latest-news page still shows 27-Oct-2026 as its latest visible item. Its link resolves to:

- **CBDT Notification 137/2026, G.S.R. 901(E)**.
- Dated **19-Oct-2026**.
- Income-tax (Seventh Amendment) Rules, 2026.
- Inserts Rule 281A and Form 173A.
- Comes into force on publication in the Official Gazette, **19-Oct-2026**.

The news card describes the rules as “proposed”, but the linked two-page official PDF is a promulgated notification. The PDF controls. This is an existing archived document, not a new draft or second instrument.

Official news: https://www.incometax.gov.in/iec/foportal/latest-news  
Official PDF: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-no-137-2026.pdf

The manifest record is already downloaded at 2,070,763 bytes, SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`, with first-page identity verification recorded.

### CBIC / GST Council

- CBIC-GST homepage displays a **1-Nov-2026 maintenance notice, 18:00–23:00 IST** for the ACES-GST application. This is operational information, not a tax-law publication.
- The public CBIC Circulars/Orders page still displays the old 2017 CGST circular list. Reported Circular 257/03/2026-GST remains a secondary-only queue lead; no official primary PDF or exact title was established.
- GST Council's press-release index still lists the 57th-meeting recommendations dated **08-Oct-2026** as its latest visible release. Recommendations are nonbinding until implemented through the relevant notification, circular or legislation. The press release and FAQ are already in the manifest.

Official pages:  
https://cbic-gst.gov.in/circulars-cgst.html  
https://www.gstcouncil.gov.in/press-release

### Courts and tribunals

No new substantive Supreme Court, High Court, ITAT, CESTAT or GSTAT judgment/order PDF was verified in this pass. The two DGTR Titanium Dioxide findings (12-Feb-2025 original and 03-Aug-2026 remand) remain separate historical candidates with prior-email reproduction-permission holds. Neither PDF binary was downloaded.

## 2. Live repository and archive state

### Blob-level state

| Item | SHA | UTF-8 bytes | Updated |
|---|---|---:|---|
| `research/download-manifest.json` | `3e87748c482d88ff8c17a0a899cd4ea8e564ed7b` | 51,58,677 | 05:39:44 UTC |
| `research/download-queue.json` | `3ff5c3c75db1318f1dff3d81c39010846ffa7a99` | 8,20,415 | 06:16:32 UTC |

### Manifest counts

| Metric | Value |
|---|---:|
| Manifest records | 2,700 |
| Downloaded records | 2,699 |
| Pending records | 1 |
| PDF records | 2,689 |
| Downloaded PDF records | 2,688 |
| Declared PDF-path bytes | 1,806,789,270 |
| Downloaded PDF-path bytes | 1,805,967,402 |
| Total declared bytes | 1,812,055,070 |

The single pending manifest item is Gazette 277401, Titanium Dioxide. Its record has 821,868 declared bytes and SHA-256 `0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84`; its LFS pointer OID and size match, but `first_page_identity_verified=false`. It remains pending and is not counted as downloaded.

### Queue reconciliation

- Unique queue entries: **283**.
- Recent-official-release priority: 63.
- New-release-triage: 3.
- Historical-workstream count: **202** when combining 181 items with `is_historical_reference=true` and 21 additional items carrying historical-backfill/high-value priority but false/missing boolean flags.
- The 202 and 181 counts therefore represent different definitions; both are recorded explicitly.

### Last full tree audit

The last complete recursive tree crosswalk remains 05:11:52 UTC: 4,021 entries, 2,709 PDF paths, zero missing manifest paths, 20 sample/fixture extras, and zero unmanifested non-sample PDF paths. A fresh recursive tree enumeration was not available through the private-repository connector in this pass; this older audit is not represented as a current tree read.

## 3. Existing LFS pointer verification

The following pointer files were fetched from current main and checked against manifest OID and size:

| Document | Bytes | OID/size |
|---|---:|---|
| Notification 121/2026 | 421,278 | Match |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | Match |
| Notification 137/2026 | 2,070,763 | Match |
| Gazette 277478 | 393,005 | Match |
| ECCS Advisory 12/2026 | 399,662 | Match |
| ECCS Advisory 13/2026 | 808,937 | Match |
| GST Council 57th-meeting press release | 549,452 | Match |
| GST Council 57th-meeting FAQ | 563,840 | Match |

These are pointer metadata checks, not fresh payload downloads. Notification 121/2026 and Notification 3 of 2026 remain downloaded and were not requeued.

Gazette 277478 remains a downloaded manifest record with 393,005 bytes, SHA-256 `9d49656929fb871622d797b865620afe98b3ba2506bada2c54bcb6546a0db9c6`, first-page identity flag true, and matching LFS pointer. The source-registry association with Notification 138/2026 / S.O. 5855(E) is still a secondary attribution; the manifest title remains a TDS/TCS exemption candidate and that instrument number was not independently re-parsed from the raw LFS payload in this pass. Do not normalize or requeue it on that basis.

## 4. Collector and Actions status

The latest stored manifest summary is timestamped **05:39:44 UTC**:

- Attempts: 0.
- Failures: 0.
- New files: 0.
- Bytes downloaded: 0.
- Bytes archived: 0.
- Permission skips: 37.
- Source-cooldown skips: 83.
- Per-item retry-cooldown skips: 85.

These are the last stored collector counters, not a fresh downloader run at 07:06 UTC. The last runner portal-discovery summary (06:16:32 UTC) checked 30 pages, queued zero candidates, had zero index failures, skipped two manually cooled-down hosts, and did not call the Income Tax headless API because the HTTP 403 cooldown was active.

Last fully inspected Actions job: [manual run #594](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41273667888), 04:35:13–04:37:28 UTC. It concluded successfully but made zero download attempts, had zero failures, verified zero new PDFs, uploaded zero bytes, and verified 27 existing priority LFS payloads with zero failures and one pending recheck. It predates the eligibility-aware backfill guard.

The guard is committed in [6e74a15](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/6e74a15e171f2f065a51560b06e71cd707f3afbe), and its 9-test file is committed in [2f069fc](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/2f069fc1a97a644cca63c94e75118d19819f1040) and included in the workflow. A post-change Actions test result and eligible-backlog count were not yet available.

## 5. Source hosts and blockers

| Host | Observation | Status |
|---|---|---|
| `www.incometax.gov.in` | Latest-news page and linked Notification 137 PDF accessible | Web access worked |
| `cbic-gst.gov.in` | Circulars page accessible; page shows 2017 list and 1-Nov maintenance notice | Web access worked; current circular index limited |
| `gstcouncil.gov.in` | Press-release index accessible; latest visible 08-Oct item | Web access worked |
| `egazette.gov.in` | Search-index listing visible; direct PDF retrieval timed out | Binary not verified |
| `taxinformation.cbic.gov.in` | Web retrieval returned 502; runner strict-TLS failure | Cooldown until 02-Nov-2026 01:17:20 UTC |
| `www.incometaxindia.gov.in` | Runner HTTP 403 | Cooldown until 01-Nov-2026 14:49 UTC |
| `dgtr.gov.in` | Two historical candidates remain under reproduction-permission hold | No download permitted |

No TLS verification was disabled, no cooldown was bypassed, and no third-party mirror was used for the official archive.

## 6. Historical coverage and next work

Coverage remains incomplete:

1. Original as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda.
4. Post-2017 CGST, IGST, UTGST and Compensation Acts, Rules and CBIC notifications/circulars/orders.
5. DTAA/TIEA treaties and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.
8. Reconciliation of 278 archived-but-unindexed records.
9. Full hash verification across 2,485 tracked LFS objects; only 80 have been hash-checked and `full_hash=false`.

The eligibility-aware backfill gate now counts genuinely downloadable items rather than raw queue size. The next Actions run should execute the 9 new tests and report the actual eligible-backlog count. The repository workflow YAML retains cron `21 * * * *` UTC; its next nominal slot after this checkpoint is 07:21 UTC. The separate hourly automation remains enabled with no end date; the repository workflow's enabled state is not independently exposed by the available connector.

## 7. Repository reconciliation

This run updates the live source-registry metadata, latest checkpoint, coverage checkpoint and backfill-plan queue semantics, and adds this dated report. The download manifest and queue media records are not changed because no new candidate or verified PDF was added.
