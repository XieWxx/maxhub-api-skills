# Recipe Index / 编排索引

> 先看用户要什么结果、已有何种输入，再按语义选择任务。触发短语是例子，无需逐字命中。多目标可以合并，跳过已完成的步骤。只有缺少关键条件或无法确定目标时才询问。

> ⚠️ **范围声明**：本 skill 只覆盖微信公众号（MP）与公众号相关搜索；视频号 / 直播 / 合集请改用 `maxhub-wechat-channels-search`。

## Recipe 分类索引

| recipe_id | display_name | trigger_keywords | steps | est_calls | file |
|-----------|-------------|-----------------|-------|-----------|------|
| article_with_stats | 文章详情+互动数据 | "文章数据" "阅读量" "点赞数" | 2 | 2 | recipes/mp.md |
| article_with_comments | 文章+评论 | "文章评论" "看评论" | 2 | 2 | recipes/mp.md |
| comments_with_replies | 评论+回复 | "评论回复" "看回复" | 1–2 | 1–2 | recipes/mp.md |
| article_with_related | 文章+关联文章 | "关联文章" "相关文章" | 2 | 2 | recipes/mp.md |
| article_with_author | 文章+公众号主页 | "文章作者" "哪个号" "谁发的" | 2 | 2 | recipes/mp.md |
| mp_profile_articles | 公众号资料+文章列表 | "公众号历史文章" "历史文章" | 2 | 2 | recipes/mp.md |
| search_to_mp | 搜公众号→看资料 | "搜公众号" "找公众号" | 2 | 2 | recipes/search.md |
| search_to_articles | 搜公众号→看文章 | "搜文章列表" "按公众号名称找文章" | 2 | 2 | recipes/search.md |

### 字段说明
- **recipe_id**：Recipe 唯一标识
- **display_name**：中文名，便于 Agent 理解
- **trigger_keywords**：用户语义命中关键词（Agent 用来识别该 Recipe）
- **steps**：原子步骤数
- **est_calls**：预估 API 调用次数
- **file**：Recipe 详情所在文件

---

## 🔗 Recipe 串联图谱 (Chain Graph)

> 仅在用户需要时继续。复用本次任务相同参数的成功结果，跳过已完成步骤。
> 当 agent 完成一个 recipe 后，可按本表继续调用下游 recipe，形成链式分析。
> 下表仅供发现相关任务。先核对目标任务的实际入参，不因图中存在关联就发起调用。不要重复付费查询。

| 已完成 Recipe | 输出字段 | 可继续 Recipe (按相关性排序) | 接力字段 |
|--------------|---------|----------------------------|---------|
| `search_to_mp` (搜公众号→看资料) | `username` | `mp_profile_articles` (公众号资料+文章列表) | `username` |
| `search_to_articles` (搜公众号→看文章) | `username`, `url` | `mp_profile_articles` (公众号资料+文章列表) / `article_with_stats` (文章详情+互动数据) | `username`, `url` |
| `mp_profile_articles` (公众号资料+文章列表) | `url` | `article_with_comments` (文章+评论) | `url` |
| `article_with_author` (文章+公众号主页) | `username` | `mp_profile_articles` (公众号资料+文章列表) | `username` |
| `article_with_comments` (文章+评论) | `url`, `content_id` | `comments_with_replies` (评论+回复) | `url`, `content_id` |
| `article_with_stats` (文章详情+互动数据) | `url` | `article_with_comments` (文章+评论) / `article_with_related` (文章+关联文章) | `url` |
| `article_with_related` (文章+关联文章) | `url` | `article_with_author` (文章+公众号主页) | `url` |

**典型 3 步用法**：
1. 根据用户目标与现有参数选择必要步骤
2. 执行第 1 个 recipe，得到 Output 字段
3. 在本表查"已完成 Recipe"列 → 选合适的下游 → 核对接力字段后传参，无需问用户重复输入
