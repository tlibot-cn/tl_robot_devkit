"""
示例 2: Servo MoveJ 关节空间伺服运动控制测试

流程:
   连接 → 清除错误 → 上电 → open_servo_movej → MoveJ 到目标 → 暂停 → MoveJ 回零
   → close_servo_movej → 下电 → 关闭

仅支持关节角输入: TARGET 为关节角度 [J1..J6] 或 [J1..J7]（单位：度）。
含 100Hz 高频连续下发小步关节目标，验证流式队列无缝衔接。
笛卡尔位姿目标请使用 ex_servo_movel。

支持 6 轴和 7 轴机械臂（通过 NUM_JOINTS 切换）。

依赖:
   - tl_interface（SDK Python 统一入口，from tl_interface import *）

使用:
   修改下方 NUM_JOINTS 和 TARGET 来设定测试目标。
"""

import os
import platform
import sys
import time

_script_dir = os.path.dirname(os.path.abspath(__file__))

# tl_interface 在 lib/<platform>/python/ 下（编译后自动同步）
if platform.system() == "Windows":
    sys.path.append(os.path.join(_script_dir, "../../02-库文件/windows/python"))
elif platform.machine() in ("aarch64", "arm64"):
    sys.path.append(os.path.join(_script_dir, "../../02-库文件/linux-arm64/python"))
else:
    sys.path.append(os.path.join(_script_dir, "../../02-库文件/linux-x86/python"))

from tl_interface import *

# ============================================================
# 【用户设定区】—— 修改此处以改变测试目标
# ============================================================

# 机械臂 IP（可用命令行参数 -ip 覆盖，默认 192.168.1.13）
ROBOT_IP = "192.168.1.13"

# 通信端口（6001 = 命令通道 TCP，7000 = 伺服数据通道 TCP）
TCP_PORT = "6001"
SERVO_PORT = "7000"

# 关节数: 6 或 7（根据机械臂型号设置）
# 6 轴时 TARGET/JOINTS 传 [J1..J6]；7 轴时传 [J1..J7]
NUM_JOINTS = 7

# 目标位置（关节角度 [J1..JN]（度）；6 轴时第 7 位填 0）
TARGET = [
    20.0,    # J1 (度)
   -15.0,    # J2 (度)
    30.0,    # J3 (度)
   -10.0,    # J4 (度)
    15.0,    # J5 (度)
    -5.0,    # J6 (度)
    45.0,    # J7（6 轴机械臂填 0）
]
# 到达目标后暂停时间（秒）
PAUSE_SECONDS = 3

# ServoJ 速度/加速度/加加速度百分比 (0-100)
# 与 C++ open_servo_movej 的百分比调速一致
VMAX_PCT = 10.0
AMAX_PCT = 80.0
JMAX_PCT = 10.0


def print_target(target):
    """打印目标关节角"""
    parts = [f"{v:.1f}" for v in target]
    print(f"[关节] [{', '.join(parts)}]")



def main():
    # 解析命令行参数: python3 ex_servo_movej.py [-ip 192.168.1.13]，默认 192.168.1.13
    ip = ROBOT_IP
    if len(sys.argv) >= 3 and sys.argv[1] in ("-ip", "--ip"):
        ip = sys.argv[2]

    print("=== Servo MoveJ 关节空间伺服运动测试 ===\n")

    # ---- 打印测试参数 ----
    print(f"机械臂 IP: {ip}")
    print(f"关节数: {NUM_JOINTS} 轴")
    print(f"servo_movej 参数: vmax={VMAX_PCT}%, amax={AMAX_PCT}%, jmax={JMAX_PCT}%")

    target = TARGET[:NUM_JOINTS]
    print("目标: ", end="")
    print_target(target)
    print()

    # ================================================================
    # 1. 连接机械臂（6001 = 命令 TCP, 7000 = 伺服数据 TCP）
    # ================================================================
    print("--- 连接机械臂 ---")
    sock_tcp = connect_robot(ip, TCP_PORT)
    sock_7000 = connect_robot(ip, SERVO_PORT)
    print(f"  socket: tcp={sock_tcp}, 7000={sock_7000}")
    if sock_tcp <= 0 or sock_7000 <= 0:
        print(f"连接失败: tcp={sock_tcp}, 7000={sock_7000}")
        if sock_tcp >= 0:
            disconnect_robot(sock_tcp)
        if sock_7000 >= 0:
            disconnect_robot(sock_7000)
        return

    try:
        # ================================================================
        # 2. 伺服就绪与上电
        # ================================================================
        print("\n--- 伺服就绪 ---")
        set_current_mode(sock_tcp, RobotMode.TEACH)   # 先切示教模式
        clear_error(sock_tcp)
        set_servo_poweroff(sock_tcp)       # 下电复位
        time.sleep(0.6)
        set_servo_state(sock_tcp, ServoState.READY)   # 伺服就绪
        time.sleep(0.5)
        set_servo_poweron(sock_tcp)                   # 上电使能
        time.sleep(2)                           # 等待控制器状态稳定

        # ================================================================
        # 3. 开启 ServoJ（通过 open_servo_movej，百分比调速）
        # ================================================================
        print("\n========== 开启伺服跟踪模式 ==========")
        ret = open_servo_movej(sock_7000, VMAX_PCT, AMAX_PCT, JMAX_PCT)
        if ret != SUCCESS:
            print(f"open_servo_movej 失败, ret={ret}")
            return
        time.sleep(2)

        # ---- 构造零位 ----
        zero = [0.0] * NUM_JOINTS

        # ---- MoveJ：零位 → 目标 ----
        print(f"\n========== MoveJ（零位 → 目标, {NUM_JOINTS} 轴）==========")
        print("  目标: ", end="")
        print_target(target)

        ret = servo_movej(sock_tcp, target)
        if ret != SUCCESS:
            print(f"servo_movej 正向运动失败, ret={ret}")

        wait_servo()
        print(f"\n  到达目标，暂停 {PAUSE_SECONDS} 秒...")
        time.sleep(PAUSE_SECONDS)

        # ---- MoveJ：目标 → 零位 ----
        print(f"\n========== MoveJ（目标 → 零位, {NUM_JOINTS} 轴）==========")
        print("  目标: ", end="")
        print_target(zero)

        ret = servo_movej(sock_tcp, zero)
        if ret != SUCCESS:
            print(f"servo_movej 反向运动失败, ret={ret}")

        print(f"\n  回到零位，暂停 {PAUSE_SECONDS} 秒...")
        time.sleep(PAUSE_SECONDS)

        # ---- 高频下发测试（100Hz 流式）----
        kStreamHz = 100          # 下发频率
        kStreamSeconds = 1.5     # 持续时长（峰值行程 = 步进 × 75）
        kStepDeg = 2.0           # 每次下发 J1 增量（度），峰值 150 度
        total = int(kStreamSeconds * kStreamHz)
        period = 1.0 / kStreamHz

        print(f"\n========== 高频下发测试（{kStreamHz}Hz 流式）==========")
        print(f"  以 {kStreamHz}Hz 连续下发 J1 小步目标（三角波往复，"
              f"步进 {kStepDeg} 度），验证流式队列无缝衔接")

        # 基准取当前关节角（回零后≈零位），J1 三角波往复，终点回到基准
        # 出参必须传 VectorDouble 实例（传 list 不会写回）
        base_vd = VectorDouble([0.0] * NUM_JOINTS)
        if get_current_position(sock_tcp, Coord.JOINT, base_vd) != SUCCESS or len(base_vd) < 6:
            print(f"  获取当前关节角失败, ret={ret}，跳过高频下发测试")
        else:
            base = list(base_vd)
            if len(base) < 7:
                base += [0.0] * (7 - len(base))
            t0 = time.monotonic()
            for i in range(1, total + 1):
                # 三角波：前半程正向累加，后半程反向回落，终点回到基准
                step = kStepDeg * (i if i <= total // 2 else total - i)
                target = list(base)
                target[0] += step
                ret = servo_movej(sock_tcp, target)
                if ret != SUCCESS:
                    print(f"  servo_movej 高频下发失败, ret={ret}")
                    break
                time.sleep(period)
            elapsed = time.monotonic() - t0
            wait_servo()
            actual = total / elapsed if elapsed > 0 else 0.0
            print(f"  高频下发结束: {total} 次耗时 {elapsed:.2f} s（实际 {actual:.1f} Hz）")

        # ---- 打断测试 ----
        print("\n========== 打断测试（Cancel）==========")
        far_target = [30.0, -25.0, 45.0, -15.0, 20.0, -10.0, 90.0]
        print("  启动远距离运动（目标: ", end="")
        print_target(far_target)
        print("）...")

        ret = servo_movej(sock_tcp, far_target)
        if ret != SUCCESS:
            print(f"servo_movej 入队失败, ret={ret}")

        time.sleep(0.8)
        print("  调用 cancel_servo() 打断运动")
        cancel_servo()
        time.sleep(0.2)

        busy = servo_busy()
        status = "⚠ 运动可能已完成" if busy else "✓ 打断成功"
        print(f"  servo_busy() = {busy}  → {status}")

    finally:
        # ================================================================
        # 4. 关闭 ServoJ
        # ================================================================
        print("\n--- 关闭伺服跟踪模式 ---")
        close_servo_movej(sock_7000)

        # ================================================================
        # 5. 伺服下电 + 断开连接
        # ================================================================
        print("\n--- 伺服下电 ---")
        set_current_mode(sock_tcp, RobotMode.TEACH)
        set_servo_poweroff(sock_tcp)

        print("--- 断开连接 ---\n")
        disconnect_robot(sock_7000)
        disconnect_robot(sock_tcp)

    print("=== Servo MoveJ 测试完毕 ===")


if __name__ == "__main__":
    main()
