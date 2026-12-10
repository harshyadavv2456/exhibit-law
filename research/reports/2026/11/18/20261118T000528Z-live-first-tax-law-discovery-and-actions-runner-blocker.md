# NeuroTrom live-first tax-law collector report — 18-Nov-2026 05:35 IST

**Check time:** 2026-11-18T00:05:28Z  
**Previous successful discovery checkpoint:** 2026-11-17T23:03:53Z  
**Repository:** `harshyadavv2456/NeuroTrom-legal`

## 1. New-release discovery first

No new binding tax instrument, nonbinding GST Council publication, dated official guidance/form version, or signed substantive tax judgment body was verified in the interval after the previous successful checkpoint.

One **missed official Supreme Court listing** was found on the live [Latest Orders](https://www.sci.gov.in/latest-orders/) page and added idempotently to the queue as metadata-only:

- **Commissioner of Income Tax v. SDFC Ireland Limited**
- SLP(C) No. 39944/2026; Diary No. 64137/2026
- Order date: 16-Nov-2026; portal upload: 17-Nov-2026 19:09:14 IST
- [Official listing](https://www.sci.gov.in/latest-orders/) · [official viewer](https://www.sci.gov.in/view-pdf/?diary_no=641372026&from=latest_judgements_order&order_date=2026-11-16&type=o)
- Queue ID: `sc-order-diary-64137-2026-2026-11-16`
- The viewer returned a generic HTML/loading shell; no signed order body or direct PDF binary was exposed. `pdf_url` remains blank. The candidate is **not** counted as a substantive judgment and is not archived media.

This is a previously missed listing, not a publication first issued after the 23:03:53Z checkpoint. The queue update was committed at `dc45128f5badd8b09d3b8cc1ca4cb3bef347739e`; queue blob SHA is `1977c6bf76d822df935191b79313b8b16effb539`.

The [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) page responded and still shows 06-Nov-2026 (Notification 141/2026) as its latest dated item, followed by Notification 139/2026 on 03-Nov; the 27-Oct Seventh Amendment Rules entry remains a proposal. The [GST Council press-release catalogue](https://gstcouncil.gov.in/press-release) still shows the 57th-meeting recommendations dated 08-Oct-2026 only; these remain nonbinding until implemented by an operative instrument. The [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) page responded; its latest visible upload was 17-Nov 19:22:50 IST and was not a tax matter. The [ITAT notice board](https://itat.gov.in/judicial/notice_board) search result showed cause/pronouncement lists uploaded 17-Nov for 18-Nov, not individual decisions.

### eGazette alternate-source search

The official eGazette homepage timed out in the web-reader. Targeted searches for Gazette IDs 277953 and 277959 surfaced third-party discovery indexes, but searches of official Income Tax and CBIC domains did not establish an alternate official PDF URL. No third-party PDF was downloaded, copied, or archived; no legal classification was changed from those secondary results. Keep both Gazette candidates pending official binary/identity validation. Prior runner-side eGazette certificate-verification failures remain unresolved; this run had no runner allocation and therefore no new runner-side TLS result.

## 2. Media and LFS delta

- **New PDFs verified:** 0
- **Actual bytes downloaded this run:** 0
- **Actual bytes added to Git LFS this run:** 0
- **Historical PDFs verified this run:** 0
- **Historical candidates added this run:** 0

The manifest was not changed because no new PDF binary was fetched, parsed, identity-matched and committed.

## 3. Live repository state

- Queue: **956 records / 956 unique IDs**
  - Direct PDF URLs: 367
  - Candidate PDF URLs: 79 (74 candidate-only)
  - No direct/candidate PDF URL: 515
- Manifest: **2,715 records / 2,713 unique IDs**
  - Downloaded: 2,714
  - Pending identity verification: 1
  - Total manifest-declared bytes, including the pending record: **1,820,048,742**
  - Downloaded-status declared bytes: **1,819,226,874**
  - Pending record bytes: **821,868** — Gazette candidate 277401 (titanium dioxide ADD); its first-page identity check previously failed. Keep it pending; do not loosen identity checks.
  - Two duplicate manifest IDs remain: `tree-5a319ea84870e380` and `tree-62e34ef5e8c82fcd`.
- Live tree: 4,418 entries; **2,725 PDF paths**, 2,458 LFS pointer texts and 267 ordinary Git PDFs. The previous crosswalk found 21 pointer paths unmatched to manifest paths (one Finance Act 2025 alias plus 20 sample/synthetic/manual PDFs) and no manifest path missing from the tree. The archive-wide LFS payload re-download/re-hash remains outstanding.

### Protected records — verified pointer metadata

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 were checked in the live manifest and current tree. Both remain `downloaded`; both LFS pointer OIDs and pointer sizes match their manifest SHA-256 and byte counts:

| Record | Bytes | SHA-256 | Live pointer |
|---|---:|---|---|
| Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | OID and size match |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | OID and size match |

Their manifest records contain prior materialized-binary verification from 01-Nov-2026, including the `%PDF-` signature and parsed first-page identity. The payload binaries were **not** re-downloaded in this run. Neither item was requeued.

## 4. Source status — web reader versus runner

**Responded at the web-search/web-reader layer:** current Income Tax e-Filing Latest News, Supreme Court Latest Orders, GST Council press releases, and the ITAT notice-board search result.

**Timed out or remained blocked at the web-reader layer:** eGazette homepage, CBIC Tax Information Portal, and direct ITAT notice-board opening. CESTAT final-order search remains CAPTCHA-gated; no bypass was attempted. The 18:27 portal-discovery record still documents 11 HTTP 403 responses from the legacy Income Tax headless API, four GSTAT TLS handshake failures and one DGTR timeout; those hosts were not retried by a runner in this run.

**Runner-side source tests:** none. Actions failed before any workflow step ran. Therefore no official host can be labelled runner-working or runner-failing from this run.

## 5. Actions execution

Latest scheduled workflow run: [#973](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44194902036), attempt 2, conclusion `failure`. Its only job (134444318742) had zero steps; job-log retrieval returned **404 BlobNotFound**. The prior attempt also failed before execution. No collector, downloader, test, runner-side TLS probe or LFS upload ran. This is an Actions execution/runner-allocation blocker, not evidence of an official source-host failure.

The workflow file still contains the hourly cron `21 * * * *`; it was not disabled or modified. Allow later scheduled runs to retry.

The manifest's persisted collector summary is dated 2026-11-17T18:27:33Z, not this run: it reports zero attempted entries, zero new files, zero bytes and zero failures, with 835 permission skips and two item cooldown skips (NAA and SCI). Do not attribute that stale summary to Actions run #973.

## 6. Highest-value historical gaps still open

1. Original Gazette/as-enacted Income-tax Act, 1961 and its full amendment, commencement, repeal and savings chain.
2. Income-tax Act, 2025 as-enacted text, commencement, amendments and version history.
3. Finance Acts, Bills and memoranda by year, especially 2011–2014 and unresolved original Gazette binaries.
4. Income-tax Rules 1962 and 2026, amending notifications/corrigenda, and annual forms, instructions, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC Rules, notifications, circulars, orders, corrigenda and forms.
6. DTAA/TIEA/MoU texts, protocols and official treaty effective-date history.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; do not count cause lists, diary-title metadata or tribunal notices as judgments.
8. Resolve the 21 unmatched pointer paths and complete the archive-wide LFS payload re-hash.

**Coverage remains incomplete.** No subject/year catalogue reconciliation is being claimed.
