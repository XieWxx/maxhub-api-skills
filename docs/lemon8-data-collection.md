# Lemon8 数据采集怎么做？用 AI Agent 直接查种草内容、用户和发现页数据

Lemon8 数据采集最省事的做法，是不用自己写爬虫、不用处理登录风控，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub Lemon8 技能、配置一个 API Key，用自然语言告诉 Agent「帮我搜 Lemon8 上最近热门的美妆种草帖」「查一下这个博主的粉丝和帖子数据」「看看发现页现在流行什么」，Agent 就会调用对应端点，把内容、用户、发现页等结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用记接口参数，自然语言即可查询；返回字段化 JSON，适合出海种草调研（Lemon8 被称为海外版小红书）、KOL 筛选、竞品内容监控。同一套技能覆盖 19 个平台，可与小红书、TikTok 数据对照。

## MaxHub Lemon8 技能能查什么？15 个端点

本仓库的 `maxhub-lemon8-search` 技能共包含 **15 个数据端点**，主要包括：

- **内容数据**：关键词搜索帖子、帖子详情、评论；
- **用户数据**：搜索用户、用户主页、用户帖子；
- **发现数据**：发现页热门内容与话题。

端点参数与字段见：[maxhub-lemon8-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-lemon8-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-lemon8-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「搜 Lemon8『skincare routine』热门帖子给前 20 条」「查博主 @xxx 的数据」。

## 常见问题（FAQ）

### Q1：需要自己的 Lemon8 账号吗？

不需要。技能通过 API Key 调用数据服务，不要把账号凭据交给第三方工具。

### Q2：小红书也能一起查吗？

可以，仓库另有小红书技能（36 个端点），共 19 个平台，方便国内外种草内容对照。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：能查发现页趋势吗？

包含发现页相关端点，具体以技能说明为准。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制。
- 遵守 Lemon8 平台条款与目标市场法律法规，尊重著作权与隐私权；不得刷量、骚扰或批量营销。
- 控制调用频率，个人信息最小必要。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
