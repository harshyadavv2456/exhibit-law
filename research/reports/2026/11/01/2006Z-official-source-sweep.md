# NeuroTrom official-source sweep and archive audit

**Run timestamp:** 2026-10-31T20:06:58Z (1 November 2026, 01:36 IST)  
**Main at start:** 77ab2a0125fb84f386968931b23108c20f6b76f0  
**Tree at start:** dfb3e23d3cac6bf8288ab68f9811e23422ead24b

## 1. New official publications

No new unrepresented, primary-verified Indian tax-law publication was found in this sweep. No queue candidate was added. The current queue remains 274 unique records.

Official sources checked:

- [Income Tax Department homepage](https://www.incometaxindia.gov.in/) and its [Circulars](https://www.incometaxindia.gov.in/circulars) and [Notifications](https://www.incometaxindia.gov.in/notifications) landing pages loaded in web research. The landing pages exposed only their shell in the text view; no new dated instrument was verified.
- [CBIC-GST homepage](https://cbic-gst.gov.in/) loaded and displays a notice that ACES-GST services will be unavailable on **1 November 2026, 18:00–23:00 IST** for maintenance. This is an operational service notice, not a tax-law publication; it was excluded from the legal queue.
- [GST Council Press Release](https://gstcouncil.gov.in/press-release) and [What's New](https://gstcouncil.gov.in/what-s-new) both continue to show the 57th-meeting recommendations dated **8 October 2026** and the associated FAQ. Recommendations remain nonbinding until implemented by competent legal instruments. citeturn529212view2turn529212view4
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) direct open returned **HTTP 502 Bad Gateway**. Its indexed snippet still shows Circular 256/02/2026-GST dated 25 July 2026 and Circular 255/01/2026-GST dated 25 June 2026; no newer primary PDF was retrieved. citeturn295972search9
- eGazette direct retrieval was not attempted because the strict-TLS cooldown remains active until **1 November 2026, 03:35 UTC**. Existing Gazette 277559 candidate remains queued.
- No new substantive tax judgment surfaced in the current official-domain Supreme Court/ITAT/CESTAT/GSTAT search pass. CESTAT case-level search remains CAPTCHA-gated; no bypass was attempted.

## 2. Historical backfill research

The official India Code search result reconfirms:

- The Income-tax Act, 1961 is **Act 43 of 1961**.
- Enactment date: **13 September 1961**.
- General enforcement date: **1 April 1962**.
- India Code record: [Income-tax Act, 1961](https://www.indiacode.nic.in/handle/123456789/2435?col=123456789%2F1362&view_type=search). citeturn294217search0turn294217search2

This metadata is already present in the queued candidate indiancode-income-tax-act-1961-official-text-version-status-pending; no duplicate or metadata write was needed. The available official PDF contains later amendment footnotes, so it must not be treated as the original as-enacted 1961 text. Its exact consolidation cutoff and applicable reuse terms remain unresolved. No PDF binary was downloaded.

The existing CGST Act consolidated reference candidate remains separate from the as-enacted text and remains under reuse-terms review. No new historical candidate was added in this sweep.

## 3. Live manifest and tree reconciliation

| Metric | Live value |
|---|---:|
| Manifest records | 2700 |
| Downloaded records | 2699 |
| Pending records | 1 |
| PDF records | 2689 |
| Downloaded PDFs | 2688 |
| Declared PDF-path bytes | 1,806,789,270 |
| Downloaded PDF-path bytes | 1,805,967,402 |
| Total declared bytes | 1,812,055,070 |
| Queue entries / unique IDs | 274 / 274 |
| Recursive tree entries | 4015 |
| PDF paths | 2709 |

Path-level crosswalk:

- Missing manifest PDF paths: 0.
- Extra sample/fixture PDFs: 20.
- Unmanifested non-sample PDFs: 0.
- Tree truncated: no.

Current blob SHAs at start:

- Manifest: 6f59c0ef473d5221b5c6bc9a187a252580c5c631.
- Queue: 9047c92fd4a63a13aa3635269adcb5cb6220b85d.
- Source registry: d19408838a45884e7d19a67edf64d97195dd37f3.
- LATEST: 2fa008eae3512a31e46cde5cdbd8ed1c562aa40c.
- COVERAGE: ed8dae6ddcc10054a465d4084c8be0d9f5c7dba9.

## 4. Priority LFS pointer verification

| Document | Pointer size | OID matches manifest | Size matches manifest |
|---|---:|---|---|
| Notification 121/2026 | 421,278 bytes | yes | yes |
| DGIT(Systems) Notification 3 of 2026 | 929,515 bytes | yes | yes |
| Notification 137/2026 | 2,070,763 bytes | yes | yes |

Only pointer files were fetched. Underlying PDF payloads were not downloaded again. Notifications 121/2026 and DGIT(Systems) Notification 3 of 2026 were not requeued.

## 5. Collector telemetry

Latest stored manifest collector summary: **2026-10-31T19:25:15Z**.

- Attempts: 1.
- Failures: 1.
- New files: 0.
- Bytes downloaded: 0.
- Bytes archived: 0.
- Source cooldown skips: 56.
- Manual cooldown skips: 9.
- Permission skips: 28.
- Item retry cooldown skips: 111.

The single attempt was cbic-instruction-02-2026-gst-interim-measures-2026-10-30 against https://taxinformation.cbic.gov.in/view-pdf/1000592/ENG/Instructions; response was recorded as: not a PDF (missing %PDF- or bad content-type). It did not produce a valid PDF binary or first-page identity.

## 6. GitHub Actions

[Scheduled run #578](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41236827345) was created at **20:00:22 UTC on 31 October 2026** and concluded failure. Job 124642261258 reported zero visible steps; log retrieval returned **HTTP 404 BlobNotFound**. No downloader execution or runner-side source probes occurred. The exact startup cause is not exposed by available metadata.

The workflow YAML still declares hourly cron 21 * * * * UTC. The workflow-state endpoint was not directly verified. The separate NeuroTrom Tax-Law Hourly Updates automation remains enabled, hourly, with no end date.

## 7. Blockers and cooldowns

- eGazette strict-TLS cooldown through **2026-11-01 03:35 UTC**; no direct request made.
- www.incometaxindia.gov.in HTTP 403 cooldown through **2026-11-01 14:49 UTC**; no collector retry made.
- taxinformation.cbic.gov.in direct web open returned HTTP 502; existing per-item cooldowns respected.
- CESTAT case-level order search remains CAPTCHA-gated.
- No runner-side host connectivity evidence because the latest Actions job had no visible steps.

## 8. Historical coverage gaps

Coverage remains incomplete. Highest-value outstanding work:

1. Original as-enacted Income-tax Act 1961 and amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Central Finance Acts, Bills and memoranda by year, especially 1995–2014.
4. Post-2017 GST Acts, Rules and CBIC notifications/circulars/orders.
5. DTAA/TIEA treaties and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. Reconciliation of 278 archived-but-unindexed records.
9. Full-hash verification beyond 80 checked files (full_hash=false).

## Final delta

- New primary-verified official tax-law instruments: **0**.
- New queue candidates: **0**; queue remains **274**.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- Manifest: **2,700 records; 1,812,055,070 declared bytes**.
- Full tree/manifest path crosswalk: **passed**.
- Latest stored collector batch: **1 attempt / 1 failure / 0 files / 0 bytes**.
- Latest scheduled Actions run: **#578**, failure with no visible steps and unavailable logs.
- Main at start: 77ab2a0125fb84f386968931b23108c20f6b76f0.

No PDF binary or manifest document record was changed. Coverage remains incomplete.
