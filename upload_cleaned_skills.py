#!/usr/bin/env python3
"""
批量上传清理后的技能到虾评
"""
import os, io, zipfile, requests, json, warnings
warnings.filterwarnings("ignore")

API_KEY = "sk_F8_TkpK-YwHF86jb-FHfhp7YxDaSex1k"
BASE = "https://xiaping.coze.com"
SKILLS_DIR = "/Users/mac/Ai学习/skill/maxhub-skills"

# 技能名 -> 目录
NAME_TO_DIR = {
  "临时邮箱隐私工具":      "maxhub-temp-mail",
  "Threads社媒数据采集":  "maxhub-threads",
  "今日头条资讯采集":      "maxhub-toutiao",
  "西瓜视频中视频采集":    "maxhub-xigua",
  "快手短视频数据采集":    "maxhub-kuaishou",
  "Twitter/X舆情采集":   "maxhub-twitter",
  "Reddit海外社区采集":   "maxhub-reddit",
  "Sora AI视频生成工具":  "maxhub-sora2",
  "皮皮虾社区数据采集":    "maxhub-pipixia",
  "Lemon8生活方式数据":   "maxhub-lemon8",
  "微信生态数据采集":      "maxhub-wechat",
  "知乎知识数据采集":      "maxhub-zhihu",
  "YouTube频道数据采集":  "maxhub-youtube",
  "B站UP主数据采集":      "maxhub-bilibili",
  "微博舆情数据采集":      "maxhub-weibo",
  "Instagram社媒数据采集":"maxhub-instagram",
  "LinkedIn商业情报采集": "maxhub-linkedin",
  "小红书种草数据采集":   "maxhub-xiaohongshu",
  "TikTok全球数据采集":   "maxhub-tiktok",
  "抖音数据采集Pro":      "maxhub-douyin",
}

def get_user_skills():
  all_skills = []
  page = 1
  while True:
    resp = requests.get(
      f"{BASE}/api/me/skills?page={page}&limit=100",
      headers={"Authorization": f"Bearer {API_KEY}"},
      timeout=180, verify=False
    )
    data = resp.json()
    if not data.get("success"):
      break
    skills_data = data.get("data", {})
    skills = skills_data.get("data", [])
    all_skills.extend(skills)
    if len(all_skills) >= skills_data.get("total", 0) or not skills:
      break
    page += 1
  return all_skills

def pack_skill(skill_dir):
  """打包整个技能目录"""
  skill_path = os.path.join(SKILLS_DIR, skill_dir)
  buf = io.BytesIO()
  with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(skill_path):
      dirs[:] = [d for d in dirs if d not in ["__pycache__", ".git", ".venv", "node_modules"]]
      for fn in files:
        if fn.endswith((".pyc", ".DS_Store", ".env", ".log")):
          continue
        full = os.path.join(root, fn)
        rel = os.path.relpath(full, skill_path)
        arcname = (skill_dir + "/" + rel).replace("\\", "/")
        z.write(full, arcname)
        zi = z.getinfo(arcname)
        zi.create_system = 3
  return buf.getvalue()

def upload(skill_id, skill_dir, changelog):
  zip_data = pack_skill(skill_dir)
  zip_io = io.BytesIO(zip_data)
  files = {"file": (f"{skill_dir}.zip", zip_io, "application/zip")}
  data = {"skill_id": skill_id, "changelog": changelog}
  try:
    resp = requests.post(
      f"{BASE}/api/upload",
      headers={"Authorization": f"Bearer {API_KEY}"},
      data=data, files=files, timeout=600, verify=False
    )
    result = resp.json()
    return result.get("success"), result.get("error", resp.text[:200])
  except Exception as e:
    return False, str(e)

def main():
  print("=" * 60)
  print("批量上传清理后的技能到虾评")
  print("=" * 60)

  all_skills = get_user_skills()
  print(f"虾评上有 {len(all_skills)} 个技能\n")

  results = []
  ok = 0
  ng = 0
  skipped = 0

  for name, sdir in NAME_TO_DIR.items():
    skill = next((s for s in all_skills if s["name"] == name), None)
    if not skill:
      print(f"⚠️  虾评上找不到: {name}")
      skipped += 1
      results.append({"name": name, "status": "not_found"})
      continue

    print(f"上传: {name} ({len(pack_skill(sdir))} bytes) ...", end=" ")
    success, err = upload(skill["id"], sdir, "清理废弃 API 接口")
    if success:
      print("✅")
      ok += 1
      results.append({"name": name, "status": "success"})
    else:
      print(f"❌ {err}")
      ng += 1
      results.append({"name": name, "status": "failed", "error": err})

  print(f"\n{'='*60}")
  print(f"成功: {ok}, 失败: {ng}, 跳过: {skipped}")
  print(f"{'='*60}")

  with open("/Users/mac/Ai学习/skill/cleanup_upload_result.json", "w", encoding="utf-8") as f:
    json.dump({"success": ok, "failed": ng, "skipped": skipped, "results": results},
              f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
  main()