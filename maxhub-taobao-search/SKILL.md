---
slug: maxhub-taobao-search
displayName: 淘宝 · 商品问答与店铺评价分析
name: maxhub-taobao-search
version: 2.0.0
display_name: 淘宝 · 商品问答与店铺评价分析
display_name_en: MaxHub Taobao · Product Q&A, Reviews and Shop Analysis
description_zh: 检索淘宝与天猫商品、查看商品详情、买家评价、问大家问题列表及店铺资料，辅助国内电商选品、消费者疑虑挖掘与竞店分析。
description_en: Search Taobao and Tmall listings, inspect product details, buyer reviews, Ask Everyone Q&A lists, and shop profiles.
description: 检索淘宝与天猫商品、查看商品详情、买家评价、问大家问题列表及店铺资料，辅助国内电商选品、消费者疑虑挖掘与竞店分析。仅需改写、创作或分析已提供的内容时无需联网。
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
    platform: taobao
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=taobao
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - taobao
    - 淘宝
    - 天猫
    - 问大家
    - 商品评价
    - 电商选品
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

# 淘宝 · 商品问答与店铺评价分析

检索淘宝与天猫商品、查看商品详情、买家评价、问大家问题列表及店铺资料，辅助国内电商选品、消费者疑虑挖掘与竞店分析。

## 详细功能

- **搜淘宝天猫商品**　按关键词搜索商品，对比价格带、销量与主图卖点。
- **挖“问大家”真实疑虑**　提取商品问大家问题列表与买家评价，精准发现下单前核心顾虑。
- **查店铺资料**　查看店铺评分与基础资料，对比同品类头部店铺结构。

## 可以这样问

- 在淘宝搜一下“防晒衣女”，整理热销款的价格区间和卖点关键词。
- 查一下这个淘宝商品的评价和“问大家”列表，看看大家下单前最担心什么。
- 看看这家淘宝店的店铺资料和主推商品详情。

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
