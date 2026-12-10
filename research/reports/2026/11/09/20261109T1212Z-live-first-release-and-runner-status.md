# Live-first official tax-law release and runner-status audit

**Checked:** 9 November 2026, 12:12:22 UTC (17:42:22 IST)  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main commit at start:** `ebbe1cfe3b133a5ce13ab9577b05c44e45a18cde`  
**Root tree:** `37e132998b538aec71e5b8499a88a399bec54447`  
**Recursive tree:** 4,275 entries, not truncated.

## Executive delta

- Since the previous successful source checkpoint at **11:50:44 UTC**, new previously unrepresented binding tax instruments: **0**.
- New substantive tax judgment/order bodies: **0**.
- New dated official tax guidance candidates: **0**.
- New queue IDs: **0**.
- New verified PDFs: **0**.
- Actual new Git LFS payload bytes: **0**.
- Candidate download attempts/failures: **0 / 0 observed**. The latest GitHub Actions job failed before any visible step; it did not reach the collector.
- The 9-Nov DGTR Clavulanic Acid procedural-extension entry and Aluminium Extrusion Profiles initiation were already represented in the queue at the previous checkpoint. The Clavulanic Acid page shows the second extension dated 9-Nov and page last-updated time 14:24 IST (08:54 UTC), before the 11:50 UTC checkpoint. These are trade-remedy investigation/procedural records, not evidence of a newly imposed duty.

## Live repository state

### Main tree and current blobs

| Path | Current blob SHA | Blob bytes |
|---|---|---:|
| `research/download-queue.json` | `27524981eae3572d8c5430aca177138f9c1d1bde` | 3,956,133 |
| `research/download-manifest.json` | `cb50a98e4f4c200e4ee90d10d50268b2775eca43` | 5,241,666 |
| `research/source-registry.json` | `ec88137d141ea772fdcf1da35d476c62f2ce9563` | 3,268,639 |
| `research/COVERAGE.md` | `188ebbbce784a78c3c4af4b1eb5ffd80cbe73655` | 524,340 |
| `research/backfill-plan.md` | `f20146e31633b18ef885b3129fa8005164d59e8d` | 89,312 |
| `research/LATEST.md` | `b0f181e647fb8c630acf041d91d13594b7a7a600` | 6,442 |
| `.github/workflows/ingest-official-pdfs.yml` | `61c0968cde5001f7bba0e2ddeae02926a46642f3` | 19,164 |

The GitHub file-content connector returned empty content for the multi-megabyte queue, manifest and registry files. Their live tree blob SHAs/sizes were fetched successfully, and the latest commit diff was inspected. The 12:06:51 UTC commit changed queue/manifest timestamps and queue metadata timestamps but did not add/remove document records or manifest entries. Therefore counts below are carried forward from the complete 11:50:44 UTC audit; this is not a fresh full JSON parse.

### Queue and manifest (last complete content audit; confirmed unchanged by the intervening diff)

| Metric | Value |
|---|---:|
| Queue records / unique IDs / duplicates | 888 / 888 / 0 |
| Queue direct PDF URLs | 338 |
| Queue candidate PDF URLs | 58 (53 candidate-only) |
| Queue records with neither direct nor candidate PDF URL | 497 |
| Recent-release-priority queue records | 143 |
| Manifest records | 2,708 |
| Downloaded-status / pending | 2,707 / 1 |
| Manifest PDF-path records | 2,697 |
| Total manifest-declared bytes | 1,816,515,074 |
| Downloaded-status declared bytes | 1,815,693,206 |
| Pending declared bytes | 821,868 |
| PDF-path declared bytes | 1,811,249,274 |

These byte totals are **manifest declarations**, not newly rehashed PDF payload totals. The 12:04:23 UTC manifest summary recorded 888 queued entries and 0 attempted entries; no current-run media transfer is evidenced.

### Live PDF/LFS tree crosswalk

- PDF-named paths: **2,718**.
- Manifest PDF paths missing from the tree: **0**.
- Unindexed PDF paths: **21** (1 official Finance Act 2025 path and 20 sample/e-tutorial/synthetic paths).
- LFS pointer-sized PDF blobs: **2,451**, totalling **321,223 bytes of pointer text**.
- Ordinary-Git PDF blobs: **267**, totalling **258,143,183 Git blob bytes**.
- The Finance Act 2025 pointer remains unmanifested and identity-unverified.
- Pointer text sizes are not payload sizes. The previously declared 1,553,106,091 LFS payload bytes have not been freshly materialized and hash/first-page audited in this run. No ordinary-Git PDFs were migrated.

### Protected notifications

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain absent from the queue per the previous full crosswalk. Their last recorded live LFS pointer OIDs/sizes matched their manifest SHA-256/byte declarations. This was a pointer/manifest consistency check, not a payload re-download or rehash; neither record was modified or requeued.

## Fresh official-source discovery

### Income Tax Department / CBDT

The official e-Filing portal responded. Its latest dated update items remain Notification 141/2026 (instrument dated 4-Nov; portal update 6-Nov) and Notification 139/2026 (instrument dated 30-Oct; portal update 3-Nov). Both are already represented as downloaded. The 27-Oct Seventh Amendment Rules / Form 173A item is explicitly a **proposal**, not notified law, and remains separately classified. No new dated CBDT item was found in the interval.

Official listing: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC / GST

The CBIC homepage responded and continues to surface the existing 2026 HSNS Cess instruments, including Notification 03/2026-HSNS Cess. That item is already represented in the manifest. The last full audit's CBIC Tax Information Portal index showed 28-Oct as the latest visible update; its direct page timed out, and no exact alternate official PDF was verified for queued Notification 10/2026-Central Tax (Rate). No new CBIC item was identified.

Official sources:
- https://cbic-gst.gov.in/
- https://taxinformation.cbic.gov.in/

### GST Council

The official GST Council homepage responded. Its latest substantive meeting material remains the 57th Meeting recommendations and FAQs dated 8-Oct-2026. Recommendations remain nonbinding until implemented through the relevant legal instrument. Both materials are already represented; no new item was identified.

Official source: https://www.gstcouncil.gov.in/

### Courts and tribunals

The Supreme Court's official decisions listing responded and shows its latest visible decisions uploaded on 6-Nov. The tax-relevant Arjun Flour Mills matter appears with upload date 4-Nov and is already in the historical queue; no newer tax decision body was identified. The ITAT search/index result shows 6-Nov pronouncement and cause-list uploads, not individual substantive order bodies; direct opening of the ITAT listing timed out. No cause list was classified as a judgment.

Official sources:
- https://www.sci.gov.in/hi/
- https://itat.gov.in/page/whatsnew

### DGTR / SETU (trade-remedy procedural material)

The official DGTR Clavulanic Acid case page responded and lists the second extension for filing comments on PUC/PCN methodology, published 9-Nov-2026; the page shows last updated 09/11/2026 14:24. That timestamp predates the previous 11:50 UTC check. The item was already queued and remains permission-gated. It is a procedural investigation extension, not a final finding or duty-imposition notification. SETU's official landing page also responded but supplied no additional newly published tax-law instrument.

Sources:
- https://www.dgtr.gov.in/en/anti-dumping-cases/initiation-anti-dumping-investigation-concerning-imports-clavulanic-acid-also
- https://setu.dgtr.gov.in/

## GitHub Actions / runner

- Latest scheduled workflow run: **#910**, ID `42611372683`: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42611372683
- Attempt 2 completed with conclusion **failure** at 11:49:44 UTC.
- Job `download-and-commit`, job ID `129142757194`, reported zero visible steps.
- Fetching the job steps returned an empty array. Fetching the job logs returned HTTP 404 `BlobNotFound`.
- No source probe, discovery script, collector attempt, PDF validation, LFS upload or post-run summary was exposed. The runner-side root cause remains unknown.
- Workflow YAML still declares hourly cron `21 * * * *` UTC and retains strict TLS. Workflow enabled-state API verification was unavailable; do not infer an enabled-state result from the YAML alone.
- The separate scheduled automation was not modified, paused or disabled.

## Source-host observations and exact limitations

- Web-side official pages responded: `incometax.gov.in`, `cbic-gst.gov.in`, `gstcouncil.gov.in`, `dgtr.gov.in`, `setu.dgtr.gov.in`, and `sci.gov.in`.
- ITAT search/index content was available, but direct page opening timed out.
- CBIC Tax Information Portal direct opening timed out in the previous full audit; no runner probe was possible here.
- eGazette's prior GitHub Actions `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; it was not retested by a runner because no Actions step ran. TLS verification was not disabled.
- Prior GSTAT SSL-handshake failures, CESTAT CAPTCHA gating, India Code direct timeout, and the legacy Income Tax host 403/cooldown remain recorded blockers. None was runner-tested in this pass.
- Web-side access is not evidence of GitHub Actions runner reachability.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Income-tax Act, 2025 version history, commencement and amendments.
3. Primary Finance Acts, Bills and memoranda by year, especially 2009–2014; keep Bills/components/memoranda distinct from enacted Acts.
4. Income-tax Rules 1962/2026, amending notifications, corrigenda, forms, instructions, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and amendments; year-wise CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU protocols, Indian notification counterparts, versions and effective dates under lawful source terms.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions; decision bodies must be separated from cause lists and pronouncement indexes.
8. Resolve the unmanifested Finance Act 2025 LFS pointer, complete the LFS payload/hash/first-page audit, and migrate the 267 ordinary-Git PDFs only through an authorized Git LFS workflow.
9. The DOR-hosted 2011 Income-tax Act compilation remains a Taxmann special edition; written publisher permission is required before reproduction, and it is not an as-enacted original.

**Coverage remains incomplete. No new PDF or LFS success is claimed.**
