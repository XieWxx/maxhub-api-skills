<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=180&section=header&text=MaxHub%20Skills&fontSize=48&fontColor=fff&animation=fadeIn&fontAlignY=38&desc=19%20Platforms%20%C2%B7%20866%20Endpoints%20%C2%B7%20One%20API%20Key&descAlignY=58&descSize=16" width="100%"/>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Press+Start+2P&size=13&duration=3000&pause=1000&color=9D84E8&center=true&vCenter=true&width=700&lines=Douyin+%C2%B7+Bilibili+%C2%B7+Xiaohongshu+%C2%B7+TikTok;YouTube+%C2%B7+Instagram+%C2%B7+Weibo+%C2%B7+Zhihu;One+API+Key%2C+All+Platforms" alt="Typing SVG"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/skills-19-6366f1?style=for-the-badge&logo=robotframework&logoColor=white" alt="19 Skills">
  <img src="https://img.shields.io/badge/endpoints-866-22c55e?style=for-the-badge&logo=fastapi&logoColor=white" alt="866 Endpoints">
  <img src="https://img.shields.io/badge/license-MIT--0-f59e0b?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="MIT-0 License">  <img src="https://img.shields.io/github/stars/XieWxx/maxhub-api-skills?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Stars">
</p>

<h1 align="center">🌐 MaxHub Skills</h1>

<p align="center">
  <strong>让 AI Agent 轻松接入 19 个主流平台数据 - 一行指令，数据直达</strong>
</p>

<br />

<p align="center">
  <a href="https://www.aconfig.cn/mcp-guide">⚡ MCP 一键配置指南（12 款工具）</a> ·
  <a href="https://www.aconfig.cn/auth/register">🔑 免费注册获取 API Key</a> ·
  <a href="https://agentskills.io">📖 Agent Skills 标准</a> ·
  <a href="https://github.com/XieWxx/maxhub-api-skills">⭐ Star</a>
</p>

SkillHub 上也可安装：https://skillhub.cn/user/user_2a9d366c （八戒发布的12个数据助手Skill）

MaxHub 官网：https://www.aconfig.cn/product/

***

## ✨ 为什么选择 MaxHub Skills？

| 特性             | 说明                                                      |
| -------------- | ------------------------------------------------------- |
| 🎯 **开箱即用**    | 19 个 Skill 覆盖国内外主流平台，安装即用                               |
| 🔗 **统一 API**  | 一套 `MAXHUB_API_KEY` 打通所有平台，无需逐个对接                       |
| 🧠 **AI 原生**   | 遵循 [Agent Skills](https://agentskills.io) 标准，渐进式加载，语义路由 |
| 📡 **866 端点** | 覆盖视频、用户、搜索、直播、评论、创作者等全场景                                |
| 🌍 **全球覆盖**    | 国内（抖音/B站/小红书）+ 海外（TikTok/YouTube/Instagram）全覆盖           |
| 🔒 **安全合规**    | 查询前核对权限、范围和预算，敏感操作单独确认                              |

***

## ⚖️ 法律合规

> **使用本项目前，请务必阅读以下文件：**

| 文档 | 说明 |
|---|---|
| 📋 [DATA_USAGE_POLICY.md](./DATA_USAGE_POLICY.md) | 数据使用政策：合法/禁止场景、平台 ToS 冲突提示、PIPL/GDPR 合规指引 |
| ✅ [COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md) | 合规审查清单：使用前必检的合法性、数据保护、平台授权检查项 |

**关键提示**：
- 本项目通过第三方数据服务（MaxHub API）获取平台数据，**未获得各平台官方授权**
- 所有合规责任由使用者自行承担，使用前请完成合规审查清单
- 抖音/TikTok 的高风险端点（刷量操控、反爬绕过、会话伪造等）已从本项目中**移除**

***

## 🚀 快速开始

### MCP 连接

19 个 Skill 共用一个 `maxhub` 服务（`https://www.aconfig.cn/mcp`），**免 API Key 即可直接连接探索全平台接口列表**；需要拉取真实数据时，前往 [MaxHub 注册页](https://www.aconfig.cn/auth/register) 获取 `mh_sk_xxx` 并填入请求头 `x-api-key`。以下示例适用于支持 `servers` 和 `streamableHttp` 的客户端。已有其他服务时，仅合并 `servers.maxhub`，保留原有配置。

```json title="请自行校验 JSON 合法性"
{
  "servers": {
    "maxhub": {
      "transport": "streamableHttp",
      "url": "https://www.aconfig.cn/mcp",
      "headers": {
        "x-api-key": "$YOUR_API_KEY"
      }
    }
  }
}
```

`$YOUR_API_KEY` 是占位符。请按客户端的密钥引用语法绑定 MaxHub API Key，确保实际发送的 `x-api-key` 为密钥值。不要把密钥写入仓库或对话。连接后，在客户端查看 `maxhub` 提供的工具列表。

[查看可复制的 MCP 配置文件](./mcp.example.json) · [12 款主流 AI 工具一键配置指南](https://www.aconfig.cn/mcp-guide)

### Cursor / Claude Code 快速配置

**Cursor / TRAE（`mcp.json`）**

```json
{
  "mcpServers": {
    "maxhub": {
      "url": "https://www.aconfig.cn/mcp",
      "headers": {
        "x-api-key": "$YOUR_API_KEY"
      }
    }
  }
}
```

**Claude Code（一行命令）**

```bash
claude mcp add --transport http maxhub https://www.aconfig.cn/mcp \
  --header "x-api-key: $MAXHUB_API_KEY"
```

### 安装后怎么用

1. 选择需要的平台，安装完整技能目录。若使用独立上传包，先解压合集，再上传所选平台的压缩包。
2. 已连接 MaxHub 的用户可以直接提问。仅使用 HTTP 直连时，按技能目录中的 `GUIDE.md` 在本地配置 `MAXHUB_API_KEY`。
3. 提供关键词、账号或作品链接和你希望看到的结果。例如“看看抖音上关于露营的热门视频，大家在评论里最常问什么？”

只需要整理已有材料时，直接贴出内容并说明要求即可。需要查询时，助手会根据你提供的信息选择步骤，遇到需要额外授权的操作会先确认。

***

## 📦 技能矩阵

### 🎬 短视频 & 视频

| Skill                                    | 平台      |  端点 | 核心能力                  |
| ---------------------------------------- | ------- | :-: | --------------------- |
| 📺 [maxhub-bilibili-search](./maxhub-bilibili-search/) | B站      |  41 | 视频详情、弹幕、直播、UP主画像      |
| 🎵 [maxhub-douyin-search](./maxhub-douyin-search/)     | 抖音      | 259 | 视频/用户/搜索/热榜/直播/星图/创作者 |
| 🎬 [maxhub-kuaishou-search](./maxhub-kuaishou-search/) | 快手      |  39 | 视频、用户、直播、评论           |
| 🎶 [maxhub-tiktok-search](./maxhub-tiktok-search/)     | TikTok  | 138 | 视频/用户/广告/电商/创作者       |
| ▶️ [maxhub-youtube-search](./maxhub-youtube-search/)   | YouTube |  33 | 视频、频道、搜索、评论           |
| 🍉 [maxhub-xigua-search](./maxhub-xigua-search/)       | 西瓜视频    |  8  | 视频、用户                 |

### 📱 社交媒体 & 社区

| Skill                                          | 平台        |  端点 | 核心能力            |
| ---------------------------------------------- | --------- | :-: | --------------- |
| 📕 [maxhub-xiaohongshu-search](./maxhub-xiaohongshu-search/) | 小红书       |  36 | 笔记、用户、搜索、商品     |
| 🐦 [maxhub-weibo-search](./maxhub-weibo-search/)             | 微博        |  54 | 博文、用户、热搜、评论     |
| 💡 [maxhub-zhihu-search](./maxhub-zhihu-search/)             | 知乎        |  41 | 内容、用户、搜索、热榜     |
| 📰 [maxhub-toutiao-search](./maxhub-toutiao-search/)         | 今日头条      |  8  | 内容、用户           |
| 📰 [maxhub-wechat-mp-search](./maxhub-wechat-mp-search/)     | 微信公众号     |  11 | 文章、评论、账号、搜索     |
| 🎬 [maxhub-wechat-channels-search](./maxhub-wechat-channels-search/) | 微信视频号 |  15 | 视频、账号、合集、直播、搜索  |
| 🦐 [maxhub-pipixia-search](./maxhub-pipixia-search/)         | 皮皮虾       |  17 | 内容、用户、热榜        |
| 📸 [maxhub-instagram-search](./maxhub-instagram-search/)     | Instagram |  88 | 帖子、用户、搜索、评论     |
| 𝕏 [maxhub-twitter-search](./maxhub-twitter-search/)         | Twitter/X |  13 | 推文、搜索、趋势        |
| 🤖 [maxhub-reddit-search](./maxhub-reddit-search/)           | Reddit    |  29 | 帖子、用户、Subreddit |
| 🧵 [maxhub-threads-search](./maxhub-threads-search/)         | Threads   |  12 | 帖子、用户           |
| 🍋 [maxhub-lemon8-search](./maxhub-lemon8-search/)           | Lemon8    |  15 | 内容、用户、发现        |

### 💼 职场 & 工具

| Skill                                      | 平台       |  端点 | 核心能力        |
| ------------------------------------------ | -------- | :-: | ----------- |
| 💼 [maxhub-linkedin-search](./maxhub-linkedin-search/)   | LinkedIn |   9 | 用户、公司、职位、内容 |

### 中英文展示名与安装标识

点击中文名可打开对应的技能目录。名称用于展示，技能目录、安装标识和调用名称统一为 `maxhub-平台名-search`。

| 中文展示名 | 英文展示名 | 安装标识 |
|---|---|---|
| [B站 · 视频与弹幕分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-bilibili-search) | MaxHub Bilibili · Video and Danmaku Analysis | `maxhub-bilibili-search` |
| [抖音 · 热榜与视频分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-douyin-search) | MaxHub Douyin · Trend and Video Analysis | `maxhub-douyin-search` |
| [快手 · 作品与主播分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-kuaishou-search) | MaxHub Kuaishou · Video and Host Analysis | `maxhub-kuaishou-search` |
| [TikTok · 趋势与达人分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-tiktok-search) | MaxHub TikTok · Trend and Creator Analysis | `maxhub-tiktok-search` |
| [YouTube · 字幕与频道分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-youtube-search) | MaxHub YouTube · Transcript and Channel Analysis | `maxhub-youtube-search` |
| [西瓜视频 · 作品与评论分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-xigua-search) | MaxHub Xigua Video · Video and Comment Analysis | `maxhub-xigua-search` |
| [小红书 · 笔记与种草分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-xiaohongshu-search) | MaxHub Xiaohongshu · Post and Product Analysis | `maxhub-xiaohongshu-search` |
| [微博 · 热搜与舆情分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-weibo-search) | MaxHub Weibo · Trend and Sentiment Analysis | `maxhub-weibo-search` |
| [知乎 · 问答与观点分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-zhihu-search) | MaxHub Zhihu · Q&A and Opinion Analysis | `maxhub-zhihu-search` |
| [今日头条 · 内容与评论分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-toutiao-search) | MaxHub Toutiao · Content and Comment Analysis | `maxhub-toutiao-search` |
| [微信公众号 · 文章与阅读量分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-wechat-mp-search) | MaxHub WeChat Official Accounts · Article Analysis | `maxhub-wechat-mp-search` |
| [微信视频号 · 作品与直播分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-wechat-channels-search) | MaxHub WeChat Channels · Video and Livestream Analysis | `maxhub-wechat-channels-search` |
| [皮皮虾 · 热榜与评论分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-pipixia-search) | MaxHub Pipixia · Trend and Comment Analysis | `maxhub-pipixia-search` |
| [Instagram · 图文与短视频分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-instagram-search) | MaxHub Instagram · Post and Reels Analysis | `maxhub-instagram-search` |
| [X（推特） · 趋势与推文分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-twitter-search) | MaxHub X (Twitter) · Trend and Post Analysis | `maxhub-twitter-search` |
| [Reddit · 社区与讨论分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-reddit-search) | MaxHub Reddit · Community and Discussion Analysis | `maxhub-reddit-search` |
| [Threads · 帖子与回复分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-threads-search) | MaxHub Threads · Post and Reply Analysis | `maxhub-threads-search` |
| [Lemon8 · 话题与笔记分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-lemon8-search) | MaxHub Lemon8 · Topic and Post Analysis | `maxhub-lemon8-search` |
| [LinkedIn · 公司与职位分析](https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-linkedin-search) | MaxHub LinkedIn · Company and Job Analysis | `maxhub-linkedin-search` |

***

## 🏗️ 项目结构

每个 `maxhub-*-search` 目录可独立安装。根目录的 `skills.json` 收录所有平台的名称和版本。

| 文件 | 用途 |
|---|---|
| `SKILL.md` 和 `README.md` | 用户能做什么、怎样提问、需要提供哪些信息 |
| `_meta.json` 和 `agents/openai.yaml` | 发布信息及客户端显示名称、简介和默认提问 |
| `GUIDE.md` | 助手先读执行入口，再按需查找连接和操作说明 |
| `COMPLIANCE_GATE.md` 和 `risk_rules.yaml` | 查询范围、授权和确认 |
| `references/recipes/` 和 `references/atoms/` | 组合流程与单项查询 |
| `references/endpoints_whitelist.yaml` 和 `references/param-mappings.md` | 允许的请求和步骤之间的字段映射 |
| `scripts/request.py` | 可选的 HTTP 直连助手，默认只做本地预检 |

## 🔧 开发与验证

中文展示名以平台名开头，英文展示名保留 MaxHub 前缀。所有技能版本统一为 `1.0.0`。维护 `SKILL.md` 时保留顶层的 `version`、`display_name`、`display_name_en`、`description_zh`、`description_en`，版本与 `metadata.version` 和发布信息一致。

调整首页示例时，同步更新仓库根目录下 `scripts/routes.tsv` 中对应平台的三条查询计划，顺序与示例一致。共用执行说明和直连助手分别维护在 `scripts/quickstart.md` 与 `scripts/request.py`。运行 `python3 -B scripts/sync_skills.py` 同步到各技能，自动生成客户端展示信息。

使用 Python 3.9 或更高版本及 PyYAML，在仓库根目录执行以下命令。离线测试使用模拟响应，不消耗查询额度。

```bash
python3 -B scripts/sync_skills.py --check
python3 -B scripts/validate.py --strict
python3 -B -m unittest discover -s scripts -p 'test_*.py'
python3 -B scripts/eval_cases.py
python3 -B scripts/build_upload.py
python3 -B scripts/build_codex.py --validator ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py
```

- `dist/MaxHub-evaluations.md` 每个平台含 20 条待测用例。用模拟工具在客户端检查技能选择、实际调用和最终回答。生成清单不会执行模型评测。
- `dist/maxhub-upload.zip` 包含各平台独立上传包，也可从 `dist/upload/` 直接选取。该版本保留顶层发布字段。
- `dist/maxhub-codex.zip` 保留原技能名和默认提问，将发布字段移到 `metadata`。未安装 Codex 校验器时可省略 `--validator` 及路径。解压后保留完整的平台目录。

***

## 🤝 贡献

欢迎提交 Issue 和 Pull Request。

- 📖 贡献指南：遵循现有 Skill 目录结构，确保 `SKILL.md` frontmatter 完整

***

## 📄 许可

[MIT-0](./LICENSE) © 2026 MaxHub API

***

<p align="center">
  <sub>Made with ❤️ by MaxHub Team · Powered by <a href="https://www.aconfig.cn">aconfig.cn</a></sub>
</p>
---

## ❓ 常见问题（FAQ）

### Q1：MaxHub Skills 是什么？能用来做什么？

MaxHub Skills 是一套让 AI Agent 直接查询主流平台公开数据的技能集，覆盖小红书、抖音、TikTok、B站、微博、知乎、YouTube、Instagram 等平台。装好技能并配置 API Key 后，用自然语言就能让 Agent 查笔记/视频、用户、评论、商品等结构化数据，适合内容选题、竞品分析、选品调研和运营复盘。官网介绍：https://www.aconfig.cn/product/

### Q2：怎么获取 API Key？需要付费吗？

到 MaxHub 官网注册即可获取 API Key：https://www.aconfig.cn/product/ 。一个 `MAXHUB_API_KEY` 即可打通全部平台技能，额度与计费方式以官网页面说明为准。

### Q3：小红书数据采集怎么做？需要自己的账号或 Cookie 吗？

不需要提供小红书账号、密码或 Cookie。安装 `maxhub-xiaohongshu-search` 技能（共 36 个端点，可查笔记、用户、评论、商品、话题和直播数据），配置 API Key 后直接用自然语言提问即可。完整教程见：[《小红书数据采集怎么做？用 AI Agent 直接查笔记、用户和商品数据》](./docs/xiaohongshu-data-collection.md)。

### Q4：支持哪些 AI Agent？在哪里安装技能？

支持遵循 Agent Skills / MCP 标准的主流 Agent（如 Claude Code、Cursor、Codex、OpenClaw 等），安装方式见上方「快速开始」。也可以在 SkillHub 上查看和安装作者发布的技能：https://skillhub.cn/user/user_2a9d366c ；全部技能源码在本仓库：https://github.com/XieWxx/maxhub-api-skills

### Q5：使用这些数据合规吗？有什么注意事项？

本项目仅用于查询公开可见数据，使用者需遵守各平台用户协议与相关法律法规，尊重著作权与隐私权，不得用于刷量、骚扰、批量营销等违规用途。使用前请阅读 [DATA_USAGE_POLICY.md](./DATA_USAGE_POLICY.md) 与 [COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md)。
