# Live-first tax-law collector checkpoint — 14 November 2026, 19:03:57 UTC

## New official-release discovery (primary workstream)

**Window checked:** 2026-11-14 18:16:28–19:03:57 UTC.

- **New in-scope official releases verified:** 0.
- **New queue IDs:** 0.
- **New verified PDFs:** 0.
- **Actual LFS payload bytes added:** 0.
- No signed substantive tax-decision body or new dated official guidance version was verified in the checked official surfaces.
- The official eGazette index continues to surface the 13-Nov Ministry of Finance entries with Gazette IDs `CG-DL-E-13112026-277892`, `277893` and `277899`. All three are already present in the queue as metadata-only candidates; none was requeued. The index is not a substitute for a binary PDF or first-page validation.
- A secondary Gazette index labels these candidates as tariff-value, ATA-Carnet amendment and anti-dumping items. Those labels are retained only as research leads; they were not used to promote legal classification or archive status.
- The CBIC Tax Information Portal's latest visible update remains 10/2026-Central Tax (Rate), dated 28-Oct-2026. The GST Council press-release index still surfaces the 57th-meeting recommendations dated 08-Oct-2026 (nonbinding until implemented by operative instruments). CESTAT's notice/order surface shows Order No. 155 dated 09-Nov-2026, but no new substantive tax decision body. The current Supreme Court latest-orders surface did not show a new tax decision body.
- No official PDF binary was retrieved from eGazette during this pass. No guessed Gazette-ID-to-PDF URL was used, and TLS verification was not disabled.

## Historical backfill (secondary workstream)

A new **official government-hosted alternate source lead** was found for the missing enacted Finance Act, 2010 (Act No. 14 of 2010):

- Candidate PDF URL: https://comtax.assam.gov.in/sites/default/files/swf_utility_folder/departments/cot_finance_uneecopscloud_com_oid_18/menu/document/NO.18_14_OF_2010.pdf
- Host: Commissionerate of Taxes, Government of Assam (`comtax.assam.gov.in`).
- The web PDF reader parsed the first page. It identifies the Gazette of India Extraordinary, Part II, Section 1, No. 18, New Delhi, 10-May-2010; Finance Act, 2010, Act No. 14 of 2010; presidential assent on 08-May-2010.
- The parsed text states that, save as otherwise provided, sections 2–56 are deemed to have come into force on 01-Apr-2010. Commencement remains provision-specific; no single effective date is assigned to the whole Act.
- The runtime binary download failed. Therefore the raw `%PDF-` signature, final binary byte count and SHA-256 were **not** verified, and no LFS payload was uploaded.
- The Commissionerate's site exposes a Copyright Policy link, but the policy page timed out in this pass. No reproduction permission is inferred; media remains on hold pending terms review or permission.
- The existing queue record `central-finance-act-2010-act-14-2010-original-text-pending` was not changed. An attempted queue metadata update failed with an HTTP/2 body-transport error; a fresh read of `main` confirmed the queue blob remained unchanged. No alternate write route was used. The alternate URL is recorded here as a source lead, not as a queue mutation or archive claim.
- No historical candidate was added and no historical PDF was verified in this pass.

## Live repository state at run start

- **main:** `0a313945ed73509d5796c314df02285f68a4454d`
- **recursive tree:** `cb103d74dc571e23384dbdffa352513a2507c35b` (4,382 entries)
- **queue blob:** `1b7465447b29abff14cd22427daaf59e86f59b23`
- **manifest blob:** `94de1358424d6bb466732bb93b655a6b298960fc`
- **source registry blob:** `fafd74604290d7b3dc6d8a26079e756e183a94e7`
- **COVERAGE blob:** `5b880a514f6b324965d05b746842b6bfd5b520ba`
- **backfill plan blob:** `09a4010fd593638281477a83a35b9cdda46c44a3`
- **LATEST blob:** `f75ce389bf0b82280bd434eec92d81497490f248`
- **workflow blob:** `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
- **ingestion script blob:** `0bea4f6a245ffe4257df69cff4cd38361c2d3a5d`

### Queue and manifest

| Measure | Live value |
|---|---:|
| Queue records / unique IDs | 934 / 934 |
| Queue records with direct PDF URL | 360 |
| Candidate PDF URLs (74 candidate-only) | 79 |
| Queue records with no direct or candidate PDF URL | 500 |
| Manifest records / unique IDs | 2,714 / 2,712 |
| Manifest records marked downloaded | 2,713 |
| Manifest records pending identity verification | 1 |
| Manifest PDF paths | 2,703 |
| Manifest declared bytes (all records) | 1,819,848,171 |

The queue's last recorded portal discovery (18:22:11 UTC) checked 50 pages, queued 0 new candidates, enriched 1 existing metadata candidate, recorded four GSTAT TLS-handshake failures, and skipped the Income Tax India headless API under an active HTTP 403 cooldown. The last manifest run summary (18:22:40 UTC) records 0 attempted entries, 0 new files, 0 bytes downloaded, 0 bytes archived, 0 failures, 816 permission skips and 9 item retry-cooldown skips. These zeroes are not ingestion success.

### PDF and LFS inventory

- Current tree: 2,724 PDF paths; 2,457 LFS-pointer-sized PDF entries (322,010 Git pointer bytes); 267 ordinary-Git PDF files (258,143,183 Git bytes).
- The 18:16 crosswalk matched 2,436 pointers to manifest records, declaring 1,556,439,188 LFS payload bytes; 21 pointer paths remained unmatched (one duplicate Finance Act 2025 alias and 20 sample fixtures).
- No full LFS payload rehash was performed in this pass. Pointer sizes are not a substitute for downloading and hashing every LFS payload.

### Protected notification checks

- Notification 121/2026: manifest SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, 421,278 bytes; live LFS pointer OID and size match.
- DGIT(Systems) Notification 3 of 2026: manifest SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, 929,515 bytes; live LFS pointer OID and size match.
- Both remain marked downloaded and neither was requeued. This is a pointer/manifest consistency check, not a fresh LFS payload rehash.

## Source-host observations and blockers

- `egazette.gov.in`: official index visible in web search; direct PDF retrieval unavailable. Prior runner failure is `SSL: CERTIFICATE_VERIFY_FAILED`; candidates remain pending/cooldown. No TLS bypass.
- `www.incometaxindia.gov.in`: headless API remains under HTTP 403 cooldown until 2026-11-15 04:20:21 UTC; no retry during cooldown.
- `www.incometax.gov.in`: official e-Filing pages were visible, but no new release was verified in this window.
- `cbic-gst.gov.in`: official site visible; no new in-scope release verified.
- `taxinformation.cbic.gov.in`: latest visible update 28-Oct-2026; direct retrieval timed out in the prior web check; reproduction terms remain unresolved.
- `gstcouncil.gov.in`: press-release surface visible; no new substantive release. Its reproduction policy requires prior permission.
- `sci.gov.in`: latest visible order surface did not show a new tax decision body.
- `cestat.gov.in`: official notice/order surface visible; no new substantive tax decision body. Commercial reproduction remains permission-gated.
- `gstat.gov.in`: four official endpoints previously failed with TLS handshake errors; no bypass or repeated retry.
- `dgtr.gov.in`: no new in-scope tax instrument verified; the site policy requires prior reproduction permission.
- `www.mea.gov.in`: treaty-source access/reproduction remains permission-gated; no new treaty or protocol verified.
- No Actions runner source probe occurred because the latest workflow runs failed before visible steps.

## GitHub Actions status

- [Run #945](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43627417737) was a manual `workflow_dispatch` at 18:35:09 UTC and failed at 18:35:13 UTC. The job exposed zero steps; log retrieval returned `404 BlobNotFound`. The collector did not execute.
- [Scheduled run #944, attempt 3](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43603825248) failed before visible steps, with no runner-side source probes; log retrieval returned `404 BlobNotFound`.
- The workflow YAML declares hourly cron `21 * * * *` UTC. The workflow's enabled state was not independently verified through the available read endpoint.
- **Collector attempts this pass:** 0. **Collector failures this pass:** 0. **New verified PDFs:** 0. **Actual new LFS payload bytes:** 0.

## Highest-value remaining gaps

1. Original as-enacted Income-tax Act, 1961 and complete amendment/commencement chain.
2. Year-wise enacted Finance Acts, Bills and memoranda, especially 2009–2014; Finance Act, 2010 remains unarchived pending binary/rights validation.
3. Income-tax Rules, 1962 and 2026, amendments, corrigenda, forms and validation versions.
4. CGST/IGST/UTGST/Compensation Acts and Rules, and the full CBIC notifications/circulars/orders series.
5. DTAA/TIEA/MoU/protocol texts with signature, notification, commencement and effective dates.
6. Signed substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; do not count cause lists or pronouncement lists as judgments.
7. Reconcile 21 unmatched LFS pointer paths and perform a full payload rehash.

**Coverage remains incomplete.** New-release monitoring remains the first priority; historical backfill continues in parallel.