#!/usr/bin/env python3
#
# ex_interfer.py
# @brief 干涉区判断示例（0827 固件接口）
# @attention
#   - 确保机械臂供电正常、网络通信正常
#   - 干涉区需先在控制器/示教器上配置（世界坐标系下的干涉区立方体）
#   - 本示例为纯查询，不会引起机械臂动作
# @note 运行步骤
#       运行: python3 ex_interfer.py
#       编译对照: ./ex_interfer（C++ 版示例）
#

import sys
import os
import platform

# 基于脚本所在目录构建 SDK Python 绑定的绝对路径
_script_dir = os.path.dirname(os.path.abspath(__file__))
# 自动检测平台，添加对应 SDK Python 绑定路径
if platform.system() == "Windows":
    sys.path.append(os.path.join(_script_dir, "../../02-库文件/windows/python"))
elif platform.machine() in ("aarch64", "arm64"):
    sys.path.append(os.path.join(_script_dir, "../../02-库文件/linux-arm64/python"))
else:
    sys.path.append(os.path.join(_script_dir, "../../02-库文件/linux-x86/python"))

from tl_interface import *


def print_result(msg, ret):
    if ret == SUCCESS:
        print("  [成功] " + msg)
    else:
        print("  [失败] " + msg + "，错误码: " + str(ret))


def print_separator(title):
    print("\n========== " + title + " ==========")


def main():
    ip = "192.168.1.13"
    print("[信息] 连接控制器...")
    sock = connect_robot(ip, "6001")
    if sock < 0:
        print("[错误] 连接失败，程序退出!")
        return -1

    # ---- 世界坐标点是否触发干涉区 ----
    print_separator("get_pos_trigger_interfer（世界坐标点）")
    pos = [300.0, 0.0, 300.0]  # 工作空间内一点（按实际干涉区配置调整）
    ret, trigger = get_pos_trigger_interfer(sock, pos)
    print_result("get_pos_trigger_interfer", ret)
    if ret == SUCCESS:
        print("  点 [%.1f, %.1f, %.1f] %s" %
              (pos[0], pos[1], pos[2],
               "触发干涉区" if trigger else "未触发干涉区"))
    print()

    # ---- 带工具手位姿是否触发干涉区 ----
    print_separator("get_tool_trigger_interfer（带工具手位姿）")
    # 工具手世界位姿 [x, y, z, a, b, c]；a/b/c 为角度制
    pose = [300.0, 0.0, 300.0, 0.0, 0.0, 0.0]
    ret, trigger = get_tool_trigger_interfer(sock, pose)
    print_result("get_tool_trigger_interfer", ret)
    if ret == SUCCESS:
        print("  位姿 [%.1f, %.1f, %.1f, %.1f, %.1f, %.1f] %s" %
              (pose[0], pose[1], pose[2], pose[3], pose[4], pose[5],
               "触发干涉区" if trigger else "未触发干涉区"))
    print()

    disconnect_robot(sock)
    print("[信息] 已断开连接")
    return 0


if __name__ == "__main__":
    main()
