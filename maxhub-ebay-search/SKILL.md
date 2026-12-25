---
slug: maxhub-ebay-search
displayName: eBay · 在售已售商品与店铺分析
name: maxhub-ebay-search
version: 2.0.0
display_name: eBay · 在售已售商品与店铺分析
display_name_en: MaxHub eBay · Active and Sold Listings Analysis
description_zh: 查询 eBay 在售商品搜索、已售成交记录（Sold Listings）、商品详情、评价与卖家店铺信息，辅助海外二手/汽配/收藏品真实成交价测算与选品。
description_en: Search active and sold eBay listings, inspect item details, buyer reviews, and seller stores for real sold-price benchmarking.
description: 查询 eBay 在售商品搜索、已售成交记录（Sold Listings）、商品详情、评价与卖家店铺信息，辅助海外二手/汽配/收藏品真实成交价测算与选品。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🏷️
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
    platform: ebay
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=ebay
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - ebay
    - 跨境电商
    - 已售价格
    - 成交调研
    - 海外店铺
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

# eBay · 在售已售商品与店铺分析

查询 eBay 在售商品搜索、已售成交记录（Sold Listings）、商品详情、评价与卖家店铺信息，辅助海外二手/汽配/收藏品真实成交价测算与选品。

## 详细功能

- **对比在售与真实成交**　同时检索在售列表与已售商品（Sold），核对真实成交价而非虚高挂牌价。
- **查单品与口碑**　获取商品详情与评价反馈，判断成色、运费与售后关注点。
- **看卖家店铺**　查询卖家店铺资料与品类布局，分析海外垂类大卖打法。

## 可以这样问

- 在 eBay 上查一下 vintage camera 的已售成交记录，算一下近期的中位成交价。
- 搜一下 eBay 在售的便携咖啡机，对比挂牌价和已售价格的差距。
- 帮我查一下这个 eBay 卖家店铺的资料和主营商品评价。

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
