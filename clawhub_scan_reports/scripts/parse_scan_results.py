#!/usr/bin/env python3
"""解析所有有效扫描报告 - 修复 ANSI 颜色码污染"""
import os, json, glob, re

SCAN_DIR = "/tmp/clawhub_scans"

print("=" * 80)
print("扫描结果汇总（已成功）")
print("=" * 80)

results = []
for f in sorted(glob.glob(f"{SCAN_DIR}/*.json")):
    name = os.path.basename(f).replace(".json", "")
    if name == "_summary":
        continue
    size = os.path.getsize(f)
    if size < 100:
        print(f"❌ {name}: 文件过小 ({size} bytes), 需重试")
        continue
    try:
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            content = fp.read()
        # 移除 ANSI 转义码
        content = re.sub(r'\x1b\[[0-9;]*m', '', content)
        # 找到第一个 { 位置（JSON 开始）
        json_start = content.find('{')
        if json_start < 0:
            print(f"❌ {name}: 未找到 JSON 起始")
            continue
        # 找到最后一个 } 位置（JSON 结束）
        json_end = content.rfind('}')
        if json_end < json_start:
            print(f"❌ {name}: 未找到 JSON 结束")
            continue
        json_text = content[json_start:json_end+1]
        d = json.loads(json_text)
    except Exception as e:
        print(f"❌ {name}: JSON 解析失败 - {e}")
        continue

    # 提取 verdict (正确路径: report.clawscan / report.skillspector)
    report = d.get("report") or {}
    cs = report.get("clawscan") or report.get("ClawScan") or {}
    sp = report.get("skillspector") or report.get("SkillSpector") or {}

    # ClawScan 没有顶层 verdict，需要从 dimensions 推断
    # highest_rating 取所有 dimensions 的最差 rating
    dimensions = cs.get("dimensions") or []
    rating_priority = {"critical": 5, "high": 4, "concern": 3, "moderate": 2, "ok": 1, "safe": 0, "": 0}
    worst_rating = ""
    for dim in dimensions:
        r = (dim.get("rating") or "").lower()
        if rating_priority.get(r, 0) > rating_priority.get(worst_rating, 0):
            worst_rating = r
    verdict = worst_rating.upper() if worst_rating else "N/A"
    confidence = cs.get("confidence") or cs.get("Confidence") or "N/A"
    sp_status = sp.get("status") or sp.get("Status") or "N/A"
    sp_score = sp.get("score") or sp.get("Score") or "N/A"
    sp_severity = sp.get("severity") or sp.get("Severity") or "N/A"

    # 找问题数（注意是 issueCount）
    issues = sp.get("issues") or sp.get("issue_count") or sp.get("IssueCount") or sp.get("issueCount")
    if isinstance(issues, list):
        issue_count = len(issues)
    elif isinstance(issues, int):
        issue_count = issues
    else:
        issue_count = "?"

    # extract artifact info
    art = d.get("artifact") or {}
    scan_id = d.get("scanId") or "?"

    results.append({
        "name": name,
        "verdict": verdict,
        "confidence": confidence,
        "sp_status": sp_status,
        "sp_score": sp_score,
        "sp_severity": sp_severity,
        "issue_count": issue_count,
        "scan_id": scan_id,
        "size": size,
        "dimensions": len(dimensions),
    })

# 按严重度排序
def severity_rank(s):
    return {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "N/A": 4, "": 5}.get(s, 5)

results.sort(key=lambda r: (severity_rank(r["sp_severity"]), -int(r["sp_score"]) if isinstance(r["sp_score"], int) else 0))

for r in results:
    print(f"\n📦 {r['name']}")
    print(f"   ClawScan:  WorstRating={r['verdict']}, Confidence={r['confidence']}, Dimensions={r['dimensions']}")
    print(f"   SkillSpector:  Status={r['sp_status']}, Score={r['sp_score']}, Severity={r['sp_severity']}, Issues={r['issue_count']}")
    print(f"   ScanID: {r['scan_id']}, Size: {r['size']} bytes")

# 统计
print("\n" + "=" * 80)
print("统计")
print("=" * 80)
n_total = len(results)
n_critical = sum(1 for r in results if r["sp_severity"] == "CRITICAL")
n_high = sum(1 for r in results if r["sp_severity"] == "HIGH")
n_medium = sum(1 for r in results if r["sp_severity"] == "MEDIUM")
n_malicious = sum(1 for r in results if r["verdict"] == "MALICIOUS")
n_suspicious = sum(1 for r in results if str(r["sp_status"]).lower() == "suspicious")
n_safe = sum(1 for r in results if str(r["sp_status"]).lower() in ["safe", "ok"])
n_files = len(results)
n_failed = 20 - n_files

print(f"✅ 已完成: {n_files} / 20")
print(f"❌ 失败/待重试: {n_failed}")
print(f"ClawScan WorstRating: CRITICAL={sum(1 for r in results if r['verdict']=='CRITICAL')}, HIGH={sum(1 for r in results if r['verdict']=='HIGH')}, CONCERN={sum(1 for r in results if r['verdict']=='CONCERN')}")
print(f"SkillSpector Severity: CRITICAL={n_critical}, HIGH={n_high}, MEDIUM={n_medium}")
print(f"SkillSpector Status: SUSPICIOUS={n_suspicious}, SAFE={n_safe}")

# 列出待扫描的
done = set(r["name"] for r in results)
all_skills = set(f"maxhub-{x}" for x in ["bilibili","douyin","instagram","kuaishou","lemon8","linkedin","pipixia","reddit","sora2","temp-mail","threads","tiktok","toutiao","twitter","wechat","weibo","xiaohongshu","xigua","youtube","zhihu"])
pending = sorted(all_skills - done)
if pending:
    print(f"\n⏳ 待扫描: {pending}")

# 保存汇总
with open(f"{SCAN_DIR}/_summary.json", "w", encoding="utf-8") as f:
    json.dump({
        "completed": n_files,
        "pending": pending,
        "results": results,
    }, f, indent=2, ensure_ascii=False)
print(f"\n汇总保存: {SCAN_DIR}/_summary.json")