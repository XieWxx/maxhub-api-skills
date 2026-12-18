<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=180&section=header&text=MaxHub%20Skills&fontSize=48&fontColor=fff&animation=fadeIn&fontAlignY=38&desc=18%20Platforms%20%C2%B7%20864%20Endpoints%20%C2%B7%20One%20API%20Key&descAlignY=58&descSize=16" width="100%"/>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Press+Start+2P&size=13&duration=3000&pause=1000&color=9D84E8&center=true&vCenter=true&width=700&lines=Douyin+%C2%B7+Bilibili+%C2%B7+Xiaohongshu+%C2%B7+TikTok;YouTube+%C2%B7+Instagram+%C2%B7+Weibo+%C2%B7+Zhihu;One+API+Key%2C+All+Platforms" alt="Typing SVG"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/skills-18-6366f1?style=for-the-badge&logo=robotframework&logoColor=white" alt="18 Skills">
  <img src="https://img.shields.io/badge/endpoints-864-22c55e?style=for-the-badge&logo=fastapi&logoColor=white" alt="864 Endpoints">
  <img src="https://img.shields.io/badge/license-MIT--0-f59e0b?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="MIT-0 License">  <img src="https://img.shields.io/github/stars/XieWxx/maxhub-api-skills?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Stars">
</p>

<h1 align="center">🌐 MaxHub Skills</h1>

<p align="center">
  <strong>让 AI Agent 轻松接入 18 个主流平台数据 - 一行指令，数据直达</strong>
</p>

<br />

<p align="center">
  <a href="https://www.aconfig.cn">🔑 获取 API Key</a> ·
  <a href="https://agentskills.io">📖 Agent Skills 标准</a> ·
  <a href="https://github.com/XieWxx/maxhub-api-skills">⭐ Star</a>
</p>

***

## 📑 目录

- [✨ 为什么选择 MaxHub Skills？](#why)
- [🚀 快速开始](#quick-start)
- [💡 使用示例](#examples)
- [📦 技能矩阵](#skills)
- [⚖️ 法律合规](#compliance)
- [🏗️ 项目结构](#structure)
- [🔧 开发](#development)
- [🤝 贡献](#contributing)
- [📄 许可](#license)

***

<a id="why"></a>

### `> why` // 为什么选择 MaxHub Skills?

| 特性 | 说明 |
| --- | --- |
| 🎯 **开箱即用** | 18 个 Skill 覆盖国内外主流平台，安装即用 |
| 🔗 **统一 API** | 一套 `MAXHUB_API_KEY` 打通所有平台，无需逐个对接 |
| 🧠 **AI 原生** | 遵循 [Agent Skills](https://agentskills.io) 标准，渐进式加载，语义路由 |
| 📡 **864 端点** | 覆盖视频、用户、搜索、直播、评论、创作者等全场景 |
| 🌍 **全球覆盖** | 国内（抖音/B站/小红书）+ 海外（TikTok/YouTube/Instagram）全覆盖 |
| 🔒 **安全合规** | 每个引用文件附带安全声明，高风险端点已移除 |

***

<a id="quick-start"></a>

### `> quick_start` // 快速开始

```bash
# 1. 获取 API Key
open https://www.aconfig.cn

# 2. 设置环境变量（macOS / Linux）
export MAXHUB_API_KEY="your-api-key"

# 3. 在 AI Agent 中安装 Skill
# 让 Agent 完成：对 Agent 说「安装抖音 skill」
# Agent 会自动从 GitHub 拉取对应目录并安装到技能目录
```

Windows PowerShell 设置环境变量：

```powershell
$env:MAXHUB_API_KEY = "your-api-key"
```

> ⚠️ 上述环境变量仅对当前终端会话有效，关闭终端后失效；如需长期使用，请将其写入 shell 配置文件（如 `~/.zshrc`、`~/.bashrc`）或系统环境变量中。

手动安装（备用）：

```bash
git clone https://github.com/XieWxx/maxhub-api-skills.git
```

克隆后，将需要的平台目录（如 `maxhub-douyin`）复制到你的 AI Agent 技能目录中，例如：

```bash
cp -r maxhub-api-skills/maxhub-douyin <你的 Agent 技能目录>/
```

Windows PowerShell 可使用 `Copy-Item -Recurse maxhub-api-skills\maxhub-douyin <你的 Agent 技能目录>\`。按需复制对应的 `maxhub-*` 目录即可，无需全部复制。

安装后，直接对 Agent 说：

> "帮我分析这个抖音账号最近 30 天的粉丝增长趋势"

Agent 会自动激活 maxhub-douyin Skill 并调用对应 API。

***

<a id="examples"></a>

### `> examples` // 使用示例

安装对应 Skill 后，用自然语言向 Agent 提问即可，例如：

- "帮我分析这个抖音账号最近 30 天的粉丝增长趋势"
- "看看这个 B 站 UP 主最近 10 条视频的播放量和弹幕热点"
- "在小红书搜索露营装备的热门笔记，总结主要卖点和价格带"
- "对比 TikTok 和 YouTube 上同一话题近 7 天的热度变化"

***

<a id="skills"></a>
<p align="center"><img src="https://img.shields.io/badge/抖音-000000?style=flat-square&logo=tiktok"> <img src="https://img.shields.io/badge/B站-FB7299?style=flat-square&logo=bilibili"> <img src="https://img.shields.io/badge/小红书-FF2442?style=flat-square&logo=xiaohongshu"> <img src="https://img.shields.io/badge/TikTok-25F4EE?style=flat-square&logo=tiktok&logoColor=black"> <img src="https://img.shields.io/badge/YouTube-FF0000?style=flat-square&logo=youtube"> <img src="https://img.shields.io/badge/Instagram-E4405F?style=flat-square&logo=instagram"> <img src="https://img.shields.io/badge/微博-F26522?style=flat-square&logo=sinaweibo"> <img src="https://img.shields.io/badge/知乎-0084FF?style=flat-square&logo=zhihu"></p>

### `> skill_matrix` // 技能矩阵

### 🎬 短视频 & 视频

| Skill | 平台 | 端点 | 核心能力 |
| --- | --- | --- | --- |
| 📺 maxhub-bilibili | B站 | 41 | 视频详情、弹幕、直播、UP主画像 |
| 🎵 maxhub-douyin | 抖音 | 259 | 视频/用户/搜索/热榜/直播/星图/创作者 |
| 🎬 maxhub-kuaishou | 快手 | 39 | 视频、用户、直播、评论 |
| 🎶 maxhub-tiktok | TikTok | 138 | 视频/用户/广告/电商/创作者 |
| ▶️ maxhub-youtube | YouTube | 33 | 视频、频道、搜索、评论 |
| 🍉 maxhub-xigua | 西瓜视频 | 8 | 视频、用户 |

### 📱 社交媒体 & 社区

| Skill | 平台 | 端点 | 核心能力 |
| --- | --- | --- | --- |
| 📕 maxhub-xiaohongshu | 小红书 | 36 | 笔记、用户、搜索、商品 |
| 🐦 maxhub-weibo | 微博 | 54 | 博文、用户、热搜、评论 |
| 💡 maxhub-zhihu | 知乎 | 41 | 内容、用户、搜索、热榜 |
| 📰 maxhub-toutiao | 今日头条 | 8 | 内容、用户 |
| 💬 maxhub-wechat | 微信 | 24 | 视频号、公众号、搜索 |
| 🦐 maxhub-pipixia | 皮皮虾 | 17 | 内容、用户、热榜 |
| 📸 maxhub-instagram | Instagram | 88 | 帖子、用户、搜索、评论 |
| 𝕏 maxhub-twitter | Twitter/X | 13 | 推文、搜索、趋势 |
| 🤖 maxhub-reddit | Reddit | 29 | 帖子、用户、Subreddit |
| 🧵 maxhub-threads | Threads | 12 | 帖子、用户 |
| 🍋 maxhub-lemon8 | Lemon8 | 15 | 内容、用户、发现 |

### 💼 职场 & 工具

| Skill | 平台 | 端点 | 核心能力 |
| --- | --- | --- | --- |
| 💼 maxhub-linkedin | LinkedIn | 9 | 用户、公司、职位、内容 |

***

<a id="compliance"></a>

### `> compliance` // 法律合规

> **使用本项目前，请务必阅读以下文件：**

| 文档 | 说明 |
| --- | --- |
| 📋 [DATA_USAGE_POLICY.md](./DATA_USAGE_POLICY.md) | 数据使用政策：合法/禁止场景、平台 ToS 冲突提示、PIPL/GDPR 合规指引 |
| ✅ [COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md) | 合规审查清单：使用前必检的合法性、数据保护、平台授权检查项 |

**关键提示**：

- 本项目通过第三方数据服务（MaxHub API）获取平台数据，**未获得各平台官方授权**
- 所有合规责任由使用者自行承担，使用前请完成合规审查清单
- 抖音/TikTok 的高风险端点（刷量操控、反爬绕过、会话伪造等）已从本项目中**移除**
- LinkedIn、微信、Instagram/Meta 为**高风险平台**，存在显著法律风险

***

<a id="structure"></a>

### `> structure` // 项目结构

```
maxhub-api-skills/
├── README.md                   # 本文件
├── LICENSE                     # MIT-0
├── DATA_USAGE_POLICY.md        # 数据使用政策
├── COMPLIANCE_CHECKLIST.md     # 合规审查清单
│
├── maxhub-bilibili/            # 每个平台一个独立 Skill
│   ├── SKILL.md                #   技能入口：路由表、交互流程
│   ├── README.md               #   英文文档
│   ├── README_CN.md            #   中文文档
│   ├── DATA_USAGE_POLICY.md    #   平台专属数据使用政策
│   ├── _meta.json              #   发布元数据
│   └── references/             #   按需加载的 API 引用
│       ├── api-video.md
│       ├── api-user.md
│       ├── api-search.md
│       └── param-mappings.md
│
├── maxhub-douyin/
│   └── ...                     # 同上结构
│
└── maxhub-zhihu/
    └── ...
```

### 🎨 设计原则

- **渐进式披露** — Agent 只加载当前任务需要的引用文件，避免上下文污染
- **语义路由** — 文件名即语义（api-video.md = 视频接口），无需全文扫描
- **链式引导** — 常见多步操作（如「搜用户 → 查作品 → 分析评论」）已文档化

***

<a id="development"></a>

### `> dev` // 开发

### 新增 Skill

```bash
# 1. 复制现有 Skill 作为模板
cp -r maxhub-bilibili maxhub-new-platform

# 2. 编辑 SKILL.md（frontmatter + 路由表）
# 3. 添加 references/ 下的 API 引用文件
# 4. 更新 _meta.json 版本号
# 5. 提交 PR
```

### 文件规范

| 文件 | 必需 | 说明 |
| --- | --- | --- |
| SKILL.md | ✅ | 技能入口，含 frontmatter、路由表、交互协议 |
| _meta.json | ✅ | 发布元数据（ownerId, slug, version） |
| README.md | ✅ | 英文说明 |
| README_CN.md | ✅ | 中文说明 |
| references/param-mappings.md | ✅ | 参数映射规则 |
| references/api-*.md | ✅ | 按功能分类的 API 引用 |

***

<a id="contributing"></a>

### `> contribute` // 贡献

欢迎提交 Issue 和 Pull Request。

- 📖 **贡献指南**：遵循现有 Skill 目录结构，确保 SKILL.md frontmatter 完整

<a id="license"></a>

### `> license` // 许可

MIT-0 © 2026 MaxHub API

***

<p align="center"><a href="https://star-history.com/#XieWxx/maxhub-api-skills&Date"><img src="https://api.star-history.com/svg?repos=XieWxx/maxhub-api-skills&type=Date" width="600"/></a></p>

<p align="center">
  Made with ❤️ by MaxHub Team · Powered by <a href="https://www.aconfig.cn">aconfig.cn</a>
</p>
