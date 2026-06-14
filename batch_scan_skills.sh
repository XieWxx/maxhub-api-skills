#!/bin/bash
# 并行批量扫描本地 skill
# 用法: ./batch_scan_skills.sh [并发数] [目标目录]
# 默认并发=4, 目标=maxhub-skills

CONCURRENCY=${1:-4}
TARGET_DIR=${2:-/Users/mac/Ai学习/skill/maxhub-skills}
OUTPUT_DIR=${3:-/tmp/clawhub_scans}

mkdir -p "$OUTPUT_DIR"
echo "输出目录: $OUTPUT_DIR"
echo "并发数: $CONCURRENCY"
echo "目标: $TARGET_DIR"
echo "=========================================="

# 列出所有 skill
SKILLS=($(ls -d "$TARGET_DIR"/maxhub-* 2>/dev/null | xargs -n1 basename))
echo "发现 ${#SKILLS[@]} 个 skill:"
printf '  - %s\n' "${SKILLS[@]}"
echo "=========================================="

# 扫描函数
scan_skill() {
  local skill=$1
  local out="$OUTPUT_DIR/${skill}.json"
  if [ -f "$out" ] && [ -s "$out" ]; then
    echo "[$skill] 已存在报告, 跳过"
    return
  fi
  echo "[$skill] 开始扫描..."
  local start=$(date +%s)
  clawhub scan "$TARGET_DIR/$skill" --json > "$out" 2>&1
  local exit_code=$?
  local end=$(date +%s)
  local duration=$((end - start))
  if [ $exit_code -eq 0 ]; then
    echo "[$skill] ✅ 完成 (${duration}s) -> $out"
  else
    echo "[$skill] ❌ 失败 (${duration}s, exit=$exit_code) -> $out"
  fi
}

export -f scan_skill
export OUTPUT_DIR
export TARGET_DIR

# 用 xargs 控制并发
printf '%s\n' "${SKILLS[@]}" | xargs -I{} -P "$CONCURRENCY" bash -c 'scan_skill "$@"' _ {}

echo "=========================================="
echo "全部完成! 报告目录: $OUTPUT_DIR"
ls -la "$OUTPUT_DIR" | tail -30