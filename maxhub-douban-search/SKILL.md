---
slug: maxhub-douban-search
displayName: 豆瓣 · 影评书评与小组话题分析
name: maxhub-douban-search
version: 2.0.0
display_name: 豆瓣 · 影评书评与小组话题分析
display_name_en: MaxHub Douban · Movie/Book Reviews and Group Topic Analysis
description_zh: 检索豆瓣电影、图书、剧集条目、提取短评与深度影评/书评，以及浏览豆瓣小组讨论话题，辅助文化内容口碑调研、观众情绪分析与选题挖掘。
description_en: Search Douban movies, books, and shows, extract short comments, long reviews, and group discussion topics for cultural sentiment analysis.
description: 检索豆瓣电影、图书、剧集条目、提取短评与深度影评/书评，以及浏览豆瓣小组讨论话题，辅助文化内容口碑调研、观众情绪分析与选题挖掘。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 📚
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
    platform: douban
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=douban
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - douban
    - 豆瓣
    - 影评
    - 书评
    - 豆瓣小组
    - 口碑分析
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

# 豆瓣 · 影评书评与小组话题分析

检索豆瓣电影、图书、剧集条目、提取短评与深度影评/书评，以及浏览豆瓣小组讨论话题，辅助文化内容口碑调研、观众情绪分析与选题挖掘。

## 详细功能

- **搜影视与图书条目**　按关键词搜索豆瓣电影、剧集和图书，定位评分与基础条目信息。
- **析短评与长评口碑**　批量读取观众短评与深度影评/书评，提炼核心褒贬维度。
- **看豆瓣小组讨论**　抓取公开豆瓣小组话题与跟帖讨论，洞察垂类圈层观点。

## 可以这样问

- 搜一下这部新上映电影在豆瓣的短评和长评，总结观众最满意和最吐槽的 3 个点。
- 看看这个豆瓣小组话题里大家都在讨论什么，整理主流观点。
- 对比这两本书在豆瓣上的评价口碑和读者适用人群。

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
