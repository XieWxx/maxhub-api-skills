---
slug: maxhub-google-play-search
displayName: Google Play · 安卓 ASO 与竞品分析
name: maxhub-google-play-search
version: 2.0.0
display_name: Google Play · 安卓 ASO 与竞品分析
display_name_en: MaxHub Google Play · Android ASO, Reviews and Competitor Analysis
description_zh: 查询 Google Play 安卓应用与游戏榜单、图书搜索、应用详情、用户评论、竞品应用、ASO 关键词排名、多 App 共同关键词及批量排名指标，辅助出海 App 选品与 ASO 优化。
description_en: Analyze Google Play apps, games, books, user reviews, competitor apps, ASO ranked keywords, keyword intersections, and bulk ranking metrics.
description: 查询 Google Play 安卓应用与游戏榜单、图书搜索、应用详情、用户评论、竞品应用、ASO 关键词排名、多 App 共同关键词及批量排名指标，辅助出海 App 选品与 ASO 优化。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🤖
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
    platform: google_play
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=google_play
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - google_play
    - 安卓应用
    - ASO
    - 出海App
    - 竞品分析
    - 应用评价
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

# Google Play · 安卓 ASO 与竞品分析

查询 Google Play 安卓应用与游戏榜单、图书搜索、应用详情、用户评论、竞品应用、ASO 关键词排名、多 App 共同关键词及批量排名指标，辅助出海 App 选品与 ASO 优化。

## 详细功能

- **搜应用、游戏与榜单**　检索 Google Play 应用、游戏榜单和电子书，洞察海外安卓市场机会。
- **做 ASO 关键词反查**　查看应用排名词、竞品应用列表、多 App 共同关键词与批量指标。
- **挖用户真实差评**　抓取目标 App 用户评论，快速定位崩溃、付费墙或功能缺失痛点。

## 可以这样问

- 在 Google Play 搜一下 AI note taker，列出头部 8 款应用的评分和下载体量。
- 查一下这个包名在 Google Play 的竞品应用、核心 ASO 排名词和近期低星差评。
- 对比这两款安卓出海 App 的共同关键词和排名表现。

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
