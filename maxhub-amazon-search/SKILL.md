---
slug: maxhub-amazon-search
displayName: Amazon · 选品榜单与关键词分析
name: maxhub-amazon-search
version: 2.0.0
display_name: Amazon · 选品榜单与关键词分析
display_name_en: MaxHub Amazon · Product Research, Bestsellers and Keyword Analysis
description_zh: 查询 Amazon 商品搜索、畅销榜、类目热销、卖家报价与库存估算、评论口碑，以及关键词搜索量、反查出单词与竞品共同关键词，辅助亚马逊跨境选品与 Listing 优化。
description_en: Analyze Amazon products, bestsellers, seller offers, stock estimates, reviews, keyword search volume, ranked keywords, and competitor keyword intersections.
description: 查询 Amazon 商品搜索、畅销榜、类目热销、卖家报价与库存估算、评论口碑，以及关键词搜索量、反查出单词与竞品共同关键词，辅助亚马逊跨境选品与 Listing 优化。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 📦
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
    platform: amazon
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=amazon
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - amazon
    - 亚马逊
    - 跨境电商
    - 选品
    - 关键词反查
    - ASIN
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

# Amazon · 选品榜单与关键词分析

查询 Amazon 商品搜索、畅销榜、类目热销、卖家报价与库存估算、评论口碑，以及关键词搜索量、反查出单词与竞品共同关键词，辅助亚马逊跨境选品与 Listing 优化。

## 详细功能

- **查榜单与类目选品**　抓取 Amazon 畅销榜、类目商品和关键词搜索结果，发现蓝海细分品。
- **看竞品报价与库存**　传入 ASIN 查询商品详情、多卖家报价、估算库存件数与用户评价。
- **反查关键词与流量词**　查询关键词搜索量、单品排名词、竞品商品及多 ASIN 共同关键词。

## 可以这样问

- 在 Amazon 美国站搜一下 wireless charger，列出前 10 个商品的价格、评分和评论数。
- 帮我反查这两个 ASIN 的竞品和共同关键词，找出高搜索量的核心流量词。
- 看看这个 ASIN 目前有哪些卖家报价、库存大概还有多少，以及差评集中在哪些痛点。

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
