# NeuroTrom Tax-Law Collector — 1 November 2026, 18:03 UTC audit

## Result
No new unrepresented primary-verified official tax-law publication, queue ID, PDF or LFS byte was added in this audit.

Manifest 2703 records (2702 downloaded, 1 pending), 2692 PDFs, 1,809,049,686 declared PDF bytes, 1,808,227,818 downloaded PDF bytes; queue 305; tree 4036 entries/2712 PDF paths, 0 missing, 20 extra paths.

## Actions and media
- [Scheduled Actions #610](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41311572343): 1 attempt, 1 verified Gazette PDF (277559), 1,294,625 actual LFS bytes uploaded, 0 failed attempts; 27 priority LFS payloads verified.
- [Manual Actions #612](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41327085566): 0 attempts, 0 PDFs, 0 LFS bytes, 0 failed attempts; 238 permission skips, 11 item cooldown skips; 27 priority LFS payloads verified, 0 failures.
- Gazette 277559: manifest and LFS pointer match; Actions #610 confirms the actual 1,294,625-byte LFS upload. Verification is Gazette-issue level; constituent Notifications 55/2026 and 56/2026 are not separately mapped.
- Gazette 277530: manifest records 734252 bytes and SHA-256 `83b4c7554efde3453725784cdffe5277833ada14cf7e98263e01fd89eb4615c7`; pointer OID and size match. Its first-page flag is true. It was added by Autopilot commit [40d4e4c](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/40d4e4c4a91133322ce3427e94b99e0d9120a262), not by Actions #612. The authoritative Actions priority-LFS audit had not included it; this checkpoint adds it. Exact Customs instrument identity remains pending.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and were included in the priority LFS checks.

## Official-source findings
- Income Tax latest news: latest dated entry 27 October; Notification 137/2026 already represented. FADS FAQ/manual pages are HTML, with no static Form 3 PDF. [Income Tax latest news](https://www.incometax.gov.in/iec/foportal/latest-news).
- CBIC latest visible circulars: 256/02/2026-GST and 255/01/2026-GST. Circulars 257–264 remain secondary leads; official binary retrieval is blocked by strict-TLS issuer failure/cooldown. [CBIC portal](https://taxinformation.cbic.gov.in/).
- GST Council latest visible release: 57th-meeting recommendations dated 8 October; nonbinding until implemented by operative instruments. [GST Council](https://gstcouncil.gov.in/press-release).
- Supreme Court/ITAT tax-order leads remain queued; no new case-specific PDF verified. CESTAT search is CAPTCHA-gated; GSTAT endpoint previously returned 502/timeout.

## Rights and blockers
- ECCS Advisory 12 is already in the manifest (399662 bytes; SHA-256 `2cd795255cb39cbde3313cf44dbdb7541af9ac77f9f86418ca4aab2a3428d823`). Official policy allows direct linking but requires prior email permission for reproduction. No grant is recorded; source registry now records a rights hold. [ECCS policy](https://courier.cbic.gov.in/website-policy.jsp).
- Income Tax e-Filing copyright permits accurate reproduction with attribution, excluding third-party material; separate hyperlinking policy requires prior permission for external links to the portal. [Official website policies](https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies).
- CBIC Tax Information Portal: SSL missing local issuer; cooldown to 2 November 01:17:20Z.
- Recent eGazette item cooldowns: 2 November 03:36:44Z–03:38:06Z. MEA items: 24-hour cooldown to 23:18:44Z–23:18:45Z on 1 November, plus terms review.
- Income Tax India HTTP 403 cooldown expired at 14:49Z; no post-expiry runner probe. No TLS or CAPTCHA bypass and no third-party mirror was used.

## Pipeline changes
- Added Gazette 277530 and 277559 to priority LFS materialization and first-page verification with two-part issue-level identity groups. Constituent instrument mapping remains explicitly pending.
- Added four FADS HTML pages to live-first portal seeds and increased page budget from 30 to 36.
- Added regression tests and wired the priority-LFS test into the workflow.
- Updated 11 queued items with exact 24-hour next-eligible retry timestamps.
- Refreshed source registry, rights hold, LATEST, COVERAGE and backfill checkpoints.
- Manifest and PDF media were not changed. No PDF bytes were written through the GitHub Contents API.

## Historical gaps
Income-tax Act 1961 and amendment chain; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills; post-2017 GST Acts/Rules/instruments; DTAA/TIEA protocols; annual forms/schemas/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; 278 archived-but-unindexed records; full LFS hash audit. No subject/year catalogue is complete.
