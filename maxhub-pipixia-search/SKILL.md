---
slug: maxhub-pipixia-search
displayName: 皮皮虾 · 热榜与评论分析
name: maxhub-pipixia-search
version: 1.0.2
display_name: 皮皮虾 · 热榜与评论分析
display_name_en: MaxHub Pipixia · Trend and Comment Analysis
description_zh: 查皮皮虾热搜榜、话题和热门段子，查看帖子互动数据及评论。结合原帖和高频回复，解释一个梗为什么受欢迎。
description_en: Explore public Pipixia trends, hashtags and humor posts. Review engagement and comments to understand how a joke caught on.
description: 查皮皮虾热搜榜、话题和热门段子，查看帖子互动数据及评论。结合原帖和高频回复，解释一个梗为什么受欢迎。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 1.0.2
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 🦐
    primaryEnv: MAXHUB_API_KEY
    env:
    - name: MAXHUB_API_KEY
      description: MaxHub 直连密钥，仅 HTTP 方式需要，MCP 由客户端鉴权。
      required: false
      sensitive: true
    network:
    - https://www.aconfig.cn
    riskLevel: medium
    defaultMode: read_only
    skillClass: maxhub-api-skill
    platform: pipixia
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
    - pipixia
    - 皮皮虾
    - 作品详情
    - 评论
    - 搜索
    - 热搜
    - 话题
    - 首页流
    - restricted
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

# 皮皮虾 · 热榜与评论分析

查皮皮虾热搜榜、话题和热门段子，查看帖子互动数据及评论。结合原帖和高频回复，解释一个梗为什么受欢迎。

## 详细功能

- **发现热门内容**　浏览首页推荐、短剧和热搜榜，查看热词背后的相关帖子。
- **拆解段子**　查看原帖、视频和互动统计，结合热门评论解释笑点。
- **追踪话题**　按关键词或话题标签找帖子，对比同一个梗的不同版本。
- **了解作者**　查看公开主页和历史投稿，整理作者常用的题材和表达方式。
- **分享作品**　为指定帖子获取便于转发的短链接，由你决定是否分享。

## 可以这样问

- 看这条皮皮虾帖子和评论，解释大家反复提到的梗。
- 今天热搜榜上有什么好玩的段子？
- 对比这两条帖子的互动情况，看看评论里大家都在接什么梗。

## 怎么开始

> **推荐接入 MaxHub MCP**：一次配置，19 个 Skill 通用且自动同步最新接口与最优优先级，后续免更新 Skill。配置方式见 [MaxHub MCP 接入指南](https://www.aconfig.cn/skills?guide=mcp)。

告诉我热搜词、话题或具体帖子，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
