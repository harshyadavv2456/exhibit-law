"""The law bundle builder: new source, amended source, duplicate, interrupted build, bad signature, rollback, race, byte-identical output.

Each test builds into its own temporary repo (made-up official pages) with a throwaway signing key."""
import fcntl
import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lawkit import build, config, sign  # noqa: E402

PAGE = """<html><body><h1>{title}</h1><p>{body}</p></body></html>"""


class Repo:
    def __init__(self):
        self.dir = Path(tempfile.mkdtemp(prefix="lawkit-test-"))
        self.priv, self.pub = sign.new_key()
        self.docs = []
        self.saved = (config.ROOT, config.WORK, config.MANIFEST, config.BUNDLE)
        config.ROOT, config.WORK, config.MANIFEST, config.BUNDLE = self.dir, self.dir / ".work", self.dir / "research/download-manifest.json", self.dir / "bundle"

    def add(self, doc_id, title, body, path=None, **extra):
        path = path or f"documents/official/test/{doc_id}.html"
        data = PAGE.format(title=title, body=body).encode()
        p = self.dir / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        rec = {"document_id": doc_id, "title": title, "publisher": "Central Board of Direct Taxes", "document_type": "notification",
               "url": f"https://incometaxindia.gov.in/{doc_id}.html", "path": path, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
               "status": "downloaded", "collection_permission": "public_official_document", "publication_date": "2026-04-01"}
        rec.update(extra)
        self.docs = [d for d in self.docs if d["path"] != path] + [rec]
        self.write()
        return rec

    def write(self):
        config.MANIFEST.parent.mkdir(parents=True, exist_ok=True)
        config.MANIFEST.write_text(json.dumps({"documents": self.docs}))

    def build(self, **kw):
        return build.build(root=config.BUNDLE, private_pem=self.priv, public_pem=self.pub, log=lambda *_: None, as_of=kw.pop("as_of", "2026-12-10"), **kw)

    def files(self):
        return {p.relative_to(config.BUNDLE).as_posix(): p.read_bytes() for p in config.BUNDLE.rglob("*") if p.is_file()}

    def close(self):
        config.ROOT, config.WORK, config.MANIFEST, config.BUNDLE = self.saved
        shutil.rmtree(self.dir, ignore_errors=True)


BODY = ("Notification No. 41/2026 dated 1st April, 2026. In exercise of the powers conferred by section 197A the Central Government "
        "specifies the rate of two per cent. Contact the officer at officer.name@example.com or 98196 79289 for queries.")


class BuildTests(unittest.TestCase):
    def setUp(self):
        self.r = Repo()
        self.r.add("n41", "Notification No. 41/2026 dated 1st April, 2026", BODY)

    def tearDown(self):
        self.r.close()

    def test_first_build_publishes_a_signed_complete_version(self):
        res = self.r.build()
        self.assertTrue(res["published"])
        self.assertEqual(build.validate(None, config.BUNDLE, self.r.pub), [])
        latest = build.latest(config.BUNDLE)
        self.assertEqual((latest["version"], latest["seq"]), ("2026-12-10.1", 1))
        man = build.load_version(latest["version"], config.BUNDLE)
        self.assertEqual(man["counts"]["documents"], 1)
        shard = build.read_shard(config.BUNDLE / man["documents"][0]["shard"])
        text = " ".join(t for _, t in shard["pages"])
        self.assertIn("section 197A", text)                              # law text kept
        self.assertNotIn("officer.name@example.com", text)               # contacts masked (law mode)
        self.assertNotIn("98196 79289", text)
        summ = json.loads((config.BUNDLE / man["documents"][0]["summary"]).read_text())
        self.assertEqual(summ["provenance"]["sha256"], self.r.docs[0]["sha256"])
        self.assertEqual(summ["jurisdiction"], "India: Union")
        self.assertIn("Notification", summ["summary"])

    def test_new_source_makes_a_new_version_and_reuses_unchanged_files(self):
        self.r.build()
        before = self.r.files()
        self.r.add("c7", "Circular No. 7/2026 dated 2nd May, 2026", "Circular on section 194-I. The rate is ten per cent for land and building.")
        res = self.r.build()
        self.assertTrue(res["published"])
        self.assertEqual(res["version"], "2026-12-10.2")
        self.assertEqual(res["changes"]["added"], ["c7"])
        after = self.r.files()
        for rel, data in before.items():
            if rel.startswith(("shards/", "summaries/", "versions/")):
                self.assertEqual(after.get(rel), data, f"{rel} changed")      # nothing already published is rewritten
        self.assertEqual(build.validate("2026-12-10.1", config.BUNDLE, self.r.pub), [])   # the old version is still complete

    def test_amended_source_is_reported_as_changed(self):
        self.r.build()
        self.r.add("n41", "Notification No. 41/2026 dated 1st April, 2026", BODY + " Amended: the rate is now one per cent.")
        res = self.r.build()
        self.assertEqual(res["changes"]["changed"], ["n41"])
        man = build.load_version(res["version"], config.BUNDLE)
        text = " ".join(t for _, t in build.read_shard(config.BUNDLE / man["documents"][0]["shard"])["pages"])
        self.assertIn("one per cent", text)

    def test_duplicate_bytes_share_one_shard_and_same_path_is_one_entry(self):
        rec = self.r.docs[0]
        dup = dict(rec, document_id="n41-copy", path="archive/colab-v2.2/02_raw/n41.html")
        (self.r.dir / dup["path"]).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(self.r.dir / rec["path"], self.r.dir / dup["path"])
        self.r.docs += [dup, dict(rec)]                                   # a second path with the same bytes, and the same record twice
        self.r.write()
        res = self.r.build()
        man = build.load_version(res["version"], config.BUNDLE)
        self.assertEqual(len(man["documents"]), 2)
        self.assertEqual(len({d["shard"] for d in man["documents"]}), 1)
        self.assertEqual(len(list((config.BUNDLE / "shards").rglob("*.json.gz"))), 1)

    def test_withheld_and_unpermitted_documents_are_not_published(self):
        self.r.add("dgtr", "DGTR interested-party list", "Contact list", public_withheld={"reason": "contact details"})
        self.r.add("blog", "A private website copy", "Copy", collection_permission="secondary_copy_robots_allowed")
        self.r.add("pend", "Pending notice", "Pending", status="pending_identity_verification")
        res = self.r.build()
        man = build.load_version(res["version"], config.BUNDLE)
        self.assertEqual([d["document_id"] for d in man["documents"]], ["n41"])
        self.assertEqual(sum(man["counts"]["withheld"].values()), 3)

    def test_interrupted_build_leaves_the_previous_version_live_and_nothing_behind(self):
        self.r.build()
        before = self.r.files()
        self.r.add("c7", "Circular No. 7/2026 dated 2nd May, 2026", "Circular text about section 194-I and rent.")
        for phase in ("shards", "tables", "version"):
            with self.assertRaises(build.BuildError):
                self.r.build(fail_after=phase)
            self.assertEqual(self.r.files(), before, f"files left behind after an interruption at {phase}")
            self.assertEqual(build.latest(config.BUNDLE)["version"], "2026-12-10.1")
        self.assertTrue(self.r.build()["published"])                      # and the next run completes normally

    def test_missing_signing_key_publishes_nothing(self):
        self.r.build()
        before = self.r.files()
        self.r.add("c7", "Circular No. 7/2026 dated 2nd May, 2026", "Circular text.")
        import os
        env = {k: os.environ.pop(k) for k in ("EXHIBIT_LAW_SIGNING_KEY", "EXHIBIT_LAW_SIGNING_KEY_FILE") if k in os.environ}
        try:
            with self.assertRaises(sign.SigningKeyMissing):
                build.build(root=config.BUNDLE, public_pem=self.r.pub, log=lambda *_: None, as_of="2026-12-10")
        finally:
            os.environ.update(env)
        self.assertEqual(self.r.files(), before)

    def test_bad_signature_and_tampering_are_detected(self):
        self.r.build()
        self.assertEqual(build.validate(None, config.BUNDLE, self.r.pub), [])
        _, other_pub = sign.new_key()
        self.assertTrue(any("signature" in p for p in build.validate(None, config.BUNDLE, other_pub)))    # signed by someone else
        lp = config.BUNDLE / "latest.json"
        good = lp.read_bytes()
        lp.write_bytes(good.replace(b'"seq": 1', b'"seq": 9'))
        self.assertIn("latest.json signature does not verify", build.validate(None, config.BUNDLE, self.r.pub))
        lp.write_bytes(good)
        man = build.load_version("2026-12-10.1", config.BUNDLE)
        shard = config.BUNDLE / man["documents"][0]["shard"]
        shard.write_bytes(build.gz(b'{"pages": [[1, "the rate is zero"]]}'))
        self.assertTrue(any(p.startswith("hash differs") for p in build.validate(None, config.BUNDLE, self.r.pub)))

    def test_rollback_points_latest_back_with_a_higher_sequence(self):
        self.r.build()
        self.r.add("c7", "Circular No. 7/2026 dated 2nd May, 2026", "Circular text about rent.")
        self.r.build()
        res = build.rollback("2026-12-10.1", config.BUNDLE, self.r.priv, self.r.pub)
        latest = build.latest(config.BUNDLE)
        self.assertEqual((latest["version"], latest["seq"], latest["rollback_of"]), ("2026-12-10.1", 3, "2026-12-10.2"))
        self.assertEqual(res["seq"], 3)
        self.assertEqual(build.validate(None, config.BUNDLE, self.r.pub), [])
        with self.assertRaises(build.BuildError):
            build.rollback("2026-01-01.1", config.BUNDLE, self.r.priv, self.r.pub)   # cannot roll back to a version that does not exist

    def test_race_second_writer_is_refused(self):
        config.WORK.mkdir(parents=True, exist_ok=True)
        with open(config.WORK / "writer.lock", "w") as held:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)                 # the other job (hourly ingest or daily refresh) is writing
            with self.assertRaises(build.BuildError):
                self.r.build()
        self.assertFalse((config.BUNDLE / "latest.json").exists())
        self.assertTrue(self.r.build()["published"])

    def test_output_is_byte_identical_and_a_rebuild_publishes_nothing(self):
        self.r.build()
        first = self.r.files()
        res = self.r.build()
        self.assertFalse(res["published"])
        self.assertEqual(self.r.files(), first)
        # a fresh build of the same sources elsewhere gives the same content files byte for byte
        other = Path(tempfile.mkdtemp(prefix="lawkit-test-b-"))
        try:
            build.build(root=other, private_pem=self.r.priv, public_pem=self.r.pub, log=lambda *_: None, as_of="2026-12-10")
            content = lambda root: {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*")     # noqa: E731
                                    if p.is_file() and p.relative_to(root).parts[0] in ("shards", "summaries", "tables")}
            self.assertEqual(content(config.BUNDLE), content(other))
            a = build.load_version("2026-12-10.1", config.BUNDLE)
            b = build.load_version("2026-12-10.1", other)
            self.assertEqual(a["content_id"], b["content_id"])
        finally:
            shutil.rmtree(other, ignore_errors=True)

    def test_new_day_with_same_law_is_a_new_version(self):
        self.r.build()
        res = self.r.build(as_of="2026-12-11")
        self.assertTrue(res["published"])
        self.assertEqual(res["version"], "2026-12-11.1")
        self.assertEqual(build.latest(config.BUNDLE)["as_of"], "2026-12-11")

    def test_prune_keeps_every_retained_version_complete(self):
        self.r.build()
        self.r.add("c7", "Circular No. 7/2026 dated 2nd May, 2026", "Circular text.")
        self.r.build()
        self.r.add("n41", "Notification No. 41/2026 dated 1st April, 2026", BODY + " amended")
        self.r.build()
        removed = build.prune(2, config.BUNDLE)
        self.assertGreater(removed, 0)
        self.assertFalse((config.BUNDLE / "versions" / "2026-12-10.1.json").exists())
        for v in ("2026-12-10.2", "2026-12-10.3"):
            self.assertEqual(build.validate(v, config.BUNDLE, self.r.pub), [])


if __name__ == "__main__":
    unittest.main()
