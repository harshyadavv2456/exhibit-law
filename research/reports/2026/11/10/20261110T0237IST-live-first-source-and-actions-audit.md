# Live-first official release and integrity checkpoint — 10 November 2026, 02:37 IST

Run start: 2026-11-09T21:07:24Z (02:37:24 IST). This pass performed fresh-release discovery first, then a limited historical-source/coverage check. It made no repository-media changes.

## Live repository state at run start

- Main branch SHA: `53674b5fe3cb1f0901c00edadf1cf58a50fb536a` (commit created 2026-11-09 20:30:25 UTC).
- Queue blob SHA: `cb1bb0098cc1bc8aec783779bc302c973d114a77`; `updated_at_utc=2026-11-09T20:27:32Z`.
- Manifest blob SHA: `1d2c2e01012f9a5ec0919730e63e721eca5885c8`; `updated_at_utc=2026-11-09T20:27:59Z`.
- Queue: 888 records, 888 unique IDs, 0 duplicates; 338 direct PDF URLs; 58 candidate-URL records (53 candidate-only); 497 with neither URL; 143 recent-release-priority records.
- Manifest: 2,708 records (2,707 `status=downloaded`, 1 `pending_identity_verification`); 2,697 records have PDF paths; 1,816,515,074 total declared bytes and 1,811,249,274 PDF-path declared bytes.
- Structured media verification exists for 33 records / 36,369,157 bytes. The remaining 2,664 PDF-path records do not have a structured `media_verification.status=verified` record. These are manifest declarations, not a fresh full-binary audit.
- Latest manifest summary (20:27:59 UTC): 0 attempts, 0 new files, 0 downloaded/archived bytes, 0 failures, 764 permission skips, and 15 per-item retry-cooldown skips. The active legacy-host cooldown for `www.incometaxindia.gov.in` runs until 2026-11-10 18:38:49 UTC after 11 HTTP 403 responses. Do not retry during cooldown.
- The last recorded actual attempt batch remains 15 attempts / 15 failures at 18:38–18:39 UTC: 8 eGazette first-page identity mismatches, 6 NAA first-page identity mismatches, and 1 NAA response that was not a PDF. Those attempts are not attributed to Actions #912. The 764 permission skips are policy skips, not retrieval failures.

## New official publication discovery

**No new unrepresented binding tax instrument, substantive tax judgment/order body, or new queue ID was identified in this pass.** No new PDF was verified and no LFS payload bytes were added.

- **Income Tax e-Filing:** the official portal's latest dated updates surfaced 06-Nov-2026 (Notification 141/2026) and 03-Nov-2026 (Notification 139/2026); both are already manifest-downloaded. The 27-Oct Seventh Amendment Rules item is a proposal, not enacted law. The FADS 2026 help/manual pages are already represented as HTML-only guidance candidates; Notification 114/2026 (FADS Rules) is already downloaded. Sources: https://www.incometax.gov.in/iec/foportal/ and https://www.incometax.gov.in/iec/foportal/latest-news
- **DGTR SETU:** the official Notifications listing shows AD/OI/054/2026, a 09-Nov second extension in the Clavulanic Acid PUC/PCN matter; the matching 09-Nov Clavulanic Acid extension PDF candidate is already queued and remains permission-gated. The 09-Nov Aluminium Extrusion initiation is also already queued with reproduction permission required. Four 08-Nov procedural extensions are already represented. AD/OI/063/2026 displays a 12-Nov-2026 publication date, future-dated relative to this run, and was excluded. These are trade-remedy investigation/procedural records, not assumed duty-imposition instruments. Source: https://www.setu.dgtr.gov.in/Notifications
- **ITAT:** the official notice board shows ordinary and revised Delhi pronouncement lists for 09-Nov. These are discovery indexes only; no individual substantive order body was exposed or verified. Source: https://itat.gov.in/judicial/notice_board
- **CBIC:** official search indexing still surfaces Notification 10/2026-Central Tax (Rate), dated 28-Oct-2026, as the latest visible dated Tax Information Portal item; it is already queued. Direct opening of https://taxinformation.cbic.gov.in/ timed out in this web check. Existing CBIC notification/circular candidates remain pending or terms-gated; no binary was verified.
- **GST Council:** the 57th-meeting press release and FAQ are dated 08-Oct-2026, are already manifest-downloaded, and are nonbinding recommendations/guidance until implemented by competent authorities. Source: https://www.gstcouncil.gov.in/
- **Supreme Court:** the visible latest judgment/order entries are dated 06-Nov and uploaded 08-Nov; the displayed matters have no apparent tax/customs nexus. No new substantive tax decision was identified. Source: https://www.sci.gov.in/
- **eGazette:** the official home page currently surfaces a 09-Nov GNCTD appointment and 07-Nov gold-hallmarking/railway entries; no new tax-specific instrument appears in those recent homepage rows. The 07-Nov weekly Gazette candidates are already represented in the queue. The page being readable in web research does not establish GitHub Actions runner reachability; the previously recorded runner certificate-verification issue remains unresolved. Source: https://egazette.gov.in/

Web-side official pages responded for Income Tax e-Filing, DGTR SETU, ITAT, GST Council, Supreme Court and eGazette. CBIC's search index responded but its portal page timed out. These are web-research observations only; no runner-side host test ran.

## Collector / Actions status

The workflow file `.github/workflows/ingest-official-pdfs.yml` remains at blob SHA `61c0968cde5001f7bba0e2ddeae02926a46642f3` and declares an hourly cron of `21 * * * *` UTC, with current-release discovery before queue ingestion. The private-repository reader does not expose a recursive tree endpoint, so the current full tree and LFS crosswalk could not be freshly enumerated.

Actions run #912 was re-fetched. Its accessible latest job (ID `129405404238`) is completed with failure, has an empty steps array, and log retrieval returns 404 `BlobNotFound`. Therefore no collector execution or runner-side source test is evidenced by that run. Run URL: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42648849248

The last full tree/LFS crosswalk remains the 2026-11-09 16:13:46 UTC snapshot, not a fresh audit: 4,281 tree entries; 2,718 PDF paths; 2,451 LFS pointer-text files (321,223 Git bytes) declaring 1,553,106,091 payload bytes; 267 ordinary-Git PDFs (258,143,183 bytes); and 21 unmanifested PDF paths. Current commit diff shows five existing paths modified and no additions/deletions, but that does not replace a recursive tree audit.

## Protected records — retain, do not requeue

- Notification 121/2026 remains downloaded and structured-media-verified: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; LFS pointer SHA and declared size match.
- DGIT(Systems) Notification 3 of 2026 remains downloaded and structured-media-verified: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; LFS pointer SHA and declared size match.
- Neither record was requeued.

## Historical backfill

No new historical queue ID or verified historical PDF URL was added. Highest-value gaps remain:

1. Original as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Income-tax Act, 2025 authoritative text, versions and commencement history.
3. Central Finance Acts, Bills and memoranda by year, especially enacted texts for 2009–2014.
4. Complete Income-tax Rules, 1962 and 2026, amending notifications, corrigenda, forms, instructions, schemas and validation rules.
5. Original CGST, IGST, UTGST and Compensation Acts, post-2017 amendments, and CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU treaty texts, protocols, Indian-notified counterparts and effective-date histories.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions/orders, distinct from cause and pronouncement lists.
8. Full LFS payload, PDF-signature, first-page identity, byte-count and SHA-256 reconciliation; authorized migration of ordinary-Git PDFs.

Coverage remains incomplete. No document is newly claimed archived by this pass. No LFS media was written through the GitHub Contents API.

Evidence addendum: `research/source-registry-addenda/2026-11-10-0237IST-live-first-source.json`.


## Additional integrity and historical-source checks

- **Notification 139/2026:** manifest status is downloaded and structured media verification is `verified`; 320,031 bytes; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`.
- **Notification 141/2026:** manifest status is downloaded; 323,675 declared bytes; SHA-256 `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061`. It does **not** have a structured `media_verification.status=verified` entry in the current manifest. The separate eGazette candidate for Gazette ID `CG-DL-E-04112026-277668` remains `terms_review_pending` and first-page identity pending; its note cites a secondary-index match to Notification 141/2026 / S.O. 6016(E). Treat it as a possible cross-source duplicate only; do not claim a second archived copy or bypass the terms gate.
- **Finance Act 2010 historical gap:** official India Code search confirms the consolidated Income-tax Act, 1961 PDF but did not locate an official full as-enacted Central Finance Act 2010 PDF. Search results for a full Finance Act 2010 on `indiacode.ecourtsindia.com` and `taxguru.in` are third-party and were excluded. The official India Code-hosted result found was a Delhi catalogue notification/extract, not a complete Central Finance Act. Keep the 2010 enacted Act gap open; do not substitute a mirror or partial extract.
- **Income Tax portal source:** the current official latest-news page explicitly dates Notification 141/2026 (dated 04-Nov; portal update 06-Nov) and Notification 139/2026 (dated 30-Oct; portal update 03-Nov), and identifies the 27-Oct Seventh Amendment Rules entry as a proposal. These are not new since the prior 20:27:59 UTC manifest checkpoint. Source: https://www.incometax.gov.in/iec/foportal/latest-news
