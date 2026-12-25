---
slug: maxhub-similarweb-search
displayName: SimilarWeb · 网站流量与受众竞品分析
name: maxhub-similarweb-search
version: 2.0.0
display_name: SimilarWeb · 网站流量与受众竞品分析
display_name_en: MaxHub SimilarWeb · Website Traffic, Audience and Competitor Analysis
description_zh: 查询目标网站的 SimilarWeb 流量估算、受众国家/人群画像及同类竞品网站列表，辅助海外独立站竞品监控、SaaS 增长评估与市场规模测算。
description_en: Analyze website traffic estimates, audience demographics/geography, and top competing domains via SimilarWeb data.
description: 查询目标网站的 SimilarWeb 流量估算、受众国家/人群画像及同类竞品网站列表，辅助海外独立站竞品监控、SaaS 增长评估与市场规模测算。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🌐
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
    platform: similarweb
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=similarweb
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - similarweb
    - 网站流量
    - 独立站分析
    - 受众画像
    - 竞品网站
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

# SimilarWeb · 网站流量与受众竞品分析

查询目标网站的 SimilarWeb 流量估算、受众国家/人群画像及同类竞品网站列表，辅助海外独立站竞品监控、SaaS 增长评估与市场规模测算。

## 详细功能

- **看网站流量规模**　查询目标网站访问量、排名与核心流量概况，衡量增长势头。
- **析受众地域画像**　获取访客主要国家分布与受众特征，验证出海目标市场。
- **找同赛道竞品站**　一键拉取相似竞品域名清单，辅助竞品矩阵横向对比。

## 可以这样问

- 帮我查一下 cursor.com 的 SimilarWeb 流量概况、受众画像和主要竞品网站。
- 对比这 3 个海外 AI 独立站的受众地区分布和相似竞品。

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
