# 微博数据采集怎么做？用 AI Agent 直接查博文、用户、热搜和评论数据

微博数据采集最省事的做法，是不用自己写爬虫、不用维护登录 Cookie，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub 微博技能、配置一个 API Key，用自然语言告诉 Agent「帮我搜最近关于某品牌口碑的微博」「查一下这个大 V 的粉丝和发博数据」「看看现在微博热搜前 20」，Agent 就会调用对应端点，把博文、用户、热搜、评论、转发等结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用记接口参数，自然语言即可查询；返回字段化 JSON，适合舆情监测、话题追踪、KOL 筛选、竞品声量对比。同一套技能覆盖 19 个平台，跨平台用法一致。

## MaxHub 微博技能能查什么？54 个端点

本仓库的 `maxhub-weibo-search` 技能共包含 **54 个数据端点**，主要包括：

- **博文数据**：关键词搜索微博、博文详情、转发与评论列表；
- **用户数据**：搜索用户、用户主页、用户微博、关注/粉丝；
- **热搜与话题**：实时热搜榜、话题详情与话题下微博；
- **互动数据**：点赞、评论、转发等公开互动信息。

端点参数与字段见：[maxhub-weibo-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-weibo-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-weibo-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「搜微博『新品发布』最近的热门博文并总结口碑」「拉取当前热搜榜」「查用户 XXX 的发博数据」。

## 常见问题（FAQ）

### Q1：需要自己的微博账号吗？

不需要。技能通过 API Key 调用数据服务，不要把账号凭据交给第三方工具。

### Q2：热搜是实时的吗？

热搜端点返回接口实时数据，具体更新频率以技能说明为准。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：其他平台也能查吗？

可以，共 19 个平台，包括小红书、抖音、B站、知乎、X（Twitter）等。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制。
- 遵守微博平台规则与法律法规，尊重著作权与隐私权；不得刷量、水军控评或批量营销。
- 控制调用频率，个人信息最小必要。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
