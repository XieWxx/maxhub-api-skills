---
slug: maxhub-xianyu-search
displayName: 闲鱼 · 二手行情与卖家商品调研
name: maxhub-xianyu-search
version: 2.0.0
display_name: 闲鱼 · 二手行情与卖家商品调研
display_name_en: MaxHub Xianyu · Secondhand Market Pricing and Seller Listings
description_zh: 检索闲鱼二手与同城闲置商品、查看商品详情与指定卖家在售清单，辅助二手数码/潮玩/闲置商品实时行情估价与套利监控。
description_en: Search Xianyu secondhand listings, inspect item details, and list seller inventory for resale valuation and market price tracking.
description: 检索闲鱼二手与同城闲置商品、查看商品详情与指定卖家在售清单，辅助二手数码/潮玩/闲置商品实时行情估价与套利监控。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🐟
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
    platform: xianyu
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=xianyu
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - xianyu
    - 闲鱼
    - 二手行情
    - 估价
    - 闲置交易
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

# 闲鱼 · 二手行情与卖家商品调研

检索闲鱼二手与同城闲置商品、查看商品详情与指定卖家在售清单，辅助二手数码/潮玩/闲置商品实时行情估价与套利监控。

## 详细功能

- **查二手市场行情**　按关键词搜索闲鱼在售商品，快速摸清二手均价、成色差异与想要数。
- **看单品成色描述**　获取商品详情文案、价格与地域信息，核验核心配置与描述细节。
- **查卖家在售清单**　查看特定卖家名下全部在售宝贝，识别个人卖家与职业商家。

## 可以这样问

- 在闲鱼搜一下“MacBook Air M3 16G”，统计目前在售的常见价位区间。
- 查一下这个闲鱼商品的完整描述详情，顺便看看这个卖家还在卖哪些东西。
- 对比闲鱼上“富士 X100VI”的报价分布和想要人数。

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
