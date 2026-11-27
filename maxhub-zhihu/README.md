# 知乎数据助手

知乎数据查询 Skill，通过 MaxHub API 接入中文专业问答与知识社区知乎。覆盖问题回答、问题详情、专栏文章、评论/子评论、热榜推荐、视频列表、想法（Pin）、AI 搜索（流式）、用户资料、用户关注/粉丝/文章/收藏/话题/回答/收藏夹/想法/划线、综合搜索+多类目搜索等核心能力，共 **41 个端点**。专注服务知乎内容研究、问答营销、KOL 分析、话题追踪与舆情场景。

- 官网：[https://www.aconfig.cn](https://www.aconfig.cn)
- GitHub 仓库（https://github.com/XieWxx/maxhub-api-skills）：[https://github.com/XieWxx/maxhub-api-skills](https://github.com/XieWxx/maxhub-api-skills)

## 功能

### 专栏与问答全维度
- 专栏文章列表（翻页）
- 文章详情查询
- 专栏推荐/关联
- 关注关系/评论配置
- 问题全部回答（热度/时间排序）
- 问题详情查询（标题/描述/关注数/浏览数）

### 评论双链路
- 主评论列表
- 子评论（盖楼）
- 长尾翻页

### 热榜矩阵
- 全站热榜
- 首页热门推荐流
- 视频热门列表

### 搜索能力
- 文章/用户/话题/专栏/视频/盐选/电子书搜索
- 学者搜索
- 预设/推荐/联想搜索词

### AI 搜索（流式）
- 知乎 AI 搜索（新版）流式结果
- 支持多轮对话（session_id 关联上下文）
- 失败降级到普通文章搜索

> 注：本端点为  真实提供的流式版本（fetch_ai_search_stream），与早期已移除的异步链路不同。

### 想法（Pin）
- 想法详情查询
- 想法评论区
- 配合用户想法列表构建内容矩阵

### 用户全景画像
- 基础资料/签名/认证/统计
- 关注/粉丝列表
- 文章/收藏文章
- 关注专栏/问题/收藏夹/话题
- 用户回答列表（按时间/点赞排序）
- 用户创建的收藏夹
- 用户想法（Pin）列表
- 用户划线列表
- 推荐关注者

## 安装（由 Agent 执行）

对 Agent 说「安装 maxhub-zhihu skill」，Agent 会从 GitHub 拉取并安装到技能目录，无需手动操作。

<details><summary>手动安装（备用）</summary>

```bash
git clone https://github.com/XieWxx/maxhub-api-skills.git
# 本 skill 位于仓库的 maxhub-zhihu/ 目录
```

更新：`cd maxhub-api-skills && git pull`

</details>

## 配置

1. 前往 [www.aconfig.cn](https://www.aconfig.cn) 注册并获取 API Key
2. 配置环境变量：`export MAXHUB_API_KEY="<你的-key>"`

## 使用示例

直接用自然语言与 AI 对话即可：

| 分类 | 示例指令 |
|------|----------|
| 热榜 | 帮我看看今天知乎热榜 |
| 问答 | 帮我查这个问题下的高赞回答 |
| 用户 | 帮我分析这个知乎大 V 的关注领域 |
| 搜索 | 帮我搜索知乎上关于"AI"的优质文章 |
| 专栏 | 帮我查这个专栏的全部文章 |

---

由 [MaxHub API](https://www.aconfig.cn) 提供技术支持
