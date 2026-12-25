---
slug: maxhub-maoyan-search
displayName: 猫眼电影 · 票房与影院排片分析
name: maxhub-maoyan-search
version: 2.0.0
display_name: 猫眼电影 · 票房与影院排片分析
display_name_en: MaxHub Maoyan · Box Office and Cinema Schedule Analysis
description_zh: 查询猫眼实时票房榜、日票房、影片逐日票房走势、即将上映与最受期待榜，并支持按城市查影院列表、影院排片场次票价及影片短评，辅助影视发行与观影决策。
description_en: Query Maoyan real-time and daily box office charts, movie box office trends, upcoming releases, cinema showtimes and ticket prices, and audience reviews.
description: 查询猫眼实时票房榜、日票房、影片逐日票房走势、即将上映与最受期待榜，并支持按城市查影院列表、影院排片场次票价及影片短评，辅助影视发行与观影决策。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🎬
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
    platform: maoyan
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=maoyan
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - maoyan
    - 猫眼
    - 电影票房
    - 影院排片
    - 电影短评
    - 影视数据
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

# 猫眼电影 · 票房与影院排片分析

查询猫眼实时票房榜、日票房、影片逐日票房走势、即将上映与最受期待榜，并支持按城市查影院列表、影院排片场次票价及影片短评，辅助影视发行与观影决策。

## 详细功能

- **看实时与日票房**　实时查询全国票房榜、历史日票房榜与单部影片逐日票房走势。
- **查新片与口碑**　检索即将上映、最受期待榜及影片短评，预判档期热度与观众评价。
- **查影院排片票价**　按城市、品牌、影厅筛选影院，查询指定影片排片场次与票价区间。

## 可以这样问

- 查一下今天的猫眼实时票房榜前 10 名，按票房和排片占比整理成表格。
- 搜索近期热门电影《哪吒》的逐日票房走势和最新观众短评。
- 帮我查一下上海支持 IMAX 厅且今天有某部电影排片的影院和票价。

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
