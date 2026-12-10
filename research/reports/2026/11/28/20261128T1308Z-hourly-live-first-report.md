# Hourly live-first checkpoint — 28 November 2026, 18:38 IST / 13:08 UTC

## New official publication discovery

### GST Appellate Tribunal (official website)
The official GSTAT Latest Updates listing now displays two entries dated **28-11-2026**:
1. “Circular regarding payments on BharatKosh”
2. “Reconstitution of Benches and revised classification of categories of cases in GSTAT”

Official listing: https://gstat.gov.in/Whats-new

Detail pages:
- https://gstat.gov.in/whats-new/36 — BharatKosh circular
- https://gstat.gov.in/whats-new/35 — bench reconstitution/classification

These are **two newly observed official listing-date updates**, not yet verified new legal instruments. The BharatKosh circular's file/signature metadata has previously been reported as dated 02-Nov-2026, and the official archive page for bench reconstitution still shows 01-Aug-2026 with a 749 KB attachment. The dates/attachments need binary/version comparison before classifying either as a new issue or revised instrument. Treat as high-priority official version-check candidates.

Official public announcements archive: https://gstat.gov.in/announcements

### eGazette
The official eGazette home listing now exposes weekly Gazette IDs **278254, 278242 and 278241**, dated 28-Nov-2026; 278254 is the newest surfaced weekly issue. The 28-Nov extraordinary entries visible in current listings concern other ministries (including transport/highways, environment, power, coal, labour, MCA/IBBI); no new tax-specific extraordinary instrument was identified from the visible titles.

Official listing: https://egazette.gov.in/

Weekly issues contain multiple ministries/subjects and have not been downloaded or text-scanned in this run. Their tax relevance is therefore **unclassified**, not “no tax content.”

### Previously surfaced 27-Nov candidates — not new this interval
The official eGazette listing continues to show:
- Gazette ID **278237** — Income-tax (Ninth Amendment) Rules, 2026, dated 27-Nov.
- Gazette ID **278238** — Common Adjudication Authority, dated 27-Nov.

These were already surfaced in the previous checkpoint and are not counted as newly discovered this interval. The official listing verifies the title/date, but no new PDF binary or first-page identity check was performed this run.

Official eGazette search/listing evidence:
https://egazette.gov.in/

## Ingestion delta

- New distinct tax-law instruments verified from official full text this interval: **0**
- Newly observed official listing updates requiring version comparison: **2 (GSTAT)**
- New verified PDF binaries: **0**
- Actual LFS payload bytes added: **0**
- Collector download attempts: **0**
- Collector download failures: **0**
- Historical catalogue families reconciled: **0**

No media is claimed as archived.

## Live repository state

The authenticated GitHub connector fetched the current `main` file metadata:
- `research/download-queue.json`: blob SHA `b9a1c4519618373d9d3a99e660603f16ebf1cdde`
- `research/download-manifest.json`: blob SHA `5a430f0357cffd7fc773a3e4df1f08ffd103b866`
- `.github/workflows/ingest-official-pdfs.yml`: blob SHA `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

The queue and manifest fetches returned empty content despite valid blob metadata. I did not attempt to rewrite either large file without its current parsed content. Their SHAs match the prior checkpoint, so no queue/manifest delta is evidenced.

Last successfully parsed carry-forward values (not recalculated in this run):
- Queue: 1,038 unique candidates
- Manifest: 2,716 records; 2,714 unique IDs; 2 duplicates; 2,715 downloaded-status; 1 pending
- Manifest-declared byte sum: 1,820,669,294 bytes

The declared byte sum is not a current LFS payload audit.

## Source access and blockers

- **GSTAT official site:** listing/detail pages surfaced through official-domain search and indexed page content. Full attachment bytes and attachment hashes were not retrieved.
- **eGazette:** official listing accessible via search/index; direct page open returned a 502. Known GitHub Actions TLS certificate failure remains documented. Runner TLS was not tested this run; verification was not disabled.
- **Income Tax Department:** official notifications page opened, but the browser text extraction exposed only the page shell, not notification rows. No new CBDT item confirmed.
- **CBIC Tax Information Portal:** current indexed latest-update listing still showed 28-Oct-2026 as its visible update; no newer CBIC release confirmed through that listing.

## Actions and historical coverage

Latest previously reported Actions run: [#1027](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46105302324), reported failed before runner allocation. I could not retrieve a fresh run list or job logs in this run, so this is not a new Actions status verification. No collector execution or LFS transfer is evidenced.

Highest-value historical gaps remain:
1. Original/as-enacted Income-tax Act 1961 and full amendment/commencement chain.
2. Income-tax Rules 1962 and 2026, including original texts, amendment notifications and corrigenda.
3. Finance Acts, Bills and memoranda by year.
4. Income-tax Act 2025 transition/commencement and annual forms/instructions/schema/validation rules.
5. CGST/IGST/UTGST/Compensation Acts and CBIC notifications, circulars, orders and corrigenda.
6. DTAA/TIEA/MoU treaty versions and protocols.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments/orders.
8. Full LFS pointer/object reconciliation against manifest hashes and actual bytes.

No subject/year catalogue is marked complete.

## Automation
The existing NeuroTrom automation was found enabled, with no end date in its saved schedule. It was not disabled or paused.
