## Recipe: search_note_then_detail · 搜索笔记看详情

> ✋ 用户语义命中：「搜笔记」「找笔记」「搜笔记看详情」
> 估算：2 次调用 · ~2K token

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| keyword | yes | string | 搜索关键词 |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| 1 | search_notes | keyword → keyword | `$.data.items[].note_id` → note_id | STOP，告知未找到 |
| 2 | get_image_note_detail | note_id → note_id | — | 返回搜索概要 + "详情暂不可取" |

### Output
- 笔记详情（必有）
- 搜索结果列表（第 2 步失败时可选）

### Fallback
全部失败 → 告知用户关键词未命中，建议换词

---

## Recipe: note_detail_then_comments · 笔记详情加评论

> ✋ 用户语义命中：「笔记评论」「看评论」
> 估算：2 次调用 · ~2K token

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| note_id | yes | string | 24 位 hex |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| 1 | get_image_note_detail | note_id → note_id | `$.data.note_id` → note_id | STOP |
| 2 | get_note_comments | note_id → note_id | — | 返回笔记详情 + "评论暂不可取" |

### Output
- 笔记详情（必有）
- 评论列表（可选）

### Fallback
全部失败 → 告知笔记不存在

---

## Recipe: note_comments_then_replies · 评论展开回复

> ✋ 用户语义命中：「看回复」「评论回复」
> 估算：2 次调用 · ~2K token

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| note_id | yes | string | 24 位 hex |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| 1 | get_note_comments | note_id → note_id | `$.data.data.comments[].comment_id` → comment_id | STOP |
| 2 | get_note_sub_comments | comment_id → comment_id | — | 返回已有评论 + "回复缺失" |

### Output
- 评论列表（必有）
- 回复列表（可选）

### Fallback
全部失败 → 告知评论不可取

---

## Recipe: note_detail_then_author · 笔记看作者主页

> ✋ 用户语义命中：「作者」「博主主页」
> 估算：2 次调用 · ~2K token

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| note_id | yes | string | 24 位 hex |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| 1 | get_image_note_detail | note_id → note_id | `$.data.user.user_id` → user_id | STOP |
| 2 | cross_ref:user.md#get_user_info | user_id → user_id | — | 返回笔记详情 + "作者主页暂不可取" |

### Output
- 笔记详情（必有）
- 作者资料（可选）

### Fallback
全部失败 → 告知笔记不存在

---

## Recipe: user_notes_then_detail · 用户笔记看详情

> ✋ 用户语义命中：「博主笔记详情」
> 估算：2 次调用 · ~2K token

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| user_id | yes | string | 24 位 hex |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| 1 | get_user_posted_notes | user_id → user_id | `$.data.data.notes[].note_id` → note_id | STOP |
| 2 | cross_ref:note.md#get_image_note_detail | note_id → note_id | — | 返回笔记列表概要 |

### Output
- 笔记详情（必有）
- 笔记列表（第 2 步失败时可选）

### Fallback
全部失败 → 告知用户无笔记

---

## Recipe: homefeed_then_detail · 推荐看笔记详情

> ✋ 用户语义命中：「推荐」「首页推荐」
> 估算：2 次调用 · ~2K token

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| — | — | — | 无需输入 |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| 1 | fetch_homefeed | — | `$.data.items[].note_id` → note_id | STOP |
| 2 | cross_ref:note.md#get_image_note_detail | note_id → note_id | — | 返回推荐概要 |

### Output
- 推荐列表（必有）
- 笔记详情（可选）

### Fallback
全部失败 → 告知推荐暂不可取

---

## Recipe: share_link_to_detail · 分享链接看详情

> ✋ 用户语义命中：「分享链接」「打开链接」
> 估算：1 次调用 · ~1K token

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| share_text | yes | string | xhslink.com 链接 |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| 1 | get_image_note_detail | share_text → share_text | — | STOP |

### Output
- 笔记详情（必有）

### Fallback
全部失败 → 告知链接无效

---

## Recipe: full_note_with_comments_replies · 笔记全链路详情评论回复

> ✋ 用户语义命中：「完整笔记」「详情评论回复」
> 估算：3 次调用 · ~3K token

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| note_id | yes | string | 24 位 hex |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| 1 | get_image_note_detail | note_id → note_id | `$.data.note_id` → note_id | STOP |
| 2 | get_note_comments | note_id → note_id | `$.data.data.comments[].comment_id` → comment_id | 返回笔记详情 + "评论暂不可取" |
| 3 | get_note_sub_comments | comment_id → comment_id | — | 返回截止数据 + "回复缺失" |

### Output
- 笔记详情（必有）
- 评论列表（可选）
- 回复列表（可选）

### Fallback
全部失败 → 告知笔记不存在
