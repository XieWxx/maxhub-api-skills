---
slug: maxhub-jd-search
displayName: 京东 · 商品 SKU 与评价分析
name: maxhub-jd-search
version: 2.0.0
display_name: 京东 · 商品 SKU 与评价分析
display_name_en: MaxHub JD.com · Product SKU, Pricing and Review Analysis
description_zh: 检索京东商品列表、商品详情、实时价格、全量 SKU 变体价格、商详介绍图、用户评价与店铺资料，辅助国内电商选品、价格监控与口碑调研。
description_en: Search JD.com products, inspect real-time prices, full SKU variants, product description images, customer reviews, and shop profiles.
description: 检索京东商品列表、商品详情、实时价格、全量 SKU 变体价格、商详介绍图、用户评价与店铺资料，辅助国内电商选品、价格监控与口碑调研。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🛒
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
    platform: jd
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=jd
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - jd
    - 京东
    - 国内电商
    - SKU价格
    - 商品评价
    - 比价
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

# 京东 · 商品 SKU 与评价分析

检索京东商品列表、商品详情、实时价格、全量 SKU 变体价格、商详介绍图、用户评价与店铺资料，辅助国内电商选品、价格监控与口碑调研。

## 详细功能

- **搜商品与比价格**　按关键词检索京东商品，查询单品实时售价与多规格 SKU 价格表。
- **看详情图与卖点**　提取商品完整详情与商详介绍图，快速拆解竞品视觉和卖点结构。
- **析买家评价与店铺**　拉取商品评论归纳好评/差评关键词，查看所属旗舰店或自营店资料。

## 可以这样问

- 在京东搜一下“人体工学椅”，对比销量靠前 8 款的价格区间和店铺类型。
- 查一下这个京东商品链接下所有 SKU 规格的实时价格和用户差评痛点。
- 把这款京东商品的详情信息、商详图和店铺资料整理出来。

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
