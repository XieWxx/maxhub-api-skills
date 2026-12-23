---
slug: maxhub-kuaishou-search
displayName: 快手 · 作品与主播分析
name: maxhub-kuaishou-search
version: 1.0.2
display_name: 快手 · 作品与主播分析
display_name_en: MaxHub Kuaishou · Video and Host Analysis
description_zh: 查快手热榜和创作者热门作品，了解哪些短视频正在引发讨论。还可查看作品评论、主播资料和直播信息。
description_en: Explore public Kuaishou rankings, popular creator videos and audience comments. Look up creator profiles and livestream information.
description: 查快手热榜和创作者热门作品，了解哪些短视频正在引发讨论。还可查看作品评论、主播资料和直播信息。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 1.0.2
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 🎬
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
    platform: kuaishou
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
    - kuaishou
    - 快手
    - 短视频
    - 作品详情
    - 作者
    - 评论
    - 搜索
    - 热榜
    - 直播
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

# 快手 · 作品与主播分析

查快手热榜和创作者热门作品，了解哪些短视频正在引发讨论。还可查看作品评论、主播资料和直播信息。

## 详细功能

- **找作品**　用分享内容定位视频，也可以搜索视频、图片、音乐、用户和话题。
- **看榜单**　浏览热搜、热门人物、音乐、品牌和带货榜，比较不同领域的热门内容。
- **分析作者**　查看主页、最新投稿、热门作品和公开收藏，找出账号经常分享的主题。
- **读评论**　展开评论和后续回复，整理观众对价格、体验或教程步骤的疑问。
- **追直播**　查主播是否开播，浏览直播榜和可用回放，整理近期直播主题。

## 可以这样问

- 看看这位快手主播的热门作品，总结观众反复提到的卖点。
- 快手热榜上有哪些和家常菜有关的话题？
- 看看这位主播最近在播什么，再找几条相关作品。

## 怎么开始

> **推荐接入 MaxHub MCP**：一次配置，19 个 Skill 通用且自动同步最新接口与最优优先级，后续免更新 Skill。配置方式见 [MaxHub MCP 接入指南](https://www.aconfig.cn/skills?guide=mcp)。

告诉我主播、作品或想看的热榜类别，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
