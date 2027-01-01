"""Regression tests for keyed color exports using copies of the real assets."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TokenExportParityTests(unittest.TestCase):
    def run_validator(self, edit=lambda _: None):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            for folder in ("tokens", "scripts", "assets", "patterns", "examples", "groups", "research"):
                shutil.copytree(ROOT / folder, repo / folder)
            edit(repo)
            return subprocess.run(
                [sys.executable, "scripts/validate_tokens.py"], cwd=repo,
                capture_output=True, text=True, check=False,
            )

    @staticmethod
    def edit_json(repo, path, edit):
        file = repo / path
        data = json.loads(file.read_text(encoding="utf-8"))
        edit(data)
        file.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    @staticmethod
    def edit_css(repo, path, before, after):
        file = repo / path
        file.write_text(file.read_text(encoding="utf-8").replace(before, after, 1), encoding="utf-8")

    def reject(self, edit, message):
        result = self.run_validator(edit)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(message, result.stdout)

    def test_existing_exports_pass(self):
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_legacy_json_values_swapped_under_same_keys(self):
        def swap(data):
            colors = data["group"]["dong-ho"]
            a, b = "dong-ho-do-son", "dong-ho-vang-dat"
            colors[a], colors[b] = colors[b], colors[a]
        self.reject(lambda repo: self.edit_json(repo, "tokens/tokens.json", swap),
                    "legacy JSON dong-ho: dong-ho-do-son")

    def test_legacy_json_missing_group(self):
        self.reject(lambda repo: self.edit_json(repo, "tokens/tokens.json",
                    lambda data: data["group"].pop("gom")), "legacy JSON: missing group gom")

    def test_legacy_json_missing_file(self):
        self.reject(lambda repo: (repo / "tokens/tokens.json").unlink(),
                    "missing tokens/tokens.json")

    def test_legacy_css_wrong_color(self):
        self.reject(lambda repo: self.edit_css(repo, "tokens/tokens.css",
                    "--dong-ho-do-son: #B1272D;", "--dong-ho-do-son: #C7952B;"),
                    "legacy CSS: dong-ho-do-son")

    def test_group_css_duplicate_later_override(self):
        self.reject(lambda repo: self.edit_css(repo, "tokens/groups/dong-ho.css",
                    "}", "  --dong-ho-do-son: #B1272D;\n}"),
                    "duplicate CSS variable --dong-ho-do-son")

    def test_group_css_unexpected_key(self):
        self.reject(lambda repo: self.edit_css(repo, "tokens/groups/dong-ho.css",
                    "}", "  --dong-ho-unlisted: #B1272D;\n}"),
                    "unexpected key dong-ho-unlisted")

    def test_translucent_token_cannot_match_opaque_exports(self):
        self.reject(lambda repo: self.edit_json(repo, "tokens/groups/dong-ho.json",
                    lambda data: data["color"]["do-son"]["$value"].update(alpha=0.5)),
                    "opaque exports require alpha 1")


if __name__ == "__main__":
    unittest.main()
