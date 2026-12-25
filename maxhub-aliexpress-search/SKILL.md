---
slug: maxhub-aliexpress-search
displayName: 速卖通 · 跨境商品与变体评价分析
name: maxhub-aliexpress-search
version: 2.0.0
display_name: 速卖通 · 跨境商品与变体评价分析
display_name_en: MaxHub AliExpress · Cross-border Product and Review Analysis
description_zh: 查询速卖通（AliExpress）跨境商品搜索、商品详情、多规格变体价格、综合评分汇总与海外买家评价，辅助跨境铺货与选品调研。
description_en: Search AliExpress products, inspect SKU variants, rating breakdowns, and international buyer reviews for cross-border product sourcing.
description: 查询速卖通（AliExpress）跨境商品搜索、商品详情、多规格变体价格、综合评分汇总与海外买家评价，辅助跨境铺货与选品调研。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🌐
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
    platform: aliexpress
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=aliexpress
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - aliexpress
    - 速卖通
    - 跨境电商
    - 选品
    - 海外评价
    - SKU变体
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

# 速卖通 · 跨境商品与变体评价分析

查询速卖通（AliExpress）跨境商品搜索、商品详情、多规格变体价格、综合评分汇总与海外买家评价，辅助跨境铺货与选品调研。

## 详细功能

- **搜跨境爆品**　按关键词搜索速卖通在售商品，对比价格、销量和包邮策略。
- **查变体与评分**　拉取商品全量 SKU 变体、详情参数与星级评分汇总。
- **看海外买家评价**　提取多语种真实评论，定位海外退货与差评高频原因。

## 可以这样问

- 在速卖通搜一下 smart pet feeder，列出前 10 个商品的售价和销量。
- 查一下这个速卖通商品的所有变体价格、星级评分分布和海外差评。
- 对比这两款速卖通竞品的规格参数和买家反馈。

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
