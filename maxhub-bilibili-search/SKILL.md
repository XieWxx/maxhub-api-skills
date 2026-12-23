---
slug: maxhub-bilibili-search
displayName: B站 · 视频与弹幕分析
name: maxhub-bilibili-search
version: 1.0.2
display_name: B站 · 视频与弹幕分析
display_name_en: MaxHub Bilibili · Video and Danmaku Analysis
description_zh: 查 B 站（哔哩哔哩）视频详情、字幕和弹幕，对照评论找出观众最关心的片段。还可查看 UP 主投稿、视频合集和直播信息。
description_en: Explore public Bilibili videos, subtitles, danmaku and comments to identify key moments. Browse creator uploads, collections and livestream information.
description: 查 B 站（哔哩哔哩）视频详情、字幕和弹幕，对照评论找出观众最关心的片段。还可查看 UP 主投稿、视频合集和直播信息。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 1.0.2
  openclaw:
    capability: read_only
    emoji: 📺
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
    platform: bilibili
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
      guidance: Use only for authorized data processing; minimize personal data; do not expose secrets in logs or prompts.
  hermes:
    tags:
    - bilibili
    - B站
    - 哔哩哔哩
    - 视频详情
    - UP主
    - 评论
    - 弹幕
    - 字幕
    - 番剧
    - 直播
    - 搜索
    - 热搜
    - 收藏夹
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

# B站 · 视频与弹幕分析

查 B 站（哔哩哔哩）视频详情、字幕和弹幕，对照评论找出观众最关心的片段。还可查看 UP 主投稿、视频合集和直播信息。

## 详细功能

- **搜索与发现**　按关键词找视频和 UP 主，浏览热搜、热门视频、番剧和影视推荐。
- **视频与字幕**　查看视频简介和分集信息，根据已有字幕整理内容提纲和观看顺序。
- **弹幕与评论**　对照弹幕、评论和回复，找出观众集中讨论的片段和没听懂的地方。
- **UP 主分析**　查看主页、投稿、动态和互动统计，比较不同系列的更新频率和受欢迎程度。
- **直播与收藏**　按分区找直播间和主播，查看公开收藏夹里的视频，整理主题片单。

## 可以这样问

- 结合这条视频的弹幕和评论，找出观众最想听 UP 主展开讲的三个问题。
- 把这条视频的字幕整理成一份复习提纲。
- 看看这位 UP 主最近的投稿，按系列列一份观看顺序。

## 怎么开始

> **推荐接入 MaxHub MCP**：一次配置，19 个 Skill 通用且自动同步最新接口与最优优先级，后续免更新 Skill。配置方式见 [MaxHub MCP 接入指南](https://www.aconfig.cn/skills?guide=mcp)。

告诉我视频、UP 主或想研究的主题，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
