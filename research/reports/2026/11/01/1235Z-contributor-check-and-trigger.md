# 2026-11-01 12:35 UTC — Contributor access confirmation and manual ingest trigger

## Access
- Authenticated as harsh070104yadav-oss with write role on harshyadavv2456/NeuroTrom-legal.
- Confirmed collaborator status via list_repository_collaborators.

## Current archive state (from research/LATEST.md and live tree)
- ~2,700 downloaded records / ~2,689 PDFs totaling ~1.81 GB.
- Queue holds hundreds of candidates (historical + recent), many under cooldowns or permission holds.
- Workflow .github/workflows/ingest-official-pdfs.yml already includes hourly cron '21 * * * *' UTC plus workflow_dispatch and path-filtered push.

## Source connectivity from this environment
- egazette.gov.in: homepage loads in browser; direct PDF URLs time out or fail TLS local-issuer check in curl.
- www.incometaxindia.gov.in: HTTP 403 / Access Denied (consistent with active cooldown until ~14:49 UTC).
- sci.gov.in: homepage accessible.

## Action taken
- Triggered workflow_dispatch on ingest-official-pdfs.yml (ref: main). Run queued.
- No new PDF bytes claimed in this pass. Existing gaps (Finance Act 2025 full gazette text, consolidated Act 1961 as amended, certain notifications, SC/ITAT primary PDFs) remain pending source recovery.

## Next
- Monitor the triggered run logs for any new verified PDFs or continued blockers.
- Hourly schedule and separate automation remain enabled indefinitely.
- Continue distinguishing enacted Acts, Bills, highlights, commencement notifications, court viewer pages, and third-party copies.
- Never archive without %PDF- signature, verified final URL, path, bytes, and SHA-256.
