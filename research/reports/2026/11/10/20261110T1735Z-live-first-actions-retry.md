# Live-first source and Actions retry — 10 November 2026, 23:05 IST (17:35 UTC)

## Summary
- **New in-scope official releases / new queue IDs / new substantive tax decision bodies / new verified PDFs / actual LFS bytes:** 0 / 0 / 0 / 0 / 0.
- Triggered workflow run #916 (ID 42866405502) via workflow_dispatch. It completed in ~4 seconds with conclusion **failure** before any runner allocation or job steps (consistent with prior runs #915, #914).
- No ingestion occurred. No new PDF bytes obtained or archived this pass.
- Official sources continue to exhibit access restrictions: eGazette TLS/issuer issues and 404 on previously indexed Finance Act 2025 Gazette path; Income Tax Department returns 403 Access Denied on document downloads from this environment; other portals previously noted as timing out or on cooldown.
- Repository state at check: main SHA 5b1999673215d98334ed37437d6cbe1c80ab2244. Manifest claims ~2,708 records / ~1.8 GB declared; queue ~890 records. These are not re-verified full payload hashes this pass.
- Highest-value gaps remain unchanged: as-enacted Income-tax Act 1961 + full amendment history; Income-tax Act 2025 + commencement/version history; Finance Acts 2009–2014; complete Rules; original GST Acts and CBIC series; treaty texts; substantive court/tribunal decisions; full LFS payload audit.
- Distinctions preserved: enacted Acts vs Bills vs explanatory Highlights vs commencement notifications vs listing/viewer pages vs third-party copies.

## Actions
- Run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42866405502
- Status: completed / failure (instant, pre-runner).
- Hourly cron remains active in `.github/workflows/ingest-official-pdfs.yml` (`21 * * * *` UTC).

## Next
Retry later when runner allocation succeeds. Do not mark any item archived without verified PDF bytes, %PDF- signature, source URL, path, byte count and SHA-256.
