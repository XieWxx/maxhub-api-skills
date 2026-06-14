#!/usr/bin/env python3
"""
清理废弃 API 接口 - 通过 ## 段落标识符定位
"""
import os, re

def remove_sections_by_header(file_path, target_headers, verify_contains=None):
  """从文件中删除以特定 ## 标题开始的整段。
  target_headers: 要删除的 ## 标题列表
  """
  if not os.path.exists(file_path):
    print(f"SKIP: {file_path} not found")
    return 0

  with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

  # 找到所有 ## 段落起始行
  sections = []  # [(header_line, start_idx, end_idx)]
  for i, line in enumerate(lines):
    m = re.match(r"^##\s+(\S+)", line)
    if m:
      header = m.group(1)
      sections.append((header, i, None))

  # 计算每个段落的结束位置（下一个 ## 之前）
  for i in range(len(sections)):
    if i + 1 < len(sections):
      sections[i] = (sections[i][0], sections[i][1], sections[i+1][1])
    else:
      sections[i] = (sections[i][0], sections[i][1], len(lines))

  # 找出要删除的段落
  to_delete = []
  for header, start, end in sections:
    if header in target_headers:
      to_delete.append((header, start, end))

  if not to_delete:
    print(f"{file_path}: 没有找到目标段落")
    return 0

  # 验证
  for header, start, end in to_delete:
    content = "".join(lines[start:end])
    if verify_contains and verify_contains not in content:
      print(f"  WARN: 段落 {header} 不包含 '{verify_contains}', 跳过")
      continue
    # 删除时保留前面的空行
    # 找到该段落向前最近的非空行
    real_start = start
    while real_start > 0 and lines[real_start-1].strip() == "":
      real_start -= 1
    # 如果前面有非空行，删除其后的空行
    if real_start > 0:
      prev_nonempty = real_start - 1
      while prev_nonempty > 0 and lines[prev_nonempty].strip() == "":
        prev_nonempty -= 1
      real_start = prev_nonempty + 1

    deleted_count = end - real_start
    to_delete_lines = lines[real_start:end]
    print(f"  删除 {header}: {real_start+1}-{end} (共 {deleted_count} 行)")

  # 倒序删除以避免索引错位
  to_delete_sorted = sorted(to_delete, key=lambda x: -x[1])
  for header, start, end in to_delete_sorted:
    # 重新计算 real_start
    real_start = start
    while real_start > 0 and lines[real_start-1].strip() == "":
      real_start -= 1
    if real_start > 0:
      prev_nonempty = real_start - 1
      while prev_nonempty > 0 and lines[prev_nonempty].strip() == "":
        prev_nonempty -= 1
      real_start = prev_nonempty + 1
    del lines[real_start:end]

  with open(file_path, "w", encoding="utf-8") as f:
    f.writelines(lines)
  return len(to_delete)

# ── 配置 ──
TARGETS = [
  # (file_path, target_headers_list)
  # TikTok - api-video.md: 删除 fetch_product_detail v1（v2, v3, v4 保留）
  # 用精准文本匹配处理（因为两个同名段落）
]

total = 0
for path, headers in TARGETS:
  print(f"\n=== {path} ===")
  n = remove_sections_by_header(path, headers)
  total += n

print(f"\n总共删除 {total} 个废弃段落")