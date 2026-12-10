# NeuroTrom — Actions retry status, 26-Nov-2026 17:38 IST

Following the live-first source-resolution checkpoint, the latest scheduled ingestion run was re-fetched through the authenticated GitHub Actions API.

- Workflow run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45793910458 (run #1020)
- Scheduled attempt 1: completed failure, no step list.
- A normal authenticated retry of failed jobs was requested. Attempt 2 started at 12:11:20Z and was marked completed failure by 12:11:25Z.
- Job `download-and-commit` returned `steps: null`; no runner assignment or executable step was exposed. The failure occurred before collector execution. The exact platform startup cause is not available from the returned job/run metadata.
- Therefore this retry produced no observed collector attempts, no document-level download failure count, no PDF verification, no LFS payload transfer, and no post-run queue/manifest mutation.
- No further retry was initiated in this checkpoint. The hourly workflow remains enabled in the live workflow configuration.

Main after the source-resolution report commit: `2dde981797c0fd1c5c4492b20b4139187927b349`. The workflow head for run #1020 remains the earlier `7971e6aa2dece8418a845157b8fd869734518112`; it did not include this report-only commit.
