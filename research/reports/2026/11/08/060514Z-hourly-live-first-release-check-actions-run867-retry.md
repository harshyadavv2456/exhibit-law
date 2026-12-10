# NeuroTrom hourly live-first check — 8 November 2026, 11:35 IST

## Executive result

The official-source sweep from **2026-11-08 05:16:34 UTC to 06:05:14 UTC** found **no new, previously unrepresented binding Indian tax instrument or substantive tax-judgment body**. No new queue IDs were added in this check. The current-release priority remained first; the historical NAA/GSTAT page-14 attempt was blocked at retrieval and produced no unverified candidates.

- New verified PDFs: **0**
- Actual new LFS payload bytes: **0**
- Collector download attempts: **0**
- Collector download failures: **0**
- Queue records: **871**, 871 unique IDs, 0 duplicate IDs
- Manifest records: **2708**; statuses: {"downloaded":2707,"pending_identity_verification":1}
- Manifest-declared bytes: **1,816,515,074**
- Main at audit start: `84018142c0e428d06b99cd9aff1421e63f799cfa`
- Root tree at audit start: `9c6d00303cd7945e80e8a82dc4106af003435524`

The manifest was not edited: its embedded `last_run_summary` remains dated 7 November 2026 14:16:57 UTC because the collector did not run. That stale metric was not relabelled as a current ingestion result.

## 1. New official release discovery

### Income Tax Department

The live [Income Tax e-Filing home page and Latest Updates](https://www.incometax.gov.in/iec/foportal/) show:

- **Notification 141/2026**, instrument dated 4 November 2026 and portal-published 6 November, effective 1 April 2026, concerning the specified IFSC aircraft-leasing dividend TDS exemption and Form 1(N). It is already represented in the queue and manifest.
- **Notification 139/2026**, dated 30 October and portal-published 3 November, notifying the Eighth Amendment Rules, 2026 (Rule 189A/Form 112A). It is already represented.
- The 27 October Seventh Amendment Rules item remains a proposal, not enacted law.
- FADS 2026 online filing guidance and the integrated payment-module announcement are portal guidance/service announcements, not newly identified statutory instruments. Existing FADS guidance candidates are already in the queue.

No Notification 142/2026 or later 7–8 November CBDT instrument was surfaced in the checked official listing.

### CBIC and GST Council

- The CBIC Tax Information Portal search surface still exposed **10/2026-Central Tax (Rate)** dated 28 October as its latest surfaced item; the corresponding 09/10-series candidates are already represented. Direct page retrieval timed out, so no new binary or complete catalogue was verified.
- The official [GST Council What's New page](https://gstcouncil.gov.in/what-s-new) lists the 57th-meeting recommendations release and the FAQs on those recommendations. Both are already represented. The recommendations remain nonbinding until implemented through operative legal instruments.

### Supreme Court

The official [Latest Orders page](https://www.sci.gov.in/latest-orders/) now displays three orders dated 6 November and uploaded on 8 November at approximately 11:22 IST:

1. *Bar Council of the State of Telangana v. Bar Council of India* — uploaded 11:22:56.
2. *Lt. Col. (Dr.) Deep Shikha v. Union of India* — uploaded 11:22:48.
3. *Rishabh Duggal v. Bar Council of India through its Chairman* — uploaded 11:22:39.

These surfaced orders do not show a tax, customs or GST nexus and were not added to the tax-law queue. Previously identified tax/GST matters, including the Arbin Taj order, remain represented; no new tax-relevant order body was verified.

### Other official catalogues

The latest visible ITAT pronouncement lists are still index-level leads, not individual judgment bodies. The four 8-Nov DGTR procedural extension-letter candidates and 30 NAA/GSTAT page-13 historical candidates were already added in the preceding 05:16:34 UTC checkpoint; they are not new additions in this run.

## 2. Live queue and manifest

### Queue

- Records: **871**
- Unique IDs: **871**
- Duplicate IDs: **0**
- Direct PDF URLs: **324**
- Candidate PDF URLs: **58**
- Candidate-only PDF URLs: **53**
- No PDF URL: **494**
- Serialized UTF-8 bytes: **3,873,941**
- Unicode code points: **3,870,021**
- Queue blob SHA: `f430ac8cd7fe24439b3db3197c4e5f4b67589584`

### Manifest

- Records: **2708**
- Downloaded status: **2707**
- Pending identity verification: **1**
- Manifest-declared total bytes: **1,816,515,074**
- Manifest blob SHA: `e238eb461c60365066294b7d55cb9f8f06e3770e`
- Pending identity record: `egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate` — ADD on Titanium Dioxide — official Gazette candidate (identity pending PDF verification); 821868 declared bytes; path `documents/official/official-law/2026/egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate-0dc23928c106.pdf`.

Manifest declarations are not a substitute for fresh payload validation. No PDF payload was downloaded or independently parsed in this run.

### Protected notification pointers

The three current LFS pointer files were fetched from live `main` and their pointer OIDs/sizes match their manifest records:

| Document | Pointer OID | LFS size |
|---|---|---:|
| Notification 121/2026 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | 421,278 bytes |
| DGIT(Systems) Notification 3 of 2026 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | 929,515 bytes |
| Notification 141/2026 | `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061` | 323,675 bytes |

These are pointer/manifest consistency checks only; the underlying LFS payloads were not rematerialized. None was requeued.


**Timing note:** the official-source discovery cutoff was 06:05:14 UTC (11:35:14 IST). The subsequent Actions retry was triggered at 06:10:39 UTC and completed at 06:10:42 UTC (11:40:42 IST); it is an execution retry after the source-discovery window, not an additional publication check.

## 3. GitHub Actions execution

[Workflow run #867](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42451365709), attempt 3, was retried once during this check after attempt 2 had failed before steps.

- Latest job: `download-and-commit`, job ID `128647993153`
- Conclusion: failure
- Runner ID: `0` (no runner allocated)
- Steps: empty
- Log retrieval: `404 BlobNotFound`
- Collector attempts: **0**
- Collector download failures: **0**

Run #866 attempt 1 also failed before steps. The repeated failure is at Actions job startup, not a source-PDF download failure. No further retry was issued after attempt 3.

The workflow YAML still declares the hourly cron `21 * * * *` UTC and places current-release discovery before queue processing. At the source-sweep cutoff, the latest scheduled event observed was run #854; the subsequent scheduled event #868 is documented below. The repository workflow's enabled-state flag was not exposed by the available read endpoint, so its enabled state is not asserted. The separate **NeuroTrom Tax-Law Hourly Updates automation is enabled** and retains its hourly, no-end-date schedule.


### Subsequent scheduled workflow event (after the source-discovery cutoff)

GitHub then created scheduled workflow run [#868](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42453820525) at 2026-11-08 06:12:58 UTC. Attempt 1 failed before steps. One retry completed at 06:18:47 UTC (11:48:47 IST) and also failed before steps: job `128649675267`, runner ID `0`, empty steps, and log retrieval returned `404 BlobNotFound`. This confirms the scheduled event fired, but GitHub did not allocate a runner. Collector attempts and collector download failures remain 0/0.

## 4. Source accessibility and blockers

These are web-research observations, not runner probes:

| Official host | Observation in this check |
|---|---|
| `incometax.gov.in` | Accessible; Latest Updates exposed 141/2026 and 139/2026. |
| `gstcouncil.gov.in` | Accessible; 57th-meeting release and FAQ already represented. |
| `sci.gov.in` | Accessible; three fresh 8-Nov orders surfaced, none tax-relevant. |
| `taxinformation.cbic.gov.in` | Search surface exposed the 28-Oct 10/2026 rate item; direct page fetch timed out. |
| `naa.gov.in` page 14 | Direct page retrieval through the current reader returned an access error; no catalogue entries were inferred or queued. |
| `egazette.gov.in` | Known GitHub-runner TLS certificate-verification failure remains unresolved; no runner probe occurred because Actions failed before steps. |
| `itat.gov.in` | Previous direct Notice Board/What's New fetches timed out; no new runner test this check. |

TLS verification was not disabled. No third-party mirror was used.

## 5. Historical coverage and next priorities

No historical candidates were safely added in this check. The next NAA/GSTAT catalogue page is page 14 (the preceding verified page-13 range was Orders 39/2019–10/2019); page 14 must be re-fetched from the official catalogue before any IDs are added. Continue:

1. NAA/GSTAT page 14 and earlier catalogues, with exact order-number dedup against queue, manifest and registry.
2. Original/as-enacted Income-tax Acts 1961 and 2025 and amendment histories.
3. Finance Acts, Bills and memoranda by year; Income-tax Rules 1962/2026 and amending notifications/corrigenda.
4. CGST/IGST/UTGST and Compensation Acts; CBIC rules, notifications, circulars and orders.
5. Treaties/protocols, annual forms/instructions/FAQs/schemas/validation rules, and substantive SC/HC/ITAT/CESTAT/GSTAT decisions.
6. The legacy PDF audit: 267 older paths remain without modern per-file verification metadata (last reconciled split: 187 exact SHA matches and 80 distinct hashes requiring review).

No subject/year catalogue is complete. Preserve the one pending manifest identity record and the unmanifested raw Finance Act 2025 Git-blob/LFS reconciliation as open issues; no deletion or binary substitution was attempted.

## 6. Repository state and changes in this checkpoint

Audit-start main: `84018142c0e428d06b99cd9aff1421e63f799cfa`; audit-start root tree: `9c6d00303cd7945e80e8a82dc4106af003435524`. The queue and manifest were not changed. This checkpoint updates the operational report, live-first index, coverage counters, backfill blocker note and a source-observation addendum only. No PDF binary, LFS object or legal classification was created or changed.
