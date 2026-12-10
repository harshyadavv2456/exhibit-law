# NeuroTrom — live-first official tax-law release sweep

**Checked:** 24 November 2026, approximately 19:10 IST / 2026-11-24T13:40Z  
**Discovery window:** 2026-11-24T12:08:05Z–2026-11-24T13:40Z  
**Priority:** newly published official material first; historical backfill second.

## Executive delta

- **Newly verified in-scope tax-law instruments: 0. New verified PDF binaries: 0. Actual LFS payload bytes added: 0. Confirmed queue IDs added: 0. Manifest records added: 0.**
- The official eGazette recent-upload listings show 24-Nov-2026 records including Gazette IDs 278149, 278150, 278152, 278154, 278155 and 278156. The new visible Ministry of Finance item 278149 is titled as an alkaloid-import permission under the NDPS Rules; it is not a tax-law instrument. The government-securities auction (278154) and the other surfaced non-tax entries are also outside this collector's tax-law scope.
- Gazette IDs 278150 and 278152 were already present exactly once in the repository discovery index as unclassified metadata-only candidates. No official direct PDF URL or binary was resolved in this pass. Secondary search leads suggest CBDT Notification 151/2026 / S.O. 6350(E) for 278150, and CBIC Notification 96/2026-Customs (N.T.) / S.O. 6366(E) for 278152; these leads were **not** used to change legal classification, insert queue entries, or archive media.
- A separate secondary-only result describes Gazette ID 278148 as a possible Income-tax Act, 2025 Schedule III / section 11 notification concerning the Regional Air Connectivity Fund Trust. No matching official eGazette listing or official PDF was verified in this pass. It remains an unverified lead, not a candidate promoted into the official index or queue.
- The official Income Tax e-Filing Latest News page still surfaces 06-Nov-2026 (Notification 141/2026) and 03-Nov-2026 (Notification 139/2026) as its latest dated statutory cards. No newer dated CBDT card was found.
- The exact CBIC Tax Information Portal PDF URL located for the 96/2026 lead was inaccessible through the current web reader. The eGazette direct PDF URLs for 278150 and 278152 were also inaccessible. No alternate official binary endpoint was verified.
- No new substantive signed tax decision body was found: the surfaced ITAT 24-Nov Mumbai item is a cause list marked HOLIDAY; the CESTAT 23-Nov item is an administrative tour order. No 24-Nov Supreme Court tax decision body was verified. The latest visible GST Council substantive release remains the 57th Meeting recommendations dated 08-Oct-2026, nonbinding until implemented by operative instruments.

## Historical workstream

- Official Income Tax Department documents from 2013–2016 continue to cite the principal Income-tax Rules, 1962 as S.O. 969(E), dated 26-Mar-1962. This reinforces the original-promulgation target but does not supply the original Gazette text or its binary.
- No subject/year catalogue family was reconciled and no historical PDF was archived in this pass.
- Highest-value gaps remain: original as-enacted Income-tax Act, 1961 and amendment/commencement chain; original Rules, 1962 (S.O. 969(E)) and complete amendment/corrigendum chain; annual Finance Acts/Bills/memoranda, especially 2009–2014 and Finance Act 2010; Income-tax Act, 2025 / Rules, 2026 transition history; post-2017 GST/CBIC and state GST instruments; treaties/protocols; signed substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas/validation rules; unmatched LFS pointers, duplicate manifest IDs and unindexed PDFs.

## Live repository state

- Latest main commit observed: 31edf780c9b9ccefadffce61fdc5dac2fbc7b9a9.
- Queue blob SHA: b9a1c4519618373d9d3a99e660603f16ebf1cdde (last recorded size 3,988,111 bytes). UTF-8 and line-range reads returned empty content; the exact current count could not be freshly parsed. Last parsed snapshot: 1,038 unique IDs.
- Manifest blob SHA: 5a430f0357cffd7fc773a3e4df1f08ffd103b866 (last recorded size 5,310,878 bytes). UTF-8, base64 and line-range reads returned empty content. Last parsed snapshot: 2,716 records / 2,714 unique IDs / 2 duplicates / 2,715 downloaded-status / 1 pending / 1,820,669,294 declared bytes. These remain last-parsed manifest claims, not fresh LFS payload verification.
- Source-registry blob SHA: 7b164880eb5a55d87ef77d8dd49fad4a789867f4; discovery-index blob SHA: c32db54cc05653eff1033c1e7940e34fe495efe1; workflow blob SHA: 0739c35bcdef02cc511fc8e47218dba91e8b0df8.
- Notification 121/2026 pointer re-fetched: pointer blob cd61e18ad863141661ab7238091f61e42a061fd5, LFS OID/SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f, pointer size 421,278 bytes.
- DGIT(Systems) Notification 3 of 2026 pointer re-fetched: pointer blob 3bc7db17bcd420a878545d2899ceeaee2df54d09, LFS OID/SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15, pointer size 929,515 bytes.
- Neither protected item was requeued. Pointer text/OID/size continuity was checked; underlying LFS payloads were not re-downloaded, and the manifest could not be freshly parsed to reconfirm status.

## Workflow and source reachability

- The authoritative workflow still declares hourly cron 21 * * * * UTC, strict TLS and discovery-before-ingestion ordering. No schedule or TLS setting was changed.
- The last retrievable Actions run remains [#1009](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45239944821), attempt 3. Job 138113467731 completed with failure and steps=null; authorized log retrieval returned 404 BlobNotFound. The connected GitHub tools do not expose a repository-wide Actions run-list endpoint, so a newer run could not be confirmed or ruled out. Collector attempts and document-level failures are therefore not measurable.
- Web-reader responses: official eGazette listing search results, Income Tax Department home/latest-news content, an official ITAT uploaded cause-list PDF, and an official CESTAT administrative-order page.
- Web-reader failures: eGazette direct PDFs for 278150/278152 returned inaccessible/DisabledError; the CBIC Tax Information Portal PDF URL was inaccessible. These are web-reader results, **not** runner-side tests.
- No GitHub Actions runner-side host probe occurred. The known eGazette certificate-verification issue remains unresolved; TLS was not weakened.

## Source links

- Official eGazette: https://egazette.gov.in/
- Official Income Tax e-Filing Latest News: https://www.incometax.gov.in/iec/foportal/latest-news
- Official CBIC Tax Information Portal PDF lead (inaccessible in this check): https://taxinformation.cbic.gov.in/view-pdf/1010837/ENG/Notifications
- Official ITAT 24-Nov Mumbai cause list (HOLIDAY): https://itat.gov.in/public/files/upload/1795183268-CGb4W6nw-CMS.pdf
- Official CESTAT administrative tour order: https://cestat.gov.in/openfile/2/10315
- Official Income Tax Department reference to S.O. 969(E): https://incometaxindia.gov.in/Communications/Notification/Notification882016.pdf
- Secondary search leads only (not archive sources): https://www.gazettetracker.com/g/CG-DL-E-24112026-278148 ; https://www.gazettetracker.com/g/CG-DL-E-24112026-278150 ; https://www.gazettetracker.com/g/CG-DL-E-24112026-278152

Coverage remains incomplete. New-release discovery remains first priority on every run; historical backfill remains active and secondary.

## Existing GST Council FAQ pointer reconciliation

The official GST Council 47-page FAQ PDF on the 57th Meeting was re-checked as an existing historical guidance record, not a new release in this window. Its official PDF text view identifies the first-page title as “Frequently Asked Questions (FAQs) on GST Law and procedures”; the FAQ is explanatory/nonbinding guidance, not enacted law. The live repository pointer at `documents/official/gst/2026/gstcouncil-57th-meeting-faqs-2026-10-08-86b1f2f49276.pdf` was re-fetched: pointer blob SHA `86be61603a58d9ee68370de8dcc143c39c648c76`, LFS OID/SHA-256 `86b1f2f492760d9f1cd21cf046e5d010af498a8f22abbb2f47abbf9787f4ea4e`, pointer size 563,840 bytes. It was not requeued. The underlying LFS payload was not re-downloaded, so this is pointer continuity, not a fresh binary rehash. The publication timestamp remains unresolved; the 08-Oct-2026 meeting date is not treated as the FAQ publication date.
