#!/usr/bin/env python3
#
# ex_servo_cst.py
# @brief 周期同步扭矩模式（CST，0827 固件）示例
# @attention
#   - 确保机械臂供电正常、网络通信正常；需先上电（两步：set_servo_state=1 →
#     500ms → set_servo_poweron）
#   - 需要双端口连接: 6001（控制/上电）+ 7000（伺服高频周期同步，CST 走 7000）
#   - CST 为周期同步下发：控制器按 10ms 周期采样；示例以 30（额定扭矩的 3%）保持 2 秒后归零关闭
#   - 目标扭矩单位：额定扭矩的 0.1%，范围 [-1000, 1000]；演示值 30 = 额定扭矩的 3%
#   - 扭矩模式会让关节主动发力（非位置跟踪）——演示前请确保周围无人、末端无负载；演示值保持小扭矩
#   - 关节扭矩向量必须 7 元素（6 轴在第 7 元素补 0；7 轴为真实 J7）
#   - 退出前先下发全零扭矩再 close，最后关闭重力补偿，避免关节持续受力或瞬间失衡
# @warning 【危险操作】力矩模式直接向关节下发力矩，控制器不做位置闭环，也不再替你
#   保证轨迹安全。关节的实际运动由重力、惯量、摩擦（含启动扭矩 / 静摩擦死区）等动力学
#   共同决定：本示例开启控制器重力补偿，下发的是重力之外的附加扭矩；补偿不覆盖
#   惯量、摩擦与外部负载变化，附加扭矩过大或时序不当仍可能造成关节失控、超程或撞机。
#   - 确需使用力矩控制时，请先在仿真或离线动力学模型中完成算法验证，确认力矩幅值、
#     持续时间与安全边界后，再用于真机；
#   - 上真机时必须接急停按钮，确保关节行程内无人、无遮挡，从小力矩、短时间开始；
#   - 全程监控关节状态，出现异常立即拍下硬件急停（软件侧的"停零 → close"不能替代急停）。
# @note 运行步骤
#       运行: python3 ex_servo_cst.py [-ip 192.168.1.13]
#

import sys
import os
import platform
import time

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

# 关节数量：扭矩向量固定 7 元素（6 本体轴 + 1 外部轴）
JOINT_NUM = 7


# ============================================================
# 工具函数
# ============================================================

def print_result(msg, ret):
    """输出操作结果

    @param msg 操作描述
    @param ret 返回码（Result枚举值）
    """
    if ret == SUCCESS:
        print("  [成功] " + msg)
    else:
        print("  [失败] " + msg + "，错误码: " + str(ret))


def print_separator(title):
    """输出分隔标题"""
    print("\n========== " + title + " ==========")


def enable_servo(socket_fd):
    """检查伺服状态 → 设置就绪 → 上电使能

    @param socket_fd 6001 控制连接
    @return True 上电成功；False 失败
    """
    print("--- 检查伺服状态 ---")
    clear_error(socket_fd)
    time.sleep(0.3)
    set_servo_poweroff(socket_fd)
    time.sleep(0.3)

    ret, state = get_servo_state(socket_fd, ServoState.NONE)
    if ret != SUCCESS:
        print("[ERROR] 获取伺服状态失败: " + str(ret))
        return False
    print("  [信息] 当前伺服状态: " + str(state))
    if state == ServoState.ALARM:
        print("[ERROR] 伺服报警，无法上电")
        return False

    if state != ServoState.READY:
        ret = set_servo_state(socket_fd, ServoState.READY)  # 步骤 1：伺服就绪
        if ret != SUCCESS and ret != OPERATION_NOT_ALLOWED:
            print("[ERROR] 设置伺服就绪失败: " + str(ret))
            return False
        time.sleep(0.5)

    ret = set_servo_poweron(socket_fd)  # 步骤 2：上电使能
    if ret != SUCCESS:
        print("[ERROR] 上电失败: " + str(ret))
        return False
    time.sleep(2)

    _, state = get_servo_state(socket_fd, -1)
    if state != ServoState.RUNNING:
        print("[ERROR] 上电后未运行（state=" + str(state) + "）")
        return False
    print("[INFO] 上电成功")
    return True


def disable_servo(socket_fd):
    """下电（伺服停止输出）"""
    set_servo_poweroff(socket_fd)


# ============================================================
# 主函数
# ============================================================

def main():
    # 解析命令行参数: python3 ex_servo_cst.py [-ip 192.168.1.13]
    ip = "192.168.1.13"
    if len(sys.argv) >= 3 and sys.argv[1] in ("-ip", "--ip"):
        ip = sys.argv[2]

    # 双端口连接：6001（控制/上电）+ 7000（伺服高频周期同步，CST 使用 7000）
    print("[INFO] 连接控制器（6001 控制 + 7000 伺服周期同步）...")
    sock = connect_robot(ip, "6001")
    if sock < 0:
        print("[ERROR] 连接 6001 端口失败，程序退出!")
        return -1
    sock_servo = connect_robot(ip, "7000")
    if sock_servo < 0:
        print("[ERROR] 连接 7000 端口失败，程序退出!")
        disconnect_robot(sock)
        return -1
    print("[INFO] 双端口连接成功 (6001=" + str(sock) + ", 7000=" + str(sock_servo)
          + ")")

    if not enable_servo(sock):
        disconnect_robot(sock)
        disconnect_robot(sock_servo)
        return -1
    print()

    # ---- 周期同步扭矩（CST）----
    print_separator("周期同步扭矩模式（open/set/close_servo_cst_mode，走 7000 端口）")
    # 开启控制器重力补偿：此后 set_servo_cst_torque 下发的是重力之外的附加扭矩；
    # 归零扭矩并退出 CST 模式后再恢复默认，避免机械臂瞬间失去平衡力矩
    ret = set_servo_cst_gravity_compensation_enable(sock_servo, True)
    print_result("set_servo_cst_gravity_compensation_enable(True)", ret)
    ret = open_servo_cst_mode(sock_servo)
    print_result("open_servo_cst_mode", ret)
    if ret == SUCCESS:
        torque = [32.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]  # 7 元素：6 轴尾补 0
        print_result("set_servo_cst_torque",
                     set_servo_cst_torque(sock_servo, torque))
        time.sleep(2)
        # 归零后关闭（避免关节持续受力）
        zero = [0.0] * JOINT_NUM
        set_servo_cst_torque(sock_servo, zero)
        time.sleep(0.02)
        ret = close_servo_cst_mode(sock_servo)
        print_result("close_servo_cst_mode", ret)
        # 恢复默认：关闭重力补偿（CST 已退出，补偿不再作用于关节）
        print_result("set_servo_cst_gravity_compensation_enable(False)",
                     set_servo_cst_gravity_compensation_enable(sock_servo, False))
    print()

    disable_servo(sock)
    disconnect_robot(sock)
    disconnect_robot(sock_servo)
    print("[INFO] 已断开连接")
    return 0


if __name__ == "__main__":
    sys.exit(main())
