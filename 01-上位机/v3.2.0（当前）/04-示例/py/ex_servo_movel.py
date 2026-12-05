"""
示例 3: Servo MoveL 笛卡尔空间直线伺服运动控制测试

流程:
   连接 → 清除错误 → 上电 → open_servo_movel → MoveL 到目标 → 暂停 → MoveL 回起点
   → close_servo_movel → 下电 → 关闭

仅支持笛卡尔位姿输入:
   TARGET 为笛卡尔位姿 [x, y, z, rx, ry, rz]（mm, rad），在 coord 指定坐标系内直线插值
   （Coord.BASE / Coord.TOOL / Coord.USER）。关节角目标请使用 ex_servo_movej。

注意:
   servo_movel 在指定坐标系内做直线插值 + 四元数 Slerp 姿态插值，
   每步通过 IK（逆运动学）转为关节角下发，IK 结果不做关节级插值。
   含 100Hz 高频连续下发小步单轴目标，验证流式队列无缝衔接。

依赖:
   - tl_interface（SDK Python 统一入口，from tl_interface import *）

使用:
   修改下方 TARGET 来设定测试目标。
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

# 目标坐标系: Coord.BASE=基坐标系 / Coord.TOOL=工具坐标系 / Coord.USER=用户坐标系
# 直线插值与逐点逆解统一换算到基坐标系进行（不支持关节坐标系）
COORD = Coord.BASE

# 目标位置（笛卡尔位姿 [x, y, z, rx, ry, rz]（mm, rad））
TARGET = [
    285.0,   # x (mm)
    173.0,   # y (mm)
    251.0,   # z (mm)
     -3.14,  # rx (rad)
      0.0,   # ry (rad)
      0.0,   # rz (rad)
]

# 到达目标后暂停时间（秒）
PAUSE_SECONDS = 3

# ServoJ 速度/加速度/加加速度百分比 (0-100)
# 与 C++ open_servo_movel 的百分比调速一致
VMAX_PCT = 10.0
AMAX_PCT = 80.0
JMAX_PCT = 10.0


def print_target(target):
    """打印目标笛卡尔位姿"""
    parts = [f"{v:.3f}" for v in target]
    print(f"[笛卡尔] [{', '.join(parts)}]")


def main():
    # 解析命令行参数: python3 ex_servo_movel.py [-ip 192.168.1.13]，默认 192.168.1.13
    ip = ROBOT_IP
    if len(sys.argv) >= 3 and sys.argv[1] in ("-ip", "--ip"):
        ip = sys.argv[2]

    print("=== Servo MoveL 笛卡尔空间直线伺服运动测试 ===\n")

    # ---- 打印测试参数 ----
    print(f"机械臂 IP: {ip}")
    print(f"坐标系: coord={COORD}")
    print(f"servo_movel 参数: vmax={VMAX_PCT}%, amax={AMAX_PCT}%, jmax={JMAX_PCT}%")

    target = TARGET[:6]
    print("目标: ", end="")
    print_target(target)
    print()

    # ================================================================
    # 1. 连接机械臂
    # ================================================================
    print("--- 连接机械臂 ---")
    sock_tcp = connect_robot(ip, TCP_PORT)
    sock_7000 = connect_robot(ip, SERVO_PORT)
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
        set_current_mode(sock_tcp, RobotMode.TEACH)           # 先切示教模式
        clear_error(sock_tcp)
        set_servo_poweroff(sock_tcp)            # 下电复位
        time.sleep(0.6)
        set_servo_state(sock_tcp, ServoState.READY)            # 伺服就绪
        time.sleep(0.5)
        set_servo_poweron(sock_tcp)                         # 上电使能
        time.sleep(2)                           # 等待控制器状态稳定

        # ================================================================
        # 3. 开启 ServoJ（通过 open_servo_movel，百分比调速）
        # ================================================================
        print("\n========== 开启伺服跟踪模式 ==========")
        ret = open_servo_movel(sock_7000, VMAX_PCT, AMAX_PCT, JMAX_PCT)
        if ret != SUCCESS:
            print(f"open_servo_movel 失败, ret={ret}")
            return
        time.sleep(2)

        # ---- 记录起点位姿（回起点用，与目标同坐标系）----
        # 出参必须传 VectorDouble 实例（传 list 不会写回）
        start_vd = VectorDouble()
        ret = get_current_position(sock_tcp, COORD, start_vd)
        if ret != SUCCESS or len(start_vd) < 6:
            print(f"获取当前位姿失败, ret={ret}")
            return
        start_pose = list(start_vd)[:6]

        # ---- MoveL：起点 → 目标 ----
        print("\n========== MoveL（起点 → 目标）==========")
        print("  目标: ", end="")
        print_target(target)

        ret = servo_movel(sock_tcp, target, coord=COORD)
        if ret != SUCCESS:
            print(f"servo_movel 正向运动失败, ret={ret}")

        wait_servo()
        print(f"\n  到达目标，暂停 {PAUSE_SECONDS} 秒...")
        time.sleep(PAUSE_SECONDS)

        # ---- MoveL：目标 → 起点 ----
        print("\n========== MoveL（目标 → 起点）==========")
        print("  目标: ", end="")
        print_target(start_pose)

        ret = servo_movel(sock_tcp, start_pose, coord=COORD)
        if ret != SUCCESS:
            print(f"servo_movel 反向运动失败, ret={ret}")

        print(f"\n  回到起点，暂停 {PAUSE_SECONDS} 秒...")
        time.sleep(PAUSE_SECONDS)

        # ---- 高频下发测试（100Hz 流式）----
        kStreamHz = 100          # 下发频率
        kStreamSeconds = 1.5     # 持续时长（峰值行程 = 步进 × 75）
        kStepMm = 2.0            # 每次下发沿轴增量（mm），峰值 150mm
        stream_axis = 0          # 偏移轴下标: 0=沿基坐标系 X 轴，1=Y 轴
        total = int(kStreamSeconds * kStreamHz)
        period = 1.0 / kStreamHz

        print(f"\n========== 高频下发测试（{kStreamHz}Hz 流式）==========")
        print(f"  以 {kStreamHz}Hz 连续下发小步目标（三角波往复，步进 {kStepMm} mm），"
              f"验证流式队列无缝衔接")

        t0 = time.monotonic()
        for i in range(1, total + 1):
            # 三角波：前半程正向累加，后半程反向回落，终点回到起点
            mm = kStepMm * (i if i <= total // 2 else total - i)
            target = list(start_pose)
            target[stream_axis] += mm
            ret = servo_movel(sock_tcp, target, coord=COORD)
            if ret != SUCCESS:
                print(f"  servo_movel 高频下发失败, ret={ret}")
                break
            time.sleep(period)
        elapsed = time.monotonic() - t0
        wait_servo()
        actual = total / elapsed if elapsed > 0 else 0.0
        print(f"  高频下发结束: {total} 次耗时 {elapsed:.2f} s（实际 {actual:.1f} Hz）")

        # ---- 打断测试 ----
        print("\n========== 打断测试（Cancel）==========")
        far_target = [520.0, 0.0, 300.0, -3.141, 0.0, 0.0]
        print("  启动远距离运动（目标: ", end="")
        print_target(far_target)
        print("）...")

        ret = servo_movel(sock_tcp, far_target, coord=COORD)
        if ret != SUCCESS:
            print(f"servo_movel 入队失败, ret={ret}")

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
        close_servo_movel(sock_7000)

        # ================================================================
        # 5. 伺服下电 + 断开连接
        # ================================================================
        print("\n--- 伺服下电 ---")
        set_current_mode(sock_tcp, RobotMode.TEACH)
        set_servo_poweroff(sock_tcp)

        print("--- 断开连接 ---\n")
        disconnect_robot(sock_7000)
        disconnect_robot(sock_tcp)

    print("=== Servo MoveL 测试完毕 ===")


if __name__ == "__main__":
    main()
