---
slug: maxhub-weibo-search
displayName: 微博 · 热搜与舆情分析
name: maxhub-weibo-search
version: 1.0.2
display_name: 微博 · 热搜与舆情分析
display_name_en: MaxHub Weibo · Trend and Sentiment Analysis
description_zh: 查看微博热搜，搜索相关博文，梳理评论和转发中的主要观点。结合账号公开动态，追踪事件进展与用户反馈。
description_en: Explore Weibo trends and search public posts. Compare comments, reposts and account updates to track events and summarize public reactions.
description: 查看微博热搜，搜索相关博文，梳理评论和转发中的主要观点。结合账号公开动态，追踪事件进展与用户反馈。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 1.0.2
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
    dataSource: MaxHub API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      intentIndex: references/recipes/_index.md
      chainDetails: references/recipes/<domain>.md
      fieldFlow: references/param-mappings.md
      endpointWhitelist: references/endpoints_whitelist.yaml
      selectionPolicy: goal_and_inputs_first; reuse_results; ask_if_ambiguous
      parameterPolicy: use recipe extract/in_map and field-flow dictionary; never invent path or parameters
    privacy:
      thirdParty: https://www.aconfig.cn
      transmits:
      - MAXHUB_API_KEY
      - user_supplied_ids
      - keywords
      - urls
      - optional_cookies_or_tokens
      guidance: Use only for authorized data processing; minimize personal data; do not expose secrets in logs or prompts.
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

## 怎么开始

> **推荐接入 MaxHub MCP**：一次配置，19 个 Skill 通用且自动同步最新接口与最优优先级，后续免更新 Skill。配置方式见 [MaxHub MCP 接入指南](https://www.aconfig.cn/skills?guide=mcp)。

告诉我热搜词、博主或一条微博，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
