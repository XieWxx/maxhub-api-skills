---
slug: maxhub-facebook-search
displayName: Facebook · 广告库、主页与市集分析
name: maxhub-facebook-search
version: 2.0.0
display_name: Facebook · 广告库、主页与市集分析
display_name_en: MaxHub Facebook · Ad Library, Pages, Groups and Marketplace Analysis
description_zh: 查询 Meta/Facebook 广告库投放素材与广告主、公开主页帖子、视频帖口播文稿、评论、公开群组讨论、活动及 Facebook Marketplace 市集商品，辅助出海广告投放复盘与海外社媒调研。
description_en: Analyze Facebook Ad Library creatives, public pages, posts, video transcripts, comments, public groups, events, and Marketplace listings.
description: 查询 Meta/Facebook 广告库投放素材与广告主、公开主页帖子、视频帖口播文稿、评论、公开群组讨论、活动及 Facebook Marketplace 市集商品，辅助出海广告投放复盘与海外社媒调研。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 📘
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
    platform: facebook
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=facebook
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - facebook
    - Meta广告库
    - 出海投放
    - Facebook市集
    - 海外社媒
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

# Facebook · 广告库、主页与市集分析

查询 Meta/Facebook 广告库投放素材与广告主、公开主页帖子、视频帖口播文稿、评论、公开群组讨论、活动及 Facebook Marketplace 市集商品，辅助出海广告投放复盘与海外社媒调研。

## 详细功能

- **拆 Meta 广告库素材**　搜索广告主并拉取在投广告素材与广告详情，洞察出海竞品创意与钩子。
- **看主页、群组与文稿**　读取公开主页与群组帖子、评论互动，并支持提取视频帖口播文稿。
- **查市集与本地活动**　检索 Facebook Marketplace 本地商品、详情与公开线下活动。

## 可以这样问

- 在 Facebook 广告库搜一下这个出海品牌，看看它近期在投哪些爆款广告素材。
- 查一下这个 Facebook 公开主页近期的热门帖子、评论反馈和粉丝规模。
- 帮我提取这条 Facebook 视频帖的口播文稿，并总结它的开头钩子。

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

告诉我关键词、链接或标识，再说说你想了解什么。优先通过已连接的 MaxHub MCP 自动发现最新 V2 接口并执行查询。

默认只查公开内容，不会替你发帖、点赞、评论或下单。查询前，助手须先阅读[使用说明](GUIDE.md)中的执行步骤。
