---
slug: maxhub-crypto-market-search
displayName: 加密行情 · 代币价格与解锁日历
name: maxhub-crypto-market-search
version: 2.0.0
display_name: 加密行情 · 代币价格与解锁日历
display_name_en: MaxHub Crypto Market · Token Prices, Rankings and Tokenomics
description_zh: 查询加密货币实时价格、市值/涨幅排行、历史价格走势图、代币解锁时间表（Tokenomics）与 TGE 状态，辅助加密资产投研与抛压风险评估。
description_en: Query real-time crypto token prices, rankings, historical price charts, token unlock schedules (tokenomics), and TGE status.
description: 查询加密货币实时价格、市值/涨幅排行、历史价格走势图、代币解锁时间表（Tokenomics）与 TGE 状态，辅助加密资产投研与抛压风险评估。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🪙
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
    platform: crypto_market
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=crypto_market
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - crypto_market
    - 加密货币
    - 代币价格
    - 代币解锁
    - Tokenomics
    - TGE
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

# 加密行情 · 代币价格与解锁日历

查询加密货币实时价格、市值/涨幅排行、历史价格走势图、代币解锁时间表（Tokenomics）与 TGE 状态，辅助加密资产投研与抛压风险评估。

## 详细功能

- **看价格、走势与排行**　实时查询代币价格、历史 K 线走势以及主流市值/热度排行榜。
- **盯解锁与 TGE 状态**　查询代币经济学分配、未来解锁时间表与新项目 TGE 状态，预判潜在抛压。

## 可以这样问

- 查一下 BTC、ETH、SOL 当前的价格和近 7 天走势，以及今日加密市值排行前 10。
- 帮我查一下 ARB 和 SUI 接下来的代币解锁时间表（Tokenomics），看看近期有没有大额解锁。
- 查询这个热门新项目的 TGE 状态和代币经济模型。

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
