# Google 趋势 · 全球搜索热度走势

查询 Google Trends 关键词按时间维度的全球或分国家搜索热度走势，辅助跨境选品季节性判断、品牌声量对比与出海趋势验证。

## 版本与架构

- **版本**：`2.0.0`（V2 动态发现薄壳版）
- **核心入口**：[SKILL.md](SKILL.md) ｜ [执行指南](GUIDE.md)
- **实时接口发现**：
  - MCP：`https://www.aconfig.cn/mcp`（`maxhub_list_endpoints` + `maxhub_call_api`）
  - HTTP 目录：`https://www.aconfig.cn/api/maxhub/v2/catalog?platform=google_trends`
- **文档与控制台**：`https://docs.aconfig.cn` ｜ `https://www.aconfig.cn`
