"""离线回归测试。仅修改临时副本，不请求 MaxHub。"""
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path

import validate


class ValidationTests(unittest.TestCase):
    def setUp(self):
        validate.results.clear()
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)

    def rejects(self, platform, file, original, broken, expected):
        source = validate.ROOT / ("maxhub-" + platform + "-search")
        skill = shutil.copytree(source, self.root / source.name)
        path = skill / file
        text = path.read_text()
        self.assertIn(original, text)
        path.write_text(text.replace(original, broken, 1))
        validate.check_entrypoint(skill)
        validate.check_listing(skill)
        validate.check_slug(skill)
        validate.check_auth(skill)
        validate.check_routing(skill)
        errors = [r["message"] for r in validate.results if r["level"] == validate.FAIL]
        self.assertTrue(any(expected in msg for msg in errors), errors)

    def test_mcp_configuration(self):
        expected = {"servers": {"maxhub": {
            "transport": "streamableHttp",
            "url": "https://www.aconfig.cn/mcp",
            "headers": {"x-api-key": "$YOUR_API_KEY"},
        }}}
        example = validate.ROOT / "mcp.example.json"
        self.assertEqual(json.loads(example.read_text(), object_pairs_hook=validate._dup_hook), expected)
        for path in [validate.ROOT / "README.md", *validate.ROOT.glob("maxhub-*/GUIDE.md")]:
            with self.subTest(path=path):
                section = path.read_text().split("### MCP 连接\n", 1)[-1].split("\n### ", 1)[0]
                blocks = re.findall(r"```json[^\n]*\n(.*?)\n```", section, re.S)
                self.assertEqual(len(blocks), 1)
                self.assertEqual(json.loads(blocks[0], object_pairs_hook=validate._dup_hook), expected)

    def test_mismatched_identifiers(self):
        for field in ("name", "slug"):
            with self.subTest(field=field):
                self.rejects("wechat-mp" if field == "name" else "wechat-channels", "SKILL.md",
                             f"\n{field}: maxhub-", f"\n{field}: other-", "技能标识应为")

    def test_missing_display_name_en(self):
        self.rejects("wechat-mp", "SKILL.md", "display_name_en:", "name_en:", "display_name_en")

    def test_published_names(self):
        directory = (validate.ROOT / "README.md").read_text()
        names = set()
        for folder in validate.SKILL_DIRS:
            with self.subTest(skill=folder.name):
                fm, _ = validate.parse_frontmatter(folder / "SKILL.md")
                zh, en = fm["display_name"], fm["display_name_en"]
                self.assertRegex(zh, r"^(?![Mm]ax[Hh]ub).+ · .+分析$")
                self.assertRegex(en, r"^MaxHub .+ · .+ Analysis$")
                self.assertEqual(zh, fm["displayName"])
                for name in (zh, en):
                    self.assertNotIn(name, names)
                    names.add(name)
                for file in ("SKILL.md", "README.md", "GUIDE.md"):
                    title = re.search(r"^# (.+)$", (folder / file).read_text(), re.M)
                    self.assertEqual(title[1], zh + (" · 执行指南" if file == "GUIDE.md" else ""))
                row = next(line for line in directory.splitlines() if f"[{zh}]" in line)
                self.assertIn(f"/{folder.name}) | {en} | `{fm['name']}` |", row)

    def test_inconsistent_version(self):
        fm, _ = validate.parse_frontmatter(validate.ROOT / "maxhub-wechat-mp-search" / "SKILL.md")
        cur = fm["version"]
        self.rejects("wechat-mp", "SKILL.md", f"version: {cur}", "version: 9.9.9", "metadata.version")

    def test_missing_guide_link(self):
        self.rejects("wechat-mp", "SKILL.md", "(GUIDE.md)", "(missing.md)", "入口")

    def test_public_copy(self):
        for folder in validate.SKILL_DIRS:
            for file in ("SKILL.md", "README.md"):
                with self.subTest(skill=folder.name, file=file):
                    text = (folder / file).read_text()
                    body = text.split("---\n", 2)[-1] if file == "SKILL.md" else text
                    self.assertNotRegex(body, r"(?i)https?://|API|MCP|curl|高风险平台警告")
                    self.assertIn("可以这样问", body)

    def test_missing_auth(self):
        self.rejects("wechat-mp", "GUIDE.md", "Authorization: Bearer ${MAXHUB_API_KEY:?",
                     "$undefined", "鉴权")

    def test_duplicate_trigger(self):
        self.rejects("tiktok", "references/recipes/_index.md", '"账号视频分析"', '"视频分析"', "触发词")

    def test_wrong_index_destination(self):
        self.rejects("xiaohongshu", "references/recipes/_index.md",
                     '"笔记看作者主页" | 2 | 2 | recipes/note.md',
                     '"笔记看作者主页" | 2 | 2 | recipes/user.md', "索引与定义不符")

    def test_unlisted_step(self):
        self.rejects("douyin", "references/recipes/video.md",
                     "1. `get_video`", "1. `unknown_step`", "未知步骤")

    def test_unlisted_numeric_step(self):
        self.rejects("weibo", "references/recipes/post.md",
                     "| 2 | app_fetch_status_reposts |", "| 2 | unknown_step |", "未知步骤")

    def test_duplicate_numeric_step(self):
        self.rejects("weibo", "references/recipes/post.md",
                     "| 2 | app_fetch_status_reposts |", "| 2 | app_fetch_status_detail |", "重复调用")

    def test_raw_search_result(self):
        self.rejects("wechat-mp", "references/recipes/search.md", "raw=false", "raw=true", "精简字段")

    def test_share_url_projection(self):
        self.rejects("wechat-channels", "references/recipes/channels.md",
                     "get_share_url | `object_id=$s1.object_id, raw=false",
                     "get_share_url | `object_id=$s1.object_id", "精简字段")

    def test_wrong_domain(self):
        self.rejects("wechat-mp", "references/recipes/search.md", "mp.md#get_mp_profile",
                     "search.md#get_mp_profile", "无效引用")

    def test_ignored_comment_id(self):
        self.rejects("wechat-mp", "references/recipes/mp.md", "$inputs.content_id ?? ", "", "接力字段")

    def test_wrong_handoff(self):
        self.rejects("wechat-channels", "references/recipes/_index.md",
                     "`profile_with_collections` (主页+合集)", "`video_with_author` (视频+作者主页)", "接力字段")

    def test_duplicate_paid_step(self):
        self.rejects("wechat-mp", "references/recipes/mp.md", "| s2 | get_article_stats |",
                     "| s2 | get_article |", "重复调用")


if __name__ == "__main__":
    unittest.main()
