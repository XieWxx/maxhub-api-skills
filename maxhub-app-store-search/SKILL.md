---
slug: maxhub-app-store-search
displayName: App Store · iOS ASO 与竞品分析
name: maxhub-app-store-search
version: 2.0.0
display_name: App Store · iOS ASO 与竞品分析
display_name_en: MaxHub App Store · iOS ASO, Reviews and Competitor Analysis
description_zh: 检索苹果 App Store 应用、详情资料、用户评论、竞品应用、ASO 关键词排名、多 App 共同词与批量排名指标，辅助 iOS 独立开发选品、ASO 优化与竞品复盘。
description_en: Research Apple App Store listings, user reviews, competitor apps, ASO keyword rankings, keyword intersections, and bulk app metrics.
description: 检索苹果 App Store 应用、详情资料、用户评论、竞品应用、ASO 关键词排名、多 App 共同词与批量排名指标，辅助 iOS 独立开发选品、ASO 优化与竞品复盘。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🍎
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
    platform: app_store
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=app_store
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - app_store
    - iOS
    - ASO
    - 独立开发
    - 应用评价
    - App选品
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

# App Store · iOS ASO 与竞品分析

检索苹果 App Store 应用、详情资料、用户评论、竞品应用、ASO 关键词排名、多 App 共同词与批量排名指标，辅助 iOS 独立开发选品、ASO 优化与竞品复盘。

## 详细功能

- **查 iOS 应用与口碑**　检索 App Store 应用、查看版本详情与各地区用户评论反馈。
- **反查 ASO 核心词**　查询应用覆盖关键词、排名位置及与头部竞品的共同关键词。
- **批量对标竞品指标**　定位同赛道竞品 App 并批量拉取排名与核心指标对比。

## 可以这样问

- 在 App Store 美区搜一下 habit tracker，对比前 8 款应用的评分和核心卖点。
- 帮我反查这款 iOS App 的竞品应用、主要 ASO 关键词和用户吐槽最多的问题。
- 把这 5 个 App ID 的批量排名指标和共同关键词整理成表格。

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
