# Recipes: 搜一搜 / 搜一搜（视频号）

> 本文件包含搜一搜领域中**与视频号相关**的编排 Recipe。公众号 / 文章搜索请改用 `maxhub-wechat-mp-search`。

---

## Recipe: search_to_video · 搜视频→下载

> ✋ 用户语义命中：「搜视频下载」「找视频号视频」
> 估算：2 次调用 · ~2K token · 跨文件链路

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| keyword | ✓ | string | length=1-100 |

按用户指定目标选取 N。候选不唯一且无法判断时，先请用户选择。

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| s1 | search_wechat | `keyword=$inputs.keyword, business_type=video, raw=false` | `$.data.items[N].exportId → export_id` | STOP |
| s2 | cross_ref:channels.md#get_video_detail | `export_id=$s1.export_id, raw=false` | `→ video_detail`，`$.data.id → object_id` | SKIP |

### Output
- search_results（必有）
- video_detail（可选；含媒体下载+解密密钥）

### Fallback
s1 空结果 → 告知用户"未搜到视频"；如需按时长/排序筛选，改用 `search_wechat_videos`

---

## Recipe: search_to_live · 搜直播→看详情

> ✋ 用户语义命中：「搜直播」「找直播」
> 估算：2 次调用 · ~2K token · 跨文件链路

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| keyword | ✓ | string | length=1-100 |

按用户指定目标选取 N。候选不唯一且无法判断时，先请用户选择。

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| s1 | search_wechat | `keyword=$inputs.keyword, business_type=live_stream, raw=false` | `→ live_results`；仅实际返回时提取 `live_id`（本地实测） | STOP |
| s2 | cross_ref:channels.md#get_live_detail | `live_id=$s1.live_id, raw=false` | `→ live_detail` | SKIP |

### Output
- search_results（必有）
- live_detail（可选）

### Fallback
直播垂类可能因账号或地区返回空结果，仍可能计费。空结果或没有明确 live_id 时停止，不推测 ID，不自动重试。
