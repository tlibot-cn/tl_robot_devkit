#!/usr/bin/env bash
# 一键自检（本技能 + 本 devkit 的文本类一致性）
#
# 检查项：
#   1. 技能包清单与零安装位一致（gen_manifest.py --check）
#   2. 版本核对（01-上位机 / 02-ROS2 / 版本对照表）
#   3. 头文件 ↔ pyi ↔ 手册 计数与基线一致
#   4. Markdown 相对链接无坏链
#   5. 文档索引是否过期（有索引时；过期只告警，不计失败）
#   6. 金标准问答（若 _维护/run_evals.py 存在）
#   7. 索引重建（默认跳过，--with-index 开启）
#
# 用法：
#   bash selfcheck.sh [--root <devkit>] [--with-index]
# 退出码：0 全通过；1 有失败

set -u

ROOT=""
WITH_INDEX=0
while [ $# -gt 0 ]; do
  case "$1" in
    --root) ROOT="$2"; shift 2 ;;
    --with-index) WITH_INDEX=1; shift ;;
    -h|--help) sed -n '2,16p' "$0"; exit 0 ;;
    *) echo "未知参数: $1"; exit 1 ;;
  esac
done

if [ -z "$ROOT" ]; then
  probe_dir="$(cd "$(dirname "$0")" && pwd)"
  while [ "$probe_dir" != "/" ] && [ ! -d "$probe_dir/01-上位机" ]; do
    probe_dir="$(dirname "$probe_dir")"
  done
  if [ -d "$probe_dir/01-上位机" ]; then
    ROOT="$probe_dir"
  else
    ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
  fi
fi
ROOT="$(cd "$ROOT" && pwd)"

# ---- 防呆：ROOT 必须是 devkit 根 ----
# 技能单独安装（不在 devkit 内）时，向上推三层会落到技能安装目录的上级，
# 接下来的检查会因为读不到 SKILL.md/00-总览 而报出误导性的“字段缺失”。
if [ ! -d "$ROOT/01-上位机" ] || [ ! -d "$ROOT/03-SKILL技能包" ]; then
  echo "[FAIL] --root 不是 devkit 根：$ROOT"
  echo "       缺少：01-上位机/ 或 03-SKILL技能包/"
  echo "       技能单独安装（不在 devkit 内）时请显式指定："
  echo "         bash <技能目录>/scripts/selfcheck.sh --root <devkit根>"
  exit 2
fi

# ---- 找 Python 3.10：优先 python3.10，其次任意 python3，最后 Windows py 启动器 ----
PY_BIN=""
PY_ARGS=""
for cand in python3.10 python3 python; do
  if command -v "$cand" >/dev/null 2>&1; then
    cand_ver="$("$cand" -c 'import sys;print("%d.%d"%sys.version_info[:2])' 2>/dev/null)"
    if [ "$cand_ver" = "3.10" ]; then PY_BIN="$cand"; break; fi
    [ -z "$PY_BIN" ] && PY_BIN="$cand"
  fi
done
if [ -z "$PY_BIN" ] && command -v py >/dev/null 2>&1; then
  if py -3.10 -c 'import sys' >/dev/null 2>&1; then
    PY_BIN="py"
    PY_ARGS="-3.10"
  fi
fi
if [ -z "$PY_BIN" ]; then echo "[FAIL] 找不到 python3 / py"; exit 1; fi

py_run() {
  if [ -n "$PY_ARGS" ]; then
    "$PY_BIN" $PY_ARGS "$@"
  else
    "$PY_BIN" "$@"
  fi
}

if ! py_run -c 'import sys;raise SystemExit(0 if sys.version_info[:2]==(3,10) else 1)' 2>/dev/null; then
  echo "[WARN] 当前 Python 不是 3.10：selfcheck 可继续，但 probe_api.py / 绑定导入需 3.10"
fi

SCRIPTS="$(cd "$(dirname "$0")" && pwd)"
KIT="$ROOT/03-SKILL技能包"
FAILS=0

run() {
  local name="$1"
  shift
  echo
  echo "== $name =="
  if "$@"; then
    :
  else
    echo "[FAIL] $name"
    FAILS=$((FAILS + 1))
  fi
}

if [ -f "$KIT/_维护/gen_manifest.py" ]; then
  run "技能包清单" py_run "$KIT/_维护/gen_manifest.py" --check
else
  echo "[INFO] 未找到 gen_manifest.py（独立使用技能包时跳过清单核对）"
fi

run "版本核对" py_run "$SCRIPTS/check_versions.py" --root "$ROOT"
run "文档一致性" py_run "$SCRIPTS/check_docs_consistency.py" --root "$ROOT"
run "坏链检查" py_run "$SCRIPTS/check_links.py" --root "$ROOT"

if [ -f "$ROOT/.tl-devkit/doc-index.jsonl" ]; then
  echo
  echo "== 索引过期检查 =="
  if ! py_run "$SCRIPTS/gen_doc_index.py" --root "$ROOT" --check-stale; then
    echo "[WARN] 索引过期不影响交付，建议重建（不计入失败）"
  fi
else
  echo
  echo "[INFO] 无文档索引，跳过过期检查（可 gen_doc_index.py --build）"
fi

if [ -f "$KIT/_维护/run_evals.py" ]; then
  run "金标准问答" py_run "$KIT/_维护/run_evals.py" --root "$ROOT"
fi

if [ "$WITH_INDEX" -eq 1 ]; then
  run "文档索引重建" py_run "$SCRIPTS/gen_doc_index.py" --root "$ROOT" --build
fi

echo
echo "===== 汇总 ====="
if [ "$FAILS" -eq 0 ]; then
  echo "[PASS] 自检全部通过"
  exit 0
fi
echo "[FAIL] $FAILS 项失败"
exit 1
