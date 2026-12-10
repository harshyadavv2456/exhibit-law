## NeuroTrom Collector Status — 2026-10-30T04:34Z

Live repo check via authenticated GitHub access (contributor account harsh070104yadav-oss).

- Current main SHA: 32da4416dcca4be266d578f22fcc8345516aa2cb
- Manifest: ~2696 records, 2695 downloaded, ~180 MB PDF bytes declared/downloaded. Path crosswalk clean.
- Queue: 227 unique candidates pending.
- Workflow: ingest-official-pdfs.yml has schedule cron '21 * * * *' UTC (hourly). Recent Actions runs failing before steps (runner ID 0, logs 404 BlobNotFound).
- Coverage incomplete for full historical Acts (IT 1961 original + amendments, IT 2025, Rules, all Finance Acts, full GST corpus, treaties, forms, substantive case law).
- Direct official PDF retrieval from this environment blocked by SSL issuer issues (egazette), 403 (incometaxindia), timeouts.
- No new verified PDFs archived in this check. Do not mark any as archived without full %PDF, SHA-256, path, bytes.

Next: Actions should continue hourly. Priority remains official primary sources only.
