---
slug: maxhub-youtube-search
displayName: YouTube · 字幕与频道分析
name: maxhub-youtube-search
version: 2.0.0
display_name: YouTube · 字幕与频道分析
display_name_en: MaxHub YouTube · Transcript and Channel Analysis
description_zh: 搜索 YouTube 视频，提取可用字幕并整理内容要点。结合观众评论、频道作品和相关视频，发现值得继续讲解的话题。
description_en: Search public YouTube videos and summarize available captions. Review
  comments, channel uploads and related videos to identify follow-up topics.
description: 搜索 YouTube 视频，提取可用字幕并整理内容要点。结合观众评论、频道作品和相关视频，发现值得继续讲解的话题。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: ▶️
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
    platform: youtube
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=youtube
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
    - youtube
    - YouTube
    - 视频详情
    - 评论
    - 字幕
    - 频道
    - Shorts
    - 搜索
    - 趋势
    - 相关视频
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

# YouTube · 字幕与频道分析

搜索 YouTube 视频，提取可用字幕并整理内容要点。结合观众评论、频道作品和相关视频，发现值得继续讲解的话题。

## 详细功能

- **搜索与推荐**　按关键词找视频、频道和 Shorts，用相关视频和搜索建议扩展选题。
- **视频与字幕**　查看视频简介和可用字幕，整理章节提纲、知识点或双语学习笔记。
- **频道分析**　查看频道介绍、长视频与短视频列表，比较更新节奏和系列选题。
- **评论与回复**　追踪视频下的讨论，汇总高频提问、不同意见和作者回应。
- **社区动态**　查看频道发布的社区帖子、评论和回复，了解观众希望看到的后续内容。

## 可以这样问

- 用这条 YouTube 视频的字幕整理要点，再列出评论里还没得到解答的问题。
- 帮我把这段英文字幕整理成中文学习笔记。
- 看看这个频道最近做了哪些系列，推荐从哪一期开始看。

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

告诉我视频、频道或搜索关键词，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
