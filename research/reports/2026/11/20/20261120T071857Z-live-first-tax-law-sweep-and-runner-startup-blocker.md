# Live-first tax-law release sweep and pipeline audit

Checked: 2026-11-20 12:48:57 IST / 2026-11-20T07:18:57Z.
Discovery window: 2026-11-20T06:07:56Z to 2026-11-20T07:18:57Z (previous persisted live-first checkpoint to this check).

## New official publications

**New in-scope publications verified: 0. New queue candidates added: 0. New verified PDF binaries: 0. Actual LFS payload bytes added: 0.**

This is not a claim that every official catalogue was exhaustively checked: several primary endpoints timed out or were inaccessible.

- **Income Tax Department e-Filing:** the official Latest News page responded. Its latest dated statutory update remains 06-Nov-2026, describing Notification No. 141/2026 dated 04-Nov-2026. No later dated item appeared on the page.
- **CBIC:** the Tax Information Portal search result surfaced Notification 10/2026-Central Tax (Rate), dated 28-Oct-2026, as the latest visible dated update. The direct portal open timed out, so this is not a complete CBIC catalogue sweep.
- **GST Council:** the official homepage and the 57th-meeting press release/FAQ responded. The latest substantive recommendations identified remain dated 08-Oct-2026 and are recommendations, not enacted law.
- **Supreme Court:** the Latest Orders page responded. Its newest visible upload was 20-Nov-2026 11:14:57 IST (05:44:57Z), before the previous 06:07:56Z checkpoint; no new tax-relevant substantive order body was verified in this window.
- **ITAT:** the current notice-board search result showed 19-Nov uploads for pronouncement/cause lists. These are not signed individual judgments and were not counted as substantive case-law releases.
- **CESTAT:** the official homepage and daily/final-order search pages responded, but the order searches are CAPTCHA-gated; no bypass was attempted and no individual order body was retrieved.
- **eGazette, India Code and MEA treaty source:** the eGazette homepage timed out; the India Code Act handle and direct PDF timed out; the MEA treaty page was inaccessible. No Gazette or treaty negative-completeness claim is made.

## Live repository snapshot

- Main commit at start: 09f08a16656cc659de7a5a41355df80fb238bc01. Root tree: 11ba2811b8f2bf3214cf5d6539ab7d48b87287a4; 4442 entries.
- Queue: 1015 records / 1015 unique IDs / 0 duplicates; 370 direct-PDF URLs; 103 candidate-PDF URLs (98 candidate-only); 547 with neither URL.
- Manifest: 2716 records / 2714 unique IDs / 2 duplicate IDs; 2715 downloaded; 1 pending. Declared bytes: 1820669294; downloaded-status declared bytes: 1819847426; pending declared bytes: 821868.
- Tree PDF paths: 2726; LFS pointer-text paths: 2459 (322272 pointer-text bytes); matched manifest pointer paths: 2438; unmatched pointers: 21; ordinary Git PDFs: 267 (258143183 bytes).
- Manifest PDF records: 2705; missing manifest paths: 0; unindexed PDF paths: 21 (1 official, 20 sample). The unindexed official path is documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf.
- Manifest-declared bytes associated with matched LFS pointer paths: 1557260311. This is pointer/manifest metadata, not a fresh LFS payload re-hash. Explicit media_verification records: 33, with 36369157 actual bytes recorded; this is not archive-wide verification.

## Ingestion and workflow status

- The manifest's last recorded collector summary is 2026-11-20T06:16:43Z: 0 attempted entries, 0 new files, 0 bytes downloaded, 0 bytes archived, 0 document-attempt failures, and 883 permission-gate skips. The legacy Income Tax host remains on manual HTTP 403 cooldown until 2026-11-20T19:43:12Z.
- GitHub Actions run #983 (https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44667720635) failed on both attempts before runner allocation. Attempt 1 job 136061006018 had runner_id=0 and zero steps; attempt 2 job 136118524068 also had no steps. Both authorized log downloads returned 404 BlobNotFound. No collector download attempts or runner-side host tests occurred.
- New verified PDFs: 0. Actual LFS bytes added in this run: 0. The failed Actions startup is an infrastructure/runner allocation failure, not a document-level download failure.
- The workflow file still declares cron 21 * * * * UTC and places discovery before ingestion. The separate hourly automation was confirmed enabled; no schedule was changed.

## Protected documents

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded in the live manifest. Their current Git LFS pointer text OIDs and sizes match the manifest: 421,278 bytes and 929,515 bytes respectively. Neither was requeued or re-downloaded.

## Source hosts and blockers

- Official web-reader pages that responded: www.incometax.gov.in/iec/foportal/latest-news; gstcouncil.gov.in; www.sci.gov.in/latest-orders; cestat.gov.in. ITAT's notice-board listing was surfaced by search, but its direct open timed out.
- Web-reader timeouts/inaccessibility: egazette.gov.in; taxinformation.cbic.gov.in; indiacode.nic.in; www.mea.gov.in; direct ITAT notice-board open. www.incometaxindia.gov.in returned 403 on /en/notifications and remains on the recorded cooldown.
- The last recorded portal-discovery sweep (06:16:12Z) checked 60 pages, queued 0 new candidates and enriched 1 existing metadata candidate; it recorded 6 index failures, including four GSTAT SSL handshake failures and one DGTR timeout. Those observations are not GitHub Actions runner tests.
- No official host is claimed as runner-working or runner-failing in this run because the Actions job never allocated a runner.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and its complete amendment, commencement and savings chain.
2. Original Income-tax Rules, 1962 promulgation (S.O. 969(E), 26-Mar-1962), version cut-offs, amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2014 and the original Finance Act 2010; keep Bills/memoranda separate from enacted law.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 commencement, transition, amendment, corrigendum, form and schema history.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU treaty texts and protocols with signature, entry-into-force and effective dates distinguished.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders; exclude cause lists and viewer shells.
8. Reconcile the 21 unmatched LFS pointer paths and perform a full payload re-download/re-hash.

Coverage remains incomplete. No queue, manifest, PDF binary or LFS object was changed by this audit.