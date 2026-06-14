# 废弃 API 接口路径统计

> 统计时间：2026-05-23
> 数据来源：
> 1. TikHub 官方 llms.txt 中明确标记 `[已弃用/Deprecated]` 或 `即将弃用` 的接口
> 2. 本地 OpenAPI yaml 中 `deprecated: true` 标记的接口
> 3. 官方小红书迁移公告中即将下架的旧版分类

## 📊 总览

| 指标 | 数值 |
|------|------|
| 平台数 | 12 |
| 废弃接口总数 | 63 |
| 已从本地文档删除 | ✅ 全部 |
| 已从飞书仓库删除 | ✅ 全部 |

### Douyin-App-V3-API（7 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | 获取指定关键词的综合搜索结果（弃用） | `https://www.aconfig.cn/api/v1/douyin/app/v3/fetch_general_search_result` | `GET` |
| 2 | 获取指定关键词的视频搜索结果（弃用） | `https://www.aconfig.cn/api/v1/douyin/app/v3/fetch_video_search_result` | `GET` |
| 3 | 获取指定关键词的用户搜索结果（弃用） | `https://www.aconfig.cn/api/v1/douyin/app/v3/fetch_user_search_result` | `GET` |
| 4 | 获取指定关键词的直播搜索结果（弃用） | `https://www.aconfig.cn/api/v1/douyin/app/v3/fetch_live_search_result` | `GET` |
| 5 | 获取指定关键词的音乐搜索结果（弃用） | `https://www.aconfig.cn/api/v1/douyin/app/v3/fetch_music_search_result` | `GET` |
| 6 | 获取指定关键词的话题搜索结果（弃用） | `https://www.aconfig.cn/api/v1/douyin/app/v3/fetch_hashtag_search_result` | `GET` |
| 7 | 获取用户关注列表（弃用） | `https://www.aconfig.cn/api/v1/douyin/app/v3/fetch_user_following_list` | `GET` |

### Douyin-Web-API（2 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | 获取指定关键词的用户搜索结果 V3 (已弃用) | `https://www.aconfig.cn/api/v1/douyin/web/fetch_user_search_result_v3` | `GET` |
| 2 | 通过room_id获取指定用户的直播流数据 V1 (已弃用) | `https://www.aconfig.cn/api/v1/douyin/web/fetch_user_live_videos_by_room_id` | `GET` |

### Instagram-V3-API（1 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | 搜索地点（已弃用） | `https://www.aconfig.cn/api/v1/instagram/v3/search_places` | `GET` |

### Sora2-API（3 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | [已弃用] 文本/图片生成视频 | `https://www.aconfig.cn/api/v1/sora2/create_video` | `POST` |
| 2 | [已弃用] 查询任务状态 | `https://www.aconfig.cn/api/v1/sora2/get_task_status` | `GET` |
| 3 | [已弃用] 获取任务生成的作品详情（无水印版本） | `https://www.aconfig.cn/api/v1/sora2/get_task_detail` | `GET` |

### TikTok-App-V3-API（1 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | 获取商品详情数据（即将弃用） | `https://www.aconfig.cn/api/v1/tiktok/app/v3/fetch_product_detail` | `GET` |

### TikTok-Interaction-API（7 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | 关注（已弃用） | `https://www.aconfig.cn/api/v1/tiktok/interaction/follow` | `POST` |
| 2 | 发送评论（已弃用） | `https://www.aconfig.cn/api/v1/tiktok/interaction/post_comment` | `POST` |
| 3 | 回复评论（已弃用） | `https://www.aconfig.cn/api/v1/tiktok/interaction/reply_comment` | `POST` |
| 4 | 收藏（已弃用） | `https://www.aconfig.cn/api/v1/tiktok/interaction/collect` | `POST` |
| 5 | 点赞（已弃用） | `https://www.aconfig.cn/api/v1/tiktok/interaction/like` | `POST` |
| 6 | 申请使用TikTok交互API权限（已弃用） | `https://www.aconfig.cn/api/v1/tiktok/interaction/apply` | `POST` |
| 7 | 转发（已弃用） | `https://www.aconfig.cn/api/v1/tiktok/interaction/forward` | `POST` |

### TikTok-Web-API（4 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | 获取SSO登录二维码（已弃用） | `https://www.aconfig.cn/api/v1/tiktok/web/fetch_sso_login_qrcode` | `GET` |
| 2 | 获取SSO登录状态（已弃用） | `https://www.aconfig.cn/api/v1/tiktok/web/fetch_sso_login_status` | `GET` |
| 3 | 获取每日热门内容作品数据（已弃用） | `https://www.aconfig.cn/api/v1/tiktok/web/fetch_trending_post` | `GET` |
| 4 | 认证SSO登录（已弃用） | `https://www.aconfig.cn/api/v1/tiktok/web/fetch_sso_login_auth` | `POST` |

### Twitter-Web-API（1 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | 获取用户高光推文（已弃用） | `https://www.aconfig.cn/api/v1/twitter/web/fetch_user_highlights_tweets` | `GET` |

### Xiaohongshu-App-API（13 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | 获取笔记信息 V1 | `https://www.aconfig.cn/api/v1/xiaohongshu/app/get_note_info` | `GET` |
| 2 | 获取笔记评论 | `https://www.aconfig.cn/api/v1/xiaohongshu/app/get_note_comments` | `GET` |
| 3 | 获取子评论 | `https://www.aconfig.cn/api/v1/xiaohongshu/app/get_sub_comments` | `GET` |
| 4 | [已弃用] 根据话题标签获取作品 | `https://www.aconfig.cn/api/v1/xiaohongshu/app/get_notes_by_topic` | `GET` |
| 5 | 搜索笔记 | `https://www.aconfig.cn/api/v1/xiaohongshu/app/search_notes` | `GET` |
| 6 | 获取用户信息 | `https://www.aconfig.cn/api/v1/xiaohongshu/app/get_user_info` | `GET` |
| 7 | 获取用户作品列表 | `https://www.aconfig.cn/api/v1/xiaohongshu/app/get_user_notes` | `GET` |
| 8 | 提取分享链接信息 | `https://www.aconfig.cn/api/v1/xiaohongshu/app/extract_share_info` | `GET` |
| 9 | 获取笔记信息 V2 (蒲公英商家后台) | `https://www.aconfig.cn/api/v1/xiaohongshu/app/get_note_info_v2` | `GET` |
| 10 | 从分享链接中提取用户ID和xsec_token | `https://www.aconfig.cn/api/v1/xiaohongshu/app/get_user_id_and_xsec_token` | `GET` |
| 11 | 获取商品详情 | `https://www.aconfig.cn/api/v1/xiaohongshu/app/get_product_detail` | `GET` |
| 12 | 搜索商品 | `https://www.aconfig.cn/api/v1/xiaohongshu/app/search_products` | `GET` |
| 13 | 根据话题标签获取作品 | `https://www.aconfig.cn/api/v1/xiaohongshu/app/get_topic_notes` | `GET` |

### Xiaohongshu-Web-API（15 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | 获取用户信息 V1 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/get_user_info` | `GET` |
| 2 | 搜索笔记 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/search_notes` | `GET` |
| 3 | 获取笔记评论 V1 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/get_note_comments` | `GET` |
| 4 | 获取笔记评论回复 V1 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/get_note_comment_replies` | `GET` |
| 5 | 搜索用户 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/search_users` | `GET` |
| 6 | 获取游客Cookie | `https://www.aconfig.cn/api/v1/xiaohongshu/web/get_visitor_cookie` | `GET` |
| 7 | 获取用户的笔记 V2 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/get_user_notes_v2` | `GET` |
| 8 | 小红书Web签名 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/sign` | `POST` |
| 9 | 获取笔记信息 V4 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/get_note_info_v4` | `GET` |
| 10 | 获取笔记信息 V5 (自带Cookie) | `https://www.aconfig.cn/api/v1/xiaohongshu/web/get_note_info_v5` | `POST` |
| 11 | 获取首页推荐 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/get_home_recommend` | `POST` |
| 12 | 通过分享链接获取小红书的Note ID 和 xsec_token | `https://www.aconfig.cn/api/v1/xiaohongshu/web/get_note_id_and_xsec_token` | `GET` |
| 13 | 获取小红书商品信息 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/get_product_info` | `GET` |
| 14 | 获取笔记信息 V7 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/get_note_info_v7` | `GET` |
| 15 | 搜索笔记 V3 | `https://www.aconfig.cn/api/v1/xiaohongshu/web/search_notes_v3` | `GET` |

### Xiaohongshu-Web-V2-API（1 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | 获取单一笔记和推荐笔记 V1 (已弃用) | `https://www.aconfig.cn/api/v1/xiaohongshu/web_v2/fetch_feed_notes` | `GET` |

### YouTube-Web-API（8 个）

| # | 接口名 | API 路径 | 方法 |
|---|--------|----------|------|
| 1 | YouTube Shorts短视频搜索（已弃用） | `https://www.aconfig.cn/api/v1/youtube/web/get_shorts_search` | `GET` |
| 2 | 综合搜索（支持过滤条件）（已弃用） | `https://www.aconfig.cn/api/v1/youtube/web/get_general_search` | `GET` |
| 3 | 获取视频二级评论（已弃用） | `https://www.aconfig.cn/api/v1/youtube/web/get_video_comment_replies` | `GET` |
| 4 | 获取视频评论（已弃用） | `https://www.aconfig.cn/api/v1/youtube/web/get_video_comments` | `GET` |
| 5 | 获取视频详情 V3（已弃用） | `https://www.aconfig.cn/api/v1/youtube/web/get_video_info_v3` | `GET` |
| 6 | 获取频道描述信息（已弃用） | `https://www.aconfig.cn/api/v1/youtube/web/get_channel_description` | `GET` |
| 7 | 获取频道视频 V3（已弃用） | `https://www.aconfig.cn/api/v1/youtube/web/get_channel_videos_v3` | `GET` |
| 8 | 获取频道视频 V1（即将过时） | `https://www.aconfig.cn/api/v1/youtube/web/get_channel_videos` | `GET` |

## ✅ 清理状态

- 本地 `docs/` 目录：0 个 `deprecated: true` 接口残留
- 飞书 `feishu_docs/` 目录：0 个「状态：已弃用」段落残留
- 已推送 Gitee：✅ 全部已同步
