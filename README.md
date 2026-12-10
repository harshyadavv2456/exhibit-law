# Exhibit law

The public law library behind Exhibit: original official Indian tax, GST and company-law documents, and the signed bundle every Exhibit
firm reads its law from. Official sources only; nothing personal, nothing from any client or firm.

## What is here
| Path | What it is |
|---|---|
| `documents/official/`, `archive/` | the original files exactly as the Government published them (PDFs in Git LFS), each with its sha256 in the manifest |
| `research/download-manifest.json` | provenance of every file: title, issuer, dates, official URL, hash, permission basis |
| `research/download-queue.json` | found but not yet archived |
| `bundle/` | **what firms read**: per-document text shards, summaries, the section and instrument index, signed versions |
| `lawkit/` | builds, signs and validates the bundle (parsers are generated from the Exhibit code so both read law the same way) |
| `scripts/` | the collector (strict-TLS official retrieval with first-page identity checks), the leak guard, the queue entry point |
| `keys/law_signing_public.pem` | the public key every bundle version and the `latest` pointer are signed with (Ed25519) |

## How it stays current
- **Hourly** (GitHub Actions): download what is queued, check each file's first page against its expected identity, archive it.
- **After each ingest and daily**: build the bundle. Unchanged documents keep their files byte for byte; a new version is written,
  validated and signed; `bundle/latest.json` moves last. A failed build changes nothing and the previous version stays live.
- **Daily** (scheduled Claude task, `automation/DAILY_DISCOVERY.md`): find newly published official instruments and queue them.
- One writer at a time: both jobs share the `exhibit-law-writer` concurrency group.

## For a firm: how the bundle is checked
`bundle/latest.json` names a version manifest and its sha256 and is signed. The manifest lists every file with its sha256 and is signed.
Exhibit refuses a bundle whose signature or any hash does not verify, an older version unless it is a signed rollback (higher sequence,
`rollback_of` set), and a bundle that does not cover the period being worked on, and says why. It keeps the last two good versions and
works offline.

## Privacy
Shard text is masked in law mode before it is published: contact details, PAN, GSTIN, Aadhaar, account and card numbers and any secret
are replaced; the law text itself is never changed (tested over every indexed section). `scripts/leak_guard.py` runs on every push and in
the local pre-commit hook. `samples/` and `knowledge/` (formats and know-how) accept only rebuilt files with made-up values.

## Roll back
`python -m lawkit.build rollback <version>` (needs the signing key): points `latest` back to an earlier complete version with a higher
sequence, so every firm moves back on its next check.
