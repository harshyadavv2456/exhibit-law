# Live-first release, tree and Actions audit — 10 November 2026, 03:16 IST

## Executive result

- New unrepresented official tax-law releases since the previous 02:37 IST checkpoint: **0**.
- New queue IDs: **0**. New substantive tax judgment/order bodies: **0**.
- New verified PDF binaries: **0**. Actual LFS payload bytes added: **0**.
- No repository media or manifest record was created in this pass. The latest live manifest summary remains the 21:17:47 UTC checkpoint and records zero ingestion attempts.
- GitHub Actions run #912 attempt 5 failed before visible steps; no collector or runner-side source checks executed. The separate hourly monitoring task was not disabled or paused.

## Live GitHub state fetched at run start

Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.

| Object | Current SHA |
|---|---|
| main commit | `7ca598f9641b4fef39dc90cf58940e5f690caeb2` |
| recursive tree | `57a0f7024a748e5bdfb4ad205ffe595e75558016` |
| `research/download-queue.json` | `2ffecdf044da5dbc36334b764110e1a6e88a2ec1` |
| `research/download-manifest.json` | `d09e8ab1fa190a97208496ba0bdd1f616d687dba` |
| `research/source-registry.json` | `4c51d9a4efba6c60025ff2ed0061e5302542c8e1` |
| `research/COVERAGE.md` | `7b50b18b0a6bb5f8cf25e23a170b129090344335` |
| `research/backfill-plan.md` | `f5da8406e0e9ef7d551501bca0c0041d4252a247` |
| `research/LATEST.md` | `69d04e36ff3c6618bdb0591c2a66812e361fb608` |
| `.github/workflows/ingest-official-pdfs.yml` | `61c0968cde5001f7bba0e2ddeae02926a46642f3` |

The current main commit is newer than the head SHA attached to Actions run #912. The failed run did not reach its synchronization or ingestion steps.

## Queue and manifest (live blobs, not prompt snapshots)

- Queue: **888 records**, 888 unique IDs, 0 duplicate IDs; **338** direct PDF URLs; **58** candidate-PDF-URL records (53 candidate-only); **497** records with neither direct nor candidate URL. The previous 02:37 checkpoint records 143 recent-priority entries.
- Manifest: **2,708 records**; **2,707** status `downloaded`; **1** pending; **2,697** PDF-path records.
- Manifest-declared bytes: **1,816,515,074 total**; **1,811,249,274** across PDF-path records.
- Structured media verification: **33 records / 36,369,157 bytes**. The other **2,664** manifest PDF-path records do not have a structured `media_verification.status=verified` record.
- Latest manifest summary timestamp: **2026-11-09 21:17:47 UTC**. It reports 888 queued, 0 attempted, 0 new files, 0 bytes downloaded/archived, 0 failures, 764 permission skips, and 15 item-level retry-cooldown skips. One manual source cooldown is recorded for `www.incometaxindia.gov.in`; item cooldown hosts are `egazette.gov.in` and `www.naa.gov.in`.

These are manifest declarations and workflow metadata, not a claim that all 2,707 downloaded-status records have been independently revalidated.

## Fresh tree/LFS crosswalk

A fresh recursive main-tree read returned 4,287 entries:

- **2,718** paths ending in `.pdf`.
- **2,451** LFS pointer-text blobs (321,223 bytes of pointer text; these are not the underlying media payloads).
- **267** ordinary-Git PDF blobs (258,143,183 bytes).
- All **2,697** manifest PDF paths exist in the current tree.
- **21** PDF paths are not represented by a manifest PDF record: one Finance Act 2025 pointer and 20 sample/e-tutorial/synthetic PDFs.

The unmanifested official-looking path is:

`documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf`

Its LFS pointer declares OID `sha256:6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6` and size **1,280,178** bytes. It is **not** in the live manifest. The official Income Tax Department PDF text view identifies Finance Act 2025, Act No. 7 of 2025, assented to on 29 March 2025, and shows section 1 commencement provisions; however, normal-TLS binary download attempts from the official Income Tax Department and eGazette URLs failed in this runtime. The pointer has not been matched to a real downloaded binary, parsed first page, final URL, actual byte count and SHA-256 in the manifest. **Do not count this as an archived or verified PDF.**

## Protected notifications

- **Notification 121/2026:** live manifest status `downloaded`, 421,278 bytes; the LFS pointer OID is `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278. The pointer matches the manifest's SHA-256/byte count; the manifest has a structured media-verification record. It was not requeued.
- **DGIT(Systems) Notification 3 of 2026:** live manifest status `downloaded`, 929,515 bytes; the LFS pointer OID is `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515. The pointer matches the manifest's SHA-256/byte count; the manifest has a structured media-verification record. It was not requeued.

The pointer/manifest checks were repeated against the live main tree. The underlying payloads were not freshly downloaded during this pass; the structured verification records are prior verification evidence.

## Current official-release discovery

Official listings/pages checked in web research:

- Income Tax e-Filing latest-news page: latest dated entries remain 06-Nov-2026 (Notification 141/2026) and 03-Nov-2026 (Notification 139/2026). Both are already represented in the manifest. The page shows no newer dated tax item.
- Notification 141/2026 is dated 04-Nov-2026 and its official two-page PDF text identifies the IFSC aircraft-leasing dividend TDS exemption subject to Form 1(N); clause 3 deems it effective from 01-Apr-2026. Its manifest status is `downloaded` (323,675 bytes) and its LFS pointer matches the manifest SHA/size, but it has no structured media-verification record. A normal-TLS binary download attempt failed; do not elevate it to independently verified media on the basis of a text view.
- CBIC-GST homepage/What's New lists HSNS Notification 03/2026 and older HSNS advisories; Notification 03/2026-HSNS Cess is already manifest-downloaded. No new instrument was identified.
- GST Council newsletter catalogue shows the 85th edition (April 2026) as latest; the 57th GST Council recommendations/FAQ dated 08-Oct remain already represented and are nonbinding recommendations until implemented by law.
- GSTAT announcements show the BharatKosh circular dated 03-Nov, the E-Journal announcement dated 24-Sep (judgments through 31-Aug), and the bench reconstitution dated 01-Aug. These are already queued or represented. The E-Journal is an index/catalogue, not an individual judgment; its exact route/API and judgment binaries remain unresolved.
- Supreme Court and High Court searches did not surface a new substantive tax judgment/order body dated 10-Nov. ITAT pronouncement lists remain indexes unless an individual order body is verified.
- eGazette searches did not surface a new tax-specific 10-Nov item. Direct binary retrieval was not completed.

No Bills were reclassified as enacted law, no GST Council recommendation was treated as binding law, and no title/index was treated as proof of PDF media.

## Host status and blockers

Web-side access is not runner-side reachability. No Actions runner steps executed in this pass.

- Web pages responded: `www.incometax.gov.in` latest-news/PDF text view; `cbic-gst.gov.in` homepage; `gstcouncil.gov.in` newsletter; official GSTAT search/index surfaces; official Income Tax Department Finance Act 2025 PDF text view.
- Direct web retrieval of GSTAT detail pages timed out. eGazette binary retrieval failed. The runtime's normal-TLS download attempts for Notification 141/2026 and Finance Act 2025 also failed without a diagnostic that can safely be attributed to a specific TLS error.
- Existing runner blockers remain: `egazette.gov.in` certificate-verification failure (do not disable TLS); `taxinformation.cbic.gov.in` prior issuer-chain failure/502; `gstat.gov.in` prior strict-TLS handshake failure; CESTAT final-order search CAPTCHA-gated (no bypass); `www.incometaxindia.gov.in` legacy/headless API on manual 24-hour cooldown through **2026-11-10 18:38:49 UTC** after 11 HTTP 403 responses. No cooldown was bypassed.

## Actions workflow

- [Actions run #912](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42648849248), attempt 5, started 2026-11-09 21:49:38 UTC and completed as failure within seconds.
- Job: `download-and-commit`, job ID `129463388726`; no visible steps; log retrieval returned HTTP 404 `BlobNotFound`.
- Collector attempts attributable to this attempt: **0**; downloader failures attributable to this attempt: **0**; new PDFs: **0**; actual LFS bytes added: **0**. The workflow failure is separate from a downloader failure.
- The workflow file still declares hourly cron `21 * * * *` UTC. No schedule change, pause or cancellation was made.

## Highest-value remaining work

1. Obtain and verify the original as-enacted Income-tax Act, 1961 separately from the consolidated India Code copy; reconcile amendments and commencement history.
2. Reconcile the Income-tax Act, 2025 authoritative version and commencement history.
3. Resolve the unmanifested Finance Act 2025 pointer only after a real official binary is downloaded and identity/hash/size matched; then add the manifest record if all checks pass.
4. Recover enacted Finance Acts and separate Bills/memoranda by year, especially 2009–2014, subject to source terms.
5. Complete Income-tax Rules 1962/2026, amendments, corrigenda, forms, instructions, schemas and validation rules.
6. Complete original GST Acts, post-2017 amendments, CBIC Rules/notifications/circulars/orders, treaties/protocols and substantive SC/HC/ITAT/CESTAT/GSTAT decisions.
7. Finish the LFS payload/signature/first-page/hash audit and authorized migration of the 267 ordinary-Git PDFs.

Coverage remains incomplete. No third-party mirror, TLS bypass, CAPTCHA bypass, fabricated media or alternate write route was used.
