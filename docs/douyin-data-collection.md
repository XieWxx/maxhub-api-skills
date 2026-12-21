# 抖音数据采集怎么做？用 AI Agent 直接查视频、用户、热榜和直播数据

抖音数据采集最省事的做法，是不用自己写爬虫、不用维护登录态和签名算法，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub 抖音技能、配置一个 API Key，然后用自然语言告诉 Agent「帮我搜最近一周关于露营的热门视频」「查一下这个达人的粉丝数和带货数据」「看看今天抖音热榜有什么」，Agent 就会调用对应的数据端点，把视频、用户、评论、直播、热榜等结构化数据返回给你。本文介绍这套方案能查什么、怎么快速开始，以及合规注意事项。

## 为什么用 API + AI Agent，而不是自己写爬虫？

自己采集抖音数据要处理登录、签名、频率限制、页面结构变化等维护问题，脚本很容易失效。用 MaxHub 的方式：

- **不用写采集代码**：技能（Skill）里已封装端点说明，AI Agent 自己判断该调哪个接口。
- **自然语言查询**：不用记接口参数，直接说需求，适合内容选题、达人筛选、竞品监控、直播复盘等场景。
- **结构化结果**：返回字段化的 JSON（标题、播放/点赞/评论/分享数、作者信息等），方便做表格和二次分析。
- **多平台一致**：同一套技能覆盖 19 个平台，跨平台对比用法一致。

## MaxHub 抖音技能能查什么？259 个端点

本仓库的 `maxhub-douyin-search` 技能共包含 **259 个数据端点**，是全仓覆盖最全的平台之一，主要包括：

- **视频数据**：关键词搜索视频、视频详情、评论与子评论、相关推荐；
- **用户数据**：搜索用户、用户主页、用户作品、关注/粉丝列表；
- **热榜与话题**：抖音热榜、话题详情与话题下视频；
- **直播数据**：直播间搜索、直播信息与直播商品；
- **电商与星图**：商品搜索与详情、达人/星图相关数据、创作者数据分析。

每个端点的参数与返回字段见技能目录：[maxhub-douyin-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-douyin-search)。

## 快速开始

1. **获取 API Key**：到 MaxHub 官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：克隆本仓库，把 `maxhub-douyin-search` 放入你的 Agent 技能目录（或按 README 对应 Agent 的方式安装）：`git clone https://github.com/XieWxx/maxhub-api-skills.git`；也可以在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：
   - 「搜抖音上最近『空气炸锅食谱』的热门视频，按点赞排序，给前 20 条。」
   - 「查达人 XXX 的主页数据和最近 10 条视频表现。」
   - 「把今天抖音热榜拉出来，挑出和美妆相关的词。」
   - 「总结这条视频评论区用户最关心的问题。」

## 常见问题（FAQ）

### Q1：需要自己的抖音账号或 Cookie 吗？

不需要。技能通过 API Key 调用数据服务，不要把账号密码或 Cookie 交给任何第三方工具。

### Q2：能查到哪些字段？

以视频为例，通常包括标题、发布时间、作者、点赞/评论/分享/收藏数、封面与视频链接等公开字段；用户、直播、商品字段见技能目录说明。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（如 Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：除了抖音还能查其他平台吗？

可以，共 19 个平台，包括小红书、TikTok、B站、快手、微博、知乎、微信公众号、YouTube、Instagram 等，用法一致。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，请勿获取非公开信息或绕过平台访问控制。
- 遵守抖音平台用户协议与法律法规，尊重著作权与隐私权；不得用于刷量、骚扰、批量营销等违规行为。
- 控制调用频率；涉及个人信息遵循最小必要原则。合规说明见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
