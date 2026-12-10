# Hourly tax-law collector checkpoint — 28 November 2026, 13:36 IST / 08:06 UTC

## Live-first discovery

- **New tax-law instrument or substantive tax judgment verified since the 08:07 IST checkpoint: 0.** No new instrument number or signed tax judgment body was confirmed in the official sources checked.
- Official eGazette's live listing now exposes new 28-Nov weekly Gazette IDs **278240, 278241, 278242** (multi-ministry/multi-subject) and category-5 weekly issue **278239** (Part I, Section 1). These are new issue-level candidates for subject triage; their contents have not been parsed, so they are not classified as tax publications and no PDFs are claimed.
- New 28-Nov extra-ordinary Gazette entries observed include 278245 (IBBI chairperson appointment), 278244/278243 (Railways), 278253/278252 (Railways), 278251 (Power), 278250 (Environment), and 278249/278248 (Coal/Labour). They are not presently tax-law candidates based on the displayed subjects; no binary was retrieved.
- Gazette 278237 (Income-tax Ninth Amendment Rules, 2026) and 278238 (Common Adjudication Authority) remain earlier surfaced candidates, not new this interval. Their official listing is visible, but this run did not retrieve and identity-validate the PDF.
- Supreme Court Latest Orders continues to show PCIT Central 4 v Citron Infra Projects Ltd., SLP(C) 41374/2026, Diary 65241/2026, order dated 26-Nov and uploaded 28-Nov 10:52:14. This was already surfaced in the preceding checkpoint; it is not counted as new. The signed order PDF was not obtained.
- CBIC Tax Information Portal's visible latest dated entry remains 10/2026-Central Tax (Rate), 28-Oct. ITD pages have 28-Nov page review stamps, but these do not establish a new tax-law publication.

## Live repository and Actions

Fetched current main files through the authenticated GitHub connector. Queue and manifest content retrieval returned empty strings for both UTF-8 and base64 despite valid blob SHAs; the queue, manifest, and source registry could not be parsed safely. No full tree or fresh main SHA was returned.

- Queue blob SHA: b9a1c4519618373d9d3a99e660603f16ebf1cdde
- Manifest blob SHA: 5a430f0357cffd7fc773a3e4df1f08ffd103b866
- Latest checkpoint blob SHA: b736c53f64ef4afb15f1e10cae063e5f7f63651d
- Workflow blob SHA: 0739c35bcdef02cc511fc8e47218dba91e8b0df8
- Last parsed carried-forward snapshot: queue 1,038 unique IDs; manifest 2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending; manifest-declared bytes 1,820,669,294. These are **not fresh counts** and the declared bytes are **not a live LFS payload audit**.
- Verified new PDFs / actual LFS payload bytes added / collector download attempts / collector failures: **0 / 0 / 0 / 0**. No runner-side source/TLS test occurred.
- Authenticated rerun of failed run [#1026](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46074221192) was accepted by the API, but subsequent job listing returned no jobs. Its prior log URL returns Azure 404 BlobNotFound; no collector execution or LFS activity is evidenced. Rerun outcome remains unconfirmed.
- Workflow still declares hourly cron 21 * * * * and TLS verification remains enabled.

## Work not safely persisted

I did not update queue/manifest/source registry or mark any candidate archived because the full queue/manifest contents were unavailable. This avoids overwriting large JSON files with incomplete state. No repository write was attempted in this checkpoint; this report records the verified discovery and blockers.

## Highest-value outstanding gaps

1. Parse and triage the newly listed weekly Gazette issues 278239–278242; inspect exact contents and identify any tax instruments.
2. Retrieve and first-page-verify the PDFs for 278237/278238 and the Citron Infra Supreme Court order.
3. Restore reliable authenticated reads of the full queue and manifest, then idempotently add candidates and verify Notification 121/2026 and Notification 3/2026 remain valid without requeueing.
4. Continue year/subject catalogue reconciliation for Income-tax Acts/Rules, Finance Acts and Bills, GST/CBIC instruments, treaties, annual forms/schemas, and substantive signed judgments. Catalogue families reconciled this run: 0; coverage remains incomplete.