# 西瓜视频数据采集怎么做？用 AI Agent 直接查中长视频和用户数据

西瓜视频数据采集最省事的做法，是不用自己写爬虫、不用处理签名校验，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub 西瓜视频技能、配置一个 API Key，用自然语言告诉 Agent「帮我搜西瓜视频上最近热门的乡村生活长视频」「查一下这个创作者的粉丝和作品数据」，Agent 就会调用对应端点，把视频、用户等结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用记接口参数，自然语言即可查询；返回字段化 JSON，适合中长视频选题、创作者筛选、竞品监控。同一套技能覆盖 19 个平台，可与抖音、今日头条数据对照（同属字节系内容生态）。

## MaxHub 西瓜视频技能能查什么？8 个端点

本仓库的 `maxhub-xigua-search` 技能共包含 **8 个数据端点**，主要包括：

- **视频数据**：关键词搜索视频、视频详情与互动数据；
- **用户数据**：搜索用户、用户主页与作品列表。

端点参数与字段见：[maxhub-xigua-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-xigua-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-xigua-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「搜西瓜视频『手工木艺』热门长视频给前 20 条」「查创作者 XXX 的作品数据」。

## 常见问题（FAQ）

### Q1：需要自己的西瓜视频账号吗？

不需要。技能通过 API Key 调用数据服务，不要把账号凭据交给第三方工具。

### Q2：抖音数据能一起查吗？

可以，仓库另有抖音技能（259 个端点），共 19 个平台。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：能查播放量等互动数据吗？

视频详情包含公开互动字段，具体以技能说明为准。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制。
- 遵守西瓜视频平台规则与法律法规，尊重创作者著作权与隐私权；不得刷量、骚扰或批量营销。
- 控制调用频率，个人信息最小必要。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
