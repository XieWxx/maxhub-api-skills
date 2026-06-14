#!/usr/bin/env python3
"""
精准验证：只匹配"完整废弃路径"（不带 _v2/v3/v4/v5 等后缀）
每个废弃 API 的精确匹配模式：从 `` ` 之后到下一个 ` ` 或行尾
"""
import os, re, json

BASE = "/Users/mac/Ai学习/skill/maxhub-skills"

# 严格路径：精确的废弃 API 路径
# 模式：要么是独立行 "`<api_path>`"，要么以 "<api_path>`" 结尾
DEPRECATED_PATHS = {
  # Douyin-App-V3 (7)
  "douyin/app/v3/fetch_general_search_result",
  "douyin/app/v3/fetch_video_search_result",
  "douyin/app/v3/fetch_user_search_result",
  "douyin/app/v3/fetch_live_search_result",
  "douyin/app/v3/fetch_music_search_result",
  "douyin/app/v3/fetch_hashtag_search_result",
  "douyin/app/v3/fetch_user_following_list",
  # Douyin-Web (2)
  "douyin/web/fetch_user_search_result_v3",
  # 特殊：douyin/web/fetch_user_live_videos_by_room_id (v1) 废弃，v2 保留
  # 匹配：必须以 _v1 结尾或独立
  "douyin/web/fetch_user_live_videos_by_room_id",
  # Instagram (1)
  "instagram/v3/search_places",
  # Sora2 (3)
  "sora2/create_video",
  "sora2/get_task_status",
  "sora2/get_task_detail",
  # TikTok-App (1) - v1 弃用
  "tiktok/app/v3/fetch_product_detail",
  # TikTok-Interaction (7)
  "tiktok/interaction/follow",
  "tiktok/interaction/post_comment",
  "tiktok/interaction/reply_comment",
  "tiktok/interaction/collect",
  "tiktok/interaction/like",
  "tiktok/interaction/apply",
  "tiktok/interaction/forward",
  # TikTok-Web (4)
  "tiktok/web/fetch_sso_login_qrcode",
  "tiktok/web/fetch_sso_login_status",
  "tiktok/web/fetch_trending_post",
  "tiktok/web/fetch_sso_login_auth",
  # Twitter (1)
  "twitter/web/fetch_user_highlights_tweets",
  # Xiaohongshu-App (13) - 这些在文档中虽然没全标"已弃用"但属于"即将下架的旧版分类"
  "xiaohongshu/app/get_note_info",
  "xiaohongshu/app/get_note_comments",
  "xiaohongshu/app/get_sub_comments",
  "xiaohongshu/app/get_notes_by_topic",
  "xiaohongshu/app/search_notes",
  "xiaohongshu/app/get_user_info",
  "xiaohongshu/app/get_user_notes",
  "xiaohongshu/app/extract_share_info",
  "xiaohongshu/app/get_note_info_v2",
  "xiaohongshu/app/get_user_id_and_xsec_token",
  "xiaohongshu/app/get_product_detail",
  "xiaohongshu/app/search_products",
  "xiaohongshu/app/get_topic_notes",
  # Xiaohongshu-Web (15)
  "xiaohongshu/web/get_user_info",
  "xiaohongshu/web/search_notes",
  "xiaohongshu/web/get_note_comments",
  "xiaohongshu/web/get_note_comment_replies",
  "xiaohongshu/web/search_users",
  "xiaohongshu/web/get_visitor_cookie",
  "xiaohongshu/web/get_user_notes_v2",
  "xiaohongshu/web/sign",
  "xiaohongshu/web/get_note_info_v4",
  "xiaohongshu/web/get_note_info_v5",
  "xiaohongshu/web/get_home_recommend",
  "xiaohongshu/web/get_note_id_and_xsec_token",
  "xiaohongshu/web/get_product_info",
  "xiaohongshu/web/get_note_info_v7",
  "xiaohongshu/web/search_notes_v3",
  # Xiaohongshu-Web-V2 (1) - v1 弃用
  "xiaohongshu/web_v2/fetch_feed_notes",
  # YouTube-Web (8)
  "youtube/web/get_shorts_search",
  "youtube/web/get_general_search",
  "youtube/web/get_video_comment_replies",
  "youtube/web/get_video_comments",
  "youtube/web/get_video_info_v3",
  "youtube/web/get_channel_description",
  "youtube/web/get_channel_videos_v3",
  "youtube/web/get_channel_videos",
}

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

print(f"扫描 {len(all_files)} 个文件\n")

found = {}  # path -> [(file, line, content)]
clean = set()

for fp in all_files:
    try:
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except:
        continue
    for i, line in enumerate(content.split("\n"), 1):
        for api_path in DEPRECATED_PATHS:
            # 精准匹配：路径后面是 ` ` (代码块结束) 或 `、` 或 `）` 或 ` ` 等
            # 不应该匹配 _v2, _v3, _v4, _v5 等后缀
            pattern = rf"`{re.escape(api_path)}`"
            if re.search(pattern, line):
                found.setdefault(api_path, []).append((fp, i, line.strip()[:140]))

for api_path in DEPRECATED_PATHS:
    if api_path not in found:
        clean.add(api_path)

print(f"总废弃路径: {len(DEPRECATED_PATHS)}")
print(f"❌ 残留: {len(found)}")
print(f"✅ 已删除: {len(clean)}\n")

if found:
    print("=" * 80)
    print("❌ 残留引用详情（按路径排序）:")
    print("=" * 80)
    for api_path in sorted(found.keys()):
        print(f"\n  [{api_path}]")
        for fp, line_no, line in found[api_path][:5]:
            rel = fp.replace(BASE + "/", "")
            print(f"    {rel}:{line_no}: {line}")
        if len(found[api_path]) > 5:
            print(f"    ... 共 {len(found[api_path])} 处")
else:
    print("=" * 80)
    print(f"✅ 全部 {len(DEPRECATED_PATHS)} 个废弃 API 路径已完全清除")
    print("=" * 80)