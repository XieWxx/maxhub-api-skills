---
slug: maxhub-weibo-search
displayName: 微博 · 热搜与舆情分析
name: maxhub-weibo-search
version: 2.0.0
display_name: 微博 · 热搜与舆情分析
display_name_en: MaxHub Weibo · Trend and Sentiment Analysis
description_zh: 查看微博热搜，搜索相关博文，梳理评论和转发中的主要观点。结合账号公开动态，追踪事件进展与用户反馈。
description_en: Explore Weibo trends and search public posts. Compare comments, reposts
  and account updates to track events and summarize public reactions.
description: 查看微博热搜，搜索相关博文，梳理评论和转发中的主要观点。结合账号公开动态，追踪事件进展与用户反馈。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 🐦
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
    platform: weibo
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=weibo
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
    - weibo
    - 微博
    - 微博内容
    - 评论
    - 转发
    - 用户资料
    - 热搜
    - 话题
    - 榜单
    - 舆情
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

# 微博 · 热搜与舆情分析

查看微博热搜，搜索相关博文，梳理评论和转发中的主要观点。结合账号公开动态，追踪事件进展与用户反馈。

## 详细功能

- **热搜与榜单**　查看热搜和娱乐、生活、社会等分类榜，了解热度变化和相关搜索词。
- **查找内容**　分别搜索实时微博、图片、视频、话题和用户，找到事件相关材料。
- **还原传播过程**　对照原帖、转发、评论和后续回复，按时间梳理主要观点。
- **分析博主**　查看公开资料、原创微博和账号内的关键词搜索结果，了解博主长期关注的主题。
- **整理多媒体**　浏览博主的视频合集、相册、文章和音频，按内容形式分类。
- **发现相关话题**　从推荐内容、超话和关联搜索中寻找延伸讨论。

## 可以这样问

- 查这个热搜下的相关微博，区分原帖信息和评论里的猜测。
- 把这个博主最近几条相关微博按时间排好。
- 对比原帖评论和转发里的观点，看看大家的分歧在哪里。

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

告诉我热搜词、博主或一条微博，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
