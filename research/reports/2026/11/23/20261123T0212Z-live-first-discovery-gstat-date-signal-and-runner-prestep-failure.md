# NeuroTrom live-first discovery and archive checkpoint — 23 November 2026, 02:12 UTC

Discovery window: 2026-11-22 23:18:41Z to 2026-11-23 02:12:53Z (approximately 04:48–07:42 IST).

## Delta

- Newly verified in-scope official tax-law instruments: **0**.
- New queue IDs: **0**.
- New substantive signed tax-judgment bodies: **0**.
- New verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- Collector download attempts / document-level failures: **0 / 0**; the latest Actions job did not execute any step.

## New-release discovery

### GSTAT date signal — unresolved, not promoted to a new instrument

The official GSTAT Latest Updates index currently displays:
- “Circular regarding payments on BharatKosh” dated 22-11-2026.
- “Reconstitution of Benches and revised classification of categories of cases in GSTAT” dated 22-11-2026.

The official search-indexed detail URL for the reconstitution page, `/whats-new/35`, now exposes a calendar image date of 23-11-2026. However, the official Public Announcements catalogue still lists the reconstitution announcement as 01-08-2026 with a 749 KB attachment, and the detail pages timed out when opened. The current date signal is therefore a listing/page metadata conflict, not proof of a new office order, revised issue date, effective date, or new PDF version. The two relevant GSTAT candidates were already represented in the queue in the prior checkpoint; no duplicate queue record was added.

Official sources:
- https://www.gstat.gov.in/Whats-new
- https://www.gstat.gov.in/whats-new/35
- https://www.gstat.gov.in/announcements
- https://www.gstat.gov.in/whats-new/36

### Income Tax Department

The official e-Filing portal responds. Its latest statutory updates remain Notification 141/2026 (dated 04-Nov-2026; listed 06-Nov-2026) and Notification 139/2026 (dated 30-Oct-2026; listed 03-Nov-2026). The 27-Oct-2026 Seventh Amendment Rules item remains a proposal, not enacted Rules. No later CBDT statutory publication was verified in this window.

Official source: https://www.incometax.gov.in/iec/foportal/latest-news

### GST Council

The official press-release catalogue still lists the 57th GST Council meeting recommendations dated 08-Oct-2026. These are Council recommendations and remain nonbinding until implemented through the appropriate legal instruments. No newer release was verified.

Official source: https://www.gstcouncil.gov.in/press-release

### Courts and tribunals

- Supreme Court Latest Orders: the newest tax/customs-related listings surfaced remain dated 20-Nov-2026 and uploaded 21-Nov-2026. No newer signed tax judgment/order body was identified.
- ITAT: current site results show 23-Nov hearing schedules, cause lists and pronouncement lists. These are procedural/listing material, not verified substantive signed order bodies.
- CESTAT: the latest surfaced notice is an adjournment notice uploaded 20-Nov-2026. It is not a substantive decision.
- GSTAT E-Journal still advertises judgments reported through 31-Aug-2026.

Official sources:
- https://www.sci.gov.in/latest-orders/
- https://itat.gov.in/
- https://cis.cestat.gov.in/noticestatus
- https://www.gstat.gov.in/

### CBIC, eGazette, DGTR and treaties

No new CBIC/eGazette/DGTR/treaty instrument was verified in this interval. Search results and previously known index entries were not treated as PDF media. No runner-side source reachability test occurred in this run.

## Historical backfill micro-check

- India Code search metadata identifies **The Income-tax Act, 1961**, Act No. 43 of 1961, enactment date **13-Sep-1961**. The India Code page timed out on direct opening; no original as-enacted binary was retrieved or verified.
- Official Income Tax Department Notification 83/2021, dated 29-Jul-2021, states that the principal Income-tax Rules were published by **S.O. 969(E), dated 26-Mar-1962**, and notes G.S.R. 509(E), dated 27-Jul-2021 as the then-latest amendment. This corroborates the original Rules notification identifier/date but is not the original 1962 Rules text.

Official source:
- https://incometaxindia.gov.in/Communications/Notification/notification_83_2021.pdf

The original Income-tax Act 1961 binary and the original S.O. 969(E) Rules binary remain unresolved. No historical subject/year catalogue family was reconciled in this run.

## Live repository and media accounting

Live `main` tree:
- Commit: `e0eeca8bafa273620885c6a2a511bf175f71e4b4`
- Tree entries: **4,475** (non-truncated)
- Queue blob: `864661bd2dea67268af86c28be541e8707d8ec65`, tree size **3,982,497 bytes**
- Manifest blob: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`, tree size **5,310,878 bytes**

The queue and manifest are too large for the connected file-content reader in this run; their current blob SHAs and tree sizes are live, but their JSON bodies were not freshly parsed. The last fully parsed counts carried forward from the latest repository checkpoint are:
- Queue: **1,037 unique IDs**.
- Manifest: **2,716 records / 2,714 unique IDs / 2 duplicate IDs**; 2,715 downloaded-status records and 1 pending identity record; **1,820,669,294 manifest-declared bytes**.

These are last-parsed manifest/queue counts, not a new integrity audit.

Current PDF tree metadata:
- PDF paths: **2,726**.
- LFS pointer files: **2,459**, with **322,272 bytes** of pointer text stored in Git.
- Ordinary Git PDF blobs: **267**, totalling **258,143,183 Git bytes**.
- No underlying LFS payload was downloaded or rehashed; no actual payload bytes were added in this run.

Protected documents were re-fetched as pointer text and remain consistent with their previously recorded OIDs and sizes:
- Notification 121/2026: SHA-256/OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size **421,278 bytes**.
- DGIT(Systems) Notification 3/2026: SHA-256/OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size **929,515 bytes**.

These are pointer-to-prior-manifest consistency checks, not fresh payload downloads. Neither item was requeued.

## GitHub Actions

Latest scheduled workflow run:
- [Run #1006](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45074515978)
- Run ID: `45074515978`
- Latest attempt: **3**
- Job ID: `137407551720`
- Conclusion: **failure**
- Executed steps: **0**
- Authorized log retrieval: **404 BlobNotFound**.

The exact pre-step infrastructure cause is unavailable. No collector execution, PDF attempt, LFS write, or runner-side host probe is evidenced. This is not counted as a document-level download failure.

The workflow YAML remains configured with hourly cron `21 * * * *` UTC, strict TLS, live discovery before queue processing, and no cancellation of in-progress runs. The scheduled event for run #1006 confirms that the workflow was still receiving scheduled triggers. The next scheduled slot after this checkpoint is 02:21 UTC / 07:51 IST, subject to GitHub's scheduler.

## Outstanding priorities

1. Reconcile the GSTAT 22/23-Nov index-date conflict against the actual circular/order attachment and identity.
2. Resume new-release discovery first on the next scheduled run; do not wait for historical backfill.
3. Recover the Actions pre-step failure using the next scheduled execution; do not weaken TLS.
4. Find the original as-enacted Income-tax Act 1961 and original S.O. 969(E) Rules text.
5. Continue year-by-year Finance Act/Bill/memorandum, GST/CBIC, treaty, and substantive judgment catalogues.
6. Reconcile manifest-to-LFS pointer mappings, duplicate IDs and unmatched pointer paths after the full JSON bodies are available.

Coverage remains incomplete. No repository queue or manifest changes and no PDF/LFS writes were made in this run.
