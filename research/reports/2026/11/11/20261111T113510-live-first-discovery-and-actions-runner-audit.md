# Live-first discovery and Actions runner audit — 11 November 2026, 11:35 UTC

## Executive delta

- Discovery window: 2026-11-11T09:12:26Z to 2026-11-11T11:35:10Z.
- New binding tax instruments: **0**; new official guidance candidates: **0**; new substantive tax judgment bodies: **0**; new queue IDs: **0**.
- Three current 11-Nov DGTR procedural extension notices (DCC, Persulphates and Sodium Cyanide) were re-confirmed, but all three were already in the queue and are marked **permission_required**. They are procedural extension notices, not duty-imposition notifications.
- Historical candidates added: **0**; verified alternate official PDF URLs resolved: **0**.
- New verified PDFs: **0**; actual LFS bytes uploaded: **0**.
- Collector download attempts: **0**; collector failures: **0**. The latest scheduled Actions run failed before visible steps, so no runner-side collector or source probe occurred.

## Current official-source findings

- [Income Tax e-Filing latest news](https://www.incometax.gov.in/iec/foportal/latest-news): latest dated statutory entries remain Notification 141/2026 (portal 06-Nov; instrument dated 04-Nov; effective 01-Apr-2026) and Notification 139/2026 (portal 03-Nov; instrument dated 30-Oct); both are already represented. The 27-Oct Seventh Amendment Rules item is a proposal, not enacted law. FADS Form 3 availability and the integrated payment-module announcement are undated operational notices.
- [Official FADS Form 3 manual](https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um): HTML guidance only. The parent [Form 3 page](https://www.incometax.gov.in/iec/foportal/newdownloads/form3) exposes PDF-icon SVGs, not PDF attachments. The existing HTML-only guidance record remains queued; no new PDF candidate.
- [DGTR](https://www.dgtr.gov.in/en): three 11-Nov notices for DCC, Persulphates and Sodium Cyanide are already queued. Their current queue records remain permission-required; no reproduction or download was attempted.
- [CBIC-GST](https://cbic-gst.gov.in/): current search surface shows existing HSNS notifications/advisories; no new 11-Nov tax instrument surfaced.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/): the search surface still shows 28-Oct-2026 as the latest dated batch. Direct homepage access timed out (HTTP 400); official PDF endpoint [1010822](https://taxinformation.cbic.gov.in/view-pdf/1010822/ENG/Notifications) returned 502. The existing queue candidate for Notification No. 06/2026-Central Tax already points to official endpoint [1010812](https://taxinformation.cbic.gov.in/view-pdf/1010812/ENG/Notifications) and remains terms-review / primary-media pending. A secondary index labels a 02-Nov row as a corrigendum, but its displayed body identifies Notification No. 06/2026-Central Tax; it was not treated as a separate instrument or authoritative media.
- [GST Council newsletter](https://gstcouncil.gov.in/gst-council-newsletter): latest visible edition is the 85th (April 2026). The latest substantive meeting material previously verified remains the 57th Meeting recommendations dated 08-Oct-2026; recommendations remain nonbinding until implemented by operative instruments.
- [Supreme Court of India](https://www.sci.gov.in/): latest visible judgment uploads remain dated 06-Nov; no new tax-relevant substantive body was identified. Arjun Flour Mills (04-Nov) remains an existing queue candidate with official PDF media unresolved.
- [ITAT notice board](https://itat.gov.in/judicial/notice_board): 10-Nov uploads include pronouncement/cause lists for 11-Nov; direct open returned 502. No individual signed substantive order body was verified.
- [India Code statistics](https://indiacode.gov.in/statistics) reports last updated 18-Aug-2026; no new 11-Nov tax Act or amendment surfaced.
- eGazette has no newly verified 11-Nov tax identity in this pass. Its prior GitHub Actions certificate failure remains documented; TLS verification was not bypassed.
- Legacy host www.incometaxindia.gov.in remains on HTTP 403 cooldown until 2026-11-11T18:43:38Z after 11 failures. CESTAT remains CAPTCHA-gated; MEA treaty access previously returned 403; GSTAT has prior strict-TLS handshake failures. These three were not freshly tested in the runner.

## Live repository and archive snapshot

- Main SHA at start: `36fab5947f19588d210f6530fe2452bd628d7ac6`; main tree SHA: `f93152a90a7b5767c1c9749b8e614da87fe048c6`; recursive tree entries: **4318**; truncated: **false**.
- Queue: **893 unique IDs**, **0 duplicates**; 343 direct PDF URLs; 58 candidate/alternate URL records (53 candidate-only); 497 without either.
- Manifest: **2708 records** (2707 downloaded-status; 1 pending identity); **2697 PDF-path records**; total manifest-declared bytes **1,816,515,074**; PDF-path declared bytes **1,811,249,274**.
- Structured media verification: **33 records / 36,369,157 actual bytes recorded**.
- Tree PDF paths: **2718**; pointer-sized LFS text blobs: **2451** (321,223 pointer-text bytes); manifest-tracked pointers: **2430** (318,499 pointer-text bytes); manifest-declared payload size for those pointers: **1,553,106,091 bytes**; unmanifested pointer paths: **21**. Ordinary Git PDF blobs: **267 / 258,143,183 bytes**. All manifest PDF paths are present in the tree: **0 missing**.
- Pointer text sizes are not payload sizes. Manifest-declared LFS payload bytes are not a fresh full payload/hash audit; no full LFS rehash was performed.

## Protected notification checks

- Notification 121/2026: first-page identity `CBDT Notification No. 121/2026, G.S.R. 830(E)`; %PDF signature `%PDF-`; actual bytes 421278; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; LFS pointer OID/size `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` / 421278. The manifest records a successful first-page PDF identity check; separate constituent-instrument mapping is not configured.
- Notification 3 of 2026: first-page identity `DGIT(Systems) Notification No. 3 of 2026, Form 98`; %PDF signature `%PDF-`; actual bytes 929515; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; LFS pointer OID/size `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` / 929515. The manifest records a successful first-page PDF identity check; separate constituent-instrument mapping is not configured.
- Both records remain downloaded-status and were not requeued. Their pointer text was re-read from the live tree and matches the recorded OID and size.

## Actions execution

- Latest workflow run: [#923](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43013133226), event `workflow_dispatch`, conclusion `failure`, attempt 1.
- Job ID: 130497459439; visible steps: **0**; log retrieval: `NOT_FOUND: Error code: NOT_FOUND; Error: GitHub API error 404: ﻿<?xml version="1.0" encoding="utf-8"?><Error><Code>BlobNotFound</Code><Message>The specified blob does not exist.
RequestId:a6c66468-901e-0009-5ed0-7174ab000000
Time:2026-11-11T11:35:13.5279258Z</Message></Error>`. The job returned zero steps and log retrieval returned 404 `BlobNotFound`; exact pre-step root cause is not exposed.
- No runner was allocated/visible; collector attempts and failures: **0 / 0**; runner source probes: **0**.
- Workflow YAML still declares hourly schedule `- cron: '21 * * * *'  # hourly at minute 21 UTC; preserve schedule independently of pipeline changes`. No newer scheduled run appeared in the live Actions list at 2026-11-11T11:35:10Z; this is not evidence that the schedule was disabled.
- Last manifest collector summary (08:33:34 UTC) separately records 0 attempts, 0 new files, 0 bytes and 0 failures, plus 769 permission skips. It is not an Actions execution result.

## Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. As-enacted Income-tax Act, 2025 Gazette text and commencement/version history.
3. Finance Acts, Bills and memoranda year by year, especially Finance Acts 2009–2014 and the complete 2010 Act.
4. Complete Income-tax Rules 1962 and 2026 with amending notifications and corrigenda.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts and the CBIC notifications, circulars, instructions and orders series.
6. Tax treaty, DTAA, TIEA and protocol texts with Indian-notified counterparts.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgment and order bodies; catalogue/year reconciliation remains incomplete.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Reconcile the 21 unmanifested LFS pointer paths and perform a full payload rehash.

Coverage remains incomplete. No subject/year catalogue sweep is complete. No third-party mirror was used as archive media, no TLS verification was disabled, and no binary media was written in this pass.
