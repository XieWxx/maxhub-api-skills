---
slug: maxhub-1688-search
displayName: 1688 · 源头货源与图搜选品
name: maxhub-1688-search
version: 2.0.0
display_name: 1688 · 源头货源与图搜选品
display_name_en: MaxHub 1688 · Wholesale Sourcing and Image Search
description_zh: 支持 1688 关键词找货、以图搜同款源头货源及查看批发商品详情与起批量阶梯价，辅助电商找工厂、测算拿货成本与跨境一件代发选品。
description_en: Search 1688 wholesale suppliers by keyword or image URL and inspect tiered factory pricing and product details for sourcing cost calculation.
description: 支持 1688 关键词找货、以图搜同款源头货源及查看批发商品详情与起批量阶梯价，辅助电商找工厂、测算拿货成本与跨境一件代发选品。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🏭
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
    platform: alibaba1688
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=alibaba1688
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - 1688
    - alibaba1688
    - 找货源
    - 以图搜款
    - 批发价
    - 工厂供应链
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

# 1688 · 源头货源与图搜选品

支持 1688 关键词找货、以图搜同款源头货源及查看批发商品详情与起批量阶梯价，辅助电商找工厂、测算拿货成本与跨境一件代发选品。

## 详细功能

- **以图搜源头工厂**　传入商品图片 URL，快速在 1688 搜出同款源头供货商与批发价。
- **按词找货比价**　按关键词检索 1688 货源，筛选低起批量与高回头率工厂。
- **查阶梯批发详情**　查看商品起批量、阶梯拿货价、规格参数与供应商信息。

## 可以这样问

- 用这张商品图片 URL 在 1688 以图搜同款，找 5 家批发价最低的货源。
- 在 1688 搜一下“露营折叠桌”，整理起批量和批发价格区间。
- 查一下这个 1688 商品链接的详细规格和阶梯拿货价，帮我算下毛利空间。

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
