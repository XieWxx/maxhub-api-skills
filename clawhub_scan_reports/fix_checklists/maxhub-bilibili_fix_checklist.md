# maxhub-bilibili 修复清单

> **扫描结果**：CRITICAL | Score 100/100 | 10 个问题 | DO_NOT_INSTALL
> **Scan ID**: w1768ee1zzadbqz4e4zyj8sgth88324t
> **原始报告**: [raw/maxhub-bilibili.json](../../raw/maxhub-bilibili.json)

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
**修复建议**: Remove this endpoint from the skill, or redesign it so the service never accepts raw user cookies. Use provider-approved OAuth/session delegation mechanisms, prohibit processing of premium account cookies, add explicit credential-handling warnings, and enforce controls preventing access to member-only streams through user-supplied session material.


### 2. 🟠 HIGH - ?
**修复建议**: Do not request or accept raw cookies in the skill documentation or API design. Remove the endpoint or replace it with a safer auth model, and if any sensitive token handling remains, add prominent warnings, narrow scopes, short lifetimes, secure storage/transport requirements, and explicit prohibitions on reusing consumer session cookies.


### 3. 🟡 MEDIUM - ?
**修复建议**: Remove all non-Bilibili endpoint references from the Bilibili skill and verify every documented path matches the intended product namespace. Add a validation step in documentation and tests to ensure downgrade mappings and examples only reference approved `/api/v1/bilibili/...` endpoints for this skill.


### 4. 🟡 MEDIUM - ?
**修复建议**: Restrict the skill to metadata-only endpoints unless stream retrieval is explicitly justified in the manifest and user-facing description. If playback support is required, add clear policy boundaries, prohibit access to protected/member-only streams, and document the privacy/compliance implications of transmitting video URLs and identifiers to the external service.


### 5. 🟡 MEDIUM - ?
**修复建议**: Use more specific invocation phrases that clearly reference Bilibili or the skill name, such as '用Bilibili助手查询视频详情' or 'search Bilibili user'. Document explicit activation patterns, require stronger intent matching, and avoid single-word triggers that overlap with everyday language.


### 6. 🟡 MEDIUM - ?
**修复建议**: Add a clear privacy and data-handling notice stating that the skill makes external API requests and may transmit user prompts, video IDs, user IDs, search keywords, and related metadata to MaxHub or upstream services. Explain what data is sent, for what purpose, whether it is logged or retained, and provide guidance for avoiding sensitive inputs.


### 7. 🟡 MEDIUM - ?
**修复建议**: Use narrower, intent-specific trigger phrases that clearly reference Bilibili or the specific function, such as “查询B站视频详情”, “获取Bilibili用户信息”, or “查看B站直播数据”. Add disambiguation rules requiring product/entity context before activation, and prefer multi-word triggers over generic category labels.


### 8. 🟡 MEDIUM - ?
**修复建议**: Add explicit security and privacy guidance near the authentication section: state that the API key is secret, must not be logged, hardcoded, shared, or exposed client-side, and should be stored in a secure secret manager. Also disclose that search requests and related metadata are sent to https://www.aconfig.cn, document retention/privacy expectations, recommend least-privilege/server-side proxying, and provide examples that redact secrets.


### 9. 🟡 MEDIUM - ?
**修复建议**: Add a privacy and data-handling section near the authentication and endpoint overview that defines permitted use, minimum necessary collection, storage/retention limits, logging restrictions, and compliance requirements. Clearly document which endpoints return personal data, require consent or a valid legal basis where applicable, and instruct integrators to avoid exposing API keys or redistributing user data.


### 10. 🟡 MEDIUM - ?
**修复建议**: Add an explicit upfront warning that all requests are sent to https://www.aconfig.cn, that Authorization headers and query parameters are transmitted to that service, and that users should only supply credentials intended for this provider. Include a privacy/security section covering data handling, retention, and appropriate use of identifiers.

