---
slug: maxhub-walmart-search
displayName: Walmart · 商品报价与卖家调研
name: maxhub-walmart-search
version: 2.0.0
display_name: Walmart · 商品报价与卖家调研
display_name_en: MaxHub Walmart · Product Pricing, Reviews and Seller Analysis
description_zh: 检索美国 Walmart 在售商品、查看商品详情、买家评价与第三方卖家在售商品列表，辅助北美全渠道跨境选品与价格监控。
description_en: Search Walmart US catalog, inspect product details, customer reviews, and third-party seller product catalogs.
description: 检索美国 Walmart 在售商品、查看商品详情、买家评价与第三方卖家在售商品列表，辅助北美全渠道跨境选品与价格监控。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🏬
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
    platform: walmart
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=walmart
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - walmart
    - 沃尔玛
    - 北美电商
    - 跨境选品
    - 卖家分析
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

# Walmart · 商品报价与卖家调研

检索美国 Walmart 在售商品、查看商品详情、买家评价与第三方卖家在售商品列表，辅助北美全渠道跨境选品与价格监控。

## 详细功能

- **搜北美商超选品**　检索 Walmart 商品列表与价格分布，对标 Amazon 寻找北美增量空间。
- **看详情与真实评论**　提取商品详情与用户评价，总结北美消费者的功能与质量诉求。
- **查竞品卖家铺货**　查询指定第三方卖家的在售商品清单，追踪竞对上新动态。

## 可以这样问

- 在 Walmart 搜一下 air fryer，列出前 10 款的价格、评分和评论数。
- 查一下这个 Walmart 商品的详情和低星评价，看看主要质量问题是什么。
- 帮我拉一下这个 Walmart 卖家目前在售的所有商品列表。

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
