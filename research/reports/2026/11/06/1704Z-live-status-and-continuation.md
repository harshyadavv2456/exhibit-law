## Live-first checkpoint — 6 November 2026, 17:04 IST (11:34 UTC)

- Fresh check on live main (tree from prior SHA). Finance Act 2025 enacted Gazette (Act No. 7 of 2025, CG-DL-E-29032025-262125) is already archived at `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf` (1,280,178 bytes, SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`).
- Income-tax Act, 2025 (Act No. 30 of 2025, CG-DL-E-22082025-265620) is already archived at `documents/official/income-tax/2025/income-tax-act-2025-original-gazette-7acfb16fd7f3.pdf` (6,428,678 bytes, SHA-256 `7acfb16fd7f3db8b4f85fc532b6d6924478ef86fa2e5b7683d282f8825f8017c`).
- Manifest holds ~2,706 records (~1.816 GB declared); queue ~450 unique IDs. Hourly workflow `.github/workflows/ingest-official-pdfs.yml` schedule `21 * * * *` UTC remains enabled.
- No new unrepresented official tax-law PDFs identified in this pass. Historical backfill (original 1961 Act history, year-wise Finance Acts, GST originals, DTAAs, full court/tribunal corpus, LFS audit) remains open and is handled by the existing discovery scripts on each hourly run.
- Do not mark any item archived without verified %PDF- signature, bytes, SHA-256, and LFS pointer match. Distinctions between enacted Acts, Bills, notifications, consolidations, and third-party copies are preserved.
- Automation remains enabled indefinitely for continuous past and new official retrieval. Next Actions run will continue queue processing subject to cooldowns and identity checks.
