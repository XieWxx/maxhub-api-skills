#!/usr/bin/env python3
"""批量发布所有skill到Clawhub"""
import subprocess, os, time

BASE = "/Users/mac/Ai学习/skill/maxhub-skills"

skills = [
    ("maxhub-douyin", "3.7.0"),
    ("maxhub-tiktok", "3.7.0"),
    ("maxhub-xiaohongshu", "3.6.0"),
    ("maxhub-linkedin", "3.6.0"),
    ("maxhub-instagram", "3.6.0"),
    ("maxhub-weibo", "3.6.0"),
    ("maxhub-bilibili", "3.6.0"),
    ("maxhub-youtube", "3.6.0"),
    ("maxhub-zhihu", "3.6.0"),
    ("maxhub-wechat", "3.6.0"),
    ("maxhub-lemon8", "3.6.0"),
    ("maxhub-pipixia", "3.6.0"),
    ("maxhub-sora2", "3.6.0"),
    ("maxhub-reddit", "3.6.0"),
    ("maxhub-twitter", "3.6.0"),
    ("maxhub-kuaishou", "3.6.0"),
    ("maxhub-xigua", "3.6.0"),
    ("maxhub-toutiao", "3.6.0"),
    ("maxhub-threads", "3.6.0"),
    ("maxhub-temp-mail", "3.6.0"),
]

CHANGELOG = "feat: 全面改造 - 新增禁止行为章节、安全合规声明、已知降级映射表，修正废弃端点标注"

for skill_name, version in skills:
    skill_dir = os.path.join(BASE, skill_name)
    if not os.path.isdir(skill_dir):
        print(f"  跳过 {skill_name} (目录不存在)")
        continue

    print(f"发布 {skill_name}...", end=" ")
    result = subprocess.run(
        ["clawhub", "publish", skill_dir, "--version", version, "--changelog", CHANGELOG],
        capture_output=True, text=True, timeout=120
    )
    if result.returncode == 0:
        # 提取 slug
        output = result.stdout.strip()
        print(f"OK -> {output}")
    else:
        err = result.stderr[:100] if result.stderr else result.stdout[:100]
        print(f"FAIL: {err}")
    time.sleep(2)

print("\n发布完成!")