---
slug: maxhub-tiktok-search
displayName: TikTok · 趋势与达人分析
name: maxhub-tiktok-search
version: 2.0.0
display_name: TikTok · 趋势与达人分析
display_name_en: MaxHub TikTok · Trend and Creator Analysis
description_zh: 搜索 TikTok 视频，比较创作者作品和评论反馈，找出热门内容的共同点。还可查询商品和广告素材，研究产品如何在短视频中展示。
description_en: Search public TikTok videos, compare creators and review audience
  comments. Explore product listings and ad creatives to study how products are presented.
description: 搜索 TikTok 视频，比较创作者作品和评论反馈，找出热门内容的共同点。还可查询商品和广告素材，研究产品如何在短视频中展示。仅需改写、创作或分析已提供的内容时无需联网。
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
    emoji: 🎶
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
    platform: tiktok
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=tiktok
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
    - tiktok
    - 海外抖音
    - 短视频
    - 视频详情
    - 评论
    - 用户画像
    - 搜索
    - 趋势
    - 创作者
    - 广告
    - 电商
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

# TikTok · 趋势与达人分析

搜索 TikTok 视频，比较创作者作品和评论反馈，找出热门内容的共同点。还可查询商品和广告素材，研究产品如何在短视频中展示。

## 详细功能

- **趋势与灵感**　浏览热门搜索、话题标签和创作者搜索趋势，寻找近期受关注的选题。
- **视频与图文**　查看作品详情，比较不同开场、主题和内容形式的互动数据。
- **评论与回复**　提取高频词和常见问题，了解观众对视频内容或产品的反应。
- **创作者研究**　查看达人资料、代表作品和成长里程碑，对比同类账号。
- **直播追踪**　查开播状态、直播榜、直播间信息和展示商品。
- **广告创意**　搜索热门广告，分析关键画面和互动变化，找出值得参考的展示方式。
- **小店选品**　搜索商品，查看类目、畅销榜、店铺在售商品和买家评价。
- **经营复盘**　经授权查看账号、视频、直播与商品表现，分析哪些视频带来了商品关注。

## 可以这样问

- 找几条 TikTok 上的咖啡机测评，总结常用的开场方式和观众疑问。
- 对比这两位创作者最近的作品，哪类视频得到的评论更多？
- 看看这条产品视频，评论里有哪些使用上的顾虑？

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

告诉我关键词、创作者或一条视频，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

默认只查公开内容。查看后台数据前会先确认授权，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
