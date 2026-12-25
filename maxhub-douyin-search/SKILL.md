---
slug: maxhub-douyin-search
displayName: 抖音 · 热榜与视频分析
name: maxhub-douyin-search
version: 2.0.0
display_name: 抖音 · 热榜与视频分析
display_name_en: MaxHub Douyin · Trend and Video Analysis
description_zh: 查抖音热榜，搜索同类短视频，对比播放、点赞和评论表现。还可查看达人主页、近期作品和直播信息，寻找下一条视频的选题。
description_en: Search public Douyin videos and trending topics. Compare views, likes
  and comments, then explore creator profiles, recent posts and livestream information.
description: 查抖音热榜，搜索同类短视频，对比播放、点赞和评论表现。还可查看达人主页、近期作品和直播信息，寻找下一条视频的选题。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only_with_write
    requires_confirmation:
    - write
    - non_idempotent
    - cookie_input
    emoji: 🎵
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
    platform: douyin
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=douyin
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
    privacy:
      thirdParty: https://www.aconfig.cn
      transmits:
      - MAXHUB_API_KEY
      - user_supplied_ids
      - keywords
      - urls
      - optional_cookies_or_tokens
      guidance: Use only for authorized data processing; minimize personal data; do
        not expose secrets in logs or prompts.
  hermes:
    tags:
    - douyin
    - 抖音
    - 短视频
    - 视频详情
    - 评论
    - 弹幕
    - 用户画像
    - 搜索
    - 热榜
    - 直播
    - 创作者
    - 内容指数
    - 星图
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

# 抖音 · 热榜与视频分析

查抖音热榜，搜索同类短视频，对比播放、点赞和评论表现。还可查看达人主页、近期作品和直播信息，寻找下一条视频的选题。

## 详细功能

- **找热门选题**　查看综合榜、城市榜、上升榜和挑战榜，发现播放量高或小账号表现突出的作品。
- **研究短视频**　用分享内容查作品详情，比较播放、点赞、评论和分享表现。
- **分析评论与弹幕**　整理观众常用的词、反复提出的问题和引发讨论的片段。
- **了解达人**　查看主页、近期作品和互动表现，比较同一领域创作者的选题和更新节奏。
- **跟踪直播**　查询主播开播状态、直播间信息和相关榜单，了解同类主播在播什么。
- **比较关键词**　用抖音指数对比多个词的热度变化，寻找相关搜索词和近期热门话题。
- **复盘自己的作品**　获得授权后，查看播放来源、搜索词、观看趋势和观众构成，分析哪些内容留住了观众。
- **评估达人合作**　通过星图查看获授权的达人数据，对比粉丝特征、内容表现和合作潜力。
- **查看推广效果**　获得授权后，查看 DOU+ 推广概况、费用估算和效果变化，不会自动下单。

## 可以这样问

- 看看抖音上关于露营的热门视频，大家在评论里最常问什么？
- 对比这两条视频的播放量和点赞量，用表格列出来。
- 看看这个账号最近发了什么，哪些内容最能引起讨论？

## 接入 MaxHub MCP（直接配置，免跳转）

在 Claude Desktop、Cursor、Codex、OpenClaw、Windsurf 等客户端的 MCP 配置文件中加入：

```json
{
  "mcpServers": {
    "maxhub": {
      "url": "https://www.aconfig.cn/mcp",
      "headers": {
        "x-api-key": "mh_sk_你的密钥"
      }
    }
  }
}
```

- **获取密钥**：前往 `https://www.aconfig.cn` 注册并创建 API Key（格式 `mh_sk_xxx`，新用户赠体验积分）。
- **免 Key 体验发现**：不填 `headers` 也可先调用 `maxhub_list_endpoints` 免费浏览实时接口列表。
- **HTTP 直连备选**（客户端不支持 MCP 时）：通过环境变量 `MAXHUB_API_KEY` 发送 `Authorization: $MAXHUB_API_KEY` 到 `POST https://www.aconfig.cn/api/maxhub/v2/...`；严禁在聊天中直接粘贴密钥。

## 怎么开始

告诉我关键词、抖音号或视频，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

默认只查公开内容。查看后台数据前会先确认授权，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
