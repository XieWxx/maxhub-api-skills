# eBay · 在售已售商品与店铺分析

查询 eBay 在售商品搜索、已售成交记录（Sold Listings）、商品详情、评价与卖家店铺信息，辅助海外二手/汽配/收藏品真实成交价测算与选品。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=ebay`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
