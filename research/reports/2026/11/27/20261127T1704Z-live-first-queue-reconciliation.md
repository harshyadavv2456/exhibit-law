# Live-first tax-law collector check — 27 November 2026, 22:34 IST / 2026-11-27T17:04:56Z

## New-release discovery

The late official-source sweep rechecked GSTAT and ITAT. GSTAT's official Latest Updates page currently displays **27-11-2026** beside the BharatKosh circular and bench-reconstitution/reclassification items, but these are **already represented by two existing queue candidates** (IDs `gstat-circular-payments-bharatkosh-2026-11-04-listing-candidate` and `gstat-reconstitution-benches-classification-2026-11-01-listing-candidate`). The circular's detail page has conflicting listing-date observations (historically 03/04/06/07/22-Nov; current table 27-Nov), while the reconstitution announcement archive still lists 01-Aug-2026 with a 749 KB attachment. This is a listing/index refresh, not proof of a new instrument or revised version; preserve the conflict and compare the exact attachment before changing publication date/version. Detail pages /whats-new/36 and /whats-new/35 timed out. ITAT's 27-Nov pronouncement/cause lists are routine lists; no substantive signed tax judgment body was verified.

The official eGazette's recent extraordinary-gazette listing still shows two Ministry of Finance items dated 27-Nov-2026 that were already surfaced in the 20:39 IST checkpoint:

1. Gazette ID `CG-DL-E-27112026-278190`, “Tariff Value Notification”. Secondary index reports Notification No. 97/2026-Customs (N.T.), S.O. 6393(E), issued 26-Nov and reportedly effective 27-Nov, amending tariff-value tables under Customs Act, 1962 s.14(2). Instrument details remain secondary-only.
   - Official listing: https://egazette.gov.in/
   - Official PDF locator: https://egazette.gov.in/WriteReadData/2026/278190.pdf
   - Secondary identity lead: https://www.gazettetracker.com/g/CG-DL-E-27112026-278190

2. Gazette ID `CG-DL-E-27112026-278212`, official listing title begins “Notification u/s 45(3)(a)(i) r.w.s. 45(4)(b)”. Secondary index reports CBDT Notification No. 154 of 2026-CBDT, S.O. 6394(E), for ONGC Energy Centre Trust, Delhi, with approval through tax years 2026-27 to 2030-31. All instrument details remain secondary-only.
   - Official listing: https://egazette.gov.in/
   - Official PDF locator: https://egazette.gov.in/WriteReadData/2026/278212.pdf
   - Secondary identity lead: https://www.gazettetracker.com/g/CG-DL-E-27112026-278212

Official eGazette listing metadata is verified. Direct PDF opens returned an internal reader error; no official binary, first-page match, final URL, bytes or SHA-256 was validated. Neither candidate may be marked archived.

## Queue reconciliation

- Live main head at start: `8e4312c9f9d24d8b8f59bdef238dbaf7fc0e7d2b`; live tree: `ee020d50f81e7595abcb430117a2d04c5d0b216c`.
- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`; full queue parsed: **1,038 entries / 1,038 unique**. Neither Gazette ID nor proposed candidate ID existed in the live queue.
- Two attempts to update the 4-MB queue through the authorized Contents API failed with an HTTP/2 “error reading a body from connection”. A normal authenticated Git Data API blob write also failed with the same transport error. Live re-fetch confirmed the queue blob SHA and count did not change. **Queue additions persisted: 0.** No safety denial was returned; this was a connector transport failure. After the queue remained unchanged, a small audit report and checkpoint updates to LATEST.md, COVERAGE.md and backfill-plan.md were successfully committed through the authorized Contents API. The queue itself was not modified.
- The existing workflow's discovery step is intended to queue these official listings when the next runner is available.

## Manifest and protected notifications

- Live manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`; `updated_at_utc` is 2026-11-21T09:35:15Z.
- Manifest claims: **2,716 records**, **2,714 unique IDs**, **2 duplicate records**, **2,715 downloaded-status**, **1 pending_identity_verification**; declared byte sum across all records: **1,820,669,294 bytes**. These are manifest claims, not independently verified LFS payload totals.
- Notification 121/2026 pointer matches manifest SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` and size **421,278 bytes**.
- DGIT(Systems) Notification 3 of 2026 pointer matches manifest SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` and size **929,515 bytes**.
- Those two LFS pointer records were verified; actual LFS object bytes were not re-downloaded in this run. Neither item was requeued.

## Actions / ingestion

- Workflow run [#1024](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46000355154), attempt 3, failed. Job logs returned `BlobNotFound` (404), so the runner-side failure cause and steps could not be inspected. No successful collector or LFS ingestion is evidenced.
- Attempt 4 failed at 17:09:22Z with the same unavailable log artifact. Attempt 5 was accepted and then failed at 17:10:53Z. Its job ID 140644145278 also returned 404 BlobNotFound for logs; exact runner cause/steps remain unavailable. No collector completion or media transfer is evidenced.
- Newly verified PDF binaries: **0**. Actual LFS payload bytes added: **0**. Collector attempts/failures from this run: not available because the job did not expose logs.

## Source and historical coverage

- Official eGazette listing: search-index listing accessible; direct PDF reader retrieval failed. Runner-side TLS was not probed.
- CBIC Tax Information Portal: accessible in search results; latest indexed tax update remained 10/2026-Central Tax (Rate), dated 28-Oct-2026.
- Income Tax Department latest-news page: latest visible posts remained 6-Nov (Notification 141/2026) and 3-Nov (Notification 139/2026); no new 27-Nov item surfaced.
- No historical subject/year catalogue family reconciled. Priority gaps remain the original Income-tax Act, 1961 and Rules, 1962/S.O. 969(E) amendment chain; year-wise Finance Acts/Bills/memoranda; Income-tax Act, 2025 / Rules, 2026 transition; post-2017 GST legislation and CBIC instruments; treaties/protocols; annual forms/schema/validation rules; substantive signed tax judgments; and manifest/LFS duplicate reconciliation.

Coverage remains incomplete.


## Additional official court/tribunal source findings

- GSTAT official Latest Updates: https://gstat.gov.in/Whats-new (27-11-2026 entries for BharatKosh circular and reconstitution/reclassification). Detail pages: https://gstat.gov.in/whats-new/36 and https://gstat.gov.in/whats-new/35; both timed out in the reader. Official announcements cross-reference https://gstat.gov.in/announcements, which lists the reconstitution document dated 01-08-2026 (749 KB), so the new date/version needs reconciliation.
- ITAT official site https://itat.gov.in/ listed 27-Nov pronouncement and cause lists. No substantive judgment text was retrieved; routine cause lists are not treated as judgment corpus items.
- The GSTAT candidate IDs were already in the queue, so no duplicate was added. The two Gazette candidates remain absent because the large queue update repeatedly failed at the connector transport layer; no workaround or alternative write path was used.
