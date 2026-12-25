---
slug: maxhub-temu-search
displayName: Temu · 跨境低价选品调研
name: maxhub-temu-search
version: 2.0.0
display_name: Temu · 跨境低价选品调研
display_name_en: MaxHub Temu · Cross-border Product and Pricing Research
description_zh: 检索 Temu 跨境在售商品与详情概况，对比全托管/半托管热销品的价格带与销量表现，辅助跨境电商选品与竞价参考。
description_en: Search Temu listings and inspect product profiles to benchmark cross-border pricing and bestseller traction.
description: 检索 Temu 跨境在售商品与详情概况，对比全托管/半托管热销品的价格带与销量表现，辅助跨境电商选品与竞价参考。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🧡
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
    platform: temu
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=temu
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - temu
    - 拼多多跨境
    - 跨境选品
    - 全托管
    - 海外比价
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

# Temu · 跨境低价选品调研

检索 Temu 跨境在售商品与详情概况，对比全托管/半托管热销品的价格带与销量表现，辅助跨境电商选品与竞价参考。

## 详细功能

- **搜 Temu 热销商品**　按关键词搜索 Temu 在售爆款，观察平台极低价带与热卖样式。
- **查商品与详情概况**　获取商品核心详情、售价与基础表现，辅助跨平台比价。

## 可以这样问

- 在 Temu 搜一下 desk organizer，列出前 10 款的售价和销量表现。
- 查一下这个 Temu 商品链接的详情概况，和 Amazon 同款对比价格。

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
