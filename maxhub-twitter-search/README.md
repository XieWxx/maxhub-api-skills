# X（推特） · 趋势与推文分析

查 X（Twitter）热门趋势，按关键词搜索推文，查看回复、转发用户和账号动态。适合追踪事件进展，比较不同立场的讨论。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=twitter`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
