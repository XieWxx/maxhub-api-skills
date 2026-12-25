---
slug: maxhub-twitter-search
displayName: X（推特） · 趋势与推文分析
name: maxhub-twitter-search
version: 2.0.0
display_name: X（推特） · 趋势与推文分析
display_name_en: MaxHub X (Twitter) · Trend and Post Analysis
description_zh: 查 X（Twitter）热门趋势，按关键词搜索推文，查看回复、转发用户和账号动态。适合追踪事件进展，比较不同立场的讨论。
description_en: Explore trends and search public posts on X (Twitter). Review replies,
  reposts and account timelines to compare reactions to an event.
description: 查 X（Twitter）热门趋势，按关键词搜索推文，查看回复、转发用户和账号动态。适合追踪事件进展，比较不同立场的讨论。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 🐦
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
    platform: twitter
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=twitter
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
    - twitter
    - X
    - 推文
    - 回复
    - 用户资料
    - 粉丝
    - 关注
    - 搜索
    - 趋势
    - 舆情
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

# X（推特） · 趋势与推文分析

查 X（Twitter）热门趋势，按关键词搜索推文，查看回复、转发用户和账号动态。适合追踪事件进展，比较不同立场的讨论。

## 详细功能

- **趋势追踪**　查看热门趋势，按关键词搜索相关推文，整理事件时间线。
- **推文详情**　阅读原帖，查看发布时间和互动情况，核对转述是否符合原意。
- **回复与转发**　分别查看热门讨论、最新回复和公开转发用户，比较不同反应。
- **账号动态**　查看账号资料，将发布的推文、回复和图片视频分开整理。
- **关注关系**　查看公开关注和粉丝列表，寻找与该话题相关的其他账号。

## 可以这样问

- 查一下这条推文的最新评论，归纳支持和反对的主要理由。
- 找几条关于这次产品发布的推文，按发布时间排好。
- 把这个账号最近发布的消息和回复分开整理。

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

告诉我话题、账号或推文，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
