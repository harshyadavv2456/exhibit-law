# Live-first official release check — 17-Nov-2026 05:40 IST / 00:10 UTC

## Discovery window and outcome

Window checked: 16-Nov-2026 22:06 UTC to 17-Nov-2026 00:10 UTC. **No new binding tax instrument, dated statutory guidance version, or substantive tax judgment/order body was verified as newly published in this window.** No PDF was verified or archived.

### Official-source findings

- **eGazette:** the prior official catalogue leads CG-DL-E-16112026-277959 (“Central Excise Notifications”) and CG-DL-E-16112026-277958 (“Appointment of Common Adjudication Authority”) remain listing-only. No exact instrument, effective date, direct PDF URL, first-page identity, or binary was verified. The eGazette homepage timed out in the research reader; no new 17-Nov Gazette issue was confirmed. The 277958 title remains unclassified.
- **Income Tax / CBDT:** the official notifications page loaded but exposed no usable dated listing in the reader. The official Tax Feeds page confirms RSS feeds for notifications, circulars, press releases and miscellaneous communications; the RSS endpoints were inaccessible to the reader. The latest visible dated statutory item remains Notification 141/2026 (listed 06-Nov-2026). No newer official instrument was confirmed. The runner-side manual cooldown for www.incometaxindia.gov.in remains in force until 2026-11-17T17:56:55Z after 11 HTTP 403 responses; do not retry before expiry.
- **CBIC:** the official Tax Information Portal reports last updated 13-Nov-2026, while its latest visible notification/circular entries remain dated 28-Oct-2026. Direct page retrieval timed out. The official CBIC homepage returned 502 Bad Gateway in the research reader and reports last updated 05-Nov-2026. No new official CBIC instrument was confirmed.
- **GST Council:** the official “What’s New” page still lists the 57th Meeting press release dated 08-Oct-2026 and its FAQ, plus administrative vacancy/appointment notices. No new binding tax instrument was identified. Council recommendations remain nonbinding until implemented by the competent authority.
- **Supreme Court of India:** the official homepage and Latest Orders page list 16-Nov-2026 judgment/order uploads. One in-scope case lead, **M/S Sterling and Wilson Pvt Ltd v Union of India**, C.A. No. 14228/2026, Diary No. 43631/2025, judgment date 16-Nov-2026 (uploaded 16-Nov at 18:29:09 IST), was missed by the existing title-keyword filter because the party title contains no tax term. A CC-BY-4.0 secondary index indicates a GST dispute involving CGST/SGST, works-contract versus composite-supply treatment, Notification 24/2018 and CGST Act section 74. That secondary source was used for discovery only and is explicitly kept separate; no third-party text or PDF was copied. The official Supreme Court viewer is HTML; no direct official PDF URL or first-page identity is available. This is a pending case lead, not an archived judgment.
- **Delhi High Court:** the official 17-Nov-2026 pronouncement list identifies two GST matters in the Court No. 6 list scheduled for 14:30: W.P.(C) 7639/2025, ISP Technologies Private Limited, and W.P.(C) 8990/2025, Logix Realtors Private Limited. The document is a pronouncement list, not either judgment. At the 05:40 IST check, no substantive judgment body was published/verified.
- **ITAT / CESTAT / GSTAT:** ITAT search results showed cause lists only, not signed decisions. GSTAT direct retrieval timed out; CESTAT remains CAPTCHA-gated. No new substantive tribunal decision body was verified.

A third-party report of “Instruction No. 24/2026-Customs” was not accepted as an official release: no matching official CBIC listing or PDF was located. It was not added to the official queue.

## Pipeline change made

Commit a2a34ae806c1eff9d3677d4d6030c1454fe35b8c updates scripts/queue_supreme_court_tax_orders.py and its unit tests. The discovery filter now recognizes only the exact Supreme Court judgment listing for Diary No. 43631/2025 (judgment type), records the CC-BY-4.0 source as discovery-only, leaves pdf_url empty, and keeps the document class pending official body/PDF validation. A regression test checks idempotent metadata-only queueing. The test has **not** executed because the Actions runner was not allocated.

The candidate is **not yet persisted to the live queue**. It will be queued metadata-only by the next successful collector run. No third-party media is eligible for the official archive.

## Live repository state

- Main before this report commit: a2a34ae806c1eff9d3677d4d6030c1454fe35b8c; tree at that revision: 3632ac1f384c631f6a064265de72b57ea1c6de8c.
- Queue: **941 entries / 941 unique IDs**, blob 0b256ec8bb29eb7562f74eed3efc26abb6cd9eac, 4,144,984 Git bytes. No queue change.
- Manifest: **2,714 records / 2,712 unique IDs / 2,713 downloaded-status / 1 pending identity**, **1,819,848,171 manifest-declared bytes**; blob f887388d78c92e88edf6e2515435dd77c30c5dec, 5,299,494 Git bytes. The manifest blob is unchanged; declared bytes are not a fresh payload rehash.
- Tree: **4,406 entries**, **2,724 PDF paths**, **2,457 LFS pointer-text files**, and **267 ordinary Git PDF blobs**. The last documented pointer crosswalk remains 2,436 matched / 21 unmatched; matched pointer-declared payload is 1,556,439,188 bytes. No archive-wide LFS payload rehash was performed.
- New verified PDFs: **0**. Actual LFS payload bytes added: **0**. Collector attempts: **0**; collector retrieval failures: **0** because the collector never started.
- Notification 121/2026 live pointer re-fetched: OID 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f, declared size 421,278 bytes. DGIT(Systems) Notification 3/2026 live pointer re-fetched: OID 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15, declared size 929,515 bytes. Both pointer texts still match the prior manifest records; neither was requeued. Payloads were not re-downloaded or rehashed.

## Actions and source blockers

- Scheduled collector run #43968140279, attempt 2, failed before runner allocation; its job had no steps and log retrieval returned 404 BlobNotFound.
- Push-triggered collector run #43986355790, attempts 1 and 2, failed before runner allocation; no steps and log retrieval returned 404 BlobNotFound.
- Validation run #43986355631 also failed before runner allocation, with no steps and 404 BlobNotFound.
- These are Actions/runner-start failures, not collector retrieval failures. No runner-side host reachability test was possible. Research-reader access is not represented as runner access.
- Strict TLS remains enabled. No alternate write route, third-party archive, or TLS bypass was used.

## Historical backfill

No historical media or catalogue reconciliation advanced. Highest-value gaps remain: original/as-enacted Income-tax Act 1961 and amendment/commencement history; Income-tax Act 2025 commencement and amendment chain; year-wise Finance Acts/Bills/memoranda, especially 2009–2014 and the complete Finance Act 2010; Income-tax Rules 1962/2026, amending notifications, corrigenda, annual forms/schemas/validation rules; CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC Rules/circulars/orders; treaty protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decision bodies; 21 unmatched LFS pointers; and a full LFS payload rehash. **Coverage remains incomplete.**

## Official source links

- [eGazette](https://egazette.gov.in/)
- [Income Tax Department notifications](https://www.incometaxindia.gov.in/en/notifications)
- [Income Tax Department tax feeds](https://www.incometaxindia.gov.in/en/tax-feeds)
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/)
- [CBIC](https://www.cbic.gov.in/)
- [GST Council What’s New](https://www.gstcouncil.gov.in/en/what-s-new)
- [Supreme Court of India](https://www.sci.gov.in/)
- [Supreme Court latest orders](https://www.sci.gov.in/latest-orders/)
- [Official Supreme Court viewer for Diary No. 43631/2025](https://www.sci.gov.in/view-pdf/?diary_no=436312025&from=latest_judgements_order&order_date=2026-11-16&type=j)
- [Delhi High Court 17-Nov pronouncement list](https://delhihighcourt.nic.in/files/2026-11/announcements/jud_17112026.pdf)
- [CC-BY-4.0 secondary discovery index — discovery only](https://vidhipandit.com/case/sc-2026-insc-1222)
