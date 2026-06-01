# maxhub-douyin 最优改进方案

## 核心诊断

当前 Skill 的根本问题是**信息分离**：SKILL.md 只有端点名，路径藏在 reference 文件里。
Agent 必须"猜 → 404 → 查 reference → 重试"三步走，每一步都可能出错。

**最优解法：将路径信息提升到 SKILL.md 中，让 Agent 从路由阶段就能直接发起正确请求。**

---

## 改动一：删除旧路由表，替换为自包含 Action Table

### 问题

现有路由表（第 149-164 行）结构：

```
| 分组 | trigger 词 | reference 文件 | 端点名列表（无路径） |
```

每个端点名只是文字，Agent 不知道它对应哪个 URL。

### 方案

**删除整张旧路由表**，替换为一张自包含的 Action Table。这张表直接嵌入 SKILL.md，
包含调用所需的一切：触发词、HTTP 方法、完整路径、参数。

```markdown
### Step 2: 匹配端点

根据用户意图，从下表中找到匹配的端点，**直接使用表中标注的完整路径发起请求**。
禁止自行拼接或猜测路径。

#### 🔥 热榜

| 用户意图 | 端点 | 方法 | 路径 | 必填参数 | 说明 |
|----------|------|------|------|----------|------|
| 热搜榜、抖音热榜 | fetch_hot_search_result | GET | /api/v1/douyin/web/fetch_hot_search_result | 无 | 返回当前热搜 TOP 50 |
| 热点总榜 | fetch_hot_total_list | GET | /api/v1/douyin/billboard/fetch_hot_total_list | page, page_size, type | type: snapshot/range |
| 上升热点 | fetch_hot_rise_list | GET | /api/v1/douyin/billboard/fetch_hot_rise_list | page, page_size, order | order: rank/rank_diff |
| 同城热点 | fetch_hot_city_list | GET | /api/v1/douyin/billboard/fetch_hot_city_list | page, page_size, order, city_code | city_code 从 fetch_city_list 获取 |
| 挑战榜 | fetch_hot_challenge_list | GET | /api/v1/douyin/billboard/fetch_hot_challenge_list | page, page_size | — |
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

1. **精确匹配**上表中的「用户意图」列 → 直接使用该行动端点
2. **模糊匹配** → 选择最相关分类，使用该分类下第一个端点（标注"推荐"的优先）
3. 上表未覆盖的需求 → 加载对应 reference 文件：`skill_view(name="maxhub-douyin", file_path="references/api-{分类}.md")`，但**只能使用该文件中 `<!-- Full path: -->` 标注的路径**
```

---

## 改动二：删除已废弃端点

### 在 reference 文件中标记 + 从 Action Table 中排除

**`references/api-search.md` 第 820 行**，废弃标注改为：

```markdown
> ⛔ **已废弃**（返回 400）。替代端点: `fetch_hot_search_result`，路径: `GET /api/v1/douyin/web/fetch_hot_search_result`。请勿使用此接口。
```

**`references/api-video.md` 第 3121 行**，废弃标注改为：

```markdown
> ⛔ **已废弃**（返回 404）。替代端点: `fetch_video_comments`，路径: `GET /api/v1/douyin/web/fetch_video_comments`。参数名仍为 `aweme_id`。请勿使用此接口。
```

---

## 改动三：在 SKILL.md 顶部增加硬性禁止规则

在 `## Interaction Flow` 之前插入：

```markdown
## 🚫 禁止行为（违反将导致 404/400）

以下行为严格禁止，违反一次就浪费用户一次 API 调用：

| 禁止行为 | 正确做法 |
|----------|----------|
| ❌ 自行拼接路径（如 `/api/v1/douyin/search/xxx`） | ✅ 使用 Action Table 或 `<!-- Full path: -->` 中的路径 |
| ❌ 猜测参数名（如把 `aweme_id` 写成 `video_id`） | ✅ 使用 Action Table 或 reference 文件中的参数名 |
| ❌ 假设 v1/v2/v3 参数兼容 | ✅ 降级时重新读取对应版本的参数文档 |
| ❌ 调用 `fetch_hot_search_list` 或 `app/v3/fetch_video_comments` | ✅ 使用替代端点（见废弃标注） |
| ❌ 看到 404 后盲目重试 | ✅ 检查路径是否与文档一致，不一致则修正；一致则按降级映射切换 |

**记忆口诀：表里有的直接用，表里没有查 reference，reference 只看 `<!-- Full path: -->`**
```

---

## 改动四：完善执行流程中的端点引用

`### Step 4: Plan & Execute` 中的 Pattern A 和 Pattern B 使用了不存在的端点名：

```markdown
# 当前（错误）
1. 搜索用户 → fetch_user_info → 获取基本信息    ← 端点不存在
2. 获取作品 → fetch_user_post_videos → 获取视频列表
3. 星图数据 → fetch_kol_base_info → 星图达人信息

# 当前（错误）
1. 热搜榜 → fetch_hot_search → 热搜数据          ← 端点不存在
2. 视频热榜 → fetch_video_hot_list → 视频排行     ← 端点不存在
3. 话题热榜 → fetch_topic_hot_list → 话题排行     ← 端点不存在
```

**改为使用 Action Table 中真实存在的端点：**

```markdown
#### Pattern A: "分析抖音达人"

1. 搜索用户 → `fetch_user_search_v2`（POST /api/v1/douyin/user/fetch_user_search_v2）→ 获取 sec_user_id
2. 用户主页 → `handler_user_profile_v4`（GET /api/v1/douyin/app/v3/handler_user_profile_v4）→ 基本信息
3. 获取作品 → `fetch_user_post_videos`（GET /api/v1/douyin/app/v3/fetch_user_post_videos）→ 视频列表
4. 星图数据 → `get_xingtu_kolid_by_sec_user_id` 转换 → `kol_base_info_v1`（GET /api/v1/douyin/xingtu/kol_base_info_v1）

#### Pattern B: "抖音热榜分析"

1. 热搜榜 → `fetch_hot_search_result`（GET /api/v1/douyin/web/fetch_hot_search_result）
2. 热点总榜 → `fetch_hot_total_list`（GET /api/v1/douyin/billboard/fetch_hot_total_list）
3. 上升热点 → `fetch_hot_rise_list`（GET /api/v1/douyin/billboard/fetch_hot_rise_list）
```

---

## 改动五：增加降级映射表

在 `#### 降级注意事项` 之前插入：

```markdown
#### 已知降级映射

404/500/410 时，按此表切换到替代端点。每个映射都经过验证，不要自己发明降级路径。

| 失败端点 | 失败原因 | 降级端点 | 降级路径 | 注意事项 |
|----------|----------|----------|----------|----------|
| fetch_one_video_v3 | 404 | fetch_one_video_v2 | GET /api/v1/douyin/app/v3/fetch_one_video_v2 | 参数格式相同 |
| fetch_one_video_v2 | 404 | fetch_one_video | GET /api/v1/douyin/app/v3/fetch_one_video | 参数格式相同 |
| fetch_general_search_v1 | 500 | fetch_general_search_v2 | POST /api/v1/douyin/search/fetch_general_search_v2 | 参数格式相同 |
| handler_user_profile_v4 | 404 | handler_user_profile_v3 | GET /api/v1/douyin/app/v3/handler_user_profile_v3 | 参数格式相同 |

> 废弃端点（文档标注 ⛔）不在降级范围内——它们已永久不可用，应使用替代端点。
```

---

## 改动总结

| # | 位置 | 改动 | 行数变化 | 效果 |
|---|------|------|----------|------|
| 1 | SKILL.md L149-164 | 删除旧路由表，替换为自包含 Action Table | -15 +~80 | Agent 拿到路径即调用，零猜测 |
| 2 | SKILL.md L110 前 | 新增「禁止行为」节 | +~15 | 硬约束，防止 Agent 自由发挥 |
| 3 | SKILL.md L176-186 | 修正 Pattern A/B 中的虚构端点名 | ~10 行修改 | 执行流程可实际运行 |
| 4 | SKILL.md L317 前 | 新增降级映射表 | +~15 | 404 时知道该往哪降级 |
| 5 | references/api-search.md L820 | 废弃标注补全替代端点+路径 | 1 行修改 | Agent 看到废弃不会卡住 |
| 6 | references/api-video.md L3121 | 废弃标注补全参数说明 | 1 行修改 | 同上 |

**总计：SKILL.md 约 +100 行 / -15 行，两个 reference 文件各改 1 行。**

---

## 预期效果

| 指标 | 改前 | 改后 |
|------|------|------|
| "查热搜" 首次调用成功率 | ~30%（需猜路径→查 reference→重试） | ~95%（Action Table 直接有路径） |
| "查热搜" 需要加载 reference 文件 | 是（api-search.md 或 api-trending.md） | 否（Action Table 自包含） |
| trigger 词歧义 | "热搜"命中 Search+Trending 两个分组 | 无歧义，精确映射 |
| 废弃端点被调用概率 | 高（路由表仍列出） | 零（Action Table 不包含） |
| 虚构端点名 | 存在（Step 4 Pattern 中有 3 个） | 零 |
