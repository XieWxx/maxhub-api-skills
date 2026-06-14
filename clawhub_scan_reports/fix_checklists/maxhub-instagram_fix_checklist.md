# maxhub-instagram 修复清单

> **扫描结果**：CRITICAL | Score 100/100 | 9 个问题 | DO_NOT_INSTALL
> **Scan ID**: w17fv50sc48gc27dtde1vt7mkd883pbw
> **原始报告**: [raw/maxhub-instagram.json](../../raw/maxhub-instagram.json)

## 🔴 必须修复（影响发布）

### 1. 原始 Cookie 端点
- [ ] 标记/删除接受 raw cookie 的端点
- [ ] 如保留：默认禁用 + 强制确认 + "用后即弃"
- [ ] 删除文档中所有 RAW cookie 引用

### 2. 设备注册/签名工具
- [ ] 删除 X-Bogus / X-Mssdk-Info 等设备注册工具
- [ ] 移除设备注册/签名端点

### 3. "只读"声明修正
- [ ] 删除或严格限定"只读"声明
- [ ] 在 manifest 中准确列出非只读端点
- [ ] 高风险端点需独立 skill 或二次确认

## 🟠 应该修复（提升质量）

### 4. 触发词收紧
- [ ] 替换宽泛词为："用<Skill 名>查询..."
- [ ] 加上产品/平台前缀
- [ ] 添加二次确认机制

### 5. 数据流向声明
- [ ] README 顶部添加隐私声明
- [ ] 明确"请求发往 https://www.aconfig.cn"
- [ ] 列出传出数据类型

### 6. API Key 安全
- [ ] 添加 API Key 保密指南
- [ ] 明确禁止日志、硬编码、共享
- [ ] 推荐密钥管理服务

## 🟡 建议修复

### 7. 跨平台端点清理
- [ ] 删除所有非目标平台端点引用
- [ ] 添加命名空间校验

### 8. 安装/卸载文档
- [ ] 明确 MAXHUB_API_KEY 配置
- [ ] 添加环境变量管理建议

---

## 📋 详细问题列表（来自 SkillSpector）

### 1. 🟠 HIGH - ?
**修复建议**: Remove all non-Instagram fallback instructions from this skill and keep degradation mappings strictly within documented Instagram endpoints. Add validation that every referenced path matches the declared platform and API family before release, and fail closed if no valid Instagram fallback exists.


### 2. 🟠 HIGH - ?
**修复建议**: Audit the entire skill for platform consistency and delete all Douyin/Xiaohongshu references. Restrict endpoint selection to an allowlist of Instagram paths under the declared base URL, and add tests that reject skills whose examples, fallback mappings, or references mention other platforms.


### 3. 🟡 MEDIUM - ?
**修复建议**: Replace broad single-word triggers with more specific, action-oriented invocation phrases such as 'search Instagram users', 'fetch Instagram post comments', or 'lookup Instagram profile'. Add explicit namespace/prefix guidance in the documentation and skill design, and require disambiguation or confirmation before executing data-fetching actions on ambiguous prompts.


### 4. 🟡 MEDIUM - ?
**修复建议**: 将触发词改为更明确、低歧义的短语，例如“查询Instagram用户资料”“搜索Instagram话题”“获取Instagram帖子评论”。增加命名空间前缀或显式调用格式，并在执行外部查询前加入确认步骤，避免因日常用语匹配而自动触发。


### 5. 🟡 MEDIUM - ?
**修复建议**: 在 README 和使用文档中补充清晰的隐私与数据使用声明，说明可访问的数据类型、合法用途、保留策略、是否涉及个人数据、适用的平台条款与地区合规要求。对敏感能力（如 followers/following、stories、搜索、批量翻译评论）增加最小化使用原则、用户确认、审计日志和速率/范围限制说明。


### 6. 🟡 MEDIUM - ?
**修复建议**: Add clear privacy and acceptable-use guidance to the documentation, including requirements for lawful basis, user consent where applicable, data minimization, retention limits, and compliance with platform terms. Restrict or gate sensitive endpoints, document rate limits and anti-abuse controls, and add warnings against bulk surveillance, doxxing, harassment, or collection of private/personal data without authorization.


### 7. 🟡 MEDIUM - ?
**修复建议**: Add an explicit privacy and safety notice for geolocation features, including permitted-use restrictions, prohibition on targeting or tracking individuals, and guidance to minimize coordinate precision where possible. Document retention limits, logging controls, consent/legal basis expectations, and provide examples that use coarse or non-identifying locations instead of precise personal coordinates.


### 8. 🟡 MEDIUM - ?
**修复建议**: Add explicit privacy and acceptable-use warnings for endpoints exposing account-history and profile metadata, including examples of prohibited uses such as stalking, doxxing, or deanonymization. Require documented authorization/legitimate-interest checks, minimize returned fields where possible, and gate sensitive endpoints behind stronger approval, auditing, and abuse monitoring.


### 9. 🟡 MEDIUM - ?
**修复建议**: Document privacy risks prominently next to these endpoints and restrict use to compliant, legitimate cases with clear user consent or other lawful basis. Add rate limits, audit logging, access review for sensitive endpoints, and consider reducing exposure of especially sensitive fields like historical usernames and ephemeral stories unless a strong business need is validated.

