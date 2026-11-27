# LinkedIn Companies / 领英 公司

Base URL: `https://www.aconfig.cn` · Auth: `Authorization: Bearer $MAXHUB_API_KEY`

## 本文件覆盖
公司资料、员工列表、帖子、职位、职位数量、关联页面、成员洞察。含 Web 和 Web V2 双版本。**company_id 多在本文件首步产出**。

## 端点索引 (Endpoint Index)

### Web API

| ID | 推荐度 | 一句话用途 | Method | Path | Risk |
|----|-------|----------|--------|------|------|

### Web V2 API

| ID | 推荐度 | 一句话用途 | Method | Path | Risk |
|----|-------|----------|--------|------|------|
| v2_get_company_profile | ⭐⭐⭐ 首选 | 用 url 取公司资料（V2，**推荐**） | GET | /api/v1/linkedin/web_v2/get_company_profile | low |
| v2_get_company_posts | ⭐⭐ 条件 | 用 url 取公司帖子（V2） | GET | /api/v1/linkedin/web_v2/get_company_posts | low |

## 链式调用图谱 (Chain Recipes)

| 用户目标 | 链路 | 字段流 | 中间步失败时的容错 |
|---------|------|-------|-------------------|

## 跨 reference 链路 (In-Chain)

## 错误处理契约 (Error Contract)

> **完整 HTTP 状态码语义与决策表见 [`param-mappings.md` § 3](./param-mappings.md#3-全-skill-错误处理总览-error-handling-overview)**

- 路径/参数/鉴权/余额/权限/限流/上游/网络/业务错误：通用处理见 param-mappings.md
- **特别注意**：Web 版用 `company_id`，V2 版用 `url`，不可混用

---

## 端点详情

### v2_get_company_profile — 获取公司主页资料 (V2)

**Full path:** `/api/v1/linkedin/web_v2/get_company_profile`
**Method:** GET · **Risk:** low

#### 用途
用 url 获取公司主页资料（V2 版本，**推荐优先使用**）。

#### 何时使用 / 不使用
- ✅ 已知公司 URL（**推荐**）
- ✅ 链式起点：url → v2_get_company_posts

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| url | string | yes | — | 公司主页 URL |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| name | `$.data.name` | 公司名称 | 仅展示 |
| followers_count | `$.data.followers_count` | 粉丝数 | 仅展示 |

---

### 其他 Web 版端点（简要）

| 端点 ID | 路径 | 必填参数 | 可选参数 | 用途 |
|---------|------|---------|---------|------|

### 其他 V2 版端点（简要）

| 端点 ID | 路径 | 必填参数 | 可选参数 | 用途 |
|---------|------|---------|---------|------|
| v2_get_company_posts | /api/v1/linkedin/web_v2/get_company_posts | url | start, count | 取公司帖子 |
