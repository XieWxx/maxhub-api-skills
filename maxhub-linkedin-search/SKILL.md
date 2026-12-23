---
slug: maxhub-linkedin-search
displayName: LinkedIn · 公司与职位分析
name: maxhub-linkedin-search
version: 1.0.2
display_name: LinkedIn · 公司与职位分析
display_name_en: MaxHub LinkedIn · Company and Job Analysis
description_zh: 按关键词搜索 LinkedIn 职位，查看岗位要求、公司资料和公开动态。还可阅读职业主页、帖子及评论，了解团队关注的业务方向。
description_en: Search LinkedIn jobs, review role requirements and explore public company profiles and posts. Read professional profiles and comments for context.
description: 按关键词搜索 LinkedIn 职位，查看岗位要求、公司资料和公开动态。还可阅读职业主页、帖子及评论，了解团队关注的业务方向。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 1.0.2
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 💼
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
    platform: linkedin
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
    - linkedin
    - 领英
    - 公司
    - 职位
    - 用户资料
    - 帖子
    - 评论
    - 职业数据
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

# LinkedIn · 公司与职位分析

按关键词搜索 LinkedIn 职位，查看岗位要求、公司资料和公开动态。还可阅读职业主页、帖子及评论，了解团队关注的业务方向。

## 详细功能

- **搜索职位**　按岗位和地点查找招聘信息，整理公司、工作地点和职位名称。
- **对比岗位**　从职位详情提取工作职责、技能和经验要求，把多个岗位排成对照表。
- **研究公司**　查看公司主页和近期动态，了解业务方向、产品和招聘动向。
- **了解从业者**　阅读公开职业资料和发帖内容，梳理相关经验与专业话题。
- **查看讨论**　阅读帖子及评论，整理求职者或业内人士关心的问题。

## 可以这样问

- 找几个产品经理职位，按职责、经验和技能要求做一张对照表。
- 用三句话介绍这家公司，再总结它最近发布的动态。
- 看看这篇招聘帖的评论，求职者最关心哪些问题？

## 怎么开始

> **推荐接入 MaxHub MCP**：一次配置，19 个 Skill 通用且自动同步最新接口与最优优先级，后续免更新 Skill。配置方式见 [MaxHub MCP 接入指南](https://www.aconfig.cn/skills?guide=mcp)。

告诉我职位关键词、公司主页或公开帖子，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
