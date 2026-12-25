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

- **免 Key 发现**：不填 `x-api-key` 也可直接调用 `maxhub_list_endpoints` 浏览全部 16 平台 394 个 V2 标准接口。
- **获取密钥**：前往 [MaxHub 控制台](https://www.aconfig.cn) 注册并创建 `mh_sk_xxx`（新用户赠体验积分），完整教程见 [MCP 接入指南](https://www.aconfig.cn/mcp-guide)。
- **HTTP 公开目录（无 MCP 环境）**：
  - 全站平台概览：`GET https://www.aconfig.cn/api/maxhub/v2/catalog/platforms`
  - 紧凑接口检索：`GET https://www.aconfig.cn/api/maxhub/v2/catalog?platform=douyin&keyword=评论`
  - 接口文档站：[docs.aconfig.cn](https://docs.aconfig.cn)

---

## 已收录 18 个 V2 薄壳 Skill（16 平台全覆盖 + 1 个统一总入口）

| Skill 目录 | 适用平台 | 说明 |
|---|---|---|
| [maxhub-social-data](maxhub-social-data) | **全 16 平台总入口** | 只装 1 个 Skill 即可动态调用全站 394 个 V2 标准接口，支持跨平台对比 |
| [maxhub-xiaohongshu-search](maxhub-xiaohongshu-search) | 小红书 | 搜笔记/博主/商品、免 token 详情、评论/批量评论、蒲公英 |
| [maxhub-douyin-search](maxhub-douyin-search) | 抖音 | 搜索、短链详情、口播文稿、热榜/热榜历史、星图全维分析、抖音电商 |
| [maxhub-tiktok-search](maxhub-tiktok-search) | TikTok（含 Shop） | 搜索、短链详情、口播文稿、主页建联、广告素材、TikTok Shop 全套 |
| [maxhub-bilibili-search](maxhub-bilibili-search) | B站（Bilibili） | 搜索、b23 短链、分P/播放流/字幕/弹幕、UP 主动态/收藏夹、番剧/游戏评价 |
| [maxhub-kuaishou-search](maxhub-kuaishou-search) | 快手 | 搜索、短链作品详情、评论、博主作品与直播状态 |
| [maxhub-weibo-search](maxhub-weibo-search) | 微博 | 热搜榜、综合/用户/话题搜索、博文详情、评论转发、超话 |
| [maxhub-zhihu-search](maxhub-zhihu-search) | 知乎 | 热榜、问题/回答/专栏文章/想法详情与评论、答主专栏 |
| [maxhub-youtube-search](maxhub-youtube-search) | YouTube | 视频/频道搜索、详情、字幕文稿、评论、播放列表与直播 |
| [maxhub-instagram-search](maxhub-instagram-search) | Instagram | 主页/互动率/账号画像/批量查账号、帖子/Reels/评论翻译、地理打卡 |
| [maxhub-twitter-search](maxhub-twitter-search) | Twitter / X | 推文/用户搜索、推文自串(thread)/引用/批量查帖、视频口播文稿 |
| [maxhub-reddit-search](maxhub-reddit-search) | Reddit | 搜帖、AI 痛点调研、全站热帖、社区规则、评论树、视频文稿 |
| [maxhub-threads-search](maxhub-threads-search) | Threads | 推荐流、热门话题、趋势帖、串帖、互动率、粉丝/关注与批量查询 |
| [maxhub-linkedin-search](maxhub-linkedin-search) | LinkedIn | 人物/企业/职位搜索、公司主页与员工列表、帖子与评论 |
| [maxhub-wechat-mp-search](maxhub-wechat-mp-search) | 微信公众号 | 搜文章、详情/阅读点赞统计/评论、微信指数、主体与当日发文 |
| [maxhub-wechat-channels-search](maxhub-wechat-channels-search) | 微信视频号 | 搜视频号作品、详情、评论与博主近期内容 |
| [maxhub-toutiao-search](maxhub-toutiao-search) | 今日头条 | 文章/视频详情、评论与作者内容 |
| [maxhub-telegram-search](maxhub-telegram-search) | Telegram | 公开频道/群组资料、成员列表、历史消息与关键词搜索 |

---

## 本地校验与打包

```bash
python3 scripts/sync_skills.py
python3 scripts/validate.py --strict
python3 -B -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/build_upload.py
python3 scripts/build_codex.py
```
