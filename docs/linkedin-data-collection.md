# LinkedIn 数据采集怎么做？用 AI Agent 直接查用户、公司、职位和内容数据

LinkedIn 数据采集最省事的做法，是不用自己写爬虫、不用冒账号被封的风险维护登录态，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub LinkedIn 技能、配置一个 API Key，用自然语言告诉 Agent「帮我查这家公司的公开主页和在招职位」「搜一下某行业最近的热门帖子」「查这个公开档案的职业经历」，Agent 就会调用对应端点，把用户、公司、职位、内容等公开结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用记接口参数，自然语言即可查询；返回字段化 JSON，适合 B2B 市场调研、竞品公司追踪、行业内容监测、招聘趋势分析。同一套技能覆盖 19 个平台。

## MaxHub LinkedIn 技能能查什么？9 个端点

本仓库的 `maxhub-linkedin-search` 技能共包含 **9 个数据端点**，主要包括：

- **用户数据**：公开档案信息搜索与查询；
- **公司数据**：公司主页与公开信息；
- **职位数据**：职位搜索与详情；
- **内容数据**：帖子/内容搜索。

端点参数与字段见：[maxhub-linkedin-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-linkedin-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-linkedin-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「查公司 XXX 的公开主页和在招职位」「搜 LinkedIn 上『AI sales』相关帖子」。

## 常见问题（FAQ）

### Q1：需要自己的 LinkedIn 账号吗？

不需要。技能通过 API Key 调用数据服务，不要把账号凭据交给第三方工具。

### Q2：能拿到私人联系方式吗？

不能。仅查询公开可见信息，不提供非公开的个人联系方式。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：其他平台也能查吗？

可以，共 19 个平台，包括 X、Instagram、YouTube、小红书等。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制；职业档案属于个人信息，须严格遵循最小必要与合法用途原则。
- 遵守 LinkedIn 平台条款与目标市场隐私法规（如 GDPR 等）；不得用于骚扰式营销、批量私信或违规招聘抓取。
- 控制调用频率。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
