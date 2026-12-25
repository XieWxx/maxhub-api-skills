# Pinterest · 灵感画板与广告素材分析

检索 Pinterest 图钉（Pins）、灵感画板（Boards）、分区、用户粉丝与评论，并支持查询 Pinterest 广告库广告主与投放素材详情，辅助海外视觉趋势研究、独立站选品与创意灵感采集。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=pinterest`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
