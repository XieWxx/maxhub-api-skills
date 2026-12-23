---
slug: maxhub-xigua-search
displayName: 西瓜视频 · 作品与评论分析
name: maxhub-xigua-search
version: 1.0.2
display_name: 西瓜视频 · 作品与评论分析
display_name_en: MaxHub Xigua Video · Video and Comment Analysis
description_zh: 按关键词搜索西瓜视频，查看视频详情、评论和作者作品列表。对比同一主题下不同作者的内容，找出观众希望深入了解的问题。
description_en: Search public Xigua videos by keyword. Compare video details, comments and creator uploads to find questions viewers want answered.
description: 按关键词搜索西瓜视频，查看视频详情、评论和作者作品列表。对比同一主题下不同作者的内容，找出观众希望深入了解的问题。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 1.0.2
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 🍉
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
    platform: xigua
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
    - xigua
    - 西瓜视频
    - 视频详情
    - 作者
    - 评论
    - 搜索
    - 推荐
    - 中视频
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

# 西瓜视频 · 作品与评论分析

按关键词搜索西瓜视频，查看视频详情、评论和作者作品列表。对比同一主题下不同作者的内容，找出观众希望深入了解的问题。

## 详细功能

- **搜索视频**　按关键词查找同一主题下的视频，整理标题、作者和内容简介。
- **查看作品**　阅读视频详情，查找可用的播放入口，挑选适合继续观看的内容。
- **整理评论**　逐页查看观众留言，归纳常见疑问、经验补充和改进建议。
- **分析作者**　浏览作者资料和投稿列表，按主题整理系列作品和观看顺序。

## 可以这样问

- 搜西瓜视频上的家庭种菜教程，看看初学者在评论里经常卡在哪一步。
- 把这位作者的作品按主题分组，推荐几条适合入门的视频。
- 看看这条教程的评论，整理观众遇到的操作难点。

## 怎么开始

> **推荐接入 MaxHub MCP**：一次配置，19 个 Skill 通用且自动同步最新接口与最优优先级，后续免更新 Skill。配置方式见 [MaxHub MCP 接入指南](https://www.aconfig.cn/skills?guide=mcp)。

告诉我视频主题、具体视频或作者主页，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
