---
slug: maxhub-google-ads-search
displayName: Google 广告透明度 · 竞品投放素材检索
name: maxhub-google-ads-search
version: 2.0.0
display_name: Google 广告透明度 · 竞品投放素材检索
display_name_en: MaxHub Google Ads Transparency · Competitor Ad Creative Lookup
description_zh: 检索 Google 广告透明度中心（Ads Transparency Center）公开披露的竞品投放广告素材，涵盖搜索广告、展示广告与 YouTube 广告，辅助出海增长与投放创意拆解。
description_en: Look up competitor ad creatives disclosed in the Google Ads Transparency Center across Search, Display, and YouTube placements.
description: 检索 Google 广告透明度中心（Ads Transparency Center）公开披露的竞品投放广告素材，涵盖搜索广告、展示广告与 YouTube 广告，辅助出海增长与投放创意拆解。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 📣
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
    platform: google_ads_transparency
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=google_ads_transparency
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - google_ads_transparency
    - Google广告
    - 广告透明度
    - 竞品投放
    - 出海增长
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

# Google 广告透明度 · 竞品投放素材检索

检索 Google 广告透明度中心（Ads Transparency Center）公开披露的竞品投放广告素材，涵盖搜索广告、展示广告与 YouTube 广告，辅助出海增长与投放创意拆解。

## 详细功能

- **看竞品 Google 全版位素材**　按域名或广告主名称检索其在 Google 搜索、展示网与 YouTube 的公开广告。
- **拆解投放文案与卖点**　分析竞争对手的核心卖点、促销钩子与多地区投放策略。

## 可以这样问

- 在 Google 广告透明度中心查一下 notion.so 最近在美国投放了哪些广告素材。
- 看看这几个出海竞品域名在 Google 上主打什么促销文案和落地页角度。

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
