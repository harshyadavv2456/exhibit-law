# 11 November 2026 — live-first release and Actions runner audit

## Executive delta

Discovery window: 2026-11-11 06:07–07:12 UTC. **New verified binding tax instruments: 0. New substantive official tax judgments/orders verified: 0. New verified PDFs: 0. New PDF/LFS bytes: 0.**

The live collector queue gained two official DGTR procedural notices dated 11 November at the 06:42 UTC portal-discovery pass. They concern questionnaire-response extensions in anti-dumping investigations. They are customs/trade-remedy procedural material, not duty-imposition notifications or enacted tax law, and their records require prior reproduction permission. Both are already present in the live queue; neither was re-added by this audit.

## Official release discovery

- **Income Tax e-Filing:** the latest dated legal updates visible remain Notification 141/2026 (dated 4 November, listed 6 November) and Notification 139/2026 (dated 30 October, listed 3 November). The 27 October Seventh Amendment Rules item remains a proposal, not enacted Rules.
- **CBIC:** the latest visible Tax Information Portal notification batch remains dated 28 October 2026.
- **GST Council:** the latest substantive press release remains the 57th Meeting recommendations dated 8 October 2026. Council recommendations are nonbinding until implemented by operative instruments.
- **Supreme Court:** the latest visible judgments are dated 6 November; the latest visible orders are dated 5 November and include uploads on 10 November. No new tax-relevant decision body was identified in the visible latest lists.
- **ITAT:** official pages show 10 November uploads, including pronouncement lists, cause lists and administrative notices. These are not themselves signed substantive orders. No new individual order with a verified official PDF URL was established in this pass.
- **eGazette:** the official index surfaced a 10 November Ministry of Finance row, Gazette ID CG-DL-E-10112026-277819. The direct eGazette page/PDF could not be opened in this pass; no legal classification or queue entry was created from the index title alone.
- **DGTR:** two 11 November procedural extension notices were already added by the collector:
  - `dgtr-notification-dcc-puc-pcn-eqr-extension-1-f07e173d` — DCC questionnaire-response extension; official DGTR PDF URL is recorded in the queue; prior reproduction permission required.
  - `dgtr-notification-sodium-cyanide-puc-pcn-eqr-extension-1-0937be05` — Sodium Cyanide questionnaire-response extension; official DGTR PDF URL is recorded in the queue; prior reproduction permission required.

The two DGTR records are kept distinct from binding tax instruments. No third-party mirror was used as an archive source. Any nonofficial case-law search leads remain unqueued until the corresponding official court/tribunal record and media URL are verified.

## Live repository and queue

Repository: `harshyadavv2456/NeuroTrom-legal`

- Live `main`: `548149f10ddc8e96477c6c36714679a14063284a`.
- Queue blob: `8eb8271bbdc02bb1b99b710d362456c93696806e`.
- Manifest blob: `abb7a2b64c95149356a38836f7ee274c5990ee85`.
- Source-registry blob: `bd7f64d27e8a05d223a87d94eb3f857d8f59f9d8`.
- Queue: **892 records, 892 unique IDs, 0 duplicate IDs**; 342 direct PDF URLs; 58 candidate/alternate URL records (53 candidate-only); 497 records without either URL type. There are 550 records without a direct PDF URL.
- Manifest: **2,708 records**, 2,697 PDF paths, 2,696 downloaded-status PDF paths and 1 pending PDF path. Declared bytes remain **1,816,515,074 overall** and **1,811,249,274 across PDF paths**.
- The current manifest's 06:42:33Z summary reports 892 queued, 0 attempted, 892 remaining, 0 new files, 0 bytes downloaded, 0 bytes archived, 768 permission skips and 15 item-cooldown skips. This is a collector metadata summary, not evidence that GitHub Actions ran.

## Media and LFS crosswalk

The current tree still contains 2,718 PDF paths: 2,451 LFS pointer-text files (321,223 pointer-text bytes) and 267 ordinary-Git PDFs (258,143,183 bytes). The manifest tracks 2,430 LFS pointers declaring 1,553,106,091 payload bytes; 21 pointer paths remain unmanifested. All manifest PDF paths were present in the previous tree crosswalk. No full LFS payload rehash was performed in this pass. Pointer-text sizes and manifest-declared payload sizes are not newly uploaded PDF bytes.

The two protected notifications remain represented by matching live LFS pointers:

- Notification 121/2026: pointer OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278 bytes.
- DGIT(Systems) Notification 3 of 2026: pointer OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515 bytes.

Their prior structured media-verification records remain unchanged. The PDF binaries were not freshly downloaded in this pass; neither notification was requeued.

## GitHub Actions

- Workflow: `.github/workflows/ingest-official-pdfs.yml`, blob SHA `0739c35bcdef02cc511fc8e47218dba91e8b0df8`.
- Hourly cron remains `21 * * * *` UTC.
- Manual run [#921](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42960174878) was retried once through the authenticated GitHub Actions API. Attempt 2 failed at 07:10:26Z; job 130380036171 had **zero steps**, and log retrieval returned HTTP 404 `BlobNotFound`. No runner was allocated and the collector did not execute.
- No further retry was attempted in this pass. The schedule was not disabled or paused.

## Source observations and blockers

Web/search surfaces responded for Income Tax e-Filing, the CBIC Tax Information Portal index, GST Council, Supreme Court, ITAT listings and the DGTR SETU portal. Direct eGazette opens timed out/returned 502; the ITAT homepage direct open timed out; direct DGTR PDF opens were inaccessible through the research browser. These observations are **not** GitHub Actions runner reachability tests; no runner-side host probe occurred.

Existing source blockers remain: strict-TLS certificate failure/cooldown at eGazette; legacy Income Tax host HTTP 403 cooldown through 2026-11-11 18:43:38Z; prior GSTAT strict-TLS handshake failure; CBIC issuer-chain/direct-open timeout; CESTAT CAPTCHA; and DGTR prior-permission requirements. Do not weaken TLS or bypass CAPTCHA/terms.

The source-registry file was not changed because no new runner-side host result was obtained. Its live blob SHA is recorded above.

## Historical coverage

No historical backfill IDs or historical PDFs were added in this pass. Highest-value gaps remain:

1. Original as-enacted Income-tax Act, 1961 and amendment/commencement history.
2. Original Income-tax Act, 2025 Gazette text and commencement/version history, with strict-TLS provenance.
3. Finance Acts 2009–2014, especially the complete original Finance Act 2010 binary.
4. Income-tax Rules 1962 and 2026, including amendments and corrigenda.
5. CGST, IGST, UTGST and Compensation Acts, plus the post-2017 CBIC notification/circular/order series.
6. Treaty, DTAA, TIEA and protocol corpus, subject to source terms.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions/orders.
8. Annual forms, instructions, schemas and validation rules.
9. Full LFS payload rehash and reconciliation of the 21 unmanifested pointer paths.

**Coverage remains incomplete.** No subject/year family is marked complete.

## Run totals

| Measure | Delta |
|---|---:|
| New binding tax instruments verified | 0 |
| New official substantive tax decisions verified | 0 |
| New DGTR procedural queue records already added by collector | 2 |
| New verified PDF binaries | 0 |
| Actual PDF/LFS bytes added | 0 |
| Collector attempts in latest manifest summary | 0 |
| GitHub Actions runner executions | 0 |
| Historical backfill IDs added | 0 |
