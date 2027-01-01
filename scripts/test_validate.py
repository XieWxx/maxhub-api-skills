"""Offline regression tests for V2 thin-shell skill validator."""
import json
import tempfile
import unittest
from pathlib import Path

import validate


class ValidateV2Tests(unittest.TestCase):
    def setUp(self):
        validate.results.clear()

    def test_repo_passes_strict_validation(self):
        self.assertGreaterEqual(len(validate.SKILL_DIRS), 18)
        for skill in validate.SKILL_DIRS:
            for fn in validate.CHECKS.values():
                fn(skill)
        validate.check_root_registry()
        validate.check_root_compliance()
        self.assertEqual(validate.results, [])

    def test_blocks_hardcoded_v1_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "maxhub-demo-search"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "Call maxhub_list_endpoints and /api/maxhub/v2/catalog, never /api/v1/douyin/web/fetch_one_video",
                encoding="utf-8",
            )
            validate.check_v2_thin_shell(skill)
            self.assertTrue(any("/api/v1/*" in r["message"] for r in validate.results))

    def test_blocks_forbidden_vendor_terms(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "maxhub-demo-search"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "maxhub_list_endpoints /api/maxhub/v2/catalog TikHub",
                encoding="utf-8",
            )
            validate.check_v2_thin_shell(skill)
            self.assertTrue(any("内部词汇" in r["message"] for r in validate.results))

    def test_blocks_overlong_display_name_en(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "maxhub-demo-search"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\ndisplay_name_en: " + "A" * 61 + "\n---\n", encoding="utf-8"
            )
            validate.check_naming(skill)
            self.assertTrue(any("超过 60 字符上限" in r["message"] for r in validate.results))

    def test_skills_json_matches_meta_versions(self):
        data = json.loads((validate.ROOT / "skills.json").read_text(encoding="utf-8"))
        self.assertEqual(data["total"], len(validate.SKILL_DIRS))
        for item in data["skills"]:
            self.assertEqual(item["version"], "2.0.0")


if __name__ == "__main__":
    unittest.main()
