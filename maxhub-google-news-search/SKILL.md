---
slug: maxhub-google-news-search
displayName: Google 新闻 · 全球热点舆情检索
name: maxhub-google-news-search
version: 2.0.0
display_name: Google 新闻 · 全球热点舆情检索
display_name_en: MaxHub Google News · Global News and Media Monitoring
description_zh: 实时检索 Google News 全球主流媒体新闻报道，支持按品牌、行业、人物或突发事件追踪多地区舆情动态，辅助公关监测与市场情报简报编写。
description_en: Search global media coverage via Google News by brand, industry, person, or breaking event for PR monitoring and intelligence briefs.
description: 实时检索 Google News 全球主流媒体新闻报道，支持按品牌、行业、人物或突发事件追踪多地区舆情动态，辅助公关监测与市场情报简报编写。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🗞️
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
    platform: google_news
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=google_news
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - google_news
    - Google新闻
    - 全球舆情
    - 媒体监测
    - 行业快讯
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

# Google 新闻 · 全球热点舆情检索

实时检索 Google News 全球主流媒体新闻报道，支持按品牌、行业、人物或突发事件追踪多地区舆情动态，辅助公关监测与市场情报简报编写。

## 详细功能

- **追全球媒体报道**　按关键词聚合全球权威媒体最新文章，覆盖科技、财经与消费行业。
- **品牌与竞品舆情监控**　定期检索品牌或竞品动态，快速生成结构化新闻摘要。

## 可以这样问

- 搜一下 Google 新闻上最近一周关于 OpenAI 和 Anthropic 的重点报道，按时间线整理。
- 查一下这个出海品牌最近在欧美媒体上有没有新的融资或负面新闻。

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
