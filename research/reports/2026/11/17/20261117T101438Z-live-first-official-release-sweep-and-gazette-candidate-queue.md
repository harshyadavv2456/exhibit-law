# NeuroTrom AI Tax-Law Collector — live-first run report

**Checked:** 17-Nov-2026 15:44 IST (2026-11-17T10:14:38Z)  
**Discovery window:** 2026-11-17T08:16:00Z–2026-11-17T10:14:38Z  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main at run start:** `19a98ea81a14005036743f9f0b570ed640497fea`  
**Main after queue update:** `017ac577dc8857eaa62cc8afbd333b0c1fabf829`

## Executive delta

- **New in-scope publications in the discovery window:** 0 verified binding tax instruments, 0 nonbinding GST Council materials, 0 substantive tax judgment bodies, and 0 new official guidance/form versions.
- **Carry-forward Gazette leads added to the live queue:** 2 metadata-only candidates, both published 16-Nov-2026 and surfaced in earlier checks but absent from the live queue:
  - `CG-DL-E-16112026-277953` — Ministry of Finance listing for a notification under section 536(1) of the Income-tax Act, 2025, in the case of Joint Plant Committee.
  - `CG-DL-E-16112026-277959` — Ministry of Finance listing titled “Central Excise Notifications”.
- Neither candidate has a direct official PDF URL or verified first-page identity. Both have `collection_permission=terms_review_pending`, `collection_permission_status=terms_review_pending`, and no legal-exception flag. No URL was synthesized from a Gazette ID. They are **not archived media**.
- Gazette ID `CG-DL-E-16112026-277958` (“Appointment of Common Adjudication Authority”) remains unclassified and unqueued: its title alone does not establish tax/customs scope.
- **New verified PDFs:** 0. **Actual LFS payload bytes added:** 0. **Collector download attempts:** 0, because the scheduled runner never started.

## Official release discovery

### Gazette and tax portals

- The official eGazette homepage’s visible 17-Nov rows were telecom/TRAI and road-acquisition items, not tax. The 16-Nov Ministry of Finance rows 277953 and 277959 were carry-forward leads, now queued as metadata-only. Row 277958 remains scope-unclassified. Official listing only; no binary or effective date inferred.  
  Source: https://egazette.gov.in/
- The Income Tax e-Filing “Latest News” page still shows Notification No. 141/2026 (dated 4-Nov-2026; listed 6-Nov-2026; stated effective date 1-Apr-2026) as its latest dated statutory update, preceded by Notification No. 139/2026 on 3-Nov-2026. No later item was found in this window.  
  Source: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC-GST’s official homepage was reachable at the web-research layer; no new 17-Nov tax instrument was identified. The CBIC Tax Information Portal search surface still points to late-October notifications; direct retrieval timed out/returned 502.  
  Sources: https://cbic-gst.gov.in/ and https://taxinformation.cbic.gov.in/
- No new GST Council release was identified after the 57th Council meeting material dated 8-Oct-2026. GST Council material remains nonbinding until the relevant operative instrument is verified.  
  Source: https://www.gstcouncil.gov.in/press-release

### Courts and tribunals

- The Supreme Court “Latest Orders” page showed new uploads at about 14:16 IST on 17-Nov, but the surfaced titles were civil, criminal, industrial, or other non-tax matters. No new substantive tax-law order body was identified. The already-queued Jindal India Thermal Power and Dr Smitas Herbal leads remain unresolved at the direct-PDF level.  
  Source: https://www.sci.gov.in/latest-orders/
- Delhi High Court 17-Nov pronouncement/cause-list material is a schedule/list, not a judgment body. ITA entries in a cause list were not treated as decisions. No new tax judgment body was verified.  
  Source: https://delhihighcourt.nic.in/
- ITAT search surfaces were listings only; CESTAT final-order search remained CAPTCHA-gated; GSTAT did not expose a new substantive decision body. No CAPTCHA or access-control bypass was attempted.

## Queue and manifest — live state

| Metric | Live value |
|---|---:|
| Queue records after update | 946 |
| Unique queue IDs | 946 |
| Duplicate queue IDs | 0 |
| Direct PDF URLs | 367 |
| Candidate PDF URLs | 79 |
| Neither direct nor candidate PDF URL | 505 |
| Manifest records | 2,714 |
| Unique manifest IDs | 2,712 |
| Manifest records marked downloaded | 2,713 |
| Manifest records pending | 1 |
| Manifest-declared bytes | 1,819,848,171 |

- Queue blob after update: `d1d954d620bd08d1515569fa20d0591e21132cbd`. Queue byte counters were reconciled to the committed payload: 3,626,423 UTF-8 bytes.
- Manifest blob: `f887388d78c92e88edf6e2515435dd77c30c5dec`; unchanged. Its last update remains 2026-11-16T18:31:26Z.
- The single pending manifest record is the 24-Oct-2026 eGazette Titanium Dioxide ADD candidate: 821,868 manifest-declared bytes, SHA-256 `0dc23928c1062e5bedf1d42f9faa8f13b56231050b0f79cec8f314ab320b3c84`, status `pending_identity_verification`. It is not counted as verified.
- Notification 121/2026 remains `downloaded`: 421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; its LFS pointer OID and size match the manifest.
- DGIT(Systems) Notification 3/2026 remains `downloaded`: 929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; its LFS pointer OID and size match the manifest. Neither item was requeued.
- Current tree: 2,724 PDF paths, 2,457 LFS pointer files, and 267 ordinary Git PDF blobs. The last full pointer-to-manifest crosswalk found 2,436 matched pointer paths and 21 unmatched pointer paths. No full LFS payload rehash was performed in this run. Pointer sizes are not actual uploaded payload bytes.

## Actions and execution

- Scheduled workflow: [run #965](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44018057682), **attempt 5**, failed before runner allocation.
- Job `133968706207`: runner ID 0, zero visible steps. Job-log retrieval returned `404 BlobNotFound`; therefore the underlying Actions startup failure is not disclosed.
- Earlier attempts 1–4 of the same scheduled run were also recorded as zero-step startup failures. Push-triggered runs #966 and #967 also failed before runner allocation; they are separate from the scheduled collector run.
- The collector itself executed zero download attempts and zero download failures because no runner was allocated. No source-host runner probe occurred in this run.
- The recurring hourly task and repository workflow schedule were left enabled. No pause, disable, or cancellation was made.

## Source reachability and blockers

**Web-research layer responded:** eGazette homepage, Income Tax e-Filing Latest News, CBIC-GST homepage, GST Council page, Supreme Court Latest Orders, Delhi High Court announcement/cause-list pages, and India Code’s official Income-tax Act text layer.

**Known blockers:**

- `egazette.gov.in`: listing surface visible; no direct PDF href resolved for 277953/277959. Prior GitHub Actions errors include `SSL: CERTIFICATE_VERIFY_FAILED` and DNS resolution failure. No runner was available to retest; TLS verification was not disabled.
- `www.incometaxindia.gov.in`: legacy host remains on the recorded 403 cooldown until 2026-11-17T17:56:55Z; do not retry before expiry. The e-Filing host `www.incometax.gov.in` was reachable.
- `taxinformation.cbic.gov.in`: direct retrieval timeout/502; search surface only.
- `cestat.gov.in`: CAPTCHA-gated final-order search; no bypass.
- `gstat.gov.in`: direct portal timeout; no new decision body.
- `itat.gov.in`: listing/cause-list surfaces only; no new signed decision body.
- Runner-tested, runner-worked, and runner-failed host lists are all empty for this run because no runner was allocated.

## Copyright and permission gate

- The official eGazette About Us page says the Controller of Publications is the authorized publisher/custodian and holds copyright in Gazette publications. The official Copyright Office’s section 52 page states that section 52(1)(q)(i) covers reproduction/publication of matter published in any Official Gazette **except an Act of a Legislature**; section 52(1)(q)(ii) covers an Act only when reproduced with commentary or other original matter.
- This is a research lead, not a blanket licence or legal opinion. The exact canonical Gazette PDF and first-page identity must be verified before setting any statutory-exception flag.
- A code-level gap was identified: `scripts/ingest_official_pdfs.py` has no explicit eGazette entry in `SOURCE_PERMISSION_POLICIES`, while `scripts/refresh_egazette_live_discovery.py` currently emits `collection_permission=public_official_document`. If a direct PDF URL is resolved, the downloader may accept it without the required `legal_exception_verified` fields. This should be hardened with an eGazette-specific policy and regression tests. It was not patched without a working Actions runner to execute the tests.
- Mitigation for the two newly queued candidates: both are explicitly held at `terms_review_pending`, have no `pdf_url`, and have `legal_exception_verified=false`. No media retrieval is authorised by this queue update.

Sources:
- eGazette About Us: https://egazette.gov.in/
- Copyright Act section 52, Copyright Office: https://copyright.gov.in/Exceptions.aspx/FORMXV/FORMXV/Society/Documents/Documents/WaitingApplicationsForObjection.aspx

## Historical backfill

No historical PDF was verified or added in this run. Highest-value gaps remain:

1. Original/as-enacted Income-tax Act, 1961 and a complete amendment/commencement chain. The India Code text candidate is a consolidated/annotated version with an uncertain amendment cutoff, not an as-enacted copy.
2. Income-tax Act, 2025 original text, commencement history, amendments, and Income-tax Rules, 2026.
3. Finance Acts, Bills, and memoranda across older years, especially an original Gazette of India binary for Finance Act 2010. The official Meghalaya Gazette republication located earlier is not the original Gazette of India binary and remains pending media validation.
4. Income-tax Rules, 1962 and amendments/corrigenda; annual forms, instructions, FAQs, schemas, and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC notifications, circulars, orders, and corrigenda.
6. Treaty/protocol corpus with effective dates.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT decision corpus and reconciliation of the 21 unmatched LFS pointer paths.

**Coverage is incomplete.** No subject/year catalogue reconciliation was completed in this run.

## Repository delta

- Queue changed: 2 carry-forward metadata-only Gazette candidates added; queue integrity counters refreshed.
- Manifest unchanged. No PDF or LFS objects changed.
- Workflow and ingestion code unchanged; the eGazette permission-gate issue remains open for a tested code fix.
- Main commit after the queue update: `017ac577dc8857eaa62cc8afbd333b0c1fabf829`.
