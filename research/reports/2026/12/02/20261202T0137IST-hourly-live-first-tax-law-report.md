# NeuroTrom Tax-Law Collector — 2 December 2026, 01:37 IST

## Executive result

This pass discovered **6 new 1-Dec Gazette publication candidates** for the tax/customs corpus and recorded them in a metadata-only addendum: [candidate shard](../../../download-queue-addenda/2026-12-02/20261202T0137IST-live-first-tax-law-discovery.json).

- New verified PDF binaries: **0**
- New manifest records: **0**
- Actual LFS payload bytes added: **0**
- Collector download attempts / failures in this pass: **0 / 0** (no Actions runner was invoked from the available connected GitHub actions tools)
- Historical subject/year catalogue families reconciled: **0**
- Canonical queue mutation: **0**; addendum is explicitly `merge_on_main:false`

## New publication candidates

The following items are newly surfaced since the 00:36 IST checkpoint. Gazette index metadata and searchable transcriptions were used for discovery only; no candidate is counted as archived without the required runner-side binary and identity validation.

1. **Gazette 278355 — CBDT corrigendum, G.S.R. 1022(E), Notification 160/2026, 1-Dec-2026.** The corrigendum states that G.S.R. 1016(E) / Notification 155/2026 (Income-tax Ninth Amendment Rules, 2026; Gazette 278237/278311) is null and void. This is a high-priority version/status correction. Preserve the original Ninth Amendment document as historical publication, but do not treat it as operative after the corrigendum. Official eGazette index: https://egazette.gov.in/ ; direct candidate PDF: https://egazette.gov.in/WriteReadData/2026/278355.pdf . Text transcription corroboration: https://gazettetracker.com/g/CG-DL-E-01122026-278355 .

2. **Gazette 278347 — Income-tax (Tenth Amendment) Rules, 2026, G.S.R. 1020(E), dated 30-Nov and indexed as published 1-Dec.** Reported to insert Rule 281B and prescribed information/form requirements for non-residents claiming exemption under Schedule IV [Table 13B] of the Income-tax Act, 2025. Commencement is reported as publication; exact form number and official first-page identity remain pending. Candidate PDF: https://egazette.gov.in/WriteReadData/2026/278347.pdf . Text transcription: https://gazettetracker.com/g/CG-DL-E-01122026-278347 .

3. **Gazette 278344 — S.O. 6507(E), Notification 159/2026.** Statue of Unity Area Development and Tourism Governance Authority under Schedule VII [Table 42] of the Income-tax Act, 2025; reported effective for Tax Year 2026-27 subject to conditions. Candidate PDF: https://egazette.gov.in/WriteReadData/2026/278344.pdf . Text transcription: https://gazettetracker.com/g/CG-DL-E-01122026-278344 .

4. **Gazette 278345 — S.O. 6506(E).** Statue of Unity Area Development and Tourism Governance Authority notification under the Income-tax Act, 2025 saving provision, with purposes under section 10(46A) of the Income-tax Act, 1961; reported deemed applicable to AY 2026-27. Notification number and exact operative text require official PDF verification. Candidate PDF: https://egazette.gov.in/WriteReadData/2026/278345.pdf . Text transcription: https://gazettetracker.com/g/CG-DL-E-01122026-278345 .

5. **Gazette 278349 — continuation of anti-dumping duty on certain flat rolled aluminium products.** Customs/trade-remedy candidate; notification number, scope table and effective date remain pending official first-page/operative-text verification. Candidate PDF: https://egazette.gov.in/WriteReadData/2026/278349.pdf . Indexed text: https://gazettetracker.com/g/CG-DL-E-01122026-278349 .

6. **Gazette 278352 — Fish Harvested by Indian Flagged Fishing Vessels Beyond Territorial Waters of India Rules, 2026.** CBIC customs rules under the Customs Act, 1962; the official eGazette Recent Gazette(s) listing surfaced the exact title/date/Gazette ID. Candidate PDF: https://egazette.gov.in/WriteReadData/2026/278352.pdf . Official recent uploads: https://egazette.gov.in/RecentUploads.aspx?Category=5 .

Prior metadata candidates 278307, 278319 and 278304 were not re-added. Gazette 278311 is an alias/republication of already-known Notification 155/2026 and is not a second legal document; its status is linked to new corrigendum 278355.

## Live repository state

At run start, the current main tree and current large-file blob identifiers were re-fetched:

- Latest observed commit before this run: `e41ee0e26811913c3e70b6bce9d3dcdb27bb4114`
- Queue blob SHA: `56f6a93ba0ff7afc4e7c11031f144927ef7d43db`
- Manifest blob SHA: `112f004e24afe797c43fa0ffde008b11fba70928`
- Source-registry blob SHA: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`

The authorized GitHub file connector returned empty bodies for the 3.9 MB queue and 5.3 MB manifest. Therefore I did **not** overwrite either with incomplete data and could not check duplicate membership against the full canonical queue.

Last successfully parsed queue/manifest snapshot from Actions run #1046 (1-Dec 18:35 UTC manual dispatch; not scheduled):

- Queue: **1,072** pending entries; this count is carried forward, not freshly parsed from the body.
- Manifest: **2,716 records / 2,714 unique IDs**, 2,715 downloaded-status and 1 pending identity verification.
- Manifest-declared bytes: **1,820,669,294** including the pending record. This is a manifest claim, not actual total LFS payload size.
- Git tree: 2,439 PDF pointer paths and 319,680 bytes of pointer text; pointer text is not PDF media.
- Run #1046 fetched and verified 33 existing LFS objects (**36,369,157 bytes read for verification**); this is not new upload volume and not a complete LFS audit.

## Actions/workflow evidence

The latest confirmed collector run in the prior live report is [#1046](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46716464031), a manual dispatch with success conclusion but **0 eligible attempts, 0 new PDFs and 0 new bytes**; it had 937 permission skips and 4 retry-cooldown skips. The latest observed scheduled run remains [#1039](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46561097535), which allocated a runner but failed in `test_queue_official_portal_backfill.py` (1 KeyError and 2 assertions), so discovery, LFS audit and ingestion were skipped. No later Actions run could be verified through the connected Actions API in this pass. The workflow YAML still declares hourly cron `21 * * * *` UTC; the cron declaration alone does not prove schedule delivery.

## Source status

Web-reader discovery this pass reached the official eGazette index/search, Income Tax e-Filing portal, CBIC Tax Information Portal, GST Council and Supreme Court/ITAT public pages. Latest indexed official portal updates carried forward: Income Tax e-Filing 6-Nov-2026, CBIC Tax Information Portal 28-Oct-2026, GST Council 57th-meeting recommendations 8-Oct-2026 (recommendations/FAQs are nonbinding until implemented).

No runner-side host probe occurred in this pass. Prior runner evidence from #1046: eGazette listing, Income Tax e-Filing, CBIC/GST, GST Council, DGTR/SETU, Supreme Court and India Code home responded with TLS verification enabled; GSTAT endpoints failed certificate verification, Income Tax RSS returned HTTP 403, and a DGTR contact page timed out. These are prior observations, not fresh tests.

## Historical backfill

No catalogue family was reconciled. Highest-value gaps remain the as-enacted Income-tax Acts 1961/2025 and amendment/commencement chains; Income-tax Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; GST Acts and post-2017 CBIC instruments/corrigenda; treaties/protocols/TIEAs/MoUs; annual forms/instructions/FAQs/schemas/validation rules; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and complete manifest-to-LFS object/hash reconciliation.

No completeness claim. Protected Notification 121/2026 and Notification 3 of 2026 were not requeued.
