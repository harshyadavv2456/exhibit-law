# NeuroTrom AI Tax-Law Collector — Continuation Checkpoint

**Checked:** 2026-10-31 12:35 UTC (18:05 IST)
**Authenticated collaborator:** harsh070104yadav-oss
**Live main tree SHA:** b6cab5ac25d7a03dcbf7576632d9def9f5aacf27
**Prior detailed report:** research/reports/2026/10/31/1108Z-run15.md

## Status relative to 2026-10-11 baseline

The 2026-10-11 snapshot (27 PDFs / 46.4 MiB, workflow run #20) has been superseded by continuous operation. Current live state:

| Metric | Value |
|---|---:|
| Manifest records | 2,700 |
| Downloaded records | 2,699 |
| Pending records | 1 |
| Downloaded PDFs | 2,688 |
| Declared / downloaded PDF-path bytes | 1,806,789,270 / 1,805,967,402 |
| Total declared bytes | 1,812,055,070 |
| Queue unique candidates | 273 |
| Manifest SHA (approx) | ca2a2769feac1c9f577f0da2e6b379c3cdea41c9 |

Finance Act 2025 enacted Gazette (Act No. 7 of 2025, CG-DL-E-29032025-262125) is already represented at `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf` (1,280,178 bytes, SHA-256 6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6). Commencement notification, Highlights, Mepco judgment, ITAT Practice Note and many other 2025–2026 instruments are archived under LFS.

## Hourly system

`.github/workflows/ingest-official-pdfs.yml` contains `cron: '21 * * * *'` (hourly at minute 21 UTC) plus `workflow_dispatch` and selective push triggers. Concurrency group prevents overlapping writers. Discovery scripts (eGazette, official portals, SC tax orders, gazette backfill) and the binary ingest helper run on schedule. Separate ChatGPT hourly automation remains enabled.

Recent Actions runs #561 and #562 failed before allocating a runner (0 steps, log HTTP 404). This is an Actions infrastructure observation, not a source absence.

## Source observations this check

- egazette.gov.in direct PDF fetch in this environment hits SSL issuer issues (consistent with prior strict-TLS handling via intermediates). Catalogue remains accessible via search.
- Consolidated Income-tax Act 1961 as amended by Finance Act 2025 at https://www.incometaxindia.gov.in/Documents/income-tax-act-1961-as-amended-by-finance-act-2025.pdf returns HTTP 403 (prior cooldowns noted).
- Official ITD acts page still indexes the consolidated PDF link.
- No new unrepresented primary tax instruments verified in this bounded probe beyond the already-queued Gazette 277559.

## Remaining high-value historical gaps (unchanged from latest report)

1. Original as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda.
4. Post-2017 GST Acts, Rules and CBIC notifications/circulars/orders.
5. DTAA/TIEA treaties and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders.
8. 278 archived-but-unindexed documents and full-hash verification beyond 80 files.

**Coverage remains incomplete.** No subject/year family is marked complete. The collector continues to process the 273-item queue in batches (max ~35 new verified PDFs per run) under host cooldowns and identity checks.

## Next actions (automated)

- Continue hourly discovery + ingest via the existing workflow.
- Retry cooldowned hosts (eGazette, ITD) after expiry.
- Expand historical backfill for pre-2017 acts, full Finance Act series, GST corpus and treaty texts as official endpoints are confirmed.
- Never archive without %PDF- signature, verified final/source URL, repository path, byte count and SHA-256.
- Distinguish enacted Acts, Bills, explanatory summaries, commencement notifications, court listing/viewer pages and third-party copies.

This report is metadata only. No PDF bytes or queue/manifest media records were altered.
