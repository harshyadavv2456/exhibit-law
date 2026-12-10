# Live-first discovery and Finance Act 2025 archive reconciliation

**Run time:** 5 November 2026, 06:07 UTC (11:37 IST)  
**Main at start:** `1ddb52f023141a1d2baefbfb9f289e9a10cea0c5`  
**Tree at start:** `626da133c186694b862f31dc9a8589dd5d01d514`

## 1. New official releases

The official-source discovery interval 05:04–06:07 UTC produced no new primary-verified tax-law instrument, no individually verified substantive tax judgment, no new queue ID and no new PDF media.

Current official baselines:
- Income Tax Latest News remains dated 03-Nov-2026 (Notification 139/2026, instrument dated 30-Oct).
- CBIC Tax Information Portal's latest confirmed dated notification batch remains 28-Oct-2026.
- GST Council's latest visible press release remains the 57th-meeting recommendations dated 08-Oct; nonbinding until implemented.
- DGTR/SETU's 02–04 Nov entries are already represented; future-dated 07–08 Nov rows were excluded.
- The Supreme Court Latest Orders page returned “No records found” at 06:08 UTC; no new substantive tax judgment was verified from that endpoint.
- ITAT's 05-Nov entries are cause lists/pronouncement schedules, not individual orders.
- The Delhi High Court Latest Judgments page reconfirms CUSAA 92/2025 dated 04-Nov-2026, The Commissioner of Customs (Export) v. M/s G.D. Manglam Exim (now M/s Welldone Exim). This is the existing metadata-only watchlist item, not a new case since the previous check. No PDF was fetched because the Court's Terms & Conditions prohibit systematic database storage and require prior written permission.
- GSTAT's official E-Journal listing covers judgments through 31-Aug; no new individual judgment PDF was identified.
- CESTAT's 05-Nov display-board information is not a judgment.
- eGazette's latest visible Extraordinary Gazette row in the targeted check was a 03-Nov Ministry of Railways publication, not tax.

## 2. Actions #712

[Actions #712](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41974992285) was a manual `workflow_dispatch`, not a scheduled execution. It concluded successfully.

| Metric | Result |
|---|---:|
| Portal pages checked | 40 |
| Download attempts | 0 |
| Failed download attempts | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 310 |
| Per-item cooldown skips | 10 |
| Existing priority PDFs verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media/first-page failures | 0 |
| Pending constituent mappings | 2 |
| Pending explicit identity rechecks | 1 |

The 34,807,855 bytes are existing payloads reverified, not new uploads. The Finance Act 2025 was explicitly included in the priority LFS list and verified by pypdf first-page text.

Runner failures/blocks:
- Four GSTAT endpoints reported TLS handshake failures. TLS verification stayed enabled.
- Ten item-level cooldown skips involved eGazette and Income Tax.
- The headless Income Tax notification API was not checked under the active source cooldown.
- The post-run summary listed `www.incometaxindia.gov.in` as a source cooldown host while source/manual cooldown skip counts were zero; this is a metrics consistency issue, not an actual counted skip.
- 310 candidates were skipped for missing or restricted reproduction permission.

## 3. Finance Act, 2025 — correction to 11:05 IST checkpoint

The 11:05 IST note incorrectly said the Finance Act, 2025 was not yet committed to LFS. The live manifest, tree, pointer and Actions #712 logs prove it was already archived.

- Document ID: `finance-act-2025-enacted-gazette`
- Gazette ID: CG-DL-E-29032025-262125
- Act: Finance Act, 2025, Act No. 7 of 2025
- Publication/assent: 29-Mar-2025
- Path: `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf`
- Actual payload: 1,280,178 bytes
- SHA-256: `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`
- LFS pointer blob: 132 bytes
- Pointer OID and payload size match the manifest.

The source registry records a strict-TLS materialized-binary audit at 24-Oct-2026 18:36:26 UTC. The manifest records a later media audit at 01-Nov-2026 23:17:11 UTC. Actions #712 independently materialized and reverified the LFS object at 05-Nov 05:40:36 UTC, confirming the same 1,280,178 bytes, SHA-256 and first-page identity.

The separate 05-Nov 05:34 UTC sandbox report says its repeat retrieval used `-k`; that attempt is rejected and not relied upon. It made no repository or LFS changes and does not invalidate the earlier strict-TLS verification. The corrected detailed record is [finance-act-2025-verified.md](finance-act-2025-verified.md).

### Official alternate source lead

The Income Tax Department also hosts the same Gazette text at:

https://incometaxindia.gov.in/Documents/Act/Finance-Act-2025.pdf

The official PDF text view confirms Gazette ID CG-DL-E-29032025-262125, Act No. 7 of 2025, publication 29-Mar-2025 and section 1 commencement language. This is an official government-hosted source, not a third-party mirror. It has not been binary-downloaded or runner-TLS-verified.

The official Department disclaimer says commercial use of website content is prohibited without written permission. Its e-Filing copyright policy separately permits accurate reproduction with source acknowledgement but excludes third-party material. The applicable reuse position for this alternate and NeuroTrom's commercial archive/training use is not conclusively cleared. It remains a metadata-only alternate; no retrieval or reproduction should occur until written permission or a clearly applicable licence is recorded.

## 4. Live state

The recursive tree at run start was untruncated with 4,134 entries.

- Queue: 382 unique candidates (253 with PDF URLs; 129 without).
- Manifest: 2,704 records; 2,703 downloaded; one pending.
- Manifest-declared bytes: 1,814,974,366.
- Downloaded-record declared bytes: 1,814,152,498.
- Pending item: Titanium Dioxide Gazette 277401, 821,868 declared bytes, identity unresolved.

Stored integrity snapshot at 05:51:05 UTC:
- 2,492 tracked LFS objects.
- 2,703 manifest documents hash-checked; `full_hash=true`.
- 278 documents not in the search index.
- One pending manifest path on disk.

The same snapshot reported one local commit not yet pushed. Main advanced to `1ddb52f023141a1d2baefbfb9f289e9a10cea0c5` at 05:53:05 UTC, so that Git ahead/behind warning is stale and needs a fresh local integrity run.

## 5. Protected documents

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded. Their actual payloads, first-page identities and matching LFS pointers were reverified in Actions #712. Neither was requeued.

Notification 139/2026 remains unarchived; its previously verified binary is 320,031 bytes, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`. Its next eligible retry is 05-Nov-2026 10:33:31 UTC (16:03:31 IST), after the time of Actions #712.

## 6. Historical coverage

No historical candidate was added in this interval. The six 2009–2013 Finance Bill/direct-tax components remain rights-held. Outstanding priorities remain the original Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; original GST Acts and amendments; CBIC notifications/circulars/orders; treaties and protocols; annual forms/schemas/validation rules; substantive tax judgments; and the 278 archived-but-unindexed records.

No subject/year catalogue is declared complete. The backfill plan was reviewed and left unchanged because no historical catalogue addition was verified.

## 7. Repository changes

This checkpoint corrects the Finance Act status report, updates the source-registry alternate-source and rights notes, and refreshes `research/LATEST.md` and `research/COVERAGE.md`. The download queue and manifest are unchanged because no new candidate or media record was required. No PDF binary, LFS object or workflow YAML was changed.
