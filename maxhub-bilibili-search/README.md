# B站 · 视频与弹幕分析

查 B 站（哔哩哔哩）视频详情、字幕和弹幕，对照评论找出观众最关心的片段。还可查看 UP 主投稿、视频合集和直播信息。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=bilibili`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
