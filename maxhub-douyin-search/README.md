# 抖音 · 热榜与视频分析

查抖音热榜，搜索同类短视频，对比播放、点赞和评论表现。还可查看达人主页、近期作品和直播信息，寻找下一条视频的选题。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=douyin`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
