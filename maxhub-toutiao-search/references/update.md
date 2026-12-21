# SKILL 更新机制 / Update Mechanism

Skill: `maxhub-toutiao-search` · Current version: `1.0.0` · Owner: `maxhub-skills`

> 本文件定义本 SKILL 的版本检查与更新流程。

---

## 1. 何时应触发更新检查

1. **被动触发**：合法路径持续 404 / 410；多端点连续 410；响应字段结构与 reference 不一致
2. **主动触发**：用户问版本/更新；距上次成功调用超 30 天
3. **周期性触发**：每天首次使用前做一次轻量版本检查

---

## 2. 版本号语义（SemVer）

| 段位 | 含义 | 升级时 Agent 行为 |
|------|------|----------------|
| MAJOR | 路径下线 / breaking change | **必须**提示用户更新 |
| MINOR | 新增端点 / 新增可选参数 | 建议更新 |
| PATCH | 文档完善 / 错误修正 | 可选更新 |

**当前版本来源**：读取 [`../_meta.json`](../_meta.json) 中的 `version` 字段。

---

## 3. 安装与更新（由 Agent 执行）

本 skill 发布于 GitHub 仓库 [XieWxx/maxhub-api-skills](https://github.com/XieWxx/maxhub-api-skills)，当前版本 `1.0.0`，包含 8 个端点。

用户**无需手动执行任何命令**，只需对 Agent 说出诉求（如「安装今日头条 skill」「更新这个 skill」），Agent 按下述流程完成。

### 3.1 安装（用户说"安装本 skill"时）

1. 检查本地技能目录是否已存在 `maxhub-toutiao-search`（Trae: `~/.trae-cn/skills/maxhub-toutiao-search`；Claude Code: `~/.claude/skills/maxhub-toutiao-search`，以当前运行环境为准）
2. 已存在 → 转入 §3.2 更新流程
3. 不存在 → 拉取并放置：

```bash
git clone --filter=blob:none --sparse https://github.com/XieWxx/maxhub-api-skills.git /tmp/maxhub-api-skills
cd /tmp/maxhub-api-skills && git sparse-checkout set maxhub-toutiao-search
mkdir -p ~/.trae-cn/skills && cp -R maxhub-toutiao-search ~/.trae-cn/skills/
```

4. 校验 `maxhub-toutiao-search/_meta.json` 中 `version` 与仓库一致（应为 `1.0.0`）
5. 向用户回报：「已安装 maxhub-toutiao-search v1.0.0（8 个端点）」

### 3.2 更新（用户说"更新本 skill"或检测到端点 404/410 时）

1. 读取远端版本：

```bash
curl -s https://raw.githubusercontent.com/XieWxx/maxhub-api-skills/main/maxhub-toutiao-search/_meta.json
```

2. 与本地 `_meta.json` 的 `version` 比较
3. 远端更新 → 备份本地目录后覆盖安装，再回报版本变化（旧 → 新）
4. 已是最新 → 告知用户当前已是最新版

### 3.3 不打扰原则

- 版本检查失败（网络/仓库不可达）时**不阻塞**当前任务，仅提示一次
- 更新前必须征得用户同意，不得静默覆盖本地修改

---
## 4. Agent 推荐对话话术

### 场景 A：合法路径返回 404
> "路径 `<path>` 在白名单中合法，但服务返回 404。建议更新：`cd maxhub-api-skills && git pull`"

### 场景 B：用户询问版本
> "本 SKILL 当前版本：**1.0.0**。检查最新版本：`git -C maxhub-api-skills log -1 --format="%h %cd"

---

## 5. 更新前后安全检查

### 更新前
- 备份本地对 references/ 的自定义修改
- 记录当前版本号 `1.0.0`

### 更新后
- 重新读取 [`../_meta.json`](../_meta.json) 确认新版本号
- 重新读取 [`endpoints_whitelist.yaml`](./endpoints_whitelist.yaml)
- 重新读取各 reference 文件

---

## 6. 不可恢复的版本错配

- HTTP 401/403 → API Key 问题，去 https://www.aconfig.cn
- HTTP 402 → 余额不足，去 https://www.aconfig.cn
- 网络/DNS → 与版本无关

> ⚠️ 仅 404/410 + 自检通过时才推荐更新。

---

## 7. 与防臆造红线的关系

```
404 → §3.1(A) 自检
       ├─ 自检失败：路径臆造，STOP
       └─ 自检通过：路径合法但服务返回 404
                     ├─ 单次 404：资源不存在，告知用户
                     └─ 持续 404 / 多端点 410：建议更新
```
