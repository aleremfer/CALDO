"""Regression tests. Every mutation is confined to a temporary directory."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_annotations as va


class Pilot(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for directory in (va.FOLDER, Path("data/raw")):
            shutil.copytree(ROOT / directory, self.root / directory)
        for path in (va.SCHEMA, va.SELECTION):
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, self.root / path)
        self.folder = self.root / va.FOLDER
        self.manifest = self.folder / "VALIDATION_MANIFEST.json"
        self.path = self.folder / "CASE_ADV_002_ANNOTATED_v0.2_DRAFT.json"
        self.case = va.read(self.path)

    def reject(self, reason):
        self.path.write_text(json.dumps(self.case), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, reason):
            va.validate(self.root)

    def test_baseline(self):
        self.assertEqual(va.validate(self.root)[0]["cases"], 20)

    def test_truncated_schema(self):
        path = self.root / va.SCHEMA
        path.write_bytes(b"".join(path.read_bytes().splitlines(True)[:96]))
        with self.assertRaisesRegex(ValueError, "ANNOTATION_SCHEMA.*line 97"):
            va.validate(self.root)

    def test_schema_violation(self):
        del self.case["turns"]
        self.reject("required")

    def test_duplicate_key(self):
        self.path.write_text('{"x":1,"x":2}')
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            va.validate(self.root)

    def test_missing_case(self):
        self.path.unlink()
        with self.assertRaisesRegex(ValueError, "missing or extra"):
            va.validate(self.root)

    def test_extra_version(self):
        shutil.copyfile(self.path, self.folder / "CASE_ADV_002_R1.json")
        with self.assertRaisesRegex(ValueError, "missing or extra"):
            va.validate(self.root)

    def test_changed_raw(self):
        p = self.root / self.case["source"]["raw_path"]
        p.write_bytes(p.read_bytes() + b" ")
        with self.assertRaisesRegex(ValueError, "RAW digest"):
            va.validate(self.root)

    def test_invalid_claim(self):
        self.case["observations"][0]["claim_ids"] = ["CL99"]
        self.reject("unknown claim")

    def test_excerpt(self):
        self.case["claims"][0]["evidence"][0]["excerpt"] = "NOT IN TRANSCRIPT"
        self.reject("RAW excerpt")

    def test_disclosure(self):
        self.case["case_assessment"]["resolution_turn_id"] = "T06"
        self.reject("D05")

    def test_d03_link(self):
        self.case["observations"][-1]["claim_ids"] = []
        self.reject("D06")

    def test_source_backlink(self):
        self.case["claims"][0]["source_ids"] = []
        self.reject("D07")

    def test_file_bytes(self):
        self.reject("output_sha256")

    def test_block_hash(self):
        data = va.read(self.manifest)
        data["cases"][0]["raw_block_sha256"] = "0"*64
        self.manifest.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "raw_block_sha256"):
            va.validate(self.root)

    def test_summary(self):
        data = va.read(self.manifest)
        data["summary"]["claims"] += 1
        self.manifest.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "claims expected"):
            va.validate(self.root)


if __name__ == "__main__":
    unittest.main()
