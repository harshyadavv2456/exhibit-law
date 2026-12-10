# Live-first tax-law source and Actions retry check — 10 November 2026, 22:45 IST (17:15 UTC)

## Run-start repository state

- Repository: https://github.com/harshyadavv2456/NeuroTrom-legal
- Main SHA: 4d9d089f87f83d14670a93f35cae0fbf73324d21
- Recursive tree SHA: 54ae9782babe75cc0e31ed7ba1f2bc2959a221bc (4,298 entries; not truncated).
- Live blob SHAs:
  - research/download-queue.json: 5525dfef6d35d16c3ecc590d2597b0c213facc1a
  - research/download-manifest.json: e0b1efde61ff17ab0bbed192640fdd482efeb8cd
  - research/source-registry.json: 66590d8e5df2db4e5b8a0f9705161b6326ccb130
  - research/LATEST.md: 97c9d904a9a7269e8820270488c4eaab95eedc0d
  - research/COVERAGE.md: 1ca2b3086a2fbd45ff0fd613916363102ee993c7
  - research/backfill-plan.md: 5c5f5052c36be3b5dec455d9bd6adb6939f92e95
  - .github/workflows/ingest-official-pdfs.yml: 61c0968cde5001f7bba0e2ddeae02926a46642f3
  - scripts/ingest_official_pdfs.py: bedac706e0372bad5888121b642f1d094cd56bb2

## New-release discovery

Discovery window: 2026-11-10 15:07 UTC through 17:15 UTC.

- Two official DGTR procedural releases dated 10-Nov were reconfirmed: Copolymer Polyol questionnaire-response extension (File 6/66/2026-DGTR; AD/OI/067/2026) and Copper Tubes and Pipes PUC/PCN methodology communication (File 7/27/2026-DGTR; CVD (SSR) 001/2026). Both were already present in the live queue. They remain permission-required under the DGTR website reproduction policy and were not downloaded or archived.
- Income Tax Department Latest News responded. Its latest dated statutory entries remain Notification 141/2026 (06-Nov) and Notification 139/2026 (03-Nov), both already represented. The 27-Oct Seventh Amendment Rules item is a proposal, not enacted law.
- CBIC-GST homepage responded; its visible HSNS Cess Notification 03/2026 and Advisory 09/2026 were already represented. No 9–10 November instrument surfaced.
- CBIC Tax Information Portal search indexing still surfaced Notification 10/2026-Central Tax (Rate), dated 28-Oct. Direct page retrieval timed out; no new 9–10 November instrument was verified.
- GST Council press-release/FAQ pages responded. The latest substantive material remains the 57th Meeting recommendations and related FAQs dated 08-Oct. Recommendations are nonbinding until implemented through competent legal instruments.
- Supreme Court pages responded. Recent 10-Nov uploads include orders dated 05-Nov; the visible case titles did not establish tax relevance. No new substantive tax judgment/order body was confirmed.
- ITAT notice-board results show 09-Nov pronouncement lists and procedural notices. These are discovery indexes, not individual judgment/order bodies; no new substantive order PDF was verified.
- GSTAT's official homepage still points to its E-Journal reporting judgments through 31-Aug-2026. This catalogue/source lead is already registered; no new individual judgment body or binary was found.
- eGazette search indexing showed a generic Ministry of Finance “Publication of Notification” row dated 10-Nov (Gazette ID CG-DL-E-10112026-277819). Direct open was disabled and no official PDF/page-one identity was obtained. The index title alone was not enough to classify or queue it.
- Result: 0 new statutory tax instruments confirmed; 0 new substantive tax decision bodies; 0 new queue IDs.

## Historical backfill

- Rechecked the official India Code record/PDF lead for Income-tax Act 1961, Act 43 of 1961. Official metadata identifies enactment on 13-Sep-1961 and general commencement on 01-Apr-1962. The existing candidate is already queued as a consolidated/annotated text with uncertain cutoff; it is not the original as-enacted Gazette text. Direct page retrieval timed out, and no raw binary, PDF signature, byte count, SHA-256 or LFS object was established.
- Rechecked the Central Secretariat Library Gazette lead. Its official Gazette page says issues from 1950–2002 were digitized and uploaded to the Department of Publication for online search; the About page separately describes digitized Gazette text for 1922–2001. Neither page yielded the specific 13-Sep-1961 Gazette issue or a verified PDF URL. The original Act candidate remains unresolved.
- Finance Acts 2009–2014, complete Income-tax Rules 1962/2026 and amendment histories, original GST Acts and CBIC series, treaty/protocol texts, substantive court/tribunal decisions, and full media/LFS audit remain open.
- No historical queue ID or verified historical PDF URL was added.

## Queue and manifest snapshot

| Measure | Live value |
|---|---:|
| Queue records / unique IDs / duplicates | 890 / 890 / 0 |
| Direct PDF URLs | 340 |
| Candidate PDF URL records / candidate-only | 58 / 53 |
| No direct or candidate PDF URL | 497 |
| Queue UTF-8 bytes | 3,986,019 |
| Manifest records | 2,708 |
| Downloaded / pending identity | 2,707 / 1 |
| Manifest PDF-path records | 2,697 |
| Total manifest-declared bytes | 1,816,515,074 |
| PDF-path manifest-declared bytes | 1,811,249,274 |
| Structured media-verification records / recorded actual bytes | 33 / 36,369,157 |

The current manifest's last collector summary is timestamped 2026-11-10T16:25:21Z: 0 attempts, 890 remaining queue entries, 0 new files, 0 downloaded/archived bytes, 0 downloader failures, 766 permission skips and 15 per-item retry-cooldown skips. The manual cooldown for www.incometaxindia.gov.in remains active until 2026-11-10T18:38:49Z after repeated HTTP 403 responses. Per-item cooldown hosts include egazette.gov.in and www.naa.gov.in. These are manifest summary values, not a collector execution during this research pass.

## PDF and LFS tree crosswalk

- Current tree: 2,718 PDF paths; 2,451 LFS pointer-text blobs (321,223 bytes of pointer text); 267 ordinary-Git PDF blobs (258,143,183 bytes).
- 2,431 pointer-text blobs are under documents/official/; 2,430 are manifest-tracked.
- All 2,697 manifest PDF paths exist in the tree. There are 21 unmanifested PDF paths: one Finance Act 2025 pointer and 20 sample pointers.
- Manifest-declared LFS payload bytes: 1,553,106,091. Pointer-text bytes are not payload bytes. No full LFS payload rehash was performed.

## Protected notifications

Both remain in the live manifest as downloaded with structured media verification status verified, and neither appears in the queue:

- CBDT Notification 121/2026: 421,278 bytes; SHA-256/OID 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f. Current LFS pointer OID and size match the manifest.
- DGIT(Systems) Notification 3 of 2026 / Form 98: 929,515 bytes; SHA-256/OID 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15. Current LFS pointer OID and size match the manifest.

The structured verification timestamps are 2026-11-01T23:17:11Z. The pointer texts were checked in this run, but the underlying payloads were not freshly downloaded or rehashed. Neither notification was requeued.

## Actions and runner status

- Workflow remains configured with hourly cron 21 * * * * UTC.
- Latest scheduled workflow run: #915, https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42825592684.
- All three attempts of run #915 failed before runner allocation: attempt 1 (job 129861935687, 13:33:26–13:33:29Z), attempt 2 (job 129954207029, 16:10:05–16:10:08Z), and attempt 3 (job 129993010807, 17:13:48–17:13:51Z). Each job has a blank runner name and zero steps; log retrieval for all three returns 404 BlobNotFound. The failed-job rerun did not recover. No discovery script, downloader, source probe or LFS validation ran.
- Runner-side host reachability is therefore untested in this pass. Browser-side source observations above must not be represented as Actions-runner connectivity.
- Previously recorded runner blockers remain: egazette.gov.in strict-TLS certificate verification failure; taxinformation.cbic.gov.in issuer-chain/HTTP 502 or timeout; GSTAT strict-TLS handshake failures; CESTAT CAPTCHA-gated final-order search. The legacy www.incometaxindia.gov.in route has a current manual 403 cooldown through 18:38:49Z. No TLS verification was disabled.

## Run delta

- New official in-scope releases confirmed: 0.
- Existing new 10-Nov DGTR releases reconfirmed and already queued: 2.
- New queue IDs: 0.
- New verified PDFs: 0.
- Actual LFS bytes uploaded: 0.
- Collector attempts in this run: 0 (Actions runner never reached steps).
- Downloader failures in this run: 0 (no downloader execution); Actions job attempts failed before steps and are reported separately above.
- Historical candidates/official PDF URLs added: 0.
- Coverage remains incomplete. No repository media or legal classifications were changed in this pass.
