# Live-first release discovery and Actions retry report

**Checked:** 16 November 2026, 16:04 IST (10:34 UTC)
**Discovery window:** from the 16-Nov-2026 08:45 IST / 03:15 UTC checkpoint through this check.
**Repository:** [NeuroTrom-legal](https://github.com/harshyadavv2456/NeuroTrom-legal)
**Main at start:** `38d73422422585b5ef92cfa002a41ac54aaac3d0`
**Tree at start:** `382c7575a0e2a8436dab16262e35cf3e9338774b`
**Queue blob:** `fa0007328cdc4847b1c720c648c4dfbca21795ad`
**Manifest blob:** `207e2a4203e48ee323abec02a4724a4462e0de8c`

## Executive result

- Newly verified binding tax instruments: **0**.
- New dated official tax-guidance versions: **0**.
- New substantive signed tax-decision bodies: **0**.
- New queue candidate IDs: **0**; the newly surfaced non-tax and unresolved catalogue items were not misclassified.
- New verified PDF binaries: **0**.
- Actual new LFS payload bytes: **0**.
- The authoritative Actions workflow was retried once after its prior pre-run failure; attempt 4 again failed before runner allocation. The collector did not execute.

## Official release discovery

### Income tax

- The official e-Filing Latest News page responds and still shows Notification 141/2026 (dated 4-Nov, listed 6-Nov, effective 1-Apr-2026), Notification 139/2026 (dated 30-Oct, listed 3-Nov), and the 27-Oct Seventh Amendment Rules proposal. The first two are already represented; the proposal remains a proposal, not enacted rules.
- No later dated CBDT tax-law publication was visible on the current official listing.
- Source: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC and GST

- The CBIC-GST homepage responds and continues to surface HSNS Cess Notification 03/2026, Advisory 09/2026 and earlier 2026 HSNS items; no newer tax-law item was identified there.
- The CBIC Tax Information Portal returned **502 Bad Gateway**. Its search surface still exposes the 28-Oct-2026 Notification 10/2026-Central Tax (Rate) batch, already represented in the queue.
- The GST Council What's New page responds; its latest substantive release remains the 57th Meeting recommendations dated 8-Oct-2026 and related FAQ. Recommendations are nonbinding until implemented by operative instruments. The separate Circulars/Advisory page's latest dated entry is 25-Jul-2024; no new 2026 Council circular surfaced.
- The official GSTAT E-Journal launch announcement dated 24-Sep-2026, reporting judgments up to 31-Aug-2026, is already represented by queue item `gstat-e-journal-launch-2026-09-24-case-law-index-candidate` with terms review pending. It was not duplicated.
- Sources: https://cbic-gst.gov.in/ ; https://taxinformation.cbic.gov.in/ ; https://www.gstcouncil.gov.in/en/what-s-new ; https://www.gstcouncil.gov.in/circularsadvisory ; https://www.gstat.gov.in/announcements

### Gazette

- The eGazette landing-page index surfaced 14-Nov-2026 extraordinary entries concerning the Ministry of Road Transport and Highways and Railways; the visible subjects are not identified tax-law publications.
- Weekly Gazette issues CG-DL-W-14112026-277905, 277906 and 277907 remain existing queue scope-review candidates. Direct PDF opens returned an access/fetch error; their contents and first-page identities remain unverified. No title-only tax classification was made.
- Source: https://egazette.gov.in/

### Courts and tribunals

- The Supreme Court Latest Orders page responds and now shows 16-Nov uploads, including New Okhla Industrial Development Authority, Maharashtra Academy of Engineering and other matters. The surfaced titles do not identify tax-law issues; the individual PDF viewer for the Noida order returned a loading shell. No new substantive tax decision body was verified.
- ITAT search surfaces show 16-Nov cause/pronouncement lists, not individual signed decision bodies; direct notice-board retrieval returned **502 Bad Gateway**.
- GSTAT search surfaces confirm the existing E-Journal announcement and 3-Nov BharatKosh circular; direct GSTAT page retrieval timed out.
- CESTAT final-order discovery remains CAPTCHA-gated; no CAPTCHA or access control was bypassed.
- Sources: https://www.sci.gov.in/latest-orders/ ; https://itat.gov.in/judicial/notice_board ; https://www.gstat.gov.in/

### Treaties and India Code

- The MEA Indian Treaties Database search result still reports a last update of 10-Mar-2025. No new DTAA/TIEA/protocol was surfaced; the catalogue is stale and is not treated as a complete current check.
- The official India Code CGST Act reference lists amendments through the Finance Act, 2026 (Act 4 of 2026). The consolidated-text candidate is already queued; no new Act candidate was needed.
- Sources: https://www.mea.gov.in/treaty.htm ; https://www.indiacode.nic.in/indiacode/bitstream/123456789/15689/1/A2017-12.pdf

## Live queue, manifest and LFS crosswalk

| Metric | Live value |
|---|---:|
| Queue records / unique IDs | 941 / 941 |
| Queue direct PDF URLs | 365 |
| Queue candidate PDF URLs | 79 |
| Queue records without either URL | 502 |
| Manifest records / unique IDs | 2714 / 2712 |
| Manifest downloaded-status / pending | 2713 / 1 |
| Manifest-declared bytes | 1,819,848,171 |
| PDF paths in tree | 2724 |
| LFS pointer-text files / text bytes | 2457 / 322,010 |
| Pointer paths matched / unmatched | 2436 / 21 |
| Matched pointers' manifest-declared payload bytes | 1,556,439,188 |
| Ordinary Git PDF blobs / bytes | 267 / 258,143,183 |
| Manifest paths missing from tree | 0 |

Pointer text sizes and manifest-declared payload bytes are not proof of a fresh LFS payload re-download or archive-wide rehash. The crosswalk still has 21 pointer paths unmatched to manifest paths; no new PDF media was written.

### Protected notifications

- CBDT Notification 121/2026 remains downloaded in the live manifest: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. Its live 131-byte LFS pointer OID/size matches.
- DGIT(Systems) Notification 3 of 2026 remains downloaded: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Its live 131-byte LFS pointer OID/size matches.
- The underlying binaries were not freshly materialized in this pass. Neither record was requeued.

## Collector and Actions status

- Latest stored manifest summary: 2026-11-16T10:23:28Z; attempted entries 0; remaining queue 941; new files 0; archived bytes 0; collector failures 0; permission skips 823; per-item cooldown skips 10.
- Scheduled Actions run #958 attempt 3 failed before visible steps. The normal GitHub Actions rerun of failed jobs was invoked once; attempt 4 also failed before runner allocation (job 133239542898, runner_id 0, empty step list). Job-log retrieval returned HTTP 404 `BlobNotFound`.
- Collector attempts/failures attributable to these failed workflow attempts: **0 / 0**. No runner-side host reachability was tested. These are infrastructure startup failures, not successful ingestion and not source-host failures.
- Workflow YAML remains configured for hourly `21 * * * *` UTC. Its step order still performs eGazette and official portal discovery, Supreme Court discovery, historical queue expansion, metadata reconciliation, priority-LFS verification and only then PDF ingestion. Strict TLS remains enabled.
- Actions run URL: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43794385077

## Source blockers and cooldowns

- Web-reader pages that responded: `www.incometax.gov.in`, `cbic-gst.gov.in`, `gstcouncil.gov.in`, the eGazette landing-page index, `sci.gov.in`, and search-index surfaces for India Code and MEA.
- Web-reader failures: `taxinformation.cbic.gov.in` returned 502; direct eGazette weekly PDFs were inaccessible; `itat.gov.in` returned 502; `gstat.gov.in` timed out. CESTAT's prior CAPTCHA gate remains. These are web-reader observations, not runner probes.
- `www.incometaxindia.gov.in` remains under manual cooldown until 2026-11-16T14:41:03Z after prior HTTP 403 responses; it was not retried.
- Prior runner-side strict-TLS blockers for `egazette.gov.in` and `gstat.gov.in` remain unresolved. No TLS verification was disabled. The current Actions runner was not allocated, so no new runner-side host result exists.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Complete Finance Acts, Bills and memoranda by year, especially 2009–2014; the located Finance Act 2010 extract is only sections 78–82, not the complete Act.
3. Income-tax Rules, 1962 and 2026, including all amending notifications, corrigenda, forms, schemas and validation rules.
4. Original/as-enacted CGST/IGST/UTGST and Compensation Acts, full amendment chains, Rules and CBIC notification/circular/order series.
5. DTAA/TIEA/MoU protocols and entry-into-force history; the MEA catalogue's displayed update is stale.
6. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; GSTAT E-Journal and NAA orders remain subject to terms/rights and media validation.
7. Reconcile the 21 unmatched LFS pointer paths and perform a lawful archive-wide payload rehash.

Coverage remains incomplete. No subject/year catalogue is marked complete.