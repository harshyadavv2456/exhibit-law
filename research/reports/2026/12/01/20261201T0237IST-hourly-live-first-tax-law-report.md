# Hourly live-first tax-law collector report — 1 December 2026, 02:37 IST

## Executive delta

- New official tax-law instruments or substantive tax judgments confirmed since the 01:39 IST checkpoint: **0**.
- New verified PDF binaries: **0**.
- New manifest records: **0**.
- Actual LFS payload bytes added: **0**.
- Historical subject/year catalogue families reconciled: **0**.
- The official GSTAT Latest Updates index now displays 30-Nov-2026 beside two already-known procedural candidates. This is a listing-date observation, not proof of a newly issued or revised instrument.
- No third-party mirror was used as official evidence, for legal classification, or for archival.

## New-release discovery

### Gazette, CBDT and CBIC

The official eGazette homepage (https://egazette.gov.in/) was rechecked. The previously surfaced Ministry of Finance entries remain:

- CG-DL-E-30112026-278301, catalogue subject beginning “Glufosinate rescission notification and antidumping notification”, published 30-Nov-2026.
- CG-DL-E-30112026-278319, “Tariff Value Notification”, published 30-Nov-2026.

These were already recorded in the 01:39 IST metadata-only addendum and are not new this run. The official listing does not expose a usable direct PDF URL through the available reader. Instrument numbers, operative text, exact effective dates and first-page identity remain unverified from an official binary. No PDF is claimed archived.

No new tax-law Gazette entry dated 1-Dec-2026 was confirmed in the official listing results reviewed. Other visible 30-Nov entries concerned Cabinet Secretariat allocation of business, TRAI, a Lok Sabha Bill, and non-tax ministries; they were not added as tax-law candidates.

The Income Tax Department Latest News index (https://www.incometax.gov.in/iec/foportal/latest-news) still shows 06-Nov-2026 as its latest substantive dated tax update in the current indexed view. Some e-Filing help pages carry a “last reviewed and updated” timestamp of 30-Nov-2026, but the pages reviewed are older operational help content; a review timestamp alone is not evidence of a new tax-law instrument or substantive FAQ revision.

The CBIC Tax Information Portal (https://taxinformation.cbic.gov.in/) still exposes dated updates through 28-Oct-2026 in the indexed view. No newer dated CBDT/CBIC notification or circular was verified from the official portal in this pass.

### GSTAT listing-date discrepancy

The official GSTAT Latest Updates index (https://gstat.gov.in/Whats-new) currently displays 30-11-2026 for:
1. “Circular regarding payments on BharatKosh”; and
2. “Reconstitution of Benches and revised classification of categories of cases in GSTAT”.

Both are already represented by existing queue candidates found in the repository's earlier research:
- gstat-circular-payments-bharatkosh-2026-11-04-listing-candidate
- gstat-reconstitution-benches-classification-2026-11-01-listing-candidate

The same official site remains inconsistent: its homepage tile shows 03-Nov-2026 for the BharatKosh item and 01-Aug-2026 for bench reconstitution; the Public Announcements archive (https://www.gstat.gov.in/announcements) shows the bench-reconstitution announcement dated 01-Aug-2026 with a 749 KB attachment. The official detail pages were not retrievable for attachment comparison. Preserve the date conflict; do not create duplicate queue entries or infer a revised instrument/version.

### Courts and tribunals

The official Supreme Court Latest Orders index (https://www.sci.gov.in/latest-orders/) still shows its latest indexed uploads dated 30-Nov-2026. The official 1-Dec-2026 daily cause list PDF (https://api.sci.gov.in/jonew/cl/2026-12-01/M_J_1.pdf) includes:
- Ernst and Young U.S. LLP v. Commissioner of Income Tax (International Tax) 1, SLP(C) Nos. 36918/2026 and 36867/2026, listed for admission.

The PDF footer is dated 27-Nov-2026 21:20:47. This is a procedural cause-list entry, not a judgment or order, and it was not treated as a new substantive tax decision.

The official ITAT notice board (https://itat.gov.in/) exposes 30-Nov pronouncement lists and 1-Dec cause-list material; no new individual signed tax order was verified.

The official GSTAT E-Journal announcement (https://www.gstat.gov.in/announcements) still describes reported judgments up to 31-Aug-2026. The portal's orders index did not expose a usable case-level list in the indexed view. This remains a historical case-law ingestion lead, not a newly issued judgment.

The GST Council press-release index (https://www.gstcouncil.gov.in/press-release) continues to show the 57th-meeting recommendations dated 08-Oct-2026. No newer substantive Council release was confirmed.

## Historical backfill recheck

The official India Code CGST Act PDF (https://www.indiacode.nic.in/indiacode/bitstream/123456789/15689/1/A2017-12.pdf) identifies the Central Goods and Services Tax Act, 2017 (Act 12 of 2017), consolidated as on 11-Jun-2026, and its amending-Acts list includes the Finance Act, 2026. Repository search shows this distinct consolidated reference was already staged as a historical candidate. The as-on date is a consolidation cutoff, not an enactment, publication or commencement date. The original as-enacted 2017 text remains a separate coverage requirement.

The GSTAT E-Journal and the India Code consolidated CGST reference are already known historical workstreams; no new catalogue family was reconciled and no historical PDF binary was newly verified.

Outstanding high-value historical families remain:
- Income-tax Act, 1961 original/as-enacted text, amendment chain and commencement history.
- Income-tax Act, 2025 and Income-tax Rules, 2026, including transitional provisions and versioned forms.
- Income-tax Rules, 1962 and amending notifications/corrigenda.
- Finance Acts, Bills and memoranda by year.
- CGST, IGST, UTGST and Compensation Acts, including post-2017 amendments and commencement notifications.
- CBIC Rules, notifications, circulars, orders and corrigenda.
- Annual forms, instructions, FAQs, schemas and validation rules.
- DTAA/TIEA/MoU/protocol texts and effective-date history.
- Substantive signed SC, HC, ITAT, CESTAT and GSTAT judgments/orders.

## Live repository state

Latest observed main commit: 237d323f5857a69193c4100d6b0c66a1a509dc8e (message: “Report hourly live-first tax-law discovery and blockers”). The live root and relevant directory listings were fetched. The authenticated connector did not expose the root tree SHA.

| File | Live blob SHA | Size |
|---|---|---:|
| research/download-queue.json | b9a1c4519618373d9d3a99e660603f16ebf1cdde | 3,988,111 bytes |
| research/download-manifest.json | 5a430f0357cffd7fc773a3e4df1f08ffd103b866 | 5,310,878 bytes |
| research/source-registry.json | 7b164880eb5a55d87ef77d8dd49fad4a789867f4 | 3,558,710 bytes |
| research/LATEST.md | a9d663bc508b7779c5d01c63659917bdfeaa1c3d | 472,582 bytes |
| research/COVERAGE.md | 1b219cc32006ebfc3a9cd98896a2dcf941813305 | 868,801 bytes |
| research/backfill-plan.md | bba58a002313fb25faa5f75c998aa84d215ebe07 | 360,802 bytes |
| .github/workflows/ingest-official-pdfs.yml | 0739c35bcdef02cc511fc8e47218dba91e8b0df8 | 19,260 bytes |

The live queue and manifest blob SHAs are unchanged from the previous checkpoint. Their bodies were returned empty by the connector even with UTF-8, base64 and ranged reads, so the following figures are carried-forward snapshots, not freshly parsed totals:

- Queue: 1,038 records.
- Manifest: 2,716 records, 2,714 unique IDs, 2 duplicate IDs.
- Downloaded status records: 2,715.
- Manifest-declared bytes: 1,820,669,294.

No queue or manifest mutation was attempted. Their multi-megabyte size and unavailable bodies prevent a safe read-modify-write through the available Contents API. The source registry is also multi-megabyte and was not modified.

### Protected LFS pointers

Both protected pointers were fetched again from live main and their pointer OIDs/sizes still match the previously recorded manifest declarations:

| Document | LFS pointer-declared size | Pointer OID SHA-256 |
|---|---:|---|
| Notification 121/2026 | 421,278 bytes | 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f |
| DGIT(Systems) Notification 3/2026 | 929,515 bytes | 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15 |

These are LFS pointer declarations, not fresh downloads or re-hashes of the underlying PDF payloads. Neither protected notification was requeued.

## Actions and source-host blockers

Latest inspected collector run: Actions run #1037 (https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46486004116), job 142129419743.

- Job conclusion: failure.
- Steps: API returned null; the step-list endpoint returned an empty list.
- Log retrieval: Azure artifact returned BlobNotFound / HTTP 404.
- No runner-side discovery, download, validation or commit step was observable.
- Collector item-level download attempts: 0; failed item downloads: 0 because the job did not reach any steps.
- Workflow-level failed job: 1, before any workflow step. The exact platform-side pre-step cause is unavailable from the missing log artifact.

The authoritative workflow file remains present on main and retains its hourly schedule and discovery-before-ingestion ordering. No TLS verification bypass was introduced. The previously observed eGazette runner-side certificate-verification failure remains unresolved; no runner-side host probe occurred in this run.

Web-reader access is not runner connectivity. The official eGazette listing was searchable, but direct page opening/PDF resolution was unavailable. Income Tax Department and India Code official pages were searchable; direct reader access to some official pages timed out. CBIC and GSTAT index results were searchable, but their direct pages were intermittently unavailable. No host is newly reported as runner-working.

## Verified media delta

- New verified PDF binaries: 0.
- New manifest records: 0.
- Actual LFS payload bytes added: 0.
- New first-page identity matches: 0.
- New SHA-256 calculations for PDF payloads: 0.
- No new document is claimed archived.

No subject/year catalogue family is declared complete. No historical gap is declared closed.
