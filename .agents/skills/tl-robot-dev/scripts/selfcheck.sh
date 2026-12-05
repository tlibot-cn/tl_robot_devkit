#!/usr/bin/env bash
# 一键自检（本技能 + 本 devkit 的文本类一致性）
#
# 检查项：
#   1. 技能包清单与零安装位一致（gen_manifest.py --check）
#   2. 版本核对（01-上位机 / 02-ROS2 / 版本对照表）
#   3. 头文件 ↔ pyi ↔ 手册 计数与基线一致
#   4. Markdown 相对链接无坏链
#   5. 文档索引是否过期（有索引时）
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
  d="$(cd "$(dirname "$0")" && pwd)"
  while [ "$d" != "/" ] && [ ! -d "$d/01-上位机" ]; do d="$(dirname "$d")"; done
  if [ -d "$d/01-上位机" ]; then ROOT="$d"; else ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"; fi
fi
ROOT="$(cd "$ROOT" && pwd)"

PYBIN=""
# 优先 3.10（与 SDK 绑定一致），没有时退而使用任意可运行的 python3。
# selfcheck 只做文本类检查（清单/版本/一致性/坏链/索引），不需要 3.10；
# 真正需要 3.10 的是 probe_api.py 与 check_build_*.sh 的绑定导入那一段。
for c in "py -3.10" python3.10 python3 python; do
  if command -v "${c%% *}" >/dev/null 2>&1; then
    if $c -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' >/dev/null 2>&1; then
      PYBIN="$c"; break
    fi
  fi
done
if [ -z "$PYBIN" ]; then
  echo "[FAIL] 找不到可用的 Python 3.8+（Python 3.10 仅绑定导入/探针需要）"
  exit 1
fi
PY() { $PYBIN "$@"; }
echo "python : $PYBIN -> $($PYBIN -c 'import sys;print(sys.executable)' 2>/dev/null)"
if ! $PYBIN -c 'import sys; sys.exit(0 if sys.version_info[:2] == (3, 10) else 1)' 2>/dev/null; then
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
  run "技能包清单" PY "$KIT/_维护/gen_manifest.py" --check
else
  echo "[INFO] 未找到 gen_manifest.py（独立使用技能包时跳过清单核对）"
fi

run "版本核对" PY "$SCRIPTS/check_versions.py" --root "$ROOT"
run "文档一致性" PY "$SCRIPTS/check_docs_consistency.py" --root "$ROOT"
run "坏链检查" PY "$SCRIPTS/check_links.py" --root "$ROOT"

if [ -f "$ROOT/.tl-devkit/doc-index.jsonl" ]; then
  run "索引过期检查" PY "$SCRIPTS/gen_doc_index.py" --root "$ROOT" --check-stale
else
  echo
  echo "[INFO] 无文档索引，跳过过期检查（可 gen_doc_index.py --build）"
fi

if [ -f "$KIT/_维护/run_evals.py" ]; then
  run "金标准问答" PY "$KIT/_维护/run_evals.py" --root "$ROOT"
fi

if [ "$WITH_INDEX" -eq 1 ]; then
  run "文档索引重建" PY "$SCRIPTS/gen_doc_index.py" --root "$ROOT" --build
fi

echo
echo "===== 汇总 ====="
if [ "$FAILS" -eq 0 ]; then
  echo "[PASS] 自检全部通过"
  exit 0
fi
echo "[FAIL] $FAILS 项失败"
exit 1
