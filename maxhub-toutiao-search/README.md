# 今日头条 · 内容与评论分析

通过今日头条文章或视频 ID 查看内容详情、评论和作者资料。对照原文与读者反馈，归纳主要观点和争议。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=toutiao`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
