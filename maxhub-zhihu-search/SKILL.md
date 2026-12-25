---
slug: maxhub-zhihu-search
displayName: 知乎 · 问答与观点分析
name: maxhub-zhihu-search
version: 2.0.0
display_name: 知乎 · 问答与观点分析
display_name_en: MaxHub Zhihu · Q&A and Opinion Analysis
description_zh: 查看知乎问题和回答，搜索专栏文章，梳理不同作者的论点和依据。结合评论与热榜，找出争议点和读者追问。
description_en: Explore public Zhihu questions and answers, and search for articles.
  Compare arguments and supporting evidence, then review comments and trending topics
  for open questions.
description: 查看知乎问题和回答，搜索专栏文章，梳理不同作者的论点和依据。结合评论与热榜，找出争议点和读者追问。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 💡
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
    platform: zhihu
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=zhihu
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
    - zhihu
    - 知乎
    - 问题
    - 回答
    - 文章
    - 专栏
    - 评论
    - 热榜
    - 搜索
    - 用户画像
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

# 知乎 · 问答与观点分析

查看知乎问题和回答，搜索专栏文章，梳理不同作者的论点和依据。结合评论与热榜，找出争议点和读者追问。

## 详细功能

- **问题与回答**　查看问题背景和不同回答，对比各自的结论、证据和争议点。
- **专栏与文章**　搜索专栏和文章，整理系列内容与延伸阅读清单。
- **评论与想法**　阅读想法、评论和后续回复，找到补充案例和反对意见。
- **热榜与搜索**　浏览热门话题和推荐内容，查找用户、视频、电子书及学术资料。
- **智能检索**　围绕一个具体问题收集搜索结果，整理可进一步核实的观点。
- **作者研究**　查看公开回答、文章、想法和收藏夹，了解作者长期关注的领域。

## 可以这样问

- 对比这个知乎问题下的几个回答，分别列出结论、依据和分歧。
- 找几篇讨论四天工作制的文章，比较作者给出的理由。
- 看看这条回答下的评论，哪些问题还没有得到解答？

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

告诉我问题、专栏文章或想了解的话题，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
