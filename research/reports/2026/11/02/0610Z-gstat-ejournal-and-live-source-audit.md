# GSTAT E-Journal discovery and live collector audit — 2 November 2026, 06:10 UTC

## Scope and result

This audit re-fetched the live main tree, download queue and manifest before making any changes. It checked current official Income Tax, CBIC, GST Council, Gazette, GSTAT, ITAT and court discovery sources, then reconciled one GSTAT listing-date conflict and added a metadata-only historical case-law source candidate.

- New primary-verified tax-law instruments: **0**.
- New recent-release PDF binaries verified: **0**.
- Actual new LFS bytes uploaded: **0**.
- New queue candidate: **1 historical GSTAT E-Journal source candidate**.
- Existing GSTAT bench-reconstitution candidate: listing-date conflict recorded; publication date now left unverified.
- No manifest records or media were changed.

## Live state before the update

- Main SHA: 3c21c1186640171c50b8ecb366cea7f09cd696b3.
- Root tree SHA: 3f5ec82447361f6c599b55f72d46ffa03e3da66c.
- Recursive tree entries: 4046; PDF paths: 2712; truncated: false.
- Queue blob before update: 44a8b112b50a87e32b254aca8143044fe4cddf1b.
- Manifest blob: 61117c3f7357f9df1dc02e745ebd1f1927eea5fc.
- Queue before update: 310 records, 310 unique IDs.
- Manifest: 2703 records (2702 downloaded, 1 pending); 2692 PDF records (2691 downloaded).
- Declared PDF-path bytes: 1809049686; downloaded PDF-path bytes: 1808227818; total declared bytes: 1814315486.
- Pending manifest PDF: Gazette 277401 (Titanium Dioxide), 821,868 declared bytes, first-page identity unresolved.

## Official GSTAT findings

1. The official Public Announcements index lists “GSTAT E-Journal - Now Launched Reporting Judgements of the GST Appellate Tribunal up to 31st August, 2026”, dated 24-09-2026, with Attachment shown as N/A. This is a discovery-source announcement, not an individual judgment, rule or statutory instrument.
2. The official site navigation exposes an E-Journal section, but its exact destination, index records and individual judgment PDFs are unresolved. The official /orders index currently displays zero records in the indexed snapshot.
3. The bench-reconstitution title has conflicting official listing observations: the current www.gstat.gov.in/Whats-new result shows 02-11-2026; gstat.gov.in/Whats-new shows 01-11-2026; the Public Announcements page separately lists the same title on 01-08-2026 with a 749 KB attachment. These are not assumed to be three distinct publications. Publication date is left blank/unverified until the page-35 and announcement-20 content and attachment bytes can be compared.
4. GSTAT direct page retrieval timed out; previous runner probes had strict-TLS issuer failures. Reproduction terms are not cleared. No PDF URL, bytes, hash, judgment or legal effect is claimed.

## Other official release checks

- Income Tax e-Filing Latest Updates shows 27-Oct-2026 as the latest dated item. FADS and integrated-payment announcements are operational/portal changes, not new statutory PDFs. Source: https://www.incometax.gov.in/iec/foportal/
- CBIC Tax Information Portal search result shows 28-Oct-2026 entries for Notifications 09/2026 and 10/2026 rate-series. These candidates are already queued; the display date is not treated as issue/effective date. Direct portal/PDF retrieval timed out or returned 502. Source: https://taxinformation.cbic.gov.in/
- GST Council press-release page still lists the 57th-meeting recommendations dated 08-10-2026. These are nonbinding until implemented through operative instruments. Source: https://gstcouncil.gov.in/press-release
- ITAT latest visible 30-Oct uploads include cause lists and pronouncement lists; no individual substantive judgment PDF was verified. Source: https://itat.gov.in/page/whatsnew
- No new substantive Supreme Court/High Court/ITAT/CESTAT/GSTAT tax judgment PDF was verified in this sweep.

## Actions and actual LFS evidence

- Scheduled run #630: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41378399914 — success, but 0 attempts, 0 new PDFs, 0 new bytes, 0 failures; 239 permission skips, 2 source-cooldown skips, 9 eGazette item retry skips; priority LFS verification succeeded.
- Push run #633: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41387936704 — success, but 0 attempts, 0 new PDFs, 0 new bytes, 0 failures; 243 permission skips and 9 eGazette item retry skips; 30 existing priority LFS objects passed verification.
- #633 materialized 34,807,855 bytes of existing LFS payloads; this is not a new upload.
- The latest stored manifest summary is timestamped 05:16:48 UTC and records 310 queued, 0 attempts, 0 new files, 0 bytes downloaded/archived, 0 failures, 243 permission skips and 9 per-item retry cooldown skips.
- Notification 121/2026 remains downloaded (421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f). DGIT(Systems) Notification 3/2026 remains downloaded (929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15). Neither was requeued.

## Blockers and historical coverage

- Runner evidence from #633: India Code canonical host expired TLS certificate; GSTAT four TLS issuer failures; DGTR three index timeouts; Income Tax India HTTP 403 cooldown through 19:42:39 UTC; MEA HTTP 403 cooldown through 23:30:05 UTC; nine eGazette item retries; CESTAT final-order search CAPTCHA-gated.
- CBIC Tax Information Portal direct page/PDF retrieval timed out; reproduction permission is unresolved. DOR/CBIC-GST and GSTAT terms are not treated as blanket reproduction licences.
- Latest recorded integrity snapshot: 2,488 tracked LFS objects; 80 hash-checked; full LFS hash audit false; 278 archived-but-unindexed records.
- Highest-value gaps: original/as-enacted Income-tax Act 1961 and amendment chain; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts/Rules/CBIC subordinate instruments; treaty/protocol corpus; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments; reconciliation of unindexed records and full LFS hashing.
- No subject/year catalogue is complete.

## Automation and repository workflow

- Separate NeuroTrom Tax-Law Updates automation: enabled, hourly, no end date; current execution in progress.
- Repository workflow YAML retains cron 21 * * * * UTC. Latest scheduled Actions event visible is #630 at 02:33:52 UTC; no later scheduled event was present through 06:10 UTC, though push runs occurred. The GitHub workflow enabled-state flag is not exposed by the available connector, so it is not certified enabled.

## Changes in this commit

- Added gstat-e-journal-launch-2026-09-24-case-law-index-candidate as a metadata-only historical case-law source candidate; no PDF URL or media claimed.
- Updated the GSTAT bench-reconstitution candidate to preserve three conflicting official listing observations and leave the publication date unverified.
- Updated research/LATEST.md, research/COVERAGE.md and research/backfill-plan.md.
- Manifest and LFS media remain unchanged.
