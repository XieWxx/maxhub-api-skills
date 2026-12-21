#!/usr/bin/env python3
"""
Skill 仓库一致性校验脚本。

用法:
  python scripts/validate.py            # 仅 FAIL 阻断（CI 默认模式）
  python scripts/validate.py --strict   # WARN 也视为失败
  python scripts/validate.py --json     # 输出机器可读结果
  python scripts/validate.py --only=yaml,atoms   # 只跑指定检查项

检查项:
  auth      curl 示例鉴权
  routing   触发词、跨文件引用、结构化步骤和微信接力字段
  yaml      YAML 可解析 + 重复 key
  listing   发布所需的顶层版本号和中英文名称、描述
  version   版本一致性（_meta / frontmatter / whitelist / skills.json / README）
  slug      slug 一致性（_meta / whitelist / 目录名）
  atoms     atoms.endpoint_id ⊆ whitelist.id，且端点 id 不重复
  entrypoint 安装后的执行入口与依赖
  links     SKILL.md 和 GUIDE.md 引用的 references/*.md 是否存在（断链）
  recipe    recipes 的 Atomic Steps 引用的 atom 是否存在
  heading   GUIDE.md 一级章节编号是否连续
  error     错误处理是否把 404 混入 401/402/403
  field     已合并字段（cookie_warning / cookie_required）是否残留
  params    required / optional 是否有重复或交集
  domain    GUIDE.md 分域端点数是否与路由表统计一致

退出码: 0 = 通过；1 = 存在 FAIL（strict 模式下 WARN 也算失败）
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIRS = sorted(d for d in ROOT.iterdir() if d.is_dir() and d.name.startswith("maxhub-"))

FAIL, WARN = "FAIL", "WARN"
results = []  # (level, skill, check, message)


def add(level, skill, check, msg):
  results.append({"level": level, "skill": skill, "check": check, "message": msg})


class UniqueKeyLoader(yaml.SafeLoader):
  """遇到重复 key 直接抛错的 YAML Loader。"""

  def construct_mapping(self, node, deep=False):
    seen = set()
    for key_node, _ in node.value:
      key = self.construct_object(key_node, deep=deep)
      if key in seen:
        raise yaml.constructor.ConstructorError(
          None, None, f"duplicate key '{key}'", key_node.start_mark
        )
      seen.add(key)
    return super().construct_mapping(node, deep)


def load_yaml(path):
  """解析 YAML，返回 (data, error)。"""
  try:
    return yaml.load(path.read_text(encoding="utf-8"), Loader=UniqueKeyLoader), None
  except yaml.constructor.ConstructorError as e:
    return None, f"重复 key: {e.problem} @ L{e.problem_mark.line + 1}"
  except Exception as e:  # noqa: BLE001  YAML 语法错误统一报告
    return None, f"解析失败: {str(e).splitlines()[0][:120]}"


def parse_frontmatter(path):
  """解析 SKILL.md 的 YAML frontmatter。"""
  text = path.read_text(encoding="utf-8")
  m = re.match(r"^---\n(.*?)\n---", text, re.S)
  if not m:
    return {}, text
  try:
    return (yaml.safe_load(m.group(1)) or {}), text
  except Exception:  # noqa: BLE001  frontmatter 异常不阻断主流程
    return {}, text


def blocks(text):
  """按 `  - id:` 切分白名单端点块，返回 (id, block_text)。"""
  out = []
  for part in re.split(r"\n  - id: ", text)[1:]:
    out.append((part.split("\n", 1)[0].strip(), part))
  return out


# ---------- 各项检查 ----------

def check_yaml(skill):
  """YAML 可解析且无重复 key。"""
  for p in skill.rglob("*.yaml"):
    data, err = load_yaml(p)
    if err:
      add(FAIL, skill.name, "yaml", f"{p.relative_to(skill)}: {err}")
  for p in skill.rglob("*.json"):
    if p.stat().st_size > 2_000_000:
      continue
    try:
      json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=_dup_hook)
    except ValueError as e:
      if "duplicate" in str(e):
        add(FAIL, skill.name, "yaml", f"{p.relative_to(skill)}: {e}")


def _dup_hook(pairs):
  keys = [k for k, _ in pairs]
  dup = {k for k in keys if keys.count(k) > 1}
  if dup:
    raise ValueError(f"duplicate keys: {dup}")
  return dict(pairs)


LISTING_FIELDS = ("version", "display_name", "display_name_en", "description_zh", "description_en")


def check_listing(skill):
  fm, _ = parse_frontmatter(skill / "SKILL.md")
  for field in LISTING_FIELDS:
    value = fm.get(field)
    if not isinstance(value, str) or not value.strip():
      add(FAIL, skill.name, "listing", f"SKILL.md 顶层 {field} 必须是非空字符串")
  nested = (fm.get("metadata") or {}).get("version")
  if nested and nested != fm.get("version"):
    add(FAIL, skill.name, "listing", "version 与 metadata.version 不一致")


def check_version(skill):
  """版本号在多处元数据中应一致。"""
  versions = {}
  meta = skill / "_meta.json"
  if meta.exists():
    try:
      versions["_meta.json"] = str(json.loads(meta.read_text(encoding="utf-8")).get("version", ""))
    except Exception:  # noqa: BLE001
      pass
  fm, _ = parse_frontmatter(skill / "SKILL.md")
  registry = json.loads((ROOT / "skills.json").read_text(encoding="utf-8"))
  matches = [row for row in registry["skills"] if row.get("directory") == skill.name]
  if len(matches) != 1 or not matches[0].get("version"):
    add(FAIL, skill.name, "version", "skills.json 需要唯一且带版本号的目录记录")
  else:
    versions["skills.json"] = matches[0]["version"]
  md_ver = (fm.get("metadata") or {}).get("version") or fm.get("version")
  if md_ver:
    versions["SKILL.md"] = str(md_ver)
  wl = skill / "references" / "endpoints_whitelist.yaml"
  if wl.exists():
    data, _ = load_yaml(wl)
    if data and data.get("version"):
      versions["whitelist"] = str(data["version"])
  uniq = {v for v in versions.values() if v}
  if len(uniq) > 1:
    detail = ", ".join(f"{k}={v}" for k, v in versions.items())
    add(WARN, skill.name, "version", f"版本不一致: {detail}")


def check_slug(skill):
  """检查安装目录、展示入口和执行配置使用同一技能标识。"""
  fm, _ = parse_frontmatter(skill / "SKILL.md")
  platform = (fm.get("metadata") or {}).get("openclaw", {}).get("platform", "")
  expected = f"maxhub-{platform}-search"
  registry = json.loads((ROOT / "skills.json").read_text(encoding="utf-8"))
  rows = [row for row in registry["skills"] if row.get("directory") == skill.name]
  row = rows[0] if len(rows) == 1 else {}
  try:
    meta = json.loads((skill / "_meta.json").read_text(encoding="utf-8"))
  except (OSError, ValueError):
    meta = {}
  whitelist, _ = load_yaml(skill / "references/endpoints_whitelist.yaml")
  risk, _ = load_yaml(skill / "risk_rules.yaml")
  ids = {
    "目录": skill.name, "SKILL.name": fm.get("name"), "SKILL.slug": fm.get("slug"),
    "_meta.slug": meta.get("slug"), "whitelist.skill": (whitelist or {}).get("skill"),
    "risk_rules.platform": (risk or {}).get("platform"),
    "skills.name": row.get("name"), "skills.slug": row.get("slug"),
    "skills.directory": row.get("directory"),
  }
  mismatches = [key for key, value in ids.items() if value != expected]
  if mismatches:
    add(FAIL, skill.name, "slug", f"技能标识应为 {expected}，请检查 {', '.join(mismatches)}")


def _whitelist_ids(skill):
  wl = skill / "references" / "endpoints_whitelist.yaml"
  if not wl.exists():
    return [], ""
  text = wl.read_text(encoding="utf-8")
  return [bid for bid, _ in blocks(text)], text


def check_atoms(skill):
  """atoms 的 endpoint_id 必须存在于白名单，且白名单 id 不重复。"""
  ids, _ = _whitelist_ids(skill)
  dup = {x for x in set(ids) if ids.count(x) > 1}
  if dup:
    add(FAIL, skill.name, "atoms", f"白名单端点 id 重复: {sorted(dup)[:5]}")
  atoms = skill / "references" / "atoms" / "_index.md"
  if not atoms.exists():
    return
  idset = set(ids)
  bad = []
  for line in atoms.read_text(encoding="utf-8").splitlines():
    if not line.lstrip().startswith("|"):
      continue
    cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
    # 仅处理 8 列映射表：atom_id | endpoint_id | file | ...
    if len(cells) >= 8 and re.match(r"^[a-z0-9_]+$", cells[1]) and cells[1] != "endpoint_id":
      if cells[1] not in idset:
        bad.append(f"{cells[0]}->{cells[1]}")
  if bad:
    add(FAIL, skill.name, "atoms", f"atoms 引用了白名单不存在的端点 {len(bad)} 处: {bad[:5]}")


def guide_text(skill):
  guide = skill / "GUIDE.md"
  return guide.read_text(encoding="utf-8") if guide.is_file() else ""


def check_entrypoint(skill):
  fm, text = parse_frontmatter(skill / "SKILL.md")
  body = text.split("---\n", 2)[-1]
  entry = fm.get("metadata", {}).get("openclaw", {}).get("agentUse", {}).get("entrypoint", "")
  if "(GUIDE.md)" not in body or not entry.startswith("GUIDE.md "):
    add(FAIL, skill.name, "entrypoint", "入口未指向 GUIDE.md")
  claw = fm.get("metadata", {}).get("openclaw", {})
  if (claw.get("requires") or {}).get("env") or (claw.get("requires") or {}).get("bins"):
    add(FAIL, skill.name, "entrypoint", "MCP 不应强制本地直连依赖")
  guide = guide_text(skill)
  ui = skill / "agents/openai.yaml"
  config, error = load_yaml(ui)
  interface = (config or {}).get("interface", {})
  if (error or not 25 <= len(interface.get("short_description", "")) <= 64
      or interface.get("display_name") != fm.get("display_name")
      or "$" + fm.get("name", "") not in interface.get("default_prompt", "")):
    add(FAIL, skill.name, "entrypoint", "展示信息或推荐提问不匹配")
  intro = guide.split("## 0. 能力速览")[0]
  routes = re.findall(r"(?m)^\| [^|]+ \| (`[^|]+`) \|", intro)
  if len(routes) != 3:
    add(FAIL, skill.name, "entrypoint", "首页三条示例缺少执行计划")
  ids, _ = _whitelist_ids(skill)
  for route in routes:
    for ref in re.findall(r"`(\w+)`", route):
      if ref not in ids:
        add(FAIL, skill.name, "entrypoint", f"执行入口引用未登记端点 {ref}")
  for marker in ("## 0. 能力速览", "## 3. 一键安装", "### MCP 连接", "## 4. 使用指南",
                 "references/recipes/_index.md", "references/endpoints_whitelist.yaml", "curl -"):
    if marker not in guide:
      add(FAIL, skill.name, "entrypoint", f"GUIDE.md 缺少 {marker}")
  for file in ("scripts/request.py", "COMPLIANCE_GATE.md", "risk_rules.yaml", "references/param-mappings.md",
               "references/endpoints_whitelist.yaml", "references/atoms/_index.md",
               "references/recipes/_index.md"):
    if not (skill / file).is_file():
      add(FAIL, skill.name, "entrypoint", f"缺少执行文件 {file}")


def check_links(skill):
  """GUIDE.md 中引用的 references 文件必须存在。"""
  text = guide_text(skill) + "\n" + (skill / "SKILL.md").read_text(encoding="utf-8")
  refs = set(re.findall(r"references/[\w\-/]+\.md", text))
  missing = [r for r in refs if not (skill / r).exists()]
  if missing:
    add(FAIL, skill.name, "links", f"断链 {len(missing)} 处: {sorted(missing)[:5]}")


def check_recipe(skill):
  """recipes 的 Atomic Steps 表中第 2 列 atom 必须存在。"""
  atoms_file = skill / "references" / "atoms" / "_index.md"
  if not atoms_file.exists():
    return
  atom_ids = set()
  for line in atoms_file.read_text(encoding="utf-8").splitlines():
    if not line.lstrip().startswith("|"):
      continue
    cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
    if len(cells) >= 8 and re.match(r"^[a-z0-9_]+$", cells[0]):
      atom_ids.add(cells[0])
  bad = []
  for f in (skill / "references" / "recipes").glob("*.md"):
    if f.name == "_index.md":
      continue
    text = f.read_text(encoding="utf-8")
    # 只解析 "### Atomic Steps" 到下一个三级标题之间的表格，避免误读参数表
    for m in re.finditer(r"(?ms)^### Atomic Steps\s*$(.*?)(?=^### |\Z)", text):
      for line in m.group(1).splitlines():
        if not line.lstrip().startswith("|"):
          continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[1] in ("atom", "atom_id", "---"):
          continue
        if set(cells[1]) <= {"-", ":"}:
          continue
        if re.match(r"^[a-z][a-z0-9_]+$", cells[1]) and cells[1] not in atom_ids:
          bad.append(f"{f.name}:{cells[1]}")
  if bad:
    add(WARN, skill.name, "recipe", f"recipe 引用了未定义 atom {len(bad)} 处: {sorted(set(bad))[:5]}")


def check_heading(skill):
  """GUIDE.md 的一级章节编号应从 0 或 1 开始连续递增。"""
  nums = [int(m) for m in re.findall(r"(?m)^## (\d+)\.", guide_text(skill))]
  if not nums:
    return
  start = nums[0]
  if start not in (0, 1) or nums != list(range(start, start + len(nums))):
    add(WARN, skill.name, "heading", f"章节编号不连续: {nums}")


def check_error(skill):
  """404 不应与 401/402/403 归为同一处理组。"""
  text = guide_text(skill)
  if re.search(r"401\s*/\s*402\s*/\s*404|404\s*/\s*410[^\n]*STOP\s*（认证|404[^\n]{0,20}额度", text):
    add(FAIL, skill.name, "error", "404 被错误归入认证/额度错误组")
  # 404 与 410 应走防臆造自检
  if "404" in text and "防臆造" not in text:
    add(WARN, skill.name, "error", "出现 404 但缺少防臆造自检说明")


def check_field(skill):
  """已合并的旧字段不应残留。"""
  for p in skill.rglob("*"):
    if p.is_file() and p.suffix in (".yaml", ".md", ".json"):
      t = p.read_text(encoding="utf-8", errors="ignore")
      if "cookie_warning" in t or "cookie_required" in t:
        add(FAIL, skill.name, "field", f"{p.relative_to(skill)} 残留旧字段 cookie_warning/cookie_required")


def check_params(skill):
  """required / optional 不应有重复项或交集。"""
  _, text = _whitelist_ids(skill)
  for eid, blk in blocks(text):
    rm = re.search(r"(?m)^\s+required:\s*\[(.*?)\]\s*$", blk)
    om = re.search(r"(?m)^\s+optional:\s*\[(.*?)\]\s*$", blk)
    if not (rm or om):
      continue
    req = [x.strip() for x in rm.group(1).split(",") if x.strip()] if rm else []
    opt = [x.strip() for x in om.group(1).split(",") if x.strip()] if om else []
    if len(req) != len(set(req)) or len(opt) != len(set(opt)):
      add(FAIL, skill.name, "params", f"{eid}: required/optional 内存在重复项")
    inter = set(req) & set(opt)
    if inter:
      add(FAIL, skill.name, "params", f"{eid}: required 与 optional 交集 {sorted(inter)}")


def check_domain(skill):
  """GUIDE.md 中（N 端点）应与路由表统计一致。"""
  pm = skill / "references" / "param-mappings.md"
  if not pm.exists():
    return
  pairs = set()
  for line in pm.read_text(encoding="utf-8").splitlines():
    if not line.lstrip().startswith("|"):
      continue
    cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
    files = [c for c in cells if re.match(r"^[a-z0-9_/]*\.md$", c)]
    eps = [c for c in cells if re.match(r"^[a-z0-9_]+$", c)
           and c.upper() not in ("GET", "POST", "PUT", "DELETE")
           and c not in ("low", "high", "medium", "critical")]
    if files and eps:
      pairs.add((eps[0], files[0]))
  if not pairs:
    return
  import collections
  dom = collections.Counter(f.split("/")[0].replace(".md", "") for _, f in pairs)
  text = guide_text(skill)
  for line in text.splitlines():
    m = re.search(r"references/([a-z_]+)(?:\.md|/_index\.md)", line)
    if not m:
      continue
    key = m.group(1)
    nm = re.search(r"[（(]\s*(\d+)\s*个?端点\s*[)）]", line)
    if nm and key in dom and int(nm.group(1)) != dom[key]:
      add(WARN, skill.name, "domain", f"{key}: GUIDE.md 写 {nm.group(1)}，路由表实际 {dom[key]}")


# 基准清单索引：path -> {METHOD}，由 --baseline 注入
BASELINE = {}
# 基准清单未覆盖的平台仅报告 WARN（当前无）
OUTSIDE_BASELINE = set()


def check_baseline(skill):
  """白名单端点必须存在于基准清单（path + method）。未注入基准时跳过。"""
  if not BASELINE:
    return
  _, text = _whitelist_ids(skill)
  bad = []
  for eid, blk in blocks(text):
    pm = re.search(r"(?m)^\s+path:\s*(\S+)", blk)
    mm = re.search(r"(?m)^\s+method:\s*(\S+)", blk)
    if not (pm and mm):
      continue
    path = pm.group(1).strip("\"' ").rstrip("/")
    method = mm.group(1).upper()
    if "maxhub/balance" in path:  # 自有端点，不在基准清单
      continue
    if path not in BASELINE:
      bad.append(f"{eid} 路径不存在 {path}")
    elif method not in BASELINE[path]:
      bad.append(f"{eid} method 不符 {method}（基准={sorted(BASELINE[path])}）")
  if bad:
    level = WARN if skill.name in OUTSIDE_BASELINE else FAIL
    add(level, skill.name, "baseline", f"{len(bad)} 个端点不在基准: {bad[:3]}")


def check_cap_count(skill):
  """§0 能力速览中的端点数应与白名单实际数量一致。"""
  t = guide_text(skill)
  m = re.search(r"已接入\*\*：(\d+) 个端点", t)
  wl = skill / "references" / "endpoints_whitelist.yaml"
  if not m or not wl.exists():
    return
  n = len(re.findall(r"(?m)^  - id:", wl.read_text(encoding="utf-8")))
  if int(m.group(1)) != n:
    add(WARN, skill.name, "cap_count", f"§0 端点数 {m.group(1)} ≠ 白名单 {n}")


def check_auth(skill):
  for n, line in enumerate(guide_text(skill).splitlines(), 1):
    if "curl " in line and "https://www.aconfig.cn/api/" in line:
      if not re.search(r'-H "Authorization: Bearer \$\{MAXHUB_API_KEY:\?[^}]+\}"', line):
        add(FAIL, skill.name, "auth", f"GUIDE.md:{n} curl 缺少带空值检查的 Bearer 鉴权")


def check_routing(skill):
  refs = skill / "references"
  recipes = refs / "recipes"
  index = recipes / "_index.md"
  atoms = refs / "atoms/_index.md"
  if not index.exists() or not atoms.exists():
    add(FAIL, skill.name, "routing", "缺少 Recipe 或 Atom 索引")
    return
  triggers = {}
  column = None
  graph = []
  listed = {}
  definitions = {}
  for line in index.read_text().splitlines():
    cells = [x.strip() for x in line.strip("|").split("|")]
    if cells[0] == "recipe_id" and "trigger_keywords" in cells:
      column = cells.index("trigger_keywords")
    elif column is not None and len(cells) > column and re.fullmatch(r"\w+", cells[0]):
      destinations = [x for x in cells if x.startswith("recipes/")]
      if len(destinations) != 1 or cells[0] in listed:
        add(FAIL, skill.name, "routing", f"无效或重复任务索引 {cells[0]}")
      else:
        listed[cells[0]] = destinations[0]
      for word in re.findall(r'"([^"]+)"', cells[column]):
        other = triggers.setdefault(word.casefold(), cells[0])
        if other != cells[0]:
          add(FAIL, skill.name, "routing", f"触发词 {word} 重复: {other}, {cells[0]}")
    elif len(cells) == 4 and cells[0].startswith("`"):
      graph.append(cells)
  if not triggers:
    add(FAIL, skill.name, "routing", "未识别 trigger_keywords 表")

  targets = set()
  for line in atoms.read_text().splitlines():
    cells = [x.strip(" `") for x in line.strip("|").split("|")]
    if len(cells) >= 8:
      targets.update((cells[2], name) for name in cells[:2])
  atom_names = {name for _, name in targets}
  inputs = {}
  bindings = {}
  for path in recipes.glob("*.md"):
    text = path.read_text()
    for file, name in re.findall(r"cross_ref:([\w/-]+\.md)(?:#([\w-]+))?", text):
      if (name and (file, name) not in targets) or not (refs / file).is_file():
        add(FAIL, skill.name, "routing", f"{path.name} 无效引用 {file}#{name}")
    for key, part in re.findall(r"(?ms)^## (?:Recipe: )?([a-z0-9_]+) [^\n]+\n(.*?)(?=^## |\Z)", text):
      if key in definitions:
        add(FAIL, skill.name, "routing", f"重复任务定义 {key}")
      definitions[key] = "recipes/" + path.name
      for atom in re.findall(r"(?m)^\d+\. `(\w+)`", part):
        if atom not in atom_names:
          add(FAIL, skill.name, "routing", f"{key} 引用了未知步骤 {atom}")
      table = part.partition("### Inputs")[2].partition("### ")[0]
      inputs[key] = dict(re.findall(r"(?m)^\| (\w+) \| ([^|]+?) \|", table))
      steps = re.findall(r"(?m)^\| s?\d+ \| ([^|]+) \| ([^|]+) \|", part)
      bindings[key] = {arg for _, params in steps for arg in re.findall(r"\$inputs\.(\w+)", params)}
      if len(steps) != len(set(steps)):
        add(FAIL, skill.name, "routing", f"{key} 重复调用相同 atom 和参数")
      for atom, params in steps:
        if atom.strip(" `").split("#")[-1] not in atom_names:
          add(FAIL, skill.name, "routing", f"{key} 引用了未知步骤 {atom}")
        if skill.name in ("maxhub-wechat-mp-search", "maxhub-wechat-channels-search"):
          simple = {
            "search_wechat", "get_video_detail", "get_collections", "get_collection_videos",
            "get_mp_profile", "get_mp_articles", "get_related", "get_channel_info",
            "get_share_url", "get_live_history", "get_live_detail", "get_ch_profile",
            "get_video_comments", "sph_to_username",
          }
          if atom.split("#")[-1] in simple and not re.search(r"\braw=false\b", params):
            add(FAIL, skill.name, "routing", f"{key} 的 {atom} 读取精简字段时须传 raw=false")
        for arg in re.findall(r"\$inputs\.(\w+)", params):
          if arg not in inputs[key]:
            add(FAIL, skill.name, "routing", f"{key} 未声明输入 {arg}")

  for key in sorted(set(listed) | set(definitions)):
    if listed.get(key) != definitions.get(key):
      add(FAIL, skill.name, "routing",
          f"索引与定义不符 {key}: {listed.get(key)} → {definitions.get(key)}")
  for file, key in re.findall(r"references/(recipes/[\w-]+\.md)#(\w+)", guide_text(skill)):
    if definitions.get(key) != file:
      add(FAIL, skill.name, "routing", f"指南指向错误 {file}#{key}")

  # 微信两包采用相同的 Inputs 表及接力图格式。其他平台的接力图含隐式转换。
  if skill.name in ("maxhub-wechat-mp-search", "maxhub-wechat-channels-search"):
    if not graph:
      add(FAIL, skill.name, "routing", "缺少微信接力图")
    for source, output, downstream, handoff in graph:
      fields = set(re.findall(r"`(\w+)`", handoff))
      available = set(re.findall(r"`(\w+)`", output))
      if not fields <= available or source.split("`")[1] not in inputs:
        add(FAIL, skill.name, "routing", f"{source} 未声明接力输出 {handoff}")
      for dest in re.findall(r"`(\w+)`\s*\(", downstream):
        args = inputs.get(dest, {})
        required = {k for k, flag in args.items() if flag == "✓"}
        used = fields.intersection(args)
        if not used or not required <= fields or not used <= bindings.get(dest, set()):
          add(FAIL, skill.name, "routing", f"{source} → {dest} 接力字段不匹配: {handoff}")


CHECKS = {
  "listing": check_listing, "entrypoint": check_entrypoint,
  "auth": check_auth, "routing": check_routing,
  "yaml": check_yaml, "version": check_version, "slug": check_slug, "atoms": check_atoms,
  "links": check_links, "recipe": check_recipe, "heading": check_heading, "error": check_error,
  "field": check_field, "params": check_params, "domain": check_domain,
  "baseline": check_baseline, "cap_count": check_cap_count,
}


def main():
  ap = argparse.ArgumentParser(description="Skill 仓库一致性校验")
  ap.add_argument("--strict", action="store_true", help="WARN 也视为失败")
  ap.add_argument("--json", action="store_true", help="输出 JSON")
  ap.add_argument("--only", default="", help="逗号分隔的检查项，如 yaml,atoms")
  ap.add_argument("--baseline", default="", help="基准清单 JSON 路径，提供后启用 baseline 检查")
  args = ap.parse_args()

  global BASELINE
  if args.baseline:
    try:
      data = json.loads(Path(args.baseline).read_text(encoding="utf-8"))
      for e in data.get("endpoints", []):
        p = (e.get("endpoint_uri") or "").rstrip("/")
        if p:
          BASELINE.setdefault(p, set()).add((e.get("method") or "").upper())
    except Exception as e:  # noqa: BLE001  基准文件异常直接终止
      print(f"基准文件读取失败: {e}")
      sys.exit(1)

  names = [n for n in args.only.split(",") if n] or list(CHECKS)
  unknown = [n for n in names if n not in CHECKS]
  if unknown:
    print(f"未知检查项: {unknown}，可选: {list(CHECKS)}")
    sys.exit(1)

  for skill in SKILL_DIRS:
    for name in names:
      CHECKS[name](skill)

  fails = [r for r in results if r["level"] == FAIL]
  warns = [r for r in results if r["level"] == WARN]

  if args.json:
    print(json.dumps({"fails": fails, "warns": warns, "skills": len(SKILL_DIRS)},
                     ensure_ascii=False, indent=2))
  else:
    for r in fails:
      print(f"[FAIL] {r['skill']:<22} {r['check']:<8} {r['message']}")
    for r in warns:
      print(f"[WARN] {r['skill']:<22} {r['check']:<8} {r['message']}")
    print(f"\n汇总: {len(SKILL_DIRS)} 个 skill · {len(fails)} FAIL · {len(warns)} WARN")
    print("结果: " + ("失败" if fails or (args.strict and warns) else "通过"))

  if fails or (args.strict and warns):
    sys.exit(1)


if __name__ == "__main__":
  main()
