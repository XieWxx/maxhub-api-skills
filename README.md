# MaxHub API Skills（V2.0 · 薄壳动态发现架构）

> **架构说明**：自 `v2.0.0` 起，`main` 分支全面升级为 **V2 薄壳动态发现架构**——Skill 内不再硬编码任何 `/api/v1/*` 静态路径，所有接口路径、参数与单价均在运行时通过 **MaxHub MCP**（`maxhub_list_endpoints`）或免费公开目录（`GET /api/maxhub/v2/catalog`）实时发现，服务端持续扩展新接口后 **无需更新本地 Skill 即可自动生效**。
>
> 如需查看早期的静态白名单架构（`v1.0.2`，含 19 个静态白名单 Skill），请切换至归档分支 [`legacy/v1-static-skills`](https://github.com/XieWxx/maxhub-api-skills/tree/legacy/v1-static-skills) 或标签 `archive-v1.0.2-legacy`。

---

## 快速开始：30 秒接入 MaxHub MCP（推荐）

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

- **免 Key 发现**：不填 `x-api-key` 也可直接调用 `maxhub_list_endpoints` 浏览全部 7 大分类、47 个平台、619 个 V2 标准接口。
- **获取密钥**：前往 [MaxHub 控制台](https://www.aconfig.cn) 注册并创建 `mh_sk_xxx`（新用户赠体验积分）。
- **HTTP 公开目录（无 MCP 环境）**：
  - 全站平台概览：`GET https://www.aconfig.cn/api/maxhub/v2/catalog/platforms`
  - 紧凑接口检索：`GET https://www.aconfig.cn/api/maxhub/v2/catalog?platform=douyin&keyword=评论`
  - 接口文档站：[docs.aconfig.cn](https://docs.aconfig.cn)

---

## 已收录 49 个 V2 薄壳 Skill（全 47 平台 1:1 覆盖 + 1 个统一总入口）

### 统一总入口（1）

| Skill 目录 | 适用平台 | 说明 |
|---|---|---|
| [maxhub-social-data](maxhub-social-data) | **全 47 平台总入口（7 大分类）** | 只装 1 个 Skill 即可动态调用全站 619 个 V2 标准接口（社媒 + 影视短剧 + 国内外电商 + 应用商店 + 商业与金融） |

### 短视频与直播（5）

| Skill 目录 | 适用平台 | 说明 |
|---|---|---|
| [maxhub-douyin-search](maxhub-douyin-search) | 抖音 | 搜索、短链详情、口播文稿、热榜/热榜历史、星图全维分析、抖音电商 |
| [maxhub-tiktok-search](maxhub-tiktok-search) | TikTok（含 Shop） | 搜索、短链详情、口播文稿、主页建联、广告素材、TikTok Shop 全套 |
| [maxhub-youtube-search](maxhub-youtube-search) | YouTube | 视频/频道搜索、详情、字幕文稿、评论、播放列表与直播 |
| [maxhub-bilibili-search](maxhub-bilibili-search) | B站（Bilibili） | 搜索、b23 短链、分P/播放流/字幕/弹幕、UP 主动态/收藏夹、番剧/游戏评价 |
| [maxhub-kuaishou-search](maxhub-kuaishou-search) | 快手 | 搜索、短链作品详情、评论、博主作品与直播状态 |

### 影视与短剧（2）

| Skill 目录 | 适用平台 | 说明 |
|---|---|---|
| [maxhub-maoyan-search](maxhub-maoyan-search) | 猫眼电影 | 实时/日票房榜、影片逐日票房、即将上映、影院排片票价与影片短评 |
| [maxhub-hongguo-search](maxhub-hongguo-search) | 红果短剧 | 题材分类、新剧排期、分集列表、单集数据、弹幕分布、剧评与二创社区 |

### 图文与社交社区（10）

| Skill 目录 | 适用平台 | 说明 |
|---|---|---|
| [maxhub-xiaohongshu-search](maxhub-xiaohongshu-search) | 小红书 | 搜笔记/博主/商品、免 token 详情、评论/批量评论、蒲公英 |
| [maxhub-weibo-search](maxhub-weibo-search) | 微博 | 热搜榜、综合/用户/话题搜索、博文详情、评论转发、超话 |
| [maxhub-zhihu-search](maxhub-zhihu-search) | 知乎 | 热榜、问题/回答/专栏文章/想法详情与评论、答主专栏 |
| [maxhub-douban-search](maxhub-douban-search) | 豆瓣 | 影视/图书检索、短评、长评与豆瓣小组讨论话题 |
| [maxhub-instagram-search](maxhub-instagram-search) | Instagram | 主页/互动率/账号画像/批量查账号、帖子/Reels/评论翻译、地理打卡 |
| [maxhub-pinterest-search](maxhub-pinterest-search) | Pinterest | 图钉与灵感画板搜索、分区、评论以及 Pinterest 广告库投放素材 |
| [maxhub-twitter-search](maxhub-twitter-search) | Twitter / X | 推文/用户搜索、推文自串(thread)/引用/批量查帖、视频口播文稿 |
| [maxhub-reddit-search](maxhub-reddit-search) | Reddit | 搜帖、AI 痛点调研、全站热帖、社区规则、评论树、视频文稿 |
| [maxhub-threads-search](maxhub-threads-search) | Threads | 推荐流、热门话题、趋势帖、串帖、互动率、粉丝/关注与批量查询 |
| [maxhub-facebook-search](maxhub-facebook-search) | Facebook | Meta 广告库素材、公开主页、群组帖子、视频文稿、活动与市集商品 |

### 即时通讯与职场资讯（5）

| Skill 目录 | 适用平台 | 说明 |
|---|---|---|
| [maxhub-wechat-mp-search](maxhub-wechat-mp-search) | 微信公众号 | 搜文章、详情/阅读点赞统计/评论、微信指数、主体与当日发文 |
| [maxhub-wechat-channels-search](maxhub-wechat-channels-search) | 微信视频号 | 搜视频号作品、详情、评论与博主近期内容 |
| [maxhub-toutiao-search](maxhub-toutiao-search) | 今日头条 | 文章/视频详情、评论与作者内容 |
| [maxhub-telegram-search](maxhub-telegram-search) | Telegram | 公开频道/群组资料、成员列表、历史消息与关键词搜索 |
| [maxhub-linkedin-search](maxhub-linkedin-search) | LinkedIn | 人物/企业/职位搜索、公司主页与员工列表、帖子与评论 |

### 国内与跨境电商（13）

| Skill 目录 | 适用平台 | 说明 |
|---|---|---|
| [maxhub-amazon-search](maxhub-amazon-search) | Amazon | 畅销榜、商品报价与库存、评论、关键词搜索量、反查出单词与竞品共同词 |
| [maxhub-shopee-search](maxhub-shopee-search) | Shopee | 东南亚各站点热搜词、类目、商品规格详情、买家评价与店铺概况 |
| [maxhub-jd-search](maxhub-jd-search) | 京东 | 商品搜索、实时价格、全量 SKU 变体价目、商详图、评价与店铺资料 |
| [maxhub-taobao-search](maxhub-taobao-search) | 淘宝 / 天猫 | 商品搜索、详情、问大家问题列表、买家评价与店铺资料 |
| [maxhub-1688-search](maxhub-1688-search) | 1688 | 关键词找货、以图搜同款源头工厂、批发阶梯价与商品详情 |
| [maxhub-xianyu-search](maxhub-xianyu-search) | 闲鱼 | 二手行情搜索、单品详情与卖家在售宝贝清单 |
| [maxhub-dewu-search](maxhub-dewu-search) | 得物 | 球鞋/潮牌/潮玩实时二级市场价格概要查询 |
| [maxhub-aliexpress-search](maxhub-aliexpress-search) | 速卖通 | 跨境商品搜索、SKU 变体价格、评分汇总与海外买家评价 |
| [maxhub-ebay-search](maxhub-ebay-search) | eBay | 在售与已售成交记录对比、商品详情、评价与卖家店铺 |
| [maxhub-walmart-search](maxhub-walmart-search) | Walmart | 北美商超商品搜索、详情、买家评价与第三方卖家清单 |
| [maxhub-etsy-search](maxhub-etsy-search) | Etsy | 手作与 POD 定制商品搜索、详情、评价与独立设计师店铺 |
| [maxhub-temu-search](maxhub-temu-search) | Temu | 跨境爆品搜索与商品概况调研 |
| [maxhub-google-shopping-search](maxhub-google-shopping-search) | Google 购物 | 全球独立站与大平台商品比价检索 |

### 应用商店与开发者（4）

| Skill 目录 | 适用平台 | 说明 |
|---|---|---|
| [maxhub-github-search](maxhub-github-search) | GitHub | 开源 Trending 热榜、仓库详情、贡献者、Forks、Issue/PR 与评论讨论 |
| [maxhub-google-play-search](maxhub-google-play-search) | Google Play | 安卓应用/游戏/图书检索、评价、竞品与 ASO 关键词排名分析 |
| [maxhub-app-store-search](maxhub-app-store-search) | App Store | iOS 应用检索、用户评价、竞品应用与 ASO 关键词排名反查 |
| [maxhub-producthunt-search](maxhub-producthunt-search) | Product Hunt | 每日科技新品热榜、产品详情、Maker 讨论与用户评价 |

### 搜索、商业与金融行情（9）

| Skill 目录 | 适用平台 | 说明 |
|---|---|---|
| [maxhub-yahoo-finance-search](maxhub-yahoo-finance-search) | Yahoo Finance | 美股/港股行情、财报 EPS、财务指标、分析师评级、机构持仓与期权链 |
| [maxhub-crypto-market-search](maxhub-crypto-market-search) | 加密行情 | 代币实时价格、市值排行、历史走势、代币解锁日历（Tokenomics）与 TGE |
| [maxhub-crypto-news-search](maxhub-crypto-news-search) | 加密资讯 | 加密与 Web3 行业实时资讯流与按币种/事件关键词检索 |
| [maxhub-company-data-search](maxhub-company-data-search) | 商业情报 | 全球企业与品牌检索、域名一键补全公司画像及同行竞品挖掘 |
| [maxhub-similarweb-search](maxhub-similarweb-search) | SimilarWeb | 网站流量概况、受众地域画像与同赛道竞品域名分析 |
| [maxhub-google-trends-search](maxhub-google-trends-search) | Google 趋势 | 全球及分国家关键词搜索热度时间序列走势 |
| [maxhub-google-news-search](maxhub-google-news-search) | Google 新闻 | 全球主流媒体新闻报道与品牌舆情追踪 |
| [maxhub-google-ads-search](maxhub-google-ads-search) | Google 广告透明度 | 按域名/品牌检索竞品在 Google 搜索/展示/YouTube 的公开投放素材 |
| [maxhub-web-search](maxhub-web-search) | 全网网页搜索 | 实时公开网页检索与跨平台事实核查 |

---

## 本地校验与打包

```bash
python3 scripts/sync_skills.py
python3 scripts/validate.py --strict
python3 -B -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/build_upload.py
python3 scripts/build_codex.py
```
