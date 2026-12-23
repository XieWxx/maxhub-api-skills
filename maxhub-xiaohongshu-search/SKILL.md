---
slug: maxhub-xiaohongshu-search
displayName: 小红书 · 笔记与种草分析
name: maxhub-xiaohongshu-search
version: 1.0.2
display_name: 小红书 · 笔记与种草分析
display_name_en: MaxHub Xiaohongshu · Post and Product Analysis
description_zh: 按关键词搜索小红书图文和视频笔记，分析评论里读者在意的卖点和顾虑。还可查看博主主页、历史笔记和商品详情，为选题或达人合作提供依据。
description_en: Search public Xiaohongshu (RED) posts and videos. Review comments for buying motives and concerns, then compare creator profiles, past posts and product details.
description: 按关键词搜索小红书图文和视频笔记，分析评论里读者在意的卖点和顾虑。还可查看博主主页、历史笔记和商品详情，为选题或达人合作提供依据。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 1.0.2
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 📕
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
    platform: xiaohongshu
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
    - xiaohongshu
    - 小红书
    - RED
    - 笔记
    - 评论
    - 用户资料
    - 搜索
    - 话题
    - 商品
    - 种草
    - KOL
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

# 小红书 · 笔记与种草分析

按关键词搜索小红书图文和视频笔记，分析评论里读者在意的卖点和顾虑。还可查看博主主页、历史笔记和商品详情，为选题或达人合作提供依据。

## 详细功能

- **搜笔记和灵感**　按关键词找图文、视频、图片、博主和商品，结合搜索建议扩展选题。
- **拆解笔记**　查看标题、正文、图片、标签和发布时间，对比点赞、收藏与评论表现。
- **读评论**　展开评论下的回复，分清读者在问什么、博主怎么答、还有哪些顾虑。
- **了解博主**　查看主页、粉丝数、已发布笔记和公开收藏，比较内容风格与更新频率。
- **找热门选题**　浏览首页分类、话题笔记和创作灵感，比较热门选题与最新选题。
- **研究商品**　对比价格、规格、卖点和相似商品，从买家评价里归纳好评原因和常见问题。
- **筛选合作博主**　获得蒲公英授权后，按粉丝规模筛选博主，比较粉丝构成、增长趋势和互动成本。
- **复盘合作笔记**　经授权查看单篇合作内容的点击、互动和收藏表现，判断哪些选题值得继续做。

## 可以这样问

- 搜小红书上的油皮防晒笔记，总结评论里最常问的问题，给我三个测评选题。
- 看看这篇防晒笔记下面的评论，大家更在意价格、肤感还是防晒效果？
- 对比这两位博主最近的笔记，谁更常分享平价护肤品？

## 怎么开始

> **推荐接入 MaxHub MCP**：一次配置，19 个 Skill 通用且自动同步最新接口与最优优先级，后续免更新 Skill。配置方式见 [MaxHub MCP 接入指南](https://www.aconfig.cn/skills?guide=mcp)。

告诉我关键词、笔记或博主主页，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

默认只查公开内容。查看后台数据前会先确认授权，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
