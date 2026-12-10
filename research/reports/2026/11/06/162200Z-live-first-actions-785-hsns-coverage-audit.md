# Live-first discovery, Actions #785 and HSNS source-coverage audit

**Checked:** 6 November 2026, 16:19:28 UTC  
**Repository main at start of this report:** `bef52a199615a99a63927cdd814a1fd238d1447f`  
**Latest completed ingestion workflow:** [#785](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42249300093) — success  
**Follow-up workflow:** [#786](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42251483480) — in progress during this report; test/compile step passed, OCR setup still running.

## Live-release discovery

No new, previously unrepresented Indian tax-law publication was confirmed in this sweep.

- Official eGazette strict-TLS listing responded; zero new candidates, three relevant rows already queued.
- Supreme Court latest-orders/homepage discovery examined 18 candidates; zero new queue IDs and zero direct order PDFs resolved.
- DGTR 6 November Rubber Gloves, Isopropyl Alcohol, Untreated Fumed Silica and Ceramic Tablewares materials were already represented in the queue. Reproduction permission remains a blocker.
- CBDT Notification 141/2026 remains queued under its existing per-item retry hold; it was not requeued.
- GST Council's latest listed press release remained 8 October 2026.
- The CBIC Tax Information Portal's latest dated batch remained 28 October 2026; no later CBIC instrument was confirmed.

The official CBIC-GST HSNS advisories page was separately inspected as a historical-coverage source. It is now added to the collector's live seed list. The page exposes Advisory 02/2026 and Form HSNS CE-01, but Advisory 02/2026 is already in the manifest. Form HSNS CE-01 (prescribed under Rule 10) was not found in either the live queue or manifest at the pre-run snapshot. The new collector test confirms it is classified as a form, not a notification. Queue insertion is pending Actions #786.

## Actions #785 — actual result

| Metric | Result |
|---|---:|
| Source pages checked | 50 |
| Source pages responding | 35 |
| Index failures | 15 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| New LFS payload bytes | 0 |
| Permission skips | 369 |
| Per-item retry-cooldown skips | 10 |
| Queue remaining | 475 |

The 15 index failures comprised four GSTAT strict-TLS certificate-verification failures and eleven individual DGTR catalogue-node timeouts. The Income Tax headless API returned an empty response once; the subsequent sweep respected a manual source cooldown through **7 November 2026, 01:47:53 UTC**. Notification 141/2026 remains under its own retry cooldown until **7 November 2026, 08:46:29 UTC**.

The media-ingestion summary reported zero attempts and zero failures. The ten per-item cooldown skips were on `egazette.gov.in` and `www.incometax.gov.in`. No TLS verification was disabled and no access control was bypassed.

## Existing LFS media audit

The priority audit independently verified **31 existing PDFs**, totalling **35,470,260 actual payload bytes**, with zero media or first-page identity failures. This is re-verification of existing media, not new ingestion. Two constituent-instrument mappings remain pending and one explicit Titanium Dioxide Gazette 277401 recheck remains pending.

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain in the verified priority set and were not requeued.

## Live archive snapshot

- Manifest records: **2,706** (2,705 status=downloaded; one pending).
- Manifest-declared bytes: **1,815,976,514**. This is the manifest total, not a claim that every byte was revalidated in this run.
- Queue records: **475 unique**, zero duplicate IDs.
- Queue direct PDF URLs: 310; candidate-only URLs: 10; no-URL records: 138.
- The compatibility field `latest_queue_integrity_check.queue_count` still says 450, while top-level `queue_count` and `latest_queue_integrity_audit.queue_count` both say 475. The root cause was that `queue_official_portal_backfill.py` used its generic JSON writer instead of the canonical queue serializer.

## HSNS Cess coverage and rights

The manifest contains HSNS Act No. 35 of 2025, Notifications 01/2026–03/2026, and several HSNS advisories (01, 02, 04, 06, 07 and 11). Advisory 09 is already queued. Duplicate legacy manifest records exist for some advisories.

These HSNS manifest records do **not** carry per-item `media_verification` fields and were not part of the 31-object priority LFS audit. They remain manifest claims pending targeted PDF/LFS revalidation; this report does not promote them to independently verified media.

CBIC-GST's [terms](https://cbic-gst.gov.in/terms.html) allow direct linking but do not state a general reproduction licence. The new HSNS form candidate will therefore be metadata-only with `terms_review_pending`; no media download is authorized until a lawful reproduction basis or written permission is established.

## Repository maintenance

- Fixed nested queue-count synchronization in `scripts/queue_io.py` and added a regression assertion.
- Integrated the canonical `write_queue_json` serializer into both queue-write paths in `scripts/queue_official_portal_backfill.py`, addressing the stale compatibility counter.
- Added `https://cbic-gst.gov.in/advisories-hsns.html` to live-first source discovery.
- Added separate CBIC classifications for procedural advisories and prescribed forms.
- Added tests for the HSNS page seed, rights hold, Advisory 02 date parsing and Form HSNS CE-01 classification.
- Commit: [`bef52a199615a99a63927cdd814a1fd238d1447f`](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/bef52a199615a99a63927cdd814a1fd238d1447f).
- Actions #786 has started from this commit; its initial compile/test step passed. Discovery and ingestion have not yet completed.

## Remaining high-value gaps

Original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda (especially 2009–2013); original GST Acts and amendments; CBIC circulars/notifications/orders; treaty protocols and effective-date history; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and full LFS payload/hash/path reconciliation. No subject/year catalogue is declared complete.
