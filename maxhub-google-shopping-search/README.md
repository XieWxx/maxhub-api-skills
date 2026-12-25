# Google 购物 · 全球比价与选品检索

检索 Google Shopping 全球商品比价结果，覆盖独立站与海外主流电商平台报价、商家分布与评分，辅助 DTC 独立站竞品发现与全球定价调研。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=google_shopping`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
