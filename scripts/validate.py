#!/usr/bin/env python3
"""
MaxHub V2 薄壳动态发现 Skill 仓库一致性校验脚本。

用法:
  python scripts/validate.py            # 仅 FAIL 阻断
  python scripts/validate.py --strict   # WARN 也视为失败
  python scripts/validate.py --json     # 输出机器可读结果
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIRS = sorted(d for d in ROOT.iterdir() if d.is_dir() and d.name.startswith("maxhub-"))
LISTING_FIELDS = ("version", "display_name", "display_name_en", "description_zh", "description_en")

# 精简版结构：每个技能只保留 SKILL.md + _meta.json
REQUIRED_FILES = ("SKILL.md", "_meta.json")
# 合规文件已上移到仓库根目录，统一由根级文件约束
ROOT_COMPLIANCE_DOCS = ("COMPLIANCE_GATE.md", "COMPLIANCE_CHECKLIST.md", "DATA_USAGE_POLICY.md")
# 平台对英文展示名的上限
DISPLAY_NAME_EN_LIMIT = 60

FAIL, WARN = "FAIL", "WARN"
results = []

FORBIDDEN_TERMS = re.compile(r"TikHub|EveryInfra|双上游|自动容灾|主备切换", re.I)
LEGACY_V1_PATH = re.compile(r"/api/v1/[a-zA-Z0-9_/-]+")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)\)")


def add(level, skill, check, msg):
    results.append({"level": level, "skill": skill, "check": check, "message": msg})


class UniqueKeyLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=deep)
            if key in seen:
                raise yaml.constructor.ConstructorError(
                    None, None, f"duplicate key '{key}'", key_node.start_mark
                )
            seen.add(key)
        return super().construct_mapping(node, deep)


def _dup_hook(pairs):
    keys = [k for k, _ in pairs]
    dup = {k for k in keys if keys.count(k) > 1}
    if dup:
        raise ValueError(f"duplicate keys: {dup}")
    return dict(pairs)


def parse_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        return {}, text
    return (yaml.safe_load(m.group(1)) or {}), text


def check_yaml(skill: Path):
    for p in skill.rglob("*.yaml"):
        try:
            yaml.load(p.read_text(encoding="utf-8"), Loader=UniqueKeyLoader)
        except Exception as e:
            add(FAIL, skill.name, "yaml", f"{p.relative_to(skill)}: {e}")
    for p in skill.rglob("*.json"):
        try:
            json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=_dup_hook)
        except Exception as e:
            add(FAIL, skill.name, "yaml", f"{p.relative_to(skill)}: {e}")


def check_listing(skill: Path):
    skill_md = skill / "SKILL.md"
    if not skill_md.exists():
        add(FAIL, skill.name, "listing", "缺少 SKILL.md")
        return
    fm, _ = parse_frontmatter(skill_md)
    for field in ("slug", "name", "displayName", *LISTING_FIELDS):
        if not str(fm.get(field) or "").strip():
            add(FAIL, skill.name, "listing", f"SKILL.md frontmatter 缺少 {field}")


def check_slug_and_version(skill: Path):
    fm, _ = parse_frontmatter(skill / "SKILL.md")
    meta_path = skill / "_meta.json"
    if not meta_path.exists():
        add(FAIL, skill.name, "version", "缺少 _meta.json")
        return
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    if fm.get("slug") != skill.name or fm.get("name") != skill.name or meta.get("slug") != skill.name:
        add(FAIL, skill.name, "slug", "目录名、SKILL.md slug/name 与 _meta.json slug 不一致")
    ver_fm = str(fm.get("version") or "")
    ver_meta = str(meta.get("version") or "")
    ver_nested = str((fm.get("metadata") or {}).get("version") or "")
    if not ver_fm or ver_fm != ver_meta or (ver_nested and ver_nested != ver_fm):
        add(FAIL, skill.name, "version", f"版本不一致: SKILL={ver_fm}, _meta={ver_meta}, metadata={ver_nested}")


def check_entrypoint(skill: Path):
    for required in REQUIRED_FILES:
        if not (skill / required).exists():
            add(FAIL, skill.name, "entrypoint", f"缺少必需文件 {required}")


def check_root_compliance():
    for doc in ROOT_COMPLIANCE_DOCS:
        if not (ROOT / doc).exists():
            add(FAIL, "_root", "compliance", f"根目录缺少合规文件 {doc}")


def check_naming(skill: Path):
    fm, _ = parse_frontmatter(skill / "SKILL.md")
    en = str(fm.get("display_name_en") or "")
    if len(en) > DISPLAY_NAME_EN_LIMIT:
        add(FAIL, skill.name, "naming", f"display_name_en 长度 {len(en)} 超过 {DISPLAY_NAME_EN_LIMIT} 字符上限")


def check_links(skill: Path):
    p = skill / "SKILL.md"
    if not p.exists():
        return
    text = p.read_text(encoding="utf-8")
    for match in MD_LINK_RE.finditer(text):
        target = match.group(1).strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if not (skill / target).exists():
            add(FAIL, skill.name, "links", f"SKILL.md 存在断链: {target}")


def check_v2_thin_shell(skill: Path):
    if (skill / "references" / "endpoints_whitelist.yaml").exists():
        add(FAIL, skill.name, "v2_thin_shell", "不应残留旧版静态 endpoints_whitelist.yaml")
    entry = skill / "SKILL.md"
    if entry.exists():
        etext = entry.read_text(encoding="utf-8")
        if "maxhub_list_endpoints" not in etext:
            add(FAIL, skill.name, "v2_thin_shell", "SKILL.md 缺少 MCP 动态发现指令 maxhub_list_endpoints")
        if "/api/maxhub/v2/catalog" not in etext:
            add(FAIL, skill.name, "v2_thin_shell", "SKILL.md 缺少 V2 公开目录地址 /api/maxhub/v2/catalog")
    for p in skill.rglob("*.md"):
        txt = p.read_text(encoding="utf-8")
        if LEGACY_V1_PATH.search(txt):
            add(FAIL, skill.name, "v2_thin_shell", f"{p.relative_to(skill)} 存在硬编码旧路径 /api/v1/*")
        if FORBIDDEN_TERMS.search(txt):
            add(FAIL, skill.name, "v2_thin_shell", f"{p.relative_to(skill)} 存在禁止对外泄露的内部词汇")


CHECKS = {
    "yaml": check_yaml,
    "listing": check_listing,
    "naming": check_naming,
    "version": check_slug_and_version,
    "entrypoint": check_entrypoint,
    "links": check_links,
    "v2_thin_shell": check_v2_thin_shell,
}


def check_root_registry():
    skills_json = ROOT / "skills.json"
    if not skills_json.exists():
        add(FAIL, "_root", "version", "缺少根目录 skills.json")
        return
    data = json.loads(skills_json.read_text(encoding="utf-8"))
    listed = {item["slug"]: item for item in data.get("skills", [])}
    actual = {d.name for d in SKILL_DIRS}
    if set(listed) != actual:
        add(FAIL, "_root", "slug", f"skills.json 与目录不一致: diff={sorted(set(listed) ^ actual)}")
    for d in SKILL_DIRS:
        meta = json.loads((d / "_meta.json").read_text(encoding="utf-8"))
        if d.name in listed and str(listed[d.name].get("version")) != str(meta.get("version")):
            add(FAIL, d.name, "version", "skills.json 与 _meta.json 版本不一致")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--only", default="")
    args = parser.parse_args()

    selected = [k for k in args.only.split(",") if k] if args.only else list(CHECKS)
    results.clear()
    for skill in SKILL_DIRS:
        for name in selected:
            if name in CHECKS:
                CHECKS[name](skill)
    if not args.only or "version" in selected or "slug" in selected:
        check_root_registry()
    if not args.only or "entrypoint" in selected:
        check_root_compliance()

    fails = [r for r in results if r["level"] == FAIL]
    warns = [r for r in results if r["level"] == WARN]
    if args.json:
        print(json.dumps({"total_skills": len(SKILL_DIRS), "fails": len(fails), "warns": len(warns), "results": results}, ensure_ascii=False, indent=2))
    else:
        for r in results:
            print(f"[{r['level']}] {r['skill']} ({r['check']}): {r['message']}")
        print(f"V2 薄壳校验完成：{len(SKILL_DIRS)} 个 Skill，FAIL={len(fails)}，WARN={len(warns)}")

    if fails or (args.strict and warns):
        sys.exit(1)


if __name__ == "__main__":
    main()
