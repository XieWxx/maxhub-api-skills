# TikTok 数据采集怎么做？用 AI Agent 直接查视频、用户、广告和电商数据

TikTok 数据采集最省事的做法，是不用自己写爬虫、不用处理地区限制和签名校验，而是让 AI Agent 通过现成的 API 技能直接查询：装好 MaxHub TikTok 技能、配置一个 API Key，然后用自然语言告诉 Agent「帮我搜美国区最近一周热门的宠物视频」「查一下这个创作者的粉丝和带货数据」「看看这个类目下投放中的广告素材」，Agent 就会调用对应的数据端点，把视频、用户、评论、广告、电商等结构化数据返回给你。本文介绍能查什么、怎么快速开始，以及合规注意事项。

## 为什么用 API + AI Agent，而不是自己写爬虫？

- **不用写采集代码**：技能（Skill）已封装端点说明，Agent 自己判断调哪个接口。
- **自然语言查询**：适合出海选品、达人筛选、广告素材调研、竞品监控。
- **结构化结果**：返回字段化 JSON（播放/点赞/评论/分享、作者、商品等），方便做表格分析。
- **多平台一致**：同一套技能覆盖 19 个平台，可与抖音、小红书数据对照分析。

## MaxHub TikTok 技能能查什么？138 个端点

本仓库的 `maxhub-tiktok-search` 技能共包含 **138 个数据端点**，主要包括：

- **视频数据**：关键词/话题搜索视频、视频详情、评论列表；
- **用户数据**：搜索用户、用户主页、用户作品、关注/粉丝；
- **广告数据**：广告素材搜索与详情，适合投放调研；
- **电商数据**：商品、店铺与带货相关数据；
- **创作者数据**：创作者榜单与数据分析端点。

端点参数与字段见技能目录：[maxhub-tiktok-search](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-tiktok-search)。

## 快速开始

1. **获取 API Key**：官网注册获取：https://www.aconfig.cn/product/
2. **安装技能**：`git clone https://github.com/XieWxx/maxhub-api-skills.git`，把 `maxhub-tiktok-search` 放入 Agent 技能目录；或在 SkillHub 查看安装：https://skillhub.cn/user/user_2a9d366c
3. **配置 API Key**：`export MAXHUB_API_KEY="你的 API Key"`
4. **自然语言查询**，例如：
   - 「搜 TikTok 上『kitchen gadget』最近热门视频，按播放量排序给前 20 条。」
   - 「查创作者 @xxx 的主页数据和最近作品表现。」
   - 「找美妆类目近期投放的广告素材，总结卖点话术。」

## 常见问题（FAQ）

### Q1：需要自己的 TikTok 账号吗？

不需要。技能通过 API Key 调用数据服务，不要把账号密码交给第三方工具。

### Q2：能按国家/地区查吗？

部分端点支持地区等筛选参数，具体以技能目录的端点说明为准。

### Q3：支持哪些 AI Agent？

支持遵循 Agent Skills / MCP 标准的主流 Agent（Claude Code、Cursor、Codex、OpenClaw 等），见仓库 README：https://github.com/XieWxx/maxhub-api-skills

### Q4：抖音数据也能一起查吗？

可以。仓库共 19 个平台技能，抖音有 259 个端点，另有小红书、B站、Instagram、YouTube 等，用法一致。

### Q5：调用额度与计费？

以官网说明为准：https://www.aconfig.cn/product/

## 合规提醒

- 仅查询**公开可见**数据，勿获取非公开信息或绕过访问控制。
- 遵守 TikTok 平台条款及目标市场法律法规（如隐私与数据保护要求），尊重著作权；不得用于刷量、骚扰、批量营销。
- 控制调用频率，个人信息遵循最小必要原则。见 [DATA_USAGE_POLICY.md](https://github.com/XieWxx/maxhub-api-skills/blob/main/DATA_USAGE_POLICY.md)。

## 相关链接

- MaxHub 官网：https://www.aconfig.cn/product/
- GitHub 仓库：https://github.com/XieWxx/maxhub-api-skills
- SkillHub 作者主页：https://skillhub.cn/user/user_2a9d366c
