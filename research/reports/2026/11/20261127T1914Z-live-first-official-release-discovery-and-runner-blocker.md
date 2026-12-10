# Hourly live-first tax-law collector report — 28 November 2026, 00:44 IST / 2026-11-27 19:14 UTC

## Live state at start

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Live `main` before this run's staged candidate commits: `8c5b9d66069ae905ac5277aa29d8676f84da3670`.
- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes; last reconciled 1,038 records / 1,038 unique / 0 duplicate IDs).
- Manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (last reconciled 2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending).
- The latest pre-run report in the live repository (27-Nov 17:04Z) records the manifest-declared byte sum as **1,820,669,294 bytes**; the older byte figures in LATEST were stale and are corrected below. The current connector cannot parse the full 5.31 MB manifest, so this is a carried-forward manifest claim, not a fresh calculation or LFS payload audit.

## New official listing discovery and candidate staging

Four Ministry of Finance / eGazette tax-related entries dated 27-Nov-2026 were surfaced and staged:
1. Gazette 278237 — Income-tax (Ninth Amendment) Rules, 2026.
2. Gazette 278238 — appointment of Common Adjudication Authority for specified Customs Act show-cause notices.
3. Gazette 278212 — notification for ONGC Energy Centre Trust under the Income-tax Act, 2025.
4. Gazette 278190 — Customs tariff-value notification (secondary index reports 97/2026-Customs (N.T.) / S.O. 6393(E); those number fields are not yet confirmed from the official first page).

Official eGazette recent listings: [27-Nov listing with 278237/278238](https://egazette.gov.in/); [27-Nov listing with 278212](https://egazette.gov.in/); [27-Nov listing with 278190](https://egazette.gov.in/). Candidate binary URLs are recorded in the shard, but no PDF binary was fetched, signature-checked, parsed, or identity-matched.

Five additional catch-up candidates were staged: Customs Circular 49/2026 and 50/2026 dated 25-Nov; CBDT FAST-DS supplementary FAQs Q51–Q93 dated 20-Nov; Customs Notification 37/2026 and Circular 48/2026 dated 20-Nov. Gazette 278168 (Income-tax Removal of Difficulties Order) was already recorded as a secondary lead in the 25-Nov shard and was not duplicated here. The official ITD page confirms the supplementary FAST-DS FAQ document; it is guidance, not an amendment to the Rules. [Official ITD document](https://www.incometaxindia.gov.in/documents/d/guest/supplementary-faqs-fast-ds-pdf). The CBIC Circular 48 official document-view endpoint resolved to [1003360/ENG/Circulars](https://taxinformation.cbic.gov.in/view-pdf/1003360/ENG/Circulars) but timed out. Circulars 49/50 and Notification 37 remain metadata/official-source candidates pending direct official binary retrieval.

The candidate shard is at [research/download-queue-addenda/2026-11-27-1911Z-live-first-official-release-candidates.json](https://github.com/harshyadavv2456/NeuroTrom-legal/blob/main/research/download-queue-addenda/2026-11-27-1911Z-live-first-official-release-candidates.json). It is explicitly marked `merge_on_main:false`: **staged, not merged into the authoritative queue**. The large queue cannot be safely replaced because the authorized file connector returns no content for the 3.99 MB JSON. Existing addenda are not automatically merged by the current ingestion workflow. This is a systemic queue-ingestion gap; no claim of queue persistence is made.

## Media and pipeline

- New verified PDFs: **0**
- New manifest records: **0**
- Actual LFS payload bytes added: **0**
- Collector download attempts: **0** (the Actions job never reached a runner)
- Actions runner-start failures: **2 failed attempts** for run [#1025](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46050567595), attempt 1 and attempt 2. Both completed in ~3 seconds with `runner_id=0`, `steps=[]`; job-log download returned Azure `BlobNotFound`. A rerun of failed jobs was accepted by GitHub but failed before runner assignment again.
- No TLS verification was disabled; no PDF/LFS writes occurred.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 were not requeued. Their previously verified manifest/pointer records remain the reference; underlying LFS objects were not re-downloaded in this run.

## Historical work and blockers

Historical catalogue families reconciled: **0**. The primary backfill gaps remain the Income-tax Act 1961 / Rules 1962 amendment chain; annual Finance Acts/Bills/memoranda; Income-tax Act 2025 / Rules 2026 transition; post-2017 GST Acts and CBIC rules/notifications/circulars; treaty/protocol versions; annual forms/schemas/validation rules; substantive signed tax judgments; and archive-wide manifest/LFS duplicate reconciliation.

Official listing hosts accessible through search this run: eGazette listing, Income Tax Department document page, CBIC portal listing references. Runner-side host/TLS checks: **not available** because no runner was assigned. Exact binary final URLs, byte counts, SHA-256 and LFS pointer sizes remain unverified for all staged items.

No historical completeness claim.
