# Live-first sweep and GST Act original-text backfill

**Checked:** 2026-11-04 05:44:37 IST (2026-11-04T00:14:37Z)  
**Discovery window:** 2026-11-03T22:11:24Z–2026-11-04T00:14:37Z  
**Main at start:** `f6b5736c04b2a56561e2509682ba05680c4284c7`  
**Tree at start:** `2d18c21ef2e34e4297b6758ac45f3761dbe0007d` (recursive, untruncated; 4,091 entries)

## 1. New official releases

**No new primary-verified current Indian tax-law instrument or substantive tax judgment was identified.** Four historical original-as-enacted GST Act candidates were added after the live-release sweep. They are metadata-only; no direct PDF URL or media was verified.

- **CBDT:** The official [Income Tax Department Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) page lists Notification 139/2026 on 3 November, instrument dated 30 October, introducing Rule 189A and Form 112A. It is already queued, not archived. The 27 October “Seventh Amendment” proposal links to Notification 137/2026, already archived as Gazette 277288; no separate proposal PDF was exposed.
- **CBIC:** The search-indexed [Tax Information Portal](https://taxinformation.cbic.gov.in/) still shows 28 October as the latest dated batch, including 10/2026 Central/Integrated/UT rate-notification entries and 09/2026 Central Tax (Rate). These candidates are already queued. Direct portal retrieval returned 502 in web research. Actions #671 accessed the CBIC-GST homepage/sitemap and courier advisory/news pages with no new candidates.
- **eGazette:** Actions #671 reached the official listing with strict TLS, parsed five rows, found three relevant rows and found all three already queued. No new candidate or PDF media.
- **GST Council:** The official [press-release index](https://www.gstcouncil.gov.in/press-release) still shows the 57th-meeting recommendations dated 8 October. Related FAQs are already queued as nonbinding explanatory guidance; recommendations are not operative law until implemented.
- **Supreme Court:** The [All Updates page](https://www.sci.gov.in/all-updates/) contains 4 November listing/oral-mentioning notices, not substantive tax judgments. The official discovery script resolved zero direct judgment PDF URLs.
- **ITAT / High Courts:** No new case-specific substantive tax judgment body or official PDF was verified in this window.
- **GSTAT:** Four public listing pages failed strict TLS certificate verification in Actions #671. The separate official NIC e-Filing portal Orders/Judgement route timed out.
- **DGTR:** Three catalogue nodes timed out. Other checked pages yielded no new qualifying tax-law candidate.
- **CESTAT:** Case-law search remains CAPTCHA-gated; no bypass attempted.
- **Treaties:** No new DTAA/TIEA/protocol was verified.

## 2. Actions and manifest metrics

[GitHub Actions #671](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41743501242) was a scheduled event and concluded successfully.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 258 |
| Per-item retry-cooldown skips | 9 |
| Existing priority PDFs verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |
| Portal pages checked | 40 |
| Portal index failures | 7 (4 GSTAT TLS, 3 DGTR timeouts) |

The 34,807,855 bytes are existing payloads reverified, **not** new uploads. The legacy `www.incometaxindia.gov.in` headless API was skipped under its existing 11x-HTTP-403 cooldown until 20:29:16Z on 4 November.

The live manifest was subsequently refreshed at **2026-11-04T00:08:44Z**. Its current `last_run_summary` records 328 queued entries, zero attempts, zero new files, zero downloaded/archived bytes, zero failures, 258 permission skips and the legacy manual source-cooldown host `www.incometaxindia.gov.in`. The manifest file itself remains unchanged in this checkpoint.

## 3. Live archive and queue

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| Manifest PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared total bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Queue candidates after this update | 332 |
| Unique queue IDs | 332 |
| Duplicate IDs | 0 |
| Candidates with PDF URLs | 216 |
| Candidates without PDF URLs | 116 |
| Queue UTF-8 bytes | 1,177,055 |

The recursive tree has 2,713 PDF paths. All 2,693 manifest PDF paths are present. Twenty additional PDF paths are under `samples/` (16 synthetic fixtures and four official instructional sample PDFs); they are not manifest-indexed official archive records. The last full LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed documents.

### Protected notifications

- Notification 121/2026 remains downloaded: 421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer OID/size match and actual payload/first-page identity passed in #671.
- DGIT(Systems) Notification 3 of 2026 remains downloaded: 929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer OID/size match and actual payload/first-page identity passed in #671.
- Neither was requeued.
- Notification 139/2026 remains queued, not archived. Its prior separately verified binary is 320,031 bytes but has no LFS pointer or manifest archive record. Next eligible retry: 2026-11-04T09:23:34Z.

## 4. Historical GST Act inventory expansion

Official India Code catalogue results identify four principal 2017 GST Acts as Acts 12–15 of 2017, all enacted on 12 April 2017. Four distinct original-as-enacted candidates were added, separate from consolidated references:

| Candidate | Act ID / number | Enactment | Commencement metadata |
|---|---|---|---|
| `indiacode-cgst-act-2017-original-as-enacted-gazette-text-pending` | 201712 / 12 | 12-Apr-2017 | 22-Jun-2017 phased sections under G.S.R. 605(E); 01-Jul-2017 remaining listed sections under G.S.R. 658(E) |
| `indiacode-igst-act-2017-original-as-enacted-gazette-text-pending` | 201713 / 13 | 12-Apr-2017 | 22-Jun-2017 sections 1–3, 14, 20, 22 under G.S.R. 603(E); 01-Jul-2017 sections 4–13, 16–19, 21, 23–25 under G.S.R. 662(E) |
| `indiacode-utgst-act-2017-original-as-enacted-gazette-text-pending` | 201714 / 14 | 12-Apr-2017 | Enforcement date not exposed by the retrieved India Code record; left unresolved |
| `indiacode-gst-compensation-act-2017-original-as-enacted-gazette-text-pending` | 201715 / 15 | 12-Apr-2017 | 01-Jul-2017 under G.S.R. 700(E), dated 28-Jun-2017 |

Official catalogue references: [CGST Act](https://www.indiacode.nic.in/indiacode/handle/123456789/15689?view_type=browse), [IGST Act](https://www.indiacode.nic.in/indiacode/handle/123456789/2251), [UTGST Act listing](https://www.indiacode.nic.in/handle/123456789/1362/simple-search?etal=0&filter_field_1=department&filter_field_2=ministry&filter_field_3=department&filter_field_4=actyear&filter_field_5=actyear&filter_type_1=equals&filter_type_2=equals&filter_type_3=equals&filter_type_4=equals&filter_type_5=equals&filter_value_1=+Revenue&filter_value_2=Finance&filter_value_3=Revenue&filter_value_4=%5B2000+TO+2025%5D&filter_value_5=%5B2010+TO+2019%5D&filtername=title&filterquery=Union+Territory+Goods+and+Services+Tax+Act%2C+2017&filtertype=equals&order=asc&query=&rpp=60&sort_by=dc.date.issued_dt), [Compensation Act](https://www.indiacode.nic.in/indiacode/handle/123456789/2253?col=123456789%2F1362&view_type=search).

**No original Gazette PDF URL was resolved for these candidates.** Their `pdf_url` fields are blank, reproduction permission is `terms_review_pending`, and no download or archive claim was made. The existing CGST consolidated reference as on 11 June 2026 is separate and must not be substituted for the as-enacted text.

### Income-tax Act 1961 version distinction

The official India Code catalogue identifies Act ID 196143, Act 43 of 1961, enacted 13 September 1961, general commencement 1 April 1962. Its accessible PDF is a later consolidated text, includes amendment footnotes through at least Act 7 of 2019 (effective 1 April 2020), carries the caveat “Subject to verification and confirmation by the Department,” and has an unknown exact cutoff. It is not the original as-enacted Act; raw binary and reuse terms remain pending.

## 5. Remaining gaps and blockers

1. Original/as-enacted Income-tax Act 1961 Gazette binary and full amendment/commencement chain.
2. Income-tax Rules 1962/2026 and amendment/corrigendum history.
3. Year-wise Finance Acts, Bills and memoranda, especially original 2010–2014 texts.
4. Original/as-enacted CGST, IGST, UTGST and Compensation Act binaries, then post-2017 amendments.
5. DTAA/TIEA/MoU protocols and versions.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC, HC, ITAT, CESTAT and GSTAT judgments/orders.

No subject/year catalogue is complete. India Code reuse terms remain unresolved; GSTAT has strict-TLS failures; DGTR nodes time out; CESTAT remains CAPTCHA-gated; CBIC Tax Information Portal direct retrieval returned 502; and the legacy Income Tax headless API remains under cooldown.

## 6. Scheduler observation

The separate NeuroTrom hourly automation remains enabled without an end date; its current execution was in progress at the observation time. The repository workflow declares `21 * * * *` UTC. Scheduled run #671 was created at 00:00:14Z, which does not match the declared minute-21 cron. The workflow enabled-state API flag remains unverified; the observed schedule event proves a schedule-triggered run did occur, but exact hourly cadence is not established.
