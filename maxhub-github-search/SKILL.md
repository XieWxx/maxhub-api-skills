---
slug: maxhub-github-search
displayName: GitHub · 开源趋势与仓库 Issue 分析
name: maxhub-github-search
version: 2.0.0
display_name: GitHub · 开源趋势与仓库 Issue 分析
display_name_en: MaxHub GitHub · Trending Repos, Contributors and Issue Analysis
description_zh: 查看 GitHub 开源热榜（Trending）、仓库详情、贡献者、Forks、Issue 与 PR 列表、Issue 评论讨论及开发者主页仓库，辅助开源技术选型、生态追踪与竞品缺陷分析。
description_en: Track GitHub trending repositories, inspect repo details, contributors, forks, issues, PRs, issue comments, and developer profiles.
description: 查看 GitHub 开源热榜（Trending）、仓库详情、贡献者、Forks、Issue 与 PR 列表、Issue 评论讨论及开发者主页仓库，辅助开源技术选型、生态追踪与竞品缺陷分析。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🐙
    primaryEnv: MAXHUB_API_KEY
    env:
    - name: MAXHUB_API_KEY
      description: MaxHub 直连密钥，仅 HTTP 方式需要，MCP 由客户端鉴权。
      required: false
      sensitive: true
    network:
    - https://www.aconfig.cn
    riskLevel: low
    defaultMode: read_only
    skillClass: maxhub-api-skill
    platform: github
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog?platform=github
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - github
    - 开源
    - Trending
    - Issue分析
    - 技术选型
    - 开发者
    category: data-analysis
    intents:
    - query
    - analyze
    - search
    - chain
    - report
    locale:
    - zh-CN
    - en
---

# GitHub · 开源趋势与仓库 Issue 分析

查看 GitHub 开源热榜（Trending）、仓库详情、贡献者、Forks、Issue 与 PR 列表、Issue 评论讨论及开发者主页仓库，辅助开源技术选型、生态追踪与竞品缺陷分析。

## 详细功能

- **追开源趋势热榜**　按语言和时间维度获取 GitHub Trending 热榜，第一时间发现爆火项目。
- **看仓库活跃度与生态**　查询仓库详情、核心贡献者、Forks 与作者名下全部仓库。
- **挖 Issue 与社区讨论**　搜索与拉取仓库 Issue/PR 列表及评论，定位常见 Bug 与高频需求。

## 可以这样问

- 查一下今天 GitHub Trending 上最火的 10 个 AI / TypeScript 开源项目。
- 分析这个 GitHub 仓库的近期活跃度、核心贡献者，以及最受关注的 10 个开放 Issue。
- 搜一下这个开源框架在 GitHub Issue 里关于内存泄漏的讨论和官方回复。

## 接入 MaxHub MCP（直接配置，免跳转）

在 Claude Desktop、Cursor、Codex、OpenClaw、Windsurf 等客户端的 MCP 配置文件中加入：

```json
{
  "mcpServers": {
    "maxhub": {
      "url": "https://www.aconfig.cn/mcp",
      "headers": {
        "x-api-key": "mh_sk_你的密钥"
      }
    }
  }
}
```

- **获取密钥**：前往 `https://www.aconfig.cn` 注册并创建 API Key（格式 `mh_sk_xxx`，新用户赠体验积分）。
- **免 Key 体验发现**：不填 `headers` 也可先调用 `maxhub_list_endpoints` 免费浏览实时接口列表。
- **HTTP 直连备选**（客户端不支持 MCP 时）：通过环境变量 `MAXHUB_API_KEY` 发送 `Authorization: $MAXHUB_API_KEY` 到 `POST https://www.aconfig.cn/api/maxhub/v2/...`；严禁在聊天中直接粘贴密钥。

## 怎么开始

告诉我关键词、链接或标识，再说说你想了解什么。优先通过已连接的 MaxHub MCP 自动发现最新 V2 接口并执行查询。

默认只查公开内容，不会替你发帖、点赞、评论或下单。查询前，助手须先阅读[使用说明](GUIDE.md)中的执行步骤。
