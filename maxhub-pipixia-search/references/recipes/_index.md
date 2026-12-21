# Recipe Index / 编排索引


> 先看用户要什么结果、已有何种输入，再按语义选择任务。触发短语是例子，无需逐字命中。多目标可以合并，跳过已完成的步骤。只有缺少关键条件或无法确定目标时才询问。


## Recipe 分类索引

| recipe_id | display_name | trigger_keywords | steps | est_calls | file |
|-----------|-------------|-----------------|-------|-----------|------|
| post_detail_with_comments | 作品详情+评论 | "作品评论" "看看评论" | 2 | 2 | recipes/post.md |
| post_detail_with_statistics | 作品详情+统计 | "作品统计" "数据" "播放量" | 2 | 2 | recipes/post.md |
| home_feed_to_detail | 首页推荐→详情 | "皮皮虾热门" "有什么好看的" | 2 | 2 | recipes/post.md |
| search_to_post_detail | 搜索→作品详情 | "搜索作品" "皮皮虾搜索" | 2 | 2 | recipes/post.md |
| hashtag_detail_with_posts | 话题详情+作品 | "话题作品" "标签作品" | 2 | 2 | recipes/post.md |
| hot_search_board_to_detail | 热搜榜单→详情 | "热搜榜单" "皮皮虾热搜" | 2 | 2 | recipes/post.md |
| user_info_with_posts | 用户信息+作品 | "用户作品" "皮皮虾用户" | 2 | 2 | recipes/user.md |
| user_info_with_social | 用户信息+社交圈 | "用户粉丝" "用户关注" "社交圈" | 3 | 3 | recipes/user.md |


## 🔗 Recipe 串联图谱 (Chain Graph)

> 当 agent 完成一个 recipe 后，可按本表继续调用下游 recipe，形成跨域链路。
> 自动从 recipe 的 Output 字段与下游 Input 字段计算得出，每个源 recipe 取 top-5 最相关下游。
> 下表仅供发现相关任务。先核对目标任务的实际入参，不因图中存在关联就发起调用。不要重复付费查询。

| 已完成 Recipe | 输出字段 | 可继续 Recipe (按相关性排序) | 接力字段 |
|--------------|---------|----------------------------|---------|
| `home_feed_to_detail` (首页推荐→详情) | `cell_id`, `cid` | `search_to_post_detail` (搜索→作品详情) | `cell_id`, `cid` |
| `home_feed_to_detail` (首页推荐→详情) | `cell_id`, `cid` | `post_detail_with_comments` (作品详情+评论) | `cell_id`, `cid` |
| `home_feed_to_detail` (首页推荐→详情) | `cell_id`, `cid` | `post_detail_with_statistics` (作品详情+统计) | `cell_id`, `cid` |
| `post_detail_with_comments` (作品详情+评论) | `cell_id`, `cid` | `search_to_post_detail` (搜索→作品详情) | `cell_id`, `cid` |
| `post_detail_with_comments` (作品详情+评论) | `cell_id`, `cid` | `post_detail_with_statistics` (作品详情+统计) | `cell_id`, `cid` |
| `post_detail_with_comments` (作品详情+评论) | `cell_id`, `cid` | `home_feed_to_detail` (首页推荐→详情) | `cell_id`, `cid` |
| `post_detail_with_statistics` (作品详情+统计) | `cell_id`, `cid` | `search_to_post_detail` (搜索→作品详情) | `cell_id`, `cid` |
| `post_detail_with_statistics` (作品详情+统计) | `cell_id`, `cid` | `post_detail_with_comments` (作品详情+评论) | `cell_id`, `cid` |
| `post_detail_with_statistics` (作品详情+统计) | `cell_id`, `cid` | `home_feed_to_detail` (首页推荐→详情) | `cell_id`, `cid` |
| `search_to_post_detail` (搜索→作品详情) | `cell_id`, `cid` | `post_detail_with_comments` (作品详情+评论) | `cell_id`, `cid` |
| `search_to_post_detail` (搜索→作品详情) | `cell_id`, `cid` | `post_detail_with_statistics` (作品详情+统计) | `cell_id`, `cid` |
| `search_to_post_detail` (搜索→作品详情) | `cell_id`, `cid` | `home_feed_to_detail` (首页推荐→详情) | `cell_id`, `cid` |
| `user_info_with_posts` (用户信息+作品) | `uid`, `user_id` | `user_info_with_social` (用户信息+社交圈) | `uid`, `user_id` |
| `user_info_with_social` (用户信息+社交圈) | `uid`, `user_id` | `user_info_with_posts` (用户信息+作品) | `uid`, `user_id` |

> 🔀 = 跨文件链路 (cross-domain chain)；优先选 🔀 标记的下游 recipe，因为它能扩展 agent 已有的数据视图。

**典型 3 步用法**：
1. 根据用户目标与现有参数选择必要步骤
2. 执行第 1 个 recipe，得到 Output 字段
3. 在本表查 "已完成 Recipe" 列 → 选合适的下游 → 用 "接力字段" 直接传参，无需问用户重复输入

