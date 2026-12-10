# Actions runner allocation diagnostic — 9 November 2026, 04:36 UTC

## Summary

Triggered multiple workflow_dispatch runs for both the main `ingest-official-pdfs.yml` and a minimal test workflow. All completed with conclusion `failure` within 2–5 seconds of start, with job-log retrieval returning HTTP 404 BlobNotFound.

This matches the pattern observed in prior checkpoints (runs #898–#904). No steps became visible; no collector execution occurred.

## Test performed

- Created temporary `.github/workflows/test-runner.yml` with a single `echo` step on `ubuntu-latest`.
- Dispatched it: run https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42562695578 (conclusion failure, ~5 s).
- Dispatched main workflow: run https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42562648393 (same immediate failure).
- Removed the temporary test workflow.

## Interpretation

GitHub-hosted runner allocation is currently not succeeding for this repository/account. Possible causes include exhausted Actions minutes, account/organization restrictions, or a transient platform issue. No change was made to the hourly schedule (`cron: '21 * * * *'` UTC) or to the collector logic.

## Current archive state (unchanged by this check)

- Manifest: ~2,708 records, ~1.816 GB declared PDF bytes.
- Queue: 886 unique candidates.
- Workflow YAML remains configured for hourly schedule + workflow_dispatch + push-on-relevant-paths.

Historical coverage remains incomplete. Next successful runner allocation is required before further media ingestion can proceed.
