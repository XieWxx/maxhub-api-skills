---
slug: maxhub-social-data
displayName: MaxHub · 全平台社媒与内容数据（16 平台总入口）
name: maxhub-social-data
version: 2.0.0
display_name: MaxHub · 全平台社媒与内容数据（16 平台总入口）
display_name_en: MaxHub · All-in-One Social Data (16 Platforms V2)
description_zh: 一站式查询并分析 16 个主流社媒与内容平台的公开数据（小红书、抖音、TikTok、B站、快手、微博、知乎、YouTube、Instagram、Twitter/X、Reddit、Threads、LinkedIn、微信、今日头条、Telegram），自动动态发现最新
  V2 接口并支持多步链式分析。
description_en: All-in-one public social and content data across 16 major platforms
  with live V2 catalog discovery, short-link expansion, video transcripts, comments
  analysis, and multi-step workflows.
description: 一站式查询并分析 16 个主流社媒与内容平台的公开数据（小红书、抖音、TikTok、B站、快手、微博、知乎、YouTube、Instagram、Twitter/X、Reddit、Threads、LinkedIn、微信、今日头条、Telegram），自动动态发现最新
  V2 接口并支持多步链式分析。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🌐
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
    platform: all
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - maxhub
    - social-data
    - 社媒数据
    - 小红书
    - 抖音
    - tiktok
    - bilibili
    - youtube
    - instagram
    - twitter
    - reddit
    - 微信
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

# MaxHub · 全平台社媒与内容数据（16 平台总入口）

一站式查询并分析 16 个主流社媒与内容平台的公开数据（小红书、抖音、TikTok、B站、快手、微博、知乎、YouTube、Instagram、Twitter/X、Reddit、Threads、LinkedIn、微信、今日头条、Telegram），自动动态发现最新 V2 接口并支持多步链式分析。

## 详细功能

- **16 平台统一接入**　一次安装即可覆盖小红书、抖音、TikTok/Shop、B站、快手、微博、知乎、YouTube、Instagram、Twitter/X、Reddit、Threads、LinkedIn、微信公众号/视频号、今日头条、Telegram。
- **动态发现免更新**　通过 MCP 或公开 Catalog 实时获取最新 V2 接口与参数，服务端持续扩容无需重装 Skill。
- **全链路深度分析**　支持短链直传、视频口播文稿、评论痛点拆解、星图/电商选品与跨平台对比。

## 可以这样问

- 对比小红书、抖音和 B站上关于「AI 编程」的热门内容与评论关注点，做成对比表。
- 把这条抖音分享链接的视频口播文稿扒出来，再看看作者最近 10 条作品的爆款规律。
- 调研 Reddit 和 TikTok 上欧美用户对降噪耳机的核心痛点与热门广告素材。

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

告诉我关键词、链接或账号，再说说你想了解什么。优先通过已连接的 MaxHub MCP 自动发现最新 V2 接口并执行查询。

默认只查公开内容，不会替你发帖、点赞或私信。查询前，助手须先阅读[使用说明](GUIDE.md)中的执行步骤。
