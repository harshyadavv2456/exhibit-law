# Hourly live-first tax-law collector report — 30 November 2026, 09:05 IST / 03:35 UTC

## Outcome

- Newly confirmed distinct official tax-law publications since the 05:39 IST discovery checkpoint: **0**.
- New official-source listing checks performed: eGazette recent uploads / 28-Nov gazette index; Income Tax Department latest-news page; CBIC Tax Information Portal; GST Council press releases; Supreme Court Latest Orders; ITAT notice board and homepage; GSTAT homepage.
- New verified PDF binaries: **0**.
- Actual new Git LFS payload bytes: **0**.
- New manifest records confirmed: **0**.
- Historical subject/year catalogue families reconciled: **0**.

This is a discovery/reconciliation checkpoint, not a successful collector execution.

## Official publication findings

### Income tax / CBDT

The Income Tax Department latest-news page currently surfaces Notification 141/2026 (dated 4-Nov) and Notification 139/2026 (dated 30-Oct), with no newer item visible. Notifications 140, 142–150 and 153 were already discovered and staged in the 05:39 IST report; they were not re-added.

### CBIC / GST / Customs

The CBIC Tax Information Portal's visible Latest Updates feed still shows notifications dated 28-Oct-2026. It lists 10/2026 Central Tax (Rate), 10/2026 Integrated Tax (Rate), 10/2026 UT Tax (Rate), and 09/2026 Central Tax (Rate) amendments implementing 57th GST Council recommendations / special T-O-T procedure. These are not newly published in this interval and are already part of the staged October release batch.

The GST Council press-release archive continues to show the 57th Meeting recommendations dated 08-Oct-2026. This is recommendation material, nonbinding until implemented by competent legislation/notifications.

### Gazette / DGTR

The official eGazette recent-extraordinary listing is showing 28-Nov-2026 entries. Tax-relevant candidate previously staged:
- Gazette ID 278266: DGTR final findings in remand proceedings concerning semi-finished ophthalmic lenses from China PR (DGTR date 20-Nov; Gazette publication 28-Nov). No new distinct release was found in this run; reproduction permission and raw binary validation remain pending.

The 28-Nov extraordinary entries 278267–278269 are Ministry of Road Transport and Highways land-acquisition notifications, not tax-law publications. Recent Gazette index pages also list weekly issues dated 28-Nov (IDs 278239–278254); the accessible index did not expose full tax-relevant contents for all weekly PDFs, so no tax classification was inferred from those titles alone.

### Courts and tribunals

- Supreme Court Latest Orders shows 28-Nov Hockey India v. Hockey Association of Odisha, C.A. 14953–14955/2026, which is not a tax matter. No newer substantive tax judgment was identified in the visible latest-order listing.
- ITAT official notice board shows 30-Nov cause lists and a Mumbai pronouncement list of orders for 25-Nov and 30-Nov, uploaded 27-Nov. Cause lists are not archived as substantive judgments; the pronouncement list is a discovery lead only, not a verified judgment corpus addition.
- GSTAT homepage displays live case statistics and bench announcements; no newly published substantive signed judgment/order was confirmed from the visible official page.

## Live repository state

- Latest main commit observed from authenticated commit search: `1efe61cb0d510b699ee67548039dbd5233ad9d07` (30-Nov-2026 08:40 IST). Subsequent report commit will be recorded below.
- Canonical queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`.
- Canonical manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`.
- Both large JSON contents returned empty through the authorized connector. Therefore current queue count, current manifest record count, declared-byte total and queue membership cannot be freshly parsed in this run.
- Last reconciled snapshots remain queue 1,038; manifest 2,716 records / 2,714 unique / 2 duplicates; 1,820,669,294 declared bytes. These are **stale manifest snapshots**, not current verified totals or LFS payload bytes.
- The two priority files were re-fetched as LFS pointers:
  - Notification 121/2026: OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, pointer size 421,278 bytes.
  - DGIT(Systems) Notification 3/2026: OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, pointer size 929,515 bytes.
  Their pointer texts are unchanged. Underlying LFS payloads were not fetched and re-hashed; neither was requeued.

## Actions and source-host status

- Workflow file re-fetched from main: `.github/workflows/ingest-official-pdfs.yml`, blob SHA `0739c35bcdef02cc511fc8e47218dba91e8b0df8`.
- Hourly cron remains `21 * * * *` UTC; discovery steps precede ingestion; strict TLS remains enabled.
- Latest Actions run/attempt retrievable through the authorized connector remains run #1034, attempt 5, job 141548795284: failed before runner assignment (`steps=[]`, runner ID 0). The job log returned Azure `BlobNotFound` (HTTP 404). No collector attempt or LFS transfer is evidenced.
- The next scheduled trigger (03:21 UTC) had passed by this checkpoint, but the connected GitHub Actions tools do not provide a run-list/latest-run action. I could not independently inspect a post-03:21 run, so its status is **unknown**, not assumed failed or successful.
- Web-reader checks: Income Tax Department page, CBIC Tax Information Portal, GST Council archive, eGazette index, Supreme Court latest orders, ITAT pages and GSTAT homepage were accessible in web research. Direct eGazette binary retrieval / runner-side TLS tests were not performed in this run. Known GitHub Actions eGazette certificate-chain failure remains unresolved; TLS verification was not weakened.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act 1961 and Income-tax Rules 1962, full amendment/commencement/corrigenda chain.
2. Annual Finance Acts, Finance Bills and memoranda by year.
3. Income-tax Act 2025 transition history, 2026 Rules and forms/schema/validation versions.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC notifications, circulars, orders and corrigenda.
5. Treaty/protocol history and a searchable corpus of signed substantive SC/HC/ITAT/CESTAT/GSTAT judgments.
6. Manifest-to-LFS reconciliation, including binary signatures, first-page identity, final official URL, byte counts, SHA-256 and actual payload availability.

No catalogue family is marked complete.

## Final repository state

- Report path: `research/reports/2026/11/30/20261130T0905IST-hourly-live-first-source-audit.md`.
- Report commit: pending at report creation; verify after commit.
- No canonical queue or manifest write was attempted because the large live contents could not be parsed safely. No PDF media or LFS payload was added.
