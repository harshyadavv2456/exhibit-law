# NeuroTrom live-first discovery and Actions retry audit — 20-Nov-2026 06:07:56 UTC

## Window and outcome

- Discovery window: **2026-11-20T05:11:21Z–2026-11-20T06:07:56Z**.
- Main at start: `bed7e9019dcd03af99eda4fc1f31f15ace86c8aa`; tree: `0f3793c9f8262fd1af376aee4c77de07f7791ba9`.
- **New official tax-law publications verified:** 0.
- **New queue candidates:** 0.
- **Existing listing re-confirmed:** Gazette ID `CG-DL-E-19112026-278058`, “Tariff Value Notification”, published 19-Nov-2026. It was already in the queue; no duplicate candidate was added. Its direct official PDF remained inaccessible.
- **New verified PDF binaries:** 0.
- **Actual LFS payload bytes added:** 0.
- **Collector attempts / document-level download failures:** 0 / 0.
- **Historical candidates or PDFs added:** 0 / 0. No runner-backed backfill batch executed.

This is a bounded official-source check, not a complete Gazette, court or historical catalogue sweep.

## New-release discovery

### Gazette

The official eGazette search-index result returned the 19-Nov-2026 recent-extraordinary list, including:

- `CG-DL-E-19112026-278058` — “Tariff Value Notification”, Ministry of Finance. This was already a metadata-only queue candidate. Direct open of `https://egazette.gov.in/WriteReadData/2026/278058.pdf` returned “not accessible”; the title/index entry is not enough to classify the instrument or archive media.
- `CG-DL-E-19112026-278059` — the existing Ministry of Finance listing. The previous 05:11Z check extracted official PDF text identifying CBDT Notification No.146/2026, S.O.6292(E), dated 19-Nov-2026, for a section 10(46) exemption for the Kerala Abkari Workers Welfare Fund Board. It remains a previously queued metadata candidate, not a new publication and not an archived PDF.
- `CG-DL-E-19112026-278063` — Ministry of Road Transport and Highways, not a tax-law item.

The eGazette homepage itself timed out on direct open earlier in this window. The current search-index listing does not establish raw binary access. Prior Actions-side `egazette.gov.in` TLS certificate-verification failures remain unresolved; TLS was not weakened.

### Income tax / CBDT

The official Income Tax e-Filing Latest News page opened. Its latest dated statutory items remained Notification No.141/2026 (dated 04-Nov, displayed 06-Nov) and Notification No.139/2026 (dated 30-Oct, displayed 03-Nov); the 27-Oct item is a proposed Rules amendment, not enacted law. No later dated CBDT instrument surfaced.

The legacy `www.incometaxindia.gov.in` host remains on its recorded HTTP 403 cooldown through **2026-11-20T19:43:12Z** and was not retried.

### CBIC / GST Council

- CBIC Tax Information Portal search results still surfaced Notification 10/2026-Central Tax (Rate), dated 28-Oct-2026, as the latest visible update. Direct portal open returned 502/timeout. No newer CBIC notification or circular was verified.
- GST Council’s official press-release archive still lists the 57th Meeting recommendations dated 08-Oct-2026 as its latest substantive release. These recommendations are nonbinding until implemented through operative legal instruments. The newsletter index surfaced the 85th edition (April 2026); no later issue was found.

### Courts and tribunals

- Supreme Court official search results showed order-list uploads on 20-Nov-2026 (including uploads around 10:06–10:16 IST), but the surfaced matters were unrelated criminal/civil cases. No new substantive tax judgment/order body was identified.
- ITAT official pages surfaced cause and pronouncement lists for 20-Nov uploaded on 19-Nov. These are lists, not signed individual orders; no substantive order body was added.
- CESTAT’s official home and daily/final-order query pages opened. The order pages expose search forms and CAPTCHA but no listing rows in the returned page; its notice/report index showed 17-Nov administrative notices and dispatch reports, not substantive decisions.
- GSTAT’s previously recorded runner-side SSL handshake failure remains a blocker; no runner was allocated in this run.
- No new treaty protocol was verified. MEA treaty catalogue access was not independently established in this window.

## Live repository state

Live main/tree and blob SHAs were fetched at the start of this check:

| Path | Live blob SHA |
|---|---|
| `research/download-queue.json` | `93657d3ff63c15c05c570e46fa7edf6037736a45` |
| `research/download-manifest.json` | `8d9c5d4e7cbc3eef495d3b1e69c267d4f9534b25` |
| `research/source-registry.json` | `e31f6e207f5636cdde82376f8b139c5f5766ab60` |
| `research/COVERAGE.md` | `143a6bafeaee1b4c712317717b4179ae422c2d58` |
| `research/backfill-plan.md` | `0c3f75caba26b145278819982a9e0fffe81cd73c` |
| `research/LATEST.md` | `696fd834af6ed26f77647fd77ffa7bc14f941bcf` |
| `.github/workflows/ingest-official-pdfs.yml` | `0739c35bcdef02cc511fc8e47218dba91e8b0df8` |
| `scripts/ingest_official_pdfs.py` | `9b39764192e0cc88cdb4753621ab501a35b30367` |

The connected GitHub file reader returned empty bodies for the large queue and manifest JSON files. Counts below are therefore carried from the latest persisted audit plus the current main commit diff, which changed queue/manifest timestamps and summary metadata but did not change document records:

- **Queue:** 1,015 records / 1,015 unique IDs / 0 duplicate IDs; 370 direct PDF URLs; 103 candidate PDF URLs (98 candidate-only); 547 without a direct or candidate PDF URL. Latest queue timestamp: 05:15:33Z; queue blob SHA above.
- **Manifest:** 2,716 records / 2,714 unique IDs / 2 duplicate IDs / 2,715 marked downloaded / 1 pending identity verification; **1,820,669,294 declared bytes** (1,819,847,426 downloaded-status bytes; 821,868 pending). Latest manifest timestamp: 05:16:03Z; manifest blob SHA above.
- Current recursive tree: **2,726 PDF paths**; 2,459 LFS-pointer-text PDFs (322,272 bytes of pointer text); 267 ordinary Git PDFs (258,143,183 bytes). These are tree/pointer observations, not payload re-hashes.
- The last manifest/tree crosswalk recorded 21 unmatched LFS pointers and 0 manifest paths missing from the tree. The 21-pointer reconciliation and archive-wide LFS payload re-hash were not repeated here.

### Protected notifications

The two live pointer files were fetched from current main and still match their previously verified manifest OID/size:

- Notification 121/2026: SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size **421,278** bytes.
- DGIT(Systems) Notification 3 of 2026 / Form 98: SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size **929,515** bytes.

The latest manifest checkpoint still marks both downloaded; neither was requeued. Pointer text was checked, but the LFS payloads were not re-downloaded or re-hashed in this run.

## Actions / runner blocker

- Workflow file `.github/workflows/ingest-official-pdfs.yml` still declares `schedule: cron: '21 * * * *'` (hourly UTC) and its discovery steps precede queue ingestion.
- Latest scheduled run observed: [run #983](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44667720635), created 2026-11-20T03:26:23Z. Attempt 1 failed with no steps; a normal GitHub API rerun was requested and accepted, but **attempt 2 also failed before any step ran**. Latest job ID: `136118524068`; steps were absent and log retrieval returned 404 `BlobNotFound`.
- No later scheduled run appeared in the live run list through 06:07:56Z. The workflow file’s hourly cron remains present; this check did not disable or change it.
- No runner-side source probes, collector attempts, PDF validations, LFS transfers or ingestion commits occurred. Therefore there is no runner-host success/failure result for this window.

## Highest-value gaps still open

1. Original/as-enacted Income-tax Act, 1961 and its complete amendment, commencement and savings chain.
2. Original Income-tax Rules, 1962 (S.O.969(E), 26-Mar-1962), version cut-offs, amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially unresolved 2009–2014 components; Bills and memoranda must remain non-enacted/explanatory records.
4. Income-tax Act, 2025 and Rules, 2026: commencement, transition, amendments, forms, schemas and validation versions.
5. CGST/IGST/UTGST and Compensation Acts, amendments, Rules and CBIC instruments from 2017 onward.
6. DTAA/TIEA/MoU texts and protocols with signature, entry-into-force and effective dates distinguished.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; cause/pronouncement lists do not close this gap.
8. Reconcile 21 unmatched LFS pointers and perform a full payload re-download/re-hash.

**Coverage remains incomplete.** No historical batch ran because the Actions runner was not allocated. No document was marked archived and no media was added in this window.
