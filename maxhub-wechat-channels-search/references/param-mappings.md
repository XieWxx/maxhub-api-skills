# Param & Field Mapping Index / 参数与字段映射索引

Skill: `maxhub-wechat-channels-search` · Base URL: `https://www.aconfig.cn` · Version: `1.0.0`

> 本文件承担六个职能：全局红线、端点路由、字段流字典、错误处理、路径硬校验、更新机制。
> 端点完整说明见 [`channels.md`](./channels.md) 与 [`search.md`](./search.md)。

---

## 0. 全局红线 (Global Forbidden) — 强制约束

1. **路径禁止臆造**：所有路径必须逐字符匹配 [`endpoints_whitelist.yaml`](./endpoints_whitelist.yaml)；不在清单中 → **STOP**，禁止改版本号或路径段试探。（**两项可信例外**：① MCP 模式下以 `maxhub_list_endpoints` 实时返回为准，服务端 `priority` 高于本地星级；② HTTP 模式下若服务端返回 `fallback_hint` 或 `X-MaxHub-Fallback-Endpoint`，该替代路径视为可信，允许按提示调用 1 次。）
2. **404 / 400 必须先做防臆造自检**：见 § 3.1，绕过自检直接重试或改路径属于违反防臆造红线。
3. **所有业务端点均为 POST**：参数放 request body（JSON），**禁止**放 query string。
4. **所有业务端点 risk=high**：每次调用均消耗配额，调用前应确认参数正确。
5. **找不到能力必须 STOP 并告知用户**，**禁止**用其他端点拼凑伪造结果。
6. **替换/降级前必须显式告知用户**；禁止静默降级。
7. **404 / 410 强制 STOP**：禁止自行修改路径段后重试；自检通过 + 持续 404 才建议更新 SKILL。
8. **业务 `code != 0` 不重试**：读 `message_zh` 报告用户。
9. **仅 404 / 410 + 自检通过**才建议更新；401 / 402 / 403 / 网络错与版本无关。
10. **超时 ≥ 30 秒**：设置过小会造成已扣费但收不到响应。

---

## 0.1 本 skill 不支持的能力 (Out of Scope)

| 不支持的能力 | 说明 |
|------------|------|
| 发布 / 删除 / 编辑视频号作品 | 无写入端点 |
| 发送 / 回复评论，点赞 / 转发 / 收藏 | 无社交互动写入端点 |
| 关注 / 修改视频号资料 | 无对应端点 |
| 实时直播推流 / WebSocket 流 | 无实时流端点 |
| 视频上传 / 剪辑 | 仅支持读取与下载 |
| 充值 / 计费查询 / 配额查询 | 在 https://www.aconfig.cn 控制台查询 |
| 公众号文章 / 评论 / 账号数据 | 不属于本 skill，请改用 `maxhub-wechat-mp-search` |
| 小程序 / 微信支付 | 不覆盖 |

> 遇到上述请求 → 直接告知不支持并说明可用的替代 skill，**禁止**伪造结果。

---

## 0.2 原子化 + 编排入口

> - **原子层**：[`atoms/_index.md`](./atoms/_index.md) — atom_id ↔ endpoint_id 映射 + 链路角色
> - **编排层**：[`recipes/_index.md`](./recipes/_index.md) — trigger_keywords + 多步链路
> - **推荐流程**：用户语义 → recipes 匹配 → 按 Atomic Steps 调用原子

---

## 1. 端点路由索引 (Endpoint Routing Index)

### 微信视频号 (channels.md)

| ID | 一句话用途 | Reference File | Method | Risk |
|----|----------|---------------|--------|------|
| fetch_channel_info | 用 username 取视频号账号信息（认证/IP归属） | channels.md | POST | high |
| fetch_channel_id_to_username | 用 sph 短号转 finder username | channels.md | POST | high |
| fetch_user_videos | 用 username 取视频号用户作品列表（含翻页） | channels.md | POST | high |
| fetch_video_detail | 用 object_id/export_id/share_url 取视频详情（含媒体下载） | channels.md | POST | high |
| fetch_video_comments | 用 object_id 取视频评论（含翻页） | channels.md | POST | high |
| fetch_video_share_url | 用 object_id 生成分享短链 | channels.md | POST | high |
| fetch_user_profile | 用 username 取视频号主页资料+统计 | channels.md | POST | high |
| fetch_user_collections | 用 username 取视频号合集列表 | channels.md | POST | high |
| fetch_collection_videos | 用 topic_id 取合集内视频（含翻页） | channels.md | POST | high |
| fetch_live_history | 用 username 取直播回放列表（含翻页） | channels.md | POST | high |
| fetch_live_detail | 用 live_id 取直播间详情 | channels.md | POST | high |
| fetch_search_channel_videos | 用 username+keyword 号内搜索视频 | channels.md | POST | high |

### 微信搜一搜 (search.md)

| ID | 一句话用途 | Reference File | Method | Risk |
|----|----------|---------------|--------|------|
| fetch_search | 用关键词综合搜索（video / live_stream 垂类） | search.md | POST | high |
| wechat_search_v2_fetch_search_videos | 搜视频号视频（按时长/排序/时间筛选） | search.md | POST | high |

---

## 2. 字段流字典 (Field Flow Dictionary)

### `username` (finder_username) — 视频号 finder username（`v2_...@finder` 格式）
- **产出（OUT）**：
  - `fetch_video_detail` → `$.data.username`
  - `fetch_user_videos` → `$.data.videos[N].username`
  - `fetch_channel_id_to_username` → `$.data.username`
  - `fetch_search` (business_type=video) → `$.data.items[N].jumpInfo.userName`
  - `wechat_search_v2_fetch_search_videos` → `$.data.items[N].jumpInfo.userName`
- **可作为输入（IN）**：`fetch_channel_info` / `fetch_user_videos` / `fetch_user_profile` / `fetch_user_collections` / `fetch_live_history` / `fetch_search_channel_videos`

### `channel_id` — 视频号 ID（`sph...` 短号）
- **产出**：`fetch_channel_info` (raw=false) → `$.data.channel_id`
- **输入**：`fetch_channel_id_to_username`

### `object_id` — 视频号作品 objectId（纯数字）
- **产出（OUT）**：
  - `fetch_user_videos` → `$.data.videos[N].id`
  - `fetch_video_detail` → `$.data.id`
  - `fetch_collection_videos` → `$.data.videos[N].id`
  - `fetch_live_history` → `$.data.lives[N].id`
- **可作为输入（IN）**：`fetch_video_detail` / `fetch_video_comments` / `fetch_video_share_url`

### `export_id` — 搜索结果中的视频 exportId（`export/...` 格式，会过期）
- **产出**：`fetch_search` (business_type=video) / `wechat_search_v2_fetch_search_videos` → `$.data.items[N].exportId`
- **输入**：`fetch_video_detail`

### `comment_id` — 视频号一级评论 ID（纯数字）
- **产出**：`fetch_video_comments` → `$.data.comments[N].comment_id`
- **输入**：`fetch_video_comments`（展开二级回复时传）

### `topic_id` — 视频号合集 ID（纯数字）
- **产出**：`fetch_user_collections` → `$.data.collections[N].topic_id`
- **输入**：`fetch_collection_videos`

### `live_id` — 直播间 ID（纯数字）
- **产出**：`fetch_live_history` → 仅在回放条目明确返回 live_id 时使用本地实测映射。`$.data.lives[N].id` 是回放作品 ID，不可替代 live_id。
- **输入**：`fetch_live_detail`

### `last_buffer` — 翻页游标（base64，视频号系列端点）
- **产出/输入**：`fetch_user_videos` / `fetch_video_comments` / `fetch_collection_videos` / `fetch_live_history`（同端点的下一次调用使用上次响应的 `$.data.last_buffer`）

### `next_cursor` — 视频号号内搜索
- `fetch_search_channel_videos` 读取 `$.data.next_cursor`，原样传给 cursor。无下一页、游标为空或重复时停止。

### `cursor` — 搜一搜翻页
- 搜索首页留空。有下一页时将 `$.data.cursor` 原样传给同一查询，勿使用 offset 替代。游标为空或重复时停止。

---

## 3. 全 skill 错误处理总览 (Error Handling Overview)

### HTTP 状态码权威定义（MaxHub API 官方）

| HTTP 状态码 | 官方含义 | 细分场景 |
|------------|---------|---------|
| **400 Bad Request** | 请求格式错误或参数不正确 | 参数缺失 / 类型错 / 格式不符 / 互斥参数同时传 |
| **401 Unauthorized** | API 令牌身份无效 | 无效 / 缺少 / 过期 / 未激活 / 用户不存在 |
| **402 Payment Required** | 余额不足 / 付费路由 | 余额不足，允许免费额度 / 不接受免费额度 |
| **403 Forbidden** | 已认证但无权限 | 缺路由权限 / 账户禁用 / 邮箱未验证 / Token 权限不足 |
| **404 Not Found** | 路由数据未找到 | 路径不在白名单 / 端点下线 / 资源不存在 |
| **422 Unprocessable Entity** | 参数校验失败 | business_type 不合法 / oneOf 互斥同时传 / 格式不符 |
| **429 Too Many Requests** | 请求速率超限 | 读 `Retry-After` 头退避 |
| **500 Internal Server Error** | 服务器内部错误 | 服务异常（含 502/503/504） |

### 错误码 → 行动（决策表）

| HTTP 码 | 子场景 | 行动 | 重试 |
|--------|-------|------|------|
| **400** | 参数错 | 先做 §3.1 防臆造自检 (B) → 修正后重试 1 次；仍失败 STOP | ≤1 次 |
| **401** | 令牌无效 / 缺失 / 过期 | **STOP**，提示检查或更换 API Key | 0 |
| **402** | 余额不足 | 告知用户额度耗尽 / 需充值 | 0 |
| **403** | 无权限 / 账户禁用 / 邮箱未验证 | **STOP**，提示去控制台处理 | 0 |
| **404** | 路径不在白名单（疑似臆造） | 先做 §3.1 防臆造自检 (A) → 失败则 STOP | 0 |
| **404** | 资源不存在（视频/账号等） | 先做 §3.1 防臆造自检 (A) → 通过后告知用户 | 0 |
| **410** | 端点已下线 | 先做 §3.1 防臆造自检 (A) → 通过后 STOP；建议更新 | 0 |
| **422** | 参数校验失败 | 先做 §3.1 防臆造自检 (B) → 修正后重试 1 次 | ≤1 次 |
| **429** | 限流 | 读 `Retry-After` 退避；否则指数退避 + jitter | ≤2 次 |
| **500/502/503/504** | 服务故障 | 等 3 秒重试 1 次；仍失败走"端点替换矩阵" | ≤1 次 |
| **网络超时 / DNS** | 网络异常 | **STOP**，报告网络问题 | 0 |
| **HTTP 200 + `code != 0`** | 业务错误 | 读 `message_zh` 告知，不重试 | 0 |

---

### § 3.1 防臆造自检清单（404 / 400 前置）

#### (A) 收到 **404** 时 — 防路径臆造
1. 路径白名单逐字符比对（`/wechat_channels/v2/` 与 `/wechat_search/v2/` 不可混用）→ 不在清单 STOP
2. Method 比对（业务端点全部为 POST）→ 不等 STOP
3. 参数键名比对：body 键名是否都在该端点的 `required` ∪ `optional` 中 → 有清单外参数 STOP
4. 资源 ID 来源溯源：`username` / `object_id` / `channel_id` / `topic_id` / `live_id` 是否真实来自前一步响应 → 编造 STOP
5. 全通过才判定"资源不存在"，**STOP**

#### (B) 收到 **400 / 422** 时 — 防参数与传参方式臆造
1. 参数名严格逐字符比对（`objectId` vs `object_id`、`uid` vs `username`）
2. 必填项齐全；`oneOf(object_id, export_id, share_url)` 至少传一个且不同时传
3. 格式匹配：`username` 为 `v2_...@finder`；`channel_id` 为 `sph...`；`object_id` 为纯数字
4. 传参方式：JSON body + `Content-Type: application/json`，**禁止** query string
5. 无臆造参数
6. 全通过才按 `message_zh` 排查

---

### 重试策略矩阵

| 错误类型 | 最大重试 | 退避算法 | 是否换端点 |
|---------|---------|---------|----------|
| 400 / 422 参数错 | 1 次（修正后） | 立即 | 不换端点 |
| 401 / 402 / 403 | 0 | — | STOP |
| 404 / 410 | 0 | — | 不改路径，可走替换矩阵 |
| 429 限流 | 2 次 | Retry-After 优先；否则 `min(8s, 2^n) * (0.5 + random*0.5)` | 不换端点 |
| 5xx 服务错误 | 1 次 | 固定 3s | 走替换矩阵 |
| 网络超时 / DNS | 0 | — | STOP |
| 业务 `code != 0` | 0 | — | 读 `message_zh` 报告 |

### 链式调用容错原则
- **第 1 步失败** → 整条链 **STOP**
- **中间步失败** → 返回截止前已有数据 + **显式告知**缺失段落
- **最后步失败** → 返回前序数据 + 告知最终步未完成

---

## 4. 端点替换矩阵 (Endpoint Substitution Matrix)

> 当首选端点持续 5xx / 返回非参数错误的上游 400（如 `Request failed. Please retry`、`本次请求不会被扣费` 或含 `fallback_hint`） / 数据为空时，按此表寻找语义相近的替代端点。

| 首选端点 | 替代端点 | 替代条件 | 数据差异 |
|---------|---------|---------|---------|
| fetch_channel_info | fetch_user_profile | 互补而非替代 | 认证信息 vs 统计维度 |
| fetch_channel_id_to_username | fetch_search (business_type=video) | 用账号名搜索 | 需知账号名而非 sph 短号 |
| fetch_user_videos | fetch_collection_videos（已知 topic_id） | 仅取合集内视频 | 仅合集子集 |
| fetch_video_detail | fetch_user_videos（已知 username） | 从作品列表中匹配 | 列表项字段较少，缺 media 详情 |
| fetch_video_comments | 无替代 | — | 评论无替代来源 |
| fetch_video_share_url | 无替代 | — | 分享链接无替代来源 |
| fetch_user_profile | fetch_channel_info | 互补而非替代 | 侧重不同维度 |
| fetch_user_collections | 无替代 | — | 合集列表无替代来源 |
| fetch_collection_videos | fetch_user_videos | 取全部作品 | 含非合集视频 |
| fetch_live_history | 无替代 | — | 直播回放无替代来源 |
| fetch_live_detail | 无替代 | — | 直播详情无替代来源 |
| fetch_search_channel_videos | fetch_search (business_type=video) | 全局搜而非号内搜 | 结果不限于该号 |
| fetch_search | 无替代（顶层入口） | — | 失败 STOP |
| wechat_search_v2_fetch_search_videos | fetch_search (business_type=video) | 综合搜而非专用视频搜 | 无 duration/sort/publish_time 细粒度筛选 |

---

## 5. 路径合法性硬校验

> 所有端点的合法路径以 [`endpoints_whitelist.yaml`](./endpoints_whitelist.yaml) 为唯一可信源，调用前必须逐字符核对。

---

## 6. SKILL 更新机制

> 完整流程见 [`update.md`](./update.md)。

- 建议更新：合法路径（已过 §3.1(A) 自检）持续 404/410、多端点连续 410、字段结构明显不符、用户询问版本、距上次成功调用超过 30 天
- 禁止建议更新：401 / 402 / 403 / 网络 DNS 错；自检失败（属 Agent 臆造）
- 当前版本：读取 [`../_meta.json`](../_meta.json) 的 `version`（当前 `1.0.0`）
