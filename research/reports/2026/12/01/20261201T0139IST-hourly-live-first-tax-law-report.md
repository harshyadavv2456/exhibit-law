# Hourly live-first tax-law collector report — 1 December 2026, 01:39 IST

## New-release discovery

- **New official tax-law publications confirmed after the previous check: 0.**
- Two previously surfaced Ministry of Finance eGazette entries dated **30-Nov-2026** were revalidated on the official listing:
  - **CG-DL-E-30112026-278301** — catalogue subject begins “Glufosinate rescission notification and antidumping notification” (truncated in listing).
  - **CG-DL-E-30112026-278319** — “Tariff Value Notification”.
- Their metadata is now persisted in `research/download-queue-addenda/2026-12-01/20261201T0139IST-egazette-30nov-candidate-reconciliation.json`, commit `daddaad0126553d1ff4fd15da9cd1b8956408df5`. The shard is explicitly `merge_on_main:false`; the canonical queue was not changed. Instrument numbers, effective dates, legal classifications, direct PDF URLs and final URLs remain unknown. No classification was inferred from the catalogue titles.
- The official eGazette listing surfaced both Gazette IDs and publication date; direct page opening was disabled in the web reader and no binary PDF URL was resolved. Official listing: https://egazette.gov.in/
- The Supreme Court’s 30-Nov tax/revenue order candidates are already captured in the 30-Nov 21:10 IST metadata shard; no additional tax/revenue case upload after that checkpoint was identified. The official page still shows the previously staged GST/customs/income-tax order listings. The signed order bodies remain unverified.
- ITAT’s official notice board shows 30-Nov pronouncement lists and 1-Dec cause lists, but no substantive signed order body was verified. GSTAT’s official search result advertises its E-Journal with judgments reported up to 31-Aug-2026; this is a useful historical-corpus lead, not a newly published legal instrument.
- The official CBIC Tax Information Portal search result still shows latest-updates entries through 28-Oct-2026. The GST Council homepage still surfaces the 57th-meeting press release and FAQ. No newer dated CBDT/CBIC/GST Council release was confirmed in this check.

## Canonical queue and manifest

- Main at run start: `348a5abdaa252fbc4b53a70e22b154590a8ebbda`.
- Main after the metadata shard commit: `daddaad0126553d1ff4fd15da9cd1b8956408df5`.
- Queue blob SHA remains `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes).
- Manifest blob SHA remains `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes).
- Source-registry blob SHA: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`.
- The authorized GitHub connector returned empty bodies for queue and manifest in UTF-8, base64, and ranged reads. The tree SHA was not exposed by the available authenticated read connector.
- Last reconciled snapshots only—not freshly parsed in this run—remain: queue **1,038** records; manifest **2,716** records / **2,714** unique IDs / **2** duplicate IDs; manifest-declared bytes **1,820,669,294**. These are carried-forward manifest/snapshot values, not an actual LFS payload audit.
- Exact canonical queue membership for Gazette IDs 278301 and 278319 remains **unknown**. Repository code search found no matching indexed entries, but the large queue JSON could not be parsed. The metadata shard is not the canonical queue and workflow consumption of addenda is not established.

## Verified media and protected records

- New verified PDF binaries: **0**.
- New manifest records: **0**.
- Actual LFS payload bytes added: **0**.
- Observable collector download attempts: **0**; the latest inspected Actions job did not start any steps, so there were no runner-side item attempts to count.
- No new document is claimed as archived.

Protected LFS pointers were re-fetched from live `main` and still match their previously recorded OIDs and declared sizes:

| Document | Pointer-declared size | SHA-256 |
|---|---:|---|
| Notification 121/2026 | 421,278 bytes | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3/2026 | 929,515 bytes | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |

These are LFS pointer OIDs and declared sizes, not a fresh download or re-hash of the underlying payloads. Neither record was requeued. The last tree audit recorded 2,439 official PDF paths and 319,680 bytes of pointer text; that tree count was not re-audited in this run.

## Actions and source-host status

- The authoritative workflow still declares hourly cron `21 * * * *` UTC and performs live eGazette discovery and official portal discovery before queue processing/ingestion. TLS verification remains enabled.
- Latest inspected Actions run: [#1036](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46412438396). The job endpoint reports `completed/failure` with `steps=null`; log retrieval returns Azure `BlobNotFound` 404. The platform-side cause is not exposed. No runner-side source probe or ingestion step ran. No rerun was started in this pass.
- eGazette: official listing entries surfaced through search; direct open disabled; no runner probe this run. The previously recorded GitHub Actions strict-TLS certificate failure remains unresolved; verification was not disabled.
- Income Tax Department/e-Filing: official help/FAQ pages readable; the notifications index open returned 403. No new dated tax instrument was confirmed.
- CBIC Tax Information Portal: official search result visible through 28-Oct; direct portal open timed out.
- GST Council: official homepage readable; latest visible 57th-meeting press release/FAQ are earlier material.
- Supreme Court: official homepage/latest-orders page readable; the 30-Nov tax/revenue candidates were already staged; individual signed order bodies remain unresolved.
- ITAT: official search results expose 30-Nov pronouncement/cause-list entries; direct page open timed out; no substantive order body verified.
- GSTAT: official search result exposes the E-Journal and orders area; direct homepage open timed out. Its indexed orders page returned “No records found”; this is a page-level observation, not proof that no judgments exist.

Web-reader accessibility is not runner connectivity. No host is newly declared runner-working in this report.

## Historical backfill

Historical subject/year catalogue families reconciled this run: **0**. The GSTAT E-Journal is a promising official source to inspect for substantive decisions through 31-Aug-2026, but no journal PDFs or underlying judgment binaries were downloaded or verified.

Highest-value gaps remain:
1. Income-tax Act 1961 and Rules 1962 original texts, amendment/commencement history.
2. Income-tax Act 2025 and Rules 2026 transition, forms and validation versions.
3. Finance Acts, Bills and memoranda by year.
4. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules, CBIC notifications, circulars, orders and corrigenda.
5. Treaties, protocols, TIEAs and MoUs with effective-date/version reconciliation.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions.
8. Manifest-to-LFS payload reconciliation, duplicate IDs and unmatched pointers.

`research/LATEST.md`, `research/source-registry.json`, `research/COVERAGE.md` and `research/backfill-plan.md` were not rewritten: their full current bodies were not available for safe whole-file reconciliation, and no runner-side host or catalogue-family results were available to support a source-registry/coverage completion claim. This report and the metadata-only candidate shard are the only repository writes in this pass.
