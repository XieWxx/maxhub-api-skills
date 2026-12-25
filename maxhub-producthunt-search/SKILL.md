---
slug: maxhub-producthunt-search
displayName: Product Hunt · 科技新品榜单与评论分析
name: maxhub-producthunt-search
version: 2.0.0
display_name: Product Hunt · 科技新品榜单与评论分析
display_name_en: MaxHub Product Hunt · Tech Launch Leaderboard and Reviews
description_zh: 获取 Product Hunt 科技新品热榜、产品详情页、Maker 与早期用户评论及产品评价，辅助 AI 与 SaaS 创业灵感捕捉、海外发榜复盘与竞品追踪。
description_en: Track Product Hunt trending launches, inspect product profiles, maker discussions, comments, and reviews for SaaS and AI product discovery.
description: 获取 Product Hunt 科技新品热榜、产品详情页、Maker 与早期用户评论及产品评价，辅助 AI 与 SaaS 创业灵感捕捉、海外发榜复盘与竞品追踪。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🚀
    primaryEnv: MAXHUB_API_KEY
    env:
    - name: MAXHUB_API_KEY
      description: MaxHub 直连密钥，仅 HTTP 方式需要，MCP 由客户端鉴权。
      required: false
      sensitive: true
    network:
    - https://www.aconfig.cn
    riskLevel: low
    defaultMode: read_only
    skillClass: maxhub-api-skill
    platform: producthunt
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=producthunt
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - producthunt
    - 科技新品
    - AI产品
    - SaaS
    - 发榜调研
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

# Product Hunt · 科技新品榜单与评论分析

获取 Product Hunt 科技新品热榜、产品详情页、Maker 与早期用户评论及产品评价，辅助 AI 与 SaaS 创业灵感捕捉、海外发榜复盘与竞品追踪。

## 详细功能

- **看每日科技热榜**　实时获取 Product Hunt 热门榜单，第一时间捕捉海外最新 AI/SaaS 产品。
- **析产品定位与评价**　读取产品详情、定位文案、用户评价与评论区高频讨论。

## 可以这样问

- 查一下今天 Product Hunt 热榜前 10 的新品，重点标出 AI Agent 和效率工具类。
- 看看这个 Product Hunt 产品的详情介绍、评论区反馈和早期用户评价。

## 接入 MaxHub MCP（直接配置，免跳转）

在 Claude Desktop、Cursor、Codex、OpenClaw、Windsurf 等客户端的 MCP 配置文件中加入：

```json
{
  "mcpServers": {
    "maxhub": {
      "url": "https://www.aconfig.cn/mcp",
      "headers": {
        "x-api-key": "mh_sk_你的密钥"
      }
    }
  }
}
```

- **获取密钥**：前往 `https://www.aconfig.cn` 注册并创建 API Key（格式 `mh_sk_xxx`，新用户赠体验积分）。
- **免 Key 体验发现**：不填 `headers` 也可先调用 `maxhub_list_endpoints` 免费浏览实时接口列表。
- **HTTP 直连备选**（客户端不支持 MCP 时）：通过环境变量 `MAXHUB_API_KEY` 发送 `Authorization: $MAXHUB_API_KEY` 到 `POST https://www.aconfig.cn/api/maxhub/v2/...`；严禁在聊天中直接粘贴密钥。

## 怎么开始

告诉我关键词、链接或标识，再说说你想了解什么。优先通过已连接的 MaxHub MCP 自动发现最新 V2 接口并执行查询。

默认只查公开内容，不会替你发帖、点赞、评论或下单。查询前，助手须先阅读[使用说明](GUIDE.md)中的执行步骤。
