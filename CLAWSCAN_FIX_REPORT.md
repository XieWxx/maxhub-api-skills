# ClawScan 安全修复建议报告

> 生成时间：2026-06-05
> 数据来源：ClawHub ClawScan + SkillSpector v2.1.1
> 范围：已完成扫描的 5 个 skill（其余 16 个待服务端恢复后扫描）

---

## 📊 总体风险评估

| 风险等级 | 数量 | 占比 |
|---------|------|------|
| 🔴 CRITICAL | 5/5 | 100% |
| 🟠 HIGH | 2/4 维度 | 50% |
| 🟡 MEDIUM | 全部 5 个 | 100% |
| ✅ DO_NOT_INSTALL | 5/5 | 100% |

**结论：当前所有 skill 都建议重新设计后才能发布。**

---

## 🚨 共同问题（所有 5 个 skill 均命中）

### 问题 1：原始 Cookie 接收/转发 🔴 HIGH

**描述：** Skill 设计接收并转发用户原始浏览器/移动端 Cookie 到第三方 `aconfig.cn`。

**命中端点示例：**
- `get_note_info_v5 (POST)` - 小红书
- `get_visitor_cookie` - 小红书
- `fetch_user_search_result_v3` - 抖音
- `*_vip_playurl` - B站

**修复方案：**
```
1. 删除接受 raw cookie 的端点
2. 如必须保留：
   - 默认禁用
   - 强制要求显式逐次确认
   - 添加"危险"警告
   - 文档明确"用后即弃"
3. 改用 OAuth/session delegation
```

### 问题 2：设备注册/签名工具暴露 🟠 HIGH

**描述：** Skill 暴露 X-Bogus、X-Mssdk-Info 等设备注册工具，可被用于账户引导。

**修复方案：**
```
1. 删除设备注册/签名工具
2. 如保留：放入独立低层互操作包，强访问控制
3. 不在通用分析 skill 中暴露
```

### 问题 3：声明"只读"但实际包含非只读端点 🟡 MEDIUM

**描述：** Skill 顶部声明"只读数据查询"，但实际包含：
- 评论/回复（`fetch_post_comment`）
- 私信/APP 唤起（`open_*_app_to_*`）
- 关注/点赞/收藏

**修复方案：**
```
1. 删除"只读"声明，除非强制执行
2. 拆分端点为不同风险类
3. 在 manifest 中准确描述所有非只读功能
4. 高风险端点需独立 skill + 强警告
```

### 问题 4：触发词过宽 🟡 MEDIUM

**描述：** 触发词如 `search`/`show me`/`video`/`user`/`like` 过于宽泛，易误路由到其他平台或动作。

**修复方案：**
```
1. 替换为明确意图短语
2. 加上技能名前缀："查询B站视频详情"
3. 排除规则：模糊请求禁止进入 Cookie/签名/TOKEN 端点
4. 高风险端点需二次确认
```

### 问题 5：数据外泄未声明 🟡 MEDIUM

**描述：** 所有请求发往 `https://www.aconfig.cn` 第三方，文档未充分披露。

**修复方案：**
```
1. 在 README 顶部添加数据流向声明
2. 在 Base URL 旁加警告
3. 明确说明：用户查询、API Key、Cookie 都发送到该域
4. 添加隐私与数据使用章节
```

### 问题 6：跨平台端点残留 🟡 MEDIUM（仅 bilibili）

**描述：** B站 skill 文档中含抖音/小红书的 API 示例。

**修复方案：**
```
1. 删除所有非 B 站端点引用
2. 添加端点命名空间校验
3. 文档必须与目标平台严格匹配
```

### 问题 7：API Key 隐私/日志警告缺失 🟡 MEDIUM

**描述：** 缺少 API Key 保密、日志禁用、客户端不暴露等明确说明。

**修复方案：**
```
1. 在认证章节添加 API Key 安全指南
2. 明确：禁止日志、硬编码、共享
3. 推荐使用密钥管理服务存储
```

---

## 📋 各 skill 修复清单

### 1. maxhub-tiktok（🔴 MALICIOUS, 39 issues）

**特殊问题：**
- [SDI-1] 包含刷播放量、媒体绕过、登录工具
- [SDI-2] 显式"绕过大多数风险控制"指引
- [SQP-1] 触发词过宽
- [SQP-2] README Cookie 警告不充分

**修复优先级：🔴 最高**

```
□ 删除/拆分以下端点：
  - 刷播放量端点
  - tt_chain_token 媒体绕过
  - 设备注册/登录
□ 完全重写 SKILL.md
  - 移除"只读"声明
  - 准确列出剩余能力
  - 强 Cookie 警告
□ 删除所有 RAW cookie/password 文档
□ 收紧触发词
□ 建议：拆分为 2 个 skill
  - maxhub-tiktok-analytics（只读）
  - maxhub-tiktok-utility（高级操作，独立审核）
```

### 2. maxhub-douyin（🔴 CRITICAL, 26 issues）

**关键问题：**
- HIGH: 接收/转发浏览器 Cookie 给第三方
- HIGH: 暴露设备注册工具
- HIGH: 接受任意代理输入
- MEDIUM: "只读"声明但有非只读端点
- MEDIUM: 私信/APP 唤起 deep link

**修复优先级：🔴 最高**

```
□ 标记/移除以下端点为"高风险"：
  - 接受浏览器 cookie 的端点
  - 设备注册 / X-Bogus 生成
  - 私信/APP 唤起
□ 参数表显式声明 cookie/room_id/author_id 等
□ 重写"只读"声明，准确描述能力
□ 收紧触发词
□ 添加明确数据流向声明
```

### 3. maxhub-bilibili（🔴 CRITICAL, 10 issues）

**关键问题：**
- HIGH: 接收 raw cookies（VIP playback）
- MEDIUM: 包含抖音/小红书端点示例
- MEDIUM: playurl/VIP 超出元数据
- MEDIUM: 触发词过宽

**修复优先级：🟠 高**

```
□ 删除/默认禁用 raw cookie VIP playback 端点
□ 删除所有非 B 站端点引用
□ playurl 端点缩小到元数据范围
□ 收紧触发词（"用Bilibili助手查询"）
□ 添加数据流向声明
□ 添加 API Key 安全章节
```

### 4. maxhub-instagram（🔴 CRITICAL, 9 issues）

**修复优先级：🟠 高**

```
□ 删除/拆分 raw cookie 端点
□ 收紧触发词
□ 添加数据流向声明
□ 添加 API Key 安全指南
```

### 5. maxhub-kuaishou（🔴 CRITICAL, 6 issues）

**修复优先级：🟠 高**

```
□ 删除/拆分 raw cookie 端点
□ 收紧触发词
□ 添加数据流向声明
□ 添加 API Key 安全指南
```

---

## 🛠️ 通用修复模板（可直接复用）

### A. SKILL.md 顶部声明模板

```markdown
# <Skill Name>

> **安全声明**
> - 本技能仅进行**只读数据查询**（已严格端点白名单）
> - 不接收/转发用户原始 Cookie
> - 所有请求发往 `https://www.aconfig.cn`（MaxHub 第三方 API）
> - 需要 `MAXHUB_API_KEY`（禁止日志、硬编码、共享）
> - 任何写操作需用户显式确认

## 适用场景
...
```

### B. 数据流向章节模板

```markdown
## 🔐 数据流向与隐私

- **数据接收方**：`www.aconfig.cn`（MaxHub API）
- **传出数据**：用户查询、视频/用户 ID、搜索关键词、相关元数据
- **凭证**：API Key（Authorization header）
- **Cookie 处理**：**不收集、不转发用户 Cookie**
- **存储**：本地无持久化

请勿在 prompt 中包含账号密码、Cookie 等敏感信息。
```

### C. 触发词收紧模板

```markdown
## 🎯 触发词（推荐）

✅ 推荐：
- "用<Skill 名>查询视频详情"
- "<Skill 名>：搜索用户 XXX"
- "获取<Skill 名>的热榜"

❌ 避免（过于宽泛）：
- "搜索 XXX"（可能误路由到其他平台）
- "like/follow/follow user"（动作词，<Skill 名>不支持）
```

### D. Cookie 端点警告模板

```markdown
## ⚠️ 高风险端点（默认禁用）

以下端点接受/需要敏感凭证，**默认禁用**：

| 端点 | 风险 | 启用条件 |
|------|------|----------|
| `xxx_v5` | 接受 raw cookie | 需用户逐次确认 |
| `xxx_sign` | 签名生成 | 需明确说明用途 |

启用前请确认：
1. 你了解该端点的数据风险
2. 你不会分享 Cookie 给第三方
3. 使用后会立即清除相关凭证
```

---

## 📋 修复执行计划

### 阶段 1：紧急修复（建议 1-2 天）

| 任务 | 优先级 | 涉及 skill |
|------|--------|-----------|
| 删除最危险端点（刷播放、绕过、私信） | 🔴 | tiktok, douyin |
| SKILL.md 重写（去"只读"声明） | 🔴 | tiktok, douyin |
| Cookie 端点默认禁用 | 🔴 | tiktok, douyin, bilibili |
| 跨平台端点清理 | 🟠 | bilibili |
| 数据流向声明 | 🟠 | 全部 5 个 |
| API Key 安全章节 | 🟡 | 全部 5 个 |
| 触发词收紧 | 🟡 | 全部 5 个 |

### 阶段 2：拆分（建议 1 周）

将高风险 skill 拆分为只读/操作两个独立 skill：
```
maxhub-tiktok        →  maxhub-tiktok-analytics (只读)
                       maxhub-tiktok-utility   (高级操作)

maxhub-douyin        →  maxhub-douyin-analytics (只读)
                       maxhub-douyin-utility    (高级操作)
```

### 阶段 3：CI/CD 集成（建议 2 周）

```bash
# 集成到 .github/workflows/scan.yml
- name: ClawScan
  run: clawhub scan ./skills/${{ matrix.skill }} --json
- name: Fail on CRITICAL
  run: |
    if grep -q '"severity":"CRITICAL"' report.json; then
      echo "Critical issues found"
      exit 1
    fi
```

---

## ✅ 修复验证方法

修复后通过以下方式验证：

```bash
# 1. 重新扫描
clawhub scan ./maxhub-tiktok --json > new_report.json

# 2. 检查 severity
python3 -c "
import json
with open('new_report.json') as f:
    d = json.load(f)
sp = d['report']['skillspector']
print(f'Severity: {sp[\"severity\"]}')
print(f'Score: {sp[\"score\"]}')
print(f'Issues: {sp[\"issueCount\"]}')
print(f'Reco: {sp[\"recommendation\"]}')
"

# 3. 验证标准
# - Severity: 不能是 CRITICAL
# - Score: 应 < 50
# - Reco: 不应是 DO_NOT_INSTALL
# - Issue count: 应显著减少
```

---

## 📂 相关文件

- 扫描原始报告：`/tmp/clawhub_scans/*.json`
- 汇总 JSON：`/tmp/clawhub_scans/_summary.json`
- 扫描脚本：[batch_scan_skills_v2.sh](file:///Users/mac/Ai学习/skill/batch_scan_skills_v2.sh)
- 解析脚本：[parse_scan_results.py](file:///Users/mac/Ai学习/skill/parse_scan_results.py) / [parse_scan_details.py](file:///Users/mac/Ai学习/skill/parse_scan_details.py)
- 废弃 API 统计：[废弃API接口统计.md](file:///Users/mc/Ai学习/skill/废弃API接口统计.md)（已清理）
- 安全层：[security_layer/](file:///Users/mac/Ai学习/skill/security_layer)

---

**下一步：等服务端恢复后扫描剩余 16 个 skill，然后按此报告执行修复。**