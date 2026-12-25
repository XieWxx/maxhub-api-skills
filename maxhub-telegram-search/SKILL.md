---
slug: maxhub-telegram-search
displayName: Telegram · 频道与公开群组分析
name: maxhub-telegram-search
version: 2.0.0
display_name: Telegram · 频道与公开群组分析
display_name_en: MaxHub Telegram · Channel and Public Group Analysis
description_zh: 检索 Telegram 公开频道、群组与历史消息，查看频道订阅规模、群组资料与热点讨论，辅助海外资讯追踪与社群调研。
description_en: Search public Telegram channels, groups, and message history. Inspect
  subscriber scale and discussions for overseas intelligence and community research.
description: 检索 Telegram 公开频道、群组与历史消息，查看频道订阅规模、群组资料与热点讨论，辅助海外资讯追踪与社群调研。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: ✈️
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
    platform: telegram
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=telegram
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - telegram
    - tg
    - 电报
    - 频道
    - 群组
    - 消息搜索
    - 海外资讯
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

# Telegram · 频道与公开群组分析

检索 Telegram 公开频道、群组与历史消息，查看频道订阅规模、群组资料与热点讨论，辅助海外资讯追踪与社群调研。

## 详细功能

- **搜公开消息**　按关键词和时间范围检索 Telegram 公开频道与群组讨论。
- **查频道动态**　查看频道简介、订阅数与近期历史推送消息，支持游标翻页。
- **看群组概况**　查询公开群组资料与公开成员列表，评估社群活跃度。

## 可以这样问

- 搜一下 Telegram 上最近关于 AI Agent 的公开频道讨论，整理 5 个核心观点。
- 看看这个 Telegram 频道最近发了哪些重点消息，帮我做成时间线摘要。
- 查一下这个公开群组的成员规模和简介。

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

告诉我关键词、链接或账号，再说说你想了解什么。优先通过已连接的 MaxHub MCP 自动发现最新 V2 接口并执行查询。

默认只查公开内容，不会替你发帖、点赞或私信。查询前，助手须先阅读[使用说明](GUIDE.md)中的执行步骤。
