---
slug: maxhub-wechat-mp-search
displayName: 微信公众号 · 文章与阅读量分析
name: maxhub-wechat-mp-search
version: 2.0.0
display_name: 微信公众号 · 文章与阅读量分析
display_name_en: MaxHub WeChat Official Accounts · Article Analysis
description_zh: 输入微信公众号文章链接，查看正文、阅读量、点赞、在看和精选评论。还可搜索公众号、浏览历史文章，比较不同选题的读者反馈。
description_en: Use a public WeChat article link to review the text, reads, likes,
  recommendations and featured comments. Search Official Accounts and compare past
  articles.
description: 输入微信公众号文章链接，查看正文、阅读量、点赞、在看和精选评论。还可搜索公众号、浏览历史文章，比较不同选题的读者反馈。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    - cookie_input
    emoji: 📰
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
    platform: wechat
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=wechat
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
    - wechat
    - 微信公众号
    - 公众号文章
    - 评论
    - 账号信息
    - 阅读互动
    - 搜索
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

# 微信公众号 · 文章与阅读量分析

输入微信公众号文章链接，查看正文、阅读量、点赞、在看和精选评论。还可搜索公众号、浏览历史文章，比较不同选题的读者反馈。

## 详细功能

- **搜文章和账号**　按主题找文章，按名称找公众号，或直接查看某个账号的历史文章。
- **读文章**　提炼标题、作者、正文要点和发布时间，整理关联文章及文内广告信息。
- **比较传播效果**　对比阅读、点赞、在看、分享、收藏和评论数量，找出读者更感兴趣的选题。
- **分析留言**　查看精选评论和逐条回复，区分读者问题、作者回应和后续追问。
- **了解公众号**　查看账号介绍、原创文章数量、关联视频号及公开服务菜单。

## 可以这样问

- 查这篇公众号文章的阅读量和在看数，再从精选评论里整理读者最想了解的问题。
- 找这个公众号最近几篇讲家庭教育的文章，列出标题和要点。
- 对比这两篇文章的阅读量、点赞数和读者反馈。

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

告诉我公众号名称、文章或搜索关键词，再说说你想了解什么。你可以指定结果形式，比如“只列三个要点”或“做成对比表”。

想了解剩余额度时，可以直接问“我的 MaxHub 账户还剩多少余额？”

只查询公开内容，不会替你发帖、点赞或私信。

查询前，助手须先阅读[使用说明](GUIDE.md)开头的执行步骤，核对权限和查询范围。需要你确认时，助手会先说明原因。
