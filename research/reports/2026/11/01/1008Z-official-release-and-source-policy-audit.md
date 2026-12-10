# Official-release and source-policy audit — 2026-11-01 10:08 UTC

## Result
- New unrepresented official Indian tax-law releases since 08:46:40Z: **0**.
- New queue candidates: **0**; queue remains **282** unique candidates.
- New verified PDFs: **0**; actual new LFS bytes: **0**.
- Pipeline maintenance: add migrated India Code hosts for discovery while retaining terms holds; enforce CESTAT commercial-reproduction restrictions.
- Reject a secondary CESTAT lead not corroborated by the official case-detail page.

## Official-source findings
- [eGazette](https://egazette.gov.in/): Gazette 277559 (31-Oct-2026 Central Excise listing) remains queued. Weekly 277560, 277554 and 277553 remain unclassified pending content inspection. Direct PDF retrieval timed out.
- [Income Tax Department latest news](https://www.incometax.gov.in/iec/foportal/latest-news): latest visible entry 27-Oct; Notification 137/2026 already archived.
- [CBIC-GST](https://cbic-gst.gov.in/): 1-Nov maintenance notice is operational, not legislation.
- [GST Council](https://gstcouncil.gov.in/press-release): 57th-meeting recommendations (8-Oct) remain nonbinding pending implementation.
- [Supreme Court](https://www.sci.gov.in/), [ITAT](https://itat.gov.in/), [CESTAT](https://cestat.gov.in/), [GSTAT](https://gstat.gov.in/): no new substantive tax judgment PDF verified. ITAT 30-Oct material was pronouncement/cause-list material; CESTAT final-order search is CAPTCHA-gated; GSTAT direct retrieval unavailable.
- [MEA treaty index](https://www.mea.gov.in/treaty.htm): no new tax treaty/protocol verified.
- Queue already contains 79 dated 26-Oct onward (34 recent-release priority, 27 direct PDF URLs, 29 terms-review pending); these are existing candidates, not 79 new releases.

## CESTAT lead and rights
A secondary lead associated Sodexo India Services Private Limited, Diary 87549/2018, with Final Order A/86223-86232/2026. The [official CESTAT case-detail page](https://cestat.gov.in/casedetailreport/2748210875492018/mumbai) currently reports SERVICE TAX/0087187/2018 as Pending and does not display that final-order number/date. Its next-hearing date is 18-Aug-2026 (already past), so the page may be stale; it does not corroborate the secondary claim.

The official [Final Order Search](https://cestat.gov.in/final-order-status-all) requires a CAPTCHA. No CAPTCHA was bypassed and no candidate was queued as disposed.

The [CESTAT Copyright Policy](https://cestat.gov.in/copyright) permits personal/official viewing, downloading and printing with attribution but prohibits commercial use without permission. The ingestion guard now blocks CESTAT PDFs unless written permission is documented.

## India Code dual-domain discovery
The new official [indiacode.gov.in](https://indiacode.gov.in/) portal and the legacy [indiacode.nic.in search interface](https://www.indiacode.nic.in/indiacode/home.jsp) coexist in current official search evidence. No explicit decommission/migration notice was verified. The new portal's Statistics/Feedback pages are indexed (last updated 18-Aug-2026) but not extractable; one indexed collection URL returned 404. The legacy search index still exposes the Income-tax and Other Direct Taxes category and the Income-tax Act 1961 record (Act ID 196143; Act 43 of 1961; enacted 13-Sep-1961; enforced 1-Apr-1962), but its live home page timed out in this check. No general reproduction licence was found on either portal.

Changes in this commit:
- Keep apex/www indiacode.gov.in and legacy indiacode.nic.in/upload hosts in the ingestion host registry/canonical hosts.
- Keep legacy indiacode.nic.in, www.indiacode.nic.in and upload.indiacode.nic.in in the historical crawler allowlist.
- Seed both https://indiacode.gov.in/ and https://www.indiacode.nic.in/indiacode/home.jsp; apply cooldown on timeout.
- Keep all India Code media terms_review_pending; standalone Acts also require section 52(1)(q)(ii) review.
- Add CESTAT commercial-use restriction to SOURCE_PERMISSION_POLICIES.
- Add regression tests for India Code discovery/terms holds and CESTAT permission blocking.

Post-change Actions test execution is pending; no test pass is claimed.

## Live archive
Live SHAs at start: main c85746663380e2b404408de25c6c78f76d6dacd3; manifest 0778e4512e3ef93b4a03bf7e7ff39accd14a02bc; queue 6af4d12104879cc8803a25e680de70cf2173868d; source registry f4953b9bd127ff8d2450b97db323701f28c81503.

| Metric | Value |
|---|---:|
| Manifest records | 2701 |
| Downloaded records | 2700 |
| Pending records | 1 |
| PDF records | 2690 |
| Downloaded PDFs | 2689 |
| Declared PDF-path bytes | 1807020809 |
| Downloaded PDF-path bytes | 1806198941 |
| Total declared bytes | 1812286609 |
| Queue candidates | 282 |

Pending manifest item: Gazette 277401 (Titanium Dioxide), 821,868 declared bytes, first-page identity not verified.

Last stored collector summary (09:37:23Z): 0 attempts, 0 failures, 0 new files, 0 bytes downloaded/archived, 214 permission skips, 11 per-item retry-cooldown skips.

Existing LFS pointer OID/size matches: Notification 121/2026 (421,278 bytes), DGIT(Systems) Notification 3/2026 (929,515 bytes), Notification 137/2026 (2,070,763 bytes). Payloads were not re-downloaded. 121/2026 and 3/2026 were not requeued.

Queue count moved from the 08:46 registry snapshot of 283 to 282 because the Top 10 taxpayer FAQ candidate was removed after successful archival in Actions #602; this is an expected queue-to-manifest transition.

## Blockers
- taxinformation.cbic.gov.in: SSL certificate verification failure; cooldown through 2026-11-02 01:17:20 UTC; TLS verification remains enabled.
- www.incometaxindia.gov.in: HTTP 403; cooldown through 2026-11-01 14:49 UTC.
- egazette.gov.in: direct PDF timeout/per-item cooldown.
- cestat.gov.in: CAPTCHA-gated final-order search and commercial-use permission.
- gstat.gov.in: direct retrieval 502/timeout.
- indiacode.gov.in: catalogue/API and reproduction terms unresolved.

## Actions
- Last known scheduled [run #599](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41279949269): success; 30 pages, 0 new candidates, 0 attempts, 0 new PDFs/bytes, 27 existing priority LFS payloads verified (32,385,973 bytes), 0 failures, eligible backlog 0.
- Last known push [run #602](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41290291777): success; one historical Income Tax FAQ verified, 231,539 bytes uploaded, 0 failures.
- No newer Actions run ID exposed. Workflow YAML cron remains 21 * * * * UTC; enabled state not independently verified. Separate hourly automation remains enabled without end date.

## Tree and timestamp integrity
No fresh recursive tree enumeration was available. Last full audit 08:46:40Z: 4,026 entries, 2,709 PDF paths, 0 missing manifest paths, 20 sample/fixture extras. Compare from base 01f9c2c to c857466: 7 commits, 13 changed paths, one PDF pointer added, no deletions; not a fresh full-tree audit.

The source registry contains 20:06:58Z, 23:07:54Z and 23:17:51Z records later than this run's 10:08:41Z runtime. They were preserved and not used as release checkpoints pending timezone/provenance reconciliation.

## Remaining historical gaps
Original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda (especially 1995–2014); post-2017 GST Acts/Rules/CBIC instruments; DTAA/TIEA treaties and protocols; annual forms/instructions/FAQs/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments; 278 archived-but-unindexed documents; full LFS hashing (80 of 2,485 tracked objects; full_hash=false).

No full-coverage claim is made.


### Source wording correction (2026-11-01)

The initial 10:08Z report used the word “migration” too strongly. Subsequent official search evidence shows the new indiacode.gov.in portal and legacy indiacode.nic.in search interface coexisting; no explicit decommission/migration notice was verified. The new portal's Statistics/Feedback pages are indexed (last updated 18-Aug-2026) but not extractable, and one indexed collection URL returned 404. The legacy search index still exposes the Income-tax and Other Direct Taxes category and the Income-tax Act 1961 record (Act ID 196143; Act 43; enacted 13-Sep-1961; enforced 1-Apr-1962), while its live home page timed out. Both portals remain discovery-only pending reproduction-rights verification. The crawler now seeds both official interfaces.
