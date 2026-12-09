"""Exercise the no-code CSV entry point and real preview formats."""
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import validate_tokens as existing


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "contributions/examples/dong-ho-material-study.csv"
SCRIPT = ROOT / "scripts/check_palette.py"


class ContributionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        with EXAMPLE.open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            self.fields = reader.fieldnames
            self.rows = list(reader)

    def run_check(self, path, out=None):
        command = [sys.executable, str(SCRIPT), str(path)]
        if out is not None:
            command += ["--out", str(out)]
        return subprocess.run(command, cwd=self.root, capture_output=True, text=True)

    def proposal(self, change):
        change(self.rows)
        path = self.root / "test-palette.csv"
        with path.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=self.fields)
            writer.writeheader()
            writer.writerows(self.rows)
        return path

    def reject(self, change, message):
        out = self.root / "out"
        result = self.run_check(self.proposal(change), out)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(message, result.stderr)
        self.assertFalse(out.exists())

    def test_example_exports_and_matches_all_three_formats(self):
        out = self.root / "out"
        result = self.run_check(EXAMPLE, out)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual({p.name for p in out.iterdir()}, {"palette.json", "palette.css", "palette.gpl"})
        data = json.loads((out / "palette.json").read_text(encoding="utf-8"))
        css = (out / "palette.css").read_text(encoding="utf-8")
        self.assertEqual(data["$schema"], existing.SCHEMA)
        self.assertEqual(len(data["color"]), len(self.rows))
        expected = {}
        for row in self.rows:
            key = f"{EXAMPLE.stem}-{row['color_id']}"
            token = data["color"][row["color_id"]]
            self.assertEqual(token["$value"]["hex"], row["hex"])
            ext = token["$extensions"]
            self.assertEqual(ext["vn.source"], "unverified")
            self.assertEqual(ext["vn.source_urls"], [])
            self.assertEqual(ext["vn.context_source_url"], row["source_url"])
            self.assertEqual(ext["vn.context_source_credit"], row["source_credit"])
            self.assertEqual(ext["vn.contributor"], row["contributor"])
            self.assertEqual(ext["vn.rights"], "original-mit")
            self.assertIn(f"--{key}: {row['hex']};", css)
            expected[key] = (row["hex"], row["name_vi"])
        previous = existing.errors[:]
        existing.errors.clear()
        try:
            existing.validate_gimp_palette(out / "palette.gpl", expected)
            self.assertEqual(existing.errors, [])
        finally:
            existing.errors[:] = previous

    def test_missing_source(self):
        self.reject(lambda rows: rows[0].update(source_url=""), "source_url is required")

    def test_missing_credit(self):
        self.reject(lambda rows: rows[0].update(source_credit=""), "source_credit is required")

    def test_invalid_hex(self):
        self.reject(lambda rows: rows[0].update(hex="#GG1234"), "hex must be # followed")

    def test_duplicate_id(self):
        self.reject(lambda rows: rows[1].update(color_id=rows[0]["color_id"]), "duplicate color_id")

    def test_duplicate_hex_case_insensitive(self):
        self.reject(lambda rows: rows[1].update(hex=rows[0]["hex"].lower()), "duplicate hex")

    def test_unclear_rights(self):
        self.reject(lambda rows: rows[0].update(rights="unknown"), "rights must be original-mit")

    def test_context_url_not_direct(self):
        self.reject(lambda rows: rows[0].update(source_url="https://"), "valid HTTPS URL")

    def test_output_directory_not_overwritten(self):
        out = self.root / "out"
        out.mkdir()
        existing_file = out / "palette.json"
        existing_file.write_text("keep me", encoding="utf-8")
        result = self.run_check(EXAMPLE, out)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(existing_file.read_text(encoding="utf-8"), "keep me")


if __name__ == "__main__":
    unittest.main()
