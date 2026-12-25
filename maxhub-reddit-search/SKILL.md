---
slug: maxhub-reddit-search
displayName: Reddit · 社区与讨论分析
name: maxhub-reddit-search
version: 2.0.0
display_name: Reddit · 社区与讨论分析
display_name_en: MaxHub Reddit · Community and Discussion Analysis
description_zh: 搜索 Reddit 社区和帖子，展开评论与楼中楼，梳理不同观点和争议。适合从真实讨论中提炼产品反馈、常见问题和使用场景。
description_en: Search public Reddit communities and posts. Follow comment threads
  to compare opinions, identify disagreements and summarize product feedback.
description: 搜索 Reddit 社区和帖子，展开评论与楼中楼，梳理不同观点和争议。适合从真实讨论中提炼产品反馈、常见问题和使用场景。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 🤖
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
    platform: reddit
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=reddit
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
    - reddit
    - subreddit
    - 帖子
    - 评论树
    - 用户资料
    - 搜索
    - 热门
    - 社区舆情
    - UGC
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

# Reddit · 社区与讨论分析

搜索 Reddit 社区和帖子，查看评论和回复，梳理不同观点和争议。适合从讨论中提炼产品反馈、常见问题和使用场景。

## 详细功能

- **发现讨论**　浏览热门、新闻、游戏等推荐内容，结合热搜和搜索建议找话题。
- **研究社区**　查看社区介绍、精选内容和近期帖子，比较不同社区关心的问题。
- **对比帖子**　同时整理多篇帖子的背景、主要观点和互动情况，列出共同点与分歧。
- **追读评论**　沿着评论和回复还原讨论过程，区分原帖观点、补充经验和反驳。
- **了解发帖者**　查看公开个人资料、发帖和评论记录，补充观点背景。

## 可以这样问

- 搜 Reddit 上关于降噪耳机的讨论，分别列出通勤和办公用户的主要抱怨。
- 这条讨论下面，大家对楼主的建议有什么不同意见？
- 在这个社区里，找几条新手经常提到的问题。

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

告诉我产品名、社区名或讨论帖，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
