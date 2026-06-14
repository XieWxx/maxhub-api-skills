#!/usr/bin/env python3
"""逐项验证63个废弃API是否从 skill 中全部删除"""
import os, re

BASE = "/Users/mac/Ai学习/skill/maxhub-skills"

# 63个废弃 API（按文档中原始顺序）
DEPRECATED_APIS = [
  # Douyin-App-V3-API (7)
  ("douyin/app/v3/fetch_general_search_result", "GET"),
  ("douyin/app/v3/fetch_video_search_result", "GET"),
  ("douyin/app/v3/fetch_user_search_result", "GET"),
  ("douyin/app/v3/fetch_live_search_result", "GET"),
  ("douyin/app/v3/fetch_music_search_result", "GET"),
  ("douyin/app/v3/fetch_hashtag_search_result", "GET"),
  ("douyin/app/v3/fetch_user_following_list", "GET"),
  # Douyin-Web-API (2)
  ("douyin/web/fetch_user_search_result_v3", "GET"),
  ("douyin/web/fetch_user_live_videos_by_room_id", "GET"),  # v1 已弃用，v2 保留
  # Instagram-V3-API (1)
  ("instagram/v3/search_places", "GET"),
  # Sora2-API (3)
  ("sora2/create_video", "POST"),
  ("sora2/get_task_status", "GET"),
  ("sora2/get_task_detail", "GET"),
  # TikTok-App-V3-API (1)
  ("tiktok/app/v3/fetch_product_detail", "GET"),  # v1 已弃用，v2/v3/v4 保留
  # TikTok-Interaction-API (7)
  ("tiktok/interaction/follow", "POST"),
  ("tiktok/interaction/post_comment", "POST"),
  ("tiktok/interaction/reply_comment", "POST"),
  ("tiktok/interaction/collect", "POST"),
  ("tiktok/interaction/like", "POST"),
  ("tiktok/interaction/apply", "POST"),
  ("tiktok/interaction/forward", "POST"),
  # TikTok-Web-API (4)
  ("tiktok/web/fetch_sso_login_qrcode", "GET"),
  ("tiktok/web/fetch_sso_login_status", "GET"),
  ("tiktok/web/fetch_trending_post", "GET"),
  ("tiktok/web/fetch_sso_login_auth", "POST"),
  # Twitter-Web-API (1)
  ("twitter/web/fetch_user_highlights_tweets", "GET"),
  # Xiaohongshu-App-API (13) - 只 check 标记"已弃用"的
  # 注：根据文档"获取笔记信息 V1"和"获取笔记信息 V2"是商家后台专用,需要判断是否标注
  # 文档说"### 3. 官方小红书迁移公告中即将下架的旧版分类"
  # 表中只有 #4 标了"[已弃用]"，其他可能不是废弃而是"老版"但仍可用
  # 文档说总共63个，其中小红书在 13+15+1=29 中只有部分
  # Xiaohongshu-Web-V2-API (1) - 标注"已弃用"
  # 我假设该 29 个中部分已弃用
  # 严格按照用户提供的文档列表，对 13+15=28 个逐一检查
  # 13 个 app API
  ("xiaohongshu/app/get_note_info", "GET"),  # 文档标"V1"，可能老版
  ("xiaohongshu/app/get_note_comments", "GET"),
  ("xiaohongshu/app/get_sub_comments", "GET"),
  ("xiaohongshu/app/get_notes_by_topic", "GET"),  # 明确"已弃用"
  ("xiaohongshu/app/search_notes", "GET"),
  ("xiaohongshu/app/get_user_info", "GET"),
  ("xiaohongshu/app/get_user_notes", "GET"),
  ("xiaohongshu/app/extract_share_info", "GET"),
  ("xiaohongshu/app/get_note_info_v2", "GET"),
  ("xiaohongshu/app/get_user_id_and_xsec_token", "GET"),
  ("xiaohongshu/app/get_product_detail", "GET"),
  ("xiaohongshu/app/search_products", "GET"),
  ("xiaohongshu/app/get_topic_notes", "GET"),  # #4 替代 #13
  # 15 个 web API
  ("xiaohongshu/web/get_user_info", "GET"),
  ("xiaohongshu/web/search_notes", "GET"),
  ("xiaohongshu/web/get_note_comments", "GET"),
  ("xiaohongshu/web/get_note_comment_replies", "GET"),
  ("xiaohongshu/web/search_users", "GET"),
  ("xiaohongshu/web/get_visitor_cookie", "GET"),
  ("xiaohongshu/web/get_user_notes_v2", "GET"),
  ("xiaohongshu/web/sign", "POST"),
  ("xiaohongshu/web/get_note_info_v4", "GET"),
  ("xiaohongshu/web/get_note_info_v5", "POST"),
  ("xiaohongshu/web/get_home_recommend", "POST"),
  ("xiaohongshu/web/get_note_id_and_xsec_token", "GET"),
  ("xiaohongshu/web/get_product_info", "GET"),
  ("xiaohongshu/web/get_note_info_v7", "GET"),
  ("xiaohongshu/web/search_notes_v3", "GET"),
  # Xiaohongshu-Web-V2-API (1)
  ("xiaohongshu/web_v2/fetch_feed_notes", "GET"),
  # YouTube-Web-API (8)
  ("youtube/web/get_shorts_search", "GET"),
  ("youtube/web/get_general_search", "GET"),
  ("youtube/web/get_video_comment_replies", "GET"),
  ("youtube/web/get_video_comments", "GET"),
  ("youtube/web/get_video_info_v3", "GET"),
  ("youtube/web/get_channel_description", "GET"),
  ("youtube/web/get_channel_videos_v3", "GET"),
  ("youtube/web/get_channel_videos", "GET"),
]

# 收集所有 skill 文件
all_files = []
for d in sorted(os.listdir(BASE)):
    if not d.startswith("maxhub-"):
        continue
    dp = os.path.join(BASE, d)
    for root, dirs, files in os.walk(dp):
        for f in files:
            if f.endswith((".md", ".json", ".py", ".txt", ".yml", ".yaml", ".sh")):
                all_files.append(os.path.join(root, f))

print(f"扫描 {len(all_files)} 个文件")
print("=" * 80)

total = len(DEPRECATED_APIS)
found = []
clean = []

for api_path, method in DEPRECATED_APIS:
    matches = []
    for fp in all_files:
        try:
            with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
        except:
            continue
        if api_path in content:
            # 找出所有匹配行
            for i, line in enumerate(content.split("\n"), 1):
                if api_path in line:
                    matches.append((fp, i, line.strip()[:120]))
    if matches:
        found.append((api_path, method, matches))
    else:
        clean.append((api_path, method))

print(f"\n总废弃 API 数: {total}")
print(f"❌ 仍被引用: {len(found)}")
print(f"✅ 已删除: {len(clean)}")

if found:
    print(f"\n{'='*80}")
    print("❌ 残留引用详情:")
    print(f"{'='*80}")
    for api, method, matches in found:
        print(f"\n  [{api}] ({method})")
        for fp, line_no, line in matches[:10]:  # 最多显示10处
            rel = fp.replace(BASE + "/", "")
            print(f"    - {rel}:{line_no}: {line}")
        if len(matches) > 10:
            print(f"    ... 共 {len(matches)} 处")
else:
    print(f"\n✅ 全部 {total} 个废弃 API 已从 skill 文件中完全清除！")