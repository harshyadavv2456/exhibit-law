# Live-first source sweep and Actions runner audit — 9 November 2026, 15:21 UTC (20:51 IST)

## Executive delta

- **New unrepresented official releases verified:** 0.
- **New queue IDs:** 0. The two dated 9-Nov DGTR entries visible on the official DGTR homepage—the aluminium-extrusion initiation and the Clavulanic-acid PUC/PCN deadline extension—were already present in the live queue. Both remain permission-gated; the second is procedural and is not a duty-imposition notification.
- **New verified PDFs / actual LFS payload bytes added:** **0 / 0**.
- **Collector attempts / collector download failures:** **0 / 0 observed**. The latest Actions jobs failed before any visible step, so no collector attempt or source probe ran.
- **Coverage:** historical inventory remains incomplete. No catalogue/year gap was closed in this pass.

## Live repository state at check start

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main commit: `6094cbf0066044e2bd9a6c36f9c14840dae227e5`.
- Root tree: `733eb39dd9097e2e2561de171ce03d6d98a26b98`; 4,279 entries; recursive listing not truncated.
- Current blob SHAs:
  - `research/download-queue.json`: `722491ed33617cacbc569577485701d15c19a8c3`
  - `research/download-manifest.json`: `dab2aec3badc3d4c3437fd774445a61acde39d9d`
  - `research/source-registry.json`: `8cc6fb0e264d9f9f2b79d7e28d5a242d61da24d3`
  - `research/COVERAGE.md`: `188ebbbce784a78c3c4af4b1eb5ffd80cbe73655`
  - `research/backfill-plan.md`: `f20146e31633b18ef885b3129fa8005164d59e8d`
  - `research/LATEST.md`: `f8c59a4e5c7919b47cd6c73fce9a3d444ab7d970`
  - `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`

## Queue and manifest

- Queue: **888 records / 888 unique IDs / 0 duplicates**; 338 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 497 with neither direct nor candidate PDF URL; 550 without a direct PDF URL. The latest reconciled queue audit records 143 recent-release-priority entries.
- Manifest: **2,708 records**; 2,707 `downloaded`; 1 `pending_identity_verification`; 2,697 records with PDF paths.
- Manifest-declared total bytes: **1,816,515,074**; declared PDF-path bytes: **1,811,249,274**. These are manifest declarations, not a fresh payload rehash.
- Tree: 2,718 PDF paths; 2,451 LFS-pointer-sized files (321,223 pointer-text bytes); 267 ordinary-Git PDFs (258,143,183 bytes). All 2,697 manifest PDF paths are present in the tree. There are 21 unindexed PDF paths: one official Finance Act 2025 pointer and 20 sample/e-tutorial/synthetic files.
- Pointer text is not PDF media. This pass did not download or rehash the underlying LFS payloads. The earlier full crosswalk counted 2,430 manifest-matched pointer paths; the complete payload/hash/first-page audit remains open.

## Protected records — no requeue

The live manifest still records both protected items as `downloaded`, and the current Git LFS pointer text matches each manifest SHA-256 OID and byte count:

| Document | Manifest bytes | SHA-256 / LFS OID | Status |
|---|---:|---|---|
| CBDT Notification 121/2026, G.S.R. 830(E) | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | downloaded; pointer matches |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | downloaded; pointer matches |

Neither item is in the queue. Neither was requeued. The underlying PDF payloads were not freshly re-downloaded or rehashed in this pass.

## Official release discovery

Official listing checks covered the Income Tax e-Filing latest-news surface, CBIC-GST homepage, GST Council press-release index, DGTR homepage/SETU surface, and ITAT What's New listings; Supreme Court tax-order search did not surface a new substantive order body.

- **DGTR:** its 9-Nov aluminium-extrusion initiation and 9-Nov Clavulanic-acid extension are already queued. DGTR's site policy/repository metadata still gate reproduction; no media was archived. These are trade-remedy/customs-relevant documents, not general income-tax or GST legislation.
- **Income Tax Department:** the latest dated e-Filing entries surfaced were Notification 141/2026 (4-Nov; displayed 6-Nov) and Notification 139/2026 (30-Oct; displayed 3-Nov). Both already exist in the manifest with `downloaded` status. FADS 2026 Form 1/3 FAQ/manual candidates remain in the queue.
- **CBIC-GST:** the homepage's visible HSNS Notification 03/2026 and related advisories were already represented; no new dated instrument was verified.
- **GST Council:** the 57th-meeting press release dated 8-Oct and its FAQ are already queued. They remain nonbinding recommendations/explanatory guidance unless implemented by a competent legal instrument.
- **ITAT:** visible 5–6-Nov pronouncement lists and 9–13-Nov cause lists are listing material; no new individual substantive order PDF was identified.
- **Historical Income-tax Act 1961 lead:** the official India Code `a1961-43.pdf` is already queued as a consolidated-text candidate. Its extracted body contains later amendments and modern provisions; it is not the original as-enacted text. Terms review and binary verification remain pending.

No new enacted Act, Finance Act, Bill, Rule, CBDT/CBIC circular or notification, corrigendum, treaty/protocol, or substantive tax judgment/order was verified as a new unrepresented release in this sweep.

## Actions and runner status

- Scheduled run **#910** (run ID `42611372683`, attempt 2) failed; manual run **#911** (run ID `42618455482`, attempt 1) failed.
- Both jobs expose **zero steps**. Job-log retrieval returns HTTP 404 `BlobNotFound`; no runner-side collector execution, source tests, download attempts, or LFS uploads occurred. The exact infrastructure cause is not exposed by the available run/job metadata.
- The authoritative workflow YAML still declares hourly cron `21 * * * *` UTC. The schedule trigger has been observed previously; the connected reader does not expose the workflow enabled-state flag. Do not infer that the workflow is disabled from these failed jobs.
- Relevant runs: [#911 manual](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42618455482) and [#910 scheduled](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42611372683).

## Source access and blockers

**Web-side official pages opened or surfaced in this pass:** Income Tax e-Filing, CBIC-GST, GST Council, DGTR and ITAT listings. These observations do not establish GitHub Actions runner connectivity.

**No runner-side host was tested in this pass**, because the Actions jobs had no visible steps. Previously recorded blockers remain:

- `egazette.gov.in`: prior runner `SSL: CERTIFICATE_VERIFY_FAILED`; direct web retrieval has also timed out. Keep strict TLS enabled and seek an exact alternate official government PDF for each instrument.
- `taxinformation.cbic.gov.in`: prior direct 502/timeouts and runner issuer-chain failure; no TLS bypass.
- `gstat.gov.in`: prior runner TLS handshake failure; individual judgment binaries remain unresolved.
- `cestat.gov.in`: final-order search remains CAPTCHA-gated; no CAPTCHA bypass.
- `www.incometaxindia.gov.in`: manual source cooldown active until **2026-11-09 17:51:15 UTC**, after 11 prior HTTP 403 responses. No retry was made during cooldown.
- The last recorded runner summary reported 15 item-level retry-cooldown skips across `egazette.gov.in` and `www.naa.gov.in`; this pass could not re-evaluate them because no runner executed. No cooldown was bypassed.

## Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 version history and commencement reconciliation.
3. Primary Finance Acts, Bills and memoranda by year, especially 2009–2014.
4. Income-tax Rules 1962/2026, amendments, corrigenda, forms, instructions, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and amendments; year-wise CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU protocols, notified counterparts, versions and effective dates.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; keep decisions separate from cause lists and pronouncement indexes.
8. Reconcile the unmanifested Finance Act 2025 LFS pointer and complete the full LFS payload/hash/first-page audit; migrate ordinary-Git PDFs only through an authorized LFS workflow.

**Backfill delta:** 0 new historical queue IDs and 0 newly verified historical PDF URLs. Coverage remains incomplete; no subject/year catalogue is declared reconciled.

## Official source links checked

- [Income Tax Department — News & e-Campaigns](https://www.incometax.gov.in/iec/foportal/latest-news)
- [CBIC-GST](https://cbic-gst.gov.in/)
- [GST Council — Press Releases](https://gstcouncil.gov.in/press-release)
- [DGTR](https://dgtr.gov.in/en)
- [ITAT — What's New](https://itat.gov.in/page/whatsnew)
- [India Code — Income-tax Act, 1961 PDF candidate](https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf)

