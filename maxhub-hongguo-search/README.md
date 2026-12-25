# 红果短剧 · 剧集排行与弹幕分析

检索红果短剧题材分类、热播与新剧排期、短剧详情与分集列表，支持提取单集点赞评论、弹幕分布、剧评回复及二创社区推荐流，辅助短剧投流选品与爆款剧本拆解。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=hongguo`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
