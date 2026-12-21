# YouTube 数据采集怎么做？用 AI Agent 直接查视频、频道和评论数据

YouTube 数据采集最省事的做法，是不用自己申请和维护 YouTube Data API 配额、不用写爬虫，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub YouTube 技能、配置一个 API Key，用自然语言告诉 Agent「帮我搜最近一个月播放量最高的 AI 工具评测视频」「查一下这个频道的订阅数和最新视频」「总结这条视频评论区的观点」，Agent 就会调用对应端点，把视频、频道、评论等结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用处理 API 配额与分页逻辑，自然语言即可查询；返回字段化 JSON，适合出海内容选题、频道竞品分析、KOL 筛选、评论舆情汇总。同一套技能覆盖 19 个平台，可与 TikTok、Instagram 数据对照。

## MaxHub YouTube 技能能查什么？33 个端点

本仓库的 `maxhub-youtube-search` 技能共包含 **33 个数据端点**，主要包括：

- **视频数据**：关键词搜索视频、视频详情、相关推荐；
- **频道数据**：搜索频道、频道信息、频道视频列表；
- **评论数据**：视频评论列表，适合观众反馈分析；
- **Shorts 与直播**：短视频与直播相关公开数据。

端点参数与字段见：[maxhub-youtube-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-youtube-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-youtube-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「搜 YouTube『home workout』最近热门视频给前 20 条」「查频道 XXX 的订阅与更新频率」。

## 常见问题（FAQ）

### Q1：需要自己的 Google/YouTube 账号吗？

不需要。技能通过 API Key 调用数据服务，不要把账号凭据交给第三方工具。

### Q2：能查 Shorts 吗？

包含短视频相关端点，具体以技能目录说明为准。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：其他平台也能查吗？

可以，共 19 个平台，包括 TikTok、Instagram、小红书、抖音、B站等。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制。
- 遵守 YouTube 服务条款与目标市场法律法规，尊重创作者著作权；不得刷量、骚扰或批量营销。
- 控制调用频率，个人信息最小必要。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
