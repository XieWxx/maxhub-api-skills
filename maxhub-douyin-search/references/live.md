# Douyin Live / 抖音直播

Base URL: `https://www.aconfig.cn` · Auth: `Authorization: Bearer $MAXHUB_API_KEY`

## 本文件覆盖

直播流数据（webcast_id / sec_uid / room_id 三种入口）、用户直播状态查询、直播间弹幕与 IM 消息、送礼排行、直播间商品信息、商品 SKU / 优惠券 / 评价、webcast_id 与 room_id 互转。**room_id 与 webcast_id 多在本文件首步产出**，是弹幕、送礼排行、商品信息等链式调用的常见起点。

> 🔒 **安全**：所有请求将 `MAXHUB_API_KEY` 和查询数据传输至 `https://www.aconfig.cn`。禁止在日志、提示词或客户端存储中暴露 API Key。部分端点接受 `cookie` 参数——仅在用户明确授权后才可传递。

---

## 端点索引 (Endpoint Index)

| ID | 推荐度 | 一句话用途 | Method | Path | Risk |
|----|-------|----------|--------|------|------|
| web_fetch_user_live_videos | ⭐⭐⭐ 首选 | 用 webcast_id 取直播流数据（**链式起点**） | GET | /api/v1/douyin/web/fetch_user_live_videos | low |
| web_fetch_user_live_videos_by_room_id_v2 | ⭐⭐ 条件 | 用 room_id 取直播流数据 V2 | GET | /api/v1/douyin/web/fetch_user_live_videos_by_room_id_v2 | low |
| web_fetch_user_live_videos_by_sec_uid | ⭐⭐ 条件 | 用 sec_uid 取用户直播流数据 | GET | /api/v1/douyin/web/fetch_user_live_videos_by_sec_uid | low |
| web_fetch_user_live_info_by_uid | ⭐⭐⭐ 首选 | 用 uid 查用户直播状态（**链式起点**） | GET | /api/v1/douyin/web/fetch_user_live_info_by_uid | low |
| web_webcast_id_2_room_id | ⭐⭐⭐ 首选 | webcast_id 转 room_id（**链式关键**） | GET | /api/v1/douyin/web/webcast_id_2_room_id | low |
| web_fetch_live_gift_ranking | ⭐⭐ 条件 | 取直播间送礼排行 | GET | /api/v1/douyin/web/fetch_live_gift_ranking | low |
| web_fetch_live_im_fetch | ⭐ 条件 | 取直播 IM 弹幕参数（需 user_unique_id） | GET | /api/v1/douyin/web/fetch_live_im_fetch | low |

---

## 链式调用图谱 (Chain Recipes)

> 当单个端点无法直接产出用户所需数据时，按下面链路组合调用。`字段流`列指明字段如何从上一步流向下一步，避免 Agent 臆造字段名。

| 用户目标 | 链路 | 字段流 (json_path → 下游参数) | 中间步失败时的容错 |
|---------|------|-------|-------------------|
| 看直播 + 送礼排行 | web_fetch_user_live_videos → web_fetch_live_gift_ranking | `$.data.room_id` → `room_id` | 第 1 步失败：STOP；第 2 步失败：返回直播流 + "排行暂不可取" |
| webcast_id → room_id → 直播流 | web_webcast_id_2_room_id → web_fetch_user_live_videos_by_room_id_v2 | `$.data.room_id` → `room_id` | 第 1 步失败：STOP |
| uid → 直播状态 + 直播流 | web_fetch_user_live_info_by_uid → web_fetch_user_live_videos_by_room_id_v2 | `$.data.room_id` → `room_id` | 第 1 步返回未开播：STOP，告知用户 |
| sec_uid → 直播流 | web_fetch_user_live_videos_by_sec_uid（直接调用） | — | 单步即可 |
| 用户主页 → 直播状态 | user.md → web_fetch_user_live_info_by_uid | `$.data.user.uid` → `uid` | 跨文件链路，详见 user.md |
| URL → webcast_id → room_id | tools.md → web_webcast_id_2_room_id | `$.data.webcast_id` → `webcast_id` | 跨文件链路，详见 tools.md |

---

## 跨 reference 链路 (In-Chain)

- **流入本文件**：`user.md` 的 `web_handler_user_profile` / `web_fetch_user_profile_by_uid` 输出 `$.data.user.uid` → 本文件 `web_fetch_user_live_info_by_uid` 的 `uid`
- **流入本文件**：`user.md` 的多个端点输出 `$.data.user.sec_uid` → 本文件 `web_fetch_user_live_videos_by_sec_uid` 的 `sec_uid`
- **流入本文件**：`tools.md` 的 `web_get_webcast_id` 输出 `$.data.webcast_id` → 本文件 `web_fetch_user_live_videos` 的 `webcast_id` / `web_webcast_id_2_room_id` 的 `webcast_id`

---

## 错误处理契约 (Error Contract · 本文件全端点共享)

> 端点级 ERR 表仅列出特殊覆盖项；通用规则见此处。
> **完整 HTTP 状态码语义与决策表见 [`param-mappings.md` § 3](./param-mappings.md#3-全-skill-错误处理总览-error-handling-overview)**

### 路径错误（404 / 410）⚠️ 防臆造前置自检
- **第 1 步：必须先做防臆造自检**（详见 [`param-mappings.md` § 3.1 (A)](./param-mappings.md#a-收到-404-时的自检清单-️-防路径臆造)）
  - 路径是否在 [`endpoints_whitelist.yaml`](./endpoints_whitelist.yaml) 中？
  - Method、参数键名是否符合白名单？
  - 资源 ID（room_id / webcast_id / author_id / product_id 等）是否来自合法响应字段？
- **第 2 步：自检通过后**才能判定"资源不存在" → **STOP**，向用户报告
- **禁止**：❌ 改路径段（app/v3→web 试探）❌ 切换平台前缀 ❌ 拼接新路径 ❌ 自行修改资源 ID 重试
- **替换**：参考 [`param-mappings.md`](./param-mappings.md) 的"端点替换矩阵"

### 参数错误（400 / 422）⚠️ 防臆造前置自检
- **第 1 步：必须先做防臆造自检**（详见 [`param-mappings.md` § 3.1 (B)](./param-mappings.md#b-收到-400--422-时的自检清单-️-防参数与传参方式臆造)）
  - 参数名是否逐字符匹配 IN 表？注意 `webcast_id` vs `room_id` 的区别
  - 必填项是否齐全？
  - 传参方式（query vs body）是否正确？Authorization 头是否正确？
  - **是否有 IN 表外的臆造参数**？
- **第 2 步：自检通过后**
  - 若确认是参数问题：修正参数重试 → 最多重试 1 次 → 仍失败 STOP，❌ 禁止在 IN 表外凭空加参数。
  - 若参数完全合法，且上游返回**非参数错误**的服务端故障 400（如含 `Request failed. Please retry` / `You won't be charged` / `本次请求不会被扣费` 或响应附带 `fallback_hint`）：可按 `param-mappings.md` 的"端点替换矩阵"降级 1 次，并在回复中说明。

### 鉴权错误（401）
- **行动**：**STOP**，提示用户检查或更换 API Key（https://www.aconfig.cn）

### 余额 / 付费（402）
- **行动**：**STOP**，告知用户充值（https://www.aconfig.cn）；不要自行重试

### 权限错误（403）
- **行动**：**STOP**，按子场景告知用户去控制台处理

### 限流（429）
- **行动**：读 `Retry-After` 头退避；无该头时按 `delay = min(8s, 2^attempt) * (0.5 + random*0.5)`；最多重试 2 次
- **禁止**：❌ 立即重试 ❌ 换端点（换端点不能解决限流）

### 服务故障（500/502/503/504）
- **行动**：等 3 秒重试 1 次 → 仍失败走端点级"降级/替换"列 → 无替换则 STOP

### 网络超时
- **行动**：**STOP**，向用户报告网络异常

### 业务错误（HTTP 200 且 `code != 0`）
- **行动**：读 `message_zh`/`message` 报告用户；不要把 `data` 当作有效数据；不要重试

### 直播特有：room_id 与 webcast_id 区别
- `webcast_id`：直播间号，从直播链接提取（如 `https://www.douyin.com/root/live/376034101029` 中的 `376034101029`）
- `room_id`：房间号，每次开播都会变化，与 webcast_id 不同
- `web_fetch_user_live_videos` 使用 `webcast_id`，`web_fetch_user_live_videos_by_room_id_v2` 使用 `room_id`
- 两者可通过 `web_webcast_id_2_room_id` 互转

### 直播特有：cookie 参数规则
- cookie 仅限用户明确授权后才可传递，禁止 Agent 自行构造或缓存

### 直播特有：弹幕端点说明
- 本 skill **不支持**实时直播推流 / WebSocket 长连接（详见 [`param-mappings.md` § 0.1](./param-mappings.md#01-本-skill-不支持的能力-out-of-scope)）

### 直播特有：商品评价翻页
- `count` 建议保持默认值 20
- `sort_type`：0 = 默认，1 = 最新

---

## 端点详情

---

### web_fetch_user_live_videos — 用 webcast_id 获取直播流数据

**Full path:** `/api/v1/douyin/web/fetch_user_live_videos`
**Method:** GET · **Risk:** low

#### 用途
用 webcast_id 获取直播流数据。**链式调用的常见起点**——room_id 和 author_id 多从此处产出，是送礼排行、商品列表等下游端点的入口。

#### 何时使用 / 不使用
- ✅ 用户提供 webcast_id（从直播链接提取的数字，如 `376034101029`）
- ✅ 链式起点：取 room_id 或 author_id
- ❌ 用户提供 room_id → 用 `web_fetch_user_live_videos_by_room_id_v2`
- ❌ 用户提供 sec_uid → 用 `web_fetch_user_live_videos_by_sec_uid`
- ❌ 想查用户是否在直播 → 用 `web_fetch_user_live_info_by_uid`

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| webcast_id | string | yes | 纯数字字符串 | 直播间 webcast_id，如 `376034101029`。获取方法：直播链接 `https://www.douyin.com/root/live/376034101029` 中最后一段数字 |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| webcast_id | `$.data.webcast_id` | 直播间号 | web_webcast_id_2_room_id |

#### 错误处理 (ERR)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | webcast_id 不存在 | STOP，告知用户 | 0 | 无替代 |
| 空响应 | 直播已结束或不存在 | STOP，告知用户直播可能已结束 | 0 | 尝试 `web_fetch_user_live_info_by_uid` 查直播状态 |
| 5xx | 服务故障 | 等 3s 重试 | ≤1 次 | 替换：`web_fetch_user_live_videos_by_room_id_v2`（需先通过 `web_webcast_id_2_room_id` 获取 room_id） |

---

### web_fetch_user_live_videos_by_room_id_v2 — 用 room_id 获取直播流数据 V2

**Full path:** `/api/v1/douyin/web/fetch_user_live_videos_by_room_id_v2`
**Method:** GET · **Risk:** low

#### 用途
用 room_id 获取直播流数据 V2 版本。当用户已有 room_id 时直接使用，无需先转换 ID。

#### 何时使用 / 不使用
- ✅ 用户提供 room_id（如 `7462723839303093032`）
- ✅ 从 `web_webcast_id_2_room_id` 或 `web_fetch_user_live_info_by_uid` 链式获取 room_id 后
- ❌ 用户提供 webcast_id → 先用 `web_webcast_id_2_room_id` 转换，或直接用 `web_fetch_user_live_videos`
- ❌ 用户提供 sec_uid → 用 `web_fetch_user_live_videos_by_sec_uid`

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| room_id | string | yes | 纯数字字符串 | 直播间 room_id，如 `7462723839303093032`。注意：room_id 每次开播都会变化 |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| modify_time | `$.data.modify_time` | 最后更新时间（≈开播时间） | 仅展示用，下播后不会重置为 0 |

#### 错误处理 (ERR)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | room_id 不存在 | STOP，告知用户 | 0 | 无替代 |
| 空响应 | 直播已结束 | STOP，告知用户 | 0 | 尝试 `web_fetch_user_live_info_by_uid` 查直播状态 |
| 5xx | 服务故障 | 等 3s 重试 | ≤1 次 | 替换：`web_fetch_user_live_videos`（需 webcast_id） |

---

### web_fetch_user_live_videos_by_sec_uid — 用 sec_uid 获取用户直播流数据

**Full path:** `/api/v1/douyin/web/fetch_user_live_videos_by_sec_uid`
**Method:** GET · **Risk:** low

#### 用途
用 sec_uid 获取指定用户的直播流数据。当用户已知某用户 sec_uid 并想查看其直播时使用。

#### 何时使用 / 不使用
- ✅ 用户提供 sec_uid 且想看该用户直播
- ✅ 从 user.md 链式获取 sec_uid 后查直播
- ❌ 用户提供 webcast_id → 用 `web_fetch_user_live_videos`
- ❌ 用户提供 room_id → 用 `web_fetch_user_live_videos_by_room_id_v2`
- ❌ 只想查用户是否在直播（不需要直播流） → 用 `web_fetch_user_live_info_by_uid`

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| sec_uid | string | yes | Base64 格式长字符串 | 用户 sec_uid，如 `MS4wLjABAAAAAIKOBr_x6p2fPVKOAhqG8LrC1lwwdWChifKEsl-TXFS-kGSGqpMBRexJdzoAfvUF` |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| webcast_id | `$.data.webcast_id` | 直播间号 | web_fetch_user_live_videos / web_webcast_id_2_room_id |

#### 错误处理 (ERR)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | sec_uid 不存在或用户未开播 | STOP，告知用户 | 0 | 尝试 `web_fetch_user_live_info_by_uid`（需 uid） |
| 空响应 | 用户未在直播 | STOP，告知用户可能未开播 | 0 | — |
| 5xx | 服务故障 | 等 3s 重试 | ≤1 次 | — |

---

### web_fetch_user_live_info_by_uid — 用 uid 查用户直播状态

**Full path:** `/api/v1/douyin/web/fetch_user_live_info_by_uid`
**Method:** GET · **Risk:** low

#### 用途
用 uid 查询用户当前直播状态。**链式起点**——当用户想了解某用户是否在直播时首选此端点，返回的 room_id 可用于后续直播流获取。

#### 何时使用 / 不使用
- ✅ 想查用户是否在直播（不需要直播流详情）
- ✅ 链式起点：先查直播状态，再取直播流
- ✅ 从 user.md 获取 uid 后查直播状态
- ❌ 已有 webcast_id / room_id → 直接用对应直播流端点
- ❌ 已有 sec_uid → 用 `web_fetch_user_live_videos_by_sec_uid` 一步获取

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| uid | string | yes | 纯数字字符串 | 用户数字 ID，可从 user.md 各端点获取 |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|

#### 错误处理 (ERR)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | uid 不存在 | STOP，告知用户 | 0 | 无替代 |
| 空数据 | 用户未在直播 | STOP，告知用户当前未开播 | 0 | — |
| 5xx | 服务故障 | 等 3s 重试 | ≤1 次 | — |

---

### web_webcast_id_2_room_id — webcast_id 转 room_id

**Full path:** `/api/v1/douyin/web/webcast_id_2_room_id`
**Method:** GET · **Risk:** low

#### 用途
将 webcast_id 转换为 room_id。**链式关键**——很多直播端点需要 room_id，而用户通常只有 webcast_id（从直播链接提取），此端点完成 ID 转换。

#### 何时使用 / 不使用
- ✅ 用户有 webcast_id 但需要 room_id
- ✅ 链式中间步：webcast_id → room_id → 其他直播端点
- ❌ 已有 room_id → 无需转换
- ❌ 想直接看直播流 → 用 `web_fetch_user_live_videos`（接受 webcast_id）

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| webcast_id | string | yes | 纯数字字符串 | 直播间号，如 `775841227732` |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|

#### 错误处理 (ERR)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | webcast_id 不存在 | STOP，告知用户 | 0 | 无替代 |
| 5xx | 服务故障 | 等 3s 重试 | ≤1 次 | — |

---

### web_fetch_live_im_fetch — 获取直播 IM 弹幕参数

**Full path:** `/api/v1/douyin/web/fetch_live_im_fetch`
**Method:** GET · **Risk:** low

#### 用途

#### 何时使用 / 不使用
- ✅ 需要获取弹幕连接的 IM 参数
- ✅ 配合 tools.md 的签名生成端点使用
- ❌ 只想看直播流数据 → 用 `web_fetch_user_live_videos` 等直播流端点
- ❌ 不需要弹幕功能 → 无需调用

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| room_id | string | yes | 纯数字字符串 | 直播间号，如 `7382517534467115826` |
| user_unique_id | string | yes | 纯数字字符串 | 用户唯一 ID，如 `7382524529011246630` |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|

#### 错误处理 (ERR)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 400 | room_id 或 user_unique_id 无效 | STOP，检查参数 | 0 | — |
| 404 | 直播间不存在 | STOP，告知用户 | 0 | — |
| 5xx | 服务故障 | 等 3s 重试 | ≤1 次 | — |

---

### web_fetch_live_gift_ranking — 获取直播间送礼用户排行

**Full path:** `/api/v1/douyin/web/fetch_live_gift_ranking`
**Method:** GET · **Risk:** low

#### 用途
获取直播间送礼用户排行榜。需要 room_id，通常从直播流端点链式获取。

#### 何时使用 / 不使用
- ✅ 想查看直播间送礼排行
- ✅ 已有 room_id（从直播流端点获取）
- ❌ 没有 room_id → 先通过直播流端点或 `web_webcast_id_2_room_id` 获取

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| room_id | string | yes | 纯数字字符串 | 直播间 room_id，如 `7356585666190461731` |
| rank_type | integer | no | 默认 30 | 排行类型 |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| 排行榜用户 sec_uid | `$.data.ranks[].sec_uid` | 送礼用户加密 ID | user.md 各端点 |

#### 错误处理 (ERR)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | room_id 不存在或直播已结束 | STOP，告知用户 | 0 | — |
| 5xx | 服务故障 | 等 3s 重试 | ≤1 次 | — |

---
