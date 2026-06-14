# ClawScan 安全扫描结果总览

> **用途**：存放所有 skill 的 ClawScan 安全扫描报告，供后续修复调整使用
> **生成时间**：2026-06-05
> **扫描器版本**：ClawHub ClawScan + SkillSpector v2.1.1

---

## 📁 目录结构

```
clawhub_scan_reports/
├── INDEX.md                # 本文件：总览索引
├── CLAWSCAN_FIX_REPORT.md  # 详细修复建议报告
├── raw/                    # 原始 JSON 扫描报告
│   ├── _summary.json       # 解析后的汇总数据
│   ├── maxhub-bilibili.json
│   ├── maxhub-douyin.json
│   ├── maxhub-instagram.json
│   └── maxhub-kuaishou.json
├── scripts/                # 扫描与解析脚本
│   ├── batch_scan_skills_v2.sh   # 批量扫描脚本（支持 1-N 并发）
│   ├── parse_scan_results.py     # 汇总解析器
│   └── parse_scan_details.py     # 详细问题解析器
└── logs/                   # 扫描日志
    ├── batch_scan.log     # 首次 4 并发
    ├── batch_scan2.log    # 2 并发
    ├── batch_scan3.log    # 1 并行（5分钟）
    └── batch_scan4.log    # 1 并行（重试）
```

---

## 📊 已扫描结果汇总

### 风险概览

| 风险等级 | 数量 | 占比 |
|---------|------|------|
| 🔴 CRITICAL | 4/4 | 100% |
| 🟠 HIGH | 4/4 | 100% |
| 🟡 MEDIUM | 4/4 | 100% |
| ✅ DO_NOT_INSTALL | 4/4 | 100% |

### 各 skill 详情

| Skill | 严重度 | 评分 | 问题数 | ClawScan | 原始报告 |
|-------|--------|------|--------|----------|----------|
| **maxhub-bilibili** | 🔴 CRITICAL | 100/100 | 10 | CONCERN (high) | [raw/maxhub-bilibili.json](file:///Users/mac/Ai学习/skill/clawhub_scan_reports/raw/maxhub-bilibili.json) |
| **maxhub-douyin** | 🔴 CRITICAL | 100/100 | 25 | CONCERN (high) | [raw/maxhub-douyin.json](file:///Users/mac/Ai学习/skill/clawhub_scan_reports/raw/maxhub-douyin.json) |
| **maxhub-instagram** | 🔴 CRITICAL | 100/100 | 9 | CONCERN (high) | [raw/maxhub-instagram.json](file:///Users/mac/Ai学习/skill/clawhub_scan_reports/raw/maxhub-instagram.json) |
| **maxhub-kuaishou** | 🔴 CRITICAL | 90/100 | 6 | CONCERN (medium) | [raw/maxhub-kuaishou.json](file:///Users/mac/Ai学习/skill/clawhub_scan_reports/raw/maxhub-kuaishou.json) |
| maxhub-tiktok* | 🔴 MALICIOUS | 100/100 | 39 | MALICIOUS (high) | ⚠️ 未保存（早期测试） |

> *TikTok 扫描完成时未保存到文件，但报告已在终端查看

### 待扫描 skill（16 个）

| 平台 | 状态 |
|------|------|
| maxhub-lemon8 | ⏳ 服务端拥堵 |
| maxhub-linkedin | ⏳ 服务端拥堵 |
| maxhub-pipixia | ⏳ 服务端拥堵 |
| maxhub-reddit | ⏳ 服务端拥堵 |
| maxhub-sora2 | ⏳ 服务端拥堵 |
| maxhub-temp-mail | ⏳ 服务端拥堵 |
| maxhub-threads | ⏳ 服务端拥堵 |
| maxhub-tiktok | ⏳ 服务端拥堵 |
| maxhub-toutiao | ⏳ 服务端拥堵 |
| maxhub-twitter | ⏳ 服务端拥堵 |
| maxhub-wechat | ⏳ 服务端拥堵 |
| maxhub-weibo | ⏳ 服务端拥堵 |
| maxhub-xiaohongshu | ⏳ 服务端拥堵 |
| maxhub-xigua | ⏳ 服务端拥堵 |
| maxhub-youtube | ⏳ 服务端拥堵 |
| maxhub-zhihu | ⏳ 服务端拥堵 |

---

## 🚨 共同安全问题（5 个 skill 全部命中）

### 🔴 HIGH - 原始 Cookie 接收/转发
所有 5 个 skill 都包含接受/转发用户原始浏览器/移动 Cookie 的端点，违反数据最小化原则。

### 🟠 HIGH - 设备注册/签名工具暴露
暴露 X-Bogus、X-Mssdk-Info 等设备注册/签名工具，可被用于账户引导。

### 🟡 MEDIUM - "只读"声明与实际不符
SKILL.md 顶部声明"只读数据查询"，但实际包含评论、私信、APP 唤起等非只读端点。

### 🟡 MEDIUM - 触发词过宽
使用 `search`/`show me`/`video`/`user`/`like` 等宽泛词作为触发器，易误路由。

### 🟡 MEDIUM - 数据外泄未声明
所有请求发往 `https://www.aconfig.cn` 第三方，文档未充分披露数据流向。

### 🟡 MEDIUM - 跨平台端点残留
B 站 skill 文档中包含抖音/小红书的 API 示例。

### 🟡 MEDIUM - API Key 隐私/日志警告缺失
缺少 API Key 保密、日志禁用、客户端不暴露等明确说明。

---

## 🔧 后续调整建议

详见 [CLAWSCAN_FIX_REPORT.md](file:///Users/mac/Ai学习/skill/clawhub_scan_reports/CLAWSCAN_FIX_REPORT.md)

### 阶段 1：紧急修复（1-2 天）
1. 删除最危险端点（刷播放、绕过、私信、APP唤起）
2. SKILL.md 重写（去掉"只读"声明）
3. Cookie 端点默认禁用
4. 跨平台端点清理
5. 添加数据流向声明
6. 添加 API Key 安全章节
7. 收紧触发词

### 阶段 2：拆分（1 周）
将高风险 skill 拆分为只读/操作两个独立 skill：
- `maxhub-tiktok` → `maxhub-tiktok-analytics` + `maxhub-tiktok-utility`
- `maxhub-douyin` → `maxhub-douyin-analytics` + `maxhub-douyin-utility`

### 阶段 3：CI/CD 集成（2 周）
将 `clawhub scan` 集成到发布流程，CRITICAL 直接阻断发布。

---

## 🛠️ 使用方法

### 重新运行所有扫描
```bash
cd /Users/mac/Ai学习/skill
./clawhub_scan_reports/scripts/batch_scan_skills_v2.sh 1   # 1 并发
# 输出到 /tmp/clawhub_scans/，然后复制到 raw/
cp /tmp/clawhub_scans/*.json clawhub_scan_reports/raw/
```

### 解析查看结果
```bash
cd /Users/mac/Ai学习/skill
python3 clawhub_scan_reports/scripts/parse_scan_results.py    # 汇总
python3 clawhub_scan_reports/scripts/parse_scan_details.py     # 详情
```

### 验证修复效果
```bash
# 修复某 skill 后
clawhub scan ./maxhub-skills/maxhub-bilibili --json > new.json
python3 -c "
import json
with open('new.json') as f:
    d = json.load(f)
sp = d['report']['skillspector']
assert sp['severity'] != 'CRITICAL', f\"Still CRITICAL (score={sp['score']})\"
print(f\"✅ 修复验证: severity={sp['severity']}, score={sp['score']}\")
"
```

---

## 📈 扫描器关键指标

| 指标 | 值 |
|------|---|
| 平均扫描耗时 | 3-4 分钟/个（4 并发时） |
| 排队耗时 | 0-23 分钟（视服务端压力） |
| 推荐并发数 | 1（避免被限流） |
| 上报字段 | `report.clawscan.dimensions[*]` + `report.skillspector.issues[]` |
| 推荐阈值 | severity != CRITICAL, score < 50 |

---

**下一步：根据本目录的 4 份报告，对 skill 进行修复调整。修复后用 `clawhub scan` 重新验证。**