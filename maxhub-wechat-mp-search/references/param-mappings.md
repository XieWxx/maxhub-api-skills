# Param & Field Mapping Index / 参数与字段映射索引

Skill: `maxhub-wechat-mp-search` · Base URL: `https://www.aconfig.cn` · Version: `1.0.0`

> 本文件不重复端点完整说明（详见各 reference 文件），仅承担六个职能：
> 1. **全局红线 + 不支持能力清单**：防臆造的最强约束
> 2. **端点路由索引**：按 ID 快速定位 reference 文件
> 3. **字段流字典**：跨端点链式调用的字段索引
> 4. **错误处理总览 + 端点替换矩阵**：全 skill 共享的错误策略
> 5. **路径合法性硬校验**：以 `endpoints_whitelist.yaml` 为唯一可信源
> 6. **SKILL 更新机制**：版本检查 + GitHub 更新，详见 [`update.md`](./update.md)

---

## 0. 全局红线 (Global Forbidden) — 强制约束

> 以下规则**最高优先级**，任何端点级 ERR 表都不得突破。

1. **路径禁止臆造**：所有路径必须逐字符匹配 [`endpoints_whitelist.yaml`](./endpoints_whitelist.yaml)；不在清单中 → **STOP**，禁止"换一个版本试试"、"改一改路径段试试"、"把 v1 改成 v2 试探"。（**两项可信例外**：① MCP 模式下以 `maxhub_list_endpoints` 实时返回为准，服务端 `priority` 高于本地星级；② HTTP 模式下若服务端返回 `fallback_hint` 或 `X-MaxHub-Fallback-Endpoint`，该替代路径视为可信，允许按提示调用 1 次。）
2. **404 / 400 必须先做防臆造自检**：见 [§ 3.1](#-31-防臆造自检清单404--400-处理前置步骤)，绕过自检直接重试或改路径都属于违反防臆造红线。
3. **所有端点均为 POST**：本 skill 除余额查询外全部为 POST 方法，参数放 request body（JSON），**禁止**放 query string。
4. **所有端点 risk=high**：公众号/搜一搜接口均涉及付费调用，每次调用均消耗配额；**调用前应确认参数正确**，避免无效扣费。
5. **找不到能力必须 STOP 并告知用户**：用户请求本 skill 不支持的能力（见下方"不支持能力清单"）→ 直接告知，**禁止**用其他端点拼凑伪造结果。
6. **替换/降级前必须显式告知用户**：例如"由于 X 失败，已切换到 Y，数据完整度可能下降"；禁止静默降级。
7. **404 / 410 强制 STOP**：禁止 Agent 自行修改路径段后重试。**自检通过 + 持续 404** 时才建议用户更新 SKILL（详见 [`update.md`](./update.md)）。
8. **业务 `code != 0` 不重试**：业务错误（配额、合规、权限）不会因重试改变，必须读 `message_zh` 报告用户。
9. **仅 404 / 410 + 自检通过**才建议用户更新 SKILL：401 / 402 / 403 / 网络错**不是** SKILL 版本问题，禁止误导用户更新。
10. **超时设置**：所有端点因微信服务器原因响应较慢，客户端 timeout 必须 ≥ 30 秒；设置过小会造成已扣费但收不到响应。

---

## 0.1 本 skill 不支持的能力 (Out of Scope)

> 用户请求以下功能时，**直接告知不支持并 STOP**。**禁止**用现有端点"拼凑"或"模拟"：

| 不支持的能力 | 说明 |
|------------|------|
| 发布 / 删除 / 编辑公众号文章 | 无写入端点 |
| 发送 / 回复评论，点赞 / 在看 / 收藏 / 转发 | 无社交互动写入端点 |
| 关注 / 取消关注公众号，修改公众号资料 | 无对应端点 |
| 充值 / 计费查询 / 配额查询 | 在 https://www.aconfig.cn 控制台查询 |
| OAuth 用户授权操作 | 本 skill 仅支持 API Key 模式 |
| 视频号视频 / 直播 / 合集 / 账号数据 | 不属于本 skill，请改用 `maxhub-wechat-channels-search` |
| 小程序相关操作 | 本 skill 不覆盖小程序 |

> 遇到上述请求 → 直接回复用户"本 skill 暂不支持此能力"，并说明可用的替代 skill，**禁止**伪造成结果。

---

## 0.2 原子化 + 编排入口 (Atomic & Orchestration)

> - **原子层**：[`atoms/_index.md`](./atoms/_index.md) — 每个端点封装为原子
> - **编排层**：[`recipes/_index.md`](./recipes/_index.md) — 每个用户目标封装为 Recipe
> - **推荐流程**：用户语义 → `recipes/_index.md` 匹配 Recipe → 按 Recipe 的 Atomic Steps 调用原子

---

## 0.4 📍 endpoints_whitelist.yaml 域内导航 (Loading Map)

> **禁止全文加载**——用 `grep '<endpoint_id>' references/endpoints_whitelist.yaml` 一次确认 id 存在即可。

| 域 (Domain) | 端点数 | 加载命令 |
|------------|-------|---------|
| `微信公众号 / WeChat MP (mp.md)` | 9 | `sed -n '20,97p' references/endpoints_whitelist.yaml` |
| `微信搜一搜 / WeChat Search (search.md)` | 1 | `sed -n '98,117p' references/endpoints_whitelist.yaml` |
| `MaxHub Meta API` | 1 | `sed -n '118,124p' references/endpoints_whitelist.yaml` |

## 1. 端点路由索引 (Endpoint Routing Index)

### 微信公众号 (mp.md)

| ID | 一句话用途 | Reference File | Method | Risk |
|----|----------|---------------|--------|------|
| fetch_article_detail | 用文章 URL 取文章详情（正文/标题/作者/封面/发布时间） | mp.md | POST | high |
| fetch_article_stats | 用文章 URL 取互动数据（阅读/点赞/在看/分享/收藏/评论数） | mp.md | POST | high |
| fetch_article_comments | 用文章 URL 取一级评论（含翻页） | mp.md | POST | high |
| fetch_comment_replies | 用 content_id 取二级回复 | mp.md | POST | high |
| fetch_related_articles | 用文章 URL 取关联文章 | mp.md | POST | high |
| fetch_article_ad | 用文章 URL 取内嵌广告信息 | mp.md | POST | high |
| fetch_account_profile | 用 gh_username 取公众号资料页 | mp.md | POST | high |
| fetch_account_articles | 用 gh_username 取公众号历史文章列表（含翻页） | mp.md | POST | high |
| fetch_account_services | 用 gh_username 取公众号自定义菜单/服务入口 | mp.md | POST | high |

### 微信搜一搜 (search.md)

| ID | 一句话用途 | Reference File | Method | Risk |
|----|----------|---------------|--------|------|
| fetch_search | 用关键词搜索公众号 / 文章（all / account / article） | search.md | POST | high |

---

## 2. 字段流字典 (Field Flow Dictionary)

> 当用户需要的数据需要"先 A 再 B"才能取到时，查此表确认字段如何传递，避免臆造字段名。

### `url` — 公众号文章链接（`https://mp.weixin.qq.com/s/...` 或带 `__biz` 长链）
- **可作为输入（IN）**：`fetch_article_detail` / `fetch_article_stats` / `fetch_article_comments` / `fetch_comment_replies` / `fetch_related_articles` / `fetch_article_ad`
- **产出（OUT）**：`fetch_search` (business_type=article) → `$.data.items[N].url`；`fetch_account_articles` → 文章条目 URL

### `content_id` — 公众号一级评论 ID（纯数字）
- **产出**：`fetch_article_comments` → `$.data.comments[N].content_id`
- **输入**：`fetch_comment_replies`

### `username` (gh_username) — 公众号用户名（`gh_...` 格式）
- **产出（OUT）**：
  - `fetch_article_detail` → `$.data.content.user_name`
  - `fetch_search` (business_type=account) → `$.data.items[N].jumpInfo.userName`
- **可作为输入（IN）**：`fetch_account_profile` / `fetch_account_articles` / `fetch_account_services`

### `buffer` — 翻页游标（公众号评论）
- **产出/输入**：`fetch_article_comments`（下一次调用使用上次响应的 `$.data.buffer`）

### `cursor` — 搜一搜翻页
- 搜索首页留空。有下一页时将 `$.data.cursor` 原样传给同一查询，勿使用 offset 替代。游标为空或重复时停止。

### `offset` — 公众号文章列表 / 评论回复
- 按对应接口的分页定义取值。二级回复仅在 `has_more=true` 时传入上页的 `next_offset`，缺失或重复则停止。

### `comment_id` — 文章级评论标识
- 从同一文章的 `$.data.content.comment_id` 或评论页的 `$.data.comment_id` 获取，可供评论与回复接口复用。不可替代单条评论的 `content_id`。

---

## 3. 全 skill 错误处理总览 (Error Handling Overview)

### HTTP 状态码权威定义（MaxHub API 官方）

| HTTP 状态码 | 官方含义 | 细分场景 |
|------------|---------|---------|
| **400 Bad Request** | 请求格式错误或参数不正确 | 参数缺失 / 类型错 / 格式不符 / 互斥参数同时传 |
| **401 Unauthorized** | API 令牌身份无效 | API 令牌无效 / 缺少 / 过期 / 未激活 / 用户不存在 |
| **402 Payment Required** | 余额不足 / 付费路由 | 余额不足，允许使用免费额度 / 不接受免费额度 |
| **403 Forbidden** | 已认证但无权限 | 缺少路由访问权限 / 账户已禁用 / 邮箱未验证 / API Token 权限不足 |
| **404 Not Found** | 路由数据未找到 | 路径不在白名单 / 端点已下线 / 资源不存在或已删除 |
| **422 Unprocessable Entity** | 参数校验失败 | business_type 不合法 / 格式不符 |
| **429 Too Many Requests** | 请求速率超限 | 请求速度过快（读 `Retry-After` 头退避） |
| **500 Internal Server Error** | 服务器内部错误 | 服务异常（含 502/503/504） |

### 错误码 → 行动 → 修复链接（决策表）

| HTTP 码 | 子场景 | 行动 | 重试 | 修复链接 / 文档 |
|--------|-------|------|------|---------------|
| **400** | 参数错 | **先做 §3.1 防臆造自检 (B)** → 修正参数后重试 1 次；仍失败 STOP | ≤1 次 | 查端点 reference IN 表 |
| **401** | API 令牌无效 / 缺失 / 过期 / 未激活 / 用户不存在 | **STOP**，提示用户检查或更换 API Key | 0 | https://www.aconfig.cn |
| **402** | 余额不足（允许免费额度） | 告知用户当前免费额度已耗尽，可选择充值 | 0 | https://www.aconfig.cn |
| **402** | 余额不足（不接受免费额度） | 告知用户该端点为付费路由，必须充值 | 0 | https://www.aconfig.cn |
| **403** | 缺少路由访问权限 / API Token 权限不足 | **STOP**，提示用户当前 Token 无该端点权限 | 0 | https://www.aconfig.cn |
| **403** | 账户已禁用 / 邮箱未验证 | **STOP**，提示用户去控制台处理 | 0 | https://www.aconfig.cn |
| **404** | 路径不在白名单（疑似 Agent 臆造） | **先做 §3.1 防臆造自检 (A)** → 自检失败则 STOP | 0 | 查 [`endpoints_whitelist.yaml`](./endpoints_whitelist.yaml) |
| **404** | 资源不存在（文章/账号等） | **先做 §3.1 防臆造自检 (A)** → 通过后告知用户资源不存在 | 0 | — |
| **410** | 端点已下线 | **先做 §3.1 防臆造自检 (A)** → 通过后 STOP；建议用户更新 SKILL | 0 | 查 [`update.md`](./update.md) |
| **422** | 参数校验失败 | **先做 §3.1 防臆造自检 (B)** → 修正后重试 1 次 | ≤1 次 | 查端点 reference IN 表 |
| **429** | 限流 | 读 `Retry-After` 头退避；无该头时指数退避 + jitter；最多重试 2 次 | ≤2 次 | https://www.aconfig.cn |
| **500/502/503/504** | 服务故障 | 等 3 秒重试 1 次；仍失败走"端点替换矩阵" | ≤1 次 | — |
| **网络超时 / DNS 失败** | 网络异常 | **STOP**，向用户报告网络问题 | 0 | — |
| **HTTP 200 + `code != 0`** | 业务层错误 | 读 `message_zh` 告知，不重试 | 0 | — |

---

### § 3.1 防臆造自检清单（404 / 400 处理前置步骤）

> 收到 **404** 或 **400** 时，Agent **必须**先按对应清单完成自检。绕过自检直接重试或改路径都属于违反防臆造红线。

#### (A) 收到 **404** 时的自检清单 — 防路径臆造

1. **路径白名单逐字符比对**：与 [`endpoints_whitelist.yaml`](./endpoints_whitelist.yaml) 的 `endpoints[].path` 完全相等？不在 → STOP
2. **Method 比对**：是否等于清单中的 `method`？（本 skill 除余额外全部为 POST）不等 → STOP
3. **参数键名比对**：所有 body 键名是否都在该端点的 `required` ∪ `optional` 中？有清单外参数 → STOP
4. **资源 ID 来源溯源**：`url` / `username` / `content_id` 是否真实来自之前某个端点的**响应字段**？编造的 → STOP
5. **以上全通过** → 才可判定"资源不存在"，向用户报告，**STOP**

#### (B) 收到 **400 / 422** 时的自检清单 — 防参数与传参方式臆造

1. **参数名严格比对**：是否**逐字符**等于端点 IN 表中的 `name`？（`contentId` vs `content_id`）
2. **必填项齐全**：IN 表标 `yes` 的参数是否都已传？
3. **类型与格式严格匹配**：`url` 是否为 `https://mp.weixin.qq.com/s/...`；`username` 是否为 `gh_...`；`content_id` 是否为纯数字
4. **传参方式正确**：参数放 request body（JSON），**禁止** query string；Authorization 为 `Bearer $MAXHUB_API_KEY`
5. **没有臆造参数**：是否传入 IN 表未列出的参数？
6. **以上全通过** → 才可按 `message_zh` 进一步排查

---

### 重试策略矩阵

| 错误类型 | 最大重试 | 退避算法 | 是否换端点 |
|---------|---------|---------|----------|
| 400 / 422 参数错 | 1 次（修正参数后） | 立即 | 不换端点 |
| 401 / 402 / 403 | 0 | — | STOP |
| 404 / 410 路径错或资源不存在 | 0 | — | 不改路径，可走"端点替换矩阵" |
| 429 限流 | 2 次 | Retry-After 优先；否则 `min(8s, 2^n) * (0.5 + random*0.5)` | 不换端点 |
| 5xx 服务错误 | 1 次 | 固定 3s | 走"端点替换矩阵" |
| 网络超时 / DNS | 0 | — | STOP |
| 业务 `code != 0` | 0 | — | 读 `message_zh` 报告 |

### 降级策略原则
1. **数据完整度降级**：详情接口失败 → 列表接口取相同字段（少几个字段，必须显式告知用户）
2. **数据时效降级**：实时接口失败 → 命中 `cache_url` 取缓存数据（注意时效性）
3. **维度降级**：账号详情失败 → 改用 fetch_search 取概要

### 链式调用容错原则
- **第 1 步失败** → 整条链 **STOP**
- **中间步失败** → 返回截止前已有的数据 + **显式告知**用户缺失了哪一段
- **最后步失败** → 返回前序数据 + 告知最终步未完成

---

## 4. 端点替换矩阵 (Endpoint Substitution Matrix)

> 当首选端点持续 5xx / 返回非参数错误的上游 400（如 `Request failed. Please retry`、`本次请求不会被扣费` 或含 `fallback_hint`） / 数据为空时，按此表寻找语义相近的替代端点。

| 首选端点 | 替代端点 | 替代条件 | 数据差异 |
|---------|---------|---------|---------|
| fetch_article_detail | fetch_account_articles（已知 gh_username） | 从文章列表中匹配 URL | 缺正文/作者详情，仅标题/摘要 |
| fetch_article_stats | 无替代 | — | 互动数据无替代来源，失败直接 STOP |
| fetch_article_comments | 无替代 | — | 评论无替代来源 |
| fetch_comment_replies | 无替代 | — | 回复无替代来源 |
| fetch_related_articles | 无替代 | — | 关联文章无替代来源 |
| fetch_article_ad | 无替代 | — | 广告信息无替代来源 |
| fetch_account_profile | fetch_search (business_type=account) | 用公众号名搜索取概要 | 字段更少，可能命中重名 |
| fetch_account_articles | 无替代 | — | 文章列表无替代来源 |
| fetch_account_services | 无替代 | — | 服务菜单无替代来源 |
| fetch_search | 无替代（顶层入口） | — | 失败 STOP |

---

## 5. 路径合法性硬校验

> 所有端点的合法路径以 [`endpoints_whitelist.yaml`](./endpoints_whitelist.yaml) 为唯一可信源。
> Agent **必须**在调用 API 前逐字符核对路径，未在清单中的路径**禁止调用**。

---

## 6. SKILL 更新机制（版本检查 + GitHub 更新）

> 完整流程见 [`update.md`](./update.md)。

### 何时建议用户更新
- 合法路径（已通过 §3.1(A) 自检）持续返回 **404 / 410**
- 多个端点连续返回 410（路由批量下线）
- 接口响应字段结构与 reference OUT 表明显不一致
- 用户主动询问"版本/更新"
- 距上次成功调用已超过 30 天

### 何时**禁止**建议更新
- 收到 401（鉴权错）、402（余额）、403（权限）、网络/DNS 错
- §3.1(A) 自检**失败**——这是 Agent 臆造路径，不是 SKILL 过时

### 当前版本
- 读取 [`../_meta.json`](../_meta.json) 中的 `version` 字段（当前：`1.0.0`）
