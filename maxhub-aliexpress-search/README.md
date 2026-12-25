# 速卖通 · 跨境商品与变体评价分析

查询速卖通（AliExpress）跨境商品搜索、商品详情、多规格变体价格、综合评分汇总与海外买家评价，辅助跨境铺货与选品调研。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=aliexpress`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
