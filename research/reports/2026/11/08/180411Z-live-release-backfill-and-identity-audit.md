# Live-first release, archive and pipeline-integrity audit — 2026-11-08 18:04:11 UTC

## Start-state and live repository evidence

- Repository: `harshyadavv2456/NeuroTrom-legal`; branch: `main`.
- Main at run start: `0fe82991a85df9da07df66d7234c50c42049a8d0`.
- Main after the collector integrity fix and regression-test addition: `e48e006b082bc7bf68d2fa53fc4f4cbe8d7ede4b`.
- Start-state blob SHAs: queue `e0e67ce3ee9850219fe980607a12a37e7cbd8e52`; manifest `ca0aff566b58a280f95faedaa366f835ece27bc0`; source registry `a7134b7e5fb382dbccd3eb1a5ba2e2e9750e7d81`; LATEST `a8311a12580c4a779304415bd574a0e0a68ff12a`; COVERAGE `a47ebcd1d4fdbb1831a691f07fcf5094bc092272`; backfill plan `d8c7c520219cb6284ac508d1c336b08fca2a3a78`.
- Queue: **886 records / 886 unique IDs / 0 duplicates**; 336 records have a direct PDF URL, 58 have a candidate PDF URL, and 497 have no PDF URL. Queue blob SHA is unchanged.
- Manifest: **2,708 records** (2,707 marked downloaded; 1 pending identity verification), **2,697 PDF records**, and **1,816,515,074 declared bytes**. PDF records declare 1,811,249,274 bytes. Manifest blob SHA is unchanged.

## New official release sweep — 17:43:00Z to 18:04:11Z

**No newly verified binding tax instrument, substantive tax-judgment body, official guidance candidate or queue ID was found in this interval.** No new historical candidate was added because no new, distinct official binary was resolved.

- Income Tax Department e-Filing: the latest dated updates visible remain Notification No. 141/2026 (instrument dated 4-Nov; portal update 6-Nov; stated effective date 1-Apr-2026) and Notification No. 139/2026 (instrument dated 30-Oct; portal update 3-Nov). Both are already represented. The 27-Oct Seventh Amendment Rules item remains a proposal, not enacted Rules. FADS 2026 FAQ/manual leads remain in the queue as HTML-only guidance; no new PDF attachment was resolved. Source: https://www.incometax.gov.in/iec/foportal/
- CBIC Tax Information Portal: the latest visible dated series remains 28-Oct-2026 Notifications 10/2026-Central Tax (Rate), 10/2026-Integrated Tax (Rate), 10/2026-UT Tax (Rate), and related 09/2026 rate entries. These are already represented. Search/index content was visible, but direct page retrieval timed out (HTTP 400/timeout); this was not a fresh runner test. Source: https://taxinformation.cbic.gov.in/
- GST Council: the latest substantive meeting material remains the 57th Meeting recommendations and related FAQs dated 08-Oct-2026. Recommendations remain nonbinding until implemented through operative instruments. Already represented. Source: https://gstcouncil.gov.in/what-s-new
- eGazette: search-visible recent 07-Nov entries were predominantly Road Transport, Railways, Commerce and other non-tax subjects; weekly issues are mixed-ministry catalogues and were not treated as tax instruments from title alone. Direct page retrieval timed out. The prior GitHub Actions runner certificate-verification failure remains unresolved; no TLS bypass and no fresh runner probe. Source: https://egazette.gov.in/
- ITAT: 05–06-Nov pronouncement lists and cause lists remain visible leads; no individual substantive order PDF was resolved. Direct Notice Board/What's New retrieval timed out. Source: https://itat.gov.in/page/whatsnew
- CESTAT: 08-Nov display boards show court activity, not judgment bodies. The latest visible notice list includes Order No. 151/2026 (revised, uploaded 06-Nov) and Order No. 154/2026 (uploaded 04-Nov); these are administrative notices/orders, not newly identified substantive tax judgments. Final-order search remains CAPTCHA-gated; no bypass. Sources: https://cestat.gov.in/ and https://cestat.gov.in/noticestatus
- Supreme Court/High Courts: no new substantive tax judgment body was identified in this check. The 04-Nov Arjun Flour Mills Supreme Court matter is already queued; the official viewer still has not yielded a verified judgment PDF.
- DGTR/SETU: the four 08-Nov procedural extension-letter leads remain already queued. Their source permission gate remains in force; no reproduction permission was inferred.

## Collector attempts and GitHub Actions — kept distinct

The live manifest's last collector summary is timestamped **2026-11-08T17:53:05Z**:

| Metric | Result |
|---|---:|
| Attempted entries | 15 |
| Failures | 15 |
| New verified files | 0 |
| Bytes downloaded | 0 |
| Bytes archived to LFS | 0 |
| Permission skips | 762 |
| Active source cooldowns at summary | 0 |
| Per-item cooldown skips | 0 |

The 15 manifest attempts comprise **14 first-page identity mismatches and 1 non-PDF response**. The attempt list shows 8 eGazette URLs and 7 NAA URLs. These manifest attempts are not attributed to GitHub Actions: the Actions jobs below had no visible steps and no runner-side collector execution.

- Manual run #888: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42505700568 — failed at 17:35:16Z before visible steps.
- Manual run #887, attempt 2: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42500638014 — failed at 17:45:15Z before visible steps.
- Latest observed scheduled run #879: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42485667100 — failed at 13:35:13Z before visible steps.

All three job records have no visible steps; log retrieval is unavailable/empty (prior attempts returned `404 BlobNotFound`). The workflow YAML still declares `21 * * * *` UTC and its steps discover/queue current official releases before historical backfill and PDF ingestion. The connected reader does not expose a fresh workflow enabled-state flag. The separate hourly automation is executing, remains enabled with no end date, and was not paused or cancelled.

## PDF tree and LFS reconciliation

- PDF-named tree paths: **2,718**.
- LFS pointer-like PDF blobs: **2,451**, whose Git pointer text blobs total **321,223 bytes**; this is not the PDF payload size.
- Manifest-declared payload bytes represented by those LFS pointers: **1,553,106,091 bytes**.
- Ordinary Git PDF blobs: **267**, totaling **258,143,183 actual Git blob bytes**; these are not LFS pointers.
- Manifest PDF paths missing from the live tree: **0**.
- Modern structured media-verification records: **33**, declaring **36,369,157 actual bytes**. A full payload/hash audit across all LFS objects is not complete.
- There are 21 extra PDF-named tree paths beyond manifest PDF records; one is an alternate Finance Act 2025 path with a duplicate LFS pointer, while the remaining paths still require reconciliation.

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 were **not requeued**. Their existing manifest media-verification records state a real `%PDF-` signature and first-page identity; current Git LFS pointer contents were re-read and each pointer OID/size matches its manifest SHA-256/byte count:
- Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

The payloads were not downloaded again in this run; the pointer-to-manifest cross-check succeeded.

## Historical backfill findings and gaps

- Income-tax Act, 1961: the original as-enacted text and complete amendment/commencement history remain unresolved. Official Income Tax Department section-1 pages surfaced year-specific versions (including 1963, 1971, 1979, 1980, 1994, 2007, 2009, 2013, 2018 and 2024), but these are section pages, not a complete as-enacted Act PDF. The India Code `a1961-43.pdf` is a consolidated text with an uncertain amendment cutoff and is not to be labelled original.
- Income-tax Act, 2025: the consolidated text as amended by Finance Act 2026 is present; version and amendment history still needs reconciliation.
- Finance Acts/Bills/memoranda: original enacted Finance Act texts for 2009, 2010, 2011, 2012, 2013 and 2014/Finance (No. 2) Act 2014 remain specific queued gaps. Finance Act 2017 is already represented; an official India Code PDF was located as an alternate source, so no duplicate candidate was added. Finance Acts/Bills/memoranda from 2015 onward have substantial coverage but still need a year-wise catalogue reconciliation.
- Income-tax Rules 1962 and 2026: original texts, amending notifications, commencement/effective dates and corrigenda remain incomplete.
- GST: CGST/IGST/UTGST/Compensation Acts, original texts, post-2017 amendments, Rules and the full CBIC notifications/circulars/orders series remain incomplete.
- Treaties: DTAA/TIEA/MoU protocols, notified versions and effective-date histories remain incomplete; MEA reproduction terms must be respected.
- Case law: substantive SC/HC/ITAT/CESTAT/GSTAT corpus remains incomplete. NAA/GSTAT page 14 is inaccessible; page 13 yielded 30 historical metadata leads but no raw binaries and remains subject to item-level rights review. Titanium Dioxide Gazette 277401 and Seamless Tubes 277417 remain first-page identity-pending; Arjun Flour Mills' official judgment PDF remains unresolved.
- The 267 ordinary-Git PDF blobs need a controlled LFS migration/audit using the LFS workflow, never the GitHub Contents API.

## Pipeline integrity change committed

The collector previously accepted some scanned PDFs when the source host and catalogue metadata supplied an instrument number, even if the first page had no readable text after OCR. That was weaker than the required first-page identity rule. This run removed that metadata-only acceptance path: if neither the text layer nor OCR provides readable first-page text, the item now remains pending for manual review. A regression test was added for a scanned CBIC PDF with a catalogue instrument number but no readable first page.

- Script blob SHA: `bedac706e0372bad5888121b642f1d094cd56bb2`.
- Test blob SHA: `5dc5594b5016834bbd19ca0b916f2bc946803ad8`.
- Integrity-fix/test commit: `e48e006b082bc7bf68d2fa53fc4f4cbe8d7ede4b`.
- The new test has not yet executed; the latest Actions jobs failed before steps. The next scheduled workflow must run the compile and unit-test gates before ingestion.

No queue entries or manifest records were changed, and no PDF media was written in this run.
