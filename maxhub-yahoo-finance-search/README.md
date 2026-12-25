# Yahoo Finance · 美股财报与期权行情

查询 Yahoo Finance 美股/港股等全球标的检索、热门榜、历史 K 线行情、核心财务指标、财报与 EPS、分析师评级、机构持仓、期权链及财经新闻，辅助投资研究与基本面分析。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=yahoo_finance`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
