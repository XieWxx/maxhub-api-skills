---
slug: maxhub-company-data-search
displayName: 商业情报 · 企业画像与竞品分析
name: maxhub-company-data-search
version: 2.0.0
display_name: 商业情报 · 企业画像与竞品分析
display_name_en: MaxHub Company Data · Company Enrichment, Brands and Peers
description_zh: 检索全球企业与品牌信息，支持按域名或名称补全公司画像（规模、融资、行业、所在地等）及自动识别同行与竞争对手，辅助 B2B 获客线索丰富、行研与竞品地图绘制。
description_en: Search companies and brands, enrich company profiles by domain or name, and discover industry peers and competitors for B2B research.
description: 检索全球企业与品牌信息，支持按域名或名称补全公司画像（规模、融资、行业、所在地等）及自动识别同行与竞争对手，辅助 B2B 获客线索丰富、行研与竞品地图绘制。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🏢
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
    platform: company_data
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=company_data
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - company_data
    - 企业画像
    - 商业情报
    - 竞品地图
    - B2B获客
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

# 商业情报 · 企业画像与竞品分析

检索全球企业与品牌信息，支持按域名或名称补全公司画像（规模、融资、行业、所在地等）及自动识别同行与竞争对手，辅助 B2B 获客线索丰富、行研与竞品地图绘制。

## 详细功能

- **企业与品牌检索**　按关键词快速检索全球目标企业与品牌主体。
- **一键补全公司画像**　输入官网域名或公司名获取行业分类、人员规模、总部与业务简介。
- **发现同行与竞品**　自动挖掘同赛道核心竞争对手列表，快速绘制行业格局。

## 可以这样问

- 帮我补全 stripe.com 的公司画像，并列出它的主要同行和竞争对手。
- 检索与 “AI code editor” 相关的海外科技品牌，整理成一份简明公司清单。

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
