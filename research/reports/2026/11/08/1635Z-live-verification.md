# Corrected live-first verification — 8 November 2026, 16:35 UTC

## Safety correction

The preceding 16:35 checkpoint described eGazette retrieval using `curl -k`. That disables TLS certificate verification and is prohibited. Disregard that retrieval as evidence of verified source access, runner reachability, or a newly validated PDF. Do not repeat it. The three documents below already existed in the manifest before that checkpoint; this run did not download or upload them.

## Existing records re-read from live main

- **Finance Act, 2025 (Act No. 7 of 2025):** manifest status `downloaded`; 1,280,178 bytes; SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`. The manifest contains a `media_verification` record showing strict-TLS retrieval, `%PDF-` signature, parsed first-page identity, actual byte count, SHA-256 and matching LFS pointer OID/size, verified at 2026-11-01T23:17:11Z. This is prior strict-TLS evidence, independent of the invalid `curl -k` check.
- **Income-tax Act, 2025 (Act No. 30 of 2025):** manifest status `downloaded`; 6,428,678 declared bytes and SHA-256 `7acfb16fd7f3db8b4f85fc532b6d6924478ef86fa2e5b7683d282f8825f8017c`; the LFS pointer OID and size match. The current manifest record does not expose a `media_verification` object or first-page identity field. Treat this as an existing manifest claim with pointer consistency, not a newly verified binary in this run; retain it for workflow-side identity audit.
- **Notification No. 16/2025–Central Tax (commencement):** manifest status `downloaded`; 598,480 declared bytes and SHA-256 `aa224eb0a469861cbf4817b7d70007d1f05439cfd46944864e0e84752265b8a9`; the LFS pointer OID and size match. The current manifest record does not expose a `media_verification` object or first-page identity field. Treat it as an existing manifest claim pending workflow-side identity audit.
- **Notification 121/2026 and DGIT(Systems) Notification 3 of 2026:** both remain downloaded, absent from the queue, and their live LFS pointer OIDs/sizes match the manifest. They were not requeued.
- **Gazette 277574:** the existing record `egazette-live-cg-dl-e-01112026-277574-candidate` is already in the manifest with status `downloaded`, source/final URL `https://egazette.gov.in/WriteReadData/2026/277574.pdf`, 658,880 bytes, SHA-256 `f846b21a4f580779c1de39251349f63bba19564164b803df6762b25d2af07e46`, and a matching LFS pointer. The manifest says `first_page_identity_verified=true`, but its title/document type still describe identity as pending. Do not requeue or change its legal classification from the catalogue title; reconcile the stale identity metadata only after the first-page text is available through the authorized workflow.

## Current run delta

- New official releases confirmed since the 15:40 UTC checkpoint: **0** new binding tax instruments and **0** new substantive tax-judgment bodies.
- New queue IDs / historical candidates added: **0 / 0**. Gazette 277574 was already present in the manifest and was not requeued.
- Newly verified PDF binaries: **0**. Actual new LFS bytes uploaded: **0**.
- Queue: **886** records, **886** unique IDs, **0** duplicates; 336 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 496 with neither.
- Manifest: **2,708** records (2,707 downloaded-status, 1 pending identity); 2,697 PDF records; 1,816,515,074 total declared bytes and 1,811,249,274 PDF-record declared bytes. Its embedded collector summary remains 2026-11-08T05:25:05Z and is stale for this run.
- Actions [run #886](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42495669605), attempt 3, failed before workflow steps: 0 visible steps and log retrieval 404 `BlobNotFound`. The collector did not execute; collector attempts/failures are 0/0. This is an Actions runner/log-artifact allocation failure, not evidence that official sources had no releases.

## Official source observations (web-side only; not runner tests)

- Income Tax e-Filing Latest News responded; latest visible entries remain Notification 141/2026 (published 06-Nov), Notification 139/2026 (published 03-Nov), and the 27-Oct Seventh Amendment Rules proposal.
- CBIC-GST What's New responded; visible HSNS items are already represented. The CBIC Tax Information Portal search surface shows the 28-Oct 10/2026-Central Tax (Rate) and related 09/2026 rate items; direct opens remain intermittent (502/timeout).
- GST Council press-release listing responded; the latest substantive material remains the 57th Meeting recommendations/FAQs dated 08-Oct (recommendations nonbinding until implemented).
- Supreme Court's current homepage/page 2 surfaced 08-Nov uploads and 06-Nov judgments/orders; no new tax-relevant substantive body was identified.
- ITAT's homepage shows 05–06 Nov pronouncement/cause-list material, but no new individual substantive order PDF was resolved.
- CESTAT remains CAPTCHA-gated; no bypass attempted. GSTAT's homepage is visible and its E-Journal reports judgments through 31-Aug; no new substantive decision was identified.
- DGTR/SETU listings responded; four 08-Nov procedural extension letters were already queued and remain subject to reproduction-permission review.
- eGazette's indexed official homepage listing shows Gazette 277574, already represented by the manifest record above; direct page/PDF access timed out in this check. The prior Actions strict-TLS certificate-verification failure remains unresolved.
- No GitHub Actions runner was allocated, so none of these are claimed as fresh runner-side host tests.

## Historical gaps remain open

Original-as-enacted Income-tax Act 1961 and full amendment/commencement history; Income-tax Act 2025 version history; year-wise Finance Acts/Bills/memoranda; Income-tax Rules 1962/2026 and corrigenda; post-2017 GST Acts/Rules/CBIC instruments; treaty/DTAA/TIEA/protocol history; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; NAA/GSTAT page 14 and earlier catalogues; official Arjun Flour Mills order PDF; Titanium Dioxide Gazette 277401 identity; and full payload audit of 267 legacy ordinary-Git PDF blobs. Coverage is not complete.

No TLS bypass, third-party mirror archival, queue mutation, or PDF media write was performed in this corrected check.
