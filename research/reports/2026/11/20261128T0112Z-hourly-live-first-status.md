# NeuroTrom hourly run — 28 November 2026, 06:42 IST

## Live state fetched first

- Branch: `main`
- `research/download-queue.json` blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes, based on prior live tree metadata)
- `research/download-manifest.json` blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes, based on prior live tree metadata)
- `.github/workflows/ingest-official-pdfs.yml` blob SHA: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`; hourly cron `21 * * * *` remains present.
- The oversized queue and manifest returned empty content through the authenticated file reader, including bounded line requests. No mutation was attempted. Counts below are therefore carried-forward last-parsed snapshots, not freshly parsed live totals.

## Release discovery — primary priority

No newly published in-scope instrument dated 28-Nov was confirmed in official listings checked. Latest visible tax-related central Gazette entries remain 27-Nov. CBIC Tax Information Portal's latest visible indexed notification remains 10/2026-Central Tax (Rate), 28-Oct; Income Tax Department portal's latest visible update remains 6-Nov. These listing observations are not an exhaustive check of every court/tribunal or source.

Re-identification / cross-reference of previously staged 27-Nov candidates:

1. Gazette ID **278238**: official eGazette listing confirms 27-Nov-2026 and Ministry of Finance. The exact instrument is cross-identified by secondary indexes as **Notification No. 98/2026-Customs (N.T.), S.O. 6428(E)**, appointing a common adjudicating authority in Actia Automotive India Pvt. Ltd. matters under Customs Act, 1962. This is an identity lead only: official binary and first-page verification are pending. Official listing: https://egazette.gov.in/ ; secondary cross-reference: https://gazettetracker.com/g/CG-DL-E-27112026-278238
2. Gazette ID **278237**: official listing title/date remain Income-tax (Ninth Amendment) Rules, 2026. Exact text/version and first page still unverified. Do not confuse with Notification 52/2026 under the 1961 Act.
3. Gazette ID **278212**: official listing identifies a 27-Nov income-tax notification concerning ONGC Energy Centre Trust; exact notification number/text and PDF identity remain pending.
4. Gazette ID **278190**: official listing identifies a tariff-value notification; secondary indexing cross-identifies Customs Notification 97/2026-Customs (N.T.), S.O. 6393(E), dated 26-Nov. Treat the tariff schedule as unverified until official PDF text is parsed.

The official eGazette PDF URL pattern was tested for 278238: https://egazette.gov.in/WriteReadData/2026/278238.pdf . Web reader returned inaccessible; no PDF bytes were obtained. No alternate official binary was verified.

## Ingestion / repo changes

- Newly discovered distinct publications since last successful check: **0 confirmed**
- New official listing candidates staged: **0** (queue content could not be parsed safely; do not assume queue write)
- New verified PDF binaries: **0**
- Actual LFS payload bytes added: **0**
- Collector download attempts: **0**
- Repository writes: **0** (this checkpoint is not committed; queue/manifest untouched)

## Carry-forward snapshot (not freshly parsed)

- Queue: **1,038 unique candidates** (last parsed snapshot)
- Manifest: **2,716 records / 2,714 unique / 2 duplicate / 2,715 downloaded-status / 1 pending**
- Manifest-declared bytes: **1,820,669,294** (not an LFS payload audit)
- Notification 121/2026 and Notification 3 of 2026 were not requeued.

## Actions

Latest run available from prior evidence: [#1026](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46074221192). Prior failed-job retry had zero steps and log retrieval returned Azure BlobNotFound; no runner-side execution or host test was evidenced. No newer run/job metadata was available through the GitHub Actions tools exposed in this pass, so this run's status is **not freshly confirmed**.

## Source status

- Readable through web research: official eGazette listing, CBIC Tax Information Portal landing/latest update snippet, ITD latest-news listing, ITAT homepage.
- Not verified from runner: all host reachability and TLS status.
- PDF retrieval blocker: eGazette direct PDF inaccessible in web reader; Actions runner has not reached a step in prior attempts.
- No TLS verification disabled and no third-party PDF treated as archive media.

## Backfill

Historical catalogue families reconciled this run: **0**. Highest-value gaps remain: Income-tax Act 1961/Rules 1962 original texts and amendment history; year-wise Finance Acts/Bills/memoranda; Income-tax Act 2025/Rules 2026 transition; post-2017 GST/CBIC instruments and corrigenda; treaty/protocol versions; annual forms, instructions, schemas and validation rules; substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments; and manifest/LFS duplicate-unmatched reconciliation.

Coverage remains incomplete. New-release monitoring remains the first priority; historical backfill continues secondarily.
