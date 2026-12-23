---
slug: maxhub-instagram-search
displayName: Instagram · 图文与短视频分析
name: maxhub-instagram-search
version: 1.0.2
display_name: Instagram · 图文与短视频分析
display_name_en: MaxHub Instagram · Post and Reels Analysis
description_zh: 查看 Instagram 公开账号的图文帖子和 Reels，比较不同形式的互动表现。结合评论，找出受众感兴趣的产品、场景和拍摄风格。
description_en: Compare public Instagram posts and Reels by engagement. Review comments to see which products, settings and visual styles attract interest.
description: 查看 Instagram 公开账号的图文帖子和 Reels，比较不同形式的互动表现。结合评论，找出受众感兴趣的产品、场景和拍摄风格。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 1.0.2
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 📸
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
    platform: instagram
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
    - instagram
    - IG
    - Reels
    - Stories
    - Highlights
    - 帖子
    - 评论
    - 用户资料
    - 粉丝
    - 关注
    - 搜索
    - 标签
    - 社媒分析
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

# Instagram · 图文与短视频分析

查看 Instagram 公开账号的图文帖子和 Reels，比较不同形式的互动表现。结合评论，找出受众感兴趣的产品、场景和拍摄风格。

## 详细功能

- **帖子与短视频**　比较图文、轮播帖和 Reels 的文案、发布时间和互动表现。
- **限时动态**　查看仍然公开可见的 Stories 和精选动态，整理品牌活动或系列内容。
- **评论与回复**　展开评论下的对话，翻译外语留言，归纳顾客反馈和购买疑问。
- **创作者对比**　查看账号资料、近期作品和被标记的帖子，寻找风格相近的账号。
- **话题与音乐**　按话题标签、音乐或关键词找作品，对比相同素材的不同拍法。
- **地点探索**　查看城市、地点和附近公开帖子，为旅行攻略和门店探访挑选素材。

## 可以这样问

- 对比这个账号最近的图文和 Reels，哪种内容更容易引发讨论？
- 这组照片的评论里，大家最常问到哪些单品？
- 看这位博主的短视频，按主题整理成一份选题清单。

## 怎么开始

> **推荐接入 MaxHub MCP**：一次配置，19 个 Skill 通用且自动同步最新接口与最优优先级，后续免更新 Skill。配置方式见 [MaxHub MCP 接入指南](https://www.aconfig.cn/skills?guide=mcp)。

告诉我公开账号、帖子或短视频，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
