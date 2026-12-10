# Live-first official release sweep and Actions #676 reconciliation

**Checkpoint:** 4 November 2026, 15:54:37 IST (10:24:37 UTC).  
**Main at checkpoint start:** `f51eb9bbd13f3f6d03aca564d47784304ac94468`  
**Queue at checkpoint start:** 341 unique candidates; 1,240,684 UTF-8 bytes.

## New-release discovery

No new primary-verified tax-law instrument or substantive tax judgment was identified since the previous checkpoint.

Actions #676's strict-TLS eGazette discovery found two weekly issue containers, now restored to the live queue:

| Gazette ID | Official listing facts | Treatment |
|---|---|---|
| CG-DL-W-04112026-277634 | Homepage listing 04-Nov-2026; catalogue label 6.26 MB; issue date/section unresolved | Unclassified scope review only |
| CG-DL-W-04112026-277635 | Issue 31-Oct-2026; publication 04-Nov-2026; Weekly Part II Section 3 Sub-section (i); catalogue label 1.89 MB | Unclassified scope review only |

Official listings: [eGazette homepage](https://egazette.gov.in/) and [Recent Uploads — Recruitment Rules](https://egazette.gov.in/RecentUploads.aspx?Category=5). Catalogue size labels are not actual PDF byte counts. Neither issue has a resolved direct PDF URL, binary, first-page identity or reproduction permission. No tax-law classification is assigned.

The existing GSTAT “Circular regarding payments on BharatKosh” candidate was rechecked. Its official Latest Updates index/detail show 04-Nov, while the homepage tile shows 03-Nov. Circular number, issue/effective date, attachment and operative text remain unresolved. It is already queued.

Other official sources: CBDT Latest News remains dated 03-Nov with Notification 139/2026 (G.S.R. 961(E), 30-Oct) as latest substantive item; CBIC Tax Information Portal latest dated batch remains 28-Oct; GST Council 57th-meeting recommendations remain dated 08-Oct; 04-Nov Supreme Court and ITAT pages expose procedural/listing schedules, not a new substantive tax decision body. No new treaty or historical Act binary was verified.

## Actions #676 — actual job-log metrics

[Actions #676](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41808747503) was a manual dispatch, not a scheduled run. Its conclusion was failure.

| Metric | Result |
|---|---:|
| Download attempts | 1 |
| Failed attempts | 1 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 271 |
| Source cooldown skips | 0 |
| Per-item retry cooldown skips | 8 (eGazette) |
| Existing priority PDFs reverified | 30 |
| Existing payload bytes reverified | 34,807,855 |

The log's source-host summary names `www.incometaxindia.gov.in`, but it does not expose the failed candidate ID or exact exception. No candidate attribution is inferred. The 34,807,855 bytes are existing payloads reverified, not new uploads.

The portal crawler checked 40 pages and recorded seven failures: four GSTAT strict-TLS handshake/certificate failures and three DGTR catalogue timeouts. The legacy Income Tax headless API was skipped under the manual cooldown through 20:29:16Z after 11 prior HTTP 403 responses.

The runner-local commit `a296fc0` was not pushed. Three remote push attempts failed: one fatal `commit_refs` error and two HTTP 500 Internal Server Errors. The two listing-only Gazette candidates were restored to main through the normal authenticated GitHub file API. No PDF/LFS object was written.

## Live archive

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| Manifest-declared bytes | 1,814,974,366 |
| Queue candidates | 341 |
| Unique queue IDs | 341 |
| Duplicate queue IDs | 0 |
| Queue candidates with PDF URLs | 220 |
| Queue candidates without PDF URLs | 121 |

The queue file's canonical UTF-8 byte count is 1,240,684 at this checkpoint. The manifest file remains at 2,704 records and 1,814,974,366 declared bytes.

**Manifest run-summary limitation:** Updating the large `research/download-manifest.json` blob via Git Data API returned an HTTP/2 body-read protocol error; a subsequent normal file-update call returned the same transport error. No alternate write route was used. Its embedded last-run summary on main therefore remains at 08:43:35Z; the independently inspected #676 run metrics are recorded in this report and source registry. Manifest document records and declared byte totals were re-read live and remain unchanged.

The last full LFS audit is incomplete: 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed records. No full payload hash reconciliation is claimed.

## Protected documents

- Notification 121/2026 remains downloaded; prior live pointer/manifest match: 421,278 bytes.
- DGIT(Systems) Notification 3 of 2026 remains downloaded; prior live pointer/manifest match: 929,515 bytes.
- Notification 139/2026 remains queued, not archived. Previously verified standalone PDF: 320,031 bytes; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`. No LFS pointer or manifest archive record. The #676 failed attempt is unidentified, so it is not attributed to Notification 139.

## Highest-value remaining gaps

Original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules version history; Finance Acts/Bills/memoranda by year (especially 2010–2014); original IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC notifications/circulars/orders; treaty primary Gazette instruments; and substantive SC/HC/ITAT/CESTAT/GSTAT decisions.

The new weekly Gazette containers are current scope-review items, not historical backfill. Historical coverage remains incomplete.

## Source blockers and scheduling

- GSTAT: four strict-TLS failures in #676; the circular attachment is unresolved.
- DGTR: three catalogue timeouts.
- Legacy `www.incometaxindia.gov.in`: manual API cooldown through 20:29:16Z after 11 HTTP 403 responses.
- CBIC Tax Information Portal: latest batch 28-Oct; runner-side strict-TLS failure.
- eGazette: strict-TLS listing worked; direct issue PDF URLs and reproduction permission remain unresolved.
- CESTAT: CAPTCHA-gated case-law search; no bypass.
- DHC systematic media collection remains subject to written permission/legal review.

Latest observed scheduled repository workflow run remains #675; #676 is manual. Workflow YAML still declares `21 * * * *` UTC, but its enabled-state API flag was not directly readable. The separate hourly NeuroTrom automation remains enabled with no end date.

