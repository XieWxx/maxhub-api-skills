# 转转 · 官方验二手行情与回收估价

支持转转官方验二手商品搜索、验机报告与商品详情、机型二手行情、回收参考价、同机型在售比价及黄金回收价查询，辅助二手数码估价与捡漏比价。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=zhuanzhuan`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
