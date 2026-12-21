## Recipe: user_profile_with_posts · 用户资料+帖子

> ✋ 用户语义命中：「用户帖子」「领英帖子」「这个人发了什么」

### Inputs
| name | required | type | constraint |
|------|----------|------|-----------|
| username | yes | string | — |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|--------------------------|--------|
| 1 | v2_get_user_profile | username → url | $.data.username → uname | STOP |
| 2 | v2_get_user_posts | uname → url | — | 返回资料+"帖子暂不可取" |

### Output
- 用户资料（必有）
- 用户帖子列表（可选）

### Fallback
全部失败 → STOP，告知用户信息获取失败

---

## Recipe: user_top_card · 用户顶部卡片

> ✋ 用户语义命中：「用户概览」「用户简介」「快速了解」

### Inputs
| name | required | type | constraint |
|------|----------|------|-----------|
| username | yes | string | — |

### Atomic Steps
| step | atom | in_map | extract (json_path → var) | on_err |
|------|------|--------|--------------------------|--------|
| 1 | v2_get_user_profile | username → url | — | STOP |

### Output
- 用户概览资料（必有）

### Fallback
失败 → STOP
