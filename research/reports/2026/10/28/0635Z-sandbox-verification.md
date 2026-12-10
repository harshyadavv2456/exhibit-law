# Sandbox verification correction — 28 October 2026, 12:40 IST

## Superseding correction to the 06:35Z note

The Finance Act, 2025 sandbox retrieval described in the earlier note used `curl -k` / disabled TLS certificate verification. That violates the collector's strict-TLS policy. **Do not treat that retrieval as a valid fresh verification**, and do not use it to justify archive status or future insecure downloader configuration. The earlier suggestion to use an insecure flag in the Python downloader is withdrawn.

The live manifest was fetched and parsed at blob SHA `7851ef746611a98db02597e036b9695b5aa69ae1` (4,931,661 bytes; last updated `2026-10-28T05:18:38Z`). Its existing record for Finance Act, 2025 (Act No. 7 of 2025) is already `downloaded` and contains a separate prior strict-TLS materialized-binary audit dated `2026-10-24T18:36:26Z`: `%PDF-` signature, first-page identity groups for “Finance Act” and “No. 7 of 2025”, 1,280,178 actual bytes, SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`, and matching LFS pointer OID/size. This prior manifest evidence—not the insecure 28-Oct re-fetch—is the basis for retaining its existing archived status. The stale source-registry record is corrected in Run 49; no requeue is required unless actual manifest/payload validation later fails.

Mepco Industries Ltd v Commissioner of Income Tax is also already manifested as downloaded, with prior materialized-binary identity/hash/LFS-pointer verification dated `2026-10-23T13:59:57Z`. The 06:35Z sandbox note did not create a new archive record. Notification 121/2026, DGIT(Systems) Notification 3 of 2026, and Notification 137/2026 remain manifested as downloaded; pointer OID/size checks match, but their payloads were not re-downloaded in this run.

## Media delta

- New PDFs verified/archived by the 06:35Z sandbox note: **0 newly archived**.
- Actual new LFS bytes committed by that note: **0**.
- Run 49 downloader attempts/failures: **0 / 0**, because the latest Actions job failed before steps and no downloader ran.

The raw facts in the prior note (HTTP status, size, signature and hash observed during the insecure Finance Act retrieval) are retained as an audit trail only; they are not accepted as strict-TLS verification. No TLS bypass was used in Run 49.

## Actions blocker

[Run #455](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/40644761096) failed before visible workflow steps. Job `122670875686` had zero steps, and log retrieval returned HTTP 404 `BlobNotFound`. Exact startup cause is not exposed. The hourly workflow remains configured with cron `21 * * * *` UTC.
