# Live-first official tax-law release and archive-integrity audit

**Checked:** 16 November 2026, approximately 08:45 IST (03:15 UTC)  
**Discovery window:** 2026-11-15T20:22:23Z to 2026-11-16T03:15Z  
**Repository:** [NeuroTrom-legal](https://github.com/harshyadavv2456/NeuroTrom-legal)  
**Main commit at start:** `8096df44e65fd02434cd1266df57541e1df17c64`  
**Main tree at start:** `51958e1a58b2f6948c3dd81b6e271ce719c5f972`  
**Queue blob:** `60c64882bfed969b6b142f704e9bb46c4d046497`  
**Manifest blob:** `a6ed7cd4b5a8abfe903cd1367d074006fe11f50d`

## Executive result

- New binding tax instruments independently verified: **0**.
- New dated official guidance versions independently verified: **0**.
- New substantive signed tax-decision bodies independently verified: **0**.
- New queue candidate IDs: **0**. Existing GSTAT and GST Council candidates were rechecked, not duplicated.
- New verified PDF binaries: **0**.
- Actual new LFS payload bytes: **0**.
- Historical work: verified the current official India Code CGST Act reference result and reconciled it to an existing queued consolidated-text candidate; no new candidate was needed.

## 1. Live state captured first

Fetched the live `main` ref, recursive tree, queue and manifest before source triage.

| Item | Live value |
|---|---:|
| Main commit | `8096df44e65fd02434cd1266df57541e1df17c64` |
| Main tree | `51958e1a58b2f6948c3dd81b6e271ce719c5f972` |
| Queue blob SHA | `60c64882bfed969b6b142f704e9bb46c4d046497` |
| Manifest blob SHA | `a6ed7cd4b5a8abfe903cd1367d074006fe11f50d` |
| Queue records / unique IDs | 941 / 941 |
| Queue direct PDF URLs | 365 |
| Queue candidate-PDF URL records | 58 |
| Queue records without any PDF URL | 503 |
| Manifest records / unique IDs | 2,714 / 2,712 |
| Manifest downloaded / pending identity | 2,713 / 1 |
| Manifest-declared total bytes | 1,819,848,171 |

The manifest contains two duplicate placeholder IDs beginning `tree-`; these remain an integrity-audit item, not two newly ingested legal documents. The queue was not modified because no new candidate ID or verified media was found.

## 2. New-release discovery

### CBDT / Income Tax Department

The official e-Filing Latest Updates surface currently shows:
- Notification No. 141/2026, dated 4-Nov-2026 and listed 6-Nov-2026, providing the IFSC aircraft-leasing dividend TDS exemption subject to Form 1(N), effective 1-Apr-2026.
- Notification No. 139/2026, dated 30-Oct-2026 and listed 3-Nov-2026, the Income-tax (Eighth Amendment) Rules, 2026, adding Rule 189A and Form 112A.
- The 27-Oct-2026 Seventh Amendment Rules proposal, which remains a proposal, not enacted rules.

All three were already represented in the live queue/manifest. No later dated item surfaced in the current official listing search.

Sources:
- https://www.incometax.gov.in/iec/foportal/latest-news
- https://www.incometax.gov.in/iec/foportal/

### CBIC / GST

The CBIC-GST homepage responded in web research and shows the existing HSNS Cess Notification 03/2026 series. The Tax Information Portal direct fetch timed out. Official Gazette search results surfaced existing late-October candidates, including:
- Notification No. 09/2026-Integrated Tax (Rate), dated 27-Oct-2026, effective 1-Nov-2026.
- Notification No. 05/2026-Central Tax, dated 26-Oct-2026, the CGST (Amendment) Rules, 2026, generally effective 1-Nov-2026.

Both are already represented in the queue. Search-index/PDF text visibility is not a new archive-grade binary validation.

Sources:
- https://cbic-gst.gov.in/
- https://taxinformation.cbic.gov.in/
- https://egazette.gov.in/WriteReadData/2026/277456.pdf
- https://egazette.gov.in/WriteReadData/2026/277451.pdf

### GST Council

The official What's New page lists the 57th GST Council meeting press release and its FAQ. The 47-page official FAQ PDF was opened from the official listing. Its first page is headed “Frequently Asked Questions (FAQs) on GST Law and procedures” / “FAQ on GST registration application”; later pages expressly discuss 57th-meeting recommendations, including the Rule 21 cancellation grounds and goods/services recommendations.

The exact FAQ candidate already exists in the queue. The meeting date is 8-Oct-2026; the PDF/index does not establish a separate publication date. The GST Council Copyright Policy requires prior permission for reproduction, and no permission grant is recorded. Accordingly, no binary was downloaded or archived. It remains nonbinding explanatory guidance, not enacted law.

Sources:
- https://www.gstcouncil.gov.in/en/what-s-new
- https://www.gstcouncil.gov.in/sites/default/files/2026-10/faqs_on_recommendations_made_in_57th_gst_council_meeting.pdf
- https://www.gstcouncil.gov.in/sites/default/files/2026-10/faqs_on_recommendations_made_in_57th_gst_council_meeting_0.pdf
- https://www.gstcouncil.gov.in/copyright-policy

### GSTAT

The existing candidates for “Circular regarding payments on BharatKosh” and “Reconstitution of Benches and revised classification of categories of cases” remain in the queue. The Latest Updates listing had displayed 15-Nov date signals, while homepage cards showed older dates. Direct `/Whats-new` and `/announcements` page fetches timed out; no attachment, publication date or document identity was established. No duplicate was added.

### eGazette

Direct eGazette homepage fetch timed out. Search results surfaced a 13-Nov-2026 Gazette notification concerning NH22 land acquisition and a 4-Nov Central Motor Vehicles amendment; neither is an in-scope tax-law instrument. No new tax-specific Gazette document was verified. The known runner-side certificate-verification issue was not retested because no runner was allocated; TLS verification was not bypassed.

### Courts and tribunals

- Supreme Court Latest Orders responded. Its visible entry is Rita Tikku v State of Haryana, W.P.(C) 640/2026, order dated 5-Nov-2026 and uploaded 12-Nov-2026; it is not tax-related.
- ITAT search results surfaced 16-Nov cause/pronouncement lists. These are procedural lists, not signed individual judgments. Direct ITAT page fetch timed out.
- GSTAT direct pages timed out. CESTAT final-order search remains subject to the previously observed CAPTCHA gate; no bypass was attempted.
- No new signed substantive tax judgment/order body was verified from the court/tribunal sources searched. High Court and tribunal catalogue coverage remains incomplete.

Sources:
- https://www.sci.gov.in/latest-orders/
- https://itat.gov.in/
- https://itat.gov.in/judicial/notice_board

### Treaties

No new DTAA/TIEA/protocol candidate surfaced in the official search results used in this pass. The MEA treaty catalogue was not directly refreshed; this is not a claim that the treaty catalogue is complete or unchanged.

## 3. Historical backfill

### CGST Act, 2017

The official India Code result for the CGST Act reference text lists amending Acts through the Finance Act, 2026 (Act No. 4 of 2026). The live queue already contains `indiacode-cgst-act-2017-consolidated-as-on-2026-06-11`, with the official India Code upload URL and `terms_review_pending`. The result is therefore a source reconciliation, not a new candidate. No raw binary, PDF signature, first-page parse, byte count, SHA-256 or LFS pointer was verified in this run.

Existing queue candidates also distinguish:
- CGST Act, 2017 as-enacted text;
- consolidated CGST Act snapshots (2025 and 2026);
- original/as-enacted Gazette text.

These must remain separate versions.

Official reference:
- https://www.indiacode.nic.in/indiacode/bitstream/123456789/15689/1/A2017-12.pdf

### Highest-value remaining gaps

1. Original/as-enacted Income-tax Act, 1961 and its complete amendment history.
2. Complete Finance Acts, Bills and memoranda by year, particularly 2009–2014; the located Finance Act 2010 extract contains sections 78–82 only and is not the complete Act.
3. Income-tax Rules, 1962 and 2026, including the full amending-notification/corrigendum chain.
4. CGST/IGST/UTGST and Compensation Acts and their full amendment chains; consolidated CGST Act 2026 candidate remains terms-review pending.
5. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.
6. DTAA/TIEA/MoU protocols, commencement dates and amendment protocols.
7. Full LFS pointer-to-manifest reconciliation and archive-wide payload rehash.

Coverage is incomplete.

## 4. Manifest and LFS crosswalk

| Metric | Live value |
|---|---:|
| PDF paths in tree | 2,724 |
| LFS pointer-text files | 2,457 |
| LFS pointer-text bytes | 322,010 |
| Pointer paths matched to manifest | 2,436 |
| Pointer paths not matched | 21 |
| Matched pointers' declared payload bytes | 1,556,439,188 |
| Ordinary Git PDF blobs | 267 |
| Ordinary Git PDF bytes | 258,143,183 |
| New actual LFS payload bytes in this run | **0** |

The 21 unmatched pointer paths include sample PDFs and an alternate Finance Act 2025 path. Pointer text sizes and manifest-declared payload bytes are not proof that every LFS object was re-fetched and rehashed. No archive-wide payload rehash was performed.

## 5. Protected notifications

The live manifest records these as downloaded:
- CBDT Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Their existing manifest media-verification records specify the `%PDF-` signature, parsed first-page identity, actual byte count, SHA-256 and matching LFS pointer. The current pointer files were read from the live tree and their OIDs/sizes match the manifest. The binaries were not freshly materialized in this pass; neither record was requeued.

## 6. Actions and source blockers

GitHub Actions run #957:
- Job: 133047775497.
- Job steps: empty (0 visible steps).
- Job log retrieval: HTTP 404 `BlobNotFound`.
- Runner allocation: none evidenced.
- Collector attempts/failures/new PDFs/new LFS bytes attributable to this run: 0/0/0/0.

No runner-side host reachability can be inferred from browser/web-reader access.

Current controls:
- `www.incometaxindia.gov.in`: manual cooldown through 2026-11-16T14:41:03Z after 11 prior HTTP 403 failures; no retry.
- `egazette.gov.in`: prior strict-TLS certificate-verification failure remains unresolved; direct web fetch timed out.
- `gstat.gov.in`: prior strict-TLS handshake failure remains unresolved; direct web fetch timed out.
- `taxinformation.cbic.gov.in`: official search surface surfaced metadata, but direct page fetch timed out.
- `itat.gov.in`: search results responded; direct page fetch timed out.
- `cestat.gov.in`: prior CAPTCHA gate remains; no bypass.
- GST Council reproduction permission is not recorded; no download attempted.

No TLS verification was disabled, no CAPTCHA/authentication/permission control was bypassed, and no third-party mirror was used.

## 7. Repository changes and schedule

This run updates only `research/LATEST.md` and adds this factual run report. Queue and manifest remain untouched because no new candidate or verified media was found. `research/source-registry.json` was not changed because there was no new runner-side host evidence. `research/COVERAGE.md` and `research/backfill-plan.md` remain incomplete and retain their explicit blockers.

The workflow YAML still declares `21 * * * *` UTC and manual dispatch. The separate hourly automation remains enabled; no schedule was disabled, paused or cancelled.

**Conclusion:** new-release discovery found no independently verified new tax-law publication in this interval. Existing candidates remain queued, no new PDF media was added, and historical coverage is still incomplete.
