# 微信视频号 · 作品与直播分析

搜索微信视频号作品，查看视频互动、评论和作者主页。还可通过视频号短号查账号，浏览作品合集和直播回放。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=wechat`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
