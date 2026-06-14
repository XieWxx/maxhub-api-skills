# maxhub-douyin 修复清单

> **扫描结果**：CRITICAL | Score 100/100 | 26 个问题 | DO_NOT_INSTALL
> **Scan ID**: w17ckw5xppkhtgc1afjvshvdz9883mh4
> **原始报告**: [raw/maxhub-douyin.json](../../raw/maxhub-douyin.json)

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
**修复建议**: Do not design the skill to collect or forward full browser session cookies to third parties. Replace this flow with official OAuth or scoped API tokens, remove the endpoint from general-use skills if no safe auth model exists, and add hard enforcement that blocks cookie-bearing requests unless a narrowly reviewed enterprise exception is approved.


### 2. 🟠 HIGH - ?
**修复建议**: Remove device registration from this skill's exposed surface unless there is a clearly documented, essential, and authorized business need. If retained, place it behind strict approval, rate limits, audit logging, and a separate high-risk tool classification that prevents routine agent access.


### 3. 🟠 HIGH - ?
**修复建议**: Remove device-registration from this skill unless there is a narrowly documented, legitimate operational need. If absolutely necessary, ban arbitrary proxy input, enforce allowlisted infrastructure, require administrative authorization, and add explicit abuse-prevention controls and audit logging.


### 4. 🟡 MEDIUM - ?
**修复建议**: Remove or narrow the 'read-only only' claim so it accurately reflects the documented capabilities. Split endpoints into clear risk classes, mark non-read-only or protocol-manipulating functions prominently, and require explicit user confirmation before any app-trigger or credential-sensitive endpoint is used.


### 5. 🟡 MEDIUM - ?
**修复建议**: Make the parameter schema authoritative and explicit: declare cookie, room_id, author_id, offset, and limit in the formal parameter table, and prominently label the endpoint as requiring sensitive credentials. Add a security warning equivalent to the stronger warning used on the live history endpoint, or preferably remove cookie-based access entirely.


### 6. 🟡 MEDIUM - ?
**修复建议**: Remove protocol/signature-generation utilities from this skill, or isolate them into a separately reviewed low-level interoperability package with a narrowly scoped purpose and strong access controls. Limit the assistant to documented read-only data APIs, add policy gating for high-risk endpoints, and explicitly prohibit use for bypassing platform protections or constructing unauthorized requests.


### 7. 🟡 MEDIUM - ?
**修复建议**: Rewrite the documentation to accurately describe these endpoints as proprietary platform-specific signing utilities with elevated abuse risk, not as OAuth equivalents. Add explicit warnings that they should not be used to bypass platform protections, and require manual security review before exposing or invoking them.


### 8. 🟡 MEDIUM - ?
**修复建议**: Correct the wording to distinguish X-Bogus generation from standard OAuth flows and describe the operational and policy risks clearly. Gate access to this endpoint, log its use, and restrict it to approved interoperability scenarios only.


### 9. 🟡 MEDIUM - ?
**修复建议**: Remove private-message deep-link generation from the analytics skill, or move it into a separately permissioned engagement tool with explicit user consent requirements. Document that any messaging-related capability is non-read-only and require interactive confirmation before use.


### 10. 🟡 MEDIUM - ?
**修复建议**: Remove app-opening and private-message deep-link capabilities from this skill, or split them into a separate explicitly consent-gated automation skill. If retained, require strong user confirmation per action, restrict allowed targets, log usage, and document the side effects and security implications clearly.


### 11. 🟡 MEDIUM - ?
**修复建议**: Narrow the trigger examples to explicit, intent-specific phrases such as '查询抖音视频详情', '获取抖音用户资料', or '查看抖音热榜'. Add clear namespace or product qualifiers like '抖音' to every example prompt, avoid single common nouns, and require explicit user intent confirmation before invoking endpoints with elevated risk such as cookie-related functionality.


### 12. 🟡 MEDIUM - ?
**修复建议**: 将触发词改为更具体、低歧义的短语，例如加入技能名前缀或明确动作短语（如“使用抖音数据助手查询热榜”）。为高风险或外部请求能力增加二次确认机制，并在文档中标明哪些词只是示例而非无条件触发词。


### 13. 🟡 MEDIUM - ?
**修复建议**: 在 README 和配置文档中补充明确的隐私与数据使用声明，包括收集/查询的数据类型、用途、合法性基础、授权要求、存储与保留期限、共享对象及删除机制。对涉及账号数据、画像或受 Cookie 保护的接口增加显式风险提示、最小权限要求和使用前确认流程。


### 14. 🟡 MEDIUM - ?
**修复建议**: Replace broad fuzzy routing with explicit allowlists and per-intent endpoint mappings. Add exclusion rules that prevent ambiguous prompts from reaching cookie-required, app-trigger, signature, token, encrypt/decrypt, or device-registration endpoints unless the user explicitly names the capability and confirms the risk.


### 15. 🟡 MEDIUM - ?
**修复建议**: Add an explicit warning near the Base URL/Auth lines stating that requests send user queries and API credentials to a third-party service, and require user confirmation before transmission. Document data handling, retention, and trust boundaries for `aconfig.cn`, minimize credential scope, and recommend redaction/avoidance of sensitive query terms unless strictly necessary.


### 16. 🟡 MEDIUM - ?
**修复建议**: Add a prominent privacy notice for all endpoints returning user-related data. Document data minimization requirements, prohibit unnecessary storage/logging of profile fields, require lawful basis and user consent where applicable, and recommend redaction or hashing of identifiers in logs and analytics.


### 17. 🟡 MEDIUM - ?
**修复建议**: Add explicit credential security guidance near the authentication section: store keys only in server-side secret managers, never embed them in client apps or docs examples with real values, redact Authorization headers from logs, rotate compromised keys, and apply least-privilege and rate-limiting controls.


### 18. 🟡 MEDIUM - ?
**修复建议**: Add a clear security notice near the Base URL/Auth section stating that requests send credentials to an external third-party service, describe what data and secrets are transmitted, and require explicit user confirmation before use. Document safe secret-handling practices (scoped API keys, no logging, no reuse of privileged credentials), identify especially sensitive endpoints, and consider gating external authenticated calls behind trust validation or an allowlist review.


### 19. 🟡 MEDIUM - ?
**修复建议**: Apply a uniform, prominent warning banner to every endpoint that accepts cookies or other session credentials. Centralize a policy stating that browser cookies are high-risk secrets, require explicit user confirmation before use, and deprecate such endpoints in favor of safer auth flows.


### 20. 🟡 MEDIUM - ?
**修复建议**: Add an explicit warning that the cookie is sensitive and is sent to a third-party processor, describe associated risks, and require explicit consent before submission. Prefer a service-managed token exchange or official API authorization flow instead of direct cookie collection.


### 21. 🟡 MEDIUM - ?
**修复建议**: Add a prominent security and privacy warning specific to personal collection access, require explicit informed consent, and avoid sending browser cookies to third parties. Replace the design with an official authorized API for user-owned data or remove support for collection retrieval when only cookie-based scraping is available.


### 22. 🟡 MEDIUM - ?
**修复建议**: Add a clear, prominent warning near the Base URL/Auth lines and at the top of the document stating that requests send the user's bearer token to an external service. Document the trust boundary, token scope, storage/retention expectations, and require explicit user confirmation before use; if possible, minimize token scope and prefer a safer proxy or first-party integration.


### 23. 🟢 LOW - ?
**修复建议**: Declare the cookie requirement in the parameter schema and prominently warn that it is sensitive session data being sent off-platform. Prefer replacing cookie submission with an official token-based mechanism or remove the endpoint if only browser-cookie auth is possible.


### 24. 🟢 LOW - ?
**修复建议**: Correct the API spec so all required fields, especially cookie, are formally declared and clearly marked sensitive. Add an explicit privacy/security notice, require informed consent, and replace browser-cookie submission with scoped authorization where possible.


### 25. 🟢 LOW - ?
**修复建议**: Require explicit user approval before executing multi-call plans, especially when requests fan out across endpoints or enrich identifiers. At execution time, summarize which endpoints will be called, what data will be sent, and whether any credentials, cookies, or account-linked identifiers are involved.

