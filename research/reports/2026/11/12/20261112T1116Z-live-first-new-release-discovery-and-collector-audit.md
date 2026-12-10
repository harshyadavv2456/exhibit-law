# 12 November 2026 — live-first new-release discovery and collector audit

Checked at 2026-11-12 11:16 UTC (16:46 IST). Discovery was performed before any backfill or media work.

## Live repository state at run start

Latest visible repository commit on main: 448026c75007970d834c07ceb7873a07f447ee17 (10:21:58 UTC).

Current live blob SHAs fetched from main:
- research/download-queue.json: 3bb49f9f00aca732cea34c4ddcd5239358602b12
- research/download-manifest.json: ce5d15cf936b1d61d5d5789b2280712fa23573a9
- research/source-registry.json: 6f6de09419ed7735ab53edbf018a416b391e7c84
- research/COVERAGE.md: 8859602d0da575eeba6b8e9f6031677edf0313d5
- research/backfill-plan.md: c820d80031ec7f68f405587098deddedd9b28815
- research/LATEST.md: 62feb11fe4f6ca952d7901e70dbe1189fbabb3e8
- .github/workflows/ingest-official-pdfs.yml: 0739c35bcdef02cc511fc8e47218dba91e8b0df8

The connector returned the live queue and manifest blob SHAs but no file body for either large JSON file. Their full contents therefore were not independently re-counted in this run. Counts below are taken from the current 10:19 UTC manifest/queue commit diff and the latest live LATEST.md checkpoint, not represented as a fresh full-file parse.

## New official release discovery

Two new queue records were added in the current main commit 448026c75007970d834c07ceb7873a07f447ee17, with publication date 12 November 2026 and direct PDF URL metadata on the official DGTR domain:

1. Anti-subsidy/countervailing-duty investigation concerning imports of internally grooved copper tubes and pipes from China PR, Thailand and Viet Nam — letter clarifying PUC/PCNs and extending the questionnaire-response filing time; filename suffix “(2).pdf”; queue ID dgtr-letter-regarding-clarification-of-pucpcn-and-extension-of-time-for-qr-filin-1a5db49e.
2. Anti-dumping investigation concerning imports of internally grooved copper tubes and pipes from China PR, Thailand and Vietnam — letter clarifying PUC/PCNs and extending the questionnaire-response filing time; filename suffix “(1).pdf”; queue ID dgtr-letter-regarding-clarification-of-pucpcn-and-extension-of-time-for-qr-filin-efb65c11.

Official source page recorded in the queue: https://dgtr.gov.in/en. Direct official-domain URLs recorded:
- https://dgtr.gov.in/sites/default/files/2026-11/Letter%20regarding%20clarification%20of%20PUCPCN%20and%20extension%20of%20time%20for%20QR%20filing%20%282%29.pdf
- https://dgtr.gov.in/sites/default/files/2026-11/Letter%20regarding%20clarification%20of%20PUCPCN%20and%20extension%20of%20time%20for%20QR%20filing%20%281%29.pdf

Classification: procedural trade-remedy notices, not duty-imposition notifications and not enacted tax legislation. No effective date is stated in the queue metadata. DGTR's website policy requires prior email permission before reproduction; direct linking is permitted. No written reproduction permission is recorded. Both records remain queued and permission-blocked. No PDF binary was fetched, parsed or identity-matched.

Other current DGTR observations:
- AD/OI/063/2026 (Isopropyl Alcohol) is already represented as a 12-Nov metadata-only candidate; the official case page did not expose a direct PDF or first-page identity in the prior check.
- The TDI extension item shown as AD/SSR/011/2026 with a displayed date of 13-Nov-2026 is future-dated relative to this check; it remains pending and is not treated as published.
- The 11-Nov and 10-Nov DGTR entries remain represented in the queue; no duplicate was added.

No new binding CBDT/CBIC instrument, enacted Act/Rules amendment, treaty instrument, or substantive tax judgment/order body was verified after the prior 09:02 UTC checkpoint.

## Official source checks

- Income Tax e-Filing latest-news page: latest dated statutory item visible is Notification 141/2026, instrument dated 4-Nov and portal listing dated 6-Nov, effective 1-Apr-2026. Notification 139/2026 (30-Oct instrument; 3-Nov listing) remains the preceding Rules amendment. No later item was visible.
  Source: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC Tax Information Portal: latest visible notification set remains dated 28-Oct-2026, including 10/2026-Central Tax (Rate), the parallel Integrated Tax and Union Territory Tax (Rate) notifications, and 09/2026-Central Tax (Rate). Browser search surfaced the catalogue; opening the portal timed out. No 12-Nov tax notification was verified.
  Source: https://taxinformation.cbic.gov.in/
- GST Council: Press Release catalogue still lists the 57th Meeting recommendations dated 8-Oct-2026 as its latest press release. These recommendations are nonbinding until implemented through operative instruments. No newer release was found.
  Source: https://www.gstcouncil.gov.in/press-release
- eGazette: surfaced 12-Nov extraordinary Gazette rows concerned Railways and Ministry of Road Transport and Highways, not tax. The Gazette page could not be opened by the browser tool in this pass; no tax Gazette instrument was verified. Prior runner-side strict-TLS failure remains recorded, but no runner probe occurred in this run.
  Source: https://egazette.gov.in/
- Supreme Court of India: official site opened; latest visible judgment entry was dated 6-Nov-2026 and was not identified as tax-related. No newer substantive tax judgment was found in the visible latest list.
  Source: https://www.sci.gov.in/
- ITAT: official notice-board and What's New search results showed 11-Nov pronouncement lists, cause lists and administrative notices. No signed substantive order body was verified. Opening the notice-board page returned 502.
  Sources: https://itat.gov.in/judicial/notice_board and https://itat.gov.in/page/whatsnew
- SETU/DGTR: official portal search result showed last update 12-Nov-2026 10:11 AM IST and the currently surfaced investigation notices. No additional post-10:19 UTC release was independently verified.
  Source: https://setu.dgtr.gov.in/Notifications

## Queue and manifest evidence

Current queue metadata from the 10:19:15 UTC live commit diff:
- 907 records; 907 unique IDs; zero duplicate IDs.
- 357 direct PDF URLs.
- 58 candidate/alternate URL records, of which 53 are candidate-only.
- 497 records without either a direct or candidate PDF URL.
- Serialized queue size: 4,020,794 bytes.

The 10:19:15 UTC manifest last_run_summary records a zero-attempt pass; the summary does not identify its execution environment:
- queued/remaining entries: 907
- attempted entries: 0
- new files: 0
- bytes downloaded: 0
- bytes archived: 0
- permission skips: 783

Latest live manifest checkpoint carried forward:
- 2,708 records: 2,707 downloaded-status and 1 pending identity-verification.
- 2,697 PDF-path records; 2,696 downloaded-status.
- Total declared bytes: 1,816,515,074; PDF-path declared bytes: 1,811,249,274.
- 33 structured media-verification records covering 36,369,157 recorded actual bytes.
- Current tree audit previously recorded 2,718 PDF paths, 2,451 LFS pointer texts (321,223 Git-tree bytes), 2,430 manifest-tracked pointers declaring 1,553,106,091 payload bytes, 267 ordinary-Git PDFs (258,143,183 bytes), and 21 unmanifested LFS pointer paths.
These are manifest/tree declarations and prior verification records, not a fresh full payload rehash. Pointer-text size is not LFS payload size.

## Protected notifications

Notification 121/2026 and DGIT(Systems) Notification No. 3 of 2026 remain protected and were not requeued:
- Notification 121/2026: 421,278 bytes; SHA-256/LFS OID 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f.
- DGIT(Systems) Notification No. 3 of 2026 / Form 98: 929,515 bytes; SHA-256/LFS OID 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15.
The latest live LATEST.md and prior pointer audit record both as downloaded with pointer OID/size matching the manifest. Their payloads were not freshly rematerialized in this run.

## Actions and host blockers

Workflow .github/workflows/ingest-official-pdfs.yml still declares cron 21 * * * * UTC and runs live eGazette discovery, official portal discovery, Supreme Court discovery, Gazette backfill and metadata reconciliation before priority LFS checks and ingestion. Strict TLS remains enabled.

Latest available Actions run: #934, https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43150991795. Job 131114392039 completed with failure and zero visible steps. Fetching its log returned 404 BlobNotFound at 11:16:11 UTC. No collector execution, runner-side host probe, PDF attempt or LFS operation is evidenced. The next hourly schedule remains configured; this run did not disable or pause it.

Browser-side observations are not runner-side reachability tests. In this pass, incometax.gov.in, gstcouncil.gov.in and sci.gov.in were accessible in the browser; taxinformation.cbic.gov.in timed out on open; itat.gov.in notice-board open returned 502; eGazette open was unavailable to the browser tool; SETU search results were available. No runner was allocated, so no host was tested from GitHub Actions in this run.

Previously recorded runner-side blockers remain separate from today's browser observations: eGazette strict TLS certificate verification failure; CBIC Tax Information issuer-chain/502/timeout reports; GSTAT TLS handshake failures; and CESTAT CAPTCHA-gated final-order search. No TLS verification was disabled. DGTR and SETU media remain permission/terms-gated independently of network reachability.

## Historical backfill priorities

No historical media item was processed because no Actions runner/collector execution occurred. Highest-value open catalogue/year gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Reconcile the original Gazette and amended versions of the Income-tax Act, 2025, plus commencement history; prior reports separately record original and Finance Act 2026-amended copies, but the subject/year audit remains open.
3. Finance Acts, Bills and memoranda year-by-year, especially 2009–2014 and the complete Finance Act 2010.
4. Income-tax Rules 1962 and 2026 with every amending notification and corrigendum.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts and the CBIC notification, circular, instruction and order series.
6. Indian-notified DTAAs, TIEAs, MoUs and protocols, preserving signed/entry-into-force/effective dates and rights restrictions.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgment and order bodies, with catalogue/year reconciliation.
8. Annual forms, instructions, schemas and validation rules.
9. Reconcile 21 unmanifested LFS pointer paths and 278 search-index gaps; do not infer payload bytes from pointer-text size.

## Run delta

- Newly discovered official queue records: 2 DGTR procedural notices, already present in current main; not new statutory tax law.
- New binding tax instruments: 0.
- New substantive tax judgment/order bodies: 0.
- New verified PDFs: 0.
- Actual LFS payload bytes added: 0.
- Collector attempts: 0; no media retrieval/validation failures can be attributed to this run because no candidate download was attempted.
- Queue/manifest files were not changed by this research pass. No full manifest or queue recount was possible through the connector.
- Coverage remains incomplete; no subject/year family is declared complete.

## Additional historical source probe — 12 November 2026, 11:22 UTC

- The official India Code Act-number catalogue identifies the Income-tax Act, 1961 as Act 43 of 1961, with enactment date 13-Sep-1961. The official detail-page click timed out; no original Gazette PDF was retrieved. The Income Tax Department's section 1 page that did open is explicitly a version “as amended by the Finance Act, 1979” (page metadata year 1979), so it is not the original as-enacted text. Do not use it to close the original-text gap.
- The Central Secretariat Library states that it digitized the Gazette of India from 1950–2002 and uploaded the material to the Department of Publication for online search. This is a promising official historical-catalogue route, but no exact 1961 Act binary was resolved in this probe.
- The official India Code upload titled Finance Act, 2010 (Act No. 14 of 2010) that surfaced in search is only a Central Sales Tax amendment extract (sections 78–79), not the complete Finance Act. CBDT Circular No. 01/2011, dated 06-Apr-2011, is official explanatory notes to the Finance Act, 2010, not the enacted Act. Existing queue/report evidence already represents the circular as explanatory material; no duplicate or new historical queue record was added.
- No historical PDF binary was downloaded, parsed or archived. The original Act 43/1961 and full Finance Act 2010 remain open gaps.

Official source leads:
- India Code Act 43/1961 catalogue: https://www.indiacode.nic.in/handle/123456789/1362/browse?etal=-1&offset=5&order=ASC&rpp=5&sort_by=1&type=actno&value=43
- Income Tax Department section 1 (1979-amended version): https://www.incometaxindia.gov.in/w/section-1-43
- Central Secretariat Library Gazette archive note: https://csl.nic.in/index.php/page/innerpage/gazette-of-india.php
- India Code Finance Act 2010 partial extract: https://upload.indiacode.nic.in/showfile?actid=AC_DL_64_854_00004_00004_1552646831403&filename=noti_cst_act_2010.pdf&type=notification
- CBDT Circular 01/2011 explanatory PDF: https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=ita_circulars_circular_no_1_2011_dated_6_4_2011.pdf&type=circular
