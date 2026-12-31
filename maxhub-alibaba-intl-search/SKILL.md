---
slug: maxhub-alibaba-intl-search
displayName: 阿里国际站 · 跨境 B2B 找厂与图搜货源
name: maxhub-alibaba-intl-search
version: 2.0.0
display_name: 阿里国际站 · 跨境 B2B 找厂与图搜货源
display_name_en: MaxHub API Alibaba.com · Global B2B Sourcing and Suppliers
description_zh: 支持阿里国际站（Alibaba.com）关键词与以图搜货、外贸工厂与供应商排行检索、商品详情/运费估算/优惠券、买家求购 RFQ 与评价分析，辅助跨境选品与 B2B 找厂。
description_en: Search Alibaba.com wholesale products by keyword or image, discover top B2B suppliers, inspect shipping estimates, buyer RFQs, and product/shop reviews.
description: 支持阿里国际站（Alibaba.com）关键词与以图搜货、外贸工厂与供应商排行检索、商品详情/运费估算/优惠券、买家求购 RFQ 与评价分析，辅助跨境选品与 B2B 找厂。仅需改写、创作或分析已提供的内容时无需联网。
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
      description: MaxHub API 直连密钥，仅 HTTP 方式需要，MCP 由客户端鉴权。
      required: false
      sensitive: true
    network:
    - https://www.aconfig.cn
    riskLevel: low
    defaultMode: read_only
    skillClass: maxhub-api-skill
    platform: alibaba_intl
    authType: bearer_env
    dataSource: MaxHub API V2 via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=alibaba_intl
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - 阿里国际站
    - alibaba_intl
    - Alibaba.com
    - 跨境B2B
    - 以图搜货
    - 外贸工厂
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

# 阿里国际站 · 跨境 B2B 找厂与图搜货源

支持阿里国际站（Alibaba.com）关键词与以图搜货、外贸工厂与供应商排行检索、商品详情/运费估算/优惠券、买家求购 RFQ 与评价分析，辅助跨境选品与 B2B 找厂。

## 详细功能

- **跨境找货与以图搜厂**　按关键词或图片 URL 检索阿里国际站货源，支持快速定制商品与类目商品筛选。
- **供应商实力与口碑评估**　搜索外贸工厂与供应商排行榜，查看店铺概况、在售商品及买家对店铺和商品的真实评价。
- **到岸成本与买家需求洞察**　查询商品详情、运费估算与优惠券，还可浏览买家求购（RFQ）列表及详情把握海外需求。

## 可以这样问

- 在阿里国际站搜一下 “portable espresso maker”，挑出 5 家高评分供应商对比起订量和单价。
- 用这张商品图片 URL 在阿里国际站以图搜同款，顺便帮我估算发往美国的运费。
- 查一下阿里国际站近期关于 “solar camping light” 的买家求购列表，看看海外买家最关注哪些规格。

## 接入 MaxHub API MCP（直接配置，免跳转）

在 Claude Desktop、Cursor、Codex、OpenClaw、Windsurf、TRAE、WorkBuddy 等客户端的 MCP 配置文件中加入：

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

告诉我关键词、链接或标识，再说说你想了解什么。优先通过已连接的 MaxHub API MCP 自动发现最新 V2 接口并执行查询。

默认只查公开内容，不会替你发帖、点赞、评论或下单。查询前，助手须先阅读[使用说明](GUIDE.md)中的执行步骤。
