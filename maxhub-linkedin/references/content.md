# LinkedIn Content & Ads / 领英 内容 & 广告

Base URL: `https://www.aconfig.cn` · Auth: `Authorization: Bearer $MAXHUB_API_KEY`

## 本文件覆盖
帖子详情、评论、回复、点赞反应、转发、帖子搜索、群组信息与帖子、广告搜索与详情。含 Web 和 Web V2 双版本。**post_id 多在本文件首步产出**。

## 端点索引 (Endpoint Index)

### Web API

| ID | 推荐度 | 一句话用途 | Method | Path | Risk |
|----|-------|----------|--------|------|------|
| web_get_post_comments | ⭐⭐⭐ 首选 | 用 post_id 取帖子评论 | GET | /api/v1/linkedin/web_v2/get_post_comments | low |

### Web V2 API

| ID | 推荐度 | 一句话用途 | Method | Path | Risk |
|----|-------|----------|--------|------|------|
| v2_get_post_detail | ⭐⭐⭐ 首选 | 用 url 取帖子详情（V2，**推荐**） | GET | /api/v1/linkedin/web_v2/get_post_detail | low |

## 链式调用图谱 (Chain Recipes)

| 用户目标 | 链路 | 字段流 | 中间步失败时的容错 |
|---------|------|-------|-------------------|

## 跨 reference 链路 (In-Chain)
- **流出本文件**：`web_get_post_comments` 输出评论者 username → `user.md`

## 错误处理契约 (Error Contract)

> **完整 HTTP 状态码语义与决策表见 [`param-mappings.md` § 3](./param-mappings.md#3-全-skill-错误处理总览-error-handling-overview)**

- 通用错误处理见 param-mappings.md
- **特别注意**：Web 版用 `post_id`（数字 ID），V2 版用 `url`（帖子 URL），不可混用

---

## 端点详情

### v2_get_post_detail — 获取帖子详情 (V2)

**Full path:** `/api/v1/linkedin/web_v2/get_post_detail`
**Method:** GET · **Risk:** low

#### 用途
用 url 获取帖子详情（V2 版本，**推荐**）。支持多种 URL 格式。

#### 何时使用 / 不使用
- ✅ 已知帖子 URL（**推荐**）
- ✅ 链式起点：url → 详情

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| url | string | yes | — | 帖子 URL |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| author | `$.data.author` | 作者信息 | user.md |

---

### 其他端点（简要）

#### Web 版

| 端点 ID | 路径 | 必填参数 | 可选参数 | 用途 |
|---------|------|---------|---------|------|
| web_get_post_comments | /api/v1/linkedin/web_v2/get_post_comments | post_id | page, sort_order(relevance/recent), post_type(activity/ugc) | 取帖子评论 |
