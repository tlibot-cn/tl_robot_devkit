#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""最小 Python 示例：自动检测平台 → 读版本 → 尝试连接 → 只读查询 → 断开。

用法：
  python3.10 main.py [ip]
不含任何上电/运动操作，可在无真机时安全运行（会停在"连接失败"）。
"""

import os
import platform
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# 向上找 devkit 根（含 01-上位机），允许脚本被移动
ROOT = HERE
for _ in range(6):
    if os.path.isdir(os.path.join(ROOT, "01-上位机")):
        break
    ROOT = os.path.dirname(ROOT)

if platform.system() == "Windows":
    plat = "windows"
elif platform.machine().lower() in ("aarch64", "arm64"):
    plat = "linux-arm64"
else:
    plat = "linux-x86"

sys.path.insert(0, os.path.join(ROOT, "01-上位机", "v3.2.0（当前）",
                                "02-库文件", plat, "python"))

import tl_interface as tl  # noqa: E402


def main():
    ip = sys.argv[1] if len(sys.argv) > 1 else "192.168.1.13"
    print("[INFO] SDK:", tl.get_library_version())
    try:
        tl.set_connect_timeout_seconds(2)
    except Exception:
        pass

    fd = tl.connect_robot(ip, "6001")
    if fd is None or fd < 0:
        print("[INFO] 连接失败（无真机时这是预期结果）")
        return 0

    try:
        ret, state = tl.get_servo_state(fd, 0)          # 标量出参 → tuple
        print("[INFO] 伺服状态: ret=%r state=%r" % (ret, state))

        pos = tl.VectorDouble()
        ret = tl.get_current_position(fd, 0, pos)       # 容器出参 → Result + 回填
        print("[INFO] 关节角(度): %s" % (list(pos) if ret == 0 else ret))
    finally:
        tl.disconnect_robot(fd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
