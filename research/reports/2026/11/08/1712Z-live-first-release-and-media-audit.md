# Live-first official release and media-integrity audit — 8 November 2026, 17:12 UTC

## Executive delta

- **Newly discovered, previously unrepresented binding tax instruments:** 0.
- **New substantive tax-judgment bodies:** 0.
- **New queue IDs:** 0; the live queue blob is unchanged from the 16:35 UTC checkpoint.
- **New verified PDFs / actual LFS bytes added:** 0 / 0.
- **Collector execution:** none. The latest ingestion workflow run inspected, #887, failed before any step ran.

This is a live-source and repository-integrity check, not an ingestion-success claim.

## Live repository state

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main/tree SHA at the start of this check: `06b00392a27d38230121983d966ca22100c06fa3`.
- Live queue blob: `46156f9a7b048bccddd781a33f0b2050d1ea6a68`; updated `2026-11-08T15:13:31Z`.
- Live manifest blob: `04241c656da2ab69d4d452c85353c1485b8e673b`; `updated_at_utc=2026-11-08T10:28:03Z`.
- Live queue: **886 records, 886 unique IDs, 0 duplicate IDs**; 336 direct PDF URLs, 58 candidate PDF URLs (5 records have both), 497 have neither.
- Live manifest: **2,708 records**; 2,707 have `status=downloaded`, 1 remains `pending_identity_verification`; 2,697 PDF records; 1,816,515,074 declared bytes in total, including 1,811,249,274 declared PDF bytes.
- The embedded manifest summary is from 10:28 UTC and still describes an 885-entry queue. It is not a result for this check and must not be used as the live queue count.

## New-release discovery

Official listing surfaces were checked first:

1. **Income Tax Department / CBDT.** The official Latest Updates and News & e-Campaigns pages show Notification 141/2026 (portal update 06-Nov; notification dated 04-Nov), Notification 139/2026 (03-Nov), and the proposed Seventh Amendment Rules (27-Oct). These are already represented in the live manifest/queue. The 27-Oct item remains a proposal, not enacted law. Notification 139/2026 is among the strict media-verified records.
   - Latest news: https://www.incometax.gov.in/iec/foportal//latest-news
   - Notification 141/2026 PDF: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf
   - The official PDF text identifies S.O. 6016(E), notification date 04-Nov-2026, and deemed commencement on 01-Apr-2026. The portal news entry is dated 06-Nov; keep the instrument date and portal-upload/update date distinct.
   - The manifest record for 141/2026 is already downloaded, has `first_page_identity_verified=true`, a recorded strict-TLS/PDF-signature verification note, 323,675 declared bytes and SHA-256 `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061`. Its current Git LFS pointer OID and size match. It does not have the newer structured `media_verification` object and is not included in the 33-record modern-verification count.
2. **CBIC-GST.** The official What's New surface still lists HSNS Notification 03/2026, Advisory 09/2026, Notification 02/2026, Notification 01/2026 and HSNS Act No. 35 of 2025. These are represented already. Advisory 09/2026 remains operational guidance, not a statutory notification. https://cbic-gst.gov.in/
3. **GST Council.** The latest visible substantive press release remains the 57th-meeting recommendations dated 08-Oct-2026. Treat recommendations as nonbinding until implemented by operative instruments. https://gstcouncil.gov.in/press-release
4. **Supreme Court.** The current listing shows 08-Nov uploads of orders in A. Tamilarasi, In Re: Curbing Air Pollution, Bar Council of Telangana, Lt. Col. (Dr.) Deep Shikha and Rishabh Duggal. None has an apparent tax/customs/GST nexus, so none was queued. The 04-Nov Arjun Flour Mills judgment is a substantive sales-tax matter, but its candidate is already queued; no new ID was added.
   - Official listing: https://www.sci.gov.in/
   - Arjun Flour Mills official viewer: https://www.sci.gov.in/view-pdf/?diary_no=718521994&from=latest_judgements_order&order_date=2026-11-04&type=j
   - Official listing metadata identifies C.A. 8763/1994, Diary No. 71852/1994 and judgment date 04-Nov-2026. Secondary discovery sources identify neutral citation 2026 INSC 1192 and the sales-tax-surcharge issue, but were not used as archive media. The official viewer returned an HTML “Loading...” shell with an unrelated DCTO page title; no direct official PDF binary was obtained. Keep `sc-judgment-diary-71852-1994-2026-11-04` pending.
5. **ITAT.** The 06-Nov pronouncement/cause-list surface is visible, but no new individual substantive order body or PDF was resolved. https://itat.gov.in/page/whatsnew
6. **India Code.** The old `indiacode.nic.in` site states that it has migrated to `indiacode.gov.in`. The new domain was reachable but returned no readable page text in this check. Update future catalogue work to test the new host; do not infer catalogue completeness from the migration page. https://www.indiacode.nic.in/ and https://indiacode.gov.in/
7. **eGazette.** Direct open timed out; the prior GitHub Actions strict-TLS certificate-verification failure remains unresolved. No TLS bypass was used. Gazette candidates remain pending unless an exact alternate official source is verified. https://egazette.gov.in/
8. **Other limits.** CESTAT remains CAPTCHA-gated; no bypass was attempted. NAA/GSTAT page 14 remains inaccessible. These are source limitations, not evidence that the underlying records do not exist.

## Media and tree reconciliation

- The live tree contains **2,718 PDF paths**, including 2,431 under `documents/official/`.
- The manifest contains 2,430 official PDF paths. The one extra official path is `documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf`. Its LFS pointer has the same OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6` and size 1,280,178 bytes as the manifest's Finance Act, 2025 record under the `finance-act-2025-enacted-gazette` path. This is an unindexed duplicate alias, not a second verified instrument. The other 20 PDF paths outside the manifest are sample files.
- **2,451 PDF LFS pointer blobs** are present (321,223 bytes of Git pointer text); the manifest declares 1,553,106,091 payload bytes for those paths. Pointer metadata is not proof that every LFS payload has been materialized and hash-verified.
- **267 PDF binaries are ordinary Git blobs, not LFS**, totaling 258,143,183 bytes. This legacy storage cohort remains a migration/integrity work item.
- Only **33** PDF records have the current structured `media_verification.status=verified`, covering **36,369,157 actual bytes**. **2,664 PDF records** lack that modern structured verification. The full LFS payload/hash audit is incomplete; manifest `downloaded` status alone is not archive-grade proof.
- **Protected records rechecked:** CBDT Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 are both still in the live manifest with `media_verification.status=verified`, a `%PDF-` signature, parsed first-page identity, actual byte count and SHA-256, and matching current LFS pointer OID/size. Neither is in the queue. Do not requeue either.
- The single manifest item still pending identity is the Titanium Dioxide Gazette 277401 candidate; its title/index is not enough to establish first-page identity.

## GitHub Actions and schedule

- Ingestion workflow run [#887](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42500638014), created 16:35:07 UTC as `workflow_dispatch`, concluded failure with zero visible steps. Job-log retrieval returned HTTP 404 `BlobNotFound`. The collector did not execute: **0 collector attempts, 0 collector failures, 0 new PDFs, 0 LFS bytes**.
- Latest scheduled ingestion run [#879](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42485667100), created 13:35:09 UTC, also failed with no visible steps. Do not attribute these startup failures to document-host failures.
- The workflow YAML still declares `21 * * * *` UTC. No workflow or automation was disabled. The connected reader did not expose a fresh workflow enabled-state flag.
- Main commit `06b00392a27d38230121983d966ca22100c06fa3` (16:50 UTC) refreshed evaluation/model files and the manifest metadata/attempt log; it did not change the queue or ingestion workflow and did not add PDF media.

## Highest-value outstanding work

1. Resume new-release discovery before any backfill when the next scheduled runner is available.
2. Materialize and strictly verify the remaining high-impact Income-tax Act 2025 / Finance Act / Notification records; do not count pointer-only or legacy manifest claims as newly verified.
3. Reconcile the 2,664 PDF records without modern media verification and migrate/audit the 267 ordinary-Git PDF binaries; complete LFS payload hash checks.
4. Obtain the official Arjun Flour Mills judgment PDF via a functioning Supreme Court/eSCR endpoint; the current viewer is not usable as archive media.
5. Resolve Titanium Dioxide Gazette 277401 identity, then continue NAA/GSTAT page 14 and older catalogues with item-level copyright review.
6. Complete the subject/year catalogue reconciliation for Income-tax Acts and Rules, Finance Acts/Bills/memoranda, GST Acts/Rules/CBIC instruments, treaties/protocols and substantive court/tribunal decisions.

No repository media was written, no third-party mirror was used for archival, and TLS verification was not weakened in this check.
