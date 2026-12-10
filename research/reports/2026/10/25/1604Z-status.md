## Status checkpoint — 2026-10-25T16:04:00 IST (10:34 UTC)

- Authenticated GitHub identity: harsh070104yadav-oss (write collaborator on harshyadavv2456/NeuroTrom-legal).
- Live main SHA at check: 2185a8321dab34e54be1c7966b5020b302e7e1c6 (Autopilot commit 2026-10-25T10:17:20Z).
- Manifest: ~2666 records; 2655 PDF paths; ~1.79 GB declared PDF bytes. Path reconciliation clean (0 missing, 0 unmanifested non-sample).
- Queue: 120 candidates.
- Hourly workflow: `.github/workflows/ingest-official-pdfs.yml` cron `21 * * * *` UTC active; also workflow_dispatch and push triggers.
- Recent Actions runs have been failing before runner assignment (runner ID 0, logs unavailable); Autopilot commits are still advancing the archive.
- Persistent blockers: egazette.gov.in DNS/resolution failures from runner and some environments; incometaxindia.gov.in Access Denied / HTTP 403 from certain IPs; India Code timeouts; some SC direct PDF endpoints unresolved.
- Finance Act 2025 enacted Gazette (CG-DL-E-29032025-262125, https://egazette.gov.in/WriteReadData/2025/262125.pdf) remains queued for strict-TLS recheck; existing LFS pointer present but not fully accepted under current verification policy.
- Highlights PDF already archived (explanatory only, not the Act).
- Mepco Industries SC judgment (C.A. 8694/2012) archived and verified in prior Actions run.
- Coverage incomplete for full historical consolidated Income-tax Act 1961 as amended, all prior Finance Acts/Bills, Rules corrigenda, complete GST corpus, and comprehensive case-law archive.

Automation remains enabled. Continue discovery and queue processing on next successful runner. Do not mark any document archived without verified %PDF- bytes, final URL, path, byte count and SHA-256.
