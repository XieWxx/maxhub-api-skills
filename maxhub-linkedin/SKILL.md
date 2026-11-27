---
slug: linkedin-pro
displayName: LinkedIn 数据助手 | 用户 / 公司 / 帖子 / 职位
name: linkedin-pro
description: LinkedIn（LinkedIn）数据助手：职位 / 内容 / 公司 / 用户。支持单条详情、列表分页、关键词搜索与账号画像，覆盖 9 个端点，适合公司研究、人才与职位分析。数据来自公开渠道聚合，支持多条件筛选与链式分析。仅支持公开数据查询，不处理登录、发布、点赞、私信等写操作。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 💼
    primaryEnv: MAXHUB_API_KEY
    requires:
      env:
      - MAXHUB_API_KEY
      bins:
      - curl
    env:
    - name: MAXHUB_API_KEY
      description: LinkedIn 职业社交公开数据查询 skill，通过 MaxHub API 查询用户资料、用户帖子、公司主页、公司帖子、帖子详情、帖子评论、岗位详情与岗位搜索，共 8 个可用端点。适合轻量的公司公开信息核对、公开帖子阅读与岗位检索。默认 read-only，数据可能涉及个人职业信息；agent 必须遵守最小化与授权原则，优先调用 recipes，按字段流传递 `url` 参数。所有请求发送到 https://www.aconfig.cn。
      required: true
      sensitive: true
    network:
    - https://www.aconfig.cn
    riskLevel: low
    defaultMode: recipes_first_read_only
    skillClass: maxhub-api-skill
    platform: linkedin
    authType: bearer_env
    dataSource: MaxHub API via https://www.aconfig.cn
    agentUse:
      entrypoint: SKILL.md §4 Agent Decision Tree
      intentIndex: references/recipes/_index.md
      chainDetails: references/recipes/<domain>.md
      fieldFlow: references/param-mappings.md
      endpointWhitelist: references/endpoints_whitelist.yaml
      selectionPolicy: recipes_first_then_atoms; longest_trigger_match; ask_on_tie
      parameterPolicy: use recipe extract/in_map and field-flow dictionary; never invent path or parameters
    privacy:
      thirdParty: https://www.aconfig.cn
      transmits:
      - MAXHUB_API_KEY
      - user_supplied_ids
      - keywords
      - urls
      - optional_cookies_or_tokens
      guidance: Use only for authorized data processing; minimize personal data; do not expose secrets in logs or prompts.
  hermes:
    tags:
    - linkedin
    - 领英
    - 公司
    - 职位
    - 用户资料
    - 帖子
    - 评论
    - 职业数据
    category: data-analysis
    intents:
    - query
    - analyze
    - search
    - chain
    - report
    locale:
    - zh-CN
    - en
---

# LinkedIn 数据助手

## 0. 能力速览（接到任何请求先读）

**平台**：LinkedIn（LinkedIn） · **已接入**：9 个端点 · **覆盖域**：jobs / content（内容） / company / user（用户）

**能做什么**
- 公开内容查询与分析（如上所列各域）
- 单条详情、列表分页、关键词搜索、账号画像、趋势与榜单

**不能做什么**
- 登录、发布、点赞、关注、私信、交易等写操作
- 付费内容、私域数据、实时直播流、非公开数据
- 其他平台的内容（见下方 0.1）

**不在范围内时**：先明确说明能力边界，再给出替代方案或下一步建议；禁止编造数据或静默失败。

### 0.1 平台识别

本技能只处理 **LinkedIn**。遇到以下内容不要处理，直接提示切换：
- `x.com / twitter.com` → X（Twitter），请改用 `maxhub-twitter`
- `zhihu.com` → 知乎，请改用 `maxhub-zhihu`
- 用户明确提到其他平台 → 说明本技能不适用，并给出对应 `maxhub-<平台>` 技能名

---

### 0.2 越界响应模板（强制）

需求超出本技能范围时，按三段式回复，**禁止**转自定义链路、**禁止**编造：

1. **说明边界**：该需求（<用户诉求>）不在本技能范围内。
2. **给出能力**：本技能目前支持 <3 个最接近的能力>。
3. **给出下一步**：你可以 ① <替代方案 A>；② <替代方案 B>；③ 如需 <其他平台>，改用对应的 `maxhub-<平台>` 技能。

> 示例（用户要求给视频点赞）：
> 「本技能只做公开数据查询，不支持点赞、发布、私信等写操作。
> 我能做的是：拉取该视频详情、评论列表、作者主页。
> 如需其他平台的同类数据，请改用对应的 `maxhub-<平台>` 技能。」

### 0.3 用户可能这样问 → 对应链路

| 用户可能问 | 对应链路 |
|---|---|
| "用户资料+帖子" | `references/recipes/user.md#user_profile_with_posts` |
| "搜索职位→详情" | `references/recipes/jobs.md#search_jobs_to_detail` |
| "用户顶部卡片" | `references/recipes/user.md#user_top_card` |

> 命中后按 `recipes/_index.md` 的最长匹配规则执行；无命中时才进入自定义链路。

## 1. 简介

LinkedIn 职业社交公开数据查询 skill，通过 MaxHub API 查询用户资料、用户帖子、公司主页、公司帖子、帖子详情、帖子评论、岗位详情与岗位搜索，共 8 个可用端点。适合轻量的公司公开信息核对、公开帖子阅读与岗位检索。默认 read-only，数据可能涉及个人职业信息；agent 必须遵守最小化与授权原则，优先调用 recipes，按字段流传递 `url` 参数。所有请求发送到 https://www.aconfig.cn。

## 2. 详细功能

### 用户资料

- 按公开主页 URL 拉取用户基础资料：姓名、头衔、当前公司与所在地
- 拉取用户公开发布的帖子列表，用于了解其近期对外表达
  
### 公司主页

- 按公司主页 URL 查询公司简介、行业、规模区间与所在地
- 拉取公司公开发布的帖子动态，跟踪企业对外内容

### 内容互动

- 查询单条帖子详情：正文、发布时间、互动计数
- 拉取帖子下的一级评论，了解公开讨论内容

### 职位筛选

- 按关键词与地区检索岗位列表
- 拉取岗位详情：JD、技能要求、招聘公司与发布时间

### 账号余额查询
- 查询 MaxHub API 账号剩余额度，支持 `x-api-key` 或 `Authorization: Bearer` 两种认证方式
- 频率限制：最快每 3 秒调用一次
- 接口路径：`GET /api/maxhub/balance`

## 3. 一键安装

### 鉴权

#### 获取 API Key

请前往 [MaxHub 控制台](https://www.aconfig.cn) 注册账号并获取 API Key。

#### 配置 API Key

**方案 1：OpenClaw 配置**

将 `MAXHUB_API_KEY` 添加到 `~/.openclaw/openclaw.json` 中：

```json
{ "env": { "MAXHUB_API_KEY": "ak_xxxx..." } }
```

**方案 2：终端环境变量**

```bash
export MAXHUB_API_KEY="ak_xxxx..."
```

### 依赖安装

本 Skill 不需要额外脚本依赖，所有调用通过 `curl` 完成 HTTP 请求即可，无第三方库依赖。

### 环境变量配置

| 环境变量 | 说明 | 是否必填 | 获取方式 |
|---|---|---|---|
| `MAXHUB_API_KEY` | MaxHub 数据 API Key | 是 | [MaxHub 控制台](https://www.aconfig.cn) |

## 4. 使用指南

### 🤖 Agent Decision Tree（必读 · 决定调用顺序）

> 此小节定义 agent 在每次接到用户请求时的**标准决策流程**。严格按此顺序执行可大幅提升命中率与减少误调用。

#### 1️⃣ 文档加载顺序（按需 · 不要一次性全读）
| 步骤 | 何时读 | 加载文件 | 估算 token |
|------|-------|---------|-----------|
| ① 永远先读 | 接到任何请求时 | `SKILL.md` §0（能力速览）+ §4（本节） | ~1K |
| ② 选择 recipe | 用户语义清晰时 | `references/recipes/_index.md`（仅索引） | ~1.5K |
| ③ 加载 recipe 详情 | 匹配到具体 recipe 时 | `references/recipes/<domain>.md` 的对应段落 | ~510/段 |
| ④ 加载端点详情 | 自定义链路或参数不明时 | `references/<domain>.md` 单文件 | ~3K |
| ⑤ 路径白名单校验 | 调用前 | `grep '<endpoint_id>' references/endpoints_whitelist.yaml`（**禁止整体读**） | ~51 行 |
| ⑥ 跨端点字段路由 | 链式调用时 | `references/param-mappings.md` § 字段流字典 | ~1K |

#### 2️⃣ Recipe 匹配规则（核心）
1. **加载** `references/recipes/_index.md`，扫 `trigger_keywords` 列
2. **最长匹配优先**：若用户输入同时命中多个 recipe 的 trigger，**选最长 trigger 命中的那个**（最具体）
3. **平局询问**：若两个 trigger 长度相同且都命中 → 主动询问用户："您是想看 A 还是 B？"
4. **无命中**：先查 §0 能力速览 → 不在则进入"自定义链路"流程（步骤 3）

#### 3️⃣ 自定义链路（无现成 Recipe）
1. 读 `references/atoms/_index.md`，按 `chain_role` 列定位起点（`starter`）和终点（`terminal`）
2. **优先用 `⭐⭐⭐ 首选`** 标记的端点；不到必要不用 `⭐ 条件` 端点
3. 字段流（上游 OUT → 下游 IN）由 `param-mappings.md § 字段流字典` 决定，**禁止**自行猜 json_path
4. 链路完成后，可向维护方建议把它编排成新 recipe

#### 4️⃣ 调用前自检（按 risk 分级 · 节省 token）
| 端点 risk | 必做自检 | 步骤数 |
|----------|---------|-------|
| `risk: low` | ① 路径在 endpoints_whitelist.yaml | 1 步 |
| `risk: medium` | ① 路径 ② method ③ 必填参数 ④ 写入确认 | 4 步 |
| `risk: high` | 4 步 + 显式向用户确认参数与意图 | 5 步 |
| `risk: critical`（restricted） | 6 步高风险确认流程（详见 §高风险能力清单） | 6 步 |

> 旧 SKILL 强制所有调用都做 4 步——现按 risk 等级简化。`low` 端点（占绝大多数）只校验路径即可。

#### 5️⃣ 错误处理快速决策
| 现象 | 行动 | 重试 |
|------|------|------|
| 404 / 410 | §3.1(A) 5 步防臆造自检 → 通过才 STOP；**禁止**自改路径段重试 | 0 |
| 400 / 422 | §3.1(B) 6 步防参数臆造自检 → 通过才修参重试 | ≤1 |
| 401 / 402 / 403 | STOP，告知用户去 https://www.aconfig.cn 处理 | 0 |
| 429 | 读 `Retry-After` 退避；无该头时指数退避+jitter | ≤2 |
| 5xx | 等 3 秒重试 → 仍失败走端点级"降级/替换" | 1 |
| HTTP 200 + `code != 0` | 读 `message_zh` 报告用户；**不重试**（业务错误重试无用） | 0 |

> **错误响应约定**：上游未定义 4xx/5xx 的端点按通用规则处理——401/402/403 → STOP 并提示处理凭证/额度；404/410 → 执行防臆造自检；429 → 退避 3s 重试 1 次；5xx 或超时 → 重试 1 次后 STOP。
> **超时约定**：默认请求超时 30s，重试间隔 3s；tiktok shop 域按 30s 超时 + 400 重试 3 次执行。

#### 6️⃣ 输出契约（与用户对话时）
1. **数据来源声明**：每次输出明确告知数据来自 `https://www.aconfig.cn` 三方接口
2. **缺失字段处理**：如某字段链路降级后缺失，**显式说明**"X 暂不可取"，不要静默省略
3. **不要伪造**：用户问的字段若不在响应里 → 说"未返回"，禁止用其他端点拼凑模拟

### 核心约束（强制遵守）

| 规则 | 说明 |
|------|------|
| 🔒 只读 | 本技能仅用于数据查询和分析，**不执行写入 / 账户操作** |
| 🚫 禁止臆造路径 | 仅使用 `references/endpoints_whitelist.yaml` 中的端点，**不得自行拼接、改 web/web_v2 段、加路径段** |
| 📋 数据流向第三方 | 所有请求发送至 `https://www.aconfig.cn`，请使用独立测试账号并定期轮换 API Key |
| 🔑 凭证保护 | 不暴露 API Key、Cookie、Token 至日志或对话 |

### 基础使用（4 步完成调用）

**Step 1 — 检查 API Key**

```bash
[ -n "${MAXHUB_API_KEY:-}" ] && echo "ok" || echo "missing"
```

若返回 `missing`，停止并提示用户配置 `MAXHUB_API_KEY`。

**Step 2 — 匹配意图 → 选择 reference**

按用户目标从下表选择对应 reference 文件，每个文件自包含其领域的全部端点定义：

| 用户目标 | 加载文件 | 覆盖范围 |
|---------|---------|---------|
| 查用户资料 / 用户帖子 | `references/user.md` | 用户基础资料、用户公开帖子（V2，2 端点） |
| 查公司主页 / 公司帖子 | `references/company.md` | 公司简介、公司公开帖子（V2，2 端点） |
| 查帖子详情 / 帖子评论 | `references/content.md` | 帖子详情、一级评论（V2，2 端点） |
| 查岗位 / 搜索职位 | `references/jobs.md` | 岗位详情、岗位搜索（V2，2 端点） |
| 跨端点参数查询 / 字段流追溯 | `references/param-mappings.md` | 全局红线 + 端点路由 + 字段流字典 + 错误处理总览 + Web↔V2 替换矩阵 |
| 路径白名单硬校验 | `references/endpoints_whitelist.yaml` | 9 个端点的硬白名单 + Pre-call 4 步自检协议 |
| SKILL 版本检查与升级 | `references/update.md` | GitHub 更新 |

**Step 3 — 构建最小调用计划**

- ✅ 优先使用最少端点完成任务，能用一个端点就不用两个
- ✅ V2 接口字段更稳定，**优先 V2**；V2 缺字段时再降级 Web
- ❌ 禁止"先 head/tail 试运行"或"先调一个看看"等探索性调用
- 📋 参数缺失时**一次性**列出全部必填项 + 示例值，禁止逐项追问（如「需要 2 个信息：① 视频链接，如 https://v.douyin.com/xxx；② 评论条数，默认 20，最大 50」）



### 高级使用

#### 链式调用图谱（Chain Recipes）

| 用户场景 | 链路 | 字段流 |
|---------|------|-------|
| 用户主页 → 用户帖子 | `v2_get_user_profile` → `v2_get_user_posts` | `url` 复用 |
| 公司主页 → 公司帖子 | `v2_get_company_profile` → `v2_get_company_posts` | `url` 复用 |
| 岗位搜索 → 岗位详情 | `v2_search_jobs` → `v2_get_job_detail` | `keywords` → `url` |
| 帖子详情 → 帖子评论 | `v2_get_post_detail` → `v2_get_post_comments` | `url` 复用 |

#### 防臆造自检清单（强制前置步骤）

**收到 404 时（A）**：
1. 路径白名单逐字符比对 → 不在清单中 STOP
2. Method 比对 → 不等 STOP
3. 参数键名比对 → 有清单外参数 STOP
4. 资源 ID 来源溯源 → Agent 编造的 STOP
5. `web` / `web_v2` 段是否混用 → 错段 STOP
6. 全通过才判定"上游资源不存在"

**收到 400 / 422 时（B）**：
1. 参数名严格比对（V1 用 `urn` / `username` / `company_id` / `post_id` / `job_id`；V2 统一用 `url` / `keywords`，不可混用）
2. 必填项齐全
3. 类型与格式严格匹配（pattern / enum）
4. 传参方式正确（query vs body / POST vs GET）
5. 没有 IN 表外的臆造参数
6. 全通过才按 `message_zh` 排查

#### Web ↔ V2 替换矩阵

#### Web 旧接口已下线

原 `web_*` 系列端点已从上游移除，本 skill 仅保留 `web_v2/*` 契约（主键为 `url`）。历史上 Web 与 V2 的对应关系（仅作排查参考，不可调用）：

| 已下线 Web 接口 | 现用 V2 接口 | 关键差异 |
|---|---|---|
| `web_get_user_profile`（urn） | `v2_get_user_profile`（url） | 主键改为 url，传完整主页链接 |
| `web_get_company_profile` | `v2_get_company_profile`（url） | 必传 url，传完整公司主页链接 |
| `web_get_post_detail`（post_id） | `v2_get_post_detail`（url） | 主键改为 url，传完整帖子链接 |
| `web_search_jobs` | `v2_search_jobs` | 参数 `keywords` 取代 `keyword` |

#### SKILL 版本更新

| 触发条件 | 推荐操作 |
|---------|---------|
| 合法路径持续 404 / 410 | `cd maxhub-api-skills && git pull |
| 用户问"版本是多少" | 当前版本 2.0.0，访问 https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-linkedin |
| 多端点连续 410 | `cd maxhub-api-skills && git pull` |
| 401 / 402 / 403 | **不是版本问题**，去 https://www.aconfig.cn 处理 |

### 常用命令速查表

| 场景 | 命令 |
|---|---|
| 查 API Key | `[ -n "${MAXHUB_API_KEY:-}" ] && echo "ok" \|\| echo "missing"` |
| 查用户资料（V2） | `curl -H "$maxhub_auth_header" "https://www.aconfig.cn/api/v1/linkedin/web_v2/get_user_profile?url=xxx"` |
| 查公司主页（V2） | `curl -H "$maxhub_auth_header" "https://www.aconfig.cn/api/v1/linkedin/web_v2/get_company_profile?url=xxx"` |
| 搜索岗位（V2） | `curl -H "$maxhub_auth_header" "https://www.aconfig.cn/api/v1/linkedin/web_v2/search_jobs?keywords=engineer&location=Beijing"` |
| 查帖子详情（V2） | `curl -H "$maxhub_auth_header" "https://www.aconfig.cn/api/v1/linkedin/web_v2/get_post_detail?url=xxx"` |
| 检查 SKILL 更新 | `git -C maxhub-api-skills log -1 --format="%h %cd" |

### 📌 端到端使用示例（agent 快速上手）

**用户输入**：「帮我看某个 LinkedIn 公司主页的简介和近期帖子」

**Agent 执行步骤**：

1. **匹配 recipe**：读 `references/recipes/_index.md` → 找到 trigger 命中 → 选最长匹配的 recipe
2. **加载 recipe 详情**：读 `references/recipes/<domain>.md` 中对应段落，拿到 Inputs / Atomic Steps / Output
3. **路径校验**：对每个 atom 的 endpoint_id，`grep` 一下 `endpoints_whitelist.yaml` 确认存在
4. **risk: low 的端点直接调用，risk: medium+ 先与用户确认**
5. **链式传递**：上游响应的 json_path 字段（如 `$.data.bvid`）按 recipe 的 `extract` 列绑定为变量，传给下游端点
6. **错误处理**：按 §错误处理决策表行动；不要自改路径或瞎加参数
7. **输出**：组装结果给用户，标明数据来自三方接口；缺失字段显式说"未取到"

**反例（agent 不要这么做）**：
- ❌ 全文加载 `endpoints_whitelist.yaml`（大文件，浪费上下文）
- ❌ 看到 404 就改路径段重试（会被防臆造规则阻断）
- ❌ 把没在响应里的字段编一个值返回给用户
- ❌ 链式调用时忽略 recipe 的 `extract` 列，自己猜 json_path

## 5. 使用场景

### 场景一：公司公开信息核对

- **角色**：市场研究 / 商务分析
- **需求**：核对某公司的公开简介与近期对外发布内容
- **使用方式**：`v2_get_company_profile`（url）→ 复用 url 调 `v2_get_company_posts`
- **产出**：公司基础信息 + 近期公开帖子列表

### 场景二：岗位检索与 JD 分析

- **角色**：招聘研究员 / 求职者
- **需求**：按关键词与地区检索岗位，并读取单条岗位的完整 JD
- **使用方式**：`v2_search_jobs`（keywords + location）→ 取岗位 url → `v2_get_job_detail`
- **产出**：岗位列表 + 目标岗位的技能要求与发布时间

### 场景三：公开帖子与讨论追踪

- **角色**：内容研究 / 舆情观察
- **需求**：阅读某用户或某公司的公开帖子，并查看帖子下的讨论
- **使用方式**：`v2_get_user_posts` / `v2_get_company_posts` → 取帖子 url → `v2_get_post_detail` → `v2_get_post_comments`
- **产出**：帖子正文 + 互动计数 + 一级评论

> 注：人员搜索、公司员工列表、用户经历/教育/技能/推荐信、广告库、群组、Hashtag 流等能力已随上游端点下线，本 skill 不再提供。

## 6. 项目架构

### 目录结构

```
maxhub-linkedin/
├── SKILL.md                            # Skill 定义与使用文档（本文件）
├── README.md                           # 英文项目说明
├── README_CN.md                        # 中文项目说明
├── _meta.json                          # 版本元信息（version: 4.0.0）
└── references/
    ├── endpoints_whitelist.yaml        # 9 端点路径硬白名单 + Pre-call 4 步自检协议
    ├── param-mappings.md               # 中枢索引（全局红线 + 字段流字典 + 错误处理 + Web↔V2 替换矩阵）
    ├── user.md                         # 用户域：用户资料 / 用户帖子（V2，2 端点）
    ├── company.md                      # 公司域：公司主页 / 公司帖子（V2，2 端点）
    ├── content.md                      # 内容域：帖子详情 / 一级评论（V2，2 端点）
    ├── jobs.md                         # 职位域：岗位详情 / 岗位搜索（V2，2 端点）
    └── update.md                       # SKILL 更新机制（GitHub）
```

### 技术栈

| 组件 | 技术 | 说明 |
|------|------|------|
| 调用方式 | `curl` + Bearer Token | HTTP GET / POST 请求，参数通过 query string 或 body 传递 |
| 数据接口 | MaxHub API | `https://www.aconfig.cn/api/v1/linkedin/web/*` 与 `web_v2/*`，通过 `MAXHUB_API_KEY` 鉴权 |
| 路径校验 | YAML 硬白名单 | `endpoints_whitelist.yaml` 提供 9 端点的逐字符校验 + 4 步 Pre-call 协议 |
| 错误处理 | 决策表 + 自检清单 | HTTP 状态码权威定义 + 防臆造自检（A/B 双轨）+ Web↔V2 替换矩阵 |
| 输出格式 | JSON Standard MaxHub Response | `{code, message, message_zh, data, cache_url}` |
| 更新通道 | GitHub | ⭐⭐⭐ GitHub（XieWxx/maxhub-api-skills） |

### API 覆盖范围

| 领域 | 端点数 | Reference 文件 |
|------|--------|---------------|
| 用户（User） | 2 | `user.md` |
| 公司（Company） | 2 | `company.md` |
| 内容（Content） | 2 | `content.md` |
| 职位（Jobs） | 2 | `jobs.md` |
| **合计** | **8** | — |

> 另有 1 个账号余额查询端点（`GET /api/maxhub/balance`），不计入业务端点。

### 关键设计理念

- **防臆造四道闸**：白名单（endpoints_whitelist.yaml）→ 强标记（Full path）→ 禁止规则（Forbidden）→ 错误反馈（STOP）
- **单一 V2 契约**：上游已下线 `web/*` 系列，本 skill 仅保留 `web_v2/*`（主键为 `url`），不再做双版本降级
- **链式调用图谱**：字段流以 `url` / `keywords` 为主 + Chain Recipes + 跨 reference 链路三层联动
- **错误处理契约**：HTTP 状态码权威定义 + 防臆造自检清单（A: 5 步 / B: 6 步）
