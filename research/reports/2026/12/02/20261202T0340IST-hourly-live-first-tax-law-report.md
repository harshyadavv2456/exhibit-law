# NeuroTrom Tax-Law Collector — Live-first run
**Run checkpoint:** 2 December 2026, 03:40 IST  
**Latest confirmed collector workflow:** scheduled run #1047, 2 December 2026 02:53:55–02:57:58 IST  
**Repository:** `harshyadavv2456/NeuroTrom-legal`, branch `main`

## New-publication discovery

No tax-law publication dated after the previous successful collector check (#1047) was confirmed in the 03:40 IST recheck. Official eGazette recent uploads still show 1-Dec as the latest dated tax-relevant entries; Income Tax Department Latest Updates still shows 6-Nov; CBIC Tax Information Portal latest dated updates still show 28-Oct; GST Council's latest substantive release is the 57th-meeting recommendations/FAQ (nonbinding explanatory material); Supreme Court latest orders remain dated 1-Dec.

Official sources checked:
- eGazette recent uploads: https://egazette.gov.in/RecentUploads.aspx?Category=5
- Income Tax Department: https://www.incometax.gov.in/iec/foportal/
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/
- GST Council FAQ/What's New: https://gstcouncil.gov.in/faq
- Supreme Court latest orders: https://www.sci.gov.in/latest-orders/

Previously surfaced 1-Dec Gazette candidates remain metadata-only pending canonical queue identity and media verification: Gazette 278355 (CBDT corrigendum, G.S.R. 1022(E), Notification 160/2026) and 278352 (CBIC Customs Rules for fish harvested by Indian-flagged vessels beyond territorial waters). They are not counted as newly discovered this pass.

A useful high-priority retroactive instrument was rechecked on the official Gazette PDF: Gazette ID 278301, Notification 29/2026-Customs (ADG), G.S.R. 1018(E), dated 30-Nov-2026. It rescinds Notification 14/2026-Customs (ADG) dated 3-Jul-2026, subject to the saving clause for acts already done or omitted before rescission. This is not newly published since #1047. The large queue body could not be parsed through the connector, so whether its canonical queue ID is already present is not independently confirmed; no duplicate was added. Official PDF: https://egazette.gov.in/WriteReadData/2026/278301.pdf

## Latest scheduled Actions run #1047

Run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46748383309  
Conclusion: success. Discovery and verification steps executed; success did not represent new ingestion.

Discovery results from the run:
- Live eGazette: 0 new candidates queued; 3 already queued.
- Official portal sweep: 60 pages checked; 0 new direct PDFs; 2 existing candidates enriched; 6 HTML index failures. Income Tax headless check was skipped under manual cooldown through 2026-12-02 04:18:36 UTC (09:48:36 IST).
- Supreme Court tax-order discovery: 15 tax/revenue listing candidates examined (14 dedicated latest-orders entries plus 1 homepage item); 0 direct PDF URLs resolved, 0 new candidates, 0 PDFs archived. Listings/viewer pages remain metadata only.
- DGTR/SETU pages were checked; 0 new candidates were found.
- Historical Gazette queue step: no new eligible eGazette PDFs or metadata enrichments; queue already contained 1,072 entries.

## Ingestion and LFS verification

| Metric | Verified |
|---|---:|
| New PDF binaries archived | 0 |
| New manifest records | 0 |
| Actual new LFS payload bytes uploaded | 0 |
| Download attempts | 0 |
| Retrieval/validation failures | 0 |
| Permission skips | 937 |
| Per-item retry cooldown skips | 4 |
| Queue after run | 1,072 |

The priority LFS verification step independently re-downloaded and verified 33 existing LFS objects totalling 36,369,157 bytes. These bytes were fetched to the runner and verified, not newly uploaded to LFS. One additional object (Gazette 277401, Titanium Dioxide ADD candidate) remains pending full legal-classification/identity recheck. Notification 121/2026 and DGIT(Systems) Notification 3/2026 passed the configured priority LFS identity checks and were not requeued.

The permission gate is the main no-progress blocker: 937 candidates lacked an identified reproduction licence, had explicit prior-permission requirements, or remained under source-terms review. Direct linking is distinct from permission to reproduce/host media.

## Live repository state

- Live main SHA after run #1047: `a239387c2a55c2e6b3b0e9ebf8d1f02006bccc4d`
- Main tree SHA: `e90831d40565325f06f954bbf64c07ad05b7913c`
- Queue blob SHA: `2e15d4a9d7bcd47c68d4645b4b4012035a258ca8` (4,690,362 bytes)
- Manifest blob SHA: `112f004e24afe797c43fa0ffde008b11fba70928` (5,312,188 bytes)
- Source registry blob SHA: `7b164880eb5a55d87ef77d8dd49fad4a789867f4` (3,558,710 bytes)
- Workflow blob SHA: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

The live queue count of 1,072 is confirmed by the #1047 workflow log. The 5.3-MB manifest body and 4.69-MB queue body again returned empty through the authorized file connector, so a full fresh JSON parse was not possible. Last parsed manifest snapshot remains 2,716 records / 2,714 unique IDs, 2,715 downloaded-status and 1 pending; declared bytes including the pending record: 1,820,669,294. These are carried-forward manifest claims, not independently audited total LFS payload bytes. Pointer text size is not payload size.

## Source host status

- eGazette listing: strict-TLS discovery step succeeded on runner; 0 new candidates, 3 already queued. Direct candidate PDFs were not downloaded this run.
- Supreme Court: official latest-orders/homepage responded; 15 tax/revenue listing candidates examined; direct PDF links not resolved.
- DGTR/SETU: official pages checked; no new direct PDFs. Prior permission requirements remain.
- Income Tax: headless portal check was not performed due manual source cooldown until 09:48:36 IST; no API failures were reported for that skipped check.
- CBIC: portal page was reachable in fresh web check; latest dated entry remains 28-Oct. Runner direct download was not attempted.
- GST Council: FAQ page accessible; 57th-meeting FAQ is nonbinding explanatory material, not a notification.
- eGazette 278301 PDF was parsed by the official-source web index, but this is not runner-side binary validation or archive ingestion.

No TLS verification was disabled. Previous GSTAT issuer-certificate failures and Income Tax RSS HTTP 403 remain carried-forward blockers; they were not freshly probed in this run.

## Historical coverage

Subject/year catalogue families reconciled in this pass: **0**. Highest-value gaps remain:
1. Income-tax Act 1961 and Act 2025 as-enacted texts, amendment chains and effective dates.
2. Income-tax Rules 1962/2026, amendments and corrigenda.
3. Finance Acts, Bills and memoranda year by year, correctly labelled.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC rules, circulars, notifications, orders and corrigenda.
6. Treaties, DTAA/TIEA protocols and MoUs.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments/orders.
9. Complete LFS payload/hash audit and duplicate manifest-ID reconciliation.

## Automation

The saved automation `6ac9af98c9288191b95e40566b31c74b` was read and remains enabled with its hourly recurrence and no end date. It was not paused or cancelled.

No new PDF media was archived. Coverage remains incomplete.
