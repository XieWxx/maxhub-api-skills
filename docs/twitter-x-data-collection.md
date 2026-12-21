# X（推特）数据采集怎么做？用 AI Agent 直接查推文、用户和趋势数据

X（Twitter，推特）数据采集最省事的做法，是不用自己申请高价的 X API、不用写爬虫处理登录风控，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub X 技能、配置一个 API Key，用自然语言告诉 Agent「帮我搜最近关于某产品的英文推文并总结口碑」「查一下这个账号的粉丝和发推数据」「看看现在美国区趋势话题」，Agent 就会调用对应端点，把推文、用户、趋势等结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用维护 API 配额，自然语言即可查询；返回字段化 JSON，适合出海舆情监测、品牌声量追踪、KOL 筛选、趋势话题捕捉。同一套技能覆盖 19 个平台，可与微博、Reddit、Threads 对照。

## MaxHub X 技能能查什么？13 个端点

本仓库的 `maxhub-twitter-search` 技能共包含 **13 个数据端点**，主要包括：

- **推文数据**：关键词搜索推文、推文详情与互动数据；
- **用户数据**：搜索用户、用户主页、用户推文；
- **趋势数据**：地区趋势话题榜单。

端点参数与字段见：[maxhub-twitter-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-twitter-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-twitter-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「搜 X 上『AI agent』最近热门推文并总结观点」「查 @xxx 的账号数据」。

## 常见问题（FAQ）

### Q1：需要自己的 X 账号吗？

不需要。技能通过 API Key 调用数据服务，不要把账号凭据交给第三方工具。

### Q2：能按地区看趋势吗？

趋势端点支持地区参数，具体以技能目录说明为准。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：其他平台也能查吗？

可以，共 19 个平台，包括微博、Reddit、Threads、Instagram 等。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制。
- 遵守 X 平台条款与目标市场法律法规，尊重著作权与隐私权；不得刷量、骚扰或批量营销。
- 控制调用频率，个人信息最小必要。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
