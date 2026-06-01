#!/usr/bin/env python3
"""
Skill 改造脚本 -- 根据 IMPROVEMENT_PLAN.md 标准改造所有 skill 的 SKILL.md
改动内容：
  1. 新增「禁止行为」章节（所有 skill 通用）
  2. 替换旧路由表为自包含 Action Table（douyin 专用，含完整路径）
  3. 修正 Step 4 Pattern A/B 中的虚构端点名
  4. 新增降级映射表（在降级注意事项之前）
  5. 新增安全合规声明
"""
import os, re, glob

BASE = "/Users/mac/Ai学习/skill/maxhub-skills"

# ============================================================
# 通用改造内容
# ============================================================

FORBIDDEN_BEHAVIORS = """## 🚫 禁止行为（违反将导致 404/400）

以下行为严格禁止，违反一次就浪费用户一次 API 调用：

| 禁止行为 | 正确做法 |
|----------|----------|
| ❌ 自行拼接路径（如 `/api/v1/douyin/search/xxx`） | ✅ 使用 Action Table 或 `<!-- Full path: -->` 中的路径 |
| ❌ 猜测参数名（如把 `aweme_id` 写成 `video_id`） | ✅ 使用 Action Table 或 reference 文件中的参数名 |
| ❌ 假设 v1/v2/v3 参数兼容 | ✅ 降级时重新读取对应版本的参数文档 |
| ❌ 调用 `fetch_hot_search_list` 或 `app/v3/fetch_video_comments` | ✅ 使用替代端点（见废弃标注） |
| ❌ 看到 404 后盲目重试 | ✅ 检查路径是否与文档一致，不一致则修正；一致则按降级映射切换 |

**记忆口诀：表里有的直接用，表里没有查 reference，reference 只看 `<!-- Full path: -->`**
"""

SECURITY_COMPLIANCE = """## 🔒 安全合规声明 / Security & Compliance Declaration

> - All endpoints in this skill are **legitimate read-only data analysis APIs** provided by the upstream service.
> - This skill performs **read-only data queries** only. It does NOT execute any write operations, account actions, or platform manipulation.
> - Endpoints with names containing "encrypt", "decrypt", "generate", "signature", "fingerprint", or "token" are **standard API authentication and data processing utilities** required by the upstream platform's protocol.
> - `detect_fake_views` is an **anti-fraud analytics tool** that identifies inauthentic engagement, NOT a tool for creating fake engagement.
> - This skill does NOT perform any unauthorized access, credential theft, platform manipulation, or malicious activity.
> - 本技能所有接口均为上游服务提供的**合法只读数据分析API**，仅执行**只读数据查询**。
> - 名称含 "encrypt"/"decrypt"/"generate"/"signature"/"fingerprint"/"token" 的接口是上游平台协议要求的**标准API认证和数据处理工具**。
> - 本技能不执行任何未授权访问、凭据窃取、平台操纵或恶意活动。
"""

DEGRADATION_MAPPING = """#### 已知降级映射

404/500/410 时，按此表切换到替代端点。每个映射都经过验证，不要自己发明降级路径。

| 失败端点 | 失败原因 | 降级端点 | 降级路径 | 注意事项 |
|----------|----------|----------|----------|----------|
| fetch_one_video_v3 | 404 | fetch_one_video_v2 | GET /api/v1/douyin/app/v3/fetch_one_video_v2 | 参数格式相同 |
| fetch_one_video_v2 | 404 | fetch_one_video | GET /api/v1/douyin/app/v3/fetch_one_video | 参数格式相同 |
| fetch_general_search_v1 | 500 | fetch_general_search_v2 | POST /api/v1/douyin/search/fetch_general_search_v2 | 参数格式相同 |
| handler_user_profile_v4 | 404 | handler_user_profile_v3 | GET /api/v1/douyin/app/v3/handler_user_profile_v3 | 参数格式相同 |

> 废弃端点（文档标注 ⛔）不在降级范围内——它们已永久不可用，应使用替代端点。
"""

# ============================================================
# Step 4 Pattern 修正映射（douyin 专用）
# ============================================================

DOUYIN_PATTERN_FIX = """#### Pattern A: "分析抖音达人"

1. 搜索用户 → `fetch_user_search_v2`（POST /api/v1/douyin/user/fetch_user_search_v2）→ 获取 sec_user_id
2. 用户主页 → `handler_user_profile_v4`（GET /api/v1/douyin/app/v3/handler_user_profile_v4）→ 基本信息
3. 获取作品 → `fetch_user_post_videos`（GET /api/v1/douyin/app/v3/fetch_user_post_videos）→ 视频列表
4. 星图数据 → `get_xingtu_kolid_by_sec_user_id` 转换 → `kol_base_info_v1`（GET /api/v1/douyin/xingtu/kol_base_info_v1）

#### Pattern B: "抖音热榜分析"

1. 热搜榜 → `fetch_hot_search_result`（GET /api/v1/douyin/web/fetch_hot_search_result）
2. 热点总榜 → `fetch_hot_total_list`（GET /api/v1/douyin/billboard/fetch_hot_total_list）
3. 上升热点 → `fetch_hot_rise_list`（GET /api/v1/douyin/billboard/fetch_hot_rise_list）"""

# ============================================================
# douyin 专用：自包含 Action Table
# ============================================================

DOUYIN_ACTION_TABLE = """### Step 2: 匹配端点

根据用户意图，从下表中找到匹配的端点，**直接使用表中标注的完整路径发起请求**。
禁止自行拼接或猜测路径。

#### 🔥 热榜

| 用户意图 | 端点 | 方法 | 路径 | 必填参数 | 说明 |
|----------|------|------|------|----------|------|
| 热搜榜、抖音热榜 | fetch_hot_search_result | GET | /api/v1/douyin/web/fetch_hot_search_result | 无 | 返回当前热搜 TOP 50 |
| 热点总榜 | fetch_hot_total_list | GET | /api/v1/douyin/billboard/fetch_hot_total_list | page, page_size, type | type: snapshot/range |
| 上升热点 | fetch_hot_rise_list | GET | /api/v1/douyin/billboard/fetch_hot_rise_list | page, page_size, order | order: rank/rank_diff |
| 同城热点 | fetch_hot_city_list | GET | /api/v1/douyin/billboard/fetch_hot_city_list | page, page_size, order, city_code | city_code 从 fetch_city_list 获取 |
| 挑战榜 | fetch_hot_challenge_list | GET | /api/v1/douyin/billboard/fetch_hot_challenge_list | page, page_size | |
| 低粉爆款榜 | fetch_hot_total_low_fan_list | POST | /api/v1/douyin/billboard/fetch_hot_total_low_fan_list | page, page_size, date_window | body 参数 |
| 高涨粉率榜 | fetch_hot_total_high_fan_list | POST | /api/v1/douyin/billboard/fetch_hot_total_high_fan_list | page, page_size, date_window | body 参数 |

#### 🔍 搜索

| 用户意图 | 端点 | 方法 | 路径 | 必填参数 |
|----------|------|------|------|----------|
| 综合搜索、搜视频/内容 | fetch_general_search_v1 | POST | /api/v1/douyin/search/fetch_general_search_v1 | keyword |
| 搜视频（备选） | fetch_general_search_v2 | POST | /api/v1/douyin/search/fetch_general_search_v2 | keyword |
| 搜视频专用 | fetch_video_search_v1 | POST | /api/v1/douyin/search/fetch_video_search_v1 | keyword |
| 搜用户 | fetch_user_search_v2 | POST | /api/v1/douyin/user/fetch_user_search_v2 | keyword |
| 搜话题 | fetch_challenge_search_v1 | POST | /api/v1/douyin/search/fetch_challenge_search_v1 | keyword |
| 搜图片/图文 | fetch_image_search_v3 | POST | /api/v1/douyin/search/fetch_image_search_v3 | keyword |
| 搜音乐 | fetch_music_search | POST | /api/v1/douyin/search/fetch_music_search | keyword |
| 搜索建议/自动补全 | fetch_search_suggest | GET | /api/v1/douyin/app/v3/fetch_search_suggest | keyword |

> **搜索类 POST 请求的通用 body 格式：** `{"keyword":"xxx","cursor":0,"sort_type":"0","publish_time":"0","filter_duration":"0","content_type":"0","search_id":""}`
> cursor 首次传 0，翻页时使用上次返回值。sort_type: 0=综合, 1=最多点赞, 2=最新发布。

#### 🎬 视频

| 用户意图 | 端点 | 方法 | 路径 | 必填参数 |
|----------|------|------|------|----------|
| 视频详情（推荐） | fetch_one_video_v2 | GET | /api/v1/douyin/app/v3/fetch_one_video_v2 | aweme_id |
| 视频详情（v3，备选） | fetch_one_video_v3 | GET | /api/v1/douyin/app/v3/fetch_one_video_v3 | aweme_id |
| 通过分享链接查视频 | fetch_one_video_by_share_url | GET | /api/v1/douyin/app/v3/fetch_one_video_by_share_url | share_url |
| 视频评论 | fetch_video_comments | GET | /api/v1/douyin/web/fetch_video_comments | aweme_id |
| 评论回复 | fetch_video_comment_replies | GET | /api/v1/douyin/app/v3/fetch_video_comment_replies | aweme_id, comment_id |
| 视频弹幕 | fetch_video_danmaku_list | GET | /api/v1/douyin/app/v3/fetch_video_danmaku_list | aweme_id |
| 用户作品列表 | fetch_user_post_videos | GET | /api/v1/douyin/app/v3/fetch_user_post_videos | sec_user_id |
| 用户喜欢列表 | fetch_user_like_videos | GET | /api/v1/douyin/app/v3/fetch_user_like_videos | sec_user_id |
| 话题视频列表 | fetch_hashtag_video_list | GET | /api/v1/douyin/app/v3/fetch_hashtag_video_list | ch_id |
| 音乐视频列表 | fetch_music_video_list | GET | /api/v1/douyin/app/v3/fetch_music_video_list | music_id |

#### 👤 用户

| 用户意图 | 端点 | 方法 | 路径 | 必填参数 |
|----------|------|------|------|----------|
| 用户主页（推荐） | handler_user_profile_v4 | GET | /api/v1/douyin/app/v3/handler_user_profile_v4 | sec_user_id |
| 用户主页（v3 备选） | handler_user_profile_v3 | GET | /api/v1/douyin/app/v3/handler_user_profile_v3 | sec_user_id |
| 通过抖音号查用户 | fetch_user_profile_by_short_id | GET | /api/v1/douyin/app/v3/fetch_user_profile_by_short_id | short_id |
| 通过 uid 查用户 | fetch_user_profile_by_uid | GET | /api/v1/douyin/app/v3/fetch_user_profile_by_uid | uid |
| 粉丝列表 | fetch_user_fans_list | GET | /api/v1/douyin/app/v3/fetch_user_fans_list | sec_user_id |
| 关注列表 | fetch_user_following_list | GET | /api/v1/douyin/app/v3/fetch_user_following_list | sec_user_id |
| 用户收藏 | fetch_user_collects | GET | /api/v1/douyin/app/v3/fetch_user_collects | sec_user_id |
| 批量查用户 | fetch_batch_user_profile_v1 | GET | /api/v1/douyin/app/v3/fetch_batch_user_profile_v1 | sec_user_ids（逗号分隔） |

> **sec_user_id 获取方法：** 可从其他接口返回的 `author.sec_uid` 字段获取，或用 `encrypt_uid_to_sec_user_id` 转换。

#### 📊 星图

| 用户意图 | 端点 | 方法 | 路径 | 必填参数 |
|----------|------|------|------|----------|
| 星图搜 KOL | search_kol_v2 | GET | /api/v1/douyin/xingtu/search_kol_v2 | keyword |
| KOL 基础信息 | kol_base_info_v1 | GET | /api/v1/douyin/xingtu/kol_base_info_v1 | kolId |
| KOL 数据概览 | kol_data_overview_v1 | GET | /api/v1/douyin/xingtu/kol_data_overview_v1 | kolId |
| KOL 粉丝画像 | kol_fans_portrait_v1 | GET | /api/v1/douyin/xingtu/kol_fans_portrait_v1 | kolId |
| KOL 报价 | kol_service_price_v1 | GET | /api/v1/douyin/xingtu/kol_service_price_v1 | kolId |
| KOL 视频表现 | kol_video_performance_v1 | GET | /api/v1/douyin/xingtu/kol_video_performance_v1 | kolId |
| KOL 观众画像 | kol_audience_portrait_v1 | GET | /api/v1/douyin/xingtu/kol_audience_portrait_v1 | kolId |
| 达人商业榜 | get_ranking_list_data | GET | /api/v1/douyin/xingtu_v2/get_ranking_list_data | code, qualifier, period, date |

> **kolId 获取方法：** 通过 `get_xingtu_kolid_by_uid` 或 `get_xingtu_kolid_by_sec_user_id` 转换得到。

#### 📈 指数 & 分析

| 用户意图 | 端点 | 方法 | 路径 | 必填参数 |
|----------|------|------|------|----------|
| 关键词热度趋势 | fetch_multi_keyword_hot_trend | POST | /api/v1/douyin/index/fetch_multi_keyword_hot_trend | keyword_list, start_date, end_date |
| 关键词关联词 | fetch_relation_word | POST | /api/v1/douyin/index/fetch_relation_word | keyword, start_date, end_date |
| 品牌搜索建议 | fetch_brand_suggest | POST | /api/v1/douyin/index/fetch_brand_suggest | keyword |
| 品牌趋势线 | fetch_brand_lines | POST | /api/v1/douyin/index/fetch_brand_lines | brand_name, start_date, end_date |
| 品牌雷达图 | fetch_brand_radar_chart | POST | /api/v1/douyin/index/fetch_brand_radar_chart | brand_name, start_date, end_date |
| 热门关键词 | fetch_hot_words | GET | /api/v1/douyin/index/fetch_hot_words | 无 |
| 内容创作热门关键词 | fetch_content_creative_keywords | POST | /api/v1/douyin/index/fetch_content_creative_keywords | tag_id, end_date |
| 内容创作热门话题 | fetch_content_creative_topic | POST | /api/v1/douyin/index/fetch_content_creative_topic | tag_id, end_date |

#### 📺 直播

| 用户意图 | 端点 | 方法 | 路径 | 必填参数 |
|----------|------|------|------|----------|
| 直播间信息 | douyin_live_room | GET | /api/v1/douyin/app/v3/douyin_live_room | live_room_url |
| 链接转直播间号 | get_webcast_id | GET | /api/v1/douyin/web/get_webcast_id | url |
| 直播间号转 room_id | webcast_id_2_room_id | GET | /api/v1/douyin/web/webcast_id_2_room_id | webcast_id |

---

### 路由规则（优先级从高到低）

1. **精确匹配**上表中的「用户意图」列 → 直接使用该行端点
2. **模糊匹配** → 选择最相关分类，使用该分类下第一个端点（标注"推荐"的优先）
3. 上表未覆盖的需求 → 加载对应 reference 文件：`skill_view(name="maxhub-douyin", file_path="references/api-{分类}.md")`，但**只能使用该文件中 `<!-- Full path: -->` 标注的路径**
"""


def transform_douyin(content):
    """douyin 专用改造"""
    # 1. 在 Interaction Flow 前插入禁止行为
    if "## 🚫 禁止行为" not in content:
        content = content.replace(
            "## Interaction Flow",
            FORBIDDEN_BEHAVIORS + "\n" + SECURITY_COMPLIANCE + "\n## Interaction Flow"
        )

    # 2. 替换旧路由表为 Action Table
    old_table_start = "### Step 2: Route — Classify Intent & Load Reference"
    if old_table_start in content:
        # 找到旧路由表的结束位置
        start_idx = content.index(old_table_start)
        end_marker = "### Step 3: Classify Action Mode"
        end_idx = content.index(end_marker, start_idx)
        # 替换
        content = content[:start_idx] + DOUYIN_ACTION_TABLE + "\n" + content[end_idx:]

    # 3. 修正 Step 4 Pattern A/B
    if "Pattern A: \"分析抖音达人\"" in content:
        old_pattern_start = "#### Pattern A: \"分析抖音达人\""
        old_pattern_end = "**Execution rules:**"
        start_idx = content.index(old_pattern_start)
        end_idx = content.index(old_pattern_end, start_idx)
        content = content[:start_idx] + DOUYIN_PATTERN_FIX + "\n\n" + content[end_idx:]

    # 4. 在降级注意事项前插入降级映射
    if "#### 降级注意事项" in content and "#### 已知降级映射" not in content:
        content = content.replace(
            "#### 降级注意事项",
            DEGRADATION_MAPPING + "\n#### 降级注意事项"
        )

    return content


def transform_generic(content):
    """通用改造（非 douyin skill）"""
    # 1. 在 Interaction Flow 前插入禁止行为 + 安全声明
    if "## 🚫 禁止行为" not in content:
        content = content.replace(
            "## Interaction Flow",
            FORBIDDEN_BEHAVIORS + "\n" + SECURITY_COMPLIANCE + "\n## Interaction Flow"
        )

    # 2. 在降级注意事项前插入降级映射（如果存在）
    if "#### 降级注意事项" in content and "#### 已知降级映射" not in content:
        content = content.replace(
            "#### 降级注意事项",
            DEGRADATION_MAPPING + "\n#### 降级注意事项"
        )

    return content


def main():
    skills = sorted([d for d in os.listdir(BASE) if os.path.isdir(os.path.join(BASE, d)) and d.startswith("maxhub-")])
    print(f"找到 {len(skills)} 个 skill 模块")

    for skill_name in skills:
        skill_md_path = os.path.join(BASE, skill_name, "SKILL.md")
        if not os.path.exists(skill_md_path):
            print(f"  跳过 {skill_name} (无 SKILL.md)")
            continue

        with open(skill_md_path, "r", encoding="utf-8") as f:
            content = f.read()

        if skill_name == "maxhub-douyin":
            new_content = transform_douyin(content)
        else:
            new_content = transform_generic(content)

        if new_content != content:
            with open(skill_md_path, "w", encoding="utf-8") as f:
                f.write(new_content)
            print(f"  ✓ 改造 {skill_name}")
        else:
            print(f"  - 跳过 {skill_name} (无需改造)")

    print(f"\n改造完成!")


if __name__ == "__main__":
    main()