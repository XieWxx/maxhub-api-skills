---
slug: maxhub-dewu-search
displayName: 得物 · 潮牌球鞋行情价格查询
name: maxhub-dewu-search
version: 2.0.0
display_name: 得物 · 潮牌球鞋行情价格查询
display_name_en: MaxHub Dewu · Sneaker and Streetwear Price Lookup
description_zh: 查询得物（Poizon）球鞋、潮牌、美妆与数码商品的实时行情价格概要，辅助球鞋二级市场估价、潮玩比价与品牌定价调研。
description_en: Look up Dewu (Poizon) sneaker, streetwear, and collectible market price summaries by SKU or product keyword.
description: 查询得物（Poizon）球鞋、潮牌、美妆与数码商品的实时行情价格概要，辅助球鞋二级市场估价、潮玩比价与品牌定价调研。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 👟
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
    platform: dewu
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=dewu
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - dewu
    - 得物
    - 球鞋行情
    - 潮牌
    - 货号查价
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

# 得物 · 潮牌球鞋行情价格查询

查询得物（Poizon）球鞋、潮牌、美妆与数码商品的实时行情价格概要，辅助球鞋二级市场估价、潮玩比价与品牌定价调研。

## 详细功能

- **查实时二级市场价**　按商品货号或名称查询得物商品价格概要，掌握最新行情价位。
- **辅助比价与估价**　快速核对潮牌单品、限量鞋款与礼盒的市场参考价。

## 可以这样问

- 查一下这款球鞋货号在得物上的最新行情价格概要。
- 对比这几款热门潮牌单品在得物上的参考价格。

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
