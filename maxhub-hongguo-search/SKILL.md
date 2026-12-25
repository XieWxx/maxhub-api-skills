---
slug: maxhub-hongguo-search
displayName: 红果短剧 · 剧集排行与弹幕分析
name: maxhub-hongguo-search
version: 2.0.0
display_name: 红果短剧 · 剧集排行与弹幕分析
display_name_en: MaxHub Hongguo · Short Drama Rankings and Danmaku Analysis
description_zh: 检索红果短剧题材分类、热播与新剧排期、短剧详情与分集列表，支持提取单集点赞评论、弹幕分布、剧评回复及二创社区推荐流，辅助短剧投流选品与爆款剧本拆解。
description_en: Explore Hongguo short drama categories, release calendars, series and episode lists, episode stats, danmaku distribution, reviews, and community remix feeds.
description: 检索红果短剧题材分类、热播与新剧排期、短剧详情与分集列表，支持提取单集点赞评论、弹幕分布、剧评回复及二创社区推荐流，辅助短剧投流选品与爆款剧本拆解。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🎭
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
    platform: hongguo
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=hongguo
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - hongguo
    - 红果短剧
    - 微短剧
    - 短剧榜单
    - 弹幕分析
    - 短剧选品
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

# 红果短剧 · 剧集排行与弹幕分析

检索红果短剧题材分类、热播与新剧排期、短剧详情与分集列表，支持提取单集点赞评论、弹幕分布、剧评回复及二创社区推荐流，辅助短剧投流选品与爆款剧本拆解。

## 详细功能

- **看题材与新剧排期**　获取红果全量题材分类表、分类热剧列表与近期上线排期日历。
- **拆解分集与弹幕**　查询短剧分集目录、单集点赞评论数与弹幕高能分布，定位留存卡点。
- **挖剧评与二创热度**　读取剧评、单集评论回复以及二创社区推荐流，评估话题传播力。

## 可以这样问

- 查一下红果短剧目前的题材分类和最近一周的新剧上线排期。
- 搜一下红果短剧里热门的“重生”题材短剧，看头部几部的分集数和评论反馈。
- 分析这部短剧前 10 集的弹幕分布和单集点赞评论趋势，找出最吸引人的集数。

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
