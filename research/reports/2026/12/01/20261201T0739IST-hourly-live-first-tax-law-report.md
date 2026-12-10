# Hourly live-first tax-law collector report — 1 December 2026, 07:39 IST

## Executive delta

- New official Indian tax-law instruments or substantive tax judgments confirmed as newly published since the 02:37 IST checkpoint: **0**.
- New verified PDF binaries / new manifest records / actual LFS payload bytes added: **0 / 0 / 0 confirmed**. This run did not execute the repository media-ingestion workflow; the connected GitHub integration cannot enumerate or dispatch Actions runs. No current runner result or LFS transfer is inferred.
- Historical subject/year catalogue families reconciled: **0**.
- No candidate was newly inserted into the canonical queue. Existing candidates were rechecked for duplication; the queue and manifest bodies remain unavailable through the authorized file connector, so no unsafe read-modify-write was attempted.
- The recurring collector automation remains enabled. The repository workflow retains its hourly schedule.

## New-release discovery and triage

### Gazette / CBIC

The official Gazette PDF text retrieval for **Notification No. 08/2026–Central Tax, G.S.R. 1006(E), Gazette 278173** confirms:

- Instrument: Central Goods and Services Tax (Second Amendment) Rules, 2026.
- Date: 25-Nov-2026.
- Amendment: substitutes CGST Rules, 2017, rule 20(5)–(6), on cancellation of registration.
- Commencement: **1-Dec-2026**.

Official source: https://egazette.gov.in/WriteReadData/2026/278173.pdf

This is a high-impact effective-date update today, but **not a new discovery**: it was already identified in prior collector reports and metadata shards. Its official searchable text is now independently visible through the web PDF reader, but no raw PDF binary was retrieved into the runner/container, no local `%PDF-` signature or first-page parse was performed, and no final redirect URL, byte count, SHA-256 or LFS object was verified. It remains pending media and rights validation, not archived.

The corrigendum **G.S.R. 1005(E), Gazette 278172**, dated 25-Nov-2026, to Notification 05/2026-Central Tax, is likewise previously discovered and remains pending binary/identity validation:
https://egazette.gov.in/WriteReadData/2026/278172.pdf

The two 30-Nov Gazette candidates, IDs **CG-DL-E-30112026-278301** (Glufosinate rescission / anti-dumping listing) and **CG-DL-E-30112026-278319** (Tariff Value Notification), were already recorded in the prior checkpoint. No additional 1-Dec tax-law Gazette instrument was confirmed in the official listing results reviewed. No third-party mirror was used as official evidence.

### Income Tax Department / CBDT

The official Income Tax Department notifications landing page was checked:
https://www.incometaxindia.gov.in/en/notifications

Its dynamic listing did not expose a reliable latest dated item in the retrieved page. No new dated CBDT circular/notification was confirmed for this interval. This is a bounded listing check, not proof that no item exists elsewhere on the Department's site.

### GSTAT

The official GSTAT “What's New” result currently shows **30-Nov-2026** beside “Reconstitution of Benches and revised classification of categories of cases”; a detail page displays **01-Dec-2026**. The official Public Announcements archive still lists the item dated **01-Aug-2026** and links to the same Office Order No. 4/GSTAT/PB/2026, signed 29-Jul-2026 and effective 1-Aug-2026. The source displays conflicting listing dates, not evidence of a new/revised order. Preserve the discrepancy; do not create a duplicate candidate.

Official references:
- https://www.gstat.gov.in/Whats-new
- https://www.gstat.gov.in/announcements
- https://www.gstat.gov.in/uploads/announcements/178556473875Roster%20Arrangemnet.pdf

GSTAT's E-Journal announcement continues to report judgments through 31-Aug-2026; case-level signed decision inventory remains a historical gap.

### Courts / other official listings

The Supreme Court Latest Orders page shows uploads through 30-Nov-2026, including income-tax and GST case listings. These are candidate discovery signals only; a cause list or upload index is not a substantive signed order. The tax/revenue cases surfaced in the previous collector checkpoint were already staged for case-level verification. No new substantive tax judgment dated or uploaded since the previous checkpoint was confirmed.

Official source: https://www.sci.gov.in/latest-orders/

CBIC Tax Information Portal's indexed Latest Updates still showed dated entries through **28-Oct-2026**. GST Council's press-release index still showed the 57th-meeting recommendations dated **08-Oct-2026**. Neither yielded a new release in this interval.

## Live repository and protected media state

Latest observed main commit before this report: `aa5cbbcdd3a20d416df74618a7385dcdb7e5bf61`. The current main tree SHA is not exposed by the connected GitHub integration.

Current blob SHAs re-fetched from main:

| File | Blob SHA |
|---|---|
| `research/download-queue.json` | `b9a1c4519618373d9d3a99e660603f16ebf1cdde` |
| `research/download-manifest.json` | `5a430f0357cffd7fc773a3e4df1f08ffd103b866` |
| `research/source-registry.json` | `7b164880eb5a55d87ef77d8dd49fad4a789867f4` |

Queue and manifest bodies again returned empty through the authorized connector despite being fetched from live main. Last reconciled figures carried forward from the 02:37 IST checkpoint only (not freshly parsed): queue **1,038**; manifest **2,716 records / 2,714 unique IDs / 2 duplicate IDs**; downloaded-status records **2,715**; manifest-declared bytes **1,820,669,294**. These are manifest claims, not actual LFS payload totals.

### Protected notifications

Both LFS pointer files were re-fetched from live main and remain unchanged:

- **Notification 121/2026** — pointer size 421,278 bytes; pointer SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- **DGIT(Systems) Notification 3/2026** — pointer size 929,515 bytes; pointer SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

These are verified pointer declarations only. The underlying LFS PDF payloads were not downloaded or re-hashed in this run. Neither notification was requeued.

## Actions, source hosts and blockers

- Last inspected collector Actions run: [#1037](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46486004116). It failed before observable workflow steps; the job-log endpoint returned `BlobNotFound` / HTTP 404. No runner-side discovery, PDF validation or LFS transfer was observable.
- The current Actions run list and newer run IDs cannot be enumerated with the connected GitHub integration. Therefore the current Actions conclusion, item attempt/failure counts and runner host reachability are **unknown**, not assumed successful or failed.
- Official web text/listing retrieval worked for eGazette PDF text, GSTAT listing/archive, CBIC Tax Information Portal, Income Tax Department notifications page and Supreme Court Latest Orders. This does not establish that those hosts work from the GitHub Actions runner.
- eGazette's strict-TLS certificate-chain failure on the Actions runner remains a previously documented blocker. TLS verification was not disabled. eGazette reproduction/terms review remains pending; public availability alone is not treated as a blanket archive licence.
- No repository queue/manifest write was attempted because their complete live bodies were unavailable for safe idempotent reconciliation. No LFS upload or workflow dispatch was performed.

## Historical backfill

No subject/year catalogue family was reconciled and no historical PDF binary was verified in this run. Highest-value gaps remain:

1. Income-tax Act, 1961 original/as-enacted text and amendment/commencement chain.
2. Income-tax Act, 2025 and Income-tax Rules, 2026, including transition history and versioned forms.
3. Income-tax Rules, 1962 and amendments/corrigenda.
4. Finance Acts, Bills and memoranda by year.
5. CGST, IGST, UTGST and Compensation Acts, original texts and post-2017 amendments.
6. CBIC rules, notifications, circulars, orders and corrigenda.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. DTAA/TIEA/MoU/protocol versions and effective dates.
9. Substantive signed SC, HC, ITAT, CESTAT and GSTAT judgments/orders.
10. Manifest-to-LFS object reconciliation and missing/unmanifested pointer audit.

## Conclusion

Live-release monitoring remains first priority. This check confirmed no new tax-law publication or substantive tax judgment beyond existing candidates. Notification 08/2026-Central Tax takes effect today, but it was previously discovered and is not yet verified as archived media. No PDF/LFS ingestion or historical catalogue reconciliation is evidenced. The automation remains enabled; no completeness claim is made.
