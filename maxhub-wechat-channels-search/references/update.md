# SKILL 更新机制 / Update Mechanism

Skill: `maxhub-wechat-channels-search` · Current version: `1.0.0` · Owner: `maxhub-skills`

> 本文件定义本 SKILL 的版本检查与更新流程。**Agent 在判断到 SKILL 可能过时**（如频繁 404、字段语义不符、用户主动询问"有没有新版"）时，应引导用户走更新流程。

---

## 1. 何时应触发更新检查

按优先级，**任意一项**满足即触发更新检查：

1. **被动触发（最高优先级）**
   - 调用合法路径（已通过 §3.1(A) 自检确认在 `endpoints_whitelist.yaml` 中）但仍返回 **404 / 410**
   - 多个端点连续返回 410（路由批量下线）
   - 接口响应字段结构与 reference OUT 表明显不一致（如 `$.data.content` 结构变化）

2. **主动触发**
   - 用户问"这个 skill 有没有更新"、"版本是多少"、"是不是最新版"
   - 距离上次成功调用已超过 30 天
   - 用户安装后首次使用

3. **周期性触发**（建议）
   - **每天首次使用**前做一次轻量版本检查

---

## 2. 版本号语义（SemVer）

Skill version 采用 **MAJOR.MINOR.PATCH** 三段式：

| 段位 | 含义 | 升级时 Agent 行为 |
|------|------|----------------|
| **MAJOR**（主版本） | 路径下线 / breaking change | **必须**提示用户更新；旧版多端点可能已 410 |
| **MINOR**（次版本） | 新增端点 / 新增可选参数 | 建议更新；旧版仍可用但缺新功能 |
| **PATCH**（补丁版本） | 文档完善 / 错误修正 / 默认值优化 | 可选更新；不影响现有功能 |

**当前版本来源**：读取 [`../_meta.json`](../_meta.json) 中的 `version` 字段。

---

## 3. 安装与更新（由 Agent 执行）

本 skill 发布于 GitHub 仓库 [XieWxx/maxhub-api-skills](https://github.com/XieWxx/maxhub-api-skills)，当前版本 `1.0.0`，包含 15 个端点。

用户**无需手动执行任何命令**，只需对 Agent 说出诉求（如「安装微信公众号 skill」「更新这个 skill」），Agent 按下述流程完成。

### 3.1 安装（用户说"安装本 skill"时）

1. 检查本地技能目录是否已存在 `maxhub-wechat-channels-search`（Trae: `~/.trae-cn/skills/maxhub-wechat-channels-search`；Claude Code: `~/.claude/skills/maxhub-wechat-channels-search`，以当前运行环境为准）
2. 已存在 → 转入 §3.2 更新流程
3. 不存在 → 拉取并放置：

```bash
git clone --filter=blob:none --sparse https://github.com/XieWxx/maxhub-api-skills.git /tmp/maxhub-api-skills
cd /tmp/maxhub-api-skills && git sparse-checkout set maxhub-wechat-channels-search
mkdir -p ~/.trae-cn/skills && cp -R maxhub-wechat-channels-search ~/.trae-cn/skills/
```

4. 校验 `maxhub-wechat-channels-search/_meta.json` 中 `version` 与仓库一致（应为 `1.0.0`）
5. 向用户回报：「已安装 maxhub-wechat-channels-search v1.0.0（15 个端点）」

### 3.2 更新（用户说"更新本 skill"或检测到端点 404/410 时）

1. 读取远端版本：

```bash
curl -s https://raw.githubusercontent.com/XieWxx/maxhub-api-skills/main/maxhub-wechat-channels-search/_meta.json
```

2. 与本地 `_meta.json` 的 `version` 比较
3. 远端更新 → 备份本地目录后覆盖安装，再回报版本变化（旧 → 新）
4. 已是最新 → 告知用户当前已是最新版

### 3.3 不打扰原则

- 版本检查失败（网络/仓库不可达）时**不阻塞**当前任务，仅提示一次
- 更新前必须征得用户同意，不得静默覆盖本地修改

---
## 4. Agent 推荐对话话术

当 Agent 判定需要更新时，建议使用以下话术（根据用户环境选择）：

### 场景 A：合法路径返回 404（疑似 SKILL 过时）

> "刚才调用的路径 `<path>` 在本 SKILL 的白名单中合法，但服务返回 404。这通常表示该端点已下线，或本地 SKILL 版本（1.0.0）落后于当前接口版本。
>
> 建议执行更新：
> - 运行 `cd maxhub-api-skills && git pull`
> - 或访问 https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-wechat-channels-search 查看最新版本"

### 场景 B：用户主动询问版本

> "本 SKILL 当前版本：**1.0.0**。
>
> 检查最新版本：
> - 在 https://github.com/XieWxx/maxhub-api-skills/tree/main/maxhub-wechat-channels-search 查看
> - 或运行 `git -C maxhub-api-skills log -1 --format="%h %cd"

### 场景 C：批量端点 410（重大更新提示）

> "本次会话中已多个端点（`<list>`）返回 410，疑似接口大版本更新。**必须升级 SKILL** 才能继续使用。
>
> 升级命令：`cd maxhub-api-skills && git pull --force`"

---

## 5. 更新前后的安全检查（重要）

更新 SKILL 前后，Agent 应提示用户做以下检查：

### 更新前
- 备份本地任何对 references/ 的自定义修改（如有）
- 记录当前版本号 `1.0.0`

### 更新后
- 重新读取 [`../_meta.json`](../_meta.json) 确认新版本号
- 重新读取 [`endpoints_whitelist.yaml`](./endpoints_whitelist.yaml)（新版可能新增/移除端点）
- 重新读取本 skill 各 reference 文件
- 检查是否有 breaking change（参考 release_note）
- 旧端点如果已下线，提示用户切换到 release_note 中给出的替代端点

---

## 6. 不可恢复的版本错配

以下情况无法通过更新解决，必须人工干预：

- **HTTP 401 / 403**：API Key 失效或权限不足，**不是 SKILL 版本问题**，去 https://www.aconfig.cn 处理
- **HTTP 402**：余额不足，**不是 SKILL 版本问题**，去 https://www.aconfig.cn 处理
- **网络 / DNS 问题**：与 SKILL 版本无关
- **用户对自有数据的请求**（如查询一个不存在的文章 URL）：与 SKILL 版本无关

> Agent **不应**因为 401/402/403/网络错就建议用户更新 SKILL——这会误导用户。**仅 404/410 + 自检通过**时才推荐更新。

---

## 7. 与防臆造红线的关系

更新机制是 **§ 3.1 防臆造自检的最后一环**：

```
404 → §3.1(A) 自检
       ├─ 自检失败：路径臆造，STOP（不要更新）
       └─ 自检通过：路径合法但服务返回 404
                     ├─ 单次 404：资源不存在，告知用户
                     └─ 持续 404 / 多端点 410：建议执行 §3 更新流程
```

**重要**：自检失败时**禁止**建议用户更新——这会让用户误以为是 SKILL 问题，掩盖了 Agent 自身的臆造行为。
