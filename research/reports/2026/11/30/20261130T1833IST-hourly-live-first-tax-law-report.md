# Hourly live-first tax-law collector report — 30 November 2026, 18:33 IST

## Live publication discovery (primary workstream)

Official source checks performed during this run:

- Supreme Court of India Latest Orders listing: the crawl available on 30-Nov-2026 showed newly uploaded tax-related entries, including **Assistant Commissioner of Income Tax v. UK Grid Solutions Ltd.** (Diary 48332/2026), **Commissioner of Income Tax v. Sangri La International Hotel Management Pte. Ltd.** (Diary 60433/2026), and **Spherion Solutions Pvt. Ltd. v. Additional Commissioner, Adjudication, CGST Delhi North** (Diary 70664/2026). The listing timestamps were approximately 15:35–15:36 IST on 30-Nov. These are metadata-level candidates only: individual official signed order PDFs, final download URLs, first-page identity, and bytes were not obtained in this run. No holding or outcome inferred.
- CBIC Tax Information Portal was checked. Its indexed Latest Updates currently showed an entry dated **28-Oct-2026**, not a November release. The portal's dynamic latest-updates view did not expose a reliable complete newer list in this check.
- Income Tax Department latest-news listing remained indexed through **06-Nov-2026** (Notification 141/2026) and earlier entries. No newer official department news entry was confirmed by the indexed listing.
- GST Council official press-release listing showed the **57th meeting recommendations dated 08-Oct-2026**; no newer press release was visible in the retrieved official listing.
- A 25-Nov Gazette-index candidate was surfaced for **Notification 08/2026–Central Tax (G.S.R. 1006(E))**, the Central GST (Second Amendment) Rules, 2026, reportedly effective 01-Dec-2026, and a corrigendum to Notification 05/2026. This candidate is not promoted to verified official archive status: the direct eGazette binary was not retrieved from a verified official endpoint during this run. The third-party Gazette index is discovery-only and is not treated as an official archive source.

Sources:
- Supreme Court Latest Orders: https://www.sci.gov.in/latest-orders/
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/
- Income Tax Department Latest News: https://www.incometax.gov.in/iec/foportal/latest-news
- GST Council Press Releases: https://gstcouncil.gov.in/press-release

## Ingestion and live-state integrity

- Newly verified PDF binaries: **0**
- New manifest records: **0**
- Actual LFS payload bytes added: **0**
- Download attempts performed by this run: **0** (no Actions runner logs or ingestion execution were available to inspect)
- Queue/manifest blob SHAs from the last live fetch: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` / `5a430f0357cffd7fc773a3e4df1f08ffd103b866`.
- The authorized GitHub file connector returned empty content for both large JSON files, despite returning these blob SHAs. Therefore queue membership and manifest totals could not be freshly parsed. Carry-forward only: queue **1,038**; manifest **2,716 records / 2,714 unique IDs**; declared bytes **1,820,669,294**. These are prior snapshot claims, not newly verified counts or LFS object totals.
- Notification 121/2026 and Notification 3/2026 were not requeued; this run did not validate their underlying LFS payloads.
- Historical catalogue families reconciled this run: **0**. Coverage remains incomplete.

## Sources and blockers

- eGazette direct-host TLS issue remains unresolved in runner evidence; strict verification was not disabled. The 25-Nov Gazette candidate remains pending exact official binary resolution.
- The latest collector Actions attempt after the previously documented run #1035 could not be inspected with the connected GitHub Actions tools. No current Actions URL, conclusion, runner-host pass/fail list, or step-level failure count can be truthfully reported.
- No repository write to the canonical queue or manifest was attempted. No PDF/LFS media write occurred.

## Highest-value historical gaps

Act and Rules amendment/commencement chains; annual Finance Acts and Bills/memoranda; Income-tax Act 2025/2026 Rules transition; GST/CBIC amendments and corrigenda; treaty versions; annual forms/schema/validation rules; substantive signed tax judgments; and actual LFS pointer-to-object reconciliation.

## Main state

Last documented main SHA in the prior live-first checkpoint: `842cc34971cbf263d613c8dec789ca9b4c416955` (not re-fetched as the current branch head in this run). Report file commit: `8bca2325d818062bc7c5217841271fe3f8589001`. Latest main commit after the checkpoint update: `0e0cdb4248ae79d75e3a883762255ce15a7eba22`. This is the head produced by the two writes in this run; no claim of post-run Actions completion or complete coverage is made.
