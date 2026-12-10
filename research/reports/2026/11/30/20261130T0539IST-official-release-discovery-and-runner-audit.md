# Hourly live-first tax-law collector report — 30 November 2026, 05:39 IST / 00:09 UTC

## Run outcome

- Newly discovered official CBDT instrument candidates: **11** (Notification 140/2026; 142–150/2026; and 153/2026).
- Of these, **10 official Income Tax Department PDF pages had identity text parsed**; Notification 146 and 150 were also visually checked from the official PDF page render. Notification 142's official direct endpoint returned HTTP 403 in the reader; its exact primary text remains pending.
- New raw PDF binaries downloaded and validated locally: **0**.
- Actual new Git LFS payload bytes: **0**.
- New manifest records confirmed: **0**.
- Historical catalogue families reconciled: **0**.

These are newly discovered in this run, not all published since the prior hourly check. The issue dates are 4-Nov, 16-Nov, 19-Nov, 20-Nov and 25-Nov. No official instrument with a publication date of 30-Nov was confirmed.

## Live main/tree and canonical data

- Main at run start: `a7c7fa1a2ba849362a21feb23fbe9c73a8fb8feb`.
- Recursive tree at run start: 4,600 entries, not truncated; commit tree SHA `9b389290eb3f6f7b84fd9584c6075802e56b86bf`.
- Queue blob SHA `b9a1c4519618373d9d3a99e660603f16ebf1cdde`, **3,988,111 bytes**.
- Manifest blob SHA `5a430f0357cffd7fc773a3e4df1f08ffd103b866`, **5,310,878 bytes**.
- The authorized connector returned empty content for both large JSON files. Current queue/manifest counts and declared bytes therefore remain unavailable for fresh parsing. Last reconciled snapshots were queue 1,038 records and manifest 2,716 records / 2,714 unique IDs / 2 duplicates / 1,820,669,294 declared bytes; these are not current verified counts or LFS payload totals.

## New official source discoveries

1. **Notification 140/2026, S.O. 6011(E), 4-Nov** — corrigendum correcting the Andhra Pradesh Electricity Regulatory Commission section 10(46) assessment-year span to AY 2020-21 through AY 2024-25. Official page text verified.
2. **Notification 142/2026, S.O. 6239(E), 16-Nov** — official direct PDF endpoint identified, but returned 403. Primary identity/full text not verified; it remains an unclassified notification candidate.
3. **Notification 143/2026, S.O. 6240(E), 16-Nov** — Joint Plant Committee specified-income exemption under Schedule III, Table 36 / section 11, Tax Year 2026-27 only. Official text verified.
4. **Notification 144/2026, S.O. 6241(E), 16-Nov** — Tata Memorial Centre scientific-research approval under section 45(4)(b), for Tax Years 2026-27 through 2030-31, subject to SIRO/reporting conditions. Official text verified.
5. **Notification 145/2026, S.O. 6291(E), 19-Nov** — Kerala Abkari Workers Welfare Fund Board, retrospective section 10(46) exemption for AY 2020-21 through AY 2024-25. Official text verified.
6. **Notification 146/2026, S.O. 6292(E), 19-Nov** — Kerala Abkari Workers Welfare Fund Board, continuation under section 536 for AY 2025-26 and 2026-27. Official first page and date visually verified.
7. **Notification 147/2026, S.O. 6294(E), 19-Nov** — specified-income exemption for Kerala Abkari Workers Welfare Fund Board under Schedule III / section 11, Tax Year 2026-27. Official text verified.
8. **Notification 148/2026, S.O. 6290(E), 19-Nov** — Sakhalin-1 Unincorporated Joint Venture notification under section 47(xx) read with section 536; deemed effective 1-Apr-2023. Official text verified.
9. **Notification 149/2026, S.O. 6323(E), 20-Nov** — Telangana Building and Other Construction Workers Welfare Board, section 10(46) continuation for AY 2024-25 through AY 2026-27. Official text verified.
10. **Notification 150/2026, S.O. 6324(E), 20-Nov** — Telangana Board specified-income exemption under Schedule III / section 11, Tax Years 2026-27 and 2027-28. Official page and date visually verified.
11. **Notification 153/2026, S.O. 6385(E), 25-Nov** — Income-tax (Removal of Difficulties) Order for AY 2026-27: 1% tolerance range for wholesale trading and 3% for other cases, subject to the defined wholesale-trading conditions. Official text verified.

Official direct PDF/page URLs are recorded in the metadata shard below. All are still **not archived**: no local binary signature, local first-page parse, byte count, SHA-256 or LFS OID was created.

## Metadata shard and idempotency

- Metadata-only shard created and re-fetched: [CBDT Notifications 140, 142–150 and 153 source discovery](../../../../download-queue-addenda/2026-11-30T0539IST-cbdt-notifications-140-142-150-and-153-primary-source-discovery.json).
- Shard blob SHA: `7bba123a8f1131229549506743d807b9803b2a4a`.
- Candidate count: **11**.
- Canonical queue updated: **No**. Queue membership is unknown because the full current queue body could not be parsed. Merge must be idempotent by document_id after a full live queue read; do not assume these records are absent.
- Already-staged records were not duplicated: Notifications 151/152, 154/155, CGST Second Amendment Rules Notification 08/2026-Central Tax (G.S.R. 1006(E), Gazette 278173), and the existing Customs 97/98 and Circular 48–50 candidates.

## Actions runner

- Latest inspected workflow: [run #1034](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46300553681).
- Attempt 5 was accepted as a retry, then failed in 2 seconds.
- Job ID 141548795284; `steps=[]`, runner_id 0, runner_name empty. No runner execution or collector download attempts are evidenced.
- The workflow retains its hourly cron at minute 21 UTC. This run was at 00:09 UTC, before the next configured scheduled trigger.
- The prior eGazette TLS issue remains unresolved from GitHub Actions; no new runner-side host probe was possible. Strict TLS remains enabled.

## Source status and historical gaps

- Official Income Tax Department PDF pages on `incometaxindia.gov.in` were text-accessible for 140, 143–150 and 153; 142 returned 403. This is web-reader accessibility, not runner success.
- CBIC Tax Information Portal remains the official alternate for GST/Customs. The 25-Nov CGST Rules Notification 08/2026-Central Tax is already staged in the 28-Nov shard and was not duplicated.
- Highest-value historical gaps remain the original Income-tax Act 1961 and Rules 1962 plus amendment/commencement chain; Finance Acts/Bills by year; Income-tax Act 2025 / Rules 2026 versions and forms/schema/validation; post-2017 GST/CBIC instruments and corrigenda; treaties/protocols; signed substantive tax judgments; and manifest-to-LFS object reconciliation.
- No subject/year catalogue is marked complete.

## Final main state

- Metadata shard commit: `108890f7bfbe37116b070ce70a91f441aef47d76`.
- Main SHA verified after shard commit: `108890f7bfbe37116b070ce70a91f441aef47d76`.
- Commit tree SHA: `0e4d5e94371470c057657bc335e65375668ac580`.
- Recursive tree: **4,601 entries**, not truncated; 2,726 PDF paths, 2,459 pointer-sized PDF paths, 2,439 paths under documents/official.
- The pointer counts/sizes do not establish actual LFS payload availability. No LFS payload bytes were added in this run.
