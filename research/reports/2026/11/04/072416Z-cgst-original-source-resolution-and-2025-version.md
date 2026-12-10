# Historical CGST Act source resolution and version inventory

Checked: 4 November 2026, 07:24:16 UTC (12:54:16 IST).

## Current-release sweep

No new primary-verified tax-law publication or substantive tax judgment was identified after the 12:33 IST checkpoint. The latest substantive CBDT item remains Notification 139/2026, already queued. CBIC's latest dated index remains 28 October. GST Council's 57th-meeting recommendations remain the latest visible recommendations; they are nonbinding until implemented. Supreme Court and ITAT pages inspected show procedural/cause/pronouncement lists rather than new substantive decision bodies. The 4 November DHC CUSAA pronouncement list is still a schedule at this timestamp.

## Historical source resolution

### Original CGST Act, 2017 — alternate official PDF link found

The existing queue candidate `indiacode-cgst-act-2017-original-as-enacted-gazette-text-pending` previously had an India Code catalogue record but no direct PDF URL. I resolved an alternate official PDF text-view URL on the Directorate of Commercial Taxes, Government of West Bengal:

- Official PDF: https://comtax.wb.gov.in/GST/GST_Acts_Rules/cgst_act_2017.pdf
- First page identifies the Gazette of India, Extraordinary, Part II, Section 1, No. 12, and the Central Goods and Services Tax Act, 2017, Act No. 12 of 2017, dated 12 April 2017.
- This is a West Bengal government-hosted reproduction of the original Gazette text, not a successful retrieval from the central eGazette host.
- The official disclaimer states that website material is owned by the Government of West Bengal and protected by copyright; it expressly permits direct hyperlinks but does not grant a reproduction licence. Therefore the queue record now has a direct official link and first-page text identity evidence, but `permission_granted=false`, `direct_pdf_binary_verified=false` and `media_archived=false`. No raw PDF binary was downloaded.
- Permission evidence: https://comtax.wb.gov.in/disclaimer.htm.

The Act's section 1(3) provides staged commencement. The official consolidated reference text records G.S.R. 605(E), 19 June 2017, for selected provisions effective 22 June 2017, and G.S.R. 658(E), 28 June 2017, for the remaining provisions effective 1 July 2017. The queue records these as staged commencement notes rather than a single effective date.

### Distinct 2025 consolidated version added

Added one historical version candidate: `indiacode-cgst-act-2017-consolidated-as-on-2025-05-26`.

- Official India Code PDF text view: https://www.indiacode.nic.in/bitstream/123456789/15689/5/a2017-12.pdf
- First page identifies Act No. 12 of 2017 and says the text is consolidated as on 26 May 2025.
- The first-page amendment list runs through Finance Act, 2025 (Act 7 of 2025).
- This is not the original as-enacted text and is not the later 11 June 2026 consolidation already queued. It is a distinct historical snapshot.
- No publication date or single effective date is inferred from the as-on date. Staged commencement is retained separately.
- The legacy India Code site displays a migration notice to indiacode.gov.in; a host-specific reuse licence was not located. The candidate remains metadata-only with `permission_granted=false`, no raw binary download and no archive claim.

## Actions evidence

The latest observed scheduled workflow run remains #675: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41786660926.

I retrieved the decoded job log. Its actual summary states: **0 attempts, 0 failures, 0 new PDFs, 0 bytes downloaded/archived, 262 permission skips, 8 source-cooldown skips, 1 per-item retry skip, 332 remaining queued**. Thirty existing priority payloads totalling 34,807,855 bytes were reverified; this is not a new upload. The log explicitly shows the five original-as-enacted GST/Income-tax Act candidates skipped because source reproduction permission is pending. It also shows 40 official portal pages checked and six index failures: four GSTAT TLS failures, one DGTR homepage timeout and one Tax Information Portal TLS failure.

No new PDF was verified or added to LFS. The scheduled run's success means the checks and skips completed, not that ingestion progressed.

## Live queue and archive snapshot before this metadata update

- Manifest: 2,704 records; 2,703 downloaded; 1 pending; 1,814,974,366 declared bytes.
- Queue before update: 332 unique IDs, zero duplicates; 218 with PDF URLs, 114 without.
- Historical LFS audit: 2,490 tracked objects; 80 payload hashes checked; 278 archived-but-unindexed; full audit incomplete.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded with matching manifest/LFS pointer metadata; #675 reverified their payloads.

## Resulting queue change

- Existing original CGST as-enacted candidate enriched with an official West Bengal-hosted Gazette PDF link; reproduction rights remain pending.
- One distinct India Code CGST consolidated snapshot as on 26 May 2025 added.
- No new current-release candidates, no media, no LFS objects and no manifest changes.
- Candidate count increases by one; the exact UTF-8 serialized queue byte count is recorded in the source registry after commit.

Historical coverage remains incomplete. The original IGST, UTGST, GST Compensation and Income-tax Act 1961 as-enacted binaries still lack resolved authorized media sources. No subject/year catalogue is declared complete.
