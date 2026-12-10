# NeuroTrom live reconciliation follow-up — 2026-10-24 10:20 UTC

## Live repository state
- Main at start: `40659cdaa09274808b17986f9755409f41b90415`; tree `0d524b5855d1c9eb5042ac154520ce417d9cebea`.
- Queue blob `c3f9015dc6e48f735fa0cd381692b523cf2a3f80`, 99 candidates, updated 2026-10-24T10:14:10Z.
- Manifest blob `15c81866e18f80c08d5ad3454ec2b7ec25eb7846`: 2576 records, 2565 PDF paths, 1711730865 declared PDF bytes, 1716996665 total declared bytes.
- All manifest PDF paths exist in the current tree. Twenty unmanifested PDFs are synthetic samples under `samples/**`.

## Latest live manifest summary
The current summary at 2026-10-24T10:14:16Z records 0 attempts, 0 new files, 0 bytes, 0 failures, 48 source-cooldown skips and 48 item-retry skips. This is a cooldown-only no-progress refresh, not new ingestion.

## Regression fix validation
Commit `3c7cb54e8866ef910f12afe88880cdc5d4d1e851` added exact-URL exclusions for three GST Council recruitment PDFs whose official first pages were inspected. The inaccessible fourth candidate remains pending. Validation [run #67](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/40084957337) passed: 138 tests run, 27 skipped, zero failures. Python compilation, temporary official index construction, controller tests, URL-filter/SQLite FTS5 smoke tests and whitespace checks all passed.

## Scheduled collector
The workflow remains configured at `17 * * * *` UTC. No scheduled collector run appeared after 10:17Z by 10:20:30Z. The latest observed scheduled run remains #352, which failed during a concurrent manifest rebase. Run #359 was manual and is not counted as scheduled execution.

No new tax-law PDFs were verified in this follow-up and no LFS bytes were added. Coverage remains incomplete.
