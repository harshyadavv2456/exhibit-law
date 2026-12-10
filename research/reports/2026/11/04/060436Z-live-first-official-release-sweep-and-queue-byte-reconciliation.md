# Live-first official release sweep and queue-byte integrity correction

**Checked:** 4 November 2026, 11:34:36 IST (06:04:36 UTC).
**Discovery window:** 05:12:58–06:04:36 UTC; previous successful source checkpoint was 10:42:58 IST.

## 1. New official publications

Zero new primary-verified Indian tax-law instruments, zero new substantive tax judgments, zero new queue IDs, zero new verified PDFs and zero new LFS bytes were identified in this window.

- **Income Tax/CBDT:** The official Latest News page remains dated through 3 November. Notification 139/2026, G.S.R. 961(E), dated 30 October, is still the latest substantive item found. Its official four-page PDF text view confirms the Income-tax (Eighth Amendment) Rules, 2026, Rule 189A and Form 112A; Rule 1(2) makes it effective on Gazette publication, 30 October. It is already queued, not archived. Its next eligible retry is 09:23:34 UTC (14:53:34 IST), so it was not eligible at this 06:04:36 UTC check. No binary download was attempted. Official page: https://www.incometax.gov.in/iec/foportal/latest-news.
- **CBIC:** The Tax Information Portal search result continues to show 28 October as its latest dated batch. Direct retrieval of the candidate Circular 47/2026-Customs URL was unavailable. It remains a secondary-only lead, not a primary-verified circular. Portal: https://taxinformation.cbic.gov.in/.
- **eGazette:** The latest visible extraordinary listing row is dated 3 November and concerns the Ministry of Railways, outside tax scope. The latest runner-side successful listing check remains Actions #673, which reached the official listing with strict TLS, parsed five rows and three relevant rows, all already represented. Nine per-item cooldown skips remain; no cooldown was reset.
- **GST Council:** The official press-release index and homepage continue to show the 57th-meeting recommendations dated 8 October and associated FAQs as the latest release. Recommendations and FAQs remain nonbinding until implemented through operative instruments. https://www.gstcouncil.gov.in/press-release.
- **Supreme Court:** The official All Updates and Listing Notices pages show 4 November procedural/listing notices and oral-mentioning lists. No new substantive tax judgment or order body was identified. https://www.sci.gov.in/all-updates/.
- **ITAT:** The official homepage shows 4 November revised/cause lists and 3–4 November pronouncement lists. These are procedural schedules, not substantive judgment bodies. No new case-specific order PDF was verified. https://itat.gov.in/.
- **CESTAT:** The official display board is reachable and shows 4 November court status, but it is not a final-order publication. Case-law search remains CAPTCHA-gated; no bypass was attempted. https://cestat.gov.in/displayboard/107079.
- **GSTAT:** The official NIC e-Filing portal exposes Orders/Judgement navigation, but no individual order PDF URL was resolved. Prior runner evidence remains four strict-TLS certificate failures on gstat.gov.in and a timeout on the e-Filing route. https://efiling.gstat.gov.in/mainPage.drt.
- **DGTR:** The latest runner evidence remains three official catalogue-node timeouts. Existing reproduction-permission holds remain.
- **India Code/backfill:** An official India Code-hosted Finance Act 2010 file was rechecked. It contains only sections 78–82 amending the Central Sales Tax Act, not the complete Finance Act; it is not promoted as full-Act media. The four original GST Act candidates and original Finance Acts 2010–2014 remain unresolved. https://upload.indiacode.nic.in/showfile?actid=AC_DL_64_854_00004_00004_1552646831403&filename=noti_cst_act_2010.pdf&type=notification.
- **Treaties:** No new DTAA, TIEA or protocol was identified; MEA treaty-catalogue freshness remains a limitation.
- **Delhi High Court:** The official 4 November pronouncement list still schedules 22 CUSAA appeals for 14:30 IST. At 11:34 IST this is a schedule, not a judgment. Systematic judgment-media collection remains held pending written permission or documented legal review under the current site terms. No case-level queue records or media were added.

## 2. Actions and ingestion evidence

- Latest confirmed scheduled Actions run: #671, https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41743501242. It completed successfully but made zero download attempts, verified zero new PDFs and added zero LFS bytes.
- Latest Actions run: #673, https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41761708661. This was a manual dispatch, not a scheduled run. It completed successfully with zero download attempts, zero failures, zero new PDFs and zero new LFS bytes. It recorded 262 permission skips and nine per-item cooldown skips. Thirty existing priority PDFs totalling 34,807,855 bytes were reverified; these are existing payloads, not new uploads.
- Actions #673 recorded seven source-index failures: four GSTAT strict-TLS certificate failures and three DGTR catalogue timeouts. Its 30-object priority LFS batch reported zero media/identity failures.
- The manifest last_run_summary timestamped 05:19:09 UTC independently records 332 queued, zero attempts, zero new files, zero downloaded/archived bytes, zero failures, 262 permission skips and nine item cooldown skips. This is manifest metadata, not a separate Actions run.

## 3. Live archive and queue

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Unique queue candidates | 332 |
| Queue candidates with PDF URLs | 216 |
| Queue candidates without PDF URLs | 116 |
| Duplicate queue IDs | 0 |
| Recursive tree entries | 4,095 (untruncated) |
| PDF paths in tree | 2,713 |
| Manifest PDF paths missing from tree | 0 |

The one pending manifest record remains Gazette 277401 (Titanium Dioxide), awaiting identity verification. The last full LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed documents. No full payload-hash reconciliation is claimed.

## 4. Queue UTF-8 byte-count correction

The live queue blob before this metadata-only correction was d4099d65dda848f58f240dfba120753d0369243d. Its Git tree blob size and independently computed UTF-8 byte length (including the trailing newline) were both **1,183,768 bytes**. The fetched text's JavaScript string length was 1,182,568 code units; that is not the canonical UTF-8 byte count. The stored queue_character_count value, 1,180,062, was also stale.

The canonical definition in scripts/queue_io.py is the UTF-8 byte length of the serialized queue JSON including its trailing newline. I corrected queue_character_count and the current integrity-audit record accordingly. The updated queue blob is **9f29f65ba339907e5ac3f89cd4efb8b3e188c3a9**, with a final serialized UTF-8 size of **1,191,361 bytes**. The inventory remains exactly 332 candidates, 332 unique IDs, zero duplicates, 216 with PDF URLs and 116 without. No candidate record was added, removed or reclassified.

The prior 10:42 checkpoint's source-registry/COVERAGE snapshot values were corrected from 1,182,568 to the verified old-blob size of 1,183,768. The new current queue size is separately recorded as 1,191,361 bytes.

## 5. Protected notifications and priority candidate

- Notification 121/2026 remains downloaded: 421,278 bytes, SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f. Its current LFS pointer contains the exact OID and size.
- DGIT(Systems) Notification 3/2026 remains downloaded: 929,515 bytes, SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15. Its current LFS pointer contains the exact OID and size.
- Both protected payloads and first-page identities were reverified by Actions #673; this orchestration checked their current manifest entries and LFS pointer files. Neither was requeued.
- Notification 139/2026 remains queued, not archived. Its previously verified standalone binary is 320,031 bytes with SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a, but it has no manifest archive record or LFS pointer. Its next eligible retry is 09:23:34 UTC; no attempt was made before that time.

## 6. Historical gaps and blockers

Highest-value gaps remain the original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Income-tax Rules 1962/2026 amendment chains; complete Finance Acts/Bills/memoranda by year, especially 2010–2014; original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC rules/notifications/circulars/orders; treaties and protocols; annual forms/schemas/instructions/FAQs; and substantive SC/HC/ITAT/CESTAT/GSTAT judgments. The four original GST Act candidates remain metadata-only pending a verified official binary and lawful reproduction basis. No subject/year catalogue is complete.

## 7. Scheduler and repository result

The separate NeuroTrom hourly automation was privately checked and remains enabled hourly with no end date. It was not paused or cancelled. The repository workflow declares cron 21 * * * * UTC. The latest observed scheduled Actions event remains #671 at 00:00:14 UTC; #672 and #673 were manual. No later schedule-triggered run appears in the current run list. The repository workflow enabled-state API could not be verified through the available GitHub read interface; uninterrupted Actions cadence is not claimed.

Repository main at run start: 8575f8083365c2de749e8dccfcd2c306862544e5. Root tree SHA: cd496309cc769e9daa8691797d4729ebca76c0e8. The manifest and all PDF/LFS objects were left unchanged. Only the queue's byte-count/integrity metadata and research checkpoint documents were updated.

Final coverage remains incomplete. No new tax-law PDF was archived and no new LFS bytes were uploaded.