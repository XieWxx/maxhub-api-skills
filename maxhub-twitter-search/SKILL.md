---
slug: maxhub-twitter-search
displayName: X（推特） · 趋势与推文分析
name: maxhub-twitter-search
version: 1.0.2
display_name: X（推特） · 趋势与推文分析
display_name_en: MaxHub X (Twitter) · Trend and Post Analysis
description_zh: 查 X（Twitter）热门趋势，按关键词搜索推文，查看回复、转发用户和账号动态。适合追踪事件进展，比较不同立场的讨论。
description_en: Explore trends and search public posts on X (Twitter). Review replies, reposts and account timelines to compare reactions to an event.
description: 查 X（Twitter）热门趋势，按关键词搜索推文，查看回复、转发用户和账号动态。适合追踪事件进展，比较不同立场的讨论。仅需改写、创作或分析已提供的内容时无需联网。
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
    platform: twitter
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
    - twitter
    - X
    - 推文
    - 回复
    - 用户资料
    - 粉丝
    - 关注
    - 搜索
    - 趋势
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

# X（推特） · 趋势与推文分析

查 X（Twitter）热门趋势，按关键词搜索推文，查看回复、转发用户和账号动态。适合追踪事件进展，比较不同立场的讨论。

## 详细功能

- **趋势追踪**　查看热门趋势，按关键词搜索相关推文，整理事件时间线。
- **推文详情**　阅读原帖，查看发布时间和互动情况，核对转述是否符合原意。
- **回复与转发**　分别查看热门讨论、最新回复和公开转发用户，比较不同反应。
- **账号动态**　查看账号资料，将发布的推文、回复和图片视频分开整理。
- **关注关系**　查看公开关注和粉丝列表，寻找与该话题相关的其他账号。

## 可以这样问

- 查一下这条推文的最新评论，归纳支持和反对的主要理由。
- 找几条关于这次产品发布的推文，按发布时间排好。
- 把这个账号最近发布的消息和回复分开整理。

## 怎么开始

> **推荐接入 MaxHub MCP**：一次配置，19 个 Skill 通用且自动同步最新接口与最优优先级，后续免更新 Skill。配置方式见 [MaxHub MCP 接入指南](https://www.aconfig.cn/skills?guide=mcp)。

告诉我话题、账号或推文，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
