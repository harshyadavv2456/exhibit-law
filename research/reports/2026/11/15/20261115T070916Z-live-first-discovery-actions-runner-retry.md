# 15-Nov-2026 07:09 UTC — live-first release check and Actions runner retry

## Live repository baseline

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main commit at start: `40e8792e435f3407680c4143f36ac2428573fc97`.
- Root tree: `b42457050e35499ef6d83b51f8ae30f0937e5c5d` (4,390 entries; recursive response not truncated).
- Live blob SHAs: queue `198d6105ac954ff242a08a1ec42e6e856d7f9be8`; manifest `76c5bbc6cf15eaf9ac1487abe65ca6b553958ce2`; source registry `be22190f6c0defaf6216dd0a5df339221e3ca911`; coverage `9364a8bda6328f8c4939146a6e53ba812ca40f30`; backfill plan `637b72c87d08c946a7a88a9ebf212668727c7184`; latest `e257a29595639c7f51553fddc91aa3f4a68e56ae`; workflow `0739c35bcdef02cc511fc8e47218dba91e8b0df8`; downloader `6619d7c10899a01bf2048de5d23a1e8ed56cf079`.

## New-release discovery (04:31:28–07:09:16 UTC)

- Newly verified binding tax-law instruments: **0**.
- New dated statutory-guidance versions: **0**.
- New substantive tax-judgment/order bodies: **0**.
- New queue IDs: **0**. No index title was promoted to a verified instrument or PDF.
- Income Tax e-Filing's official Latest News page still shows 06-Nov-2026 (Notification 141/2026, instrument dated 04-Nov, effective 01-Apr-2026) and 03-Nov-2026 (Notification 139/2026, instrument dated 30-Oct). Both are already in the live manifest with downloaded status and matching LFS pointer OID/size: Notification 141/2026, 323,675 bytes, SHA-256 `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061`; Notification 139/2026, 320,031 bytes, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`. Neither was requeued.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain `downloaded` in the live manifest. Their pointer text was re-read and matches the manifest SHA-256 and sizes: 421,278 bytes / `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, and 929,515 bytes / `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, respectively. This was a manifest/pointer consistency check, not a fresh binary materialization or re-parse.
- eGazette search-index results show 14-Nov extraordinary entries 277921–277924 for road transport/railways, not tax. Weekly issues 277905–277907 are labelled multiple ministries/subjects and remain queued for scope review; no tax classification or PDF URL was inferred.
- DGTR's latest visible 13-Nov notices concern Acetone, hot-rolled alloy/non-alloy steel and Phenol; the 12-Nov procedural extensions are also already queued. DGTR's published website policy requires prior permission before reproduction; these remain permission-gated and were not downloaded.
- ITAT's latest 13-Nov uploads surfaced in this check are cause lists, bench constitution and pronouncement lists, not individual decision bodies. CESTAT's latest 13-Nov uploads are weekly dispatch reports. No new substantive tribunal judgment/order body was verified.
- CBIC Tax Information search indexing still surfaced 28-Oct-2026 Notification 10/2026-Central Tax (Rate); direct portal opening timed out. The Income Tax e-Filing Latest News page, CBIC-GST page, DGTR page, ITAT page and CESTAT notice page responded in web research. Direct eGazette and CBIC Tax Information page opens timed out. These are web-research observations only, not GitHub Actions runner probes.

## Queue and archive state

- Queue: **938 records / 938 unique IDs / 0 duplicates**; 361 direct PDF URLs; 79 candidate-URL records (74 candidate-only); 503 with neither direct nor candidate PDF URL. Queue timestamp: 2026-11-15T04:31:28Z.
- Manifest: **2,714 records / 2,712 unique IDs**; 2,713 downloaded-status records and one pending identity-verification record; **1,819,848,171 manifest-declared bytes**. Manifest timestamp: 2026-11-14T20:17:38Z; its last-run summary is stale and was not treated as this run's metrics.
- Current tree crosswalk: 2,703 manifest PDF paths all exist in the tree; 2,457 LFS pointer files (322,010 Git pointer-text bytes); 2,436 manifest-matched LFS pointers declare 1,556,439,188 payload bytes; 267 ordinary-Git PDFs account for 258,143,183 bytes; 21 pointer paths are unmatched (one Finance Act 2025 alias and 20 sample fixtures). No full LFS payload rehash was performed.
- New PDFs verified this run: **0**. Actual LFS payload bytes added this run: **0**. No manifest or queue records were changed.

## Actions execution

- Scheduled workflow run [#948](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43669262359), attempt 4, was retried through the normal GitHub Actions API. It failed at 07:07:54Z before runner allocation: job 132734061550, `runner_id=0`, empty runner name, zero visible steps. Log retrieval returned HTTP 404 `BlobNotFound`.
- The latest push-triggered workflow run [#951](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43684907281) also failed before runner allocation (job 132729053238, zero visible steps).
- The authoritative workflow YAML still declares `21 * * * *` UTC and performs eGazette discovery, official-portal discovery, Supreme Court order discovery, historical Gazette queue expansion, archive reconciliation, priority-LFS verification and then PDF ingestion. No runner was allocated, so none of those steps ran. Collector attempts/failures: **0 / 0**; runner-side host probes: **0**. The underlying Actions service cause is not exposed by the 404 log response.

## Highest-value open gaps

- Original as-enacted Income-tax Act, 1961 text and a reconciled amendment/commencement chain; Finance Act 2010 original enacted binary and Finance Acts/Bills/memoranda for 2009–2014.
- Versioned Income-tax Rules, 1962 amendment/corrigendum chain and current 2026 Rules amendments/forms.
- Original and amendment histories for CGST/IGST/UTGST and Compensation Acts; CBIC notifications/circulars/orders and form/schema/validation versions.
- DTAA/TIEA/MoU/protocol text corpus and substantive signed SC/HC/ITAT/CESTAT/GSTAT decision bodies, distinct from cause lists and index pages.
- Reconcile the 21 unmatched LFS pointers and complete a full LFS payload rehash. Subject/year catalogue reconciliation remains incomplete; no coverage-complete claim is made.

No source terms were bypassed, no TLS verification was disabled, and no binary media was created or claimed. The run added this factual report only; no PDF bytes were uploaded.
