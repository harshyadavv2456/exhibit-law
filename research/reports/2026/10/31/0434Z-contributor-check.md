## Contributor checkpoint — 31 October 2026, ~10:04 IST (2026-10-31T04:34Z)

Authenticated as harsh070104yadav-oss (contributor, write access confirmed).

- Triggered fresh `workflow_dispatch` of ingest-official-pdfs.yml on main (HTTP 204, run queued).
- Recent completed runs (#548–#552) all concluded failure in ~4–5 seconds; consistent with failure before visible job steps / runner assignment (logs previously 404 BlobNotFound).
- Live tree SHA at check: ed1a718890a11c6e84f77746c2924d125c56c122; ~3998+ entries, 2709 PDF paths.
- Manifest remains large (~5.1 MB); carried-forward counts ~2700 records / ~2689 PDFs / ~1.81 GB declared.
- Queue ~261 unique candidates. No new verified PDF bytes archived in this pass. No LFS media committed by this orchestration.
- Known blockers (transient / source-side): eGazette strict TLS verification failures; incometaxindia.gov.in 403/WAF; various 404/502 on specific Gazette and CBIC endpoints. Treat as transient; continue official-source-only retries. No TLS bypass.
- Hourly cron remains active: `21 * * * *` UTC in .github/workflows/ingest-official-pdfs.yml. Separate ChatGPT automation remains enabled indefinitely.
- Historical coverage still incomplete (Income-tax Act original/amendments, Finance Acts series, full GST/CBIC, treaties, bulk SC/ITAT/HC case law, forms/schemas, etc.). 278+ unindexed records noted previously.
- Distinctions preserved: enacted Acts ≠ Bills ≠ explanatory Highlights ≠ commencement notifications ≠ circulars/corrigenda ≠ guidance notes ≠ court judgments/orders. Never mark archived without actual %PDF- bytes, verified final/source URL, repository path, byte count and SHA-256.
- Next: monitor the newly queued run; retry official downloads when runner recovers; expand queue via discovery scripts on successful runs. Do not claim commits of media without verification.

No user-manual retrieval requested or performed.
