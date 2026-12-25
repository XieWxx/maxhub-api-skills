---
slug: maxhub-yahoo-finance-search
displayName: Yahoo Finance · 美股财报与期权行情
name: maxhub-yahoo-finance-search
version: 2.0.0
display_name: Yahoo Finance · 美股财报与期权行情
display_name_en: MaxHub Yahoo Finance · Stocks, Earnings, Financials and Options
description_zh: 查询 Yahoo Finance 美股/港股等全球标的检索、热门榜、历史 K 线行情、核心财务指标、财报与 EPS、分析师评级、机构持仓、期权链及财经新闻，辅助投资研究与基本面分析。
description_en: Query Yahoo Finance symbols, trending tickers, historical prices, financials, earnings/EPS, analyst ratings, institutional holdings, options chains, and financial news.
description: 查询 Yahoo Finance 美股/港股等全球标的检索、热门榜、历史 K 线行情、核心财务指标、财报与 EPS、分析师评级、机构持仓、期权链及财经新闻，辅助投资研究与基本面分析。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 📈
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
    platform: yahoo_finance
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=yahoo_finance
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - yahoo_finance
    - 美股
    - 财报
    - 期权链
    - 分析师评级
    - 金融行情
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

# Yahoo Finance · 美股财报与期权行情

查询 Yahoo Finance 美股/港股等全球标的检索、热门榜、历史 K 线行情、核心财务指标、财报与 EPS、分析师评级、机构持仓、期权链及财经新闻，辅助投资研究与基本面分析。

## 详细功能

- **看行情与市场热点**　检索股票代码、获取热门标的榜、历史价格走势与最新财经新闻。
- **析财报与财务基本面**　拉取营收利润财务指标、历次财报 EPS 超预期情况与关键估值统计。
- **查机构、评级与期权**　查看华尔街分析师评级、头部机构持仓明细及期权链数据。

## 可以这样问

- 查一下 NVDA 最新的财务指标、近 4 个季度财报 EPS 表现和华尔街分析师评级。
- 拉一下 AAPL 最近 30 天的历史行情走势、最新财经新闻和前十大机构持仓。
- 帮我看看 TSLA 当前最近的期权链数据以及今天 Yahoo Finance 热门榜。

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
