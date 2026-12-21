# 知乎数据采集怎么做？用 AI Agent 直接查回答、文章、用户和热榜数据

知乎数据采集最省事的做法，是不用自己写爬虫、不用处理登录验证和签名参数，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub 知乎技能、配置一个 API Key，用自然语言告诉 Agent「帮我搜知乎上关于某产品的真实评价」「查一下这个答主的关注和回答数据」「看看知乎热榜现在有什么」，Agent 就会调用对应端点，把问题、回答、文章、用户、热榜等结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用记接口参数，自然语言即可查询；返回字段化 JSON，适合用户口碑调研、选题挖掘、竞品声量分析、热榜追踪。同一套技能覆盖 19 个平台，可与微博、小红书对照。

## MaxHub 知乎技能能查什么？41 个端点

本仓库的 `maxhub-zhihu-search` 技能共包含 **41 个数据端点**，主要包括：

- **内容数据**：关键词搜索问题/回答/文章、内容详情、评论；
- **用户数据**：搜索用户、用户主页、用户回答与文章；
- **热榜与话题**：知乎热榜、话题详情与话题内容；
- **互动数据**：赞同、评论、关注等公开信息。

端点参数与字段见：[maxhub-zhihu-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-zhihu-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-zhihu-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「搜知乎『折叠屏手机值得买吗』的高赞回答并总结」「拉取知乎热榜」。

## 常见问题（FAQ）

### Q1：需要自己的知乎账号吗？

不需要。技能通过 API Key 调用数据服务，不要把账号凭据交给第三方工具。

### Q2：盐选/付费内容能查吗？

不能。仅查询公开可见的免费内容。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：其他平台也能查吗？

可以，共 19 个平台，包括微博、小红书、B站、今日头条等。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开/付费内容或绕过访问控制。
- 遵守知乎平台规则与法律法规，引用回答须尊重作者著作权并注明出处；不得刷赞、骚扰或批量营销。
- 控制调用频率，个人信息最小必要。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
