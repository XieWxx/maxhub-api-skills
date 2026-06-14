# maxhub-kuaishou 修复清单

> **扫描结果**：CRITICAL | Score 90/100 | 6 个问题 | DO_NOT_INSTALL
> **Scan ID**: w175myz5v6gpq60h1t3dw7b17d882whh
> **原始报告**: [raw/maxhub-kuaishou.json](../../raw/maxhub-kuaishou.json)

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
**修复建议**: Remove all non-Kuaishou fallback paths and audit the document for copied cross-platform references. Ensure every declared endpoint, downgrade mapping, and example path is restricted to the Kuaishou namespace and accurately described in the security/compliance section.


### 2. 🟠 HIGH - ?
**修复建议**: Delete or replace all cross-platform paths with verified Kuaishou equivalents. Add validation that blocks any endpoint outside the approved Kuaishou base path, and review downgrade logic so it cannot switch to another platform.


### 3. 🟡 MEDIUM - ?
**修复建议**: Replace generic trigger examples with specific, task-scoped phrases such as "查询快手视频详情", "搜索快手用户资料", or "获取快手热榜". Add clear invocation boundaries in the documentation and, if supported by the platform, configure stricter intent matching using product-specific keywords like "快手" plus an action verb to reduce accidental routing.


### 4. 🟡 MEDIUM - ?
**修复建议**: Use more specific invocation phrases that clearly identify the skill, such as prefixed commands or multi-word intents (for example, '快手视频详情', '查询快手用户资料', '快手热榜'). Add explicit disambiguation or confirmation before executing actions when a trigger is ambiguous, and document reserved invocation patterns to reduce accidental activation.


### 5. 🟡 MEDIUM - ?
**修复建议**: Add clear privacy and acceptable-use guidance to the API docs for all user-data endpoints. Require that callers have a lawful basis and user consent where applicable, prohibit scraping/harassment/doxxing use cases, document rate limits and anti-abuse expectations, and minimize returned personal data to only what is necessary.


### 6. 🟡 MEDIUM - ?
**修复建议**: Add an explicit security notice near the Base URL/Auth section stating that requests are sent to an external service and require a sensitive API key. Instruct users not to hardcode keys, log them, or expose them in prompts; recommend environment variables/secret managers, redaction in logs, and least-privilege/scoped credentials. Also document data-sharing implications and require explicit user consent before sending sensitive content to the external API.

