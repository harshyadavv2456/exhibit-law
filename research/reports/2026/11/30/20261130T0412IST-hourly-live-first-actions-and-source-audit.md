# Hourly live-first tax-law and Actions audit — 30 November 2026, 04:12 IST

## Run result

- New distinct official tax-law publications confirmed since the previous successful check: **0**.
- New verified PDF binaries: **0**.
- Actual new Git LFS payload bytes: **0**.
- New manifest records confirmed: **0**.
- Collector download attempts: **0** (the Actions runner did not execute).
- Historical catalogue families reconciled: **0**.
- No subject/year family is marked complete.

This was a read-only live-state, official-source and workflow audit. No repository file, queue or manifest was modified in this run.

## Live main/tree state

- Main commit: `d3574a5df6b2581a72b9042962295fec506bbbf6`
- Recursive tree: 4,599 entries, not truncated.
- Queue blob: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes).
- Manifest blob: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes).

The authorized GitHub file reader returned empty content for both large JSON files while reporting their blob SHAs and sizes. Therefore, queue/manifest counts and byte totals below are explicitly carried forward from the last reconciled snapshot, not freshly parsed.

Last reconciled:
- Queue: 1,038 records.
- Manifest: 2,716 records, 2,714 unique IDs, 2 duplicates.
- Manifest-declared bytes: 1,820,669,294.
- These are manifest declarations, not actual current LFS payload totals.

## Official release discovery

### CBDT / Income Tax Department

The official e-Filing portal exposes Notification 141/2026, dated 4 November 2026 (S.O. 6016(E)), concerning no-TDS treatment for qualifying IFSC aircraft-leasing-unit dividend payments, subject to Form 1(N), with effect from 1 April 2026. The official PDF endpoint is:

https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf

This item is already present in the workflow's priority-LFS list and was not requeued. Its existence in the priority list is not proof that the payload was freshly retrieved in this run.

The official FADS/FAST-DS portal pages for the Form 1 FAQ and user/payment manuals show recent crawler updates, but no separate publication/revision date or direct PDF attachment was verified. These HTML guidance items were already documented in the 2-Nov and 5-Nov FADS guidance audits. No duplicate queue candidate was created.

### Supreme Court

The official Supreme Court homepage/latest judgments listing continues to identify *CGST and Central Excise Commissioner, Indore v. Indore Treasure Market City Pvt. Ltd.*, C.A. No. 14942/2026, Diary No. 55662/2024, dated/uploaded 28 November 2026. It is already staged in the 29-Nov metadata shard. The official signed judgment binary URL and media validation remain unresolved; no new candidate or archive claim was made.

### CBIC, Gazette, GST Council and tribunals

No distinct new dated official instrument was confirmed in the latest targeted searches. Multi-subject Gazette issue listings and administrative/cause-list material were not classified as tax law without constituent document identity. GSTAT listing-date conflicts remain version-comparison tasks, not new instrument claims.

## Workflow execution

Latest inspected workflow: [run #1034](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46300553681)

- Scheduled event.
- Latest attempt: **4**.
- Conclusion: **failure**.
- Job: `download-and-commit`, failed.
- Runner steps: unavailable/none returned.
- Job log retrieval: Azure `BlobNotFound`, HTTP 404.
- Collector attempts and download failures: **0 / 0 evidenced**.

An authorized rerun of failed jobs was accepted; attempt 4 again failed before runner execution. This is a runner/log provisioning failure, not a source retrieval failure. No further retry was initiated in this run.

Workflow YAML still declares the hourly cron `21 * * * *` UTC, with discovery before queue processing and TLS verification enabled.

## Protected notifications

The two protected LFS pointer files were re-fetched from live main:

- Notification 121/2026: pointer OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278 bytes.
- DGIT(Systems) Notification 3/2026: pointer OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515 bytes.

Their pointer text matches the previously reported hashes/sizes. They were not requeued. This pointer check does not re-materialize or re-hash the underlying LFS payloads.

## Historical backfill

No historical media batch ran. Highest-value open gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and amendment/commencement chain.
2. Original Income-tax Rules, 1962 (S.O. 969(E)) and all amendments/corrigenda; reconcile Income-tax Rules, 2026.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014.
4. Income-tax Act, 2025 commencement and transition history.
5. Original GST Acts and post-2017 CGST/IGST/UTGST/Compensation amendments, plus CBIC rules/instruments.
6. Treaty texts, protocols and effective dates.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions.
9. Full manifest-to-tree-to-LFS payload/hash reconciliation, including unmatched pointers and unindexed documents.

## Blockers and next action

- The large queue/manifest content is not readable through the current authorized connector; do not replace either file without full live content.
- eGazette's prior runner TLS certificate failure remains unresolved; strict verification must stay enabled.
- The latest Actions attempt failed before runner allocation; no runner-side host availability can be claimed.
- Continue hourly new-release discovery first. At the next successful runner allocation, merge verified candidates idempotently, process new official releases, then use remaining capacity for historical backfill.
