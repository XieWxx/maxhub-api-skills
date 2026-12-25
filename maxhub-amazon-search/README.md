# Amazon · 选品榜单与关键词分析

查询 Amazon 商品搜索、畅销榜、类目热销、卖家报价与库存估算、评论口碑，以及关键词搜索量、反查出单词与竞品共同关键词，辅助亚马逊跨境选品与 Listing 优化。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=amazon`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
