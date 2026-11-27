# LinkedIn Jobs / 领英 职位

Base URL: `https://www.aconfig.cn` · Auth: `Authorization: Bearer $MAXHUB_API_KEY`

## 本文件覆盖
职位搜索、职位详情。含 Web 和 Web V2 双版本。**job_id 多在本文件首步产出**（从搜索结果或公司职位列表获取）。

## 端点索引 (Endpoint Index)

### Web API

| ID | 推荐度 | 一句话用途 | Method | Path | Risk |
|----|-------|----------|--------|------|------|

### Web V2 API

| ID | 推荐度 | 一句话用途 | Method | Path | Risk |
|----|-------|----------|--------|------|------|
| v2_search_jobs | ⭐⭐⭐ 首选 | 搜索职位（V2） | GET | /api/v1/linkedin/web_v2/search_jobs | low |
| v2_get_job_detail | ⭐⭐⭐ 首选 | 用 url 取职位详情（V2） | GET | /api/v1/linkedin/web_v2/get_job_detail | low |

## 链式调用图谱 (Chain Recipes)

| 用户目标 | 链路 | 字段流 | 中间步失败时的容错 |
|---------|------|-------|-------------------|
| V2 搜索→详情 | v2_search_jobs → v2_get_job_detail | `$.data.elements[].job_id` → `url` | 第 1 步空：STOP |

## 跨 reference 链路 (In-Chain)

## 错误处理契约 (Error Contract)

> **完整 HTTP 状态码语义与决策表见 [`param-mappings.md` § 3](./param-mappings.md#3-全-skill-错误处理总览-error-handling-overview)**

- 通用错误处理见 param-mappings.md
- **特别注意**：Web 版搜索用 `keyword`，V2 版用 `keywords`，参数名不同

---

## 端点详情

### v2_search_jobs — 搜索职位 (V2)

**Full path:** `/api/v1/linkedin/web_v2/search_jobs`
**Method:** GET · **Risk:** low

#### 用途
按关键词搜索 LinkedIn 职位（V2 版本）。

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| keywords | string | yes | — | 搜索关键词 |
| location | string | no | — | 地点（自由文本） |
| start | integer | no | — | 分页起始偏移（默认 0） |
| count | integer | no | — | 每页数量（默认 20） |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| elements[].job_id | `$.data.elements[].job_id` | 职位 ID | v2_get_job_detail |

---

### v2_get_job_detail — 获取职位详情 (V2)

**Full path:** `/api/v1/linkedin/web_v2/get_job_detail`
**Method:** GET · **Risk:** low

#### 用途
用 url 获取职位详情（V2 版本，字段更丰富）。

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| url | string | yes | — | LinkedIn 职位 URL |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| job_id | `$.data.job_id` | 职位 ID（回显） | 仅展示 |
| apply_url | `$.data.apply_url` | 申请链接 | 直接交付用户 |
