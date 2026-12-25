---
slug: maxhub-social-data
displayName: MaxHub · 全平台社媒、影视电商与商业数据（47 平台总入口）
name: maxhub-social-data
version: 2.0.0
display_name: MaxHub · 全平台社媒、影视电商与商业数据（47 平台总入口）
display_name_en: MaxHub · All-in-One Social, Entertainment, E-Commerce & Market Data (47 Platforms V2)
description_zh: 一站式查询并分析 7 大分类 47 个主流平台的公开数据（短视频与直播、影视与短剧、图文与社交社区、即时通讯与职场资讯、国内与跨境电商、应用商店与开发者、搜索商业与金融行情），自动动态发现最新 V2 接口并支持多步链式分析。
description_en: All-in-one public data across 47 major platforms in 7 categories (short video, film & short drama, social, messaging, e-commerce, app stores, search & finance) with live V2 catalog discovery, short-link expansion, video transcripts, and multi-step workflows.
description: 一站式查询并分析 7 大分类 47 个主流平台的公开数据（短视频与直播、影视与短剧、图文与社交社区、即时通讯与职场资讯、国内与跨境电商、应用商店与开发者、搜索商业与金融行情），自动动态发现最新 V2 接口并支持多步链式分析。仅需改写、创作或分析已提供的内容时无需联网。
license: MIT-0
metadata:
  author: maxhub
  version: 2.0.0
  openclaw:
    capability: read_only
    requires_confirmation:
    - non_idempotent
    emoji: 🌐
    primaryEnv: MAXHUB_API_KEY
    env:
    - name: MAXHUB_API_KEY
      description: MaxHub 直连密钥，仅 HTTP 方式需要，MCP 由客户端鉴权。
      required: false
      sensitive: true
    network:
    - https://www.aconfig.cn
    riskLevel: low
    defaultMode: read_only
    skillClass: maxhub-api-skill
    platform: all
    authType: bearer_env
    dataSource: MaxHub V2 API via https://www.aconfig.cn
    agentUse:
      entrypoint: GUIDE.md 执行入口
      mcpServer: https://www.aconfig.cn/mcp
      catalogUrl: https://www.aconfig.cn/api/maxhub/v2/catalog
      discoveryPolicy: discover_via_mcp_or_v2_catalog_before_calling; never_hardcode_v1_paths
  hermes:
    tags:
    - maxhub
    - social-data
    - 社媒数据
    - 电商选品
    - 小红书
    - 抖音
    - tiktok
    - bilibili
    - youtube
    - instagram
    - twitter
    - reddit
    - facebook
    - pinterest
    - 微信
    - amazon
    - 淘宝
    - 京东
    - 1688
    - app_store
    - github
    - yahoo_finance
    category: data-analysis
    intents:
    - query
    - analyze
    - search
    - chain
    - report
    locale:
    - zh-CN
    - en
---

# MaxHub · 全平台社媒、影视电商与商业数据（47 平台总入口）

一站式查询并分析 **7 大分类、47 个主流平台、619 个 V2 标准接口**的公开数据，通过 MCP 或公开 Catalog 实时动态发现最新接口与参数，服务端持续扩容无需重装本 Skill。

## 47 平台分类速查表

> 调用 `maxhub_list_endpoints(platform="<平台标识>")` 或 `GET https://www.aconfig.cn/api/maxhub/v2/catalog?platform=<平台标识>` 即可实时获取任意平台的全部接口与参数。

| 平台分类 | 覆盖平台（括号内为 `platform` 标识） | 核心场景 |
|---|---|---|
| **短视频与直播**（5） | 抖音(`douyin`)、TikTok(`tiktok`)、YouTube(`youtube`)、B站(`bilibili`)、快手(`kuaishou`) | 搜视频/热榜、短链直传详情、口播文稿(`transcript`)、评论/弹幕、星图商业分析、TikTok Shop & 广告素材 |
| **影视与短剧**（2） | 猫眼(`maoyan`)、红果短剧(`hongguo`) | 实时/每日电影票房、正在热映/即将上映、全国影院排片与短评；红果短剧热榜、短剧详情/分集/弹幕/评论、演员作品、上线日历 |
| **图文与社交社区**（10） | 小红书(`xiaohongshu`)、Instagram(`instagram`)、Twitter/X(`twitter`)、微博(`weibo`)、知乎(`zhihu`)、Reddit(`reddit`)、Threads(`threads`)、Facebook(`facebook`)、Pinterest(`pinterest`)、豆瓣(`douban`) | 搜帖/评论/批量评论、免 token 笔记详情、AI 痛点调研(`painpoint`)、推文自串、KOL 互动率/画像、FB/Pinterest 广告库与画板 |
| **即时通讯与职场资讯**（4） | 微信(`wechat`，含公众号+视频号)、LinkedIn(`linkedin`)、Telegram(`telegram`)、今日头条(`toutiao`) | 公众号文章/统计/评论/微信指数、视频号搜索与评论、LinkedIn 公司/员工/职位、TG 频道/群组历史消息 |
| **国内与跨境电商**（13） | 淘宝(`taobao`)、京东(`jd`)、1688(`alibaba1688`)、闲鱼(`xianyu`)、得物(`dewu`)、Amazon(`amazon`)、Shopee(`shopee`)、速卖通(`aliexpress`)、eBay(`ebay`)、Etsy(`etsy`)、Walmart(`walmart`)、Temu(`temu`)、Google 购物(`google_shopping`) | 商品搜索/详情/SKU/库存/畅销榜、1688 以图搜货、买家评价与差评痛点挖掘、竞品与关键词搜索量 |
| **应用商店与开发者**（4） | App Store(`app_store`)、Google Play(`google_play`)、GitHub(`github`)、Product Hunt(`producthunt`) | 应用详情/榜单/评论/竞品与关键词、GitHub 热门仓库/Issue/贡献者、Product Hunt 热榜与评价 |
| **搜索、商业与金融行情**（9） | SimilarWeb(`similarweb`)、Google 趋势(`google_trends`)、Google 新闻(`google_news`)、Google 广告透明度(`google_ads_transparency`)、网页搜索(`web`)、Yahoo Finance(`yahoo_finance`)、加密行情(`crypto_market`)、加密新闻(`crypto_news`)、企业商业情报(`company_data`) | 网站流量与竞品、搜索趋势与新闻、全网 SERP、美股/财报/K 线、代币行情与排名、公司主体情报 |

## 可以这样问

- 对比小红书、抖音和 B站上关于「AI 编程」的热门内容与评论关注点，做成对比表。
- 把这条抖音分享链接的视频口播文稿扒出来，再看看作者最近 10 条作品的爆款规律。
- 调研 Amazon、淘宝、1688 和 Reddit 上「便携咖啡机」的售价、货源与海外买家差评痛点。
- 查一下 Notion 在 App Store 和 Google Play 的最新用户差评，以及 SimilarWeb 上的网站竞品。

## 接入 MaxHub MCP（直接配置，免跳转）

在 Claude Desktop、Cursor、Codex、OpenClaw、Windsurf 等客户端的 MCP 配置文件中加入：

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

- **获取密钥**：前往 `https://www.aconfig.cn` 注册并创建 API Key（格式 `mh_sk_xxx`，新用户赠体验积分）。
- **免 Key 体验发现**：不填 `headers` 也可先调用 `maxhub_list_endpoints` 免费浏览全部 47 平台 619 个实时接口。
- **HTTP 直连备选**（客户端不支持 MCP 时）：通过环境变量 `MAXHUB_API_KEY` 发送 `Authorization: $MAXHUB_API_KEY` 到 `POST https://www.aconfig.cn/api/maxhub/v2/...`；严禁在聊天中直接粘贴密钥。

## 怎么开始

告诉我关键词、链接、商品或账号，再说说你想了解什么。优先通过已连接的 MaxHub MCP 自动发现最新 V2 接口并执行查询。

默认只查公开内容，不会替你发帖、点赞或私信。查询前，助手须先阅读[使用说明](GUIDE.md)中的执行步骤。
