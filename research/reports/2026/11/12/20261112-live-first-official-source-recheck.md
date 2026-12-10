# Live-first official-source recheck — 12 November 2026

## Executive result

**No new tax-law publication or substantive tax judgment/order body dated after the previous successful check at 09:02 UTC was verified in this pass.** The official catalogue review did, however, resolve the TDI discrepancy more precisely: SETU now displays the corresponding TDI extension row with a **13 November 2026** publication date, which is future-dated relative to this 12 November check. It must remain pending and must not be treated as already published.

- New queue IDs: **0** (the DGTR entries discussed below were already represented in prior live research reports; do not duplicate them).
- New verified PDFs: **0**.
- Actual LFS payload bytes added: **0**.
- Queue: **905 records / 905 unique IDs / 0 duplicates**; 355 direct-PDF URLs; 58 candidate/alternate URL records (53 candidate-only); 497 without either URL type. The full 4 MB queue body is above the GitHub connector's content-return limit; these counters are carried forward from the 09:15 UTC manifest refresh and the 09:02 UTC reconciled checkpoint, not recomputed from every queue object in this pass.
- Manifest: **2,708 records** (2,707 downloaded-status, 1 pending identity); **1,816,515,074 declared bytes** overall and **1,811,249,274** across PDF paths. The 09:15 UTC commit changed only timestamps and retained the 905 queue count / zero attempts; no full manifest recount was possible through the connector.
- LFS crosswalk last reconciled: 2,718 PDF paths; 2,451 pointer-text files; 2,430 manifest-tracked pointers declaring 1,553,106,091 payload bytes; 267 ordinary-Git PDFs (258,143,183 bytes); 21 unmanifested pointer paths. No new LFS payload verification or full rehash was performed.

## Current-release discovery

### DGTR / SETU

Official Notifications catalogue: https://setu.dgtr.gov.in/Notifications

- **AD/OI/063/2026 — Isopropyl Alcohol**: published date 12-Nov-2026; “Letter regarding clarification of PUC/PCN and extension of time for QR filing”. This remains the previously identified metadata-only item. The case-detail page still does not expose a linked document newer than 06-Nov; no exact PDF URL, binary, or first-page identity was verified.
- **AD/OI/079/2026 — Aluminium Extrusion Profiles**: published 11-Nov-2026. The 09-Nov research report already confirmed the exact case and that it was in the live queue.
- **AD/OI/067/2026 — Copolymer Polyol**: published 10-Nov-2026; already recorded as queued in the 11-Nov hourly report.
- **CVD/SSR/001/2026 — Copper Tubes and Pipes**: PUC/PCN methodology notice dated 10-Nov-2026; already recorded as queued in the 11-Nov hourly report.
- **AD/OI/054/2026 — Clavulanic Acid**: second PUC/PCN comment-timeline extension dated 09-Nov-2026; already recorded in prior research and queue evidence.
- **AD/SSR/011/2026 — Toluene Diisocyanate (TDI)**: the current SETU table displays “Letter regarding clarification of PUC/PCN and extension of time for QR filing” with **13-Nov-2026** as its publication date. This matches the subject of the previously questioned TDI candidate, but the date is future-dated relative to this check. Keep it pending; do not claim publication, do not create a duplicate, and do not archive media. The DGTR case-detail page still lists 30-Sep-2026 as its latest linked file (the 2nd-SSR initiation notification). The homepage “new” badge is not proof of a newly linked PDF.

The four 11-Nov procedural notices for Ceramic Tablewares, DCC, Persulphates and Sodium Cyanide remain already represented and permission-gated. DGTR/SETU material is not enacted tax legislation; procedural trade-remedy notices should retain their own classification. The existing prior-permission condition for reproduction remains in force; no permission was inferred.

### Other official sources

- **Income Tax Department/e-Filing**: latest dated “Latest Updates” item remains 06-Nov-2026, Notification 141/2026 (effective 01-Apr-2026) concerning the specified IFSC aircraft-leasing dividend withholding exemption/Form 1(N). No newer dated statutory item was visible. Existing Notification 141/2026 is not requeued.
- **CBIC Tax Information Portal**: latest visible notification result remains 28-Oct-2026, Notification 10/2026-Central Tax (Rate), a special procedure under section 148 for the Toll-Operate-Transfer payment mechanism. No later dated item was surfaced.
- **GST Council**: the homepage continues to feature the 57th Meeting recommendations and related FAQs (meeting 08-Oct-2026). Recommendations remain nonbinding unless and until implemented through the competent legal instrument. No newer tax-law publication was surfaced.
- **Supreme Court of India**: the visible latest judgment entry remains dated 06-Nov-2026; no new tax-relevant judgment/order body was identified in this check.
- **ITAT**: 11-Nov-2026 pronouncement-list and cause-list entries are visible. They are administrative listing material, not substantive decision bodies; no new signed tax order was verified.
- **India Code / MEA treaties**: India Code's public statistics page reports a last update of 18-Aug-2026; the MEA treaty listing surfaces stale catalogue metadata (last-updated date 2018). These checks do not establish complete amendment or treaty coverage.

Official source links:
- https://dgtr.gov.in/en
- https://setu.dgtr.gov.in/Notifications
- https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-toluene-diisocyanate-tdi
- https://www.incometax.gov.in/iec/foportal/
- https://taxinformation.cbic.gov.in/
- https://www.gstcouncil.gov.in/
- https://www.sci.gov.in/
- https://itat.gov.in/page/whatsnew
- https://indiacode.gov.in/statistics
- https://www.mea.gov.in/treatylist.htm

Web-side official pages responded for DGTR, SETU, Income Tax, GST Council, Supreme Court and ITAT. CBIC Tax Information Portal timed out in the direct open/search retrieval path after its search-index result was available. These are web research observations only and **do not establish GitHub Actions runner reachability**.

## Actions and pipeline

[Workflow run #934](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43150991795), attempt 3, failed. The job record shows one job, **zero steps**, runner_id 0, and no runner name; it failed within approximately two seconds. The failed-job rerun was invoked once through the authenticated GitHub API, but attempt 3 failed in the same pre-step state. No collector script ran, no source probe ran on the Actions runner, no artifact was produced, and no new PDF or LFS payload can be credited to this run. Logs are unavailable for this attempt; the precise infrastructure cause is not exposed by the returned job record, so do not guess.

The authoritative workflow still declares 21 * * * * UTC and performs current discovery before ingestion. Keep the schedule enabled. Do not disable TLS verification or repeatedly retry the same host within its active cooldown.

## Historical work and blockers

No historical backfill item was processed because the Actions job never reached a runner. Highest-value unresolved work remains:
1. Original/as-enacted Income-tax Act 1961 and 2025 texts plus commencement/amendment histories.
2. Finance Acts, Bills and memoranda by year, especially 2009–2014 and Finance Act 2010.
3. Income-tax Rules 1962 and 2026 with amendment notifications and corrigenda.
4. Post-2017 CGST/IGST/UTGST/Compensation Acts and CBIC rules, notifications, circulars and orders.
5. DTAA/TIEA treaties and protocols; MEA catalogue metadata is stale and does not establish coverage.
6. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions, with cause lists kept separate.
7. Annual forms, instructions, schemas and validation rules.
8. Reconciliation of 21 unmanifested LFS pointers and the 278-document search-index gap.

No subject/year family is complete. The full queue and manifest remain too large for direct connector retrieval; exact per-item status, byte-level LFS verification, and runner-side host probes remain unavailable in this pass.

## Live repository identifiers at check

- Main commit: 9c307d99c59c2c504b917f9337fd45e17dcf8331
- Queue blob: 1c044c767b44a86873db6a41e03f727aea3c1c5d
- Manifest blob: 8cb3c85a2a6349ebc521ef906edb5807cb61b1c6
- LATEST blob before this report: 2ad334c81165f55b9fc4ad616110cc34af247b0a
- Backfill-plan blob before this report: 1b8393df198eab92ace38c48611b758e7f985cc1
- Workflow blob: 0739c35bcdef02cc511fc8e47218dba91e8b0df8
