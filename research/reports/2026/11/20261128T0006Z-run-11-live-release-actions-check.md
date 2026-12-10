# Hourly live-release and Actions checkpoint — 28 November 2026, 05:34 IST / 2026-11-28T00:04Z

## Scope and fresh state

- Fresh Git tree read: `main` SHA `1f39a949e40ba6d05483d4de5c553c75d7e7c474`.
- Fresh file blob SHAs:
  - `research/download-queue.json`: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes; content not exposed by connector for full parse).
  - `research/download-manifest.json`: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes; content not exposed for full parse).
  - `research/LATEST.md`: `1a9cd346ba1fb4ba5b4d582b3519359b699ff497`.
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`.
- The current queue and manifest blobs match the last reconciled snapshots; no full JSON parse or LFS inventory was possible in this run.

## Official new-release discovery (first priority)

- **No distinct official tax-law publication dated 28-Nov-2026 was found** on the checked current listings. The latest visible central Gazette entries remain dated 27-Nov; the Income Tax Department's public Latest Updates panel shows 06-Nov, and CBIC Tax Information's Latest Updates panel shows 28-Oct. These are listing observations, not proof that all relevant portals/catalogues were exhaustively checked.
- Four 27-Nov Gazette candidates (278237, 278238, 278212, 278190) were already staged in the existing 27-Nov candidate shard(s); they are not counted as newly discovered this interval.
- The existing official eGazette listing identifies Gazette 278237 as **Income-tax (Ninth Amendment) Rules, 2026**, dated 27-Nov, and supplies the official PDF locator `https://egazette.gov.in/WriteReadData/2026/278237.pdf`. A secondary full-text index reports G.S.R. 1011(E), insertion of Rule 288A and Form 180A for New Development Bank reporting under the Income-tax Act, 2025, effective on Gazette publication. This secondary transcription is only an identity lead: the official PDF could not be opened by the reader, so no first-page/binary identity is asserted.
- 278212 remains an official Ministry of Finance tax-notification listing under the Income-tax Act, 2025, but exact beneficiary/number/effective date remain pending official PDF verification.
- 278190 remains an official Customs tariff-value listing; secondary index reports Notification 97/2026-Customs (N.T.) / S.O. 6393(E), but the exact instrument was not confirmed from the official PDF.
- Official PDF direct-open attempts for 278237, 278212 and 278238 returned reader access errors. No TLS verification was disabled and no alternate unofficial mirror was used as archive source.

## Ingestion and archive delta

- New verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- New manifest records: **0**.
- Collector download attempts: **0** (the scheduled runner never executed).
- Queue additions confirmed persisted: **0**.
- Metadata candidates already staged in repository: existing shard(s), not duplicated in this report.

## Actions inspection and retry

- Latest Actions list returned scheduled run **#1026**, URL: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46074221192
- Attempt 2 had failed before runner assignment. I invoked the authorized failed-job rerun once more; GitHub accepted it.
- Attempt 3 completed **failure** at 2026-11-28T00:06:26Z. Job `140795885665` had **zero steps**; step list was empty. Log retrieval returned Azure `BlobNotFound` (404). No collector code, source fetches or tests ran.
- Latest run-list endpoint contained no newer scheduled run #1027; the expected subsequent scheduled check has not appeared in the returned list as of this checkpoint. This is a workflow scheduling/runner blocker, not a collector source result.

## Current live metadata claims (not a fresh full audit)

- Queue: last fully reconciled snapshot **1,038 unique candidates**; current blob SHA unchanged as above.
- Manifest: last reconciled snapshot **2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending**.
- Manifest-declared bytes: **1,820,669,294**. This is a stored manifest claim, not actual LFS bytes freshly verified this run.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 were not requeued; no media validation was performed against their stored LFS objects this run.

## Source/coverage status

- Web-reader access worked for official eGazette listings, the Income Tax Department portal and CBIC Tax Information portal.
- Official eGazette direct PDF opening failed in the web reader for the named files. CBIC portal displayed its latest listing date, but no runner-side test occurred.
- Host reachability from GitHub Actions remains **untested** because no job steps ran. Prior reported eGazette TLS certificate failure remains unresolved; strict TLS stays enabled.
- Historical catalogue subject/year families reconciled this run: **0**. Highest-value gaps remain Income-tax Act 1961 and Rules 1962 original/amendment chain; annual Finance Acts/Bills/memoranda; Income-tax Act 2025 and Rules 2026 transition; GST/CBIC instruments and corrigenda; treaty/protocol versions; annual forms/schema/validation; substantive signed tax judgments/orders; and duplicate/unmatched LFS reconciliation.
- Coverage remains incomplete. This report records discovery and runner failure only; it does not claim any PDF archive success.
