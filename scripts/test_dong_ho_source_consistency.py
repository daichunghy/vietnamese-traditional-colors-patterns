"""Regression checks for previously contradicted Đông Hồ pigment labels."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DongHoSourceConsistency(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guide = (ROOT / "groups/dong-ho.md").read_text(encoding="utf-8")
        cls.poster = (ROOT / "examples/dong-ho-poster.html").read_text(encoding="utf-8")
        cls.colors = json.loads(
            (ROOT / "tokens/groups/dong-ho.json").read_text(encoding="utf-8")
        )["color"]

    def test_named_red_and_yellow_materials_agree_with_tokens(self):
        for key in ("do-son", "vang-nghe"):
            with self.subTest(key=key):
                metadata = self.colors[key]["$extensions"]
                row = next(
                    line for line in self.guide.splitlines()
                    if line.startswith("| " + metadata["vn.name_vi"] + " |")
                )
                self.assertIn(metadata["vn.origin"].rstrip("."), row)

    def test_legacy_yellow_identifier_does_not_restore_old_display_label(self):
        label = self.colors["vang-nghe"]["$extensions"]["vn.name_vi"]
        self.assertIn(label, self.poster)
        for surface in (self.guide, self.poster):
            self.assertNotIn("vàng nghệ", surface.casefold())
            self.assertNotIn("turmeric yellow", surface.casefold())

    def test_earth_yellow_and_hex_values_remain_unverified(self):
        earth = self.colors["vang-dat"]["$extensions"]
        self.assertEqual(earth["vn.origin_status"], "unverified")
        self.assertEqual(earth["vn.origin_source_ids"], [])
        for key, token in self.colors.items():
            with self.subTest(key=key):
                self.assertEqual(token["$extensions"]["vn.source"], "unverified")
                self.assertEqual(token["$extensions"]["vn.source_urls"], [])
