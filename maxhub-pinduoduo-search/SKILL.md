---
slug: maxhub-pinduoduo-search
displayName: 拼多多 · 爆款比价与百亿补贴选品
name: maxhub-pinduoduo-search
version: 2.0.0
display_name: 拼多多 · 爆款比价与百亿补贴选品
display_name_en: MaxHub API Pinduoduo · Product Search, Subsidy and Reviews
description_zh: 支持拼多多关键词搜品、百亿补贴与限时秒杀筛选、商品详情与评价深挖、店铺商品和直播间榜查询，辅助电商比价选品与口碑分析。
description_en: Search Pinduoduo products, Hundred-Billion Subsidy deals, flash sales, shop catalogs, live rankings, and buyer reviews for e-commerce benchmarking.
description: 支持拼多多关键词搜品、百亿补贴与限时秒杀筛选、商品详情与评价深挖、店铺商品和直播间榜查询，辅助电商比价选品与口碑分析。仅需改写、创作或分析已提供的内容时无需联网。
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
      description: MaxHub API 直连密钥，仅 HTTP 方式需要，MCP 由客户端鉴权。
      required: false
      sensitive: true
    network:
    - https://www.aconfig.cn
    riskLevel: low
    defaultMode: read_only
    skillClass: maxhub-api-skill
    platform: pinduoduo
    authType: bearer_env
    dataSource: MaxHub API V2 via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=pinduoduo
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - 拼多多
    - pinduoduo
    - 百亿补贴
    - 电商选品
    - 比价
    - 商品评价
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

# 拼多多 · 爆款比价与百亿补贴选品

支持拼多多关键词搜品、百亿补贴与限时秒杀筛选、商品详情与评价深挖、店铺商品和直播间榜查询，辅助电商比价选品与口碑分析。

## 详细功能

- **热词与爆款选品**　查拼多多热搜词、搜索联想词、首页推荐榜、限时秒杀与直播间热榜，快速捕捉低价爆款。
- **百亿补贴精准比价**　浏览百亿补贴商品池或按商品 ID 判定是否享受百亿补贴，核算全网底价空间。
- **详情评价与店铺深挖**　查看商品详情、买家真实评价、店铺概况与在售商品列表，辅助竞品调研。

## 可以这样问

- 在拼多多搜一下“无线洗车机”，对比销量前 10 的价格和是否进入百亿补贴。
- 查一下拼多多百亿补贴数码类目最近有哪些爆款，整理价格与评价口碑。
- 抓一下这个拼多多商品 ID 的详情和买家评价，总结大家最常吐槽的 3 个问题。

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
