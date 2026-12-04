"""Exercise the asset validator against real palette exports and controlled edits."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
PALETTE = "tokens/vietnam-traditional.gpl"


class PaletteParityTests(unittest.TestCase):
    def run_validator(self, replacements=()):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            for folder in ("tokens", "scripts", "assets", "patterns", "examples", "groups", "research"):
                shutil.copytree(ROOT / folder, repo / folder)
            palette = repo / PALETTE
            contents = palette.read_text(encoding="utf-8")
            for before, after in replacements:
                self.assertEqual(contents.count(before), 1)
                contents = contents.replace(before, after)
            palette.write_text(contents, encoding="utf-8")
            return subprocess.run(
                [sys.executable, "scripts/validate_tokens.py"], cwd=repo,
                capture_output=True, text=True, check=False,
            )

    def check_rejected(self, replacements, *messages):
        result = self.run_validator(replacements)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        for message in messages:
            self.assertIn(message, result.stdout)

    def test_existing_palette_passes(self):
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_magic_header_cannot_start_with_a_space(self):
        self.check_rejected(
            [("GIMP Palette\n", " GIMP Palette\n")],
            "missing GIMP Palette header",
        )

    def test_columns_must_be_numeric(self):
        self.check_rejected(
            [("Columns: 7\n", "Columns: seven\n")],
            "expected a Columns value between 0 and 255",
        )

    def test_columns_above_format_limit(self):
        self.check_rejected(
            [("Columns: 7\n", "Columns: 256\n")],
            "expected a Columns value between 0 and 255",
        )

    def test_columns_metadata_is_optional(self):
        result = self.run_validator([("Columns: 7\n", "")])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_zero_columns_allow_fluid_layout(self):
        result = self.run_validator([("Columns: 7\n", "Columns: 0\n")])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_empty_separator_line_is_allowed(self):
        result = self.run_validator([("Columns: 7\n#\n", "Columns: 7\n\n")])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_indented_comment_would_be_loaded_as_a_swatch(self):
        self.check_rejected(
            [("Columns: 7\n#\n", "Columns: 7\n  #\n")],
            ".gpl:4: expected RGB components and a token key",
        )

    def test_whitespace_only_row_would_be_loaded_as_a_swatch(self):
        self.check_rejected(
            [("Columns: 7\n#\n", "Columns: 7\n \t \n")],
            ".gpl:4: expected RGB components and a token key",
        )

    def test_nonbreaking_space_does_not_separate_rgb_components(self):
        self.check_rejected(
            [("177  39  45\tdong-ho-do-son", "177\u00a039 45\tdong-ho-do-son")],
            ".gpl:5: expected RGB components and a token key",
        )

    def test_nonbreaking_space_does_not_separate_rgb_from_token_key(self):
        self.check_rejected(
            [("45\tdong-ho-do-son", "45\u00a0dong-ho-do-son")],
            ".gpl:5: expected RGB components and a token key",
        )

    def test_wrong_vietnamese_label_with_correct_rgb_and_id(self):
        self.check_rejected(
            [("dong-ho-do-son Đỏ son", "dong-ho-do-son Đỏ gạch")],
            "dong-ho-do-son: Vietnamese label 'Đỏ gạch' differs from token 'Đỏ son'",
        )

    def test_missing_vietnamese_label_with_correct_rgb_and_id(self):
        self.check_rejected(
            [("dong-ho-do-son Đỏ son", "dong-ho-do-son")],
            "dong-ho-do-son: Vietnamese label '' differs from token 'Đỏ son'",
        )

    def test_canonically_equivalent_vietnamese_accents_are_allowed(self):
        result = self.run_validator([("dong-ho-do-son Đỏ son", "dong-ho-do-son Đo\u0309 son")])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_wrong_rgb_without_changing_row_count(self):
        self.check_rejected(
            [("177  39  45\tdong-ho-do-son", "178  39  45\tdong-ho-do-son")],
            "dong-ho-do-son: RGB #B2272D differs from token #B1272D",
        )

    def test_duplicate_id_does_not_hide_missing_entry(self):
        self.check_rejected(
            [("\tdong-ho-vang-nghe ", "\tdong-ho-do-son ")],
            "duplicate entry dong-ho-do-son", "missing entry dong-ho-vang-nghe",
        )

    def test_unrecognized_id(self):
        self.check_rejected(
            [("\tdong-ho-do-son ", "\tdong-ho-not-a-token ")],
            "unknown entry dong-ho-not-a-token", "missing entry dong-ho-do-son",
        )

    def test_out_of_range_rgb(self):
        self.check_rejected(
            [("177  39  45\tdong-ho-do-son", "256  39  45\tdong-ho-do-son")],
            "RGB components must be between 0 and 255",
        )


if __name__ == "__main__":
    unittest.main()
