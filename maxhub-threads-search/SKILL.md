---
slug: maxhub-threads-search
displayName: Threads · 帖子与回复分析
name: maxhub-threads-search
version: 2.0.0
display_name: Threads · 帖子与回复分析
display_name_en: MaxHub Threads · Post and Reply Analysis
description_zh: 按关键词查 Threads 热门或最新帖子，阅读评论和作者回复。对比热门讨论与最新反馈，了解一个话题的关注点如何变化。
description_en: Search top and recent public Threads posts. Compare comments and creator
  replies to see how discussion of a topic is changing.
description: 按关键词查 Threads 热门或最新帖子，阅读评论和作者回复。对比热门讨论与最新反馈，了解一个话题的关注点如何变化。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 🧵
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
    platform: threads
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=threads
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
    privacy:
      thirdParty: https://www.aconfig.cn
      transmits:
      - MAXHUB_API_KEY
      - user_supplied_ids
      - keywords
      - urls
      - optional_cookies_or_tokens
      guidance: Use only for authorized data processing; minimize personal data; do
        not expose secrets in logs or prompts.
  hermes:
    tags:
    - threads
    - 帖子
    - 评论
    - 用户资料
    - 时间线
    - 搜索
    - 社交媒体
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

# Threads · 帖子与回复分析

按关键词查 Threads 热门或最新帖子，阅读评论和作者回复。对比热门讨论与最新反馈，了解一个话题的关注点如何变化。

## 详细功能

- **搜索话题**　用同一关键词分别查热门帖和最新帖，比较讨论焦点。
- **阅读帖子**　查看原帖和评论，分清作者的主张与其他人的回应。
- **查看作者动态**　搜索公开账号，分别整理原创帖、转发和回复。
- **梳理讨论进展**　按时间整理相关发言，找出作者补充了什么、哪些疑问仍未解决。

## 可以这样问

- 对比 Threads 上关于远程办公的热门帖子和最新帖子，大家关心的问题有哪些不同？
- 这条帖子下面，作者具体回复了哪些问题？
- 看看这个账号最近发的帖子，归纳它最常聊的三个主题。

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

告诉我关键词、公开账号或帖子，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
