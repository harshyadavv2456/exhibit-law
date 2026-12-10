# Hourly live-first tax-law collector report — 29 November 2026, 16:36 IST / 11:06 UTC

## Live repository state

- Start-of-run live main tree SHA: `58de331478cbf7d3892b0277126ac31bc3b9d3ec`.
- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`; manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`. Both were re-fetched after the discovery write and remained unchanged. Their large contents returned empty from the authorized GitHub connector, so a fresh full parse was not possible.
- Carried-forward latest live snapshot: queue **1,038 records**; manifest **2,716 records / 2,714 unique / 2 duplicate**, 2,715 downloaded-status records, only **33** with explicit `media_verification.status=verified`. Declared manifest bytes **1,820,669,294**; deduplicated by document ID **1,820,170,606**. These are snapshot values, not freshly parsed current counts or a verified LFS audit. Manifest run summary last reported stale at 21-Nov-2026.
- Tree inventory in the latest coverage snapshot: 2,439 pointer-like PDF Git blobs totaling 319,680 bytes of pointer text. This is not LFS payload size.
- Current addendum commit: `83a23442c9153767d01ba340a6eeabcd0908b75d`. It records one official DGTR candidate metadata-only; canonical queue and manifest were not changed.

## New official publication discovery

1. **DGTR — Pentaerythritol second questionnaire-response extension**, File No. 6/61/2026-DGTR, SETU Case AD/OI/062/2026, dated **25-Nov-2026**. The official DGTR case catalogue identifies the item and its 115.05 KB listing; the official PDF text extraction identifies the first page and states the final response deadline is **9-Dec-2026**. Direct official PDF: https://dgtr.gov.in/sites/default/files/2026-11/Second%20extension%20of%20Time_Pentaerythritol.pdf. Candidate ID `dgtr-pentaerythritol-second-extension-2026-11-25` is recorded in [this metadata addendum](../download-queue-addenda/2026-11-29/20261129T1103Z-hourly-discovery-pentaerythritol.json). DGTR website policy requires prior permission before reproduction; permission is not granted/recorded. This is a procedural trade-remedy notice, not a duty-imposition notification.
2. **GSTAT listing update:** the official Latest Updates index now displays 29-Nov beside “Reconstitution of Benches and revised classification of categories of cases”; the same subject was previously listed 28-Nov and the official Public Announcements archive shows Office Order 4/2026 dated 1-Aug. The detail route timed out, so this is a listing-date/version lead only—not proof of a new order or revised attachment. The 28-Nov BharatKosh circular listing was already recorded in the prior checkpoint; no duplicate candidate created.
3. Cross-check: official eGazette recent Extraordinary entries show Ministry of Finance IDs 278237 (Income-tax Ninth Amendment Rules, 2026) and 278238 (Appointment of Common Adjudication Authority), dated 27-Nov; both are already staged, identity/locator still pending. The 28-Nov weekly Gazette multi-subject entries remain unparsed; no tax classification inferred.
4. CBDT/e-Filing latest dated news surfaced **6-Nov-2026** (Notification 141/2026) and **3-Nov-2026** (Notification 139/2026); no later dated item found in this pass. CBIC Tax Information Portal latest indexed notification batch remains **28-Oct-2026** (10/2026-Central Tax (Rate), 10/2026-IGST (Rate), 10/2026-UTGST (Rate), and 09/2026-Central Tax (Rate)). GST Council latest substantive recommendation remains its 57th meeting, 8-Oct-2026; recommendations are nonbinding until implemented by operative instruments.
5. Supreme Court official index confirms the already-staged **CGST and Central Excise v. Indore Treasure Market City Pvt. Ltd.**, C.A. 14942/2026, Diary 55662/2024, listed 28-Nov-2026. Signed PDF locator/binary still pending; no duplicate candidate added.

## Media and Actions result

- New verified PDF binaries: **0**.
- New manifest records confirmed: **0**.
- Actual LFS payload bytes added: **0**.
- Download/identity failure attempts by this run: **0** (no ingestion runner executed); source retrieval blockers are listed below. PDF text extraction for the DGTR item is not binary verification. No item is claimed archived.
- Actions [run #1032](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46253025381), attempt 2, failed before any workflow steps. Job 141315330996 had no step summaries; log retrieval returned Azure 404 `BlobNotFound`. Authenticated rerun was accepted, but it also failed before runner assignment; no collector/LFS activity is evidenced. The hourly workflow schedule remains configured.

## Source reachability / blockers

- **Worked through web research:** `dgtr.gov.in` official case listing and PDF text; `setu.dgtr.gov.in` official notifications list; `gstat.gov.in` indexed listing; `egazette.gov.in` recent index; official Income Tax e-Filing/Income Tax Department, CBIC Tax Information Portal, GST Council and Supreme Court listings.
- **Not runner-tested this run.** `gstat.gov.in` individual detail pages timed out in web retrieval. eGazette runner-side TLS certificate verification failure remains previously recorded; strict TLS was not bypassed. DGTR reproduction permission is pending. Queue/manifest bodies could not be parsed through the authorized connector due empty content returns.
- Canonical queue persistence was not attempted because its full current JSON was unavailable; the new candidate is a separate metadata addendum and is explicitly **not merged into the canonical queue**.

## Historical backfill

Catalogue families reconciled this run: **0**. Highest-value gaps remain: Income-tax Act 1961 and Rules 1962 original texts/amendment-commencement chain; year-wise Finance Acts/Bills/memoranda; Income-tax Act 2025 and Rules 2026 transition/forms/schema; GST Acts and post-2017 CBIC rules/notifications/circulars/orders; treaties/protocols; annual forms/instructions/FAQs/validation rules; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and LFS pointer-to-manifest reconciliation. Coverage remains incomplete.

Sources: [DGTR case catalogue](https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-pentaerythritol-originating-or-0) · [SETU notifications](https://setu.dgtr.gov.in/Notifications) · [GSTAT Latest Updates](https://gstat.gov.in/Whats-new) · [eGazette](https://egazette.gov.in/) · [Income Tax latest news](https://www.incometax.gov.in/iec/foportal/latest-news) · [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) · [GST Council](https://www.gstcouncil.gov.in/) · [Supreme Court](https://www.sci.gov.in/).
