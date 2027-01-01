"""同步根目录 skills.json 清单（V2 薄壳技能，每个技能仅含 SKILL.md 与 _meta.json）。"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPO_URL = "https://github.com/XieWxx/maxhub-api-skills"


def render_skills_json(skill_dirs: list[Path]) -> str:
    """根据各技能 _meta.json 生成统一的清单内容。"""
    entries = []
    for folder in skill_dirs:
        meta = json.loads((folder / "_meta.json").read_text(encoding="utf-8"))
        entries.append(
            {
                "name": folder.name,
                "slug": folder.name,
                "version": str(meta["version"]),
                "homepage": f"{REPO_URL}/tree/main/{folder.name}",
                "directory": folder.name,
            }
        )
    payload = {"total": len(entries), "skills": entries, "repository": REPO_URL}
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="仅检查清单是否最新，不写入")
    parser.add_argument("--only", help="例如 maxhub-xiaohongshu-search；指定时跳过根清单同步")
    args = parser.parse_args()

    skill_dirs = sorted(d for d in ROOT.glob("maxhub-*") if d.is_dir())
    if args.only:
        return

    reg_dest = ROOT / "skills.json"
    reg_data = render_skills_json(skill_dirs)
    if not reg_dest.exists() or reg_dest.read_text(encoding="utf-8") != reg_data:
        if args.check:
            raise SystemExit("请运行 scripts/sync_skills.py 同步 skills.json")
        reg_dest.write_text(reg_data, encoding="utf-8")


if __name__ == "__main__":
    main()
