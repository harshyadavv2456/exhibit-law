# Live-first official release and integrity checkpoint — 10 November 2026, 00:41 IST

## Scope and live repository state

This run checked current official release surfaces first, then used remaining capacity for historical-source validation. The run began at 2026-11-09 19:11:38 UTC.

- Current main commit at read time: c7db2f7d0dbf2d571edae9dadb449fa36905f3ac (created 2026-11-09 18:41:58 UTC).
- Current queue blob: a3d8fbae07db9372ded9cdd8144f85d5435cb2fd; updated 2026-11-09 18:39:34 UTC.
- Current manifest blob: ae7d848f83dac7583465bb0b007ceda737a9100a; updated 2026-11-09 18:39:34 UTC.
- Other current blobs read: source-registry.json 82849690da48a531183e2b1c525c34d0422eb933; COVERAGE.md 08ac5b9805dabb3e975890dcc92246663603eb06; backfill-plan.md cef48f950519036a7ae7ab8487a0f4e819d98384; LATEST.md 7fa6888bef10b7420b5c8ff7517326a778bfbd62; ingest workflow 61c0968cde5001f7bba0e2ddeae02926a46642f3; collector script bedac706e0372bad5888121b642f1d094cd56bb2.
- The connected private-repository reader did not expose a recursive tree endpoint. The last fully verified recursive tree snapshot, at 2026-11-09 16:13:46 UTC, contained 4,281 entries. The current main commit diff modifies five existing paths (three eval result files plus the queue and manifest) and shows no path additions or deletions; the full tree count was not independently re-enumerated in this run.

### Queue

- 888 records; 888 unique IDs; 0 duplicates.
- 338 direct PDF URLs; 58 candidate-URL records, of which 53 are candidate-only; 497 have neither direct nor candidate PDF URL.
- 143 records carry recent-release priority.
- No new queue IDs were added in this run.

### Manifest declarations

- 2,708 records: 2,707 status=downloaded and 1 pending identity verification.
- 2,697 records have PDF paths.
- Total manifest-declared bytes: 1,816,515,074; PDF-path declared bytes: 1,811,249,274.
- 33 records have structured media_verification.status=verified, covering 36,369,157 verified bytes. The other 2,664 PDF-path records do not have that structured verification record.
- These are manifest declarations and prior verification records, not a fresh full binary/LFS payload audit.

The last fully verified tree/LFS crosswalk (2026-11-09 16:13:46 UTC; not refreshed because the private recursive tree was unavailable) recorded 2,718 PDF paths, 2,451 LFS pointer-text files (321,223 Git bytes), 1,553,106,091 manifest-declared LFS payload bytes, and 267 ordinary-Git PDFs (258,143,183 bytes). It also recorded 21 unmanifested PDF paths: one Finance Act 2025 pointer that was an exact duplicate of a manifest pointer and 20 sample/e-tutorial files. Do not present those figures as a newly re-enumerated tree audit.

## New official publication discovery

### No new unrepresented binding tax instrument or substantive tax judgment body

- Income Tax e-Filing latest-news listing: latest dated entry remains 06-Nov-2026, Notification 141/2026 (notification dated 04-Nov, effective 01-Apr-2026); the prior entry is 03-Nov-2026, Notification 139/2026 (dated 30-Oct). Both already exist in the manifest. The 27-Oct Seventh Amendment Rules entry is a proposal, not enacted law. Source: https://www.incometax.gov.in/iec/foportal/latest-news
  - Notification 141/2026 is manifest-downloaded, 323,675 bytes, SHA-256 384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061, with first_page_identity_verified=true. It has no structured media_verification object in the current record.
  - Notification 139/2026 is manifest-downloaded, 320,031 bytes, SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a, with structured media verification marked verified.
- DGTR SETU official Notifications listing: the 09-Nov-2026 second extension in the Clavulanic Acid PUC/PCN matter is already queued; the 09-Nov Aluminium Extrusion Profiles initiation is already queued with permission_required. Four 08-Nov extensions are also already represented. AD/OI/063/2026 shows a publication date of 12-Nov-2026, which is future-dated relative to this run and was excluded. No candidate was inferred from that future row. Source: https://setu.dgtr.gov.in/Notifications
- ITAT official notice board: Delhi ordinary and revised pronouncement lists for 09-Nov-2026 were uploaded on 09-Nov. These are discovery indexes, not the substantive orders themselves; no individual judgment/order body or direct PDF was verified. They were not added as judgments or treated as cause-list media. Source: https://itat.gov.in/judicial/notice_board
- CBIC-GST homepage continues to show HSNS Cess Notifications 01/2026–03/2026, Advisory 09/2026 and the HSNS Cess Act, 2025; these are already represented. The CBIC Tax Information Portal's latest visible dated item surfaced in official search remains Notification 10/2026-Central Tax (Rate), dated 28-Oct-2026, already queued. Direct portal retrieval was not successful in this run. Sources: https://cbic-gst.gov.in/ and https://taxinformation.cbic.gov.in/
- GST Council press-release page contains one current press-release row, dated 08-Oct-2026, concerning recommendations of the 57th GST Council meeting. Recommendations and FAQ material remain nonbinding until implemented by competent authorities. Source: https://www.gstcouncil.gov.in/press-release
- Supreme Court Latest Orders page shows five latest orders dated 06-Nov-2026 and uploaded on 08-Nov-2026; the listed matters concern school education, air pollution, bar councils and a service matter, with no apparent tax/customs nexus. No new substantive tax order was identified. Source: https://www.sci.gov.in/latest-orders/
- eGazette direct recent-uploads retrieval was unavailable through web access in this run; no new exact tax instrument was verified from it. The known GitHub Actions TLS certificate-verification issue remains unresolved and no TLS verification was disabled.
- Result: 0 new unrepresented binding instruments, 0 new substantive judgment/order bodies, 0 new queue IDs, 0 newly verified PDFs and 0 actual LFS bytes added.

## Collector and Actions status — do not conflate the two

The current manifest's last_run_summary, timestamped 2026-11-09 18:39:34 UTC, records:
- attempted_entries=15; failures_this_run=15;
- new_files=0; bytes_downloaded=0; bytes_archived=0;
- permission_skips=764; source_cooldown_skips=0; manual_source_cooldown_skips=0; item_retry_cooldown_skips=0.

The last 15 attempt records (18:38:52–18:39:08 UTC) show 8 eGazette first-page identity mismatches and 7 www.naa.gov.in attempts: 6 first-page identity mismatches and 1 response that was not a PDF (missing %PDF- or bad content-type). These are validation/source-record failures, not 15 successful downloads. The 764 permission skips are policy skips, not download failures. The manifest does not identify the runner for this batch, so these 15 attempts must not be attributed to Actions run #912.

Actions run #912, attempt 2, was re-run once. Attempt 3 also failed before any visible step: job 129377662999 had an empty steps array and log retrieval returned HTTP 404 BlobNotFound. No collector code ran and no runner-side host checks occurred. Run URL: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42648849248

The workflow YAML still declares workflow_dispatch and cron 21 * * * * UTC. Its step order is checkout/setup, strict-TLS eGazette discovery, current-release discovery, Supreme Court discovery, historical eGazette discovery, metadata reconciliation, priority LFS verification, PDF ingestion, commit and post-run integrity reporting. The separate hourly automation remains enabled with no end date. No pause or cancellation was made.

## Protected records — retain, do not requeue

- Notification 121/2026: downloaded; 421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f; structured media verification is verified.
- DGIT(Systems) Notification 3 of 2026: downloaded; 929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15; structured media verification is verified.
- Neither was requeued.

## Historical backfill findings

- India Code exposes an official PDF for the Income-tax Act, 1961 (Act 43 of 1961), enacted 13-Sep-1961 and commencing 01-Apr-1962: https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf. Its text contains later amendment insertions/footnotes (including Finance Act 2012 amendments); it is a consolidated copy, not established as the original as-enacted Gazette text. The existing metadata-only original-text candidate remains unresolved; no duplicate was added.
- The Income Tax Department search result titled “INCOME-TAX RULES, 1962” resolved to a PDF whose visible first-page text identifies Form No. 3CL, not the complete Rules. It was rejected as a false lead and was not queued as the full Rules instrument. URL: https://www.incometaxindia.gov.in/documents/d/guest/103120000000007783-pdf
- Official Income Tax Department pages provide year-specific section text and Finance Act amendment content, and the official Budget & Bills page distinguishes Finance Acts from Finance Bills. The surfaced Finance Bill 2013 and Finance (No. 2) Bill 2014 pages are Bills, not proof of the enacted central Finance Act PDFs. They were not substituted for enacted texts. Sources: https://www.incometaxindia.gov.in/en/budget-bills and https://wm.incometaxindia.gov.in/web/guest/w/finance-bill-173
- No historical queue IDs or verified historical PDF URLs were added.

Highest-value gaps remain: original as-enacted Income-tax Act 1961 and complete amendment/commencement history; Income-tax Act 2025 authoritative version and commencement history; central Finance Acts/Bills/memoranda, especially 2009–2014 enacted texts; complete Income-tax Rules 1962/2026 with amending notifications and corrigenda; original GST Acts and post-2017 amendment history; CBIC notifications/circulars/orders and annual forms/schema/validation rules; treaty/protocol texts and effective dates; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and a full LFS payload/hash/first-page audit.

Coverage remains incomplete. No document is claimed archived by this run unless its real PDF binary, %PDF- signature, parsed first-page identity, official source/final URL, byte count, SHA-256 and LFS pointer are verified.
