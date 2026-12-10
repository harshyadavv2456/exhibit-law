# Hourly live-first tax-law collector report — 1 December 2026, 15:40 IST

## New-release discovery

Three Ministry of Finance Gazette IDs published 30-Nov-2026 were surfaced in this pass, representing four instruments. Because the prior collector checkpoint did not record these IDs, this is a catch-up discovery; I cannot prove their first publication occurred after the last successful check.

1. **Gazette 278307 — CBDT Notification 157/2026, S.O. 6485(E)**. Business-trust unit income dividend TDS specification under section 393(1), Table 4(ii), Income-tax Act, 2025. Secondary transcription identifies effect from Gazette publication and applicability to tax year 2026-27. Official binary/first-page validation remains pending.
2. **Gazette 278319 — CBIC Notification 99/2026-Customs (N.T.), S.O. 6498(E)**. Customs Act section 14(2), substitutes tariff-value Tables in Notification 36/2001-Customs (N.T.). Secondary transcription states effective 1-Dec-2026. Official binary/first-page validation remains pending.
3. **Gazette 278304 — Central Excise Notifications 59/2026 (G.S.R. 1014(E)) and 60/2026 (G.S.R. 1015(E))**. Official Gazette PDF text surfaced: diesel SAED entry becomes ₹8/litre and ATF entry ₹7.50/litre, both effective 1-Dec-2026. The official PDF text is searchable, but no collector-side binary, hash or LFS validation occurred.

The discovery shard was committed as metadata only: [source-registry addendum](../source-registry-addenda/20261201T1540IST-live-first-tax-law-discovery.json). It is not a canonical queue insertion. The queue body was unavailable, so no claim is made that these candidates were added idempotently to the canonical queue.

Deduplication: Gazette 278311 reflects already-known Notification 155/2026 (Income-tax Ninth Amendment Rules, 2026), previously identified as Gazette 278237; do not create a second legal-document item. Gazette 278301 (anti-dumping/glufosinate) was already reported in the prior run.

GSTAT Latest Updates shows 1-Dec dates for two procedural listings, but the official homepage/archive still show 3-Nov and 1-Aug. Treat this as index-date drift, not new or revised instruments.

## Ingestion and media

- New verified PDF binaries this run: **0**
- Actual new LFS payload bytes this run: **0**
- New manifest records this run: **0**
- Canonical queue/manifest mutation: **none**
- Historical PDF binaries newly verified: **0**
- Subject/year catalogue families reconciled: **0**

Last available completed collector evidence is Actions [run #1045](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46574490331): four attempts, all failed (two eGazette first-page identity mismatches, one Supreme Court endpoint non-PDF response, one NAA endpoint non-PDF response); final progress/integrity step failed. The priority-LFS check in that run validated 33 existing objects totaling 36,369,157 bytes—existing verified media, not new uploads. The current scheduled Actions run/status could not be enumerated through the connected GitHub functions, so no newer conclusion is asserted.

## Live repository evidence

Before the metadata commit, current file blobs were fetched from main:

| File | Blob SHA |
|---|---|
| download queue | `fddcf7b1264a0afbcbb2eb38f8d716461878479b` |
| download manifest | `112f004e24afe797c43fa0ffde008b11fba70928` |
| source registry | `7b164880eb5a55d87ef77d8dd49fad4a789867f4` |
| workflow YAML | `0739c35bcdef02cc511fc8e47218dba91e8b0df8` |

The multi-megabyte queue and manifest bodies returned empty from the authorized connector. Last reconciled snapshot only: queue **1,054**; manifest **2,716 records / 2,714 unique**; declared bytes **1,820,669,294**. These are carried-forward claims, not freshly parsed counts or actual LFS payload totals. Tree evidence previously showed 2,439 PDF paths and 319,680 bytes of pointer text; pointer text is not media payload.

Latest prior verified main SHA from the earlier report was `2de76b962066eb84e6465695e1ab97c7b52f971a`; the main SHA at this run's start could not be independently queried. This report and the discovery shard were written to main via the authorized GitHub Contents API. Current run commit SHA is provided in the final response.

## Source status

- Official eGazette listing: indexed listing surfaced; direct PDF reader access failed for IDs 278307 and 278319. Strict-TLS runner retrieval is not established for this pass.
- Official Gazette PDF 278304: official PDF text surfaced through search; runner binary download and LFS transfer not executed/verified here.
- Income Tax e-Filing: latest indexed dated statutory news remains 6-Nov-2026.
- CBIC Tax Information Portal: latest indexed dated update remains 28-Oct-2026.
- GSTAT: current listing has date conflicts noted above.
- Last runner evidence (#1045): `wm.incometaxindia.gov.in` RSS 403; GSTAT listing routes TLS certificate verification failure; Income Tax headless search 403; two order endpoints returned non-PDF. TLS verification was not disabled.

## Historical gaps

Highest-value open families remain original and amendment histories for Income-tax Acts 1961/2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; GST Acts and post-2017 CBIC instruments; treaty/protocol versions and effective dates; annual forms/instructions/FAQs/schema/validation rules; substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments; and manifest-to-LFS object reconciliation.

No coverage-completeness claim. `research/LATEST.md`, `COVERAGE.md` and the canonical queue/manifest were not rewritten because the large current bodies could not be safely read and reconciled.
