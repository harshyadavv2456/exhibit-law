# Hourly live-first tax-law discovery — 26 November 2026, 00:41 IST

## Run delta

- New official eGazette listing candidates discovered and staged: **2**.
  - Gazette ID **CG-DL-E-25112026-278172**: Ministry of Finance/CBIC corrigenda to Notification 05/2026-Central Tax (CGST Amendment Rules, 2026), listed as published **25-Nov-2026**. Secondary text identifies G.S.R. 1005(E); exact instrument text remains to be matched to the official PDF.
  - Gazette ID **CG-DL-E-25112026-278173**: CBIC Notification **08/2026-Central Tax**, listed as published **25-Nov-2026**. Secondary text identifies G.S.R. 1006(E), Central GST (Second Amendment) Rules, 2026, with stated commencement **1-Dec-2026**. Official binary/first page still pending.
- Candidate shard: [2026-11-25-1911Z-live-first-gazette-candidates.json](../download-queue-addenda/2026-11-25-1911Z-live-first-gazette-candidates.json). These records are **metadata only**, not proof that the IDs are absent from the authoritative queue.
- Additional high-priority lead: Gazette ID **CG-DL-E-25112026-278168**, reported as the Income-tax (Removal of Difficulties) Order, 2026, tolerance range for AY 2026-27 (reported S.O. 6385(E), Notification 153/2026). This was found in a secondary Gazette index, but an exact official eGazette listing/PDF was not independently resolved; it is explicitly left as a lead, not a verified official candidate.
- Newly verified PDF binaries: **0**. New manifest records: **0**. Actual LFS payload bytes added: **0**. No media is claimed.

## Live repository state

- Main at run start: `a49b3606324727cf0a1f62c013fde47c7cecd2b5`.
- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`.
- Manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`.
- Latest reconciled queue count: **1,038 unique / 0 duplicates**. The 3,988,111-byte queue JSON could not be read through the connected GitHub file interface, so current full count/ID membership cannot be independently re-parsed in this run.
- Latest reconciled manifest count: **2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending**. Declared downloaded bytes: **1,819,847,426 total / 1,819,348,738 unique by ID**. These are stale manifest declarations, not fresh LFS payload verification.
- No authoritative queue or manifest write was attempted because full current queue reconciliation was unavailable. The candidate shard was written separately and clearly marked for idempotent merge.

## Source and workflow observations

- Government eGazette recent-extraordinary listings were searchable and returned the two 25-Nov Gazette entries: [official eGazette](https://egazette.gov.in/). Search-indexed official listing confirmed the publication date and Gazette IDs; this does **not** confirm the actual PDF binary, final download URL, first-page identity, byte count or hash.
- Exact Gazette PDF retrieval and runner-side TLS/host checks were not performed in this run. No claim is made that any host worked from GitHub Actions.
- Last accessible Actions evidence remains [run #1016, attempt 4](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45546210699), which failed before runner assignment. The latest scheduled run could not be listed with the available GitHub connector; its status is **unknown**, not assumed failed or successful. No manual dispatch/retry was available through the connected tool set.

## Historical workstream

No historical catalogue family was reconciled and no historical media was ingested. Highest-value gaps remain the as-enacted Income-tax Act, 1961 and Rules, 1962/S.O. 969(E) amendment chain; year-wise Finance Acts/Bills/memoranda; 2025 Act/2026 Rules transition; post-2017 GST legislation and amendments; treaties/protocols; substantive signed tax judgments; annual forms/schemas/validation rules; and archive-wide LFS integrity/duplicate reconciliation.

## Commit

Candidate shard committed via the authenticated GitHub Contents API: [3a13ba5976be3a55de451e5e7b6cbc3de0d5d463](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/3a13ba5976be3a55de451e5e7b6cbc3de0d5d463).

Coverage remains incomplete. Current-release monitoring remains the first workstream; the historical catalogue sweep remains secondary and ongoing.
