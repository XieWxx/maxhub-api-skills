"""Sync generated agents/openai.yaml and root skills.json for V2 thin-shell skills."""
import argparse
import json
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPO_URL = "https://github.com/XieWxx/maxhub-api-skills"


def render_openai_yaml(skill: Path) -> str:
    _, header, body = (skill / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)
    fm = yaml.safe_load(header)
    description = fm["description_zh"].split("。")[0] + "。"
    if len(description) < 25:
        description = fm["description_zh"][:64]
    question = body.split("## 可以这样问")[1].strip().splitlines()[0].removeprefix("- ")
    fields = dict(
        display_name=fm["display_name"],
        short_description=description,
        default_prompt=f"请使用 ${fm['name']}，{question}",
    )
    return "interface:\n" + "".join(
        f"  {key}: {json.dumps(value, ensure_ascii=False)}\n" for key, value in fields.items()
    )


def render_skills_json(skill_dirs: list[Path]) -> str:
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
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--only", help="例如 maxhub-xiaohongshu-search")
    args = parser.parse_args()

    skill_dirs = sorted(d for d in ROOT.glob("maxhub-*") if d.is_dir())
    targets = [d for d in skill_dirs if not args.only or d.name == args.only]

    for folder in targets:
        dest = folder / "agents" / "openai.yaml"
        data = render_openai_yaml(folder)
        if not dest.exists() or dest.read_text(encoding="utf-8") != data:
            if args.check:
                raise SystemExit(f"请运行 scripts/sync_skills.py 同步 {dest}")
            dest.parent.mkdir(exist_ok=True)
            dest.write_text(data, encoding="utf-8")

    if not args.only:
        reg_dest = ROOT / "skills.json"
        reg_data = render_skills_json(skill_dirs)
        if not reg_dest.exists() or reg_dest.read_text(encoding="utf-8") != reg_data:
            if args.check:
                raise SystemExit("请运行 scripts/sync_skills.py 同步 skills.json")
            reg_dest.write_text(reg_data, encoding="utf-8")


if __name__ == "__main__":
    main()
