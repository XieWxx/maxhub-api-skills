---
slug: maxhub-instagram-search
displayName: Instagram · 图文与短视频分析
name: maxhub-instagram-search
version: 2.0.0
display_name: Instagram · 图文与短视频分析
display_name_en: MaxHub Instagram · Post and Reels Analysis
description_zh: 查看 Instagram 公开账号的图文帖子和 Reels，比较不同形式的互动表现。结合评论，找出受众感兴趣的产品、场景和拍摄风格。
description_en: Compare public Instagram posts and Reels by engagement. Review comments
  to see which products, settings and visual styles attract interest.
description: 查看 Instagram 公开账号的图文帖子和 Reels，比较不同形式的互动表现。结合评论，找出受众感兴趣的产品、场景和拍摄风格。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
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
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=instagram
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

告诉我公开账号、帖子或短视频，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
