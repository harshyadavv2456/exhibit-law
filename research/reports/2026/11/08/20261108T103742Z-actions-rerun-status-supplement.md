# Actions retry status supplement — 8 November 2026, 10:37:42 UTC

This supplements the 10:31:47Z live-first release-sweep report. No new release sweep or media ingestion was performed in this short status check.

## Latest ingestion workflow attempts

Two later manual-dispatch runs appeared after the 10:31 report:
- [Run #874](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42472039947), created 10:35:01Z: failed before steps; job 128704850620 has an empty step list; log retrieval returns 404 `BlobNotFound`.
- [Run #875](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42472055741), created 10:35:13Z: failed before steps; job 128704902142 has an empty step list; log retrieval returns 404 `BlobNotFound`.

Run #873 attempt 2 also failed before steps as recorded in the 10:31 report. These are workflow/runner failures, not collector download attempts. The collector executed in none of these three attempts. No runner-side host test occurred.

The latest scheduled event still visible in the inspected run history is #868 at 06:12:58Z; later listed attempts are manual dispatches. The workflow YAML continues to declare `21 * * * *` UTC. The separate hourly automation remains active.

## Live-state confirmation

The current main SHA before this supplement is `f361211bd77692e0a083f081dffffc9558052d0b`. The queue and manifest are unchanged from the 10:31 checkpoint:
- Queue: 885 unique records, 0 duplicates.
- Manifest: 2,708 records; 2,707 downloaded-status; 1 pending identity; 2,697 PDF records; 1,816,515,074 declared bytes.
- New verified PDFs since the 10:31 checkpoint: 0.
- Actual LFS bytes uploaded since the 10:31 checkpoint: 0.

Do not interpret these failed pre-step runs as successful or as collector attempts. Keep the scheduled monitoring enabled and continue read-only source discovery while waiting for a runner-backed execution.
