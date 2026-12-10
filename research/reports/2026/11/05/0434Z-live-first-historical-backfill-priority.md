# Live-first collector update — 5 November 2026, 10:04 IST / 04:34Z

## Status

Continuation of end-to-end NeuroTrom AI Tax-Law Collector. Authenticated as contributor harsh070104yadav-oss.

### Current verified archive state (from latest committed summaries + Actions)

- Queue: **382** unique records (253 with PDF URLs, 129 without). Blob SHA 766f95a39f9a6cc3b15121ece52097c4651d8f3e.
- Manifest: **2,704** records, **2,703** downloaded, **1** pending, **1,814,974,366** declared bytes. Blob SHA 21dbed3f4cefc2550f903896658f7578996fa3e9.
- Priority LFS verification continues to pass on existing payloads (recent runs: 30 priority PDFs / 34,807,855 bytes reverified, zero media failures).
- Workflow `.github/workflows/ingest-official-pdfs.yml` (SHA a22d9ce90950876d916e6e5de9695d65ccb3a2fa) already includes hourly cron `21 * * * *` UTC + workflow_dispatch + push-on-relevant-paths. Concurrency group prevents overlapping writers. Recent runs (#705 schedule success, #709 manual success, #708 failure on single retrieval).

### Historical backfill priority (past till date)

Highest-value incomplete families remain:

1. Original Income-tax Act, 1961 as enacted and successive amendment histories (Finance Acts year-wise).
2. Income-tax Act, 2025 (new principal Act) and Rules 1962 / 2026.
3. Full year-wise Finance Acts, Bills, Memoranda, explanatory Notes.
4. Original GST Acts (CGST, IGST, UTGST, GST Compensation) and post-2017 amendments.
5. CBIC circulars, instructions, orders, notifications (year-wise).
6. DTAA / treaty protocols and related notifications.
7. Annual ITR forms, schemas, validation rules, guidance notes.
8. Substantive court and tribunal decisions (Supreme Court, High Courts, ITAT, GSTAT, CESTAT) where official PDF is available and reproduction is permitted.
9. Commencement notifications, corrigenda, practice notes.

Six 2009–2013 Finance Bill / direct-tax components remain rights-held (permission_granted=false, terms_review_pending). GST Council documents require prior permission under Copyright Policy; do not treat legacy labels as authorization.

### Live discovery (this interval)

- No new primary-verified tax-law instruments or individually verified substantive tax judgments identified in the latest official sweeps (Income Tax Latest News still 03-Nov Notification 139/2026; CBIC latest batch 28-Oct; GST Council 57th meeting recommendations 08-Oct non-binding until implemented).
- Notification 139/2026 (G.S.R. 961(E), 30-Oct-2026, Rule 189A / Form 112A) remains queued, not archived. Separate binary verification record exists (320,031 bytes, SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a). Next eligible retry 05-Nov 10:33:31 UTC.
- Pending manifest item: Titanium Dioxide Gazette 277401 (identity verification pending).
- GSTAT TLS handshake failures, DGTR timeouts, ITD headless empty responses, and source cooldowns continue. No TLS weakening or CAPTCHA bypass.

### Rules preserved

- Never mark archived without actual PDF bytes, %PDF- signature, verified final/source URL, repository path, byte count and SHA-256.
- Distinguish enacted Acts, introduced Bills, explanatory summaries, commencement notifications, official court listing/viewer pages, and third-party copies.
- Do not claim commits for blocked operations. Do not ask user to retrieve files.
- Hourly automation remains enabled indefinitely unless explicitly stopped.

Media delta this checkpoint: **0** newly verified PDFs; **0** actual new LFS bytes.

Historical subject/year coverage and full LFS pointer/payload/hash/manifest reconciliation remain incomplete. Continue priority historical backfill on next eligible runs.
