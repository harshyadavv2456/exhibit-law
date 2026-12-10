# Hourly live-first tax-law collector report — 30 November 2026, 07:40 IST / 02:10 UTC

## Run outcome

- Newly published distinct official tax-law releases confirmed since the prior check (06:37 IST): **0**.
- New official releases freshly re-verified from listings/text during this pass: **3 existing candidates** (not new queue records): Gazette 278237, Gazette 278238, and Gazette 278266.
- New verified PDF binaries: **0**.
- Actual new Git LFS payload bytes: **0**.
- New manifest records confirmed: **0**.
- Historical subject/year catalogue families reconciled: **0**.

## Fresh official publication checks

1. **CBDT Notification No. 155/2026, G.S.R. 1011(E), Income-tax (Ninth Amendment) Rules, 2026** — published 27-Nov-2026, Gazette ID CG-DL-E-27112026-278237. Official Gazette PDF text identifies the instrument and states it comes into force on publication. It inserts rule 288A and Form 180A requiring the New Development Bank to furnish information for its Schedule VII Table 49 exemption claim under the Income-tax Act, 2025. Official source: https://egazette.gov.in/WriteReadData/2026/278237.pdf . Text was indexed and identity-matched; the raw binary was not downloaded or independently parsed in this run.
2. **CBIC Notification No. 98/2026-Customs (N.T.), S.O. 6428(E)** — dated/published 27-Nov-2026, Gazette ID CG-DL-E-27112026-278238. The official eGazette recent extraordinary listing identifies the publication. Indexed text describes appointment of a common adjudicating authority for specified Customs Act show-cause notices concerning Actia Automotive India Pvt. Ltd. Official candidate PDF: https://egazette.gov.in/WriteReadData/2026/278238.pdf . Direct PDF retrieval timed out; no raw binary or first-page validation was completed.
3. **DGTR Final Findings in remand proceedings — Semi-Finished Ophthalmic Lenses from China PR** — DGTR dated 20-Nov-2026; Gazette publication 28-Nov-2026, ID CG-DL-E-28112026-278266. Official Gazette PDF text and official DGTR listing identify the remand findings for Case IDs AD/AA/001/2026 and AD/AA/002/2026. Official Gazette PDF: https://egazette.gov.in/WriteReadData/2026/278266.pdf . Existing metadata shard records permission pending; no binary archive.
4. **CBIC corrigendum G.S.R. 1005(E), Gazette 278172** — dated 25-Nov-2026; official Gazette PDF text corrects the English CGST (Amendment) Rules, 2026 published 26-Oct-2026. This was a source recheck, not a new release.

## Candidate and queue state

The exact 27-Nov CBDT/CBIC candidate IDs are already present in staged metadata shard `research/download-queue-addenda/2026-11-27-1911Z-live-first-official-release-candidates.json` (blob SHA `2e2380f433359afb2ba6a6f6eeee76d818ace5aa`). The DGTR remand item is already in `research/download-queue-addenda/2026-11-29T1510Z-dgtr-ophthalmic-lenses-remand-final-findings.json` (blob SHA `e5866e149e13dde8eefe2d915fb4ba38f3322fb9`).

Both shards are explicitly `merge_on_main:false`; neither is represented as a confirmed canonical queue update. No duplicate shard or queue write was made. The large authoritative queue and manifest bodies were returned empty by the authorized connector, so exhaustive membership/manifest reconciliation is blocked.

Live main head observed from the latest repository commit search before this report: `1408fc733e1db75b7bfbb329f6a648732f52bd0f`.

Live canonical blob SHAs re-fetched:
- `research/download-queue.json`: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`
- `research/download-manifest.json`: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`

Last reconciled snapshots (not fresh counts): queue 1,038; manifest 2,716 records / 2,714 unique; manifest-declared bytes 1,820,669,294. Actual LFS payload total is unverified.

## Runner / source blockers

- The official eGazette listing is available through indexed official pages. The 278237 official PDF text is indexed with matching identity.
- Direct retrieval of eGazette PDFs 278237, 278238 and 278266 timed out or failed; TLS verification was not disabled.
- Prior runner evidence records eGazette TLS certificate verification failures. This run did not reach a runner, so no new runner-side host success/failure probe is claimed.
- Official CBIC/Income Tax alternate binary URLs for the exact same 155/2026 and 98/2026 instruments remain unresolved.
- Reproduction/collection permission for the Gazette/DGTR candidates remains pending. Public listing alone is not permission to archive.

## Actions retry

Re-run of failed job from [Actions run #1034](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46300553681) was accepted. Latest job ID `141587030975` is **queued** at report time; no conclusion or runner steps are yet available. Previous job-log retrieval failed with Azure `BlobNotFound` (HTTP 404). No new PDF attempt is evidenced.

## Historical coverage

No catalogue family was reconciled this run. Highest-value gaps remain:
- Income-tax Act 1961 and Rules 1962 original texts plus full amendment/commencement history and year-wise Finance Acts/Bills/memoranda;
- Income-tax Act 2025 and Rules 2026, transition/commencement chain, forms, instructions, FAQs, schemas and validations;
- CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC notifications, rules, circulars, orders and corrigenda;
- treaty/protocol/TIEA versions and effective dates;
- substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions;
- canonical queue/manifest and actual LFS object reconciliation.

No completeness or archival-success claim is made. The workflow schedule remains configured; this run did not disable or pause it.
