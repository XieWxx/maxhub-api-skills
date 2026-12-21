# Recipe Index / 编排索引


> 先看用户要什么结果、已有何种输入，再按语义选择任务。触发短语是例子，无需逐字命中。多目标可以合并，跳过已完成的步骤。只有缺少关键条件或无法确定目标时才询问。


## Recipe 分类索引

| recipe_id | display_name | trigger_keywords | steps | est_calls | file |
|-----------|-------------|-----------------|-------|-----------|------|
| share_link_to_post_detail | 分享链接→帖子详情 | "帖子链接" "看看帖子" "Lemon8帖子" | 2 | 2 | recipes/content.md |
| post_detail_with_comments | 帖子详情+评论 | "帖子评论" "看看评论" | 2 | 2 | recipes/content.md |
| search_to_post_detail | 搜索→帖子详情 | "搜索帖子" "Lemon8搜索" | 2 | 2 | recipes/content.md |
| topic_info_with_posts | 话题信息+帖子 | "话题帖子" "hashtag帖子" | 2 | 2 | recipes/content.md |
| share_link_to_user_profile | 分享链接→用户资料 | "用户链接" "看看主页" "Lemon8用户" | 2 | 2 | recipes/user.md |
| user_profile_with_followers | 用户资料+粉丝 | "用户粉丝" "粉丝列表" | 2 | 2 | recipes/user.md |


## 🔗 Recipe 串联图谱 (Chain Graph)

> 当 agent 完成一个 recipe 后，可按本表继续调用下游 recipe，形成跨域链路。
> 自动从 recipe 的 Output 字段与下游 Input 字段计算得出，每个源 recipe 取 top-5 最相关下游。
> 下表仅供发现相关任务。先核对目标任务的实际入参，不因图中存在关联就发起调用。不要重复付费查询。

| 已完成 Recipe | 输出字段 | 可继续 Recipe (按相关性排序) | 接力字段 |
|--------------|---------|----------------------------|---------|
| `post_detail_with_comments` (帖子详情+评论) | `item_id` | `share_link_to_post_detail` (分享链接→帖子详情) | `item_id` |
| `post_detail_with_comments` (帖子详情+评论) | `item_id` | `search_to_post_detail` (搜索→帖子详情) | `item_id` |
| `search_to_post_detail` (搜索→帖子详情) | `iid`, `item_id` | `share_link_to_post_detail` (分享链接→帖子详情) | `iid`, `item_id` |
| `search_to_post_detail` (搜索→帖子详情) | `item_id` | `post_detail_with_comments` (帖子详情+评论) | `item_id` |
| `share_link_to_post_detail` (分享链接→帖子详情) | `share_text` | 🔀 `share_link_to_user_profile` (分享链接→用户资料) | `share_text` |
| `share_link_to_post_detail` (分享链接→帖子详情) | `iid`, `item_id` | `search_to_post_detail` (搜索→帖子详情) | `iid`, `item_id` |
| `share_link_to_post_detail` (分享链接→帖子详情) | `item_id` | `post_detail_with_comments` (帖子详情+评论) | `item_id` |
| `share_link_to_user_profile` (分享链接→用户资料) | `share_text` | 🔀 `share_link_to_post_detail` (分享链接→帖子详情) | `share_text` |
| `share_link_to_user_profile` (分享链接→用户资料) | `uid`, `user_id` | `user_profile_with_followers` (用户资料+粉丝) | `uid`, `user_id` |
| `user_profile_with_followers` (用户资料+粉丝) | `uid`, `user_id` | `share_link_to_user_profile` (分享链接→用户资料) | `uid`, `user_id` |

> 🔀 = 跨文件链路 (cross-domain chain)；优先选 🔀 标记的下游 recipe，因为它能扩展 agent 已有的数据视图。

**典型 3 步用法**：
1. 根据用户目标与现有参数选择必要步骤
2. 执行第 1 个 recipe，得到 Output 字段
3. 在本表查 "已完成 Recipe" 列 → 选合适的下游 → 用 "接力字段" 直接传参，无需问用户重复输入

