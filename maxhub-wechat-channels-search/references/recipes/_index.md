# Recipe Index / 编排索引

> 先看用户要什么结果、已有何种输入，再按语义选择任务。触发短语是例子，无需逐字命中。多目标可以合并，跳过已完成的步骤。只有缺少关键条件或无法确定目标时才询问。

> ⚠️ **范围声明**：本 skill 只覆盖微信视频号（Channels）及其相关搜索；公众号文章 / 账号 / 评论请改用 `maxhub-wechat-mp-search`。

## Recipe 分类索引

| recipe_id | display_name | trigger_keywords | steps | est_calls | file |
|-----------|-------------|-----------------|-------|-----------|------|
| sph_to_info | sph短号→账号信息 | "sph" "短号" "视频号ID" | 2 | 2 | recipes/channels.md |
| video_with_comments | 视频+评论 | "视频评论" "看评论" | 2 | 2 | recipes/channels.md |
| video_with_author | 视频+作者主页 | "视频作者" "谁发的" | 2 | 2 | recipes/channels.md |
| video_with_share | 视频+分享链接 | "分享视频" "分享链接" | 2 | 2 | recipes/channels.md |
| profile_with_collections | 主页+合集 | "合集" "视频合集" | 2 | 2 | recipes/channels.md |
| collection_with_videos | 合集+合集内视频 | "合集视频" "合集内容" | 1–2 | 1–2 | recipes/channels.md |
| profile_with_lives | 主页+直播回放 | "直播回放" "历史直播" | 2 | 2 | recipes/channels.md |
| search_to_video | 搜视频→下载 | "搜视频下载" "找视频号视频" | 2 | 2 | recipes/search.md |
| search_to_live | 搜直播→看详情 | "搜直播" "找直播" | 2 | 2 | recipes/search.md |

### 字段说明
- **recipe_id**：Recipe 唯一标识
- **display_name**：中文名，便于 Agent 理解
- **trigger_keywords**：用户语义命中关键词（Agent 用来识别该 Recipe）
- **steps**：原子步骤数
- **est_calls**：预估 API 调用次数
- **file**：Recipe 详情所在文件

---

## 🔗 Recipe 串联图谱 (Chain Graph)

> 仅在用户需要时继续。复用本次任务相同参数的成功结果，跳过已完成步骤。
> 当 agent 完成一个 recipe 后，可按本表继续调用下游 recipe，形成链式分析。
> 下表仅供发现相关任务。先核对目标任务的实际入参，不因图中存在关联就发起调用。不要重复付费查询。

| 已完成 Recipe | 输出字段 | 可继续 Recipe (按相关性排序) | 接力字段 |
|--------------|---------|----------------------------|---------|
| `sph_to_info` (sph短号→账号信息) | `username` | `profile_with_collections` (主页+合集) / `profile_with_lives` (主页+直播回放) | `username` |
| `video_with_comments` (视频+评论) | `object_id` | `video_with_share` (视频+分享链接) / `video_with_author` (视频+作者主页) | `object_id` |
| `video_with_share` (视频+分享链接) | `object_id` | `video_with_comments` (视频+评论) / `video_with_author` (视频+作者主页) | `object_id` |
| `video_with_author` (视频+作者主页) | `username` | `profile_with_collections` (主页+合集) / `profile_with_lives` (主页+直播回放) | `username` |
| `profile_with_collections` (主页+合集) | `topic_id` | `collection_with_videos` (合集+合集内视频) | `topic_id` |
| `collection_with_videos` (合集+合集内视频) | `object_id` | `video_with_comments` (视频+评论) / `video_with_share` (视频+分享链接) | `object_id` |
| `profile_with_lives` (主页+直播回放) | `object_id`，本地实测另有 `live_id` 时才可查直播详情 | 无（`fetch_live_detail` 为链路终点） | — |
| `search_to_video` (搜视频→下载) | `object_id` | `video_with_comments` (视频+评论) / `video_with_share` (视频+分享链接) | `object_id` |
| `search_to_live` (搜直播→看详情) | `live_id` | 无（直播详情为终点） | — |

**典型 3 步用法**：
1. 根据用户目标与现有参数选择必要步骤
2. 执行第 1 个 recipe，得到 Output 字段
3. 在本表查"已完成 Recipe"列 → 选合适的下游 → 核对接力字段后传参，无需问用户重复输入
