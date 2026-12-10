# Live-first official release and runner retry audit — 17-Nov-2026 23:03:53 UTC / 18-Nov-2026 04:33:53 IST

## Executive result

- **New official tax-law publications verified since the live 18:27:04 UTC checkpoint:** 0.
- **New queue IDs:** 0. The live queue remains 955 records / 955 unique IDs.
- **New verified PDF binaries:** 0.
- **Actual LFS bytes added in this run:** 0.
- **Historical candidates/PDFs added:** 0 / 0.
- **Coverage:** incomplete. This run did not treat catalogue titles, court-listing titles or nonbinding recommendations as enacted law or verified document media.

## Live main state at start

- Main commit: `e7b15bd6529bc91186ac8224aad272527cbd17b8`
- Main tree: `69b55d4570a119234159f197304a2481bfeb4537`
- Queue blob: `d0e6f02b6eed149f006e94fbfbaa8ab2cd78a83c`
- Manifest blob: `efbc04ab03bee1fd03b18e038a8d30b91ae470d8`
- Source registry blob: `aa5f33a359ad263e89aca17df4e904ae16394ced`
- Coverage blob: `a82eb8f46b9086837a9e7b6e1fb9c9125544610a`
- Backfill plan blob: `d61d26b0260e62e22f7c61aa72c6404cab843830`
- LATEST blob: `5f0798201460c0c151317cf1ca2670db7dbed0ee`
- Ingestion workflow blob: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

## New-publication discovery

The official Income Tax e-Filing Latest News page responded. Its newest dated statutory item remains Notification No. 141/2026 (issued 04-Nov-2026; listed 06-Nov-2026; effective 01-Apr-2026), followed by Notification No. 139/2026 (issued 30-Oct-2026; listed 03-Nov-2026). The 27-Oct-2026 Seventh Amendment Rules item is a proposal, not enacted law. No later dated tax instrument or form/guidance version was identified.

The official GST Council press-release page responded and still shows the 57th-meeting recommendations dated 08-Oct-2026 as its latest release. These recommendations are nonbinding unless and until implemented through an operative instrument.

The official Supreme Court Latest Orders page responded. The latest visible upload is Bhopal Municipal Corporation v Dr Subhash C. Pandey at 17-Nov-2026 19:22:50 IST; it is not a tax matter. Tax-related 17-Nov listings already represented in the queue include Commissioner of Income Tax v SDFC Ireland Ltd, ITC Ltd v Assistant Commissioner of Commercial Taxes, Deputy Commissioner of Income Tax v Zydus Infrastructure, Commissioner of Central Excise Thane II v ICICI Bank Ltd, Commissioner of Trade and Taxes v H.G. International, and other metadata-only order leads. No new tax-relevant listing after the 18:27 UTC checkpoint was found. Direct order PDFs and first-page identities for the existing leads remain unresolved; no holding is inferred from a case title.

Targeted current-date searches across Gazette, CBIC, GST Council, Supreme Court and tribunal sources yielded no additional verified in-scope publication. No Gazette index title was converted into a synthetic PDF URL or a legal classification.

Official source pages checked:
- Income Tax Department latest news: https://www.incometax.gov.in/iec/foportal/latest-news
- Supreme Court Latest Orders: https://www.sci.gov.in/latest-orders/
- GST Council press releases: https://gstcouncil.gov.in/press-release
- MEA Indian Treaties Database: https://www.mea.gov.in/treaty.htm

## Live queue and manifest

### Queue

- Records: **955**
- Unique IDs: **955**
- Duplicate/blank IDs: **0 / 0**
- Direct PDF URLs: **367**
- Candidate PDF URLs: **79** (74 candidate-only)
- No direct or candidate PDF URL: **514**
- Serialized UTF-8 size: **4,209,289 bytes**

The last integrity audit at 18:27:04 UTC confirms the queue counts above. The 18:27 portal discovery pass checked 60 pages, added zero new candidate IDs and enriched one existing metadata record.

### Manifest

- Records: **2,715**
- Unique IDs: **2,713**
- Downloaded: **2,714**
- Pending: **1**
- Declared document bytes: **1,820,048,742**

The last persisted manifest run summary is timestamped 18:27:33 UTC, not this run. It records 955 queued, 0 attempted, 0 new files, 0 bytes downloaded/archived, 0 downloader failures, 835 permission skips, 2 per-item cooldown skips (www.naa.gov.in and www.sci.gov.in), and 0 source/manual cooldown skips. Do not misreport these as new work performed during this 23:03 UTC audit.

### LFS/tree crosswalk

- PDF paths in the live tree: **2,725**
- LFS pointer text files: **2,458** (Git pointer-text bytes: 322,141)
- Ordinary Git-stored PDFs: **267** (Git blob bytes: 258,143,183)
- Manifest paths missing from the tree: **0**
- LFS pointer paths not linked to a manifest path: **21**

The 21 unmatched pointer paths are not 21 missing official archive documents: one is a second path for the already-manifested Finance Act, 2025 payload (same SHA-256 and pointer size); the other 20 are sample, synthetic or manual reference PDFs. Two duplicate manifest IDs remain: `tree-5a319ea84870e380` and `tree-62e34ef5e8c82fcd`. An archive-wide payload re-download/re-hash and pointer crosswalk is still outstanding.

## Protected notification checks

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain in the live manifest as `downloaded`; neither was requeued.

- Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The live LFS pointer OID and size match. The manifest's prior materialized-binary audit records the `%PDF-` signature, parsed first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)”, actual byte count and SHA-256.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The live LFS pointer OID and size match. The manifest's prior materialized-binary audit records the `%PDF-` signature, parsed first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98”, actual byte count and SHA-256.

The underlying payloads were not re-downloaded/re-hashed during this run; the current tree pointer texts were checked and match the manifest hashes/sizes.

## Historical backfill

No historical candidate or PDF was added in this run.

Finance Act, 2010 (Act No. 14 of 2010) is present as downloaded from an official Meghalaya Gazette republication: 200,571 bytes, SHA-256 `b4bf6284a7526563eb916229b9b32a8fcb10bad14aec827fb89f66ebfa3eab75`, with matching LFS pointer and recorded first-page identity verification. This is **not** the original Gazette of India binary, and the payload was not re-downloaded in this run.

The Finance Act, 2025 enacted-Gazette record remains downloaded from the official Gazette URL `https://egazette.gov.in/WriteReadData/2025/262125.pdf`: 1,280,178 bytes, SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`. Its manifest media-verification record and LFS pointer agree; the extra unmatched pointer path is an alias to this same payload.

Highest-value outstanding gaps:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment chain; the surfaced India Code text is a later consolidated/annotated layer.
2. Income-tax Act, 2025 commencement, amendment and version history.
3. Finance Acts, Bills and memoranda for 2011–2014 and other unreconciled years.
4. Income-tax Rules, 1962 and 2026, amending notifications/corrigenda, and annual forms, instructions, schemas and validation rules.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders.
6. Treaty texts and protocols, including DTAA/TIEA/MoU changes.
7. A substantive, searchable corpus of signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.

## Source failures and access limits

The 18:27:04 UTC portal-discovery record is important: 60 pages checked; 0 new candidates; 1 existing record enriched; 6 index failures; 11 legacy Income Tax headless API requests returned HTTP 403; four GSTAT pages returned TLS handshake failures; the DGTR contact page timed out. One Income Tax RSS feed returned HTTP 403 and the remaining three feeds were skipped after the same-run host failure. No persistent manual/source cooldown was active in the persisted queue/manifest summary despite these failures; avoid repeatedly querying the legacy host and use the current e-Filing portal where possible.

During this run, the direct ITAT notice-board open timed out. CESTAT final-order search remains CAPTCHA-gated in the latest recorded observation; no bypass was attempted. eGazette direct access and CBIC Tax Information Portal direct retrieval have prior timeout/TLS blockers; India Code's original as-enacted binary remains unresolved. These are not runner-side observations.

## GitHub Actions

Workflow run [#965](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44018057682) had already failed before runner allocation across its earlier attempts. One authenticated rerun was accepted; replacement job `134439916631` completed with **failure and zero steps**. Its log endpoint returned **404 BlobNotFound**. No runner-side source probes, collector execution, PDF attempts or LFS writes occurred in that retry.

The live workflow file still contains the hourly cron `21 * * * *` UTC and runs eGazette/portal/Supreme Court/Gazette discovery before priority LFS checks and PDF ingestion. No workflow configuration change was made.

## Repository writes in this audit

- Updated `research/source-registry.json` with this timestamped discovery, live queue/manifest/tree snapshot, source blockers, protected-notification pointer checks and the Actions retry outcome.
- No change was made to the queue or manifest because no new candidate or verified PDF was found.
- No PDF binary or LFS object was written.
- Coverage remains incomplete; do not infer completeness from queue size or workflow status.


## Follow-up: latest scheduled Actions run #973

A fresh Actions run-list check after the initial report found scheduled run [#973](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44194902036), created 17-Nov-2026 22:56:56 UTC on the same main SHA. It completed with failure. One authorized rerun was accepted; run attempt 2 also completed with failure at 23:16:59 UTC.

- Attempt 1 job: `134433632349`, zero steps.
- Attempt 2 job: `134444318742`, zero steps.
- Attempt 2 job-log retrieval: 404 BlobNotFound.
- No runner-side probes, collector execution, PDF attempts or LFS writes occurred in either attempt.

A separate one-time retry of older run #965 also failed with zero steps (job `134439916631`, log retrieval 404). No further manual retries were launched; the hourly scheduled workflow remains configured to retry on later runs. These runner-allocation failures do not establish any official host result and do not justify disabling TLS or bypassing source controls.
