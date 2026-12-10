# Live-first release sweep and collector state — 20 November 2026

- Check time: **2026-11-20T08:05:47Z** (13:35:47 IST)
- Discovery window: **2026-11-20T07:18:57Z–2026-11-20T08:05:47Z**
- Repository: [`harshyadavv2456/NeuroTrom-legal`](https://github.com/harshyadavv2456/NeuroTrom-legal)
- Main commit at start: `a95377d24b8192fc30fe5f6cda9fff3143ef999c`; tree: `c8808e689f7339366b7f1c46d2684e3f24e994fe`

## Delta

| Measure | This window |
|---|---:|
| New official in-scope publications verified | 0 |
| New queue candidates | 0 |
| New substantive tax judgments/orders verified | 0 |
| New dated guidance/form versions verified | 0 |
| New PDFs verified and archived | 0 |
| Actual LFS payload bytes added | 0 |
| Collector download attempts | 0 |
| Document-level download failures | 0 |
| Historical candidates added / PDFs added | 0 / 0 |

Zero verified releases is **not** a claim that every official catalogue was exhaustively checked. eGazette, direct CBIC Tax Information, MEA treaty and several tribunal endpoints remained unavailable; the latest Actions job did not allocate a runner.

## Official release discovery

- **Income Tax e-Filing:** [portal](https://www.incometax.gov.in/iec/foportal/) and Latest Updates were reachable. Latest dated statutory cards remain Notification 141/2026 dated 4-Nov (displayed 6-Nov) and Notification 139/2026 dated 30-Oct (displayed 3-Nov). FADS 2026 FAQ/user-manual pages are visible but expose no publication date and their records are already queued.
- **CBIC:** [Tax Information Portal](https://taxinformation.cbic.gov.in/) search surfaced 10/2026-Central Tax (Rate), dated 28-Oct. Direct portal open timed out.
- **GST Council:** [Press releases](https://www.gstcouncil.gov.in/press-release) show the 57th-meeting recommendations dated 8-Oct as the latest substantive entry; recommendations remain nonbinding until implemented.
- **Supreme Court:** [Latest Orders](https://www.sci.gov.in/latest-orders/) showed eight latest uploads around 12:11–12:12 IST on 20-Nov; surfaced matters were criminal, insolvency or otherwise non-tax.
- **Delhi High Court:** [official homepage](https://www.delhihighcourt.nic.in/web/) lists 20-Nov pronouncement PDFs, not signed individual judgments. The 19-Nov *AM Mining India Pvt Ltd v Collector of Stamps Delhi* (W.P.(C) 13257/2026) candidate is already queued and permission-skipped.
- **ITAT:** [Notice Board](https://itat.gov.in/judicial/notice_board) search results show 19-Nov cause/pronouncement lists for 20-Nov; no signed individual order body verified.
- **CESTAT:** [official homepage](https://cestat.gov.in/) responded, but final-order search was unavailable through the web reader; no CAPTCHA bypass attempted.
- **India Code:** legacy [indiacode.nic.in](https://www.indiacode.nic.in/) reports migration to [indiacode.gov.in](https://indiacode.gov.in/). The official [CGST Act bitstream](https://indiacode.gov.in/server/api/core/bitstreams/a348c7f5-37ea-4e15-8d06-93ca42daf206/content) exposes text identifying Act 12 of 2017 consolidated as on 11-Jun-2026. The matching queue record already exists but remains `terms_review_pending` and binary-unverified; this is a research lead only.
- **eGazette:** [homepage](https://egazette.gov.in/) and direct PDF opens timed out. Prior Actions TLS certificate-verification failure remains unresolved. IDs 278058, 278059 and 278064 remain pending.
- **Treaties:** the legacy [MEA treaty-agreements endpoint](https://www.mea.gov.in/treaties-agreements.htm) returned a moved/not-found page and another MEA endpoint returned 403. No new treaty/protocol surfaced.

## Live queue and manifest

- Queue: **1015** records, **1015** unique IDs, **370** direct PDF URLs, **103** candidate URLs (**98** candidate-only), and **547** without any PDF URL. Queue blob `8955e5fec1336b25ff8dd86e8a56464a8580ea2d`; updated `2026-11-20T07:20:59Z`.
- Persisted queue discovery at `2026-11-20T07:20:59Z`: 60 pages checked, 0 new candidates, 1 metadata enrichment, 6 index failures. Headless API sweep skipped under the active `www.incometaxindia.gov.in` cooldown through **2026-11-20T19:43:12Z**.
- Manifest: **2716** records, **2715** downloaded and **1** pending identity verification; **1,820,669,294** declared bytes (1,819,847,426 downloaded-status; 821,868 pending); **2** duplicate IDs. Manifest blob `95af46624c25665baa86a742307f407fcc9fd1d4`; updated `2026-11-20T07:21:29Z`.
- The pending identity record is **egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate** — ADD on Titanium Dioxide — official Gazette candidate (identity pending PDF verification); it is not counted as an archived legal instrument.
- Last LFS crosswalk (06:07:56Z): 2,459 pointer-text paths (322,272 pointer-text bytes), 267 ordinary Git PDF paths (258,143,183 bytes) and 21 unmatched pointers. Live tree has 2726 PDF paths. No archive-wide payload rehash this window; pointer-text sizes are not PDF payload sizes.
- Notification 121/2026 remains downloaded (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`) and DGIT(Systems) Notification 3/2026 remains downloaded (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`). Live LFS pointer OIDs/sizes match both manifest records; neither was requeued or redownloaded.

## Pipeline and blockers

- Workflow `.github/workflows/ingest-official-pdfs.yml` (`0739c35bcdef02cc511fc8e47218dba91e8b0df8`) still declares cron `21 * * * *`; discovery steps precede PDF ingestion.
- Latest observed Actions run [#983](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44667720635), attempt 2, failed before its first step; job 136118524068 has no executed steps and log retrieval returned `404 BlobNotFound`. Its head SHA `ab5100823410ddd6cd5359d048501ec816123cda` predates current main. No collector attempts, runner probes or LFS writes are evidenced; no stale rerun was triggered.
- Latest manifest summary (`2026-11-20T07:21:29Z`) reports 0 attempts, 0 new files, 0 downloaded/archived bytes and 0 document failures; it also records 883 permission-guard skips and 2 per-item cooldown skips. These are skips, not attempts.
- `www.incometaxindia.gov.in` cooldown remains active until 19:43:12Z. Keep TLS verification enabled for eGazette and keep GSTAT pending after prior SSL handshake failures.
- The source-registry root blob was not rewritten in this checkpoint after a transport-level HTTP/2 body-read error on the large-file write. The current run evidence is preserved in the new source-registry addendum; root registry remains at its prior 19-Nov timestamp.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment history; a consolidated copy is not the original Gazette.
2. Original S.O. 969(E) promulgation and amendment/corrigendum history for Income-tax Rules, 1962; versioned 2026 Rules and forms.
3. Income-tax Act, 2025 as-enacted text, commencement/amendment history and year-wise Finance Acts/Bills/memoranda.
4. Original/amended CGST, IGST, UTGST and Compensation Acts and post-2017 rules/notifications/circulars; India Code reuse terms remain unresolved for the queued 11-Jun-2026 CGST consolidation.
5. Treaty/protocol corpus and substantive searchable SC/HC/ITAT/CESTAT/GSTAT decisions. Catalogue/year reconciliation is incomplete.

Historical coverage is **not complete**. New-release monitoring remains first priority; historical backfill remains secondary.
