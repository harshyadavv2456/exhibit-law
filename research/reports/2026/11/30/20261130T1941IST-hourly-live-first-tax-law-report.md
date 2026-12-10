# Hourly live-first tax-law report — 30 November 2026, 19:41 IST

## New official material discovery

- **0 newly published tax instruments dated 30-Nov-2026 were confirmed** in this pass.
- **1 new official Supreme Court GST order listing candidate** was surfaced after the previous 18:33 IST checkpoint: *M/S Happy Telecom v. Commissioner of Delhi GST*, SLP(C) 40786/2026, Diary 71982/2026, listed on the Supreme Court's [Latest Orders](https://www.sci.gov.in/latest-orders/) page with upload time 30-Nov-2026 16:52:12 IST. This is listing metadata only. The signed order body, date, disposition, PDF locator and first-page identity remain unverified; it is not classified as a substantive judgment or archived.
- The current eGazette search results for 30-Nov showed recent IDs 278271, 278278–278280, 278287–278290 and 278297–278300. The displayed subjects were sugar stockholding, road/rail transport, power and petroleum; no tax instrument was identified in those displayed entries. This was a partial recent-index scan, not a complete Gazette catalogue sweep.
- The [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) search result still exposed updates through 28-Oct-2026. The Income Tax Department news listing surfaced through 06-Nov-2026; official notification PDFs for later November dates are separately discoverable, but no tax publication dated 30-Nov was confirmed.

## Ingestion and live repository state

- New verified PDF binaries: **0**
- Actual LFS payload bytes added this run: **0**
- New manifest records: **0**
- No media ingestion ran in this automation turn. No PDF was marked archived.
- Canonical queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes); manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes). Their full JSON bodies again returned empty through the authorized connector, so current membership and full metrics could not be freshly parsed.
- Last reconciled snapshot only: queue **1,038**; manifest **2,716 records / 2,714 unique**; manifest-declared bytes **1,820,669,294**. These are carried-forward claims, not a fresh manifest parse, actual LFS payload total or current hash audit. Remaining queue size is therefore **not freshly confirmed**.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 were not requeued.

## Actions and sources

- Latest scheduled collector run [#1036](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46412438396) failed. Attempt 1 had zero steps; an authorized rerun was accepted, but attempt 2 also failed before any step (job completed in about 4 seconds with an empty step list). Logs did not expose a runner-side cause; runner allocation/source checks and download attempts are unknown. Do not interpret this as an eGazette request test.
- eGazette runner TLS issue remains unresolved from prior runs; strict TLS was preserved. The current run did not reach a runner, so no source host can be newly declared runner-accessible.
- A metadata-only candidate shard was committed: `research/download-queue-addenda/2026-11-30/20261130T1941IST-sci-gst-order-live-first-discovery.json`. Commit: `f6a4322842930867420ba65247eae1000629539c`. This shard is not the canonical queue; ingestion pipeline consumption is not established.

## Historical backfill

Historical subject/year catalogue families reconciled: **0**. No historical PDF batch ran. Highest-value gaps remain the original/as-enacted Income-tax Act 1961 and amendment/commencement chain; original Income-tax Rules 1962 (S.O. 969(E)) and amendment/corrigendum chain; Income-tax Act 2025 / Rules 2026 transition; annual Finance Acts/Bills/memoranda; post-2017 GST Acts and CBIC Rules/instruments; treaty versions and effective dates; annual forms/schemas/validation material; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and archive-wide LFS pointer/payload reconciliation.

Coverage remains incomplete. Do not mark any subject/year family complete until catalogue reconciliation and specific blocker mapping are evidenced.
