# 猫眼电影 · 票房与影院排片分析

查询猫眼实时票房榜、日票房、影片逐日票房走势、即将上映与最受期待榜，并支持按城市查影院列表、影院排片场次票价及影片短评，辅助影视发行与观影决策。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=maoyan`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
