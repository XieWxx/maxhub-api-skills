#!/usr/bin/env python3
"""
精准删除 TikTok 的两个废弃 fetch_product_detail 段落
- 第1909行起的"## fetch_product_detail"使用 app/v3 路径（即将弃用）
- 第1935行起的"## fetch_product_detail"使用 shop/web 路径（已弃用）
"""
import os

path = "/Users/mac/Ai学习/skill/maxhub-skills/maxhub-tiktok/references/api-video.md"

with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# 找到两个 ## fetch_product_detail 段落的精确边界
import re
# 匹配 "## fetch_product_detail" 段（v1 弃用，app/v3 路径）
# 注意：v2, v3, v4 段不能删
# 使用唯一标识符定位

# 第一个废弃段落（app/v3 路径，1909-1934）
section1_start = content.find("## fetch_product_detail\n\n`GET /api/v1/tiktok/app/v3/fetch_product_detail`")
# 第二个废弃段落（shop/web 路径，1935-1983） - 但需小心别匹配 v2
section2_start = content.find("## fetch_product_detail\n\n`GET /api/v1/tiktok/app/v3/fetch_product_detail`\n\n**Full path:** /api/v1/tiktok/shop/web/fetch_product_detail")

print(f"section1_start: {section1_start}")
print(f"section2_start: {section2_start}")

# section1 结束于下一个 ## fetch_product_detail_v2
section1_end = content.find("## fetch_product_detail_v2", section1_start)
# section2 结束于下一个 ## fetch_product_detail_v2
section2_end = content.find("## fetch_product_detail_v2", section2_start + 1)

print(f"section1_end: {section1_end}")
print(f"section2_end: {section2_end}")

# 找到上一个非空行（删除前面的空行）
def find_real_start(content, idx):
  while idx > 0 and content[idx-1] in " \t\n":
    idx -= 1
    if content[idx-1] == "\n" and (idx-2 < 0 or content[idx-2] == "\n"):
      break
  return idx

# section1 实际开始
sec1_real = section1_start
# 向后看上一个空行
i = section1_start
while i > 0:
  if content[i-1] == "\n":
    # 检查上一行是否也是空行
    prev = i - 2
    while prev > 0 and content[prev] in " \t":
      prev -= 1
    if prev == 0 or content[prev] == "\n":
      # 找到连续空行的开始
      real_start = i
      while real_start > 0 and content[real_start-1] == "\n":
        real_start -= 1
      real_start += 1  # 保留一个 \n
      sec1_real = real_start
      break
  i -= 1

# section2 实际开始
sec2_real = section2_start
i = section2_start
while i > 0:
  if content[i-1] == "\n":
    prev = i - 2
    while prev > 0 and content[prev] in " \t":
      prev -= 1
    if prev == 0 or content[prev] == "\n":
      real_start = i
      while real_start > 0 and content[real_start-1] == "\n":
        real_start -= 1
      real_start += 1
      sec2_real = real_start
      break
  i -= 1

# 倒序删除
new_content = content
# 先删除 section2 (位置靠后)
if section2_end > 0:
  print(f"删除段落2: {sec2_real} - {section2_end}")
  new_content = new_content[:sec2_real] + new_content[section2_end:]

# 重新计算 section1 位置（因为 section2 已删）
section1_start = new_content.find("## fetch_product_detail\n\n`GET /api/v1/tiktok/app/v3/fetch_product_detail`")
section1_end = new_content.find("## fetch_product_detail_v2", section1_start)
sec1_real = section1_start
i = section1_start
while i > 0:
  if new_content[i-1] == "\n":
    prev = i - 2
    while prev > 0 and new_content[prev] in " \t":
      prev -= 1
    if prev == 0 or new_content[prev] == "\n":
      real_start = i
      while real_start > 0 and new_content[real_start-1] == "\n":
        real_start -= 1
      real_start += 1
      sec1_real = real_start
      break
  i -= 1
if section1_end > 0:
  print(f"删除段落1: {sec1_real} - {section1_end}")
  new_content = new_content[:sec1_real] + new_content[section1_end:]

with open(path, "w", encoding="utf-8") as f:
  f.write(new_content)

# 验证
print(f"\n原文件大小: {len(content)}")
print(f"新文件大小: {len(new_content)}")
print(f"删除行数: {(len(content) - len(new_content)) // 1}")

# 验证是否还有废弃的 fetch_product_detail
v1_count = new_content.count("`GET /api/v1/tiktok/app/v3/fetch_product_detail`")
shop_count = new_content.count("`GET /api/v1/tiktok/app/v3/fetch_product_detail`\n\n**Full path:** /api/v1/tiktok/shop/web/fetch_product_detail")
print(f"残留废弃引用: v1={v1_count}, shop={shop_count}")