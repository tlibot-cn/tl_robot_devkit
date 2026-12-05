#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# ex_track_queue_drag.py
# @brief 拖拽示教 + 轨迹记录/回放 + 拖动轨迹导出备份示例（由 ex_track_queue_drag.cpp 改写为 Python）
# @attention
#   - 确保机械臂供电正常、网络通信正常
#   - 拖拽需在示教模式（set_current_mode(sock, RobotMode.TEACH)）下进行
#   - 拖拽期间请注意安全，确保周围无人
#   - 拖拽方式为力矩模式（set_darg_mode(sock, DragMode.TORQUE)），需在
#     set_teach_type(sock, TeachType.DRAG) 之前设置
#   - 回放时机械臂会自动运动，请确认回放路径周围无障碍物
#   - 轨迹固定保存为 dragPos 目录下的 4.txt；回放后导出到 ./drag_traj，再将该目录中的轨迹
#     （含此前的 2.txt）导入控制器
#   - 导入会把本次录制的 4.txt 一并写回控制器，因此示例在导入之后删除 4.txt，
#     控制器上最终只保留导入进来的其他轨迹文件
#   - 导入前需等控制器文件服务（5000 端口）释放上一个会话，导出后紧接着导入、导入后紧接着删除
#     都会被拒绝连接，示例会自动等待并重试；回放结果未确认时不改动控制器文件
#   - 运行: python3.10 ex_track_queue_drag.py [-ip 192.168.1.13] [-idir ./drag_traj]
#

import sys
import os
import time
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

# 本 SDK 的 Python 接口模块为同目录 tl_interface
from tl_interface import *

# 状态枚举（ServoState / RobotMode / TeachType / DragMode / RunState）由
# nanobind 绑定导出，可直接使用，无需手写数值常量。


# ============================================================
# 工具函数
# ============================================================

def enable_servo(sock):
    """伺服上电（对齐 C++ 版 enable_servo）"""
    print("--- 检查伺服状态 ---")

    clear_error(sock)
    time.sleep(0.3)
    set_servo_poweroff(sock)
    time.sleep(0.3)

    state = ServoState.STOP
    ret, state = get_servo_state(sock, state)
    if ret != SUCCESS:
        print("[ERROR] 获取伺服状态失败: %d" % ret)
        return
    print("  [信息] 当前伺服状态: %d (ServoState: 0停止 1就绪 2报警 3运行)" % int(state))

    if state == ServoState.ALARM:
        print("[ERROR] 伺服处于报警状态，无法上电，请排查报警原因后重试")
        return

    if state == ServoState.RUNNING:
        print("[INFO] 机械臂已在使能上电状态")
        return

    if state == ServoState.STOP:
        print("  [信息] 伺服处于停止状态，设置就绪...")
        ret = set_servo_state(sock, ServoState.READY)
        if ret != SUCCESS and ret != OPERATION_NOT_ALLOWED:
            print("[ERROR] 设置伺服就绪失败: %d" % ret)
            return
        time.sleep(0.5)

    print("  [信息] 上电使能...")
    ret = set_servo_poweron(sock)
    if ret != SUCCESS:
        print("[ERROR] 上电失败: %d" % ret)
        return
    time.sleep(2)

    ret, state = get_servo_state(sock, state)
    if state == ServoState.RUNNING:
        print("[INFO] 机械臂使能上电成功（servo_state = %d）" % int(state))
    else:
        print("[ERROR] 机械臂使能上电失败（servo_state = %d）" % int(state))


def disable_servo(sock):
    """伺服下电（对齐 C++ 版 disable_servo）"""
    state = ServoState.STOP
    ret, state = get_servo_state(sock, state)
    if state == ServoState.READY:
        print("[INFO] 机械臂已使能下电")
        return
    if state == ServoState.RUNNING:
        set_servo_poweroff(sock)
        ret, state = get_servo_state(sock, state)
        print("[INFO] 机械臂使能下电成功（servo_state = %d）" % int(state))
        return
    print("[INFO] 机械臂使能下电失败（servo_state = %d）" % int(state))


def wait_playback_done(sock, timeout_seconds):
    """轮询等待回放结束（对齐 C++ 版 wait_playback_done）

    回放指令下发后控制器需要短暂时间才进入运行态，只读到"停止"不足以判定结束，
    因此先观测到运行态（RunState.RUNNING）再等其回到停止；5 秒内始终未见运行态时
    视为轨迹极短已结束。

    返回 True 表示回放已结束；False 表示等待超时（机械臂可能仍在运动）。
    """
    started_at = time.monotonic()
    seen_running = False

    while time.monotonic() - started_at < timeout_seconds:
        state = RunState.STOP
        ret, state = get_robot_running_state(sock, state)
        if ret == SUCCESS:
            if state == RunState.RUNNING:
                seen_running = True
            elif state == RunState.STOP and seen_running:
                return True
        if not seen_running and (time.monotonic() - started_at) > 5:
            return True  # 轨迹极短已结束，或回放未真正启动
        time.sleep(0.2)
    return False


def retry_file_service(action, op, max_attempts=3):
    """通过控制器文件服务执行一次操作，失败时等待后重试

    控制器的文件服务（5000 端口）同一时间只处理一个会话：上一次操作刚结束时服务仍占用
    连接，紧接着发起导入或删除会被拒绝连接（返回 DISCONNECT）。实测上一次操作结束后约
    2 秒服务才恢复监听，因此每次尝试前先等待再调用。

    返回 True 表示操作成功；False 表示全部尝试失败。
    """
    settle = 3  # 秒

    for attempt in range(1, max_attempts + 1):
        print("[INFO] 等待 %d 秒让控制器文件服务就绪（%s，第 %d/%d 次尝试）..."
              % (settle, action, attempt, max_attempts))
        time.sleep(settle)

        ret = op()
        if ret == SUCCESS:
            return True

        print("[WARN] %s失败，错误码: %d（%d）" % (action, ret, int(ret)))
        if ret != DISCONNECT and ret != RECEIVE_FAILED:
            break  # 参数错误等非连接类失败，重试无意义
    return False


# ============================================================
# 主函数
# ============================================================

def main():
    # 解析命令行参数: python3 ex_track_queue_drag.py [-ip 192.168.1.13] [-idir ./drag_traj]
    #   -ip   控制器 IP，默认 192.168.1.13
    #   -idir 导入目录，缺省与导出目录（./drag_traj）相同
    ip = "192.168.1.13"
    port = "6001"
    import_dir = ""
    args = sys.argv[1:]
    idx = 0
    while idx < len(args):
        if args[idx] in ("-ip", "--ip") and idx + 1 < len(args):
            ip = args[idx + 1]
            idx += 2
        elif args[idx] in ("-idir", "--import-dir") and idx + 1 < len(args):
            import_dir = args[idx + 1]
            idx += 2
        else:
            idx += 1

    # 打印 SDK 版本（接口不支持时可忽略）
    try:
        version = get_library_version()
        print("[INFO] SDK 版本: %s" % version)
    except Exception:
        pass

    # ---- 连接控制器 ----
    print("[INFO] 连接控制器...")
    sock = connect_robot(ip, port)
    if sock < 0:
        print("[ERROR] 连接失败，程序退出!")
        return -1
    print("[INFO] 连接成功 (socket=%d)" % sock)

    # ---- 使能上电 ----
    enable_servo(sock)

    # ====================================================================
    # 第一部分：拖拽示教 + 轨迹记录/回放
    # ====================================================================

    # ---- 切换为示教模式（拖拽需在示教模式下执行）----
    print("[INFO] **********切换为示教模式**********")
    ret = set_current_mode(sock, RobotMode.TEACH)  # 0-示教模式
    if ret != SUCCESS:
        print("[ERROR] 切换示教模式失败，错误码: %d" % ret)
    else:
        print("[INFO] 已切换为示教模式")
    print()

    # ---- 设置拖拽方式（TORQUE 力矩模式，需在切拖拽类型前设置）----
    print("[INFO] **********设置拖拽方式（TORQUE）**********")
    ret = set_darg_mode(sock, DragMode.TORQUE)  # DragMode.TORQUE 力矩模式
    if ret != SUCCESS:
        print("[ERROR] 设置拖拽模式失败，错误码: %d" % ret)
    else:
        print("[INFO] 设置拖拽模式成功（TORQUE 力矩模式）")
    print()

    # ---- 设置示教类型为拖拽（0=点动 1=拖拽）----
    print("[INFO] **********设置示教类型为拖拽**********")
    ret = set_teach_type(sock, TeachType.DRAG)  # 1-拖拽
    if ret != SUCCESS:
        print("[ERROR] 设置示教类型失败，错误码: %d" % ret)
    else:
        print("[INFO] 已切换为拖拽示教类型")
    print()

    # ---- 轨迹记录开始（记录拖拽路径）----
    print("[INFO] **********轨迹记录开始**********")
    max_sampling_num = 10000  # 最大采样点数 [200, 12000]
    sampling_interval = 1     # 采样间隔，单位秒，范围 [0.03, 1]（取1秒，已验证可正常回放）
    ret = track_record_start(sock, max_sampling_num, sampling_interval)
    if ret != SUCCESS:
        print("[ERROR] 轨迹记录开始失败，错误码: %d" % ret)
    else:
        print("[INFO] 轨迹记录已开始（maxSamplingNum=%d, samplingInterval=%ds）" % (max_sampling_num, sampling_interval))
    print()

    # ---- 查询轨迹记录状态（nanobind 绑定返回 (Result, bool) 元组）----
    record_status = False
    ret, record_status = get_track_record_status(sock, record_status)
    if ret == SUCCESS:
        print("[INFO] 轨迹记录状态: %s" % ("开启" if record_status else "关闭"))
    print()

    # ---- 等待用户手动拖拽记录轨迹（用户拖拽完成后按回车继续）----
    print("[INFO] 机械臂已进入拖拽状态，请手动拖拽机械臂记录轨迹...")
    print("[INFO] 拖拽完成后请按 Enter 键继续...")
    try:
        input()
    except (EOFError, KeyboardInterrupt):
        pass

    # ---- 轨迹记录关闭 ----
    print("[INFO] **********轨迹记录关闭**********")
    ret = track_record_stop(sock)
    if ret != SUCCESS:
        print("[ERROR] 轨迹记录关闭失败，错误码: %d" % ret)
    else:
        print("[INFO] 轨迹记录已关闭")
    print()

    # ---- 退出拖拽模式（回放前需切回点动）----
    print("[INFO] **********退出拖拽模式**********")
    ret = set_teach_type(sock, TeachType.JOG)  # 0-点动
    if ret != SUCCESS:
        print("[ERROR] 切回点动模式失败，错误码: %d" % ret)
    else:
        print("[INFO] 已切回点动模式")
    print()

    # ---- 轨迹记录保存（保存到控制器 dragPos 目录，轨迹名固定为 4）----
    print("[INFO] 等待1秒后保存...")
    time.sleep(1)
    print("[INFO] **********轨迹记录保存（轨迹名固定为 4）**********")
    traj_name = "4"  # 固定轨迹名：保存后为 dragPos 目录下的 4.txt
    traj_file = traj_name + ".txt"  # 控制器 dragPos 目录中的文件名
    saved = False
    ret = track_record_save(sock, traj_name)
    if ret != SUCCESS:
        print("[ERROR] 轨迹记录保存失败，错误码: %d" % ret)
        print("[WARN] 轨迹保存失败，跳过回放与文件管理步骤")
    else:
        saved = True
        print("[INFO] 轨迹记录已保存（trajName = %s，即 %s）" % (traj_name, traj_file))
    print()

    # ---- 查询控制器中的拖动轨迹列表（drag_trajectory_get_list）----
    if saved:
        print("[INFO] **********查询拖动轨迹列表（drag_trajectory_get_list）**********")
        traj_files = VectorString()  # 出参必须是 VectorString 实例，传 list 不会回填
        list_ret = drag_trajectory_get_list(sock, traj_files)
        if list_ret != SUCCESS:
            print("[ERROR] 查询拖动轨迹列表失败，错误码: %d" % list_ret)
        elif len(traj_files) == 0:
            print("[INFO] 控制器中暂无拖动轨迹")
        else:
            print("[INFO] 控制器中共有 %d 个拖动轨迹（.json/.txt）:" % len(traj_files))
            for name in traj_files:
                print("  - %s" % name)
            if traj_file in traj_files:
                print("[INFO] 列表中已包含本次保存的 %s" % traj_file)
            else:
                print("[WARN] 列表中未找到本次保存的 %s" % traj_file)
        print()

    playback_done = False
    motion_unknown = False

    # ---- 轨迹回放（drag_trajectory_playback 按文件名复现已保存的轨迹）----
    if saved:
        print("[INFO] 等待1秒后开始回放...")
        time.sleep(1)
        print("[INFO] **********轨迹回放（drag_trajectory_playback: %s）**********" % traj_file)
        print("[WARN] 机械臂将自动回放记录的轨迹，请确认周围安全，按 Enter 键开始...")
        try:
            input()
        except (EOFError, KeyboardInterrupt):
            pass
        vel = 50  # 回放速度，范围 [1, 100]
        ret = drag_trajectory_playback(sock, traj_file, vel)
        if ret != SUCCESS:
            print("[ERROR] 轨迹回放失败，错误码: %d，跳过拖动轨迹导出/导入与轨迹清除" % ret)
        else:
            print("[INFO] 轨迹回放开始（%s, velocity = %d），等待完成..." % (traj_file, vel))
            playback_done = wait_playback_done(sock, 120)
            if playback_done:
                print("[INFO] 轨迹回放完成")
            else:
                motion_unknown = True
                print("[WARN] 未确认回放结束，跳过文件管理与下电步骤，请人工确认控制器状态")
        print()

    # 导出备份后从本地目录导入轨迹；本次录制的 4.txt 在导入之后再删除
    export_dir = "./drag_traj"
    import_dir_path = import_dir if import_dir else export_dir
    if playback_done:
        # ---- 导出控制器中的全部拖动轨迹到本地目录（末级目录不存在时自动创建）----
        print("[INFO] **********导出拖动轨迹（drag_trajectory_export）**********")
        export_ret = drag_trajectory_export(sock, export_dir)
        if export_ret != SUCCESS:
            print("[ERROR] 拖动轨迹导出失败，错误码: %d" % export_ret)
        else:
            print("[INFO] 拖动轨迹已导出到 %s" % export_dir)
        print()

        # ---- 从本地目录导入轨迹（目录内全部 .json/.txt，同名覆盖，会连同 4.txt 一起写回控制器）----
        print("[INFO] **********导入拖动轨迹（drag_trajectory_import: %s）**********" % import_dir_path)
        if retry_file_service("拖动轨迹导入", lambda: drag_trajectory_import(sock, import_dir_path)):
            print("[INFO] 拖动轨迹已从 %s 导入控制器" % import_dir_path)
        else:
            print("[ERROR] 拖动轨迹导入失败，请确认目录存在且其中轨迹文件名合法（.json/.txt）")
        print()

        # ---- 轨迹清除（清除控制器中的轨迹记录缓冲区，不影响已保存的文件）----
        print("[INFO] **********轨迹清除**********")
        ret = track_record_delete(sock)
        if ret != SUCCESS:
            print("[ERROR] 轨迹清除失败，错误码: %d" % ret)
        else:
            print("[INFO] 轨迹记录缓冲区已清除")
    print()

    # ---- 删除本次录制的轨迹文件（drag_trajectory_delete: 4.txt）----
    # 导入会把 4.txt 一并写回控制器，因此删除必须放在导入之后；回放结果未确认时不改动控制器文件，
    # 避免在控制器可能仍在读取轨迹时删除。
    if saved and not motion_unknown:
        print("[INFO] **********删除录制的轨迹（drag_trajectory_delete: %s）**********" % traj_file)
        if retry_file_service("拖动轨迹删除", lambda: drag_trajectory_delete(sock, traj_file)):
            print("[INFO] 已删除控制器上的 %s" % traj_file)
        else:
            print("[ERROR] 删除 %s 失败，请手动清理控制器 dragPos 目录" % traj_file)
        print()

    # ---- 使能下电（回放结果未确认时不主动下电，避免运动中断电）----
    if motion_unknown:
        print("[WARN] 机械臂可能仍在运动，跳过下电，请人工确认控制器状态后下电")
    else:
        disable_servo(sock)

    # ---- 断开控制器连接 ----
    print("[INFO] 断开控制器连接...")
    ret = disconnect_robot(sock)
    if ret != SUCCESS:
        print("[ERROR] 断开连接失败，程序退出!")
        return -1
    print("[INFO] 断开连接成功")
    return 0


if __name__ == "__main__":
    exit(main())
