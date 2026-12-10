# Live status and manual workflow trigger — 9 November 2026 ~12:30 UTC

**Checked:** 2026-11-09 ~12:30 UTC (18:00 IST)
**Repository:** harshyadavv2456/NeuroTrom-legal (private)
**Authenticated collaborator:** harsh070104yadav-oss (write access confirmed)
**Main at check:** d50348faefa200d3291c35ad5148ed9dcd8c260f (or subsequent; tree recursive non-truncated previously ~4k entries)

## Current archive state (carried from 12:12Z audit, unchanged by intervening commits)

- **Manifest:** ~2,708 records; ~2,707 downloaded; ~1,816,515,074 declared bytes (~1.81 GB).
- **Queue:** 888 unique records; 338 direct PDF URLs; many candidate/historical pending.
- **PDFs in tree:** ~2,718 paths; majority LFS pointers; full payload audit incomplete.
- **Workflow:** `.github/workflows/ingest-official-pdfs.yml` active, cron `21 * * * *` UTC (hourly). Recent scheduled runs (e.g. #910) fail before visible steps / logs 404 BlobNotFound.
- **Manual trigger:** Successfully queued a new workflow_dispatch run on main at this checkpoint.

## Key constraints observed

- Never mark archived without actual PDF bytes, %PDF- signature, verified final/source URL, repository path, byte count and SHA-256.
- Distinguish enacted Acts, Bills, highlights, commencement notifications, court viewer pages, third-party copies.
- Historical gaps remain (ITA 1961 originals/amendments, Finance Acts 2009-2014, Rules, GST corpus, full case law, treaties, etc.).
- DNS/TLS blockers on runners for some official hosts treated as transient.
- Automation remains enabled indefinitely.

## Next

- Monitor the triggered run for actual discovery/ingestion progress.
- Continue expanding historical queue via authorized scripts when runner succeeds.
- Do not claim new media until verified bytes are committed.

No new PDF success claimed this turn. Coverage incomplete.
