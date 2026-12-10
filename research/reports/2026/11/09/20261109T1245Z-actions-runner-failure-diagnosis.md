# Actions runner failure diagnosis — 9 November 2026 ~12:45 UTC

**Triggered:** workflow_dispatch of ingest-official-pdfs.yml by harsh070104yadav-oss
**Run:** #911, ID 42618455482, https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42618455482
**Created:** 2026-11-09T12:36:43Z
**Completed:** 2026-11-09T12:36:48Z (failure in ~5s)
**Job:** download-and-commit ID 129164142422, completed 2026-11-09T12:36:47Z, conclusion failure, labels ubuntu-latest
**Steps exposed:** none (zero steps)
**Logs:** HTTP 404 BlobNotFound on job log fetch

## Diagnosis

Pattern matches known GitHub Actions infrastructure/orchestration failures on private repositories (jobs fail before "Set up job", no runner assigned, no log blob created). Common causes reported in GitHub community:
- Private repo Actions minutes quota exhausted and spending limit $0 (default on free plans).
- Transient runner provisioning / log-store handoff failure.
- Account or repository Actions policy restrictions.

YAML itself is valid and unchanged (cron `21 * * * *` present, workflow state active). Recent scheduled runs exhibit identical zero-step / BlobNotFound behavior.

## Impact

No discovery, queue expansion, PDF download, validation, or LFS commit occurred on the runner. Archive state remains as previously audited (~2.7k downloaded records, ~1.81 GB declared, 888 queue items, historical gaps open).

## Recommendations (non-bypass)

- Owner should check Settings → Billing and plans → Actions usage / spending limit for the private repository owner account.
- Re-run after quota/spending adjustment or during non-peak if transient.
- Local macOS LaunchAgent path (if configured) remains available as alternative; do not disable GitHub schedule.
- Continue distinguishing official sources; no unverified media claimed.

Automation remains enabled. Next hourly scheduled attempt at :21 UTC.
