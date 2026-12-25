---
slug: maxhub-shopee-search
displayName: Shopee · 东南亚选品与热搜分析
name: maxhub-shopee-search
version: 2.0.0
display_name: Shopee · 东南亚选品与热搜分析
display_name_en: MaxHub Shopee · Southeast Asia Product and Shop Analysis
description_zh: 检索 Shopee 东南亚各站点热搜词、类目表、商品搜索、商品详情规格、买家评价与店铺概况，辅助东南亚跨境选品、定价与竞店监控。
description_en: Research Shopee Southeast Asia trending searches, categories, product details, specs, buyer reviews, and shop profiles for cross-border e-commerce.
description: 检索 Shopee 东南亚各站点热搜词、类目表、商品搜索、商品详情规格、买家评价与店铺概况，辅助东南亚跨境选品、定价与竞店监控。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🛍️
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
    platform: shopee
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=shopee
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - shopee
    - 虾皮
    - 东南亚电商
    - 跨境选品
    - 店铺分析
    - 热搜词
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

# Shopee · 东南亚选品与热搜分析

检索 Shopee 东南亚各站点热搜词、类目表、商品搜索、商品详情规格、买家评价与店铺概况，辅助东南亚跨境选品、定价与竞店监控。

## 详细功能

- **追站点热搜与联想词**　获取各站点热搜词、搜索联想词与类目结构，捕捉区域消费趋势。
- **看商品规格与评价**　查询商品详情、规格参数与真实买家评价，核对卖点和差评原因。
- **析竞店规模与动销**　查看店铺概况、评分与在售商品矩阵，对比头部卖家运营策略。

## 可以这样问

- 查一下 Shopee 马来西亚站当前的热搜词和美妆类目热销商品。
- 搜一下 Shopee 新加坡站的 portable fan，整理销量前 10 的价格带和店铺评分。
- 帮我看看这个 Shopee 商品的规格参数和最新买家差评都在吐槽什么。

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
