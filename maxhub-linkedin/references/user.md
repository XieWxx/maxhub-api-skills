# LinkedIn User & People / 领英 用户 & 人脉

Base URL: `https://www.aconfig.cn` · Auth: `Authorization: Bearer $MAXHUB_API_KEY`

## 本文件覆盖
用户资料、帖子、评论、联系信息、推荐信、工作经历、技能、教育背景、出版物、认证、荣誉、兴趣、点赞反应、志愿者经历、粉丝/连接统计、人脉搜索。含 Web 和 Web V2 双版本。**username 与 urn 多在本文件首步产出**，是其他链式调用的常见起点。

## 端点索引 (Endpoint Index)

### Web API

| ID | 推荐度 | 一句话用途 | Method | Path | Risk |
|----|-------|----------|--------|------|------|

### Web V2 API

| ID | 推荐度 | 一句话用途 | Method | Path | Risk |
|----|-------|----------|--------|------|------|
| v2_get_user_profile | ⭐⭐⭐ 首选 | 用 url 取用户主页（V2，**推荐**） | GET | /api/v1/linkedin/web_v2/get_user_profile | low |
| v2_get_user_posts | ⭐⭐⭐ 首选 | 用 url 取用户帖子（V2） | GET | /api/v1/linkedin/web_v2/get_user_posts | low |

## 链式调用图谱 (Chain Recipes)

| 用户目标 | 链路 | 字段流 | 中间步失败时的容错 |
|---------|------|-------|-------------------|

## 跨 reference 链路 (In-Chain)

## 错误处理契约 (Error Contract)

> **完整 HTTP 状态码语义与决策表见 [`param-mappings.md` § 3](./param-mappings.md#3-全-skill-错误处理总览-error-handling-overview)**

### 路径错误（404 / 410）
- 必须先做防臆造自检（详见 [`param-mappings.md` § 3.1 (A)](./param-mappings.md#a-收到-404-时的自检清单-️-防路径臆造)）
- 自检通过后 STOP 并报告"资源不存在"
- 禁止：改路径段 / 切换版本前缀 / 拼接新路径

### 参数错误（400 / 422）
- 必须先做防臆造自检（详见 [`param-mappings.md` § 3.1 (B)](./param-mappings.md#b-收到-400--422-时的自检清单-️-防参数臆造)）
- **特别注意**：Web 版用 `urn` / `username`，V2 版用 `url`，不可混用
- 自检通过后修正参数重试 ≤ 1 次

### 鉴权 / 余额 / 权限 / 限流 / 上游故障 / 网络超时 / 业务错误
- 通用处理见 [`param-mappings.md` § 3](./param-mappings.md#3-全-skill-错误处理总览-error-handling-overview)

---

## 端点详情

### v2_get_user_profile — 获取用户主页 (V2)

**Full path:** `/api/v1/linkedin/web_v2/get_user_profile`
**Method:** GET · **Risk:** low

#### 用途
用 url 获取 LinkedIn 用户主页资料（V2 版本，**推荐优先使用**）。支持 include 参数一次性附带多个子节。

#### 何时使用 / 不使用
- ✅ 已知用户 URL，需取完整资料（**推荐**）
- ✅ 需要一次性获取多个子节（通过 include 参数）

#### 输入 (IN)
| name | type | required | constraints | 说明 |
|------|------|----------|-------------|------|
| url | string | yes | — | LinkedIn 用户主页 URL |
| include_follower_and_connection | string | no | — | 附带粉丝/连接数（+1 请求） |
| include_experiences | string | no | — | 附带工作经历 |
| include_skills | string | no | — | 附带技能 |
| include_certifications | string | no | — | 附带认证 |
| include_publications | string | no | — | 附带出版物 |
| include_educations | string | no | — | 附带教育背景 |
| include_volunteers | string | no | — | 附带志愿者经历 |
| include_honors | string | no | — | 附带荣誉奖项 |
| include_interests | string | no | — | 附带兴趣 |
| include_bio | string | no | — | 附带简介 |

#### 输出可链式字段 (OUT)
| 字段 | json_path | 语义 | 下游端点 |
|------|-----------|------|---------|
| profile | `$.data.profile` | 主资料对象 | 仅展示 |
| 各 include 子节 | `$.data.<section>` | 子节数据块 | 仅展示 |

#### 错误处理 (ERR)
| code | 含义 | 行动 | 重试 | 降级/替换 |
|------|------|------|------|----------|
| 404 | 用户不存在 | STOP | 0 | — |

---

### 其他 Web 版子节端点（简要）

以下端点均使用 `url`（LinkedIn 公开主页链接）作为必填参数，`page` 为可选分页参数：

| 端点 ID | 路径 | 用途 |
|---------|------|------|

### 辅助搜索端点

| 端点 ID | 路径 | 用途 |
|---------|------|------|
