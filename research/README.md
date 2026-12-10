# Exhibit law: reference library

This directory holds source registries, evidence-first research reports, coverage audits, and original official source documents when their actual bytes can be downloaded and committed.

## Collection rules
- Prefer original official Acts, Rules, notifications, circulars, orders and judgments.
- Distinguish as-enacted text, historic reference consolidations, amendments, corrigenda, draft instruments, official guidance and secondary commentary.
- Record publication date separately from commencement/effective date.
- Never label a PDF archived unless its original bytes are committed and a hash was computed over those bytes.
- If a PDF is only linked, mark it linked_not_copied. Do not treat a URL as a training file.
- Do not use old consolidated copies as current law after their consolidation date.
- Respect copyright, licences, source terms, CAPTCHAs and access controls.

## Where it fits
This folder is the collector's state for the public law repository (exhibit-law): the manifest (provenance of every archived file), the
queue (found, not yet archived), source registries, discovery records and reports. The hourly ingest is its only writer apart from the
daily discovery task, which only appends to the queue through scripts/queue_add.py. Firms never read this folder: they read the signed
bundle in ../bundle.

`public_withheld` on a manifest record keeps an archived file out of the public bundle (copies from private websites, interested-party
contact lists, files whose identity is not yet verified). `collection_permission_basis` records why an official file may be republished.
