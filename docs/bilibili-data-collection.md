# B站数据采集怎么做？用 AI Agent 直接查视频、弹幕、直播和 UP 主数据

B站（哔哩哔哩）数据采集最省事的做法，是不用自己写爬虫、不用维护 WBI 签名和登录态，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub B站技能、配置一个 API Key，用自然语言告诉 Agent「帮我搜最近一周播放量最高的科技视频」「查一下这个 UP 主的粉丝数和投稿数据」「把这条视频的弹幕拉出来做词频」，Agent 就会调用对应端点，把视频、弹幕、评论、直播、UP 主等结构化数据返回给你。本文介绍能查什么、快速开始与合规注意事项。

## 为什么用 API + AI Agent？

不用写采集代码、不用记接口参数，自然语言即可查询；返回字段化 JSON，方便做表格分析。适合选题调研、UP 主筛选、竞品监控、弹幕舆情分析。同一套技能覆盖 19 个平台，跨平台用法一致。

## MaxHub B站技能能查什么？41 个端点

本仓库的 `maxhub-bilibili-search` 技能共包含 **41 个数据端点**，主要包括：

- **视频数据**：关键词搜索视频、视频详情、评论列表、相关推荐；
- **弹幕数据**：视频弹幕列表，适合舆情与梗文化分析；
- **UP 主数据**：搜索用户、UP 主主页、投稿列表、粉丝/关注；
- **直播数据**：直播间搜索与直播信息；
- **分区与榜单**：分区热门、排行榜等。

端点参数与字段见：[maxhub-bilibili-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-bilibili-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-bilibili-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：「搜 B站『AI 工具』最近热门视频，按播放量给前 20 条」「查 UP 主 XXX 的投稿数据」「总结这条视频弹幕的高频词」。

## 常见问题（FAQ）

### Q1：需要自己的 B站账号或 Cookie 吗？

不需要。技能通过 API Key 调用数据服务，不要把账号凭据交给第三方工具。

### Q2：能拿到弹幕吗？

可以，技能包含弹幕相关端点，可按视频获取弹幕列表做分析。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：其他平台也能查吗？

可以，共 19 个平台，包括小红书、抖音、TikTok、微博、知乎、YouTube 等。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制。
- 遵守 B站用户协议与法律法规，尊重 UP 主著作权与用户隐私；不得刷量、骚扰或批量营销。
- 控制调用频率，个人信息最小必要。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
