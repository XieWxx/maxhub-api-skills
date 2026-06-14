#!/usr/bin/env python3
"""验证所有 SKILL.md 文件结构完整"""
import re, os, sys

base = "/Users/mac/Ai学习/skill/maxhub-skills"
errors = []
ok = []

for d in sorted(os.listdir(base)):
    if not d.startswith("maxhub-"):
        continue
    md = os.path.join(base, d, "SKILL.md")
    if not os.path.exists(md):
        errors.append(f"{d}: SKILL.md 不存在")
        continue
    with open(md, encoding="utf-8") as f:
        c = f.read()
    if not c.startswith("---"):
        errors.append(f"{d}: 缺少 frontmatter 起始")
        continue
    fm_end = c.find("---", 3)
    if fm_end < 0:
        errors.append(f"{d}: frontmatter 未闭合")
        continue
    fm = c[3:fm_end]
    name_m = re.search(r"^name:\s*(\S+)", fm, re.M)
    if not name_m:
        errors.append(f"{d}: 缺少 name 字段")
        continue
    if not re.search(r"^description:", fm, re.M):
        errors.append(f"{d}: 缺少 description")
        continue
    h1 = re.search(r"^# .+", c[fm_end:], re.M)
    if not h1:
        errors.append(f"{d}: 缺少 H1 标题")
        continue
    ok.append(f"{d} (name={name_m.group(1)}, {len(c)} 字符)")

print(f"✅ 通过验证: {len(ok)} 个")
for o in ok:
    print(f"  - {o}")
print(f"\n❌ 错误: {len(errors)} 个")
for e in errors:
    print(f"  - {e}")
sys.exit(0 if not errors else 1)