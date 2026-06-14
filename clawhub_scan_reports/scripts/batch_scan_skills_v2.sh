#!/bin/bash
# 修复版批量扫描 - 分离 stdout(JSON) 和 stderr(进度)
# 同时跳过已成功的（文件 > 1KB）

CONCURRENCY=${1:-2}
TARGET_DIR=${2:-/Users/mac/Ai学习/skill/maxhub-skills}
OUTPUT_DIR=${3:-/tmp/clawhub_scans}

mkdir -p "$OUTPUT_DIR"
echo "输出目录: $OUTPUT_DIR"
echo "并发数: $CONCURRENCY"
echo "目标: $TARGET_DIR"
echo "=========================================="

SKILLS=($(ls -d "$TARGET_DIR"/maxhub-* 2>/dev/null | xargs -n1 basename))
echo "发现 ${#SKILLS[@]} 个 skill"

scan_skill() {
  local skill=$1
  local out="$OUTPUT_DIR/${skill}.json"
  local log="$OUTPUT_DIR/${skill}.log"
  if [ -f "$out" ] && [ "$(stat -f%z "$out")" -gt 1000 ]; then
    # 检查文件不含 "Submitting scan" 污染
    if ! head -1 "$out" | grep -q "Submitting scan"; then
      echo "[$skill] 已存在有效报告, 跳过"
      return
    fi
  fi
  # 删除污染的文件
  rm -f "$out" "$log"
  echo "[$skill] 开始扫描..."
  local start=$(date +%s)
  # 只捕获 stdout 到 JSON 文件，stderr 到 log
  clawhub scan "$TARGET_DIR/$skill" --json > "$out" 2> "$log"
  local exit_code=$?
  local end=$(date +%s)
  local duration=$((end - start))
  # 验证 JSON 文件有效且未被污染
  if [ $exit_code -eq 0 ] && [ -f "$out" ] && [ "$(stat -f%z "$out")" -gt 1000 ]; then
    if ! head -1 "$out" | grep -q "Submitting scan"; then
      echo "[$skill] ✅ 完成 (${duration}s) -> $out"
      rm -f "$log"
      return
    fi
  fi
  echo "[$skill] ❌ 失败 (${duration}s, exit=$exit_code)"
  if [ -f "$log" ]; then
    echo "    错误日志: $log"
    tail -2 "$log" | sed 's/^/    /'
  fi
}

export -f scan_skill
export OUTPUT_DIR
export TARGET_DIR

printf '%s\n' "${SKILLS[@]}" | xargs -I{} -P "$CONCURRENCY" bash -c 'scan_skill "$@"' _ {}

echo "=========================================="
echo "全部完成! 报告目录: $OUTPUT_DIR"
ls -la "$OUTPUT_DIR" | tail -30