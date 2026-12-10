# Live-first checkpoint — 6 November 2026, 16:05 IST (10:35 UTC)

**Checked:** 6 November 2026, 16:05 IST / 10:35 UTC  
**Previous live checkpoint:** 6 November 2026, 15:41 IST / 10:11:42 UTC  
**Repository:** `harshyadavv2456/NeuroTrom-legal`

## Executive result

Triggered a new ingestion workflow run by committing a comment update to `.github/workflows/ingest-official-pdfs.yml`. This should queue a fresh Actions execution to continue official PDF retrieval, subject to existing cooldowns and identity checks.

No new verified PDF binaries were archived in this documentation pass. Coverage remains incomplete for high-value historical and current instruments.

- New verified PDF binaries: 0
- Actual new LFS payload bytes: 0
- Queue/manifest counts unchanged from prior checkpoint (450 queue / 2,706 manifest)

## 1. Trigger action

Committed SHA `be5c7c5229a3cb3cf7c2cfa0df769a9ff37c51e7` adding a trigger comment to the workflow YAML. The push on the watched path should initiate a new `push` or subsequent schedule/`workflow_dispatch` equivalent run.

## 2. Known high-value gaps (still open)

- Income-tax Act, 2025 (No. 30 of 2025, Gazette CG-DL-E-22082025-265620): official eGazette URL `https://egazette.gov.in/WriteReadData/2025/265620.pdf` confirmed in search indexing; direct sandbox retrieval blocked by TLS issuer certificate issue. Runner may succeed under its cert environment.
- Finance Act, 2025 (Act No. 7 of 2025, CG-DL-E-29032025-262125): `https://egazette.gov.in/WriteReadData/2025/262125.pdf` previously URLError/DNS in runner; remains queued or candidate.
- Notification No. 141/2026 (S.O. 6016(E)): identity resolved; binary pending cooldown until 2026-11-07 08:46:29 UTC.
- Original/as-enacted Income-tax Act, 1961 and full amendment history; India Code extracts incomplete.
- Other gaps: GST Acts, CBIC instruments, DTAAs, forms/schemas, substantive judgments, full LFS reconciliation.

## 3. Next expected progress

Monitor the newly triggered Actions run for any new verified downloads once cooldowns allow. Hourly schedule (`21 * * * *` UTC) remains active. No user manual retrieval required.

## 4. Repository references

- Trigger commit: `be5c7c5229a3cb3cf7c2cfa0df769a9ff37c51e7`
- Prior main/tree: as recorded in 101142Z report
