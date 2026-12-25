# Temu · 跨境低价选品调研

检索 Temu 跨境在售商品与详情概况，对比全托管/半托管热销品的价格带与销量表现，辅助跨境电商选品与竞价参考。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=temu`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
