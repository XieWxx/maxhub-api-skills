# YouTube · 字幕与频道分析

搜索 YouTube 视频，提取可用字幕并整理内容要点。结合观众评论、频道作品和相关视频，发现值得继续讲解的话题。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=youtube`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
