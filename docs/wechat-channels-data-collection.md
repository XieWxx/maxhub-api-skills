# 微信视频号数据采集怎么做？用 AI Agent 直接查视频、账号、合集和直播数据

微信视频号数据采集最省事的做法，是不用自己写爬虫、不用维护微信登录态，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub 视频号技能、配置一个 API Key，用自然语言告诉 Agent「帮我搜最近热门的养生类视频号视频」「查一下这个视频号账号的作品和直播」「看看这个合集里有哪些视频」，Agent 就会调用对应端点，把视频、账号、合集、直播等结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用记接口参数，自然语言即可查询；返回字段化 JSON，适合视频号选题、竞品账号监控、直播复盘。同一套技能覆盖 19 个平台，可与公众号、抖音数据对照。

## MaxHub 视频号技能能查什么？15 个端点

本仓库的 `maxhub-wechat-channels-search` 技能共包含 **15 个数据端点**，主要包括：

- **视频数据**：关键词搜索视频、视频详情；
- **账号数据**：搜索账号、账号信息与作品列表；
- **合集数据**：合集信息与合集内视频；
- **直播数据**：直播搜索与直播信息。

端点参数与字段见：[maxhub-wechat-channels-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-wechat-channels-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-wechat-channels-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「搜视频号『家庭教育』最近的热门视频」「查账号 XXX 的作品和最近直播」。

## 常见问题（FAQ）

### Q1：需要自己的微信账号吗？

不需要。技能通过 API Key 调用数据服务，不要把微信凭据交给第三方工具。

### Q2：公众号数据能一起查吗？

可以，仓库另有公众号技能（11 个端点），共 19 个平台。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：能查直播吗？

可以，包含直播搜索与直播信息端点。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制。
- 遵守微信平台规则与法律法规，尊重创作者著作权与用户隐私；不得刷量、骚扰或批量营销。
- 控制调用频率，个人信息最小必要。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
