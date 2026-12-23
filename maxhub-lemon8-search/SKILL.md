---
slug: maxhub-lemon8-search
displayName: Lemon8 · 话题与笔记分析
name: maxhub-lemon8-search
version: 1.0.2
display_name: Lemon8 · 话题与笔记分析
display_name_en: MaxHub Lemon8 · Topic and Post Analysis
description_zh: 从 Lemon8 热搜词和话题页找笔记，查看正文、评论和作者资料。适合比较同类产品的使用体验，整理读者购买前的疑问。
description_en: Discover public Lemon8 posts through trending searches and topics. Compare product experiences and identify questions readers ask before buying.
description: 从 Lemon8 热搜词和话题页找笔记，查看正文、评论和作者资料。适合比较同类产品的使用体验，整理读者购买前的疑问。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 1.0.2
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 🍋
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
    platform: lemon8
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
    - lemon8
    - 笔记
    - 种草
    - 生活方式
    - 评论
    - 用户资料
    - 搜索
    - 推荐
    - 内容分析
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

# Lemon8 · 话题与笔记分析

从 Lemon8 热搜词和话题页找笔记，查看正文、评论和作者资料。适合比较同类产品的使用体验，整理读者购买前的疑问。

## 详细功能

- **找灵感**　浏览发现页、分类推荐和热搜词，收集近期流行的生活方式选题。
- **查笔记**　从分享文字或关键词找到笔记，整理正文、配图和作者信息。
- **看口碑**　阅读笔记评论，对比读者提到的使用感受、优点和顾虑。
- **追踪话题**　查看话题介绍及相关笔记，比较不同作者如何呈现同一个主题。
- **了解博主**　查看公开个人资料和关注关系，找到值得继续研究的创作者。

## 可以这样问

- 搜一下 Lemon8 上的通勤包笔记，总结读者最在意的三个细节。
- 最近有哪些和小户型收纳有关的热门搜索？
- 把这两篇笔记里的使用感受按优点和缺点整理出来。

## 怎么开始

> **推荐接入 MaxHub MCP**：一次配置，19 个 Skill 通用且自动同步最新接口与最优优先级，后续免更新 Skill。配置方式见 [MaxHub MCP 接入指南](https://www.aconfig.cn/skills?guide=mcp)。

告诉我关键词、话题或一篇笔记，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
