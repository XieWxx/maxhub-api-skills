# Xiaohongshu Notes & Comments / 小红书 笔记与评论

Base URL: `https://www.aconfig.cn` · Auth: `Authorization: Bearer $MAXHUB_API_KEY`

## 本文件覆盖
笔记详情（图文/视频）、一级评论、二级评论（回复）—— 围绕"笔记"的全部读取入口。支持 App V2、Web V2、Web V3 三个版本。**note_id 与 author.user_id 多在本文件首步产出**，是其他链式调用的常见起点。

## 端点索引 (Endpoint Index)
| ID | 推荐度 | 一句话用途 | Method | Path | Risk |
|----|-------|----------|--------|------|------|
| get_note_detail | ⭐⭐⭐ 首选 | 用 note_id/分享链接统一获取图文或视频笔记详情（App V2） | GET | /api/v1/xiaohongshu/app_v2/get_note_detail | low |
| get_notes_detail_batch | ⭐⭐⭐ 批量 | 批量解析笔记详情（图文/视频通用，最多 20 条） | POST | /api/v1/xiaohongshu/app_v2/get_notes_detail_batch | low |
| get_image_note_detail | ⭐⭐ 保留 | 图文专用详情（当前不稳定，若失败请改用 get_note_detail） | GET | /api/v1/xiaohongshu/app_v2/get_image_note_detail | low |
| get_video_note_detail | ⭐⭐ 保留 | 视频专用详情（当前不稳定，若失败请改用 get_note_detail） | GET | /api/v1/xiaohongshu/app_v2/get_video_note_detail | low |
| get_note_comments | ⭐⭐⭐ 首选 | 用 note_id/分享链接 取笔记一级评论（App V2，支持排序/折叠） | GET | /api/v1/xiaohongshu/app_v2/get_note_comments | low |
| get_note_sub_comments | ⭐⭐ 条件 | 用 comment_id 取二级评论回复（App V2，仅当用户明确要"回复"） | GET | /api/v1/xiaohongshu/app_v2/get_note_sub_comments | low |
| fetch_note_detail | ⭐⭐ 降级 | 用 note_id/分享链接取笔记详情（Web V3，xsec_token 可选但建议传） | GET | /api/v1/xiaohongshu/web_v3/fetch_note_detail | low |

## 链式调用图谱 (Chain Recipes · 本文件内 + 跨文件)

| 用户目标 | 链路 | 字段流 (json_path → 下游参数) | 中间步失败时的容错 |
|---------|------|-------|-------------------|
| 看笔记 + 评论 | get_note_detail → get_note_comments | 已知 `note_id` 直接复用；仅当响应中存在 `$.data.note_id` 时提取 | 第 1 步失败：STOP；第 2 步失败：返回笔记详情 + "评论暂不可取" |
| 看评论 + 回复 | get_note_comments → get_note_sub_comments | `$.data.data.comments[].comment_id` → `comment_id` | 第 2 步失败：返回已有评论 + "回复缺失" |
| 看笔记 + 评论 + 回复 | get_note_detail → get_note_comments → get_note_sub_comments | note_id → comment_id 接力 | 任意中间步失败：返回截止失败前的数据 |
| 看笔记 + 作者主页 | get_note_detail → 跳转 `user.md` 的 get_user_info | 响应含 `$.data.user.user_id` 时传 `user_id` | 跨文件链路，详见 user.md |
| 分享链接 → 笔记详情 | get_note_detail（传 share_text） | share_text 直接入参 | 无需链式 |
| Web V3 笔记详情 | fetch_note_detail（需 xsec_token） | note_id + xsec_token 直接入参 | 缺 xsec_token → 改用 App V2 通用端点 |

## 跨 reference 链路 (In-Chain)
- **流入本文件**：`search.md` 的 `search_notes` 输出 `$.data.items[].note_id` → 本文件多个端点的 `note_id`
- **流入本文件**：`search.md` 的 `fetch_homefeed` 输出 `$.data.items[].note_id` → 本文件多个端点
- **流入本文件**：`user.md` 的 `get_user_posted_notes` 输出 `$.data.data.notes[].note_id` → 本文件
- **流入本文件**：`product.md` 的 `get_topic_feed` 输出 `$.data.notes[].note_id` → 本文件
- **流出本文件**：`$.data.user.user_id` → `user.md` 全部 user 系端点的 `user_id`
- **流出本文件**：`$.data.data.comments[].user.user_id` → `user.md`（评论者 user_id）

## 错误处理契约 (Error Contract · 本文件全端点共享)

> 端点级 ERR 表仅列出特殊覆盖项；通用规则见此处。
> **完整 HTTP 状态码语义与决策表见 [`param-mappings.md` § 3](./param-mappings.md#3-全-skill-错误处理总览-error-handling-overview)**

### 路径错误（404 / 410）⚠️ 防臆造前置自检
- **第 1 步：必须先做防臆造自检**（详见 [`param-mappings.md` § 3.1 (A)](./param-mappings.md#a-收到-404-时的自检清单-️-防路径臆造)）
  - 路径是否在 `endpoints_whitelist.yaml` 中？
  - Method、参数键名是否符合白名单？
  - 资源 ID（note_id/user_id/comment_id）是否来自合法响应字段？
- **第 2 步：自检通过后**才能判定"资源不存在" → **STOP**，向用户报告
- **禁止**：❌ 改路径段（app_v2→web_v2 试探）❌ 切换平台前缀 ❌ 拼接新路径 ❌ 自行修改 note_id 重试
- **替换**：参考 `param-mappings.md` 的"端点替换矩阵"

### 参数错误（400 / 422）⚠️ 防臆造前置自检
- **第 1 步：必须先做防臆造自检**（详见 [`param-mappings.md` § 3.1 (B)](./param-mappings.md#b-收到-400--422-时的自检清单-️-防参数与传参方式臆造)）
  - 参数名是否逐字符匹配 IN 表？无大小写/缩写/复数错？
  - 必填项是否齐全？oneOf 是否做到"至少传一个"？
  - 类型 / pattern / enum 是否严格匹配？
  - 传参方式（query vs body）是否正确？Authorization 头是否正确？
  - **是否有 IN 表外的臆造参数**？
- **第 2 步：自检通过后**
  - 若确认是参数问题：修正参数重试 → 最多重试 1 次 → 仍失败 STOP，❌ 禁止在 IN 表外凭空加参数。
  - 若参数完全合法，且上游返回**非参数错误**的服务端故障 400（如含 `Request failed. Please retry` / `You won't be charged` / `本次请求不会被扣费` 或响应附带 `fallback_hint`）：可按 `param-mappings.md` 的"端点替换矩阵"降级 1 次（如 App V2 → Web V3 `fetch_note_detail`），并在回复中说明。

### 鉴权错误（401）
- **行动**：**STOP**，提示用户检查或更换 API Key（https://www.aconfig.cn）

### 余额 / 付费（402）
- **行动**：**STOP**，告知用户充值（https://www.aconfig.cn）

### 权限错误（403）
- **行动**：**STOP**，按子场景告知用户去控制台处理

### 限流（429）
- **行动**：读 `Retry-After` 头退避；无该头时指数退避 + jitter；最多重试 2 次

### 服务故障（500/502/503/504）
- **行动**：等 3 秒重试 1 次 → 仍失败走端点级"降级/替换"列 → 无替换则 STOP

### 网络超时
- **行动**：**STOP**，向用户报告网络异常

### 业务错误（HTTP 200 且 `code != 0`）
- **行动**：读 `message_zh`/`message` 报告用户；不要把 `data` 当作有效数据；不要重试

---

## 端点详情

### get_note_detail — 统一获取笔记详情（图文/视频）

**Full path:** `/api/v1/xiaohongshu/app_v2/get_note_detail`
**Method:** GET · **Risk:** low

#### 用途
用一个 App V2 请求解析图文或视频笔记详情。笔记类型未知、搜索或列表中混有两种类型时优先使用。

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| note_id | string | oneOf(note_id, share_text) | 24 位 hex | 笔记 ID |
| share_text | string | oneOf(note_id, share_text) | xhslink.com 链接 | 分享链接 |

两者传其一；已有 `note_id` 时直接使用，避免重复解析分享链接。

#### 输出可链式字段 (OUT)
以实际响应为准。响应包含 `$.data.note_id` 时可用于评论查询；包含 `$.data.user.user_id` 时可用于作者查询。图文图片或视频媒体字段只在对应类型的响应中读取，缺失时不要臆造。

#### 错误处理 (ERR · 端点特化)
404/410 先按本文件的路径与参数自检规则处理；确认资源不存在或接口下线后停止。请求结果不明时停止，不自动调用专用端点重复计费。

---

### get_image_note_detail — 获取图文笔记详情

**Full path:** `/api/v1/xiaohongshu/app_v2/get_image_note_detail`
**Method:** GET · **Risk:** low

#### 用途
获取小红书图文笔记的完整详情，包含笔记内容、图片列表、作者信息、互动数据等。**链式调用的常见起点**——大多数 note_id 与 author.user_id 从此处产出。

#### 何时使用 / 不使用
- ✅ 用户提供 note_id 或分享链接，想看图文笔记详情
- ✅ 链式起点：取 note_id 或 author.user_id
- ❌ 想看视频笔记 → 用 `get_video_note_detail`
- ❌ 想看评论 → 直接用 `get_note_comments`（不要先调本端点再绕一圈）
- ❌ 想看作者其他笔记 → 用 `user.md` 的 `get_user_posted_notes`

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| note_id | string | oneOf(note_id, share_text) | 24 位 hex | 笔记ID，如 `697c0eee000000000a03c308` |
| share_text | string | oneOf(note_id, share_text) | xhslink.com 链接 | 分享链接，如 `http://xhslink.com/o/8GqargIxrko` |

> **二选一逻辑**：note_id 与 share_text 至少传一个。优先使用 note_id；两个参数如都携带则以 note_id 为准。

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| user.user_id | `$.data.user.user_id` | 作者用户 ID | user.md 全部 user 系端点 |
| interact_info | `$.data.interact_info` | 互动数据（点赞/收藏/评论数） | 用于决定是否调用评论端点 |

#### 错误处理 (ERR · 端点特化)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | 笔记不存在/已删除 | STOP | 0 | 无替代 |

---

### get_video_note_detail — 获取视频笔记详情

**Full path:** `/api/v1/xiaohongshu/app_v2/get_video_note_detail`
**Method:** GET · **Risk:** low

#### 用途
获取小红书视频笔记的完整详情，包含视频播放地址、封面图、作者信息、互动数据等。

#### 何时使用 / 不使用
- ✅ 用户提供 note_id 或分享链接，想看视频笔记详情
- ❌ 想看图文笔记 → 用 `get_image_note_detail`
- ❌ 不确定笔记类型 → 用 `get_note_detail`

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| note_id | string | oneOf(note_id, share_text) | 24 位 hex | 笔记ID |
| share_text | string | oneOf(note_id, share_text) | xhslink.com 链接 | 分享链接 |

> **二选一逻辑**：同 get_image_note_detail。

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| note_id | `$.data.note_id` | 笔记 ID | 同 get_image_note_detail |
| user.user_id | `$.data.user.user_id` | 作者用户 ID | user.md |
| video.media.stream | `$.data.video.media.stream` | 视频流地址 | 直接交付用户 |

#### 错误处理 (ERR · 端点特化)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | 笔记不存在/已删除 | STOP | 0 | 无替代 |
| 5xx | 服务故障 | 等 3s 重试 | ≤1 次 | 降级到 fetch_note_detail（Web V3，需 xsec_token） |

---

### get_note_comments — 获取笔记评论列表

**Full path:** `/api/v1/xiaohongshu/app_v2/get_note_comments`
**Method:** GET · **Risk:** low

#### 用途
获取指定笔记的一级评论列表（含分页），支持排序策略和折叠状态控制。

#### 何时使用 / 不使用
- ✅ 用户已知或已通过笔记详情取得 note_id，想看评论
- ✅ 链式中间步：为 get_note_sub_comments 提供 comment_id
- ❌ 想看二级回复 → 链式调用 → get_note_sub_comments
- ❌ 不知 note_id → 先调用笔记详情端点取 note_id

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| note_id | string | oneOf(note_id, share_text) | 24 位 hex | 笔记ID |
| share_text | string | oneOf(note_id, share_text) | xhslink.com 链接 | 分享链接 |
| cursor | string | no | — | 分页游标，首次请求留空 |
| index | integer | no | default=0 | 评论索引，首次请求传 0 |
| pageArea | string | no | enum=`UNFOLDED, FOLDED` | 折叠状态：UNFOLDED(展开), FOLDED(折叠)，默认 UNFOLDED |
| sort_strategy | string | no | enum=`default, latest_v2, like_count` | 排序策略，默认 latest_v2；`default` 不推荐（翻页可能丢评论） |

> **翻页说明**：首次请求 cursor 留空、index 传 0；翻页时传入上一次响应返回的 cursor、index、pageArea。

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| comments[].comment_id | `$.data.data.comments[].comment_id` | 一级评论 ID | get_note_sub_comments.comment_id |
| comments[].user.user_id | `$.data.data.comments[].user.user_id` | 评论者用户 ID | user.md user 系端点 |
| cursor | `$.data.data.cursor` | 分页游标（JSON 对象） | 同端点翻页 |

#### 错误处理 (ERR · 端点特化)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | note_id 不存在 | STOP | 0 | 无（评论无替代来源） |

---

### get_note_sub_comments — 获取笔记二级评论（回复）

**Full path:** `/api/v1/xiaohongshu/app_v2/get_note_sub_comments`
**Method:** GET · **Risk:** low

#### 用途
获取指定一级评论下的二级回复列表（含分页）。

#### 何时使用 / 不使用
- ✅ 已通过 get_note_comments 取得 comment_id，想看该评论的回复
- ❌ 不要传笔记的 note_id 作为 comment_id（会 404）

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| note_id | string | no | 24 位 hex | 笔记ID（与 share_text 二选一，辅助定位） |
| share_text | string | no | xhslink.com 链接 | 分享链接 |
| comment_id | string | **yes** | 24 位 hex | 父评论ID（必填），如 `699fb9930000000008030db6` |
| cursor | string | no | — | 分页游标，首次留空；翻页时从 `$.data.data.cursor` 提取 |
| index | integer | no | default=1 | 分页索引，首次传 1；翻页时从 `$.data.data.cursor` 提取 |

> **翻页说明**：响应中 `$.data.data.cursor` 为 JSON 对象，如 `{"cursor":"69a0c134000000000c00910d","index":3}`；翻页时分别提取 cursor 和 index 传入。

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| comments[].user.user_id | `$.data.data.comments[].user.user_id` | 回复者用户 ID | user.md |
| cursor | `$.data.data.cursor` | 分页游标（JSON 对象含 cursor+index） | 同端点翻页 |

#### 错误处理 (ERR · 端点特化)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | comment_id 不存在 | STOP | 0 | 无 |

---

### fetch_note_detail — 获取笔记详情（Web V3）

**Full path:** `/api/v1/xiaohongshu/web_v3/fetch_note_detail`
**Method:** GET · **Risk:** low

#### 用途
通过 Web V3 接口获取笔记详情（图文/视频通用）。`note_id` 与 `share_text` 二选一；`xsec_token` 为可选安全令牌（传入时成功率更高，不传也可获取大部分公开推荐笔记）。

#### 何时使用 / 不使用
- ✅ 有分享链接（`share_text`）或已提取 `xsec_token` 时使用
- ✅ App V2 端点（`get_note_detail` / `get_image_note_detail` / `get_video_note_detail`）不可用或返回非参数 400/5xx 时的降级选择
- ❌ 不确定图文/视频类型 → 本端点通用，无需区分

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| note_id | string | oneOf(note_id, share_text) | 24 位 hex | 笔记ID |
| share_text | string | oneOf(note_id, share_text) | xhslink.com / xiaohongshu.com 链接 | 小红书分享链接或整段分享文案（自带 xsec_token，推荐） |
| xsec_token | string | no | — | 安全令牌（可选，强烈建议有则传入；不传时部分非公开推荐笔记可能受限） |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| note_id | `$.data.note_id` | 笔记 ID | 本文件多端点 |
| user.user_id | `$.data.user.user_id` | 作者用户 ID | user.md |

#### 错误处理 (ERR · 端点特化)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | note_id 不存在或 xsec_token 无效 | STOP | 0 | 降级到 App V2 端点（无需 xsec_token） |
| 5xx | 服务故障 | 等 3s 重试 | ≤1 次 | 可安全重试时改用 get_note_detail（App V2） |

---
