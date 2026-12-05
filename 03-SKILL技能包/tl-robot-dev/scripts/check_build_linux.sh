#!/usr/bin/env bash
# TL SDK 三级自检（Linux）
#   L1 语法   L2 编译链接/导入   L3 无硬件运行（到"连接失败"即通过）
#
# 用法：
#   bash check_build_linux.sh --root <devkit>
#   bash check_build_linux.sh --root <devkit> --ip 192.168.1.13   # L3 换成真机只读
#
# 退出码：0 全通过；1 有失败；2 环境不满足

set -u

ROOT=""
IP=""
PORT="6001"
while [ $# -gt 0 ]; do
  case "$1" in
    --root) ROOT="$2"; shift 2 ;;
    --ip)   IP="$2"; shift 2 ;;
    --port) PORT="$2"; shift 2 ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) echo "未知参数: $1"; exit 2 ;;
  esac
done
if [ -z "$ROOT" ]; then
  d="$(cd "$(dirname "$0")" && pwd)"
  while [ "$d" != "/" ] && [ ! -d "$d/01-上位机" ]; do d="$(dirname "$d")"; done
  if [ -d "$d/01-上位机" ]; then ROOT="$d"; else ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"; fi
fi
ROOT="$(cd "$ROOT" && pwd)"

echo "== 环境 =="
echo "devkit : $ROOT"

PY=""
for c in python3.10 python3; do
  if command -v "$c" >/dev/null 2>&1; then
    v="$("$c" -c 'import sys;print("%d.%d"%sys.version_info[:2])' 2>/dev/null)"
    if [ "$v" = "3.10" ]; then PY="$c"; break; fi
  fi
done
if [ -z "$PY" ]; then
  echo "[FAIL] 需要 Python 3.10（绑定只提供 cpython-310）"
  echo "       已安装：$(python3 -c 'import sys;print(sys.version)' 2>/dev/null || echo '无 python3')"
  exit 2
fi
echo "python : $(command -v "$PY") ($("$PY" -c 'import sys;print(sys.version.split()[0])'))"

LIBDIR="$ROOT/01-上位机/v3.2.0（当前）/02-库文件/linux-x86"
INCDIR="$ROOT/01-上位机/v3.2.0（当前）/01-头文件/include"
PYLIB="$LIBDIR/python"
if [ ! -d "$PYLIB" ] || [ ! -d "$INCDIR" ]; then
  echo "[FAIL] 找不到 SDK 目录：$LIBDIR / $INCDIR"
  exit 2
fi

FAILS=0
ok()   { echo "[PASS] $*"; }
bad()  { echo "[FAIL] $*"; FAILS=$((FAILS+1)); }
info() { echo "[INFO] $*"; }

ASSETS="$(cd "$(dirname "$0")/../assets" && pwd)"

echo
echo "== L1 语法/静态 =="
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
if "$PY" -m py_compile "$ASSETS/py_minimal/main.py"; then
  ok "assets/py_minimal/main.py 语法通过"
else
  bad "py_minimal 语法失败"
fi
n_fail=0
for f in "$ROOT/01-上位机/v3.2.0（当前）/04-示例/py"/*.py; do
  "$PY" -m py_compile "$f" >/dev/null 2>&1 || { info "语法失败: $(basename "$f")"; n_fail=$((n_fail+1)); }
done
if [ "$n_fail" -eq 0 ]; then ok "全部 Python 示例语法通过"; else bad "$n_fail 个示例语法失败"; fi

echo
echo "== L2 导入 / 编译链接 =="
if "$PY" - "$PYLIB" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import tl_interface as tl
v = tl.get_library_version()
assert "Base:" in v, v
q = tl.VectorDouble([0.0]*7)
assert len(list(q)) == 7
c = tl.MoveCmd()
c.targetPosValue = q
print("[PASS] Python 绑定可用：%s" % v)
PY
then :; else bad "Python 绑定导入/实例化失败"; fi

if command -v cmake >/dev/null 2>&1 && command -v g++ >/dev/null 2>&1; then
  if cmake -S "$ASSETS/cmake_minimal" -B "$TMP/build" \
        -DCMAKE_BUILD_TYPE=Release \
        -DTL_SDK_INCLUDE="$INCDIR" -DTL_SDK_LIB="$LIBDIR" >"$TMP/cmake.log" 2>&1 \
     && cmake --build "$TMP/build" -j2 >>"$TMP/cmake.log" 2>&1; then
    ok "C++ 最小工程编译链接通过"
  else
    bad "C++ 最小工程构建失败（日志见下）"
    tail -20 "$TMP/cmake.log"
  fi
else
  info "未装 cmake/g++，跳过 C++ L2"
fi

echo
echo "== L3 无硬件运行（到连接失败即通过）=="
TARGET_IP="${IP:-127.0.0.1}"
if "$PY" - "$PYLIB" "$TARGET_IP" "$PORT" <<'PY'
import sys, time
sys.path.insert(0, sys.argv[1])
ip, port = sys.argv[2], sys.argv[3]
import tl_interface as tl
try:
    tl.set_connect_timeout_seconds(2)
except Exception:
    pass
t = time.time()
try:
    fd = tl.connect_robot(ip, port)
except Exception as e:
    print("[PASS] connect_robot 以异常方式失败（可读）：%r" % (e,))
    raise SystemExit(0)
if fd is None or fd < 0:
    print("[PASS] connect_robot -> %r（%.1fs），程序未崩溃" % (fd, time.time()-t))
    raise SystemExit(0)
print("[INFO] 竟然连上了 %s:%s（fd=%s），改走只读检查" % (ip, port, fd))
try:
    print("[INFO] get_library_version = %s" % tl.get_library_version())
    print("[INFO] get_servo_state = %r" % (tl.get_servo_state(fd, 0),))
    pos = tl.VectorDouble()
    print("[INFO] get_current_position ret=%r pos=%s" % (tl.get_current_position(fd, 0, pos), list(pos)))
finally:
    try: tl.disconnect_robot(fd)
    except Exception: pass
PY
then ok "L3 通过"; else bad "L3 失败（程序在连接阶段异常退出）"; fi

echo
echo "===== 汇总 ====="
if [ "$FAILS" -eq 0 ]; then echo "[PASS] L1/L2/L3 全部通过"; exit 0; fi
echo "[FAIL] $FAILS 项失败"
exit 1
