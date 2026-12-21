# 微信搜一搜 / WeChat Search（公众号视角）

Base URL: `https://www.aconfig.cn` · Auth: `Authorization: Bearer $MAXHUB_API_KEY`

## 本文件覆盖

微信「搜一搜」中与**公众号 / 文章**相关的搜索入口。本 skill 只使用 `all` / `account` / `article` 三个垂类，用于「用关键词找到公众号或文章」。

> 视频号视频、直播类搜索（`business_type=video/live_stream` 与 `fetch_search_videos`）**不在本 skill 范围**，请改用 `maxhub-wechat-channels-search`。
> 所有端点均为 POST，参数放 request body（JSON），timeout 必须 >= 30 秒。

链式查询显式传 `raw=false`。默认 `raw=true` 的结果位于 `$.data.results`，不能直接读取 `$.data.items`。若 `$.data.no_more` 有值，按正常空结果结束，不重试。

## 端点索引 (Endpoint Index)
| ID | 推荐度 | 一句话用途 | Method | Path | Risk |
|----|-------|----------|--------|------|------|
| fetch_search | 首选 | 用关键词搜索公众号 / 文章（business_type=all/account/article） | POST | /api/v1/wechat_search/v2/fetch_search | high |

## 链式调用图谱 (Chain Recipes)

| 用户目标 | 链路 | 字段流 (json_path -> 下游参数) | 中间步失败时的容错 |
|---------|------|-------|-------------------|
| 搜公众号 -> 看资料 | fetch_search (business_type=account) -> mp.md fetch_account_profile | `$.data.items[N].jumpInfo.userName` -> `username` | 第 1 步空：STOP；第 2 步失败：返回搜索结果 + "资料暂不可取" |
| 搜公众号 -> 看文章列表 | fetch_search (business_type=account) -> mp.md fetch_account_articles | `$.data.items[N].jumpInfo.userName` -> `username` | 第 1 步空：STOP；第 2 步失败：返回搜索结果 + "文章列表暂不可取" |
| 搜文章 -> 看详情 | fetch_search (business_type=article) -> mp.md fetch_article_detail | 搜索结果中的文章 URL -> `url` | 第 1 步空：STOP；第 2 步失败：返回搜索结果 + "正文暂不可取" |

## 跨 reference 链路 (In-Chain)

- **流出本文件**：`fetch_search` (business_type=account) 输出 `$.data.items[N].jumpInfo.userName`（`gh_...`）-> `mp.md` 的 `fetch_account_profile` / `fetch_account_articles` / `fetch_account_services`
- **流出本文件**：`fetch_search` (business_type=article) 输出文章 URL -> `mp.md` 的 `fetch_article_detail` / `fetch_article_stats` / `fetch_article_comments`

## 错误处理契约 (Error Contract)

> **完整 HTTP 状态码语义与决策表见 [`param-mappings.md` § 3](./param-mappings.md)**

### 路径错误（404 / 410）
- **第 1 步：必须先做防臆造自检**（详见 [`param-mappings.md` § 3.1 (A)](./param-mappings.md)）
- **第 2 步：自检通过后**才能 STOP 并报告"资源不存在"
- **禁止**：改路径段 / 切换平台前缀 / 拼接新路径

### 参数错误（400 / 422）
- **第 1 步：必须先做防臆造自检**（详见 [`param-mappings.md` § 3.1 (B)](./param-mappings.md)）
- **特别注意**：`business_type` 仅支持枚举内的值，传其他值将直接报错（422）
- **第 2 步：自检通过后**才能修正参数重试 -> 最多重试 1 次

### 鉴权错误（401）/ 余额（402）/ 权限（403）
- 同 [`param-mappings.md`](./param-mappings.md) 通用规则

### 限流（429）/ 服务故障（5xx）/ 网络超时
- 同 [`param-mappings.md`](./param-mappings.md) 通用规则

### 业务错误（HTTP 200 且 `code != 0`）
- 读 `message_zh` 报告用户；不要把 `data` 当作有效数据；不要重试

---

## 端点详情

### fetch_search — 微信综合搜索（搜一搜）

**Full path:** `/api/v1/wechat_search/v2/fetch_search`
**Method:** POST · **Risk:** high

#### 用途
微信「搜一搜」综合搜索，垂类由 `business_type` 字符串键切换。本 skill 用它检索**公众号与文章**，是公众号链路的起点。

#### 何时使用 / 不使用
- ✅ 用户只有关键词（公众号名 / 文章主题），需要先定位账号或文章
- ✅ 链式起点：搜索结果产出 `gh_...` username 或文章 URL 给 `mp.md` 下游
- ❌ 已知具体文章 URL -> 直接用 `mp.md` 的 `fetch_article_detail`
- ❌ 已知 `gh_` username -> 直接用 `mp.md` 的账号系端点
- ❌ 想搜视频号视频 / 直播 -> 本 skill 不支持，改用 `maxhub-wechat-channels-search`

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| keyword | string | yes | length=1-100（去空白后） | 搜索关键词 |
| business_type | string | no | enum=`all`/`account`/`article`/... | 本 skill 用 `all`（默认）/ `account`（公众号）/ `article`（文章） |
| sort | string | no | — | 排序方式 |
| publish_time | string | no | — | 发布时间筛选 |
| offset | integer | no | default=0, >=0 | 首页可传 0，不能单独用于翻页 |
| cursor | string | no | — | 首页留空，后续原样传回 `$.data.cursor` |
| raw | boolean | no | default=true | True=原始搜索响应；False=精简解析（推荐） |

#### business_type 垂类说明（本 skill 相关）

| 值 | 垂类 | 搜索结果典型字段 | 下游链路 |
|----|------|----------------|---------|
| `all` | 综合（默认） | 混合多种类型，按类型分流 | mp.md |
| `account` | 公众号 | `jumpInfo.userName`（`gh_...`）/ `jumpInfo.nickName` / `jumpInfo.signature` | mp.md 账号系端点 |
| `article` | 文章 | 标题 / 摘要 / 文章 URL | mp.md 文章系端点 |

> `video` / `live_stream` 等视频号垂类不属于本 skill，请改用 `maxhub-wechat-channels-search`。

#### 输出可链式字段 (OUT)

下表按 `raw=false` 读取。

| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| keyword | `$.data.keyword` | 关键词回填 | 仅展示 |
| business_type | `$.data.business_type` | 实际生效的垂类代码 | 仅展示 |
| total | `$.data.total` | 结果总数（部分垂类为 null） | 仅展示 |
| continue_flag | `$.data.continue_flag` | 是否还有下一页 | 翻页终止条件 |
| cursor | `$.data.cursor` | 下一页游标，空值或重复即停止 | 同端点翻页 |
| count | `$.data.count` | 本页结果数 | 仅展示 |
| items[N].title | `$.data.items[N].title` | 标题（含高亮标记） | 仅展示 |
| items[N].desc | `$.data.items[N].desc` | 描述 | 仅展示 |
| items[N].url | `$.data.items[N].url` | 文章链接（本地实测，仅实际返回时使用） | mp.md 文章系端点 |
| items[N].jumpInfo.userName | `$.data.items[N].jumpInfo.userName` | 公众号 username（`gh_...`） | mp.md 账号系端点 |
| items[N].jumpInfo.nickName | `$.data.items[N].jumpInfo.nickName` | 账号昵称 | 仅展示 |
| offset | `$.data.offset` | 服务端偏移量，仅供参考，不单独用于翻页 | 按需使用 |
| no_more | `$.data.no_more` | 正常空结果提示 | 按需使用 |

#### 典型链路说明

**搜公众号 -> 看文章列表**：
1. `fetch_search` (business_type=account) -> 结果项含 `jumpInfo.userName`（`gh_...`）
2. 取 `jumpInfo.userName` -> 调 `mp.md` 的 `fetch_account_articles`
3. 文章列表中的 URL 可继续喂给 `fetch_article_detail`

**搜文章 -> 看正文**：
1. `fetch_search` (business_type=article) -> 结果项含文章 URL
2. 取 URL -> 调 `mp.md` 的 `fetch_article_detail`

#### 错误处理 (ERR)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 422 | business_type 不合法 | 修正为合法枚举值后重试 | ≤1 次 | — |
| 空结果 | 关键词无命中 | 告知用户"未搜到结果"，建议换关键词或换垂类 | 0 | — |
| 5xx | 服务故障 | 等 3s 重试 | ≤1 次 | 无替代（搜索是顶层入口） |
