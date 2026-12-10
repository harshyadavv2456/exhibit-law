# Live-first official-source sweep and rights-aware backfill — 5 November 2026, 21:34 IST

## Executive result

- Main at checkpoint start: `3072c058dc7644d9d1f16788bf4f59977769b87b`; recursive tree: `a2b25aee8b47e15d4de79a44fadc31a013a74f98` (untruncated).
- New primary-verified statutory instruments published since the prior 19:36 IST checkpoint: **0**.
- New substantive judgment bodies: **0**.
- Newly discovered but previously unqueued Supreme Court listing candidate: **1** — Pushpa Rani v. ACIT, Diary 18165/2026. Its official listing upload timestamp (15:56:06 IST) predates the prior checkpoint, so this is a missed recent listing, not a new publication after the previous sweep.
- Historical official guidance candidates added: **3** — CBIC Advisories 09/2026, 10/2026 and 11/2026. They are held for reproduction-rights review.
- New queue IDs: **4**.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- Download attempts: **0**; failures: **0**.

## 1. Current official-release discovery

### Income Tax Department

The official e-Filing Latest News catalogue still shows 03-Nov-2026 as its latest dated item: CBDT Notification 139/2026 dated 30-Oct-2026, introducing Rule 189A and Form 112A under the Income-tax Act, 2025. This document is already archived. No newer dated CBDT notification or circular was verified.

Official source: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC / HSNS Cess

The official CBIC homepage's What's New section lists Notification 03/2026-HSNS Cess, Advisory 09/2026, Notification 02/2026-HSNS Cess, Notification 01/2026-HSNS Cess and the HSNS Act 35 of 2025.

The statutory documents are already represented in the live manifest:
- HSNS Act No. 35 of 2025.
- Notification 01/2026-HSNS Cess (principal Rules, published 01-Jan-2026; Rules commence 01-Feb-2026).
- Notification 02/2026-HSNS Cess (First Amendment Rules, published 30-Jan-2026; effective 01-Feb-2026).
- Notification 03/2026-HSNS Cess (Second Amendment Rules, published 20-May-2026; effective on Gazette publication, 20-May-2026).

No requeue was made for those four existing records.

Three procedural guidance PDFs were not represented in the manifest/queue and have been added as historical guidance candidates:
1. Advisory 09/2026 — HSNS Cess INT-01/INT-02 filing procedure; 05-Jun-2026.
   https://cbic-gst.gov.in/pdf/Advisory%20No.%2009_2026%20dated%20050626_HSNS.pdf
2. Advisory 10/2026 — Central Excise CE INT-01/CE INT-02 filing procedure; 09-Jun-2026.
   https://cbic-gst.gov.in/pdf/Advisory%20No.%2010%20of%202026%20dated%2009.06.2026%20on%20filing%20procedure%20of%20CE%20INT%2001%20and%20CE_INT02.pdf
3. Advisory 11/2026 — 2FA procedure for ACES-GST, Central Excise, SBS and HSNS users; 24-Jun-2026.
   https://cbic-gst.gov.in/pdf/Advisory%20No.%2011of%202026%20on%202%20Factor%20Authentication.pdf

Official CBIC source page: https://cbic-gst.gov.in/index.html

**Rights treatment:** CBIC's terms expressly permit direct hyperlinks without prior permission, but do not expressly grant copying/republication rights for these procedural advisories. They are queued with `terms_review_pending`; no raw PDF was downloaded or archived. The workflow should permission-skip them until a lawful collection basis or permission is established. Terms: https://cbic-gst.gov.in/terms.html

These are official operational guidance, not Acts, Rules, notifications or adjudicatory orders.

### GST Council

The official press-release catalogue still lists the 57th GST Council recommendations dated 08-Oct-2026 as its latest release. Recommendations remain nonbinding until implemented through operative instruments.

Source: https://gstcouncil.gov.in/press-release

### Supreme Court

The official Latest Orders listing includes:

**PUSHPA RANI VS. ACIT**
- Diary No.: 18165/2026.
- Order date: 05-Nov-2026.
- Uploaded: 05-Nov-2026 15:56:06 IST.
- Official listing: https://www.sci.gov.in/latest-orders/
- Viewer: https://www.sci.gov.in/view-pdf/?diary_no=181652026&type=o&order_date=2026-11-05&from=latest_judgements_order

This candidate was not in the live queue. It has been added as metadata-only with an empty `pdf_url`. The official viewer could not be retrieved and exposed no order body. Do not classify it as a substantive judgment or archive it until the actual order is obtained and parsed.

The other recent tax-relevant Supreme Court listings already present in the queue were not duplicated.

### ITAT and GSTAT

ITAT's official site lists 05-Nov cause and pronouncement schedules. These are procedural lists, not individual order bodies. No new substantive ITAT decision was verified.

GSTAT's public E-Journal announcement reports judgments through 31-Aug-2026. No newer substantive judgment was identified. The last Actions runner probe still recorded four GSTAT strict-TLS failures.

## 2. Live archive and queue

### Manifest

- Records: **2,705**.
- Downloaded: **2,704**.
- Pending: **1**.
- Manifest-declared bytes: **1,815,294,397**.
- Downloaded-record declared bytes: **1,814,472,529**.
- Pending-record declared bytes: **821,868**.

The pending record remains Titanium Dioxide Gazette 277401 (821,868 declared bytes), awaiting first-page identity verification. Manifest and LFS declarations are not being presented as a fresh full-payload hash audit.

### Queue after update

- Unique candidates: **414**.
- Candidates with official PDF URLs: **268**.
- Candidates without PDF URLs: **146**.
- Serialized UTF-8 bytes: **1,558,426**.
- Duplicate IDs: **0**.

The three CBIC guidance candidates have PDF URLs but are rights-held. The Supreme Court candidate intentionally has no PDF URL until an actual official binary is resolved.

### Current recursive tree audit

- Tree entries: **4,142**; not truncated.
- PDF paths: **2,714**.
- Official PDF paths under `documents/official/`: **2,427**.
- Manifest PDF records: **2,694**.
- Manifest PDF paths missing from tree: **0**.
- Unindexed official PDF paths: **0**.
- Pointer-sized PDF Git blobs: **2,447**.
- Raw Git PDF blobs: **267**, totalling **258,143,183 Git blob bytes**.

Pointer-sized Git blobs are not a verified LFS object count. Raw Git PDF blobs are not LFS payload bytes. Full LFS payload/hash reconciliation remains incomplete.

## 3. Actions and actual media

Two latest Actions executions were inspected from their job steps and logs:

- [Actions #731](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42056379871) — manual dispatch, success.
- [Actions #732](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42056470044) — manual dispatch, success.

Both report:
- Download attempts: 0.
- Failures: 0.
- New verified PDFs: 0.
- New LFS bytes: 0.
- Permission skips: 323.
- Source cooldown skips: 8.
- Per-item cooldown skips: 1.
- Priority LFS verification: success.

The latest independently observed scheduled Actions run is [#720](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42016142537), created 05-Nov-2026 11:05:56 UTC, success, zero attempts and zero new media. No later schedule event appeared in the latest 100-run listing, although the workflow file still declares `21 * * * *` UTC. The workflow enabled-state API flag is not independently verified.

The separate hourly automation is confirmed enabled with no end date; its current execution is in progress.

## 4. Source blockers

Last runner probe: 05-Nov-2026 13:45:36 UTC; 40 pages checked; six index failures:
- GSTAT: four strict-TLS certificate-chain failures.
- CBIC Tax Information Portal HSN/cess explorer: one strict-TLS certificate failure.
- Income Tax downloads page: one TLS handshake timeout.

Active cooldowns:
- `egazette.gov.in`: until 06-Nov-2026 07:05:12 UTC.
- `www.incometaxindia.gov.in`: until 06-Nov-2026 01:38:15 UTC.
- CESTAT remains CAPTCHA-gated; no bypass attempted.

No runner network probe was performed in this checkpoint. Web research accessed the official Income Tax, CBIC, Supreme Court, GST Council, ITAT and GSTAT pages. The Supreme Court viewer itself remained inaccessible.

## 5. Historical gaps still open

1. Original Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Finance Acts, Bills and memoranda by year; six 2009–2013 components remain rights-held.
4. Original GST Acts and post-2017 amendments, including official UTGST commencement confirmation.
5. CBIC notifications, circulars, instructions and customs instruments.
6. DTAA/TIEA/MoU treaty texts and protocol/effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. Full LFS payload/hash reconciliation and search-index validation.

No subject/year catalogue is declared complete.

## 6. Repository change set

The queue, source registry, LATEST, COVERAGE, backfill plan and this report were updated. The manifest, workflow YAML and all PDF/LFS media were left unchanged. No PDF was claimed as newly archived.

Checkpoint start main SHA: `3072c058dc7644d9d1f16788bf4f59977769b87b`.
Checkpoint start tree SHA: `a2b25aee8b47e15d4de79a44fadc31a013a74f98`.
