#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TL SDK 探针 —— 形态 / 符号 / 可选只读连接。

用途：
  1) 不接控制器也能确认：绑定能否导入、接口是否齐全、返回值形态是什么
  2) 给 IP 时再做只读档（不改任何状态）

用法：
  python probe_api.py --root <devkit>
  python probe_api.py --root <devkit> --ip 192.168.1.13
  python probe_api.py --root <devkit> --ip 192.168.1.13 --require-connection

退出码：0 = 全部通过；1 = 有 FAIL；2 = 找不到 SDK
"""

import argparse
import glob
import os
import platform
import sys

EXPECTED_FUNCS = [
    "connect_robot", "disconnect_robot", "get_connection_status",
    "get_library_version", "get_servo_state", "get_robot_running_state",
    "set_servo_state", "set_servo_poweron", "set_servo_poweroff", "clear_error",
    "set_current_mode", "get_current_position", "get_robot_type",
    "get_robot_dh_param", "robot_movej", "robot_movel",
    "open_servoJ", "set_servoJ_pos", "close_servoJ",
    "set_digital_output", "get_digital_input",
]

EXPECTED_TYPES = ["VectorDouble", "VectorInt", "MoveCmd", "RobotDHParam"]
EXPECTED_ENUMS = ["SUCCESS", "RECEIVE_FAILED", "DISCONNECT",
                  "PARAM_ERR", "OPERATION_NOT_ALLOWED", "EXCEPTION", "TIMEOUT"]


def platform_dir():
    if platform.system() == "Windows":
        return "windows"
    if platform.machine().lower() in ("aarch64", "arm64"):
        return "linux-arm64"
    return "linux-x86"


def find_py_lib(root):
    base = os.path.join(root, "01-上位机")
    for ver in sorted(glob.glob(os.path.join(base, "v*"))):
        p = os.path.join(ver, "02-库文件", platform_dir(), "python")
        if os.path.isdir(p):
            return p
    return None


def find_devkit_root():
    """从脚本位置向上找含 01-上位机/ 的目录（兼容零安装位）。"""
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):
        if os.path.isdir(os.path.join(d, "01-上位机")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("--ip", default=None, help="给了就做只读档")
    ap.add_argument("--port", default="6001")
    ap.add_argument("--timeout", type=int, default=2)
    ap.add_argument("--require-connection", action="store_true",
                    help="连不上时判 FAIL（默认只作 INFO）")
    args = ap.parse_args()

    root = os.path.abspath(args.root or find_devkit_root())
    lib = find_py_lib(root)
    if not lib:
        print("[FAIL] 找不到 Python 绑定目录：%s/01-上位机/v*/02-库文件/%s/python"
              % (root, platform_dir()))
        return 2
    print("[INFO] devkit  : %s" % root)
    print("[INFO] 绑定目录: %s" % lib)
    print("[INFO] Python  : %s (%d.%d.%d)"
          % (sys.executable, *sys.version_info[:3]))
    sys.path.insert(0, lib)

    fails = []

    # ---- 1. 导入 ----
    try:
        import tl_interface as tl
    except Exception as e:
        print("[FAIL] import tl_interface 失败：%r" % (e,))
        print("       常见原因：Python 不是 3.10；平台目录不对；缺 VC++ 运行库")
        return 2
    print("[PASS] import tl_interface")

    # ---- 2. 版本 ----
    try:
        ver = tl.get_library_version()
        print("[INFO] get_library_version() = %s" % ver)
        if "Base:" not in str(ver):
            print("[WARN] 版本串里没有 Base: 段，可能不是 3.x 绑定")
    except Exception as e:
        fails.append("get_library_version: %r" % (e,))

    # ---- 3. 符号 ----
    names = set(dir(tl))
    miss = [n for n in EXPECTED_FUNCS if n not in names]
    if miss:
        fails.append("缺函数: %s" % ", ".join(miss))
    else:
        print("[PASS] 关键函数齐全（%d 个）" % len(EXPECTED_FUNCS))

    miss_t = [n for n in EXPECTED_TYPES if n not in names]
    if miss_t:
        fails.append("缺类型: %s" % ", ".join(miss_t))
    else:
        print("[PASS] 关键类型齐全：%s" % ", ".join(EXPECTED_TYPES))

    miss_e = [n for n in EXPECTED_ENUMS if not hasattr(tl, n)]
    if miss_e:
        fails.append("缺 Result 枚举: %s" % ", ".join(miss_e))
    else:
        print("[PASS] Result 枚举齐全：%s = %s" % ("SUCCESS", tl.SUCCESS))

    # ---- 4. 构造类型 ----
    try:
        v = tl.VectorDouble([0.0] * 7)
        if len(list(v)) != 7:
            fails.append("VectorDouble 长度异常")
        else:
            print("[PASS] VectorDouble([0.0]*7) 可用，len=%d" % len(list(v)))
    except Exception as e:
        fails.append("VectorDouble: %r" % (e,))

    try:
        cmd = tl.MoveCmd()
        cmd.coord = 0
        cmd.velocity = 10
        cmd.targetPosValue = tl.VectorDouble([0.0] * 7)
        print("[PASS] MoveCmd 可构造并赋值")
    except Exception as e:
        fails.append("MoveCmd: %r" % (e,))

    # ---- 5. 只读连接（可选）----
    if args.ip:
        print("\n[INFO] 只读档：%s:%s（超时 %ds）" % (args.ip, args.port, args.timeout))
        try:
            tl.set_connect_timeout_seconds(args.timeout)
        except Exception:
            pass
        fd = -1
        try:
            fd = tl.connect_robot(args.ip, args.port)
        except Exception as e:
            print("[INFO] connect_robot 抛异常：%r" % (e,))
        if fd is None or fd < 0:
            msg = "连不上（这是 L3 的正常结果，不是缺陷）"
            if args.require_connection:
                fails.append(msg)
                print("[FAIL] " + msg)
            else:
                print("[INFO] " + msg)
        else:
            print("[PASS] connect_robot -> fd=%s" % fd)
            try:
                st = tl.get_servo_state(fd, 0)
                print("[INFO] get_servo_state -> %r   (期望 tuple)" % (st,))
                if not isinstance(st, tuple):
                    fails.append("get_servo_state 返回 %s，不是 tuple" % type(st).__name__)
                rs = tl.get_robot_running_state(fd, 0)
                print("[INFO] get_robot_running_state -> %r" % (rs,))
                pos = tl.VectorDouble()
                ret = tl.get_current_position(fd, 0, pos)
                print("[INFO] get_current_position(关节) ret=%r 值=%s"
                      % (ret, list(pos)))
                rt = tl.get_robot_type(fd, 0)
                print("[INFO] get_robot_type -> %r" % (rt,))
            except Exception as e:
                fails.append("只读档异常: %r" % (e,))
            finally:
                try:
                    tl.disconnect_robot(fd)
                except Exception:
                    pass

    # ---- 汇总 ----
    print("\n===== 汇总 =====")
    if fails:
        for f in fails:
            print("[FAIL] " + f)
        return 1
    print("[PASS] 探针全部通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
