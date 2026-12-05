# /**
#  * ex_robot_state_callback.py
#  * @brief 7000 端口状态订阅：分别订阅关节坐标(ACS)、基坐标(MCS)、关节速度、关节力矩，
#  *        并统计 10ms 周期连续推送的实际帧率
#  * @attention
#  *   - 需连接控制器的 7000 端口（高频状态端口）
#  *   - 回调在控制器接收线程中触发（已持有 GIL），不能做耗时操作；示例回调只计数并保存首帧样本
#  *   - 7000 端口与 6001 端口相互独立，需分别 connect/disconnect
#  *   - interval 仅 mode=1 时有效，范围 [10,60000] ms；10ms 对应理论帧率 100Hz
#  *   - 实际帧率受网络、控制器负载与订阅字段数量影响，帧率按首末帧时间戳计算
#  *   - 同一进程只保留最后一次注册的状态回调，重复注册会覆盖前一个
#  * @note 运行步骤
#  *       运行: python3 ex_robot_state_callback.py
#  */

import os
import platform
import sys
import threading
import time
from collections import namedtuple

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


# ============================================================
# 回调与统计（回调线程写，主线程读；统一由 _stats_lock 保护）
# ============================================================

_stats_lock = threading.Lock()
_frame_count = 0     # 已收到帧数
_first_frame_ns = 0  # 首帧时间戳（time.perf_counter_ns）
_last_frame_ns = 0   # 末帧时间戳（time.perf_counter_ns）
_sample_frame = ""   # 首帧原始状态帧


def reset_statistics():
    """清空统计量，避免上一用例的迟到帧混入下一用例"""
    global _frame_count, _first_frame_ns, _last_frame_ns, _sample_frame
    with _stats_lock:
        _frame_count = 0
        _first_frame_ns = 0
        _last_frame_ns = 0
        _sample_frame = ""


def snapshot_statistics():
    """读取统计量快照，返回 (帧数, 首帧时间戳, 末帧时间戳, 首帧样本)"""
    with _stats_lock:
        return _frame_count, _first_frame_ns, _last_frame_ns, _sample_frame


def on_robot_state(message: str):
    """状态帧回调（由控制器接收线程调用，不能做耗时操作）

    @param message 控制器原始状态帧（JSON 字符串），SDK 不解析；
                   帧内字段由 get_robot_state 的查询开关决定
    """
    global _frame_count, _first_frame_ns, _last_frame_ns, _sample_frame
    now_ns = time.perf_counter_ns()
    with _stats_lock:
        if _frame_count == 0:
            _first_frame_ns = now_ns
        _frame_count += 1
        _last_frame_ns = now_ns
        # 只保留首帧样本，避免 100Hz 打印刷屏
        if not _sample_frame:
            _sample_frame = message


# ============================================================
# 工具函数
# ============================================================

def print_separator(title):
    """输出分隔标题"""
    print("\n========== " + title + " ==========")


def stop_push(sock_7000):
    """停止持续推送"""
    param = RobotState()
    param.channel = 1
    param.stop = True
    get_robot_state(sock_7000, param)


def wait_push_stopped():
    """等待推送收尾：连续 200ms 没有新帧即认为已停止（最多等 1 秒），
    避免上一用例的迟到帧混入下一用例的统计"""
    quiet_s = 0.2  # 判定静默所需的时长
    timeout_s = 1.0
    deadline = time.perf_counter() + timeout_s
    last_seen = snapshot_statistics()[0]
    last_change = time.perf_counter()

    while time.perf_counter() < deadline:
        time.sleep(0.02)
        current = snapshot_statistics()[0]
        if current != last_seen:
            last_seen = current
            last_change = time.perf_counter()
        elif time.perf_counter() - last_change >= quiet_s:
            return


def compute_fps(count, first_ns, last_ns):
    """由首末帧时间戳计算平均帧率(Hz)；样本不足或时间戳异常时返回 0"""
    if count < 2 or last_ns <= first_ns:
        return 0.0
    return (count - 1) * 1e9 / (last_ns - first_ns)


# 单次订阅的字段组合
SubscribeCase = namedtuple("SubscribeCase", "name position joint_speed joint_torque")


def run_case(sock_7000, subscribe_case, interval_ms, duration_s):
    """以 interval_ms 为周期持续订阅指定字段，打印首帧样本并统计实际帧率

    @param subscribe_case 订阅字段组合
    @param interval_ms 推送周期(ms)，按传入值原样下发
    @param duration_s 统计时长(s)
    """
    print("\n---------- " + subscribe_case.name + "（interval=" + str(interval_ms) + "ms）----------")
    reset_statistics()

    param = RobotState()
    param.channel = 1
    param.stop = False
    param.mode = 1               # 1-持续回复
    param.interval = interval_ms  # 单位 ms，10ms 对应理论 100Hz
    param.position = subscribe_case.position
    param.jointSpeed = subscribe_case.joint_speed
    param.jointTorque = subscribe_case.joint_torque

    ret = get_robot_state(sock_7000, param)
    if ret != SUCCESS:
        print("[ERROR] 订阅失败，错误码: " + str(ret))
        return

    time.sleep(duration_s)
    stop_push(sock_7000)
    wait_push_stopped()  # 等待末帧回调收尾

    count, first_ns, last_ns, sample_frame = snapshot_statistics()
    if sample_frame:
        print("[样本] 首帧: " + sample_frame)

    if count < 2:
        print("[WARN] 仅收到 " + str(count) + " 帧，无法统计帧率")
        return

    # 用首末帧时间戳计算，避免把 stop 下发与回调收尾的延迟算进统计窗口
    elapsed_s = (last_ns - first_ns) / 1e9
    fps = compute_fps(count, first_ns, last_ns)
    if fps <= 0.0:
        print("[WARN] 首末帧时间戳异常（跨度 " + str(elapsed_s) + " 秒），无法统计帧率")
        return

    # 理论帧率按传入的 interval 计算
    expect_fps = 1000.0 / interval_ms
    reached = abs(fps - expect_fps) <= expect_fps * 0.05
    period_ms = elapsed_s * 1000.0 / (count - 1)

    print("[统计] 收到 " + str(count) + " 帧，首末帧跨度 " + str(elapsed_s) + " 秒，平均周期 "
          + str(period_ms) + " ms，实际帧率 " + str(fps) + " Hz（理论 " + str(expect_fps) + " Hz，"
          + ("达标" if reached else "偏差超过 5%") + "）")


# ============================================================
# 主程序
# ============================================================

def main():
    # 解析命令行参数: python3 ex_robot_state_callback.py [-ip 192.168.1.13]，默认 192.168.1.13
    ip = "192.168.1.13"
    if len(sys.argv) >= 3 and sys.argv[1] in ("-ip", "--ip"):
        ip = sys.argv[2]

    # ---- 获取 SDK 版本 ----
    version = get_library_version()
    print("[信息] SDK 版本: " + version)

    # ---- 连接 6001 端口（控制端口）----
    print_separator("连接 6001 端口")
    sock_6001 = connect_robot(ip, "6001")
    if sock_6001 < 0:
        print("[ERROR] 连接 6001 端口失败")
        return -1
    print("[信息] 6001 连接成功 (socket = " + str(sock_6001) + ")")

    # ---- 连接 7000 端口（状态端口）----
    print_separator("连接 7000 端口")
    sock_7000 = connect_robot(ip, "7000")
    if sock_7000 < 0:
        print("[ERROR] 连接 7000 端口失败")
        disconnect_robot(sock_6001)
        return -1
    print("[信息] 7000 连接成功 (socket = " + str(sock_7000) + ")")

    # ---- 注册状态回调 ----
    print_separator("注册状态回调")
    ret = robot_state_callback(sock_7000, on_robot_state)
    if ret != SUCCESS:
        print("[ERROR] 注册回调失败，错误码: " + str(ret))
        disconnect_robot(sock_7000)
        disconnect_robot(sock_6001)
        return -1
    print("  [成功] robot_state_callback")
    print("  [信息] 回调已注册，后续收到状态帧时会自动触发")

    # ---- 分别订阅 ACS / MCS / 关节速度 / 关节力矩，10ms 周期统计帧率 ----
    interval_ms = 10  # 10ms 对应理论 100Hz
    duration_s = 3    # 每个用例的统计时长（秒）
    cases = [
        SubscribeCase("关节坐标 ACS", 0, False, False),
        SubscribeCase("基坐标 MCS", 1, False, False),
        SubscribeCase("关节速度", -1, True, False),
        SubscribeCase("关节力矩", -1, False, True),
    ]
    for subscribe_case in cases:
        run_case(sock_7000, subscribe_case, interval_ms, duration_s)

    # ---- 断开 ----
    print_separator("断开连接")
    disconnect_robot(sock_7000)
    disconnect_robot(sock_6001)
    print("[信息] 已断开连接")

    print("\n[信息] 状态订阅示例程序运行完毕")
    return 0


if __name__ == "__main__":
    main()
