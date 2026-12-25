---
slug: maxhub-etsy-search
displayName: Etsy · 手作创意商品与店铺分析
name: maxhub-etsy-search
version: 2.0.0
display_name: Etsy · 手作创意商品与店铺分析
display_name_en: MaxHub Etsy · Handmade, Craft and Boutique Shop Analysis
description_zh: 检索 Etsy 创意手作与定制礼品、查看商品详情、买家晒图评价与独立店铺资料，辅助文创出海、POD 定制选品与设计趋势洞察。
description_en: Explore Etsy handmade and custom listings, inspect product details, buyer reviews, and boutique shop profiles for POD and craft trend research.
description: 检索 Etsy 创意手作与定制礼品、查看商品详情、买家晒图评价与独立店铺资料，辅助文创出海、POD 定制选品与设计趋势洞察。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🎨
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
    platform: etsy
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=etsy
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - etsy
    - 手作电商
    - POD定制
    - 文创出海
    - 独立店铺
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

# Etsy · 手作创意商品与店铺分析

检索 Etsy 创意手作与定制礼品、查看商品详情、买家晒图评价与独立店铺资料，辅助文创出海、POD 定制选品与设计趋势洞察。

## 详细功能

- **挖创意与 POD 趋势**　按关键词搜索 Etsy 热门定制礼品、数字模板与文创周边。
- **析商品详情与评价**　查看商品价格、定制选项与真实买家评价，提炼高溢价卖点。
- **查标杆独立店铺**　查看店铺销量、好评率与定位简介，拆解细分爆款店铺模型。

## 可以这样问

- 在 Etsy 搜一下 personalized pet portrait，总结热销商品的定价区间和定制玩法。
- 查一下这个 Etsy 店铺的资料、主力商品详情和买家好评关键词。
- 对比这几款 Etsy 婚礼定制礼品的详情和评论反馈。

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
