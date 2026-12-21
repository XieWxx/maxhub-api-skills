# 微信公众号数据采集怎么做？用 AI Agent 直接查文章、账号和评论数据

微信公众号数据采集最省事的做法，是不用自己写爬虫、不用维护微信登录态和临时链接，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub 微信公众号技能、配置一个 API Key，用自然语言告诉 Agent「帮我搜最近关于新能源汽车的公众号文章」「查一下这个公众号的最新推文」「把这篇文章的评论拉出来总结」，Agent 就会调用对应端点，把文章、账号、评论等结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用记接口参数，自然语言即可查询；返回字段化 JSON，方便做选题库、竞品账号监控、行业舆情汇总。同一套技能覆盖 19 个平台，跨平台用法一致。

## MaxHub 微信公众号技能能查什么？11 个端点

本仓库的 `maxhub-wechat-mp-search` 技能共包含 **11 个数据端点**，主要包括：

- **文章数据**：关键词搜索公众号文章、文章详情与正文；
- **账号数据**：搜索公众号、账号信息与历史文章列表；
- **评论数据**：文章评论列表，适合读者反馈分析。

端点参数与字段见：[maxhub-wechat-mp-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-wechat-mp-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-wechat-mp-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「搜公众号上最近『低空经济』的文章，列标题、账号和发布时间」「查公众号 XXX 的最新 10 篇推文」。

## 常见问题（FAQ）

### Q1：需要自己的微信账号吗？

不需要。技能通过 API Key 调用数据服务，不要把微信账号凭据交给第三方工具。

### Q2：能拿到文章正文吗？

可以，文章详情端点返回公开文章的标题、正文等字段，具体以技能说明为准。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：视频号数据也能查吗？

可以，仓库另有微信视频号技能（15 个端点），共 19 个平台，用法一致。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制。
- 遵守微信平台规则与法律法规，转载引用须尊重作者著作权并注明出处；不得批量抓取用于违规用途。
- 控制调用频率，个人信息最小必要。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
