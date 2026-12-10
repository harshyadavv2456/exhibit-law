# Live-first official tax-law sweep and archive reconciliation — 8 November 2026, 14:40:29 UTC

## Executive result

- New binding tax instruments confirmed: **0**.
- New substantive tax-judgment bodies confirmed: **0**.
- New current-release queue IDs: **0**.
- New historical metadata candidates safely added: **0**.
- New verified PDF binaries: **0**; actual new LFS bytes uploaded: **0**.
- GitHub Actions [run #882](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42486944353), attempt 2, failed before any workflow step: runner ID **0**, **0** steps, log retrieval **404 BlobNotFound**. One retry was issued in this check and failed at the same startup stage. The collector did not execute; collector download attempts/failures are **0/0**.
- The run did not treat a zero-attempt collector result as a successful ingestion. No source-host runner probes occurred.

## Live repository state at run start

- Main SHA: `3d35d73824dd96c933ff7ebc13bd124de4882e81`; commit tree SHA: `58edd364acbb7c312ee0d9f94446bd34d3c47e06`.
- Blob SHAs:
  - `research/download-queue.json`: `3e7829e1dcdb8e42a3471d53833ec96b58b3173c`
  - `research/download-manifest.json`: `68234aa4eaa1efd5788f6c3ee53cd10062244682`
  - `research/source-registry.json`: `c463e341720c641dd37a8561b2fe20624280edd3`
  - `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`
  - `research/LATEST.md`: `46f59bb7405c047d87ff12acbbeef829d12b69c0`
  - `research/COVERAGE.md`: `b649d4f183ba57cb55e0ed5249c15ab61ed23fca`
  - `research/backfill-plan.md`: `9c4e5883ffbf4d0f9ab54fed836121a0755bad42`

### Queue integrity reconciliation

The live queue contains **885 records**, **885 unique IDs**, **0 duplicate IDs**, and **0 blank IDs**. The stored queue counters were stale at 874 records / 874 unique IDs and 325 direct PDF URLs. They are corrected in this metadata-only commit to:

- Direct PDF URLs: **336**
- Candidate PDF URLs: **58** (including **53** candidate-only records)
- Neither direct nor candidate PDF URL: **496**
- Queue record count / unique IDs: **885 / 885**
- Queue UTF-8 byte count after canonical serialization: **3,945,947**.

No queue candidate was added or removed. This was a counter/timestamp integrity repair, not a new-document or media event.

### Manifest snapshot (unchanged)

- Records: **2708**; statuses: `{"downloaded":2707,"pending_identity_verification":1}`.
- PDF records: **2697**.
- Manifest-declared total bytes: **1,816,515,074**; PDF-record declared bytes: **1,811,249,274**.
- Manifest `updated_at_utc`: `2026-11-08T05:25:05Z`; its last collector summary is dated `2026-11-08T05:25:05Z`.
- Pending identity record: `egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate` — ADD on Titanium Dioxide — official Gazette candidate (identity pending PDF verification); 821,868 declared bytes; first-page identity remains unverified..
- The manifest was deliberately **not** rewritten: no collector ran and no media changed. Its embedded last-collector summary remains a historical collector result, not this research check.

## New-release discovery

### Income Tax Department / CBDT

The official [Latest News index](https://www.incometax.gov.in/iec/foportal/latest-news) currently lists:
- **Notification 141/2026**, dated 04-Nov-2026 and portal-published 06-Nov-2026, effective 01-Apr-2026. It is already downloaded in the live manifest.
- **Notification 139/2026**, dated 30-Oct-2026 and portal-published 03-Nov-2026; already represented in the archive.
- The 27-Oct-2026 Seventh Amendment Rules item remains a **proposal**, not enacted Rules.

No later 07–08 November CBDT notification or circular was surfaced.

### CBIC / GST Council

- [CBIC-GST](https://cbic-gst.gov.in/) is reachable from web research. Its visible What's New list shows HSNS Notification 03/2026, Advisory 09/2026, Notifications 02/2026 and 01/2026, and HSNS Act 35/2025; these are already represented.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) direct retrieval timed out. The last surfaced dated GST-rate batch remains 28-Oct-2026; no later instrument was primary-verified.
- [GST Council What's New](https://gstcouncil.gov.in/what-s-new) lists the 57th Meeting recommendations and related FAQs for 08-Oct-2026 as its latest substantive material. Recommendations remain nonbinding until implemented by operative instruments.

### DGTR / customs trade remedies

The [DGTR official homepage](https://www.dgtr.gov.in/en) lists 06-Nov-2026 final findings for Medical Examination Rubber Gloves and Untreated Fumed Silica and related procedural notices for Isopropyl Alcohol, Pentaerythritol and Ceramic Tablewares. These records are already represented in the queue. Final findings are recommendations, not duty-imposition notifications. DGTR Website Policy requires prior written permission before reproduction; no DGTR media was ingested.

### Gazette and courts

- eGazette search results surfaced 07-Nov Extraordinary Gazette entries for Road Transport and 06-Nov weekly issue `CG-DL-W-06112026-277718`. The weekly issue remains an issue-level scope-review candidate; no tax instrument was identified from its title. Direct eGazette open timed out. The known Actions-runner `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; TLS verification was not disabled.
- The [Supreme Court Latest Orders index](https://www.sci.gov.in/latest-orders/) now shows additional 06-Nov orders uploaded on 08-Nov, including *A. Tamilarasi v. Government of Tamil Nadu* and an air-pollution matter. These have no tax/customs/GST nexus and were excluded.
- *Arjun Flour Mills v. State of Odisha Finance Department Secretary*, **2026 INSC 1192**, decided 04-Nov-2026, is already queued. Its official SCI viewer still returns an HTML loading shell; no official PDF binary or verified alternate official PDF was resolved. Third-party copies were not used for archival.
- Delhi High Court CUSAA 132/2022 (06-Nov) and Bombay High Court ITXAL/39/2026 (05-Nov) were already added in the prior check. Delhi media remains permission-blocked by court terms; Bombay remains listing metadata without a direct order PDF. No additional substantive High Court tax judgment body was verified.

## Protected notification integrity

The live manifest and current Git LFS pointers were rechecked. None of these records is in the live queue:

| Record | Manifest status | Actual PDF bytes | SHA-256 / LFS OID | Pointer size |
|---|---|---:|---|---:|
| CBDT Notification 121/2026 | downloaded; `%PDF-` and first-page identity verified | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | 421,278 |
| DGIT(Systems) Notification 3 of 2026 / Form 98 | downloaded; `%PDF-` and first-page identity verified | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | 929,515 |
| CBDT Notification 141/2026 | downloaded; first-page identity verified | 323,675 | `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061` | 323,675 |

For 121/2026 and 3/2026 the manifest records include strict source/final URLs, `%PDF-`, parsed first-page identity, actual byte count, SHA-256 and matching LFS OID/size, verified 01-Nov-2026. Notification 141/2026 has the official Income Tax source/final URL, 323,675 bytes, matching SHA-256/LFS pointer and archive timestamp 07-Nov-2026 09:50:55Z. These are **existing payloads**, not new uploads.

## Source accessibility and exact blockers

These are web-side observations, not runner reachability tests:

| Official host | Result in this check |
|---|---|
| `www.incometax.gov.in` | Accessible; latest dated entry 06-Nov (141/2026), already archived. |
| `cbic-gst.gov.in` | Accessible; current HSNS list items already represented. |
| `taxinformation.cbic.gov.in` | Direct page fetch timed out. |
| `gstcouncil.gov.in` | Accessible; latest substantive press release remains 08-Oct. |
| `www.dgtr.gov.in` | Accessible; 06-Nov items already queued and permission-gated. |
| `egazette.gov.in` | Direct web open timed out; prior runner error is `SSL: CERTIFICATE_VERIFY_FAILED`. |
| `www.sci.gov.in` | Latest Orders page accessible; official viewer for Arjun Flour Mills remains a loading shell. |
| `itat.gov.in` | Notice-board index surfaced, direct page timed out; no individual order body. |
| `cestat.gov.in` | CAPTCHA-gated; no bypass attempted. |
| `www.naa.gov.in` | NAA/GSTAT page 14 inaccessible; no IDs or PDF URLs inferred. |
| `upload.indiacode.nic.in` | Two existing CBDT circular texts resolved, but reproduction terms remain pending and raw binaries are not verified. |
| `gstat.gov.in` | Prior strict-TLS certificate-chain failure; no current runner probe. |

GitHub Actions allocated no runner, so no host reachability test occurred from the workflow runner. No certificate checks were disabled and no third-party mirror was used.

## Historical backfill priorities

1. NAA/GSTAT page 14 and earlier subject/year catalogues; page 14 remains inaccessible.
2. Original/as-enacted Income-tax Act 1961 and full amendment/commencement history; Income-tax Act 2025 versions and commencement history.
3. Year-wise Finance Acts, Bills and explanatory memoranda; Income-tax Rules 1962/2026 and amendments/corrigenda.
4. CGST/IGST/UTGST/Compensation Acts, post-2017 amendments, Rules and CBIC notifications/circulars/orders.
5. Treaty, DTAA, TIEA and protocol inventory with effective-date history.
6. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions, especially the official Arjun Flour Mills PDF and individual ITAT order bodies.
7. Resolve the Titanium Dioxide Gazette 277401 pending identity record.
8. Audit the 267 legacy ordinary-Git PDF blobs and complete LFS payload verification; pointer consistency is not a full payload audit.

Coverage remains incomplete. No new historical candidate was safely added in this check; rights and source blockers were preserved.

## Workflow and commit state

- Authoritative workflow: `.github/workflows/ingest-official-pdfs.yml`; YAML still declares hourly cron `21 * * * *` UTC and current-release discovery precedes queue processing.
- Actions run [#882](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42486944353), attempt 2: failure before steps, runner ID 0, 0 steps, log retrieval 404 `BlobNotFound`.
- Main SHA at start: `3d35d73824dd96c933ff7ebc13bd124de4882e81`.
- Queue metadata counters were reconciled; the manifest and all PDF/LFS media were left unchanged.
