<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2563eb,50:7c3aed,100:0f766e&height=190&section=header&text=MaxHub%20API%20Skills&fontSize=42&fontColor=ffffff&fontAlignY=36&desc=%E8%AE%A9%20AI%20Agent%20%E7%9B%B4%E6%8E%A5%E6%9F%A5%E8%AF%A2%E4%B8%BB%E6%B5%81%E5%B9%B3%E5%8F%B0%E6%95%B0%E6%8D%AE&descAlignY=56&descSize=16" width="100%" alt="MaxHub API Skills" />

<img src="https://readme-typing-svg.demolab.com?font=Noto+Sans+SC&weight=600&size=20&duration=2600&pause=900&color=2563EB&center=true&vCenter=true&width=720&height=36&lines=49+%E4%B8%AA+Skill+%C2%B7+47+%E4%B8%AA%E5%B9%B3%E5%8F%B0+%C2%B7+619+%E4%B8%AA+V2+%E6%A0%87%E5%87%86%E6%8E%A5%E5%8F%A3;Skill+%2B+MCP+%2B+HTTP+API%EF%BC%8C%E4%B8%89%E7%A7%8D%E7%94%A8%E6%B3%95%E4%BB%BB%E9%80%89;%E8%96%84%E5%A3%B3%E5%8A%A8%E6%80%81%E5%8F%91%E7%8E%B0%EF%BC%8C%E6%96%B0%E5%A2%9E%E6%8E%A5%E5%8F%A3%E8%87%AA%E5%8A%A8%E7%94%9F%E6%95%88" alt="49 个 Skill · 47 个平台 · 619 个 V2 标准接口" />

**让 AI Agent 直接查询小红书、抖音、TikTok、B 站等主流平台数据**

[![官网](https://img.shields.io/badge/%E5%AE%98%E7%BD%91-aconfig.cn-2563eb?style=flat-square)](https://www.aconfig.cn)
[![MCP](https://img.shields.io/badge/MCP-Streamable%20HTTP-7c3aed?style=flat-square)](https://www.aconfig.cn/mcp)
[![SkillHub](https://img.shields.io/badge/SkillHub-%E4%BD%9C%E8%80%85%E4%B8%BB%E9%A1%B5-f97316?style=flat-square)](https://skillhub.cn/user/user_2a9d366c)
[![接口文档](https://img.shields.io/badge/%E6%8E%A5%E5%8F%A3%E6%96%87%E6%A1%A3-docs.aconfig.cn-0f766e?style=flat-square)](https://docs.aconfig.cn)
[![Stars](https://img.shields.io/github/stars/XieWxx/maxhub-api-skills?style=flat-square&color=2563eb&label=Stars)](https://github.com/XieWxx/maxhub-api-skills/stargazers)
[![Forks](https://img.shields.io/github/forks/XieWxx/maxhub-api-skills?style=flat-square&color=7c3aed&label=Forks)](https://github.com/XieWxx/maxhub-api-skills/forks)
[![Last commit](https://img.shields.io/github/last-commit/XieWxx/maxhub-api-skills/main?style=flat-square&color=0f766e&label=Last%20commit)](https://github.com/XieWxx/maxhub-api-skills/commits/main)

[官网](https://www.aconfig.cn) · [MCP 接入](https://www.aconfig.cn/mcp) · [SkillHub](https://skillhub.cn/user/user_2a9d366c) · [接口文档](https://docs.aconfig.cn) · [平台表](#-平台与-skill-清单) · [文档索引](#-文档索引) · [FAQ](#-faq)

</div>

---

## ✨ 项目亮点

| 亮点 | 说明 |
| --- | --- |
| 🧩 **Skill 开箱即用** | 统一总入口与各平台专用 Skill 并存：只装总入口即可覆盖全平台，也可按需只装单个平台。 |
| 🔌 **MCP 原生接入** | 通过 `https://www.aconfig.cn/mcp` 接入 Claude Desktop、Cursor、Codex、OpenClaw、Windsurf 等 MCP 客户端。 |
| 🔎 **薄壳动态发现** | Skill 内不硬编码静态接口路径；接口路径、参数与单价在运行时通过 MCP 或公开目录实时发现，服务端新增接口后无需更新本地 Skill。 |
| 🆓 **免 Key 先探索** | 不填 `x-api-key` 也可调用 `maxhub_list_endpoints` 浏览接口目录，或直接访问公开 HTTP 目录。 |
| 🌐 **多平台一站式** | 覆盖社媒、影视短剧、国内外电商、应用商店、商业与金融等分类，完整清单见下方平台表。 |

> [!NOTE]
> 平台、Skill 与接口数量会随服务端持续扩展而变化。本文数量为当前 `main` 分支收录情况（49 个 Skill、47 个平台、619 个 V2 标准接口）；最新全量目录请以 [官网](https://www.aconfig.cn)、MCP 的 `maxhub_list_endpoints` 或公开目录接口为准。价格不在本文写死，请以运行时发现结果与官网控制台为准；SkillHub 上架数量以 [SkillHub 作者主页](https://skillhub.cn/user/user_2a9d366c) 实时显示为准。

## 🚀 快速开始：30 秒接入 MaxHub MCP（推荐）

在 Claude Desktop、Cursor、Codex、OpenClaw、Windsurf 等客户端的 MCP 配置中加入：

```json
{
  "mcpServers": {
    "maxhub": {
      "url": "https://www.aconfig.cn/mcp",
      "headers": {
        "x-api-key": "mh_sk_你的密钥"
      }
    }
  }
}
```

- **免 Key 发现**：不填 `x-api-key` 也可直接调用 `maxhub_list_endpoints` 浏览全部接口目录。
- **获取密钥**：前往 [MaxHub 控制台](https://www.aconfig.cn) 注册并创建 `mh_sk_xxx`（新用户赠体验积分）。
- **HTTP 公开目录（无 MCP 环境）**：
  - 全站平台概览：`GET https://www.aconfig.cn/api/maxhub/v2/catalog/platforms`
  - 紧凑接口检索：`GET https://www.aconfig.cn/api/maxhub/v2/catalog?platform=douyin&keyword=评论`
  - 接口文档站：[docs.aconfig.cn](https://docs.aconfig.cn)

## 🛠️ 三种用法，怎么选？

| 用法 | 适合场景 | 入口 |
| --- | --- | --- |
| **① Skill** | 在支持 Skill 的 AI Agent 中按平台能力直接提问、检索与分析 | 本仓库各 `maxhub-*-search` 目录，或 [SkillHub 作者主页](https://skillhub.cn/user/user_2a9d366c) |
| **② MCP（推荐）** | 在 MCP 客户端中动态发现并调用全部接口，新增接口自动生效 | `https://www.aconfig.cn/mcp`，配置见上方「快速开始」 |
| **③ HTTP API** | 在自己的程序、脚本或后端服务中直接集成 | [接口文档](https://docs.aconfig.cn) 与公开目录 `GET /api/maxhub/v2/catalog` |

### ① Skill 用法

- **只装一个**：安装 [`maxhub-social-data`](maxhub-social-data) 统一总入口，即可动态调用全站接口。
- **按平台装**：从下方平台表中选择对应目录，只引入需要的平台能力。
- **从 SkillHub 获取**：前往 [SkillHub 作者主页](https://skillhub.cn/user/user_2a9d366c) 查看已上架的 Skill。

### ② MCP 用法

复制上方配置并填入密钥即可；不填密钥也能先用 `maxhub_list_endpoints` 浏览目录，再按发现的路径与参数调用。

### ③ HTTP API 用法

先用公开目录检索平台与接口，再按 [接口文档](https://docs.aconfig.cn) 在自己的程序中发起调用。

## 🏗️ 架构与版本说明

`main` 分支为 **V2 薄壳动态发现架构**：Skill 内不再硬编码任何 `/api/v1/*` 静态路径，所有接口路径、参数与单价均在运行时通过 **MaxHub MCP**（`maxhub_list_endpoints`）或免费公开目录（`GET /api/maxhub/v2/catalog`）实时发现，服务端持续扩展新接口后 **无需更新本地 Skill 即可自动生效**。

如需查看早期的静态白名单架构（含 19 个静态白名单 Skill），请切换至归档分支 [`legacy/v1-static-skills`](https://github.com/XieWxx/maxhub-api-skills/tree/legacy/v1-static-skills) 或标签 `archive-v1.0.2-legacy`。

---

## 📋 平台与 Skill 清单

当前 `main` 分支收录 **49 个 V2 薄壳 Skill**（47 个平台 1:1 覆盖 + 1 个统一总入口 + 1 个全网搜索）。

### 统一总入口（1）

| Skill 目录 | 适用平台 | 说明 |
| --- | --- | --- |
| [maxhub-social-data](maxhub-social-data) | **全平台总入口** | 只装 1 个 Skill 即可动态调用全站接口（社媒 + 影视短剧 + 国内外电商 + 应用商店 + 商业与金融） |

### 社媒图文（17）

| Skill 目录 | 适用平台 | 说明 |
| --- | --- | --- |
| [maxhub-xiaohongshu-search](maxhub-xiaohongshu-search) | 小红书 | 笔记/达人/评论/热搜，支持关键词、标签与以图搜图 |
| [maxhub-weibo-search](maxhub-weibo-search) | 微博 | 实时热搜榜、用户微博流、转发/评论链与超话讨论 |
| [maxhub-zhihu-search](maxhub-zhihu-search) | 知乎 | 问题/回答/专栏文章、热榜、盐选与答主画像 |
| [maxhub-wechat-mp-search](maxhub-wechat-mp-search) | 微信公众号 | 公众号文章搜索、阅读/点赞/在看与账号画像 |
| [maxhub-toutiao-search](maxhub-toutiao-search) | 今日头条 | 头条热榜、图文/微头条/问答与作者主页 |
| [maxhub-twitter-search](maxhub-twitter-search) | X / Twitter | 推文/用户/趋势、粉丝关系与 Spaces 音频 |
| [maxhub-instagram-search](maxhub-instagram-search) | Instagram | 帖子/Reels/Story、用户画像与话题标签 |
| [maxhub-threads-search](maxhub-threads-search) | Threads | 帖子/回复链、用户画像与趋势话题 |
| [maxhub-facebook-search](maxhub-facebook-search) | Facebook | 公开帖子/主页/Reels 与广告资料库 |
| [maxhub-reddit-search](maxhub-reddit-search) | Reddit | Subreddit 热帖、评论树与用户发帖史 |
| [maxhub-linkedin-search](maxhub-linkedin-search) | LinkedIn | 职场人物/公司/职位与行业动态 |
| [maxhub-pinterest-search](maxhub-pinterest-search) | Pinterest | Pins/Boards 视觉灵感与以图搜图 |
| [maxhub-lemon8-search](maxhub-lemon8-search) | Lemon8 | 生活方式图文、话题与创作者主页 |
| [maxhub-douban-search](maxhub-douban-search) | 豆瓣 | 书影音条目、评分短评/长评与小组讨论 |
| [maxhub-tieba-search](maxhub-tieba-search) | 百度贴吧 | 贴吧帖子、楼层回复与吧内热帖 |
| [maxhub-sspai-search](maxhub-sspai-search) | 少数派 | 少数派文章、Matrix 社区与作者主页 |
| [maxhub-36kr-search](maxhub-36kr-search) | 36氪 | 创投快讯、深度报道与项目库 |

### 短视频与直播（5）

| Skill 目录 | 适用平台 | 说明 |
| --- | --- | --- |
| [maxhub-douyin-search](maxhub-douyin-search) | 抖音 | 视频/达人/评论/直播间/热榜，支持关键词与话题 |
| [maxhub-tiktok-search](maxhub-tiktok-search) | TikTok | 视频/达人/评论/直播/Shop 带货与热榜 |
| [maxhub-kuaishou-search](maxhub-kuaishou-search) | 快手 | 短视频/直播/达人/评论与同城热榜 |
| [maxhub-bilibili-search](maxhub-bilibili-search) | B站 | 视频/UP主/弹幕/评论/番剧与排行榜 |
| [maxhub-youtube-search](maxhub-youtube-search) | YouTube | 视频/频道/Shorts/评论与字幕 |

### 影视短剧（2）

| Skill 目录 | 适用平台 | 说明 |
| --- | --- | --- |
| [maxhub-hongguo-search](maxhub-hongguo-search) | 红果短剧 | 短剧剧目、榜单、演员与播放数据 |
| [maxhub-maoyan-search](maxhub-maoyan-search) | 猫眼 | 电影票房、排片、影院与观众评分 |

### 电商与二手（11）

| Skill 目录 | 适用平台 | 说明 |
| --- | --- | --- |
| [maxhub-taobao-search](maxhub-taobao-search) | 淘宝/天猫 | 商品搜索、详情、评价与店铺数据 |
| [maxhub-jd-search](maxhub-jd-search) | 京东 | 商品搜索、价格、评价与店铺数据 |
| [maxhub-1688-search](maxhub-1688-search) | 1688 | 关键词找货、以图搜同款、批发价梯与商品详情 |
| [maxhub-xianyu-search](maxhub-xianyu-search) | 闲鱼 | 二手行情搜索、单品详情与卖家在售清单 |
| [maxhub-dewu-search](maxhub-dewu-search) | 得物 | 球鞋/潮牌/潮玩二级市场价格概要 |
| [maxhub-aliexpress-search](maxhub-aliexpress-search) | 速卖通 | 跨境商品搜索、SKU 变体价格与海外买家评价 |
| [maxhub-ebay-search](maxhub-ebay-search) | eBay | 在售与已售成交记录对比、商品详情与卖家店铺 |
| [maxhub-walmart-search](maxhub-walmart-search) | Walmart | 北美商超商品搜索、详情与第三方卖家清单 |
| [maxhub-etsy-search](maxhub-etsy-search) | Etsy | 手作与 POD 定制商品搜索、详情与独立设计师店铺 |
| [maxhub-temu-search](maxhub-temu-search) | Temu | 跨境爆品搜索与商品概况调研 |
| [maxhub-google-shopping-search](maxhub-google-shopping-search) | Google 购物 | 全球独立站与大平台商品比价检索 |

### 应用商店与开发者（4）

| Skill 目录 | 适用平台 | 说明 |
| --- | --- | --- |
| [maxhub-github-search](maxhub-github-search) | GitHub | 开源 Trending 热榜、仓库详情、贡献者与 Issue/PR |
| [maxhub-google-play-search](maxhub-google-play-search) | Google Play | 安卓应用/游戏检索、评价与 ASO 关键词分析 |
| [maxhub-app-store-search](maxhub-app-store-search) | App Store | iOS 应用检索、用户评价与 ASO 关键词排名 |
| [maxhub-producthunt-search](maxhub-producthunt-search) | Product Hunt | 每日科技新品热榜、产品详情与 Maker 讨论 |

### 搜索、商业与金融行情（9）

| Skill 目录 | 适用平台 | 说明 |
| --- | --- | --- |
| [maxhub-yahoo-finance-search](maxhub-yahoo-finance-search) | Yahoo Finance | 美股/港股行情、财报 EPS、分析师评级与期权链 |
| [maxhub-crypto-market-search](maxhub-crypto-market-search) | 加密行情 | 代币实时价格、市值排行、历史走势与解锁日历 |
| [maxhub-crypto-news-search](maxhub-crypto-news-search) | 加密资讯 | 加密与 Web3 行业实时资讯流与热点检索 |
| [maxhub-company-data-search](maxhub-company-data-search) | 商业情报 | 全球企业与品牌检索、域名一键补全公司画像 |
| [maxhub-similarweb-search](maxhub-similarweb-search) | SimilarWeb | 网站流量概况、受众地域画像与竞品域名分析 |
| [maxhub-google-trends-search](maxhub-google-trends-search) | Google 趋势 | 全球及分国家关键词搜索热度时间序列 |
| [maxhub-google-news-search](maxhub-google-news-search) | Google 新闻 | 全球主流媒体新闻报道与品牌舆情追踪 |
| [maxhub-google-ads-search](maxhub-google-ads-search) | Google 广告透明度 | 按域名/品牌检索竞品公开投放素材 |
| [maxhub-web-search](maxhub-web-search) | 全网网页搜索 | 实时公开网页检索与跨平台事实核查 |

---

## 📚 文档索引

| 文档 | 说明 |
| --- | --- |
| [接口文档站](https://docs.aconfig.cn) | 完整接口说明（以官网文档为准） |
| [官网 / 控制台](https://www.aconfig.cn) | 注册、创建 `mh_sk_xxx` 密钥与用量管理 |
| [SkillHub 作者主页](https://skillhub.cn/user/user_2a9d366c) | 已上架 Skill 列表（数量以页面实时显示为准） |
| [docs/ 平台数据采集指南](docs) | 各平台数据采集回答型文章，见下方 |
| [社媒数据API选型指南](docs/social-media-data-api-guide.md) | 中英双语选型指南 |

**平台数据采集指南**（`docs/`）：

[小红书](docs/xiaohongshu-data-collection.md) · [抖音](docs/douyin-data-collection.md) · [TikTok](docs/tiktok-data-collection.md) · [B站](docs/bilibili-data-collection.md) · [快手](docs/kuaishou-data-collection.md) · [微博](docs/weibo-data-collection.md) · [知乎](docs/zhihu-data-collection.md) · [微信公众号](docs/wechat-mp-data-collection.md) · [视频号](docs/wechat-channels-data-collection.md) · [今日头条](docs/toutiao-data-collection.md) · [西瓜视频](docs/xigua-video-data-collection.md) · [皮皮虾](docs/pipixia-data-collection.md) · [X / Twitter](docs/twitter-x-data-collection.md) · [Instagram](docs/instagram-data-collection.md) · [Threads](docs/threads-data-collection.md) · [YouTube](docs/youtube-data-collection.md) · [Reddit](docs/reddit-data-collection.md) · [LinkedIn](docs/linkedin-data-collection.md) · [Lemon8](docs/lemon8-data-collection.md)

## ❓ FAQ

<details>
<summary><b>没有 API Key 能先试用吗？</b></summary>

可以先免 Key 探索：不填 `x-api-key` 也可调用 MCP 的 `maxhub_list_endpoints` 浏览接口目录，或访问公开目录 `GET https://www.aconfig.cn/api/maxhub/v2/catalog/platforms`。正式调用前请在 [官网控制台](https://www.aconfig.cn) 创建 `mh_sk_xxx` 密钥。
</details>

<details>
<summary><b>Skill、MCP、HTTP API 应该选哪个？</b></summary>

在 AI Agent 里直接用选 Skill；在 MCP 客户端里动态发现全部接口选 MCP（推荐）；在自己的程序里集成选 HTTP API。三种方式共用同一套接口目录。
</details>

<details>
<summary><b>只装统一总入口和装单个平台 Skill 有什么区别？</b></summary>

统一总入口 [`maxhub-social-data`](maxhub-social-data) 覆盖全平台；单个平台 Skill 只引入该平台能力，上下文更聚焦。两者均为薄壳动态发现架构。
</details>

<details>
<summary><b>服务端新增接口后，需要更新本地 Skill 吗？</b></summary>

不需要。接口路径、参数与单价在运行时通过 MCP 或公开目录实时发现，新增接口自动生效。
</details>

<details>
<summary><b>价格在哪里看？</b></summary>

本文不写死价格。请以运行时发现结果（MCP / 公开目录返回的单价）与 [官网控制台](https://www.aconfig.cn) 显示为准。
</details>

<details>
<summary><b>旧版静态白名单 Skill 还能用吗？</b></summary>

早期静态白名单架构已归档至分支 [`legacy/v1-static-skills`](https://github.com/XieWxx/maxhub-api-skills/tree/legacy/v1-static-skills) 与标签 `archive-v1.0.2-legacy`，新接入建议使用 `main` 分支的 V2 薄壳架构。
</details>

---

## 🧪 本地校验与打包

```bash
python3 scripts/sync_skills.py
python3 scripts/validate.py --strict
python3 -B -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/build_upload.py
python3 scripts/build_codex.py
```

## ⭐ Star 历史与贡献者

<div align="center">

<a href="https://star-history.com/#XieWxx/maxhub-api-skills&Date">
  <img src="https://api.star-history.com/svg?repos=XieWxx/maxhub-api-skills&type=Date" width="640" alt="Star History Chart" />
</a>

<br />

<a href="https://github.com/XieWxx/maxhub-api-skills/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=XieWxx/maxhub-api-skills" alt="Contributors" />
</a>

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f766e,50:7c3aed,100:2563eb&height=110&section=footer" width="100%" alt="" />
