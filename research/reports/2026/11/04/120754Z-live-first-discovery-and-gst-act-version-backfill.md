# Live-first discovery and GST Act version backfill

**Checkpoint:** 4 November 2026, 17:37:54 IST (12:07:54 UTC)  
**Discovery window:** 11:08:52–12:07:54 UTC  
**Repository at start:** 410d2db56a2fa932982fac383197efeab5440044  
**Tree entries:** 4111; truncated: false

## 1. New official releases

No new primary-verified tax-law instrument and no new substantive tax judgment was identified in this interval. The current-release leads were rechecked and were already represented in the queue:

- CBDT Income Tax e-Filing Latest News still shows the 3-Nov-2026 batch; Notification 139/2026 (G.S.R. 961(E), 30-Oct-2026) remains queued, not archived.
- CBIC Tax Information Portal's latest dated batch remains 28-Oct-2026; direct portal retrieval timed out.
- eGazette's 4-Nov weekly issue containers remain scope-review leads only. No tax classification or binary identity was established.
- GSTAT's BharatKosh circular listing remains dated 4-Nov on the detail/index while the homepage tile shows 3-Nov. The circular number, actual issue/effective date and attachment remain unresolved.
- DGTR's 4-Nov Soda Ash final-finding lead is already queued. It is a trade-remedy finding, not by itself a Central Government customs duty notification. The 4-Nov oral-hearing schedule is procedural.
- Supreme Court and ITAT 4-Nov updates checked were procedural cause/pronouncement lists; no individual substantive tax judgment body was verified.
- The GST Council FAQ relating to the 57th meeting was already queued. Its 8-Oct-2026 date is the meeting date, not a verified publication date.

## 2. Historical GST Act backfill added

Three separate official India Code consolidated-version candidates were added:

| Candidate | Version date | First-page identity in official PDF text view | Status |
|---|---|---|---|
| [IGST Act 2017](https://www.indiacode.nic.in/bitstream/123456789/2251/1/A201713.pdf), Act 13 of 2017 | 23-May-2025 | Act title, Act No. 13, explicit as-on date; amending list through Finance (No. 2) Act 2024 | Metadata-only; rights hold |
| [UTGST Act 2017](https://www.indiacode.nic.in/bitstream/123456789/2252/1/A2017-14.pdf), Act 14 of 2017 | 27-Jun-2025 | Act title, Act No. 14, explicit as-on date; amending list through Finance (No. 2) Act 2024 | Metadata-only; rights hold |
| [GST Compensation to States Act 2017](https://www.indiacode.nic.in/bitstream/123456789/2253/1/A2017-15.pdf), Act 15 of 2017 | 27-Jun-2025 | Act title, Act No. 15, explicit as-on date; amending list through Finance (No. 2) Act 2024 | Metadata-only; rights hold |

These are dated consolidated references, not original as-enacted texts. Their first-page text was inspected through the official PDF text view, but no raw PDF binary was downloaded. Therefore no %PDF- signature, actual byte count, SHA-256 or LFS pointer is claimed for these candidates.

### Original GST Act source crosswalk

CBIC official HTML text pages were checked for the original CGST, IGST, UTGST and Compensation Acts. The Compensation Act page identifies Act No. 15 of 2017, dated 12-Apr-2017, and exposes the Act text. The separate commencement notification is [Notification No. 1/2017-GST Compensation](https://cbic-gst.gov.in/hindi/pdf/compensation/notfctn-1-compensation-english.pdf), G.S.R. 700(E), dated 28-Jun-2017, appointing 1-Jul-2017 for all provisions. That notification is not the Act PDF; the original Act binary remains unresolved.

The existing manifest records for as-enacted CGST, IGST and UTGST have LFS pointer OID/size matches:

| Existing manifest record | Payload size | Pointer/manifest SHA match |
|---|---:|---|
| CGST Act 2017 | 1,435,047 bytes | Yes |
| IGST Act 2017 | 1,146,116 bytes | Yes |
| UTGST Act 2017 | 1,070,932 bytes | Yes |

This was a pointer metadata crosswalk only. The raw LFS payloads and archived first pages were not re-read in this checkpoint; the three original queue candidates remain open for binary identity reconciliation. No duplicate media was created.

## 3. GST Council FAQ identity correction

The official 47-page PDF at the queued _0.pdf URL opens successfully in the web PDF text view. Its first-page title is **“Frequently Asked Questions (FAQs) on GST Law and procedures”** and its first heading is **“FAQ on GST registration application”**. Page 7 explicitly refers to recommendations made in the 57th GST Council meeting. The official index label is therefore not the PDF's first-page title.

The queue's identity terms were corrected to the actual first-page text. The publication date remains unknown; 8-Oct-2026 is only the meeting date. The [GST Council Copyright Policy](https://www.gstcouncil.gov.in/copyright-policy) says material may be reproduced after proper permission by email, and third-party material requires rights-holder permission. No download or reproduction was attempted.

## 4. Live archive and queue

| Metric | Live value |
|---|---:|
| Manifest records | 2704 |
| Downloaded records | 2703 |
| Pending records | 1 |
| Manifest-declared bytes | 1,814,974,366 |
| Queue candidates after update | 370 |
| Unique queue IDs | 370 |
| Queue IDs with PDF URLs | 249 |
| Queue IDs without PDF URLs | 121 |
| Queue UTF-8 bytes | 1,332,480 |

The manifest was not changed. No new PDF was verified and no actual LFS bytes were added.

## 5. Actions and runner observations

- [Scheduled #675](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41786660926): success; 0 download attempts, 0 failures, 0 new PDFs, 0 LFS bytes; 30 existing priority PDFs reverified (34,807,855 existing payload bytes).
- [Manual #677](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41815099257): success after conflict recovery; first pass had 1 failed attempt, second pass had 0 attempts. Failed candidate and exact exception were not retained.
- [Manual #678](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41815163313): failure at repository push; 0 download attempts and 0 retrieval failures. Push failed after one fatal commit_refs error and two HTTP 500 responses. No later scheduled run was visible at this checkpoint.

The live manifest's latest run summary is timestamped 11:25:26 UTC and reports 0 attempts, 0 new files, 0 bytes and 0 failures, with 297 permission skips and 9 item-retry cooldown skips. Its timestamp is not attributed to a later Actions run without a matching run record.

The eight eGazette item retries are not eligible until 5-Nov-2026 06:19:04–06:19:23 UTC. Notification 139/2026 is not eligible until 5-Nov-2026 10:33:31 UTC. The manual www.incometaxindia.gov.in source cooldown remains until 4-Nov-2026 20:29:16 UTC. No cooldown was bypassed.

## 6. Protected records

- Notification 121/2026: manifest 421,278 bytes; 131-byte LFS pointer OID and size match the manifest SHA/size.
- DGIT(Systems) Notification 3/2026: manifest 929,515 bytes; 131-byte LFS pointer OID and size match the manifest SHA/size.

Neither was requeued or modified. Pointer metadata was checked; raw payload bytes were not re-downloaded in this run.

## 7. Source availability and blockers

**Accessible in web research:** Income Tax e-Filing Latest News; CBIC GST Act HTML text pages; India Code PDF text views; GST Council FAQ PDF text view and copyright policy; DGTR listing page; Supreme Court and ITAT procedural pages.

**Web retrieval limitations:** direct CBIC IGST/UTGST PDF fetches timed out; eGazette RecentUploads and GSTAT detail/attachment retrieval remain unreliable; CBIC Tax Information Portal direct retrieval timed out; CESTAT case-law search is CAPTCHA-gated.

**Runner observations from prior Actions:** four GSTAT TLS failures, three DGTR catalogue timeouts, CBIC Tax Information Portal strict-TLS/timeout failure, and eGazette listing discovery success in #676. These are not fresh runner tests in this checkpoint.

## 8. Coverage gaps remain

Highest-value open gaps: original Income-tax Act 1961 and amendment history; Income-tax Act 2025/Rules version history; Finance Acts/Bills/memoranda by year; original Compensation Act binary; CGST/IGST/UTGST amendment-by-amendment chains and later consolidated versions; treaties/protocols; annual forms/schema/validation rules; and substantive SC/HC/ITAT/CESTAT/GSTAT judgments. The full LFS payload audit remains incomplete (last full audit: 2,490 tracked objects, 80 payload hashes checked, 278 archived-but-unindexed records).

**No completeness claim.** The separate hourly automation remains enabled. The repository workflow YAML still declares 21 * * * * UTC, but its enabled-state API flag was not directly readable and no scheduled run later than #675 was observed at this checkpoint.
