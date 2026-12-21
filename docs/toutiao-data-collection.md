# 今日头条数据采集怎么做？用 AI Agent 直接查资讯内容和用户数据

今日头条数据采集最省事的做法，是不用自己写爬虫、不用处理签名校验和反爬策略，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub 今日头条技能、配置一个 API Key，用自然语言告诉 Agent「帮我搜最近关于县域经济的头条文章」「查一下这个头条号的发文数据」，Agent 就会调用对应端点，把资讯内容、用户等结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用记接口参数，自然语言即可查询；返回字段化 JSON，适合资讯选题、热点追踪、竞品账号监控、舆情汇总。同一套技能覆盖 19 个平台，可与抖音、西瓜视频数据对照。

## MaxHub 今日头条技能能查什么？8 个端点

本仓库的 `maxhub-toutiao-search` 技能共包含 **8 个数据端点**，主要包括：

- **内容数据**：关键词搜索资讯/文章、内容详情；
- **用户数据**：搜索用户（头条号）、用户主页与发文列表。

端点参数与字段见：[maxhub-toutiao-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-toutiao-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-toutiao-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「搜头条『新能源下乡』最近的文章，列标题和作者」「查头条号 XXX 的发文数据」。

## 常见问题（FAQ）

### Q1：需要自己的头条账号吗？

不需要。技能通过 API Key 调用数据服务，不要把账号凭据交给第三方工具。

### Q2：能拿到文章正文吗？

内容详情端点返回公开内容的标题、正文等字段，具体以技能说明为准。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：其他平台也能查吗？

可以，共 19 个平台，包括抖音、西瓜视频、微博、知乎等。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制。
- 遵守今日头条平台规则与法律法规，转载引用尊重著作权并注明出处；不得批量抓取用于违规用途。
- 控制调用频率，个人信息最小必要。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
