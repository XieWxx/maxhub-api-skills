# Recipes: 搜一搜 / 搜一搜

> 本文件包含搜一搜领域中**与公众号相关**的编排 Recipe。视频号视频 / 直播搜索请改用 `maxhub-wechat-channels-search`。

---

## Recipe: search_to_mp · 搜公众号→看资料

> ✋ 用户语义命中：「搜公众号」「找公众号」
> 估算：2 次调用 · ~2K token · 跨文件链路

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| keyword | ✓ | string | length=1-100 |

按用户指定目标选取 N。候选不唯一且无法判断时，先请用户选择。

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| s1 | search_wechat | `keyword=$inputs.keyword, business_type=account, raw=false` | `$.data.items[N].jumpInfo.userName → username` | STOP |
| s2 | cross_ref:mp.md#get_mp_profile | `username=$s1.username, raw=false` | `→ profile` | SKIP |

### Output
- search_results（必有）
- profile（可选）

### Fallback
s1 空结果 → 告知用户"未搜到公众号"

---

## Recipe: search_to_articles · 搜公众号→看文章

> ✋ 用户语义命中：「搜文章列表」「按公众号名称找文章」
> 估算：2 次调用 · ~2K token · 跨文件链路

### Inputs
| name | required | type | constraint |
|------|---------|------|------------|
| keyword | ✓ | string | length=1-100 |

按用户指定目标选取 N。候选不唯一且无法判断时，先请用户选择。

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|---------------------------|--------|
| s1 | search_wechat | `keyword=$inputs.keyword, business_type=account, raw=false` | `$.data.items[N].jumpInfo.userName → username` | STOP |
| s2 | cross_ref:mp.md#get_mp_articles | `username=$s1.username, raw=false` | `→ articles` | SKIP |

### Output
- search_results（必有）
- articles（可选）

### Fallback
s1 空结果 → 告知用户"未搜到公众号"
