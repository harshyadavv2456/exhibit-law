# NeuroTrom AI Tax-Law Collector — 0935Z status

**Timestamp:** 2026-10-24T09:35Z (approx)

## Live verification

- Authenticated contributor access confirmed (harsh070104yadav-oss).
- Recursive tree at snapshot SHA `d4b4f09301f3a4a225a0c4610ab391fd95fae49b`.
- Manifest remains large (prior audit: 2,576 records / 2,565 PDF paths / ~1.71e9 declared PDF bytes).
- Queue: ~99 candidates (historical backfill + new-release priority).
- Hourly cron remains `17 * * * *` UTC in `.github/workflows/ingest-official-pdfs.yml`.
- Latest Actions runs: #358 (failure after committing 3 historical CBIC advisories / 4.3 MB LFS), earlier successes exist.

## Independent check

- Supreme Court Mepco Industries Ltd judgment PDF at official API URL returned HTTP 200, 291,369 bytes, begins `%PDF-1.7`, SHA-256 `2249d4a0fa71f9b87a34aeec8a2cba17e81d6a861f94263965a7925c19b8ee43`.
- This matches the already-archived path `documents/official/case-law/2026/mepco-industries-ltd-v-cit-2026-10-07-2249d4a0fa71.pdf` listed in the workflow priority set. No new commit required for it.

## Blockers (unchanged)

- eGazette.gov.in DNS/HTTP failure in this environment (HTTP 000).
- incometaxindia.gov.in often 403; taxinformation.cbic.gov.in TLS chain issues.
- Some queue items have source or per-item cooldowns.
- Archive remains incomplete; historical Acts, full circular series, all case law, etc. still being backfilled via the scheduled workflow.

## Next

Continue automated hourly ingestion. Do not mark items archived without verified PDF bytes, signature, source URL, path, size and SHA-256.

**Collection of past documents is ongoing via the established GitHub Actions pipeline; full historical completeness is not yet claimed.**
