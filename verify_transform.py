#!/usr/bin/env python3
"""验证改造是否完整正确"""
import os, re

BASE = "/Users/mac/Ai学习/skill/maxhub-skills"

checks = {
    "禁止行为": "## 🚫 禁止行为",
    "安全合规声明": "## 🔒 安全合规声明",
    "已知降级映射": "#### 已知降级映射",
    "Interaction Flow": "## Interaction Flow",
}

douyin_extra = {
    "匹配端点": "### Step 2: 匹配端点",
    "Action Table 热榜": "#### 🔥 热榜",
    "Action Table 搜索": "#### 🔍 搜索",
    "Action Table 视频": "#### 🎬 视频",
    "Action Table 用户": "#### 👤 用户",
    "Action Table 星图": "#### 📊 星图",
    "Action Table 指数": "#### 📈 指数",
    "Action Table 直播": "#### 📺 直播",
    "路由规则": "### 路由规则",
    "Pattern A 修正": "fetch_user_search_v2",
    "Pattern B 修正": "fetch_hot_search_result",
    "废弃端点 api-search": "fetch_hot_search_result",
    "禁止旧路由表": "### Step 2: Route",
}

skills = sorted([d for d in os.listdir(BASE) if os.path.isdir(os.path.join(BASE, d)) and d.startswith("maxhub-")])
all_pass = True

for skill_name in skills:
    skill_md_path = os.path.join(BASE, skill_name, "SKILL.md")
    if not os.path.exists(skill_md_path):
        continue

    with open(skill_md_path, "r", encoding="utf-8") as f:
        content = f.read()

    errors = []

    for check_name, check_str in checks.items():
        if check_str not in content:
            errors.append(f"  ✗ 缺少 {check_name}")

    if skill_name == "maxhub-douyin":
        for check_name, check_str in douyin_extra.items():
            if check_name == "禁止旧路由表":
                if check_str in content:
                    errors.append(f"  ✗ 旧路由表未替换")
            else:
                if check_str not in content:
                    errors.append(f"  ✗ 缺少 {check_name}")

    if errors:
        print(f"✗ {skill_name}:")
        for e in errors:
            print(e)
        all_pass = False
    else:
        marker = " [douyin: Action Table]" if skill_name == "maxhub-douyin" else ""
        print(f"✓ {skill_name}{marker}")

if all_pass:
    print("\n✅ 所有 skill 改造验证通过!")
else:
    print("\n❌ 部分 skill 改造存在问题")