---
slug: maxhub-kuaishou-search
displayName: 快手 · 作品与主播分析
name: maxhub-kuaishou-search
version: 2.0.0
display_name: 快手 · 作品与主播分析
display_name_en: MaxHub Kuaishou · Video and Host Analysis
description_zh: 查快手热榜和创作者热门作品，了解哪些短视频正在引发讨论。还可查看作品评论、主播资料和直播信息。
description_en: Explore public Kuaishou rankings, popular creator videos and audience
  comments. Look up creator profiles and livestream information.
description: 查快手热榜和创作者热门作品，了解哪些短视频正在引发讨论。还可查看作品评论、主播资料和直播信息。仅需改写、创作或分析已提供的内容时无需联网。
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
    platform: kuaishou
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=kuaishou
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
    - kuaishou
    - 快手
    - 短视频
    - 作品详情
    - 作者
    - 评论
    - 搜索
    - 热榜
    - 直播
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

# 快手 · 作品与主播分析

查快手热榜和创作者热门作品，了解哪些短视频正在引发讨论。还可查看作品评论、主播资料和直播信息。

## 详细功能

- **找作品**　用分享内容定位视频，也可以搜索视频、图片、音乐、用户和话题。
- **看榜单**　浏览热搜、热门人物、音乐、品牌和带货榜，比较不同领域的热门内容。
- **分析作者**　查看主页、最新投稿、热门作品和公开收藏，找出账号经常分享的主题。
- **读评论**　展开评论和后续回复，整理观众对价格、体验或教程步骤的疑问。
- **追直播**　查主播是否开播，浏览直播榜和可用回放，整理近期直播主题。

## 可以这样问

- 看看这位快手主播的热门作品，总结观众反复提到的卖点。
- 快手热榜上有哪些和家常菜有关的话题？
- 看看这位主播最近在播什么，再找几条相关作品。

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

告诉我主播、作品或想看的热榜类别，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
