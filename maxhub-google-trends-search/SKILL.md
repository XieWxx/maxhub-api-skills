---
slug: maxhub-google-trends-search
displayName: Google 趋势 · 全球搜索热度走势
name: maxhub-google-trends-search
version: 2.0.0
display_name: Google 趋势 · 全球搜索热度走势
display_name_en: MaxHub Google Trends · Global Search Interest Over Time
description_zh: 查询 Google Trends 关键词按时间维度的全球或分国家搜索热度走势，辅助跨境选品季节性判断、品牌声量对比与出海趋势验证。
description_en: Track Google Trends search interest over time across regions and timeframes to validate product seasonality and brand momentum.
description: 查询 Google Trends 关键词按时间维度的全球或分国家搜索热度走势，辅助跨境选品季节性判断、品牌声量对比与出海趋势验证。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 📊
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
    platform: google_trends
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=google_trends
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - google_trends
    - Google趋势
    - 搜索热度
    - 季节性趋势
    - 出海调研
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

# Google 趋势 · 全球搜索热度走势

查询 Google Trends 关键词按时间维度的全球或分国家搜索热度走势，辅助跨境选品季节性判断、品牌声量对比与出海趋势验证。

## 详细功能

- **看搜索热度曲线**　查询关键词在指定国家与时间周期内的相对热度变化，判断上升还是衰退。
- **判选品季节性规律**　识别旺季起量节点与波峰波谷，辅助跨境备货与投放排期。

## 可以这样问

- 查一下 “AI Agent” 过去 12 个月在美国的 Google Trends 搜索热度走势。
- 对比一下 “portable air conditioner” 在美国全年的搜索趋势，判断什么时候开始起量。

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
