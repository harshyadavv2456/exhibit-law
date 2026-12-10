# Hourly live-first tax-law discovery — 2026-11-25T23:04Z

## Run outcome

This pass performed live GitHub state checks, official-source discovery and a read-only Actions failure inspection. No PDF media was downloaded or archived by this pass.

- Live main tree: tree SHA `08b81fa71e789cb7b8d0d6ddf79ba9cccd8602a1`; latest visible main commit from Actions `a49b3606324727cf0a1f62c013fde47c7cecd2b5`.
- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes in prior tree listing). The authenticated file-content reader returned no text for this oversized file; fresh unique-item count could not be recomputed. Last successfully parsed snapshot remains 1,038 unique IDs, 0 duplicates; this is not a fresh count.
- Manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`. Reader likewise returned no text. Last parsed snapshot remains 2,716 records, 2,714 unique, 2 duplicates, 2,715 downloaded-status, 1 pending; declared byte sum 1,820,669,294. These are stale manifest declarations, not verified binary/LFS totals.
- New verified PDF binaries: **0**. Actual LFS payload bytes added: **0**. Manifest records added: **0**. Successful media validation: **0**. No file is claimed archived in this pass.
- Newly identified tax-law release candidates since the 25-Nov checkpoint: 3 candidates; 2 are visible in the official eGazette recent extraordinary list and 1 was found through a secondary Gazette index and remains primary-source pending.

## Newly discovered candidates (not yet ingested)

1. **Gazette ID CG-DL-E-25112026-278173** — Ministry of Finance / CBIC, Notification No. 08/2026-Central Tax, G.S.R. 1006(E), dated 25-Nov-2026. Gazette listing verified on the official eGazette homepage. Secondary text describes the Central Goods and Services Tax (Second Amendment) Rules, 2026, amending CGST Rule 20 and commencement on **1-Dec-2026**. Keep pending for primary PDF retrieval, binary validation and identity check.
2. **Gazette ID CG-DL-E-25112026-278172** — Ministry of Finance / CBIC corrigendum, G.S.R. 1005(E), dated 25-Nov-2026, correcting the English version of Notification 05/2026-Central Tax (G.S.R. 919(E), 26-Oct-2026). Official Gazette listing verified; secondary text gives the correction to Rule 10A and additional clauses (f)/(g). Pending official PDF retrieval and identity verification.
3. **Gazette ID CG-DL-E-25112026-278168** — reported as Notification No. 153/2026, S.O. 6385(E), Income-tax (Removal of Difficulties) Order, 2026, dated 25-Nov-2026; secondary text describes AY 2026-27 transfer-pricing tolerance range (1% wholesale trading / 3% other cases). Exact official eGazette listing and PDF were not independently retrievable in this pass. Treat as a discovery lead only; do not classify/archive until official primary source is confirmed.

Secondary text references used only for triage: Gazette Tracker entries for 278173, 278172 and 278168. They are not archive sources and do not substitute for official PDF verification.

## Official source checks

- eGazette official homepage responded in search indexing and lists the two 25-Nov Gazette IDs 278173 and 278172. Its direct page/PDF reader was not usable in this pass; exact final binary URLs, PDF signatures, page-one identity, byte counts and hashes remain unknown.
- CBIC Tax Information Portal is reachable/indexed, but its latest visible notification remains 10/2026-Central Tax (Rate), dated 28-Oct-2026. No alternate CBIC-hosted PDF for the two new Gazette instruments was found.
- Income Tax Department official notifications catalogue is reachable/indexed, but no official alternate page/PDF for the 25-Nov S.O. 6385(E) was found.
- No runner-side host probe was performed; this report makes no claim that eGazette, CBIC or CBDT hosts worked from GitHub Actions. The known eGazette TLS certificate failure remains unresolved; verified TLS must stay enabled.

## Actions status

Latest scheduled workflow run inspected: [#1017, run ID 45648366045](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45648366045), attempt 2, completed 25-Nov-2026 22:13 UTC with failure. Its job had `runner_id=0`, zero steps and no runner assignment; it did not execute collector code. Latest manual run [#1018](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45676654765) also failed before runner assignment (runner_id=0, zero steps). Thus no run-side PDF attempt, host probe, LFS transfer or queue update can be attributed to either run.

## Historical workstream

No historical catalogue family was reconciled and no historical PDF/LFS bytes were added. Highest-value gaps remain the original Income-tax Act, 1961 and Rules, 1962 / S.O. 969(E) plus amendment chain; Finance Acts/Bills/memoranda by year (especially 2009–2014); Income-tax Act, 2025 / Rules, 2026 transition; post-2017 GST legislation and amendments; treaties/protocols; substantive signed tax judgments; annual forms/schemas/validation rules; and archive-wide duplicate/unindexed/LFS integrity reconciliation.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 were not requeued. Their prior pointer details remain in the existing repository evidence; the underlying LFS objects were not independently fetched in this pass.

Coverage remains incomplete. Continue new-release discovery first, with historical backfill as the secondary workstream.


## Post-report Actions retry

After this report was committed, the failed scheduled run #1017 was retried once through the authenticated GitHub Actions API. Attempt 3 failed immediately at 2026-11-25T23:05:53Z with job `139571048222`, `runner_id=0`, zero steps. Authorized job-log retrieval returned HTTP 404 `BlobNotFound` (2026-11-25T23:05:57Z). No collector code executed. The current report commit itself is `eb20f3f312c9a5ba89fd9775ab22d9ecbc78bcee`; this follow-up revision records the retry outcome.
