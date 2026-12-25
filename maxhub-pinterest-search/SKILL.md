---
slug: maxhub-pinterest-search
displayName: Pinterest · 灵感画板与广告素材分析
name: maxhub-pinterest-search
version: 2.0.0
display_name: Pinterest · 灵感画板与广告素材分析
display_name_en: MaxHub Pinterest · Pin, Board and Ad Creative Analysis
description_zh: 检索 Pinterest 图钉（Pins）、灵感画板（Boards）、分区、用户粉丝与评论，并支持查询 Pinterest 广告库广告主与投放素材详情，辅助海外视觉趋势研究、独立站选品与创意灵感采集。
description_en: Search Pinterest pins, boards, sections, comments, and ad library creatives to uncover visual design trends and e-commerce ad inspiration.
description: 检索 Pinterest 图钉（Pins）、灵感画板（Boards）、分区、用户粉丝与评论，并支持查询 Pinterest 广告库广告主与投放素材详情，辅助海外视觉趋势研究、独立站选品与创意灵感采集。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 📌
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
    platform: pinterest
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=pinterest
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - pinterest
    - 视觉灵感
    - 画板
    - 跨境设计
    - 海外广告素材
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

# Pinterest · 灵感画板与广告素材分析

检索 Pinterest 图钉（Pins）、灵感画板（Boards）、分区、用户粉丝与评论，并支持查询 Pinterest 广告库广告主与投放素材详情，辅助海外视觉趋势研究、独立站选品与创意灵感采集。

## 详细功能

- **搜灵感图钉与画板**　按关键词搜索热门 Pin 与画板，浏览画板分区及最新收藏内容。
- **看广告库与投放素材**　检索 Pinterest 广告主、广告列表与单条广告素材详情。
- **析互动评论与创作者**　查看 Pin 评论回复、创作者画板矩阵与粉丝列表。

## 可以这样问

- 在 Pinterest 搜一下 minimalist home office 的热门图钉和灵感画板。
- 查一下这个海外家居品牌在 Pinterest 广告库里正在投放哪些广告素材。
- 分析这个高人气 Pinterest 画板里最近收藏的 20 个 Pin 有哪些共同设计元素。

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
