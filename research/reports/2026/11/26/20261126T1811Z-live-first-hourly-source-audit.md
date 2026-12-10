# NeuroTrom — live-first hourly source audit

**Checked:** 26 November 2026, 23:41 IST (18:11 UTC)  
**Focus:** latest official releases first; historical catalogue work remains secondary.

## Discovery delta

Since the last recorded source checkpoint (26-Nov-2026, 11:41 IST), **no additional in-scope tax-law publication was verified**.

- The official eGazette recent-extraordinary index now shows 26-Nov entries **CG-DL-E-26112026-278175** (Ministry of Home Affairs, delegation-of-powers notification) and **CG-DL-E-26112026-278176** (Ministry of Law and Justice, election results). Neither is tax-law material based on the official listing title/issuer. The latest Ministry of Finance tax entries remain dated **25-Nov-2026**.
- Previously discovered, still-high-priority official Gazette listings:
  - **278173**, Ministry of Finance: “Notification no 08 by 2026 dated 25 November …”; expected direct PDF: https://egazette.gov.in/WriteReadData/2026/278173.pdf
  - **278172**, Ministry of Finance: “Corrigenda to notification 5 2026 dated 26 October …”; expected direct PDF: https://egazette.gov.in/WriteReadData/2026/278172.pdf
  These are already represented in the repository's 25-Nov discovery reports/shard; no duplicate queue ID was created. The official listing is confirmed, but direct PDF retrieval/first-page identity validation remains blocked in this environment. Secondary descriptions (Notification 08/2026-Central Tax, G.S.R. 1006(E), commencement 1-Dec-2026; and G.S.R. 1005(E) corrigendum) remain provisional until official binary validation.
- **278168 / reported Notification 153/2026** remains a secondary-only lead. Its official Gazette identity was not matched; it was not classified as verified law or requeued.
- Income Tax Department e-Filing latest dated statutory cards remain **Notification 141/2026** (4-Nov, posted 6-Nov) and **139/2026** (30-Oct, posted 3-Nov). No newer dated statutory card surfaced.
- No newly verified substantive signed tax judgment/order body was found in this pass. Supreme Court/ITAT surfaced index/list material only.

## Live repository and workflow

Fresh authenticated main-branch/tree reads:

- Main SHA: `604b4a4971fb2cd35b928eef99baaecc04581b1a`
- Tree SHA: `02e39f3bc22207c594e6335d4ba95660e2337dea`
- Queue blob: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes)
- Manifest blob: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes)
- Source registry blob: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`
- Workflow blob: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

The authenticated file-content action returned empty bodies for the oversized queue and manifest; their current counts and declarations could not be freshly parsed. The last parsed checkpoint remains **1,038 unique queue IDs** and **2,716 manifest records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending**, with **1,819,847,426 declared bytes** (1,819,348,738 by unique document ID). Those are stale manifest claims, not current verified LFS payload totals. No queue or manifest mutation was attempted.

## Actions and media

Latest live Actions API record: [run #1020](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45793910458), attempt **8**, completed failure at 2026-11-26T17:09:50Z. Job `download-and-commit` has `runner_id=0` and `steps=[]`; it failed before runner assignment. No collector execution, document-level download attempts, PDF identity checks, LFS upload, or post-run manifest mutation occurred. The exact platform startup cause is not exposed by the returned metadata.

- Newly verified PDF binaries: **0**
- Actual LFS payload bytes added: **0**
- New queue IDs / manifest records confirmed: **0 / 0**
- Document-download failures in this run: **0** (the collector did not execute; workflow startup failed)
- Latest main commit remains `604b4a4971fb2cd35b928eef99baaecc04581b1a`; latest workflow head was `7971e6aa2dece8418a845157b8fd869734518112`.

The workflow YAML still contains the hourly schedule and strict TLS. eGazette listing pages are reachable through the research reader; direct PDF retrieval failed there. This is not a runner-side TLS probe. The documented GitHub Actions eGazette certificate issue remains unresolved; no TLS bypass was attempted.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 were not requeued.

## Historical backfill

Historical catalogue families reconciled this pass: **0**. Priority gaps remain original Income-tax Act 1961 and Income-tax Rules 1962 / S.O. 969(E) with amendment chain; Finance Acts/Bills/memoranda by year (especially 2009–2014); Income-tax Act 2025 / Rules 2026 transition; post-2017 GST Acts/amendments and CBIC instruments; treaties/protocols; annual forms/schemas/validation rules; and substantive searchable signed SC/HC/ITAT/CESTAT/GSTAT decisions.

Coverage remains incomplete. No media is claimed archived from this run.
