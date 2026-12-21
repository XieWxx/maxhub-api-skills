# Recipes: 视频号 / 视频号

> 本文件包含视频号领域的全部编排 Recipe。每个 Recipe 封装一个用户目标的多步链式调用。

---

## Recipe: sph_to_info · sph短号→账号信息

> ✋ 用户语义命中：「sph」「短号」「视频号ID」
> 估算：2 次调用 · ~2K token · 中间步不可降级

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| channel_id | ✓ | string | startsWith=`sph` |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| s1 | sph_to_username | `channel_id=$inputs.channel_id, raw=false` | `$.data.username → username` | STOP |
| s2 | get_channel_info | `username=$s1.username, raw=false` | `→ channel_info` | SKIP |

### Output
- username（必有）
- channel_info（可选）

### Fallback
s1 失败 → STOP

---

## Recipe: video_with_comments · 视频+评论

> ✋ 用户语义命中：「视频评论」「看评论」
> 估算：2 次调用 · ~2K token · 中间步可降级

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| object_id | ✓ | string | 纯数字；或 export_id / share_url |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| s1 | get_video_detail | `object_id=$inputs.object_id, raw=false` | `$.data.id → object_id` | STOP |
| s2 | get_video_comments | `object_id=$s1.object_id, raw=false` | `→ comments` | SKIP |

### Output
- video_detail（必有）
- comments（可选）

### Fallback
s2 失败 → 返回视频详情 + "评论暂不可取"

---

## Recipe: video_with_author · 视频+作者主页

> ✋ 用户语义命中：「视频作者」「谁发的」
> 估算：2 次调用 · ~2K token · 中间步可降级

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| object_id | ✓ | string | 纯数字；或 export_id / share_url |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| s1 | get_video_detail | `object_id=$inputs.object_id, raw=false` | `$.data.username → username` | STOP |
| s2 | get_ch_profile | `username=$s1.username, raw=false` | `→ profile` | SKIP |

### Output
- video_detail（必有）
- profile（可选）

### Fallback
s2 失败 → 返回视频详情 + "作者资料暂不可取"

---

## Recipe: video_with_share · 视频+分享链接

> ✋ 用户语义命中：「分享视频」「分享链接」
> 估算：2 次调用 · ~2K token · 中间步可降级

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| object_id | ✓ | string | 纯数字 |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| s1 | get_video_detail | `object_id=$inputs.object_id, raw=false` | `$.data.id → object_id` | STOP |
| s2 | get_share_url | `object_id=$s1.object_id, raw=false` | `$.data.share_url → share_url` | SKIP |

### Output
- video_detail（必有）
- share_url（可选）

### Fallback
s2 失败 → 返回视频详情 + "分享链接暂不可取"

---

## Recipe: profile_with_collections · 主页+合集

> ✋ 用户语义命中：「合集」「视频合集」
> 估算：2 次调用 · ~2K token · 中间步可降级

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| username | ✓ | string | `v2_...@finder` 格式 |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| s1 | get_ch_profile | `username=$inputs.username, raw=false` | `→ profile` | STOP |
| s2 | get_collections | `username=$inputs.username, raw=false` | `$.data.collections[N].topic_id → topic_id` | SKIP |

### Output
- profile（必有）
- collections（可选；空=暂无合集）

### Fallback
s2 空数据 → 返回资料 + "暂无合集"

---

## Recipe: collection_with_videos · 合集+合集内视频

> ✋ 用户语义命中：「合集视频」「合集内容」
> 估算：已有目标 ID 时 1 次，否则最多 2 次调用 · ~2K token · 中间步可降级

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| username | 无 topic_id 时必填 | string | `v2_...@finder` 格式 |
| topic_id | 可选 | string | 目标合集 ID，纯数字 |

已有目标 topic_id 时跳过 s1，直接用输入执行 s2。否则从 s1 结果中按用户指定的合集选择 N。无匹配时停止，多个候选无法区分时请用户选择，禁止默认取第一条。

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| s1 | get_collections | `username=$inputs.username, raw=false` | `$.data.collections[N].topic_id → topic_id` | STOP |
| s2 | get_collection_videos | `topic_id=$inputs.topic_id ?? $s1.topic_id, raw=false` | `→ videos`，`$.data.videos[N].id → object_id` | SKIP |

### Output
- collections（如有）
- videos（可选）

### Fallback
s2 失败 → 如有则返回合集列表 + "合集视频暂不可取"

---

## Recipe: profile_with_lives · 主页+直播回放

> ✋ 用户语义命中：「直播回放」「历史直播」
> 估算：2 次调用 · ~2K token · 中间步可降级

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| username | ✓ | string | `v2_...@finder` 格式 |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| s1 | get_ch_profile | `username=$inputs.username, raw=false` | `→ profile` | STOP |
| s2 | get_live_history | `username=$inputs.username, raw=false` | `→ lives`，`$.data.lives[N].id → object_id`（回放作品 ID）；仅实际含 live_id 时可取直播详情 | SKIP |

### Output
- profile（必有）
- lives（可选；空=暂无直播回放）

### Fallback
s2 空数据 → 返回资料 + "暂无直播回放"
