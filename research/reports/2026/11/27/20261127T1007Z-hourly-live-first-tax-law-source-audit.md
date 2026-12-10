# NeuroTrom — hourly live-first tax-law source audit
**Checked:** 27-Nov-2026 15:37 IST (2026-11-27T10:07:09Z)

## Newly published official candidates since the last successful source check

### Gazette releases dated 27-Nov-2026

1. **Gazette ID CG-DL-E-27112026-278212** — official eGazette listing: Ministry of Finance, “Notification u/s 45(3)(a)(i) r.w.s. 45(4)(b) ...”, 27-Nov-2026, listed size 0.96 MB. This provision-reference title appears in the Income-tax Act, 2025 framework, but the PDF was not parsed in this pass; retain as an **unclassified official tax-law candidate** until the exact notification number, beneficiary, publication text, commencement and legal identity are read from the binary. PDF locator: https://egazette.gov.in/WriteReadData/2026/278212.pdf
2. **Gazette ID CG-DL-E-27112026-278190** — official eGazette listing: Ministry of Finance, “Tariff Value Notification ...”, 27-Nov-2026, listed size 0.72 MB. Customs/tariff candidate; exact notification number, goods, tariff values and effective date remain **unverified**. PDF locator: https://egazette.gov.in/WriteReadData/2026/278190.pdf

Both are newly published official listing candidates, not verified document binaries or archived media. Direct PDF open returned an internal reader error; no TLS-bypassing retrieval was attempted.

### GSTN advisories dated 26-Nov-2026

3. **GSTN Advisory 691 — “Enhancements in Refund Application (FORM GST RFD-01)”**. Official advisory endpoint identified: https://services.gst.gov.in/services/advisoryandreleases/read/691 . Secondary source summaries link to that exact official page and report revised RFD-01 functionality from **1-Dec-2026**, including two new refund categories and a transition rule for applications remaining in draft/saved/submitted status. The official page itself could not be opened by the reader in this pass; therefore record it as a new official advisory candidate with primary-text retrieval pending, and keep it clearly labelled portal guidance rather than legislation.
4. **GSTN Advisory 690 — scheduled e-Invoice service maintenance**. Official advisory endpoint identified: https://services.gst.gov.in/services/advisoryandreleases/read/690 . Secondary sources reproduce the 26-Nov advisory: e-Invoice JSON downloads via portal/API unavailable **28-Nov 09:00 to 29-Nov 13:00 IST**, while IRN generation continues. This is operational guidance; primary page retrieval remains pending.

### Supreme Court — newly indexed tax-order candidates

The official Supreme Court Latest Orders search index showed the following tax-related orders uploaded on 26-Nov-2026. Case-title/index discovery is not equivalent to a verified signed order body:

- **Assistant Commissioner of Income Tax (International Taxation), Circle 1(1)(1) v. GE Renewables Grid LLC**, SLP(C) 41316/2026; order dated 26-Nov-2026, uploaded 26-Nov.
- **Director of Income Tax-II (International Taxation) v. New Skies Satellite B.V.**, MA 3013/2026 in SLP(C) 28186/2016; order dated 25-Nov, uploaded 26-Nov.
- **Commissioner of Income Tax (International Taxation) 2 v. Nortel Network Singapore Pte Ltd**, MA 3172/2026 in SLP(C) 19998/2019; order dated 25-Nov, uploaded 26-Nov.
- **Commissioner of Income Tax (International Taxation) 2 v. ZTE Corporation**, MA 3014/2026; order dated 25-Nov, uploaded 26-Nov.

Official index: https://www.sci.gov.in/latest-orders/ . The live page itself rendered “No records found” when opened; the search index surfaced the entries. Direct signed PDF URLs and substantive holdings were not verified. Queue these as case-law identity-resolution candidates, not as archived judgments.

## Official PDF text re-verification of 25-Nov Gazette candidates

The official eGazette PDF reader successfully returned and identity-matched the publication text for:

- **G.S.R. 1005(E), Gazette 278172** — corrigendum to the English version of Notification 05/2026-Central Tax / CGST (Amendment) Rules, 2026. Corrects “10A.” to “10A; or” and inserts clauses concerning no business at declared premises and invoices without supply. No separate commencement clause is stated. https://egazette.gov.in/WriteReadData/2026/278172.pdf
- **Notification 08/2026-Central Tax, G.S.R. 1006(E), Gazette 278173** — CGST (Second Amendment) Rules, 2026; substitutes CGST Rules 2017 rule 20(5)–(6) for electronic cancellation where returns and dues are satisfied, otherwise referral to the proper officer. Commencement **1-Dec-2026**. https://egazette.gov.in/WriteReadData/2026/278173.pdf
- **Notification 153/2026, S.O. 6385(E), Gazette 278168** — Income-tax (Removal of Difficulties) Order, 2026; for AY 2026–27, transfer-pricing tolerance is 1% for qualifying wholesale trading and 3% in other cases; commencement on Gazette publication. https://egazette.gov.in/WriteReadData/2026/278168.pdf

These are **official PDF text/source identity checks through the web PDF reader only**. No raw PDF binary was downloaded to the runner/container; no raw `%PDF-` signature, independently parsed local first page, redirect-final URL, byte count, SHA-256, LFS payload or rights clearance was verified. They are not claimed archived. Gazette reproduction/terms review remains required under the collector's source registry.

## Repository, queue, manifest and Actions

- Re-fetched live main-branch blobs:
  - `research/download-queue.json`: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`
  - `research/download-manifest.json`: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`
  - `research/source-registry.json`: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
- The Contents API returned empty content for the large queue and manifest. I could not safely parse or modify the authoritative queue, verify idempotent membership, calculate the current queue size, recompute manifest count/declared bytes, or reconcile LFS.
- Last parseable checkpoint still reports **1,038 unique queue IDs** and **2,716 manifest records** (2,714 unique, 2 duplicates; 2,715 downloaded-status, 1 pending). These are stale checkpoint claims, not current counts or binary/LFS proof. Declared byte totals cannot be freshly recomputed.
- Workflow YAML still declares hourly cron `21 * * * *` UTC, strict TLS, discovery before ingestion, and the authoritative LFS ingestion path. No workflow dispatch or Actions run-list tool is available in the connected GitHub functions for this pass. Last known recorded run #1020, attempt 2, failed before runner execution; no runner-side source probe or collector metrics were evidenced. A newer run status cannot be confirmed here.
- Queue additions / manifest records safely persisted this pass: **0 / 0**. No repository write was attempted against the unreadable queue/manifest.

## Run delta

- Newly published official tax-law candidates discovered: **2 Gazette entries** (278212, 278190), plus **2 GSTN advisories** (690, 691).
- Newly text-identity-verified official Gazette PDFs: **2** (278172, 278173); 278168 was re-confirmed.
- New archive-verified PDFs: **0**.
- Actual LFS payload bytes added: **0**.
- Collector attempts/failures in this run: **not measurable** (no Actions run list/dispatch access; no runner executed by this research pass).
- Historical subject/year catalogue families reconciled: **0**.

## Outstanding priorities

1. Get exact binary PDFs and identity/date/effective-date metadata for 278212 and 278190; resolve via official alternative hosts if eGazette retrieval fails, without disabling TLS.
2. Retrieve GSTN 690/691 primary advisory pages and determine whether any authorized official PDF attachments exist; do not treat portal guidance as enacted law.
3. Resolve direct official signed order PDFs for the four Supreme Court tax matters above; prioritize substantive tax decisions over cause lists.
4. Reconcile live queue/manifest and current LFS objects when a complete read is available; do not requeue Notification 121/2026 or DGIT(Systems) Notification 3/2026 without fresh invalid-media evidence.
5. Continue historical gap work: original Income-tax Act 1961 and Rules 1962/S.O.969(E) chain; Finance Acts/Bills/memoranda by year (especially 2009–2014); Income-tax Act 2025/Rules 2026 transition; GST Acts and post-2017 amendments; treaties/protocols; annual forms/schema/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT decisions.

Coverage remains incomplete. Live-release discovery stays first; historical reconciliation continues secondarily.
