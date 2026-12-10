# Hourly live-first source check — 30 November 2026, 12:45 IST / 07:15 UTC

## New official publication discovery

Two distinct CBIC Gazette publications dated 25-Nov-2026 were discovered and recorded in the metadata-only candidate shard:

- **Notification 08/2026–Central Tax, G.S.R. 1006(E)** — Central Goods and Services Tax (Second Amendment) Rules, 2026. It substitutes CGST Rules 2017, rule 20(5)–(6), on registration cancellation. Published 25-Nov; comes into force **1-Dec-2026**. Official PDF URL: https://egazette.gov.in/WriteReadData/2026/278173.pdf. The original-source link on the Gazette index resolves to this official URL, but the direct fetch timed out; no binary was downloaded or validated.
- **Corrigendum G.S.R. 1005(E)**, Gazette ID CG-DL-E-25112026-278172 — correction to the English version of Notification 05/2026–Central Tax / G.S.R. 919(E), dated 26-Oct. The reported correction is “10A.” → “10A; or” (page 118, line 11); exact correction remains pending official PDF identity/text validation. Official URL: https://egazette.gov.in/WriteReadData/2026/278172.pdf. Direct official PDF was not successfully fetched.

The official Gazette source URLs were identified from the “Original source” links on the Gazette index pages. Third-party text indexes were used only as discovery/corroboration; they are not treated as archived media or substitutes for official verification:
- https://egazette.servantsofknowledge.in/details/in.gazette.central.e.2026-11-25.278173/
- https://gazettetracker.com/g/CG-DL-E-25112026-278172

Supreme Court official listings were also checked. The 28-Nov CGST and Central Excise v. Indore Treasure Market City Pvt. Ltd. judgment (C.A. 14942/2026; Diary 55662/2024) remains the latest tax-specific judgment visible; it was already staged in the prior checkpoint and was not duplicated. No newer substantive tax judgment was verified in the current listing.

## Repository and media state

- Candidate metadata shard created: `research/download-queue-addenda/2026-11-30/20261130T0715Z-new-cbic-gazette-candidates.json`
- Candidate shard commit: `b2f739cb8420eb5b382219ba952c442553d45cd4`
- New candidate metadata: **2**.
- Newly verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- New manifest records: **0**.
- Canonical queue/manifest not modified. Their live blob SHAs re-fetched this run remain:
  - queue: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes)
  - manifest: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes)
- Their full JSON bodies again returned empty through the authorized connector, so safe idempotent merging and fresh record/byte totals were not possible. Last reconciled snapshot only: queue **1,038**; manifest **2,716 records / 2,714 unique**, declared bytes **1,820,669,294**. These are not current parsed totals or actual LFS payload totals.
- Notifications 121/2026 and DGIT(Systems) Notification 3/2026 were not requeued.

## Actions and source status

Latest retrievable Actions run: [#1035](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46338027305), attempt 2, failed. Job 141644183467 has no steps or logs exposed, so runner execution/download attempts are unknown. A newer Actions run could not be enumerated through the available authenticated connector; no newer run status is claimed.

- Official eGazette PDF endpoint: direct fetch timed out; no TLS bypass.
- Official Supreme Court site: accessible; current judgment listing checked.
- Income Tax e-Filing portal: accessible; latest public notices/manuals visible, including FADS 2026 Form 1/3 user manuals; no new dated legal instrument was confirmed from those pages in this pass.
- CBIC official search indexing did not surface the two exact notification PDFs; publication identity/effective date were corroborated from the Gazette index text. Runner-side host probes were not performed.

## Historical backfill

Subject/year catalogue families reconciled: **0**. Highest-value gaps remain original Income-tax Act 1961 and Rules 1962 plus amendment/commencement chain; Finance Acts/Bills/memoranda by year; Income-tax Act 2025 and Rules 2026 transition/forms/schema; post-2017 GST Acts and CBIC rules/notifications/circulars/orders/corrigenda; treaty/protocol versions and effective dates; and substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions. Manifest-to-LFS object reconciliation remains unverified.

No completeness claim.
