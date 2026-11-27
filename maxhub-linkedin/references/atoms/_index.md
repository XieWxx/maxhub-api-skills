# Atomic Index / 原子索引

> 本文件是原子化层（Atomic Layer）的索引。每个端点封装为一个"原子"，具备标准化输入/输出/幂等性/链路角色声明。

## 原子映射表

| atom_id | endpoint_id | file | domain | risk | idempotent | write_op | chain_role |
|---------|------------|------|--------|------|-----------|---------|------------|
| v2_get_user_profile | v2_get_user_profile | user.md | 用户 | low | ✓ | ✗ | starter |
| v2_get_user_posts | v2_get_user_posts | user.md | 用户 | low | ✓ | ✗ | relay |
| web_get_post_comments | web_get_post_comments | content.md | 内容 | low | ✓ | ✗ | relay |
| v2_get_post_detail | v2_get_post_detail | content.md | 内容 | low | ✓ | ✗ | starter |
| v2_get_company_profile | v2_get_company_profile | company.md | 公司 | low | ✓ | ✗ | starter |
| v2_get_company_posts | v2_get_company_posts | company.md | 公司 | low | ✓ | ✗ | relay |
| v2_search_jobs | v2_search_jobs | jobs.md | 职位 | low | ✓ | ✗ | starter |
| v2_get_job_detail | v2_get_job_detail | jobs.md | 职位 | low | ✓ | ✗ | terminal |
