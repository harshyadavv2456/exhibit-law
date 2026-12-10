# Finance Act, 2025 — official Gazette archive reconciliation

**Correction published:** 5 November 2026, 06:07 UTC

## Current archive status

The Finance Act, 2025 (Act No. 7 of 2025) is **already present in the repository's Git LFS archive**. It was not a new download in the 5 November 05:35 UTC workflow run.

- Official Gazette URL: https://egazette.gov.in/WriteReadData/2025/262125.pdf
- Gazette ID: CG-DL-E-29032025-262125
- Publication/assent: 29 March 2025
- Repository path: `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf`
- Actual payload size: 1,280,178 bytes
- SHA-256: `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`
- LFS pointer blob size: 132 bytes
- LFS pointer OID and declared payload size match the manifest SHA-256 and 1,280,178-byte payload.
- The live manifest records `status=downloaded`, `archived_at_utc=2026-10-24T18:18:28Z`, and first-page identity verification.
- The source registry records a strict-TLS materialized-binary audit at `2026-10-24T18:36:26Z`.
- The manifest's later media audit is dated `2026-11-01T23:17:11Z`.

## Independent re-verification in Actions #712

[GitHub Actions #712](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41974992285) ran on 5 November 2026. Its priority-LFS audit explicitly reported:

- Path: `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf`
- Bytes: 1,280,178
- SHA-256: `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`
- First-page identity: Finance Act, 2025 (Act No. 7 of 2025), enacted Gazette Act
- Method: LFS materialization plus parsed first-page identity

This was a re-verification of existing media, not a new source download or LFS upload.

## Correction to the 5 November sandbox report

The separate 05:34 UTC sandbox report stated that its repeat retrieval used `-k`. That attempt is noncompliant and is explicitly rejected as verification evidence. It did not modify the repository or LFS object.

It does **not** invalidate the earlier strict-TLS archive verification recorded on 24 October or the subsequent LFS materialization audits. The 11:05 IST entry in `research/LATEST.md` saying the PDF was “not yet committed to LFS” was therefore incorrect and is superseded by this correction.

## Official Income Tax Department alternate

An official government-hosted alternate PDF was located:

https://incometaxindia.gov.in/Documents/Act/Finance-Act-2025.pdf

The official PDF text view's first page matches Gazette ID CG-DL-E-29032025-262125, identifies THE FINANCE ACT, 2025, No. 7 of 2025, and records assent/publication on 29 March 2025. Section 1(2) states that sections 2–91, 104–120, 125 and 136 generally commence on 1 April 2025; sections 121–124 and 126–134 commence on dates appointed by notification.

This alternate has **not** been binary-downloaded or runner-TLS-verified. The Department's official disclaimer states that commercial use of website content is prohibited without written permission. Its separate e-Filing copyright policy permits accurate reproduction with source acknowledgement but excludes third-party material. The applicable reuse position for this alternate and NeuroTrom's commercial archive/training use is not conclusively cleared. It remains a metadata-only source lead; do not retrieve or reproduce this alternate until written permission or an applicable licence is documented.

## Current legal treatment

The Act is enacted legislation, not the Finance Bill and not the Department's explanatory Highlights PDF. Do not assign one commencement date to the entire Act. The separate commencement notification(s) must be retained and mapped to the specific provisions they appoint.

**No new PDF bytes were added in Actions #712.** The existing LFS object remains intact and was independently reverified.
