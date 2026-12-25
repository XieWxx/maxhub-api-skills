---
slug: maxhub-wechat-channels-search
displayName: 微信视频号 · 作品与直播分析
name: maxhub-wechat-channels-search
version: 2.0.0
display_name: 微信视频号 · 作品与直播分析
display_name_en: MaxHub WeChat Channels · Video and Livestream Analysis
description_zh: 搜索微信视频号作品，查看视频互动、评论和作者主页。还可通过视频号短号查账号，浏览作品合集和直播回放。
description_en: Search public WeChat Channels videos, inspect engagement and comments,
  and look up creators by channel ID. Browse video collections and livestream replays.
description: 搜索微信视频号作品，查看视频互动、评论和作者主页。还可通过视频号短号查账号，浏览作品合集和直播回放。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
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
    platform: wechat
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=wechat
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
    privacy:
      thirdParty: https://www.aconfig.cn
      transmits:
      - MAXHUB_API_KEY
      - user_supplied_ids
      - keywords
      - urls
      guidance: Use only for authorized data processing; minimize personal data; do
        not expose secrets in logs or prompts.
  hermes:
    tags:
    - wechat
    - 微信视频号
    - 视频号视频
    - 视频号直播
    - 合集
    - 评论
    - 搜索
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

# 微信视频号 · 作品与直播分析

搜索微信视频号作品，查看视频互动、评论和作者主页。还可通过视频号短号查账号，浏览作品合集和直播回放。

## 详细功能

- **找视频**　按关键词、时长或发布时间筛选视频，也可只搜索某个视频号的作品。
- **作品与评论**　查看作品详情、播放与互动情况，展开评论和回复，整理观众提问。
- **账号分析**　用视频号短号定位账号，查看主页、粉丝数、作品数量和近期投稿。
- **合集整理**　查看全部可见合集及各自的作品数，选定一个合集后整理视频清单。
- **直播与回放**　浏览历史回放，查看可用的直播状态、主播资料和观看数据。
- **分享视频**　获取指定作品的分享链接，方便你保存或转给其他人。

## 可以这样问

- 用这个视频号短号找到账号，列出它的合集和最近的直播回放。
- 找出这个合集里的视频，按主题整理一份片单。
- 看这条视频的评论，整理观众想在下一场直播里问的问题。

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

告诉我视频号短号、作品或搜索关键词，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
