# 豆瓣 · 影评书评与小组话题分析

检索豆瓣电影、图书、剧集条目、提取短评与深度影评/书评，以及浏览豆瓣小组讨论话题，辅助文化内容口碑调研、观众情绪分析与选题挖掘。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=douban`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
