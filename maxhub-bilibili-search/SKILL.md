---
slug: maxhub-bilibili-search
displayName: B站 · 视频与弹幕分析
name: maxhub-bilibili-search
version: 2.0.0
display_name: B站 · 视频与弹幕分析
display_name_en: MaxHub Bilibili · Video and Danmaku Analysis
description_zh: 查 B 站（哔哩哔哩）视频详情、字幕和弹幕，对照评论找出观众最关心的片段。还可查看 UP 主投稿、视频合集和直播信息。
description_en: Explore public Bilibili videos, subtitles, danmaku and comments to
  identify key moments. Browse creator uploads, collections and livestream information.
description: 查 B 站（哔哩哔哩）视频详情、字幕和弹幕，对照评论找出观众最关心的片段。还可查看 UP 主投稿、视频合集和直播信息。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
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
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=bilibili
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

告诉我视频、UP 主或想研究的主题，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
