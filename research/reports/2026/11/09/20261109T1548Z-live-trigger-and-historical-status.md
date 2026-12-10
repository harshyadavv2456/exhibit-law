# Live trigger and historical status — 9 November 2026, 15:48 UTC

- Authenticated as collaborator harsh070104yadav-oss on private repo.
- Manual workflow_dispatch of ingest-official-pdfs.yml queued successfully.
- Current archive (carried from latest LATEST.md): manifest ~2,708 records / ~2,707 downloaded / ~1.81 GB declared; queue 888 unique (338 with direct PDF URLs, 582 historical-backfill priority); tree ~4,279 entries.
- Recent scheduled and manual runs (#910, #911) failed before visible steps (0 steps, log BlobNotFound), consistent with private-repo Actions provisioning or billing-quota limits. No new PDF bytes from those runs.
- Historical gaps remain: original as-enacted Income-tax Act 1961 Gazette, Finance Acts/Bills/memoranda 2009–2014 (some explanatory notes and Bill chapters queued; original enacted binaries pending), Income-tax Rules full set, GST Acts/Rules/CBIC full corpus, treaties, substantive SC/HC/ITAT/CESTAT/GSTAT decisions.
- India Code consolidated Income-tax Act 1961 PDF is indexed; direct download in this environment returned HTTP 504.
- eGazette and some other official hosts show DNS/timeout issues in current execution environment; treat as transient.
- Automation remains enabled with hourly cron `21 * * * *` UTC. No commits claimed beyond this report. Coverage incomplete; no archive marked without verified %PDF- bytes, final URL, path, bytes and SHA-256.
- Distinctions preserved: enacted Acts vs Bills vs explanatory summaries vs notifications vs court listing pages vs third-party copies.
