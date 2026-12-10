# Live-first official Indian tax-law check — 21-Nov-2026 02:16:47Z

## Executive result

- **New official releases verified since the 20-Nov-2026 22:04:31Z checkpoint: 0.** The official Income Tax e-Filing latest-news page still shows 06-Nov Notification 141/2026 and 03-Nov Notification 139/2026 as its latest dated statutory entries. The official CBIC Tax Information Portal latest-updates surface still shows 28-Oct-2026 as its latest dated notification batch. The official eGazette results inspected show 20-Nov rows, not a new 21-Nov tax publication. No new substantive court/tribunal decision body was verified.
- **New candidates added to queue: 0. New verified PDF binaries: 0. Actual LFS payload bytes added: 0. Collector attempts: 0. Document retrieval/validation failures: 0.** No collector runner executed in this check.
- Two already-known official eGazette candidates remain unresolved: **CG-DL-E-20112026-278085** and **CG-DL-E-20112026-278098**. Their direct eGazette PDF URLs could not be opened by the web reader; the known GitHub Actions eGazette TLS certificate failure remains unresolved. They were not reclassified from third-party text.
- Third-party-only leads for Gazette IDs **278096** and **278090** remain unconfirmed by an official listing or official binary. A third-party source also surfaced possible CBIC Notification 37/2026-Customs and Circular 48/2026-Customs portal paths; the official pages could not be opened or independently matched in this check. These are research leads only, not queue entries or archived documents.
- No repository queue or manifest write was attempted. The current queue and manifest blob SHAs match the last parsed snapshot, but the connector returned blank content for both oversized JSON files. A safe idempotent queue mutation could not be prepared without the full queue body.
- The report and source-registry addendum record this check. `COVERAGE.md` and `backfill-plan.md` remain unchanged because no subject/year catalogue reconciliation was completed.

## Live repository state

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Latest observed main commit at start: `c6cc9002c29adbc3acf8b5a851743b40620a518a`.
- Queue blob SHA: `a49133babaed99e7837a475bb12c6c19bb29dd9c` (same as the last parsed snapshot).
- Manifest blob SHA: `66e9d68372efdd89abf30183679bfa7c59648fb8` (same as the last parsed snapshot).
- Workflow blob SHA: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`.
- `research/LATEST.md` blob SHA before this update: `b48588f2713fadb8d13364da718ec23e35599d57`.
- A fresh recursive `main` tree and tree SHA could not be retrieved: the available authenticated connector exposes file/blob reads but rejected the recursive-tree fetch for this private repository. No current tree count or tree SHA is claimed.

### Queue

The unchanged queue blob's last parsed contents report:

- **1,018 records / 1,018 unique IDs / 0 duplicate IDs**.
- 373 direct PDF URLs.
- 103 candidate PDF URLs (98 candidate-only).
- 547 records without either direct or candidate PDF URL.
- Queue `updated_at_utc`: `2026-11-20T14:52:35Z`.

The connector returned an empty content string for the current queue file (blob SHA above), including when a line range was requested. Since the blob SHA is unchanged, the last parsed counts remain the current known snapshot; no candidate was appended or requeued.

### Manifest

The unchanged manifest blob's last parsed contents report:

- **2,716 records / 2,714 unique document IDs / 2 duplicate IDs**.
- 2,715 records marked downloaded; 1 pending identity verification.
- **1,820,669,294 declared bytes** total: 1,819,847,426 downloaded-status bytes and 821,868 pending bytes.
- Manifest `updated_at_utc`: `2026-11-20T14:53:26Z`.

The persisted `last_run_summary` is also timestamped 14:53:26Z and is stale for this check. Its old values (0 attempts, 0 new files, 0 bytes, 0 failures and 886 permission skips) are not presented as current-run metrics. The connector returned an empty content string for the current manifest file; no manifest mutation was made.

### Protected records: Notification 121/2026 and Notification 3 of 2026

Both live LFS pointer files were re-read on `main`:

- Notification 121/2026 pointer blob SHA `cd61e18ad863141661ab7238091f61e42a061fd5`; LFS OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size **421,278 bytes**.
- DGIT(Systems) Notification 3 of 2026 pointer blob SHA `3bc7db17bcd420a878545d2899ceeaee2df54d09`; LFS OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size **929,515 bytes**.

Their pointer OIDs/sizes match the last parsed manifest records, which remain marked downloaded. Neither was requeued. The underlying LFS payloads were not materialized or rehashed in this check; pointer metadata is not a fresh payload verification.

## Official-source discovery

### Income Tax Department / CBDT

- Official e-Filing homepage and Latest News surfaces responded.
- Latest dated statutory entries remain Notification 141/2026 (dated 04-Nov-2026, posted 06-Nov-2026) and Notification 139/2026 (dated 30-Oct-2026, posted 03-Nov-2026). No later dated statutory release appeared.
- The homepage also displays FADS Form 3 online filing availability and the integrated payment module supporting the Income-tax Acts 1961 and 2025. These are portal/product updates without a new dated legal instrument in the surfaced material; no new law was queued.

Official source: https://www.incometax.gov.in/iec/foportal/latest-news

### Department of Publication / eGazette

- Official search results show 20-Nov-2026 Extraordinary Gazette entries, including Gazette ID `CG-DL-E-20112026-278098` (Ministry of Finance, truncated subject “Exemption from Applicable Customs Duty and In...”), and earlier-inspected ID `CG-DL-E-20112026-278085` (Ministry of Finance / Department of Revenue / Customs Wing CBIC, customs Section 7 subject).
- Other visible 20-Nov entries 278099 (environment) and 278100 (petroleum) are not tax-law candidates.
- Direct official PDF opens attempted for `https://egazette.gov.in/WriteReadData/2026/278085.pdf` and `https://egazette.gov.in/WriteReadData/2026/278098.pdf` were inaccessible through the web reader. No binary, final URL, PDF signature, first-page identity, byte count or SHA-256 was obtained.
- The previously recorded GitHub Actions `SSL: CERTIFICATE_VERIFY_FAILED` blocker remains. TLS verification was not weakened.

Official source: https://egazette.gov.in/

### CBIC / CBIC Tax Information Portal

- The official CBIC Tax Information Portal homepage/search surface responded. Its latest dated updates still displayed 28-Oct-2026 entries including Notification 10/2026-Central Tax (Rate), 10/2026-Integrated Tax (Rate), 10/2026-UTGST (Rate) and 09/2026-Central Tax (Rate).
- The official CBIC homepage responded; its visible “What’s New” list includes Notification 03/2026-HSNS CESS, Advisory 09/2026 (05-Jun-2026), Notifications 02/2026 and 01/2026-HSNS CESS, and HSNS Act No. 35 of 2025. No new post-checkpoint publication date was verified.
- A third-party discovery lead suggested these possible official portal paths for 20-Nov publications: `https://taxinformation.cbic.gov.in/view-pdf/1010834/ENG/Notifications` (claimed Notification 37/2026-Customs) and `https://taxinformation.cbic.gov.in/view-pdf/1003360/ENG/Circulars` (claimed Circular 48/2026-Customs). Direct opens of both paths were inaccessible through the web reader; exact official content, publication date, final URL and identity were not independently verified. They remain third-party-derived leads only, not official archive records, and were not queued or classified.

Official source surfaces: https://taxinformation.cbic.gov.in/ and https://cbic-gst.gov.in/

### Courts and tribunals

- Supreme Court of India Latest Orders responded. The visible tax/revenue case listings (including CBIC v. Gupta Enterprises, Superintendent of Central Tax v. R K Gold, Antrix Corporation v. Assistant Commissioner of Commercial Taxes, HDFC Bank v. Commissioner of Central Excise and other customs/service-tax matters) were already surfaced before the previous 22:04:31Z checkpoint. Listing metadata alone does not establish an order's holding; no new substantive order body was verified.
- ITAT homepage responded and showed pronouncement lists for 20-Nov-2026 and future cause/bench lists. These are not signed individual orders. Direct notice-board retrieval timed out.
- GST Council newsletter/archive pages responded; the latest listed newsletter is the 85th edition (April 2026), and the latest identified recommendations are from the 57th meeting (08-Oct-2026). Recommendations remain nonbinding until implemented through operative instruments.
- MEA treaty page's last recorded blocker remains HTTP 403; CESTAT final-order search remains CAPTCHA-gated; GSTAT has prior TLS handshake failures. These were not retested from a runner because no runner was allocated. No new treaty/protocol or substantive tribunal decision body was verified.

Official source surfaces:
- https://www.sci.gov.in/latest-orders/
- https://itat.gov.in/
- https://gstcouncil.gov.in/gst-council-newsletter
- https://gstcouncil.gov.in/archive-press-release

## Actions and runner

- Latest directly inspectable workflow run remains **#989**: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44818428884
- The latest attempt's job ID is **136656087018**, status completed / conclusion failure. The job-steps endpoint returned an empty list; the job-log endpoint returned **404 `BlobNotFound`** (observed at 2026-11-21T02:16:47Z). No runner-side collector step or source test executed.
- The connected GitHub actions do not expose a repository-wide workflow-run listing. Run #989 is the latest directly inspected run, not a claim that no later run exists.
- Workflow YAML remains hourly at `21 * * * *` UTC and orders live eGazette discovery and official portal/court discovery before LFS verification and PDF ingestion. Strict TLS remains enabled. No workflow or automation schedule setting was changed.
- No runner-tested source hosts can be claimed for this check.

## Historical backfill status

Still incomplete. Highest-value gaps remain:

1. Original/as-enacted Income-tax Act 1961 and complete amendment, commencement and savings history.
2. Original Income-tax Rules 1962, S.O. 969(E), amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2011–2014.
4. Income-tax Act 2025 and Income-tax Rules 2026 versions, commencement/transition provisions, amendments, forms and validation schemas.
5. Post-2017 CGST, IGST, UTGST and Compensation Acts, Rules, CBIC notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty texts, protocols and entry-into-force/effective-date histories.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. 21 previously audited unmatched LFS pointer paths and archive-wide LFS payload re-hash; 278 unindexed archived documents noted in the prior integrity audit.

No subject/year catalogue reconciliation was completed. `COVERAGE.md` and `backfill-plan.md` were not marked complete or changed. No completeness claim is made.
