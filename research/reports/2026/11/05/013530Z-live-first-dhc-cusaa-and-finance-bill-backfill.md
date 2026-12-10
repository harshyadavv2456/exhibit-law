# Live-first discovery, DHC case-law rights hold and historical Finance Bill backfill

**Run timestamp:** 2026-11-04T20:05:30Z (5 November 2026, 01:35:30 IST)  
**Run type:** scheduled automation research checkpoint  
**Repository:** `harshyadavv2456/NeuroTrom-legal`

## 1. Live repository snapshot

Fetched the live `main` branch and a complete, untruncated recursive tree before any write.

- Main SHA at start: `f17a7e5363c4e2d43317251aa121df4e61e6cd0d`
- Tree SHA at start: `a283b0b64cb3aaa8c41fcfeabf8b0491b9082f75`
- Tree entries: 4,120
- Queue blob at start: `f3df46f396e4fdb7c66a2bb703f63c4f689a091b`
- Manifest blob at start: `ab8c609b5516a6d844ce8cea2196b07f755fa0ed`
- Source registry blob at start: `debe057fb5b385bd0bf6d0adaebc1de472511138`
- Coverage blob at start: `7908c239cb0d3e77bd7f984a9b0708ab96aedd6c`
- Backfill plan blob at start: `38350f2916f824a6e49ad0fb5c08d4bd05cd4e14`
- Latest report blob at start: `978ea4bef01f29fa405416ef79c2bdf9c4c6ad42`
- Workflow blob at start: `a22d9ce90950876d916e6e5de9695d65ccb3a2fa`

The live manifest was last updated at **2026-11-04T15:20:55Z**. It was not rewritten because no new PDF media was archived.

## 2. New-release discovery

### Official instruments

No new CBDT/CBIC/GST Council/Gazette tax instrument was primary-verified in this interval. No new substantive Supreme Court, ITAT, CESTAT or GSTAT tax judgment was verified.

Latest official surfaces checked:

- [Income Tax Department Latest News](https://www.incometax.gov.in/iec/foportal/latest-news): latest visible update dated 3 November, identifying Notification 139/2026 dated 30 October.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/): latest visible dated batch remains 28 October.
- [GST Council press releases](https://www.gstcouncil.gov.in/press-release): latest visible release remains the 57th-meeting recommendations dated 8 October; recommendations are not operative law until implemented.
- [DGTR SETU notifications](https://www.setu.dgtr.gov.in/Notifications): current table confirms Pentaerythritol PUC/PCN methodology and Copper Tubes/Pipes questionnaire extension dated 4 November, and Copolymer Polyol methodology dated 2 November. These are procedural trade-remedy publications, not customs-duty notifications. Earlier Caprolactam/Soda Ash date mapping was corrected; a current table row does not verify the separate 4 November Caprolactam methodology lead or a 4 November Soda Ash final finding.
- [Supreme Court](https://www.sci.gov.in/): current judgment-date search did not yield a new identity-verified tax judgment; current notices are not treated as judgments.
- [ITAT](https://itat.gov.in/): visible current items are cause lists/bench or pronouncement schedules, not individual judgments.
- [CESTAT](https://cestat.gov.in/): case-law search remains CAPTCHA-gated; no bypass was attempted.
- [GSTAT](https://gstat.gov.in/): official catalogue remains unavailable from the Actions runner under strict TLS.

### New Delhi High Court judgment listing

The official [Delhi High Court Latest Judgments page](https://delhihighcourt.nic.in/web/hi/judgement/fetch-data) lists:

- **Case:** CUSAA 92/2025
- **Petitioner:** The Commissioner of Customs (Export)
- **Respondent:** M/s G.D. Manglam Exim Pvt. Ltd. (now M/s Welldone Exim Pvt. Ltd.)
- **Judgment date:** 4 November 2026

The listing establishes the case number, parties and date only. No holding or outcome is inferred.

The current [DHC Terms & Conditions](https://delhihighcourt.nic.in/web/term-conditions) state that users may download extracts for personal/non-commercial use, prohibit regularly/systematically downloading and storing pages to create a database, and prohibit reproduction/storage in another website or electronic retrieval system without prior written permission. The [DHC Copyright Policy](https://delhihighcourt.nic.in/web/copyright-policy) also requires proper permission before reproduction and prominent source acknowledgement; it excludes third-party copyrighted material. Both pages show a 5 November 2026 last-updated date.

**Treatment:** one limited metadata-only watchlist entry was recorded in the source registry. The judgment PDF was not clicked, fetched, stored, queued or archived. Automated DHC case-law collection remains on hold pending written permission or documented legal review.

## 3. Historical Finance Bill catalogue sweep

Reconciled the live queue and manifest against the official Ministry of Finance [Union Budget archive](https://www.indiabudget.gov.in/). Several previously discussed records already existed: the 2010 Chapters I–II component, 2010 memorandum parts, 2011–2013 explanatory memoranda, and the 2014 interim/full Bills and memorandum. These were not duplicated.

Six incremental metadata-only candidates were added:

| Queue ID | Official candidate PDF | Instrument/date | Classification |
|---|---|---|---|
| `indiabudget-finance-no-2-bill-2009-chapter-iii-direct-taxes` | [bill31.pdf](https://www.indiabudget.gov.in/budget_archive/ub2009-10/fb/bill31.pdf) | Finance (No. 2) Bill, 2009; 6-Jul-2009 | Chapter III direct-tax component, not full Bill |
| `indiabudget-memorandum-finance-no-2-bill-2009-part-1-direct-taxes` | [mem1.pdf](https://www.indiabudget.gov.in/budget_archive/ub2009-10/mem/mem1.pdf) | Finance (No. 2) Bill, 2009; 6-Jul-2009 | Nonbinding explanatory memorandum, Part 1 |
| `indiabudget-finance-bill-2010-chapter-iii-direct-taxes` | [bill31.pdf](https://www.indiabudget.gov.in/budget_archive/ub2010-11/fb/bill31.pdf) | Bill No. 10 of 2010; 26-Feb-2010 | Chapter III direct-tax component, distinct from existing Chapters I–II |
| `indiabudget-finance-bill-2011-chapter-iii-direct-taxes` | [bill31.pdf](https://www.indiabudget.gov.in/budget2011-2012/ub2011-12/fb/bill31.pdf) | Bill No. 8 of 2011; 28-Feb-2011 | Chapter III direct-tax component |
| `indiabudget-finance-bill-2012-chapter-iii-direct-taxes` | [bill31.pdf](https://www.indiabudget.gov.in/budget2012-2013/ub2012-13/fb/bill31.pdf) | Bill No. 11 of 2012; 16-Mar-2012 | Chapter III direct-tax component |
| `indiabudget-finance-bill-2013-chapter-iii-direct-taxes` | [bill31.pdf](https://www.indiabudget.gov.in/budget2013-2014/ub2013-14/fb/bill31.pdf) | Bill No. 18 of 2013; 28-Feb-2013 | Chapter III direct-tax component |

The official PDF text previews show the relevant Chapter III/Direct Taxes/Income-tax headings. The 2009 explanatory memorandum first page identifies the Finance (No. 2) Bill, 2009 and provisions relating to direct taxes.

**Rights and media controls:**

- The 2011–2013 official Terms of Use pages were accessible but did not establish an express reproduction licence.
- The legacy 2009–2010 terms endpoints were inaccessible in this pass.
- All six records therefore retain `candidate_pdf_url` only, with `pdf_url` blank, `permission_granted=false` and `terms_review_pending`.
- No raw PDF binary was downloaded; no %PDF signature, raw byte count, SHA-256 or LFS pointer was created.
- These are Bill-stage components and explanatory material, not enacted Finance Acts.

## 4. Notification 139/2026 — high-priority pending media

The live queue already contains CBDT Notification 139/2026, G.S.R. 961(E), dated 30 October 2026, making the Income-tax (Eighth Amendment) Rules, 2026, inserting Rule 189A and Form 112A. Rule 1(2) makes the Rules effective on Gazette publication, 30 October 2026.

The official Income Tax Department copyright policy permits accurate reproduction with prominent source acknowledgement and excludes third-party material. The queue record has permission granted under that policy.

A separate-sandbox binary verification report records:

- Official URL: [Notification-No-139-2026.pdf](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-No-139-2026.pdf)
- PDF signature: `%PDF-1.7`
- Actual size: 320,031 bytes
- SHA-256: `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`
- First-page identity: verified
- LFS pointer: not verified
- Manifest record: absent
- Archive status: **not archived**

The existing 24-hour item cooldown ends at **2026-11-05T10:33:31Z**. Do not reset or shorten it. At or after that time, the authoritative workflow should fetch the exact official e-Filing URL with strict TLS, verify the same signature/size/hash and identity, store through Git LFS, verify the pointer OID/size, then add the manifest record. Do not use the Contents API for PDF media.

Gazette 277540 remains a catalogue association only; its Gazette binary has not been retrieved or byte-compared. Gazette leads 277657 and 277668 remain unresolved and are not primary-verified.

## 5. Actions #696 — logs, not just conclusion

[Actions run #696](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41898365988) was a **manual workflow_dispatch**, not a scheduled run.

| Metric | Actual result |
|---|---:|
| Download attempts | 0 |
| Failed download attempts | 0 |
| New verified PDFs | 0 |
| New actual LFS bytes | 0 |
| Permission skips | 303 |
| Per-item retry-cooldown skips | 9 |
| Existing priority PDFs verified | 30 |
| Existing priority payload bytes reverified | 34,807,855 |
| Priority media/first-page failures | 0 |
| Constituent-instrument mappings pending | 2 |
| Explicit identity rechecks pending | 1 |

The 34,807,855 bytes are existing LFS payloads reverified, not new uploads.

Runner observations:

- 40 source pages checked.
- 4 GSTAT strict-TLS certificate failures.
- 3 DGTR catalogue timeouts.
- 1 Income Tax headless API empty response; the legacy host remained under manual cooldown through 2026-11-04T20:29:16Z.
- 9 per-item retry-cooldown skips across eGazette and Income Tax.
- The downloader summary recorded zero source-cooldown skips; the portal discovery log separately recorded the Income Tax manual cooldown. This distinction is retained rather than merged into one number.

TLS verification remained enabled. No CAPTCHA or permission restriction was bypassed.

## 6. Live archive after queue update

- Queue: **380 records, 380 unique IDs**, 251 with `pdf_url`, 129 without.
- Manifest: **2,704 records**, 2,703 downloaded, 1 pending.
- Manifest-declared bytes: **1,814,974,366**.
- Downloaded-record declared bytes: 1,814,152,498.
- Pending-record declared bytes: 821,868.
- Pending manifest item: Titanium Dioxide Gazette 277401, still awaiting legal identity verification.
- Manifest blob unchanged: `ab8c609b5516a6d844ce8cea2196b07f755fa0ed`.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded. Their live manifest entries and LFS pointer OIDs/sizes match. No fresh payload download was performed in this checkpoint.

## 7. Workflow and automation health

The repository workflow YAML still declares `21 * * * *` UTC.

- Latest observed scheduled run in the 30-run listing: #683 at 15:30:01Z.
- Runs #694–#696 were manual dispatches.
- No later scheduled event was observed in that listing.
- The workflow enabled-state API flag could not be read through the available connector. Do not claim that the repository workflow is disabled or enabled without a direct state response.

The separate NeuroTrom hourly automation was directly checked and remains enabled, recurring hourly, with no end date. No schedule change, pause or cancellation was made.

## 8. Repository changes in this checkpoint

Updated and read back:

- `research/download-queue.json` — six new historical candidates; 380 unique records.
- `research/source-registry.json` — new DHC metadata-only watchlist, source terms, historical candidate rights holds, live run metrics and workflow scheduling observation.
- `research/LATEST.md`
- `research/COVERAGE.md`
- `research/backfill-plan.md`
- This report.

Unchanged:

- `research/download-manifest.json`
- PDF binaries and LFS objects
- `.github/workflows/ingest-official-pdfs.yml`

Commit sequence:
- Queue: `a757a4ca3f3fe7ebd27ab65c88f2079df96968ae`
- Source registry: `db586393bdc5d58dd3ece9dbde326ef88070647f`
- Latest: `67e2a3ad9a49d654c7f8db51515f6323cdefe788`
- Coverage: `4425ba646e6a248f635240aafcff8d046dbdaff2`
- Backfill plan: `b99a6541fc7d6ccb53df43412b4b81230516c59d`

## 9. Highest-value remaining gaps

1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules 1962/2026 with amendments and corrigenda.
3. Year-wise enacted Finance Acts, full Finance Bills, memoranda and indirect-tax chapters; reconcile 2009–2014 components.
4. Original CGST, IGST, UTGST and GST Compensation Acts and post-2017 amendments.
5. CBIC GST/customs/central-excise notifications, circulars, instructions, orders and corrigenda.
6. DTAA/TIEA/protocol primary texts and amendment history.
7. Annual forms, schemas, validation rules and filing instructions.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions, subject to each court's access/reuse terms.
9. Full LFS pointer/payload SHA-256/path-to-manifest crosswalk, including legacy raw Git PDF blobs.

**Final media delta: zero new verified PDFs and zero new LFS bytes.** Historical catalogue coverage and the full archive integrity crosswalk remain incomplete.
