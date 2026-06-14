#!/usr/bin/env python3
"""为每个已扫描的 skill 生成单独的修复 checklist"""
import os, json, glob, re

RAW_DIR = "clawhub_scan_reports/raw"
FIX_DIR = "clawhub_scan_reports/fix_checklists"
os.makedirs(FIX_DIR, exist_ok=True)

# 通用修复模板
TEMPLATE_HEADER = """# {name} 修复清单

> **扫描结果**：{sp_severity} | Score {sp_score}/100 | {sp_issue_count} 个问题 | DO_NOT_INSTALL
> **Scan ID**: {scan_id}
> **原始报告**: [raw/{filename}](../../raw/{filename})

## 🔴 必须修复（影响发布）

### 1. 原始 Cookie 端点
- [ ] 标记/删除接受 raw cookie 的端点
- [ ] 如保留：默认禁用 + 强制确认 + "用后即弃"
- [ ] 删除文档中所有 RAW cookie 引用

### 2. 设备注册/签名工具
- [ ] 删除 X-Bogus / X-Mssdk-Info 等设备注册工具
- [ ] 移除设备注册/签名端点

### 3. "只读"声明修正
- [ ] 删除或严格限定"只读"声明
- [ ] 在 manifest 中准确列出非只读端点
- [ ] 高风险端点需独立 skill 或二次确认

## 🟠 应该修复（提升质量）

### 4. 触发词收紧
- [ ] 替换宽泛词为："用<Skill 名>查询..."
- [ ] 加上产品/平台前缀
- [ ] 添加二次确认机制

### 5. 数据流向声明
- [ ] README 顶部添加隐私声明
- [ ] 明确"请求发往 https://www.aconfig.cn"
- [ ] 列出传出数据类型

### 6. API Key 安全
- [ ] 添加 API Key 保密指南
- [ ] 明确禁止日志、硬编码、共享
- [ ] 推荐密钥管理服务

## 🟡 建议修复

### 7. 跨平台端点清理
- [ ] 删除所有非目标平台端点引用
- [ ] 添加命名空间校验

### 8. 安装/卸载文档
- [ ] 明确 MAXHUB_API_KEY 配置
- [ ] 添加环境变量管理建议

---

## 📋 详细问题列表（来自 SkillSpector）
"""

for f in sorted(glob.glob(f"{RAW_DIR}/maxhub-*.json")):
    name = os.path.basename(f).replace(".json", "")
    with open(f, "r", encoding="utf-8", errors="ignore") as fp:
        content = fp.read()
    content = re.sub(r'\x1b\[[0-9;]*m', '', content)
    json_start = content.find('{')
    json_end = content.rfind('}')
    d = json.loads(content[json_start:json_end+1])

    report = d.get("report", {})
    sp = report.get("skillspector", {})

    sp_severity = sp.get("severity", "N/A")
    sp_score = sp.get("score", "N/A")
    sp_issue_count = sp.get("issueCount", 0)
    scan_id = d.get("scanId", "N/A")

    # 详细 issues
    issues = sp.get("issues", [])
    sev_priority = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}
    issues_sorted = sorted(issues, key=lambda i: sev_priority.get(i.get("severity", ""), 9))

    # 渲染
    md = TEMPLATE_HEADER.format(
        name=name,
        sp_severity=sp_severity,
        sp_score=sp_score,
        sp_issue_count=sp_issue_count,
        scan_id=scan_id,
        filename=os.path.basename(f),
    )

    icon_map = {"CRITICAL": "🔴", "HIGH": "🟠", "MEDIUM": "🟡", "LOW": "🟢"}
    for i, issue in enumerate(issues_sorted, 1):
        sev = issue.get("severity", "?")
        code = issue.get("code", "?")
        loc = issue.get("location", "?")
        detail = (issue.get("detail", "") or "").strip()
        remed = (issue.get("remediation", "") or "").strip()
        icon = icon_map.get(sev, "⚪")

        md += f"\n### {i}. {icon} {sev} - {code}\n"
        if loc and loc != "?":
            md += f"**位置**: `{loc}`\n\n"
        if detail:
            md += f"**问题**: {detail}\n\n"
        if remed:
            md += f"**修复建议**: {remed}\n\n"

    out_path = f"{FIX_DIR}/{name}_fix_checklist.md"
    with open(out_path, "w", encoding="utf-8") as fp:
        fp.write(md)
    print(f"✅ 生成 {out_path} ({len(issues)} 个问题)")

print(f"\n所有 checklist 已保存到 {FIX_DIR}/")