# Live-first scheduled run #660 and historical catalogue enrichment

**Checkpoint:** 3 November 2026, 16:34 IST  
**UTC:** 2026-11-03T11:04:38Z  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main at start:** `58bbfc103aad0a12e5e4a1ae5bf0c20cc7627d15`  
**Tree at start:** `1e0e484014111ee7d063e2a29364879662dedd7c`

## Executive result

- New current official tax-law instruments since the previous checkpoint: **0**.
- New historical queue candidates: **2**.
- Existing historical candidates enriched: **3**.
- New verified PDFs: **0**.
- Actual new Git LFS bytes: **0**.
- Repository workflow run #660 was a real scheduled event and concluded successfully, but made no eligible download attempts.

## Current-release discovery

The official Income Tax Department latest-news page still shows its 03-Nov-2026 row for CBDT Notification 139/2026, dated 30-Oct-2026. This candidate was already promoted and queued in the prior checkpoint; no duplicate was added. The same page has no later dated row.

CBIC-GST sitemap/home and Courier advisory/news indexes were reachable in the runner and yielded zero new candidates. GST Council's latest visible press release remains the 57th-meeting recommendations dated 08-Oct-2026; recommendations remain nonbinding until implemented by operative instruments. DGTR runner catalogue retrieval timed out on three pages; no new dated instrument was verified. The official Supreme Court Latest Orders page returned “No records found”; no cause list was treated as a judgment.

Sources:
- https://www.incometax.gov.in/iec/foportal/latest-news
- https://cbic-gst.gov.in/sitemap.html
- https://gstcouncil.gov.in/press-release
- https://dgtr.gov.in/en
- https://www.sci.gov.in/latest-orders/

## Historical catalogue enrichment

### Added candidate 1 — Notification 18/2011-Central Excise (N.T.)

- Instrument: Notification No. 18/2011-Central Excise (N.T.), G.S.R. 580(E).
- Date on document: 28-Jul-2011.
- Effect: section 62 of Finance Act 2011 (8 of 2011) appointed to come into force on 01-Aug-2011.
- Official source: https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00036_A1944-01_1671705649438&filename=cent18-2k11.pdf&type=notification
- The official PDF text view confirms the identifier and operative text. The exact Gazette publication date is not asserted because the heading says “To be published in the Gazette”.
- Reproduction terms are unresolved. Queue status is `terms_review_pending`.
- No raw binary, %PDF- signature, byte count, SHA-256 or LFS pointer has been verified. It is **not archived**.

### Added candidate 2 — CBDT Circular 01/2015

- Instrument: CBDT Circular No. 01/2015, F. No. 142/13/2014-TPL.
- Date: 21-Jan-2015.
- Subject: 59-page explanatory notes to the Finance (No. 2) Act, 2014.
- Official source: https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=ita-circulars-circular-no-1-2015-dated-21-1-2015.pdf&type=circular
- The official PDF text confirms the circular identity and states that Finance (No. 2) Act 2014 received Presidential assent on 06-Aug-2014 and is Act No. 25 of 2014.
- It is explanatory guidance, not the enacted Act.
- Reproduction terms are unresolved. Queue status is `terms_review_pending`.
- No raw binary, %PDF- signature, byte count, SHA-256 or LFS pointer has been verified. It is **not archived**.

### Existing candidates enriched

- Finance Act 2011 candidate now records Act No. 8 of 2011, cross-referenced to Notification 18/2011 and an official Legislative Department committee report. The original Act binary remains unresolved.
- Finance (No. 2) Act 2014 candidate now records Act No. 25 of 2014 and assent date 06-Aug-2014, cross-referenced to CBDT Circular 01/2015. Its original text remains unresolved.
- Finance Act 2014 (Act No. 11 of 2014) candidate is explicitly kept distinct from Finance (No. 2) Act 2014 (Act No. 25 of 2014).

## India Code source migration

The legacy India Code homepage now redirects from https://www.indiacode.nic.in/ to https://indiacode.gov.in/. The new landing page exposed no readable catalogue text in this inspection, so the exact replacement catalogue route and original Income-tax Act 1961 bitstream remain unresolved. The official upload host still returned PDF text views for the two historical documents above, but its reproduction terms were not established.

## Live repository state before this update

- Main: `58bbfc103aad0a12e5e4a1ae5bf0c20cc7627d15`
- Tree: `1e0e484014111ee7d063e2a29364879662dedd7c`
- Tree entries: 4,079, not truncated.
- PDF paths: 2,713.
- Manifest PDF paths missing from tree: 0.
- Extra sample/fixture PDF paths: 20.
- Queue: 326 unique candidates, 0 duplicates; 214 populated PDF URL fields and 112 blank.
- Manifest: 2,704 records, 2,703 downloaded, 1 pending identity review; 2,693 PDF records, 2,692 downloaded PDFs.
- Manifest-declared total bytes: 1,814,974,366.
- Declared bytes on downloaded records: 1,814,152,498.
- Pending record: Gazette 277401, 821,868 bytes, SHA-256 `0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84`, identity verification pending.

After the two historical candidates are added, the queue is expected to contain 328 unique IDs, 216 populated PDF URL fields and 112 blank fields. The manifest is intentionally unchanged.

## Actions run #660

URL: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41623983732

- Event: `schedule`.
- Created: 11:00:48Z.
- Completed: 11:04:38Z.
- Conclusion: success.
- Download attempts: 0.
- Failures: 0.
- New PDFs: 0.
- New LFS bytes: 0.
- Permission skips: 256.
- Per-item retry-cooldown skips: 9 (eGazette and Income Tax hosts).
- Priority LFS audit: 30 existing PDFs / 34,807,855 existing bytes verified; 0 media/first-page failures.
- Two constituent-document mappings remain pending; one explicit identity recheck remains pending.
- The workflow correctly warned that zero eligible attempts were made. It intentionally discarded a timestamp/last_run_summary-only manifest delta, so the committed manifest's last summary remains at 10:38:21Z. Current-run metrics in this report are sourced from #660 runner logs.

Protected notifications:
- Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer OID/size and actual payload/first-page identity verified.
- DGIT(Systems) Notification 3/2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer OID/size and actual payload/first-page identity verified.

## Runner source blockers

- GSTAT: four strict-TLS certificate failures, `CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate`.
- DGTR: three catalogue page timeouts.
- Legacy Income Tax API: 11 previous HTTP 403 failures; cooldown through 20:15:24Z on 03-Nov.
- eGazette and www.incometax.gov.in: 9 per-item retry-cooldown skips; preserve cooldown.
- 256 candidates skipped because reproduction permission is missing or explicitly required.
- CBIC Tax Information Portal has no reproduction licence identified and strict-TLS cooldown remains active.
- ITAT individual order PDFs remain unresolved; CESTAT case-specific source/terms remain unresolved.
- The workflow summary reports zero source-cooldown skips but lists www.incometaxindia.gov.in as an active source-cooldown host; manual-source-cooldown count is also zero despite the host list. Portal crawler separately records one manual source-cooldown skip. This is a reporting inconsistency, not evidence that the host was accessed successfully.

No TLS verification was disabled. No CAPTCHA was bypassed. No third-party mirror was archived.

## Historical coverage gaps

- Original/as-enacted Income-tax Act 1961 and full amendment history.
- Income-tax Act 2025 and Income-tax Rules 1962/2026 with amendment chains/corrigenda.
- Finance Acts, Bills and memoranda by year, including 2010–2014 original texts and separate Finance (No. 2) Act 2014.
- CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments.
- DTAA/TIEA/MoU texts and protocols.
- Annual forms, instructions, FAQs, schemas and validation rules.
- Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.

Last recorded inventory: 278 archived-but-unindexed documents. Last full LFS hash audit: 80 of 2,488 tracked objects. Neither complete LFS reconciliation nor subject/year catalogue reconciliation is complete.

## Automation

The separate NeuroTrom Tax-Law Hourly Updates automation is confirmed enabled, hourly and without an end date. The repository workflow has an actual scheduled event #660. Its checked-in cron remains `21 * * * *` UTC; run #660 was created at 11:00:48Z, so actual trigger timing should continue to be monitored.

## Integrity rules

No new PDF is called archived. No media or LFS pointer was created for the two historical candidates. The manifest was not modified. No TLS bypass, CAPTCHA bypass, third-party mirror or Contents-API media write was used.
