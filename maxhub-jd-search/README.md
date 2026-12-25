# 京东 · 商品 SKU 与评价分析

检索京东商品列表、商品详情、实时价格、全量 SKU 变体价格、商详介绍图、用户评价与店铺资料，辅助国内电商选品、价格监控与口碑调研。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=jd`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
