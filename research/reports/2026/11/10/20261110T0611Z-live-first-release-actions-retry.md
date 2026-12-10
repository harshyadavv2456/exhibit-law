# Live-first release sweep and Actions retry — 10 November 2026, 11:38 IST

## Result

- New unrepresented official tax-law releases found in this pass: **0**.
- New queue IDs: **0**. New substantive tax judgment/order bodies: **0**.
- New verified PDF binaries: **0**. Actual LFS payload bytes added: **0**.
- Historical candidates added / new official historical PDF URLs resolved: **0 / 0**.
- No queue or manifest write was needed. The two protected notification records were not requeued.

## Live repository state

Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.

| Object | Live SHA |
|---|---|
| main commit | `c63ea476cb9863bed6d4f2f984db072ffeefd997` |
| `research/download-queue.json` | `c89183f92378465941f4a1c06f30a94702bfab88` |
| `research/download-manifest.json` | `6692c48142d847d2a7ae62c8c7e61f4fa43440fe` |
| `research/source-registry.json` | `ec84b1d4cbc90617ccb690099646ed13edce3351` |
| `research/COVERAGE.md` | `792241a88d5701e04a5404cf2b6e5d66b5b5f15a` |
| `research/backfill-plan.md` | `e5c5e7f844dd5e4f9863eec93b0f167aa2d6dd7d` |
| `research/LATEST.md` | `f6433354f5df5dd4e0b8f127636beaff32b9b6a4` |
| `.github/workflows/ingest-official-pdfs.yml` | `61c0968cde5001f7bba0e2ddeae02926a46642f3` |

The authorized private-repository reader returned the live commit and individual file/blob contents, but rejected the recursive Git-tree endpoint. **No fresh tree SHA or entry count is claimed for this pass.** The last full tree/LFS crosswalk is the earlier 03:16 IST checkpoint and is not treated as a current audit.

## Queue and manifest

- Queue: **888 records**, 888 unique IDs, 0 duplicates; 338 direct PDF URLs; 58 candidate-URL records (53 candidate-only); 497 records with neither URL type; 143 recent-priority records.
- Manifest: **2,708 records**; 2,707 status `downloaded`, 1 `pending_identity_verification`; 2,697 PDF-path records.
- Manifest-declared bytes: **1,816,515,074 total**; **1,811,249,274** across PDF-path records.
- Structured media verification: **33 records / 36,369,157 bytes**. The remaining **2,664** manifest PDF-path records lack a structured `verified` media record. Manifest status and byte declarations are not a fresh full-payload rehash.
- Latest manifest summary: **2026-11-10 05:21:44 UTC**; 0 attempts, 0 new files, 0 downloaded/archived bytes, 0 downloader failures, 764 permission skips and 15 item retry-cooldown skips. The per-item cooldown hosts are `egazette.gov.in` and `www.naa.gov.in`. The legacy `www.incometaxindia.gov.in` host remains on a recorded HTTP-403 cooldown through **2026-11-10 18:38:49 UTC**; it was not retried.

## Protected and unresolved media

- **CBDT Notification 121/2026:** manifest status `downloaded`; 421,278 bytes; SHA-256 and live LFS pointer OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` match. The manifest retains a structured media-verification record. The pointer text was freshly read; the underlying payload was not freshly downloaded or rehashed.
- **DGIT(Systems) Notification 3 of 2026:** manifest status `downloaded`; 929,515 bytes; SHA-256 and live LFS pointer OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` match. The manifest retains a structured media-verification record. The pointer text was freshly read; the underlying payload was not freshly downloaded or rehashed.
- Neither protected notification was requeued.
- **Finance Act 2025:** the path `documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf` still resolves to an LFS pointer (OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`, declared size 1,280,178 bytes), but it has no matching manifest record and no fresh binary/first-page verification. It is **not counted as archived**.

## Official-release discovery

| Official source | Fresh finding | Triage |
|---|---|---|
| Income Tax e-Filing | Latest dated entries remain 06-Nov-2026 (Notification 141/2026) and 03-Nov-2026 (Notification 139/2026). | Both are already represented in the manifest; no new dated item. FADS Form 1 FAQ and Form 3 manual pages are already queued as undated HTML guidance; no new direct PDF attachment was resolved. |
| CBIC Tax Information Portal / CBIC-GST | Search index's latest dated Tax Information Portal items remain 28-Oct-2026, including Notification 10/2026-Central Tax (Rate) and parallel rate notifications. CBIC-GST homepage shows HSNS Notification 03/2026 and earlier HSNS items. | Already represented in queue/manifest. Direct Tax Information Portal open timed out in web retrieval; search-index results responded. |
| GST Council | Latest press-release listing remains 08-Oct-2026, recommendations of the 57th GST Council meeting. | Already represented; recommendations remain nonbinding unless implemented through the relevant legal instrument. |
| DGTR SETU | Latest published row is AD/OI/054/2026, a 09-Nov-2026 second extension for Clavulanic Acid PUC/PCN comments. The 08-Nov extension rows are also visible. | The 09-Nov candidate and 08-Nov rows are already queued. AD/OI/063/2026 is displayed with a 12-Nov-2026 publication date and was excluded as future-dated. DGTR reproduction permission remains required before media ingestion. |
| Supreme Court / ITAT | Supreme Court latest-orders page shows 06-Nov-2026 orders uploaded 08-Nov; no new tax order body was surfaced. ITAT's 09-Nov entries are pronouncement lists/cause-list material, not substantive decision bodies. | Existing tax-related Supreme Court candidates remain queued; no new substantive decision body added. |
| eGazette | Recent search-index rows surfaced 04-Nov and 06-Nov non-tax notices; direct page retrieval timed out. | No new tax-specific 10-Nov item verified. Keep eGazette candidates pending and retain strict TLS. |

Web-side page responses do not prove GitHub Actions runner reachability. Runner-side host tests did not execute in this pass.

## Actions and source blockers

- Existing workflow: `.github/workflows/ingest-official-pdfs.yml`; its YAML still declares hourly cron `21 * * * *` UTC and runs new official-source discovery before PDF ingestion.
- Existing Actions run [#912](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42648849248) was retried once. Latest job **129664875544** ended `failure`, exposed **0 steps**, and its log download returned **404 BlobNotFound**. No runner started, no collector attempt occurred, and no runner-side host test ran. This is an Actions job/provisioning/log-artifact failure, not a downloader failure.
- Last recorded runner/source blockers (not retested here): eGazette strict-TLS certificate verification failure; CBIC Tax Information Portal issuer-chain/502 issues; GSTAT TLS handshake failures; CESTAT CAPTCHA gate; and the legacy Income Tax host's HTTP-403 cooldown. No TLS or CAPTCHA bypass was used.

## Highest-value historical gaps still open

1. Original as-enacted Income-tax Act, 1961, separately from later consolidated texts, plus amendment/commencement history.
2. Income-tax Act, 2025 authoritative version, amendments and commencement history.
3. Original enacted Finance Acts and related Bills/memoranda, especially 2009–2014; keep Bills and explanatory documents separate from enacted Acts.
4. Complete Income-tax Rules, 1962 and 2026, amending notifications/corrigenda, forms, instructions, FAQs, schemas and validation rules.
5. Original GST Acts and amendments, Rules, CBIC notifications/circulars/orders/forms.
6. DTAA/TIEA/MoU treaty texts and protocols with effective dates.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgment and order bodies, not just listing pages.
8. Full LFS payload/signature/first-page/hash audit and lawful migration of ordinary-Git PDFs.

Coverage remains incomplete. No source terms, TLS, CAPTCHA or first-page identity control was bypassed.
