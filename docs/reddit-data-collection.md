# Reddit 数据采集怎么做？用 AI Agent 直接查帖子、用户和 Subreddit 数据

Reddit 数据采集最省事的做法，是不用自己申请 Reddit API、不用写爬虫处理限流，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub Reddit 技能、配置一个 API Key，用自然语言告诉 Agent「帮我搜 r/Entrepreneur 里最近讨论 AI 工具的帖子」「查一下这个 Subreddit 的热门帖」「总结这条帖子评论区的真实反馈」，Agent 就会调用对应端点，把帖子、用户、Subreddit、评论等结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用维护 API 凭据，自然语言即可查询；返回字段化 JSON，适合出海产品需求挖掘、社区口碑调研、竞品讨论追踪、选题灵感搜集。同一套技能覆盖 19 个平台，可与 X、知乎对照。

## MaxHub Reddit 技能能查什么？29 个端点

本仓库的 `maxhub-reddit-search` 技能共包含 **29 个数据端点**，主要包括：

- **帖子数据**：关键词搜索帖子、帖子详情、评论列表；
- **Subreddit 数据**：搜索社区、社区信息、社区热门/最新帖子；
- **用户数据**：搜索用户、用户主页与发帖记录。

端点参数与字段见：[maxhub-reddit-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-reddit-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-reddit-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「搜 Reddit『best CRM for small business』最近帖子并总结推荐」「查 r/xxx 的热门帖」。

## 常见问题（FAQ）

### Q1：需要自己的 Reddit 账号吗？

不需要。技能通过 API Key 调用数据服务，不要把账号凭据交给第三方工具。

### Q2：私密社区能查吗？

不能。仅查询公开可见的帖子与社区。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：其他平台也能查吗？

可以，共 19 个平台，包括 X、知乎、Instagram、YouTube 等。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制；遵守各 Subreddit 社区规则。
- 遵守 Reddit 平台条款与目标市场法律法规，尊重著作权与隐私权；不得刷票、骚扰、软文 spam 或批量营销。
- 控制调用频率，个人信息最小必要。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
