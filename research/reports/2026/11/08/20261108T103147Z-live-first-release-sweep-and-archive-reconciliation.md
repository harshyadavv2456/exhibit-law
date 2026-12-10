# Live-first tax-law collector checkpoint — 8 November 2026, 10:31:47 UTC

## Release discovery (09:32:58–10:31:47 UTC)

**No new official Indian tax-law publication was verified as published in this check window.** This is a bounded source check, not a claim that every catalogue was exhaustively crawled.

- Income Tax Department Latest News still lists Notification 141/2026 (dated 4-Nov, published 6-Nov) and Notification 139/2026 (dated 30-Oct, published 3-Nov); both are already represented. The 27-Oct Seventh Amendment Rules item is a proposal, not enacted law.
- CBIC Tax Information Portal's latest surfaced GST rate notifications are dated 28-Oct-2026 (09/2026-Central Tax (Rate), 10/2026-Central Tax (Rate), and corresponding Integrated/UT series); the relevant candidates are already queued. The portal's direct page timed out in this web check.
- GST Council's current What's New page lists the 57th Meeting recommendations and related FAQs for the 8-Oct-2026 meeting. Recommendations remain nonbinding unless implemented through the appropriate legal instruments.
- Supreme Court's 8-Nov latest-orders listing contains three 6-Nov orders uploaded on 8-Nov; none is tax-related. The latest-judgments list includes *Arjun Flour Mills v. State of Odisha Finance Department Secretary*, C.A. 8763/1994, decided 4-Nov-2026 and uploaded 4-Nov at 20:21:38 IST. It is already queued as `sc-judgment-diary-71852-1994-2026-11-04`. The official SCI viewer returns an HTML loading shell and no direct PDF binary, so its legal classification and media archive remain pending the official judgment text. Secondary summaries were not promoted into the official legal record.
- The 7-Nov eGazette search did not surface a tax instrument. Direct eGazette access timed out; the previously recorded GitHub Actions TLS certificate-verification failure remains unresolved. No TLS bypass was used.

Official listings checked:
- https://www.incometax.gov.in/iec/foportal/latest-news
- https://taxinformation.cbic.gov.in/
- https://gstcouncil.gov.in/what-s-new
- https://www.sci.gov.in/
- https://www.sci.gov.in/view-pdf/?diary_no=718521994&from=latest_judgements_order&order_date=2026-11-04&type=j
- https://egazette.gov.in/

## Historical backfill delta

The live queue grew from 874 to **885 unique records** between queue blobs `c338dfded336a934357ed41ee59192ea9ae956ac` and `3e7829e1dcdb8e42a3471d53833ec96b58b3173c`. The 11 additions are historical DGTR procedural documents (questionnaires, proformas, a checklist and a trade notice). All 11 explicitly carry `collection_permission_status=permission_required`; they are metadata candidates only. No binary was downloaded and no permission was inferred.

Current queue:
- 885 records; 885 unique IDs; 0 duplicate IDs.
- 336 records have a direct `pdf_url` (331 direct-only and 5 also carrying a candidate URL).
- 58 records have a `candidate_pdf_url` (53 candidate-only).
- 496 have neither a direct nor candidate PDF URL.
- Queue blob SHA: `3e7829e1dcdb8e42a3471d53833ec96b58b3173c`.
- **Metadata timestamp defect:** `updated_at_utc` still says 2026-11-08T09:32:58.494Z although the queue content was committed in the 10:04:03Z autopilot commit. The 11 records are present in the live blob; the stale timestamp is not treated as evidence that the queue is unchanged.

## Manifest and media integrity

Live manifest:
- 2,708 records; 2,707 have `status=downloaded`; 1 remains pending identity verification.
- 2,697 PDF records.
- Total manifest-declared bytes: **1,816,515,074**; PDF-record declared bytes: **1,811,249,274**.
- Manifest blob SHA: `68234aa4eaa1efd5788f6c3ee53cd10062244682`.
- Manifest `updated_at_utc` and last collector summary remain at 2026-11-08T05:25:05Z.

Last recorded collector summary (05:25:05Z): 7 attempts, 7 failures, 0 new files, 0 bytes downloaded/archived, 725 permission skips and 8 item-retry cooldown skips for `egazette.gov.in`. The seven failures were first-page identity failures or a non-PDF response on NAA/GSTAT candidates. This run's Actions job never reached a step, so this run itself had 0 collector attempts and 0 collector download failures.

Current main tree: 4,245 entries, not truncated. All 2,697 manifest PDF paths are present. Of those paths, 2,430 are pointer-sized LFS files and 267 are ordinary Git PDF blobs in legacy archive paths. This is a path/blob-size crosswalk, not a full LFS payload rehash.

### Finance Act 2025 path correction

The prior checkpoint described an extra Finance Act 2025 path as an ordinary Git PDF blob. That is no longer correct. The extra path `documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf` is now a 132-byte Git LFS pointer with the **same Git blob SHA** as the canonical manifest path `finance-act-2025-enacted-gazette-6eb45d58a185.pdf`. Both point to LFS OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`, size 1,280,178 bytes. The canonical manifest record already has a verified `%PDF-` signature, first-page identity, actual byte count and SHA-256 (verified 2026-11-01). The extra path is a duplicate unmanifested pointer alias, not a separate unverified raw PDF and not new media. It should be reconciled as a path alias, not a legal coverage gap.

Protected items were rechecked and not requeued:
- Notification 121/2026: LFS OID/size matches manifest (421,278 bytes).
- DGIT(Systems) Notification 3 of 2026: LFS OID/size matches manifest (929,515 bytes).

**New verified PDFs this run: 0. Actual LFS bytes uploaded this run: 0.** No manifest or binary was changed.

## Actions and runner status

Ingestion workflow run [#873](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42467808545) was retried once. Attempt 2 also failed before any step: the only job has an empty step list and log retrieval returns 404 `BlobNotFound`. The collector did not execute. No runner-side source-host test occurred.

The workflow YAML still declares `21 * * * *` UTC. The latest scheduled run visible in the inspected run history was #868 at 06:12:58Z; later observed failures were manual dispatches. The workflow enabled-state flag is not exposed by the available read endpoint. The separate hourly automation remains active.

## Source-host observations

These are web-side observations, not runner reachability tests:
- `www.incometax.gov.in`: official Latest News page accessible; latest surfaced dates are 6-Nov and 3-Nov.
- `taxinformation.cbic.gov.in`: search/index content accessible; direct page open timed out.
- `gstcouncil.gov.in`: What's New page accessible.
- `sci.gov.in`: homepage/listing accessible; case viewer did not expose a PDF binary.
- `egazette.gov.in`: direct open timed out; prior runner `SSL: CERTIFICATE_VERIFY_FAILED` remains the exact known runner blocker.
- `itat.gov.in`: notice-board direct open timed out; 6-Nov pronouncement/cause-list leads do not establish individual judgment bodies.
- `cestat.gov.in`: CAPTCHA-gated; no bypass attempted.
- `gstat.gov.in`: prior strict-TLS certificate-chain failure; no fresh runner test.
- `upload.indiacode.nic.in`: earlier web-side text access resolved exact Circular 01/2011 and Circular 03/2014 texts; raw binary and terms review remain pending.
- `dgtr.gov.in`: the 11 new historical candidates are held by the repository's recorded prior-written-permission requirement.

## Highest-value remaining gaps

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 versions, commencement and amendment history; Income-tax Rules 1962 and 2026 plus notifications/corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, preserving bill versus enacted status.
4. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders/corrigenda.
5. Treaty, DTAA, TIEA and protocol catalogue.
6. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders, including resolution of the already-queued Arjun Flour Mills official PDF.
7. NAA/GSTAT catalogue page 14 and earlier years; item-level rights review for NAA media.
8. The one pending Titanium Dioxide Gazette identity record and the 267 legacy Git PDF blobs' modern signature/hash/first-page audit.
9. Full LFS payload reconciliation; pointer metadata alone is not a full payload audit.

No completeness claim is made. Historical backfill remains secondary to the next run's live-release discovery.
