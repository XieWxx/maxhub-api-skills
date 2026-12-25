---
slug: maxhub-web-search
displayName: 全网网页搜索 · 实时公开信息检索
name: maxhub-web-search
version: 2.0.0
display_name: 全网网页搜索 · 实时公开信息检索
display_name_en: MaxHub Web Search · Real-time Public Web Information Retrieval
description_zh: 通过 MaxHub V2 网页搜索实时检索全网公开网页结果，快速获取官方文档、行业报告、公告与最新公开资料，辅助事实核查与跨平台信息补全。
description_en: Perform real-time public web searches to retrieve official documentation, industry reports, announcements, and up-to-date facts.
description: 通过 MaxHub V2 网页搜索实时检索全网公开网页结果，快速获取官方文档、行业报告、公告与最新公开资料，辅助事实核查与跨平台信息补全。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🌍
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
    platform: web
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=web
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - web
    - 网页搜索
    - 全网检索
    - 信息查询
    - 事实核查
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

# 全网网页搜索 · 实时公开信息检索

通过 MaxHub V2 网页搜索实时检索全网公开网页结果，快速获取官方文档、行业报告、公告与最新公开资料，辅助事实核查与跨平台信息补全。

## 详细功能

- **实时全网公开检索**　获取最新公开网页标题、摘要与链接，突破模型知识截止时间。
- **配合垂类平台交叉验证**　在社媒/电商/金融调研中补全官网信息、行业背景与公开报道。

## 可以这样问

- 帮我全网搜索一下 2026 年跨境电商独立站的最新合规政策，整理 5 条要点并附出处。
- 搜一下这个品牌的官方网站、定价页和近期公开融资信息。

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
