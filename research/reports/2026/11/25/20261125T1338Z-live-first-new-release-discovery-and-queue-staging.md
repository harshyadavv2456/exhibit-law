# NeuroTrom — live-first tax-law discovery and candidate staging

**Checked:** 25 November 2026, 19:08 IST / 2026-11-25T13:38:58Z  
**Window:** 17:41 IST checkpoint to 19:08 IST  
**Priority:** current official releases first; historical backfill second

## Newly discovered official release candidates

The fresh official eGazette Recent Extraordinary listing displayed Ministry of Finance items published 24-Nov-2026. The current Income Tax notification feed also surfaced notifications 151/2026 and 152/2026. No 25-Nov dated statutory publication was verified in the checked listings; latest visible eGazette publication date was 24-Nov.

1. **CBDT Notification 151/2026, S.O. 6350(E)** — Regional Air Connectivity Fund Trust, section 10(46) of the 1961 Act preserved under section 536 of the 2025 Act. Issue date reported as 23-Nov; Gazette publication 24-Nov, Gazette ID CG-DL-E-24112026-278150. Official eGazette listing confirms the Ministry of Finance section 536 notification and Gazette ID; the official Income Tax Department PDF URL was surfaced but direct retrieval was unavailable. The full operative text is reproduced by secondary sources, so legal identity remains pending official binary/first-page validation.
2. **CBDT Notification 152/2026, S.O. 6349(E)** — same Trust under section 11/Schedule III of the Income-tax Act, 2025, applicable Tax Years 2026-27 to 2029-30 per reproduced text. Issue date reported 23-Nov and portal-posted 24-Nov. Exact Income Tax Department PDF URL surfaced: https://www.incometaxindia.gov.in/documents/d/guest/notification-no-152-2026-pdf . Official direct page could not be opened by the browser reader and no Gazette ID was independently confirmed. Keep metadata-only.
3. **CBIC Notification 96/2026-Customs (N.T.), S.O. 6366(E)** — tariff-value amendment, issued 23-Nov, published in the official eGazette listing 24-Nov as Gazette ID CG-DL-E-24112026-278152; effective 24-Nov. The eGazette listing confirms the Ministry of Finance tariff-value item; full notification number/S.O./effective date were cross-checked against a secondary transcription. Official PDF not retrieved.
4. **Gazette 278149** — Ministry of Finance listing, 24-Nov, “Notification for allowing imports of alkaloid…”. Scope and exact instrument number remain unclassified. Added as a scope-review candidate only; do not infer a customs exemption or tariff classification from the index title.
5. **Delhi High Court, Sterlite Power Transmission Ltd. & Ors. v. Union of India & Ors.**, W.P.(C) 2966/2024 and connected matters, CNR DLHC010095132024, judgment 17-Nov-2026. The official pronouncement notice confirms the case/bench/date. The 119-page merits text was surfaced via nonofficial legal repositories; no direct official judgment binary was retrieved. Candidate is staged pending official PDF and rights/source checks.

The exact candidate records are in the new queue-addendum shard linked below. They are **staged**, not yet merged into authoritative download-queue.json.**

## Existing queued candidate enrichment

- **CBIC Notification 95/2026-Customs (N.T.), S.O. 6328(E)**, dated 20-Nov, Chharchhum motorable bridge under section 7 of the Customs Act, 1962. The official listing/candidate was already present from the previous queue; this run resolved its number/S.O./operative subject from source cross-checks. Do not add a duplicate.
- **CBIC Circular 48/2026-Customs**, dated 20-Nov, DIA implementation. Existing queue candidate remains pending; official Tax Information Portal URL surfaced as https://taxinformation.cbic.gov.in/view-pdf/1003360/ENG/Circulars but timed out during retrieval.
- Notifications 149/150/145–148/2026 are not added again. They were issued 19–20-Nov and may already be represented in the 23-Nov queue snapshot; full queue JSON could not be read to confirm exact IDs.

## Queue and manifest integrity

Live main at start: c9a5ac013ce85f1f07d7ef158ab85eb73cf29e30  
Live queue blob: b9a1c4519618373d9d3a99e660603f16ebf1cdde  
Live manifest blob: 5a430f0357cffd7fc773a3e4df1f08ffd103b866

Those queue/manifest blob SHAs are unchanged from the previous live checkpoint, so the prior reconciled counts remain applicable:

- Queue: 1,038 records / 1,038 unique / 0 duplicates.
- Manifest: 2,716 records / 2,714 unique / 2 duplicates; 2,715 downloaded-status / 1 pending.
- Manifest-declared downloaded bytes: 1,819,847,426 across downloaded-status records; 1,819,348,738 across unique IDs. These are declarations, not a fresh payload audit.

The 5 new candidate records are staged in an idempotent shard, not counted in authoritative queue metrics. The large authoritative queue file (3,988,111 bytes) returns empty content through the available GitHub file connector; it cannot safely be replaced via the Contents API without the full current contents. No attempt was made to overwrite it or bypass the normal API.

## Media and LFS

- New verified PDF binaries: **0**
- Actual LFS bytes added: **0**
- New manifest records: **0**
- PDF signatures, first-page identity, final URL, byte count, SHA-256 and LFS payload were not validated for the staged candidates.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded-status; not requeued.

## Actions and source availability

The latest Actions evidence accessible from the previous checkpoint was run #1016, attempt 4, which failed before runner assignment (runner_id=0; no steps). The scheduled run expected at 13:21 UTC / 18:51 IST could not be listed through the available GitHub connector; therefore its status and any newer run URL are **not verified**. No manual rerun or dispatch was performed.

Web research successfully read the official eGazette recent-publication listing and Delhi High Court pronouncement notice. Direct eGazette PDFs and the official Income Tax PDF endpoints failed in the browser reader; CBIC Tax Information Portal circular endpoint timed out. No GitHub runner-side TLS/host probe occurred in this run. Do not describe these web-reader outcomes as runner connectivity.

## Historical backfill

Historical catalogue families reconciled this run: **0**. No historical PDF or LFS bytes added. Highest-value gaps remain the original Income-tax Act, 1961 and Rules, 1962/S.O. 969(E) amendment chain; annual Finance Acts/Bills/memoranda (especially 2009–2014); the 2025 Act/2026 Rules transition; post-2017 GST legislation and amendments; treaty/protocol versions; substantive signed tax judgments; annual forms/schemas/validation rules; and archive-wide LFS/duplicate reconciliation.

No coverage family is marked complete.
