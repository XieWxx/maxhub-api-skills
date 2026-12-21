# Recipe Index / 编排索引


> 先看用户要什么结果、已有何种输入，再按语义选择任务。触发短语是例子，无需逐字命中。多目标可以合并，跳过已完成的步骤。只有缺少关键条件或无法确定目标时才询问。


## Recipe 分类索引

| recipe_id | display_name | trigger_keywords | steps | est_calls | file |
|-----------|-------------|-----------------|-------|-----------|------|
| post_detail_with_comments | 帖子详情+评论 | "帖子评论" "看看评论" "帖子下面的评论" | 2 | 2 | recipes/content.md |
| search_top_to_detail | 搜索热门→详情 | "搜索帖子" "热门帖子" "Threads搜索" | 2 | 2 | recipes/content.md |
| search_profiles_to_user | 搜索用户→资料 | "搜索用户" "找人" "Threads用户" | 2 | 2 | recipes/content.md |
| user_info_with_posts | 用户信息+帖子 | "用户帖子" "Threads帖子" "这个人发了什么" | 2 | 2 | recipes/user.md |
| user_info_with_replies | 用户信息+回复 | "用户回复" "这个人回复了什么" | 2 | 2 | recipes/user.md |


## 🔗 Recipe 串联图谱 (Chain Graph)

> 当 agent 完成一个 recipe 后，可按本表继续调用下游 recipe，形成跨域链路。
> 自动从 recipe 的 Output 字段与下游 Input 字段计算得出，每个源 recipe 取 top-5 最相关下游。
> 下表仅供发现相关任务。先核对目标任务的实际入参，不因图中存在关联就发起调用。不要重复付费查询。

| 已完成 Recipe | 输出字段 | 可继续 Recipe (按相关性排序) | 接力字段 |
|--------------|---------|----------------------------|---------|
| `search_profiles_to_user` (搜索用户→资料) | `username` | 🔀 `user_info_with_posts` (用户信息+帖子) | `username` |
| `search_profiles_to_user` (搜索用户→资料) | `username` | 🔀 `user_info_with_replies` (用户信息+回复) | `username` |
| `search_profiles_to_user` (搜索用户→资料) | `query` | `search_top_to_detail` (搜索热门→详情) | `query` |
| `search_top_to_detail` (搜索热门→详情) | `post_id` | `post_detail_with_comments` (帖子详情+评论) | `post_id` |
| `search_top_to_detail` (搜索热门→详情) | `query` | `search_profiles_to_user` (搜索用户→资料) | `query` |
| `user_info_with_posts` (用户信息+帖子) | `username` | 🔀 `search_profiles_to_user` (搜索用户→资料) | `username` |
| `user_info_with_posts` (用户信息+帖子) | `pk`, `uid`, `username` | `user_info_with_replies` (用户信息+回复) | `pk`, `uid`, `username` |
| `user_info_with_replies` (用户信息+回复) | `username` | 🔀 `search_profiles_to_user` (搜索用户→资料) | `username` |
| `user_info_with_replies` (用户信息+回复) | `pk`, `uid`, `username` | `user_info_with_posts` (用户信息+帖子) | `pk`, `uid`, `username` |

> 🔀 = 跨文件链路 (cross-domain chain)；优先选 🔀 标记的下游 recipe，因为它能扩展 agent 已有的数据视图。

**典型 3 步用法**：
1. 根据用户目标与现有参数选择必要步骤
2. 执行第 1 个 recipe，得到 Output 字段
3. 在本表查 "已完成 Recipe" 列 → 选合适的下游 → 用 "接力字段" 直接传参，无需问用户重复输入

