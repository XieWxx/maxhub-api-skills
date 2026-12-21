"""Sync the quick reference, UI and optional direct client into standalone skills."""
import argparse
import csv
import json
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent


def routes(skill):
    with (HERE / "routes.tsv").open(encoding="utf-8") as stream:
        return [r for r in csv.DictReader(stream, delimiter="\t")
                if skill.name == "maxhub-" + r["platform"] + "-search"]


def artifacts(skill):
    rows = []
    for route in routes(skill):
        steps = " → ".join(f"`{e}`" for e in route["endpoints"].split())
        rows.append(f"| {route['goal']} | {steps} | {route['decision']} |")
    if len(rows) != 3:
        raise ValueError(f"{skill.name}: 请为三个首页问题提供查询计划")
    intro = (HERE / "quickstart.md").read_text().replace("{{routes}}", "\n".join(rows))
    guide = (skill / "GUIDE.md").read_text()
    head, start, rest = guide.partition("## 执行入口")
    _, end, tail = rest.partition("## 0. 能力速览")
    if not start or not end:
        raise ValueError("找不到执行入口或能力速览")
    yield "GUIDE.md", head + intro + "\n" + end + tail
    _, header, body = (skill / "SKILL.md").read_text().split("---\n", 2)
    fm = yaml.safe_load(header)
    description = fm["description_zh"].split("。")[0] + "。"
    if len(description) < 25:
        description = fm["description_zh"][:64]
    question = body.split("## 可以这样问")[1].strip().splitlines()[0].removeprefix("- ")
    fields = dict(display_name=fm["display_name"], short_description=description,
                  default_prompt=f"请使用 ${fm['name']}，{question}")
    yield "agents/openai.yaml", "interface:\n" + "".join(
        f"  {key}: {json.dumps(value, ensure_ascii=False)}\n" for key, value in fields.items())
    yield "scripts/request.py", (HERE / "request.py").read_text()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--only", help="例如 maxhub-xiaohongshu-search")
    args = parser.parse_args()
    for folder in sorted(HERE.parent.glob("maxhub-*")):
        if args.only and args.only != folder.name:
            continue
        for name, data in artifacts(folder):
            dest = folder / name
            if dest.exists() and dest.read_text() == data:
                continue
            if args.check:
                raise SystemExit(f"请运行 scripts/sync_skills.py 同步 {dest}")
            dest.parent.mkdir(exist_ok=True)
            dest.write_text(data, encoding="utf-8")
