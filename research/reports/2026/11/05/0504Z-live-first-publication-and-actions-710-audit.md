# Live-first publication and archive audit — 5 November 2026, 10:34 IST

## Current-run result

- Discovery interval: 2026-11-05 04:37:44Z–05:04:00Z.
- New primary-verified tax-law instruments: **0**.
- New individually verified substantive tax judgments: **0**.
- New queue IDs: **0**.
- New verified PDFs: **0**.
- Actual new Git LFS payload bytes: **0**.
- No repository media was downloaded or added in this interval.

## Official-source discovery

- Income Tax Department: latest dated item remains the 03-Nov-2026 update for CBDT Notification 139/2026, dated 30-Oct-2026. It introduces Rule 189A and Form 112A under the Income-tax Act, 2025. The notification remains queued and unarchived. https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC Tax Information Portal: latest visible dated batch remains 28-Oct-2026, including Notification 10/2026-Central Tax (Rate). No newer tax notification/circular was primary-verified. https://taxinformation.cbic.gov.in/
- GST Council: latest visible press release remains the 57th-meeting recommendations dated 08-Oct-2026. Recommendations are nonbinding until implemented through operative instruments. https://gstcouncil.gov.in/press-release
- DGTR SETU: current catalogue shows four 04-Nov entries (Caprolactam methodology, Soda Ash final findings, Pentaerythritol methodology, and Copper Tubes/Pipes questionnaire extension). These are existing candidates, not new queue additions. Rows dated 07–08 Nov are future-dated relative to this check and were not treated as already published. https://www.setu.dgtr.gov.in/Notifications
- ITAT: latest visible items for 05-Nov are revised cause lists and pronouncement schedules, not individually identified substantive orders. https://itat.gov.in/
- Supreme Court: visible 04-Nov updates are procedural/listing material; no new substantive tax judgment was individually verified in the latest panel. https://www.sci.gov.in/
- CESTAT: 05-Nov display-board material is court-activity information, not an order/judgment. https://cestat.gov.in/
- GSTAT: the public homepage advertises an e-Journal reporting judgments through 31-Aug-2026; no new individual judgment PDF was identified. The runner still cannot retrieve GSTAT catalogue endpoints with verified TLS. https://gstat.gov.in/
- eGazette: latest visible Extraordinary Gazette item in the current search was a 03-Nov Ministry of Railways publication, not a tax instrument. https://egazette.gov.in/

No title, cause list, hearing date, Gazette index row, or nonbinding recommendation was promoted to an enacted-law or verified-media record.

## GitHub Actions #710

- Run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41968711874
- Event: manual workflow_dispatch; conclusion: success.
- Runner discovery: 40 portal pages checked; 0 new candidates queued.
- Download attempts: **0**; failed download attempts: **0**.
- New verified PDFs: **0**; new LFS payload bytes: **0**.
- Per-item retry-cooldown skips: **10** (eGazette and Income Tax hosts).
- Source-cooldown skips: **0**; active host noted: www.incometaxindia.gov.in.
- Existing priority LFS media: **30 PDFs verified**, **34,807,855 existing payload bytes** reverified, 0 media/first-page failures.
- Pending identity/classification work: 2 constituent-instrument mappings and 1 explicit recheck; the latter was not counted as verified.

Runner errors:
- Four GSTAT endpoints failed strict TLS with CERTIFICATE_VERIFY_FAILED.
- The CBIC HSN/cess explorer endpoint also failed strict TLS during the run.
- The Income Tax headless notification API returned an empty response. The crawler then respected the active manual source cooldown through 2026-11-06T01:38:15Z. This was a discovery/API failure, not a PDF download attempt.
- TLS verification remained enabled. No CAPTCHA or access restriction was bypassed.

The 34,807,855 bytes are existing payloads reverified, not new uploads.

## Live Git state and archive counts

- Main SHA at start/end of this checkpoint: 8f0ca00f0669365bb3877f609dac827baeaabdd1.
- Recursive tree SHA: 553bfe9768f114caab9f665999b4c507780a7f50.
- Tree entries: **4,132**, untruncated.
- Queue blob: 3ad9051ab532aa47676fa7c1a67d56faea5e5822 (1,479,725 bytes).
- Manifest blob: 7098b941f5acdbdfc9e5d95eaedf77dc066d4a53 (5,197,417 bytes).
- Source-registry blob: baca0720f228faa67cf3f5a1756e5d69ba8e8434.
- Workflow blob: a22d9ce90950876d916e6e5de9695d65ccb3a2fa.

Latest committed summary and Actions evidence:
- Queue: **382 unique candidates** (253 with PDF URLs; 129 without).
- Manifest: **2,704 records**, **2,703 downloaded**, **1 pending**, **1,814,974,366 declared bytes**.
- The current manifest's 04:37:57Z summary records 382 queued, 0 attempted and 382 remaining.
- The large queue and manifest bodies were returned empty by the connected file reader; counts above are carried from the latest committed summary and verified commit diff, not from a fresh full JSON parse. The intervening main-branch diff changed timestamps/discovery-summary fields, not the documents array.

The pending manifest record remains Titanium Dioxide Gazette 277401. Its 131-byte Git LFS pointer has OID 0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84 and declared payload size 821,868 bytes, but the first-page identity/classification remains unverified. It is not counted as downloaded/verified media.

Protected records:
- Notification 121/2026: 421,278-byte payload; live 131-byte LFS pointer OID/size matches the manifest; Actions #710 independently reverified the payload and first-page identity.
- DGIT(Systems) Notification 3 of 2026: 929,515-byte payload; live 131-byte LFS pointer OID/size matches the manifest; Actions #710 independently reverified the payload and first-page identity.
- Neither was requeued.

Latest recorded integrity snapshot (04:38:22Z) reports 2,492 tracked LFS objects, 2,703 manifest documents, 2,703 hashes checked, full_hash=true, 278 archived documents not yet in the search index, and one pending manifest path on disk. This is the repository's recorded snapshot, not a newly rerun full LFS audit.

## Historical backfill

No new historical candidate or PDF was added in this interval. The six 2009–2013 Finance Bill/direct-tax components remain rights-held with candidate URLs only. Highest-priority gaps remain:
1. Original Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules 1962/2026.
3. Year-wise Finance Acts, Bills and memoranda.
4. Original GST Acts and post-2017 amendments.
5. CBIC notifications, circulars, orders and customs instruments.
6. DTAA/TIEA/MoU treaty texts and protocols.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments, subject to source permissions.
9. Reconcile the 278 archived-but-unindexed records into a searchable corpus.

The ITR-7 post-processing FAQ remains historical official guidance; its PDF path indicates 2023-11, while the help page review date is 05-Nov-2026. The PDF's own publication date is not established. The GST Council 2026-08 Consultant Grade-1 vacancy candidate remains scope-review only, first-page identity unverified, and reproduction-permission required. Neither is treated as new tax law or archived media.

No subject/year catalogue is declared complete.

## Schedule observations

- The authoritative workflow YAML still declares cron 21 * * * * UTC and workflow_dispatch.
- Latest observed scheduled run in the first 100 runs: #705 at 02:31:27Z. #710 was manual; no later scheduled event appeared in the returned run list.
- The next configured cron slot after this check was 05:21Z; it had not yet occurred at 05:04Z.
- The GitHub workflow enabled-state API flag could not be read through the available connector. The separate hourly automation remains enabled; no pause, cancellation or schedule change was made.