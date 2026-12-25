---
slug: maxhub-google-shopping-search
displayName: Google 购物 · 全球比价与选品检索
name: maxhub-google-shopping-search
version: 2.0.0
display_name: Google 购物 · 全球比价与选品检索
display_name_en: MaxHub Google Shopping · Global Price Comparison Search
description_zh: 检索 Google Shopping 全球商品比价结果，覆盖独立站与海外主流电商平台报价、商家分布与评分，辅助 DTC 独立站竞品发现与全球定价调研。
description_en: Search Google Shopping results across global merchants and DTC stores to benchmark pricing, ratings, and competitor visibility.
description: 检索 Google Shopping 全球商品比价结果，覆盖独立站与海外主流电商平台报价、商家分布与评分，辅助 DTC 独立站竞品发现与全球定价调研。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🔎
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
    platform: google_shopping
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=google_shopping
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - google_shopping
    - Google购物
    - 全球比价
    - DTC独立站
    - 海外选品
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

# Google 购物 · 全球比价与选品检索

检索 Google Shopping 全球商品比价结果，覆盖独立站与海外主流电商平台报价、商家分布与评分，辅助 DTC 独立站竞品发现与全球定价调研。

## 详细功能

- **跨平台全球比价**　一次检索覆盖 Amazon、Walmart 与大量 DTC 独立站报价。
- **发现独立站竞品**　按品类关键词识别正在投放 Google Shopping 的海外独立站商家。

## 可以这样问

- 在 Google 购物搜一下 ergonomic standing desk，整理美国市场主流商家的报价区间。
- 查一下有哪些海外独立站在 Google Shopping 上售卖 portable espresso maker。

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
