# NeuroTrom Tax-Law Collector — live-first run report

**Run checkpoint:** 29 November 2026, 14:35 IST / 09:05 UTC  
**Main at discovery start:** `84fc2905b17b57ff5ce36652c54d9d98d8db4d23`  
**Main after metadata shard:** `2781a0d76aa424dfa3cdccc4b10995da2eaa31ab`

## New official release discovery

Five new DGTR official procedural notices dated 26–27 November 2026 were discovered and first-page text/identity parsed from direct official-host PDF text. These concern customs/trade-remedy proceedings, not enacted tax legislation or duty-imposition notifications:

1. [TDI sunset review — further questionnaire-response extension](https://dgtr.gov.in/sites/default/files/2026-11/Letter%20regarding%20further%20extension%20of%20time%20for%20QR%20filing%20TDI.pdf), dated 27-Nov; deadline extended to **4-Dec-2026**.
2. [Clavulanic Acid — PUC/PCN meeting preponement](https://dgtr.gov.in/sites/default/files/2026-11/Online%20meeting%20on%20scope%20of%20PUC%20and%20PCN%20methodology-Notification-Prepone.pdf), dated 27-Nov; meeting moved to **30-Nov-2026, 4:00 PM IST**. This supersedes the 26-Nov notice scheduling it for 1-Dec, 11:00 AM.
3. [Aluminium Extrusion Profiles — extension for PUC/PCN comments](https://dgtr.gov.in/sites/default/files/2026-11/Notice%20Alu%20Extrus%20PUC%20PCN.pdf), dated 26-Nov; comments extended to **6-Dec-2026**.
4. [Clavulanic Acid — original PUC/PCN meeting notice](https://dgtr.gov.in/sites/default/files/2026-11/Online%20meeting%20on%20scope%20of%20PUC%20and%20PCN%20methodology.pdf), dated 26-Nov; retained as an earlier version, now superseded by the 27-Nov schedule.
5. [Plain Copper Tubes and Pipes CVD sunset review — second questionnaire extension](https://dgtr.gov.in/sites/default/files/2026-11/Second%20Extension%20_EQR_Plain%20Copper.pdf), dated 26-Nov; final extension to **6-Dec-2026**.

The official DGTR page's dated entries and direct PDF links corroborate the notices. 【turn146419view1】 The PDF text gives the instrument/case identifiers and dates. 【turn716452view0】【turn716452view1】【turn716452view2】【turn716452view3】【turn716452view4】

The two Ministry of Finance listing leads dated 27-Nov (IDs 278237 and 278238) had already been surfaced in the previous checkpoint. Live queue reconciliation showed they were absent from the canonical queue, so their metadata was re-staged in this shard:
- Gazette ID **CG-DL-E-27112026-278237**, title shown as “Income tax (Ninth Amendment) Rules, 2026”.
- Gazette ID **CG-DL-E-27112026-278238**, title shown as “Appointment of Common Adjudication Authority”.

The Gazette listing is official, but the exact PDFs, first-page identity, instrument number and legal effect were not resolved. They remain **unclassified listing candidates**, not legally classified instruments. 【turn550636search0】【turn224126search9】

The 28-Nov weekly Gazette issues 278240, 278241, 278242 and 278254 are multi-subject. Their complete contents were not parsed; no tax classification is inferred. The 25-Nov leads 278172/278173 remain source-resolution leads; the official binary/index identity was not established in this pass.

## Queue and repository

The canonical queue update was attempted using the normal authenticated GitHub Contents API, but the request failed with an HTTP/2 body transport error. I re-fetched live state afterward and confirmed it had not changed:
- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`
- Queue: **1,038 records** (carried forward; current unique count not freshly re-audited)
- Manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`

A metadata-only discovery shard was then created successfully:
[2026-11-29T0905Z DGTR and Gazette candidates](../download-queue-addenda/2026-11-29T0905Z-dgtr-and-gazette-current-release-candidates.json)

Commit: `2781a0d76aa424dfa3cdccc4b10995da2eaa31ab`

The shard has `merge_on_main:false` and `canonical_queue_updated:false`; it is **not** represented as merged into the canonical queue. The scheduled discovery workflow must merge the DGTR candidates idempotently. The attempted large queue update was a transport failure, not a safety bypass; no alternate write route was used.

## Media and manifest

- Newly verified archive PDFs: **0**
- New manifest records: **0**
- Actual LFS payload bytes added: **0**
- Collector download attempts/failures in this research pass: **0 / 0**
- DGTR PDF first-page text was parsed through the official-host web PDF reader; raw binary signature, locally parsed binary, final URL after download, actual bytes, SHA-256 and LFS pointer were not produced. DGTR's website policy requires prior permission for reproduction; direct linking is permitted. The five items remain pending permission. 【turn146419view1】

Live manifest parse:
- Records: **2,716**; unique IDs: **2,714**; duplicate IDs: **2**.
- Downloaded-status records: **2,715**; records with an explicit `media_verification.status=verified`: **33**. These are different fields and must not be conflated.
- Manifest-declared byte sum: **1,820,669,294 bytes** across all records and **1,820,170,606 bytes** after de-duplicating by document ID. These are manifest claims, not an LFS payload audit.
- Live tree has **2,439** official PDF paths whose Git blobs are small pointer-like files (total pointer-text blob size **319,680 bytes**). This is not the size of the actual LFS media objects.
- Manifest `last_run_summary` timestamp: **21-Nov-2026 09:35:15Z**; it is stale and does not describe this run.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain `downloaded` with `media_verification.status=verified`; their recorded PDF sizes/hashes match the live manifest. They were not requeued.

## Sources and runner

- `dgtr.gov.in`: official page and direct PDF text accessible through web research; reproduction permission is required for archival copies. Runner-side connectivity was not tested.
- `egazette.gov.in`: official index listings surfaced; direct page open timed out. Prior runner TLS certificate failure remains unresolved; TLS verification was not disabled.
- `taxinformation.cbic.gov.in`: official portal reachable through search; latest visible portal updates remain dated 28-Oct-2026.
- `incometax.gov.in`: official latest-news listing was reachable in prior checkpoint; latest visible dated item remained 6-Nov-2026. No newer distinct CBDT instrument was confirmed here.
- `itat.gov.in`: official listing reachable; 25-Nov pronouncement lists surfaced, but no substantive signed judgment body was archived.
- `www.sci.gov.in`: official Latest Orders/Judgments listing confirms the already-staged 28-Nov GST judgment candidate; signed judgment PDF locator remains unresolved. This is not a new publication in this interval.

## Actions

Latest workflow run [#1031](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46214713486), attempt 8, failed before steps. Job ID `141278488461`; no logs/steps were returned. A normal authenticated rerun of failed jobs was accepted, but **attempt 9 also failed before workflow steps** at 2026-11-29T09:08:48Z; job ID `141292968421`. The job endpoint returned no logs/steps (`logs_url:null`). No collector execution or LFS transfer is evidenced.

The workflow file still specifies an hourly schedule at minute 21 UTC and does not have an end date. No automation was disabled.

## Historical coverage

Catalogue families reconciled this run: **0**. Highest-value gaps remain:
- Income-tax Act 1961 original text and complete amendment/commencement chain; Income-tax Rules 1962 and corrigenda.
- Annual Finance Acts, Bills and memoranda, especially older year gaps.
- Income-tax Act 2025 / Rules 2026 transition, forms, instructions and validation versions.
- CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC rules, notifications, circulars, orders and corrigenda.
- Treaties, protocols, DTAA/TIEA/MoU versions and effective dates.
- Substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments/orders.
- Annual forms, FAQs, schemas and validation rules; manifest duplicates and actual LFS-pointer reconciliation.

No subject/year catalogue is complete; coverage remains incomplete.
