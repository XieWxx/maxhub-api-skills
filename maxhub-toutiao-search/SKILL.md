---
slug: maxhub-toutiao-search
displayName: 今日头条 · 内容与评论分析
name: maxhub-toutiao-search
version: 1.0.2
display_name: 今日头条 · 内容与评论分析
display_name_en: MaxHub Toutiao · Content and Comment Analysis
description_zh: 通过今日头条文章或视频 ID 查看内容详情、评论和作者资料。对照原文与读者反馈，归纳主要观点和争议。
description_en: Look up public Toutiao articles and videos by ID. Review author profiles and comments to compare the original claims with audience reactions.
description: 通过今日头条文章或视频 ID 查看内容详情、评论和作者资料。对照原文与读者反馈，归纳主要观点和争议。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 1.0.2
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 📰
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
    platform: toutiao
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
    - toutiao
    - 今日头条
    - 文章
    - 视频
    - 评论
    - 媒体号
    - 搜索
    - 热榜
    - 资讯分析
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

# 今日头条 · 内容与评论分析

用今日头条文章或视频编号 查看内容详情、评论和作者资料。对照原文与读者反馈，归纳主要观点和争议。

## 详细功能

- **文章阅读**　整理标题、正文和作者信息，提炼文章结论及支撑材料。
- **视频梳理**　查看视频标题、简介和发布信息，快速判断视频在讲什么。
- **评论分析**　分别查看文章和视频评论，整理认同、质疑和读者补充的案例。
- **作者查询**　查看公开作者资料，了解发布者的背景和自我介绍。

## 可以这样问

- 根据这篇头条文章和评论，整理作者的观点以及读者提出的反例。
- 用三句话概括这篇文章的主要观点。
- 看看这条视频的评论，列出观众希望作者补充的细节。

## 怎么开始

> **推荐接入 MaxHub MCP**：一次配置，19 个 Skill 通用且自动同步最新接口与最优优先级，后续免更新 Skill。配置方式见 [MaxHub MCP 接入指南](https://www.aconfig.cn/skills?guide=mcp)。

告诉我文章编号或视频编号，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
