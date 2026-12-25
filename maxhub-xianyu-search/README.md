# 闲鱼 · 二手行情与卖家商品调研

检索闲鱼二手与同城闲置商品、查看商品详情与指定卖家在售清单，辅助二手数码/潮玩/闲置商品实时行情估价与套利监控。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=xianyu`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
