#!/usr/bin/env python3
"""详细列出已扫描 skill 的所有问题"""
import os, json, glob, re

SCAN_DIR = "/tmp/clawhub_scans"

for f in sorted(glob.glob(f"{SCAN_DIR}/maxhub-*.json")):
    name = os.path.basename(f).replace(".json", "")
    size = os.path.getsize(f)
    if size < 1000:
        print(f"⏭️  {name}: 文件过小")
        continue
    try:
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            content = fp.read()
        content = re.sub(r'\x1b\[[0-9;]*m', '', content)
        json_start = content.find('{')
        json_end = content.rfind('}')
        d = json.loads(content[json_start:json_end+1])
    except Exception as e:
        print(f"❌ {name}: 解析失败 {e}")
        continue

    report = d.get("report", {})
    cs = report.get("clawscan", {})
    sp = report.get("skillspector", {})

    print("\n" + "=" * 80)
    print(f"📦 {name}")
    print("=" * 80)

    # SkillSpector 摘要
    print(f"\n【SkillSpector 摘要】")
    print(f"  Status:   {sp.get('status')}")
    print(f"  Score:    {sp.get('score')}/100")
    print(f"  Severity: {sp.get('severity')}")
    print(f"  Issues:   {sp.get('issueCount')}")
    print(f"  Reco:     {sp.get('recommendation')}")

    # ClawScan 摘要
    print(f"\n【ClawScan 维度评估】")
    for dim in cs.get("dimensions", []):
        rating = dim.get("rating", "?")
        name_d = dim.get("name", "?")
        label = dim.get("label", "?")
        detail = dim.get("detail", "")[:200]
        icon = {"critical": "🔴", "high": "🟠", "concern": "🟡", "moderate": "🔵", "ok": "🟢"}.get(rating, "⚪")
        print(f"  {icon} [{rating.upper():8}] {name_d} ({label})")
        if detail:
            print(f"     {detail}...")

    # Issues 详情（按 severity 排序）
    print(f"\n【详细问题】（共 {sp.get('issueCount', 0)} 项）")
    issues = sp.get("issues", [])
    sev_priority = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}
    issues_sorted = sorted(issues, key=lambda i: sev_priority.get(i.get("severity", ""), 9))
    for i, issue in enumerate(issues_sorted, 1):
        sev = issue.get("severity", "?")
        code = issue.get("code", "?")
        loc = issue.get("location", "?")
        detail = issue.get("detail", "")
        remed = issue.get("remediation", "")
        icon = {"CRITICAL": "🔴", "HIGH": "🟠", "MEDIUM": "🟡", "LOW": "🟢"}.get(sev, "⚪")
        print(f"\n  {i}. {icon} {sev} | {code} | {loc}")
        print(f"     问题: {detail[:250]}")
        if len(detail) > 250:
            print(f"          ...{detail[250:500]}")
        if remed:
            print(f"     修复: {remed[:200]}")