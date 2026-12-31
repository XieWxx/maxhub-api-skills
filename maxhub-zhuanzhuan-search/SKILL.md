---
slug: maxhub-zhuanzhuan-search
displayName: 转转 · 官方验二手行情与回收估价
name: maxhub-zhuanzhuan-search
version: 2.0.0
display_name: 转转 · 官方验二手行情与回收估价
display_name_en: MaxHub API Zhuanzhuan · Used Market Pricing and Recycle Quotes
description_zh: 支持转转官方验二手商品搜索、验机报告与商品详情、机型二手行情、回收参考价、同机型在售比价及黄金回收价查询，辅助二手数码估价与捡漏比价。
description_en: Search Zhuanzhuan certified used devices, inspect inspection reports, resale market prices, recycle quotes, gold buyback rates, and buyer reviews.
description: 支持转转官方验二手商品搜索、验机报告与商品详情、机型二手行情、回收参考价、同机型在售比价及黄金回收价查询，辅助二手数码估价与捡漏比价。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: ♻️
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
    platform: zhuanzhuan
    authType: bearer_env
    dataSource: MaxHub API V2 via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=zhuanzhuan
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - 转转
    - zhuanzhuan
    - 二手行情
    - 回收估价
    - 官方验
    - 黄金回收价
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

# 转转 · 官方验二手行情与回收估价

支持转转官方验二手商品搜索、验机报告与商品详情、机型二手行情、回收参考价、同机型在售比价及黄金回收价查询，辅助二手数码估价与捡漏比价。

## 详细功能

- **官方验搜索与验机详情**　搜索转转官方验在售商品，查看商品详情、成色信息、验机报告与买家评价。
- **二手行情与同机型比价**　查询指定机型的二手市场成交行情及同机型在售报价列表，快速判断价格是否划算。
- **数码回收与黄金回收估价**　查询热门手机/数码机型回收参考价，以及当日黄金回收实时参考价。

## 可以这样问

- 查一下转转上 iPhone 15 Pro 256G 的二手行情价和当前官方验在售比价。
- 帮我查一下今天转转的黄金回收价，再看看华为 Mate 60 Pro 的回收参考价。
- 在转转搜一下“MacBook Air M2”，整理 5 个成色较好、性价比高的官方验商品。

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
