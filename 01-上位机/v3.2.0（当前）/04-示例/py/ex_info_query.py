#!/usr/bin/env python3
#
# ex_info_query.py
# @brief 相关信息查询接口（包括获取 SDK 版本、控制器连接/断开、
#        当前坐标、运行状态、DH 参数、指定关节参数、指定关节位置、六维力传感器数据、
#        关节软件版本号、碰撞防护等级、电流环拖动示教灵敏度、机器人类型、
#        末端线速度/关节速度、当前速度、点位是否可达、笛卡尔空间参数、
#        工具坐标范围参数、
#        电机转速、电机扭矩、电机电流、电机负载、关节电压、关节温度）
# @attention 确保机械臂供电正常、网络通信正常
# @note 运行步骤
#       运行: python3 ex_info_query.py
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


# def enable_servo(socket_fd):
#     """使能上电 —— 先清错，再检查伺服状态，报警则报错退出，最后上电"""
#     print("--- 检查伺服状态 ---")

#     # 1. 先清除控制器错误和报警，再下电复位确保状态同步
#     ret = clear_error(socket_fd)
#     time.sleep(0.3)
#     set_servo_poweroff(socket_fd)
#     time.sleep(0.3)

#     # 2. 检查伺服状态
#     state = ServoState.STOP
#     ret, state = get_servo_state(socket_fd, state)
#     if ret != SUCCESS:
#         print(f"[ERROR] 获取伺服状态失败: {ret}")
#         return
#     print(f"  [信息] 当前伺服状态: {int(state)} (ServoState.STOP/READY/ALARM/RUNNING)")

#     if state == ServoState.ALARM:
#         print("[ERROR] 伺服处于报警状态，无法上电，请排查报警原因后重试")
#         return

#     if state == ServoState.RUNNING:
#         print("[INFO] 机械臂已在使能上电状态")
#         return

#     # 3. 上电流程
#     if state == ServoState.STOP:
#         print("  [信息] 伺服处于停止状态，设置就绪...")
#         ret = set_servo_state(socket_fd, ServoState.READY)
#         if ret != SUCCESS and ret != OPERATION_NOT_ALLOWED:
#             print(f"[ERROR] 设置伺服就绪失败: {ret}")
#             return
#         time.sleep(0.5)

#     print("  [信息] 上电使能...")
#     ret = set_servo_poweron(socket_fd)
#     if ret != SUCCESS:
#         print(f"[ERROR] 上电失败: {ret}")
#         return
#     time.sleep(2)

#     # 4. 确认结果
#     _, state = get_servo_state(socket_fd, state)
#     if state == ServoState.RUNNING:
#         print("[INFO] 机械臂使能上电成功（servo_state = " + str(int(state)) + "）")
#     else:
#         print("[ERROR] 机械臂使能上电失败（servo_state = " + str(int(state)) + "）")


# def disable_servo(socket_fd):
#     """使能伺服下电"""
#     state = ServoState.STOP
#     _, state = get_servo_state(socket_fd, state)
#     if state == ServoState.READY:
#         print("[INFO] 机械臂已使能下电")
#     elif state == ServoState.RUNNING:
#         set_servo_poweroff(socket_fd)
#         _, state = get_servo_state(socket_fd, state)
#         print("[INFO] 机械臂使能下电成功（servo_state = " + str(int(state)) + "）")
#         return
#     print("[INFO] 机械臂使能下电失败（servo_state = " + str(int(state)) + "）")


def query_sensor_6d_data(socket_fd):
    """查询六维力传感器力信息"""
    print("[INFO] **********查询六维力传感器力信息**********")
    data = Sensor6DData()
    ret = get_sensor_6d_data(socket_fd, data)
    if ret != SUCCESS:
        print("[ERROR] 获取六维力传感器数据失败，错误码: " + str(ret))
        return
    print("[INFO] 传感器连接状态: " + ("已连接" if data.sensorConnected else "未连接"))
    print("[INFO] 原始数据: Fx=" + "{:.3f}".format(data.fxData) + ", Fy=" + "{:.3f}".format(data.fyData)
          + ", Fz=" + "{:.3f}".format(data.fzData) + ", Mx=" + "{:.3f}".format(data.mxData)
          + ", My=" + "{:.3f}".format(data.myData) + ", Mz=" + "{:.3f}".format(data.mzData))
    print("[INFO] 去皮数据: Fx=" + "{:.3f}".format(data.fxDataSubBase) + ", Fy=" + "{:.3f}".format(data.fyDataSubBase)
          + ", Fz=" + "{:.3f}".format(data.fzDataSubBase) + ", Mx=" + "{:.3f}".format(data.mxDataSubBase)
          + ", My=" + "{:.3f}".format(data.myDataSubBase) + ", Mz=" + "{:.3f}".format(data.mzDataSubBase))
    print("")


def show_joint_software_version(socket_fd):
    """查询关节软件版本号（query_joint_software_version）"""
    print("[INFO] **********查询关节软件版本号**********")
    for i in range(1, 7):
        ret, version = query_joint_software_version(socket_fd, i)
        if ret == SUCCESS:
            print("[INFO] 关节" + str(i) + " 软件版本: " + version)
        else:
            print("[ERROR] 查询关节" + str(i) + "软件版本失败，错误码: " + str(ret))
    print("")


def query_collision_detection_param(socket_fd):
    """查询碰撞防护等级"""
    print("[INFO] **********查询碰撞防护等级**********")
    param = CollisionPara()
    ret = get_collision_detection_param(socket_fd, param)
    if ret != SUCCESS:
        print("[ERROR] 获取碰撞防护等级失败，错误码: " + str(ret))
        return
    print("[INFO] 碰撞检测阈值（指令）: ", end="")
    for val in param.collisionDetection_run:
        print(str(val) + " ", end="")
    print("")
    print("[INFO] 碰撞检测阈值（点动）: ", end="")
    for val in param.collisionDetection_teach:
        print(str(val) + " ", end="")
    print("")
    print("[INFO] 指令位置响应时间: " + str(param.position_delay_time_ms_value) + " ms")
    print("[INFO] 误差允许时间: " + str(param.error_enable_time_ms_value) + " ms")
    print("[INFO] 机器人轴数: " + str(param.axisum))
    print("")


def query_current_teach_sensitivity(socket_fd):
    """获取电流环拖动示教灵敏度（get_current_teach_sensitivity）"""
    print("[INFO] **********获取电流环拖动示教灵敏度**********")
    friction_offsets = VectorDouble()
    ret = get_current_teach_sensitivity(socket_fd, friction_offsets)
    if ret != SUCCESS:
        print("[ERROR] 获取电流环拖动示教灵敏度失败，错误码: " + str(ret))
        return
    print("[INFO] 各关节电流环拖动示教灵敏度: ", end="")
    for i in range(len(friction_offsets)):
        print("J" + str(i + 1) + "=" + str(friction_offsets[i]) + " ", end="")
    print("")
    print("")


def query_tool_coordinate_range(socket_fd):
    """获取工具包络球参数（get_tool_coordinate_range）"""
    print("[INFO] **********获取工具包络球参数**********")
    tool_number = 1  # 工具编号，C++ 版使用 1
    range_param = ToolCoordinateRange()
    ret = get_tool_coordinate_range(socket_fd, tool_number, range_param)
    if ret != SUCCESS:
        print("[ERROR] 获取工具包络球参数失败，错误码: " + str(ret))
        return
    print("[INFO] X轴范围: [" + str(range_param.min_range_x) + ", " + str(range_param.max_range_x) + "]")
    print("[INFO] Y轴范围: [" + str(range_param.min_range_y) + ", " + str(range_param.max_range_y) + "]")
    print("[INFO] Z轴范围: [" + str(range_param.min_range_z) + ", " + str(range_param.max_range_z) + "]")
    print("[INFO] 工具握持方式: " + str(range_param.tool_hand_method))
    print("")


def show_robot_joint_param(socket_fd):
    """获取指定关节参数（get_robot_joint_param）"""
    print("[INFO] **********获取指定关节参数**********")
    joint_id = 1  # J1 轴
    joint_param = RobotJointParam()
    ret = get_robot_joint_param(socket_fd, joint_id, joint_param)
    if ret != SUCCESS:
        print("[ERROR] 获取关节" + str(joint_id) + "参数失败，错误码: " + str(ret))
        return
    print("[INFO] 关节" + str(joint_id) + "参数:")
    print("  减速比=" + str(joint_param.reduceRatio)
          + ", 额定转速=" + str(joint_param.ratedRotSpeed)
          + ", 最大加速度=" + str(joint_param.maxAcc)
          + ", 电机方向=" + str(joint_param.motorDirection)
          + ", 正向软限位=" + str(joint_param.maxPos)
          + ", 负向软限位=" + str(joint_param.minPos))
    print("")


def query_joint_position(socket_fd):
    """查询指定关节位置（get_joint_position）"""
    print("[INFO] **********查询指定关节位置（get_joint_position）**********")
    query_axis = 1  # 查询 J1 轴在基坐标系中的位置
    joint_pos = VectorDouble()  # 出参必须传 VectorDouble 实例
    ret = get_joint_position(socket_fd, query_axis, joint_pos)
    if ret != SUCCESS:
        print("[ERROR] 查询关节" + str(query_axis) + "位置失败，错误码: " + str(ret))
    else:
        print("[INFO] 关节" + str(query_axis) + "位置: ", end="")
        for val in joint_pos:
            print(str(val) + " ", end="")
        print("")
    print("")


def query_robot_type(socket_fd):
    """查询机器人类型（get_robot_type）"""
    print("[INFO] **********查询机器人类型**********")
    ret, robot_type = get_robot_type(socket_fd, RobotType.NONE)
    if ret != SUCCESS:
        print("[ERROR] 获取机器人类型失败，错误码: " + str(ret))
    else:
        print("[INFO] 机器人类型编号: " + str(int(robot_type)))
    print("")


def query_line_speed_and_joint_speed(socket_fd):
    """查询当前末端线速度和关节速度（get_current_line_speed_and_joint_speed）"""
    print("[INFO] **********查询当前末端线速度和关节速度**********")
    joint_speed = VectorDouble()        # 出参必须传 VectorDouble 实例
    joint_speed_sync = VectorDouble()   # 外部轴关节速度
    ret, line_speed = get_current_line_speed_and_joint_speed(socket_fd, joint_speed, joint_speed_sync)
    if ret != SUCCESS:
        print("[ERROR] 获取当前末端线速度和关节速度失败，错误码: " + str(ret))
    else:
        print("[INFO] 末端线速度: " + str(line_speed) + " mm/s")
        print("[INFO] 关节速度: ", end="")
        for val in joint_speed:
            print(str(val) + " ", end="")
        print("")
        print("[INFO] 外部轴关节速度: ", end="")
        for val in joint_speed_sync:
            print(str(val) + " ", end="")
        print("")
    print("")


def query_current_speed(socket_fd):
    """查询当前速度（get_speed）"""
    print("[INFO] **********查询当前速度**********")
    speed = 0
    ret, current_speed = get_speed(socket_fd, speed)
    if ret != SUCCESS:
        print("[ERROR] 获取当前速度失败，错误码: " + str(ret))
    else:
        print("[INFO] 当前速度: " + str(current_speed) + " (0<speed≤100 百分比)")
    print("")


def query_pos_reachable(socket_fd):
    """查询点位是否可达（get_pos_reachable，示例点位可自行修改）"""
    print("[INFO] **********查询点位是否可达**********")
    # 目标点位 14 位: [0]坐标系 0关节 1直角 2工具 3用户 [1]0角度制 1弧度制 [2]形态
    #              [3]工具号 [4]用户坐标号 [5][6]备用 [7-13]点位值
    pos = [0.0] * 14
    pos[0] = 0   # 关节坐标系
    pos[1] = 0   # 角度制
    # J1~J6（索引 7~12）全为 0
    movetype = "MOVJ"
    result = False
    ret, reachable = get_pos_reachable(socket_fd, pos, movetype, result)
    if ret != SUCCESS:
        print("[ERROR] 查询点位是否可达失败，错误码: " + str(ret))
    else:
        print("[INFO] 点位 " + movetype + " 是否可达: " + ("可达" if reachable else "不可达"))
    print("")


def query_cartesian_params(socket_fd):
    """查询笛卡尔空间参数（get_cartesian_params）"""
    print("[INFO] **********查询笛卡尔空间参数**********")
    cartesian_param = CartesianParam()
    ret = get_cartesian_params(socket_fd, cartesian_param)
    if ret != SUCCESS:
        print("[ERROR] 获取笛卡尔空间参数失败，错误码: " + str(ret))
        return
    print("[INFO] 笛卡尔空间参数:")
    print("  最大线速度: " + str(cartesian_param.maxSpeed) + " mm/s")
    print("  最大线加速度: " + str(cartesian_param.maxAcc) + " mm/s^2")
    print("  最大线减速度: " + str(cartesian_param.maxDec) + " mm/s^2")
    print("  最大姿态角速度: " + str(cartesian_param.maxAttitudeVel) + " deg/s")
    print("  速度限制方式: " + str(cartesian_param.speedLimitMode) + " (0-位姿 1-位置)")
    print("  绝对位置分辨率: " + str(cartesian_param.posResolution))
    print("  最大线加加速度: " + str(cartesian_param.maxJerk) + " mm/s^3")
    print("  插补方式: " + str(cartesian_param.interpType) + " (0-S型 1-梯形)")
    print("  最小加速时间: " + str(cartesian_param.minAccTime) + " ms")
    print("  最小减速时间: " + str(cartesian_param.minDecTime) + " ms")
    print("")


def query_motor_speed(socket_fd):
    """查询各关节电机当前转速（get_current_motor_speed）"""
    print("[INFO] **********查询各关节电机当前转速**********")
    motor_speed = VectorInt()        # 机器人本体电机转速，长度 7
    motor_speed_sync = VectorInt()   # 外部轴电机转速，长度 5
    ret = get_current_motor_speed(socket_fd, motor_speed, motor_speed_sync)
    if ret != SUCCESS:
        print("[ERROR] 获取电机转速失败，错误码: " + str(ret))
        return
    print("[INFO] 电机转速 (本体, RPM): ", end="")
    for val in motor_speed:
        print(str(val) + " ", end="")
    print("")
    print("[INFO] 电机转速 (外部轴, RPM): ", end="")
    for val in motor_speed_sync:
        print(str(val) + " ", end="")
    print("")
    print("")


def query_motor_torque(socket_fd):
    """查询各关节电机当前扭矩（get_current_motor_torque）"""
    print("[INFO] **********查询各关节电机当前扭矩**********")
    motor_torque = VectorInt()        # 机器人本体电机扭矩，长度 7
    motor_torque_sync = VectorInt()   # 外部轴电机扭矩，长度 5
    ret = get_current_motor_torque(socket_fd, motor_torque, motor_torque_sync)
    if ret != SUCCESS:
        print("[ERROR] 获取电机扭矩失败，错误码: " + str(ret))
        return
    print("[INFO] 电机扭矩 (本体, ‰): ", end="")
    for val in motor_torque:
        print(str(val) + " ", end="")
    print("")
    print("[INFO] 电机扭矩 (外部轴, ‰): ", end="")
    for val in motor_torque_sync:
        print(str(val) + " ", end="")
    print("")
    print("")


def query_motor_current(socket_fd):
    """查询各关节电机当前电流（get_current_motor_current，天链伺服电流，仅本体轴）"""
    print("[INFO] **********查询各关节电机当前电流**********")
    motor_current = VectorDouble()   # 机器人本体各关节电流，长度 7，单位 mA
    ret = get_current_motor_current(socket_fd, motor_current)
    if ret != SUCCESS:
        print("[ERROR] 获取电机电流失败，错误码: " + str(ret))
        return
    print("[INFO] 电机电流 (本体, mA): ", end="")
    for val in motor_current:
        print(str(val) + " ", end="")
    print("")
    print("")


def query_motor_payload(socket_fd):
    """查询各关节电机当前负载（get_current_motor_payload）"""
    print("[INFO] **********查询各关节电机当前负载**********")
    motor_payload = VectorDouble()        # 机器人本体电机负载，长度 7
    motor_payload_sync = VectorDouble()   # 外部轴电机负载，长度 5
    ret = get_current_motor_payload(socket_fd, motor_payload, motor_payload_sync)
    if ret != SUCCESS:
        print("[ERROR] 获取电机负载失败，错误码: " + str(ret))
        return
    print("[INFO] 电机负载 (本体, %): ", end="")
    for val in motor_payload:
        print(str(val) + " ", end="")
    print("")
    print("[INFO] 电机负载 (外部轴, %): ", end="")
    for val in motor_payload_sync:
        print(str(val) + " ", end="")
    print("")
    print("")


def query_joint_voltage(socket_fd):
    """查询各关节电压（get_joint_voltage，天链伺服电压，仅本体轴）"""
    print("[INFO] **********查询各关节电压**********")
    joint_voltage = VectorDouble()   # 机器人本体各关节电压，长度 7，单位 V
    ret = get_joint_voltage(socket_fd, joint_voltage)
    if ret != SUCCESS:
        print("[ERROR] 获取关节电压失败，错误码: " + str(ret))
        return
    print("[INFO] 关节电压 (本体, V): ", end="")
    for val in joint_voltage:
        print(str(val) + " ", end="")
    print("")
    print("")


def query_joint_temperature(socket_fd):
    """查询各关节电机温度（get_joint_temperature）"""
    print("[INFO] **********查询各关节电机温度**********")
    temperatures = VectorDouble()   # 各关节温度
    ret = get_joint_temperature(socket_fd, temperatures)
    if ret != SUCCESS:
        print("[ERROR] 获取关节温度失败，错误码: " + str(ret))
        return
    print("[INFO] 关节温度 (℃): ", end="")
    for val in temperatures:
        print(str(val) + " ", end="")
    print("")
    print("")


def main():
    # 定义IP地址和端口
    # 解析命令行参数: python3 ex_info_query.py [-ip 192.168.1.13]，默认 192.168.1.13
    ip = "192.168.1.13"
    if len(sys.argv) >= 3 and sys.argv[1] in ("-ip", "--ip"):
        ip = sys.argv[2]
    port = "6001"

    # 获取 SDK 版本
    version = get_library_version()
    print("[INFO] SDK 版本: " + version)

    # 连接控制器
    print("[INFO] 连接控制器...")
    socket_fd = connect_robot(ip, port)
    if socket_fd < 0:
        print("[ERROR] 连接失败，程序退出!")
        return -1
    print("[INFO] 连接成功 (socket=" + str(socket_fd) + ")")

    # 使能上电
    # enable_servo(socket_fd)

    print("")

    # ----获取机械臂当前坐标----
    print("[INFO] **********获取机械臂当前坐标**********")
    coord = Coord.JOINT
    current_position = VectorDouble()
    ret = get_current_position(socket_fd, coord, current_position)
    if ret != SUCCESS:
        print("[ERROR] 获取机械臂当前坐标失败，程序退出!")
        return -1
    print("[INFO] 机械臂当前坐标: ", end="")
    for pos in current_position:
        print(str(pos) + " ", end="")
    print("")
    print("")

    # ----获取机械臂运行状态----
    print("[INFO] **********获取机械臂运行状态**********")
    status = RunState.STOP
    ret, status = get_robot_running_state(socket_fd, status)
    if ret != SUCCESS:
        print("[ERROR] 获取机械臂运行状态失败，程序退出!")
        return -1
    if status == RunState.STOP:
        print("[INFO] 机械臂处于停止状态 (status = " + str(int(status)) + ")")
    elif status == RunState.PAUSE:
        print("[INFO] 机械臂处于暂停状态 (status = " + str(int(status)) + ")")
    elif status == RunState.RUNNING:
        print("[INFO] 机械臂处于运行状态 (status = " + str(int(status)) + ")")
    print("")

    # ----获取机械臂DH参数----
    print("[INFO] **********获取机械臂DH参数**********")
    dh_params = RobotDHParam()
    ret = get_robot_dh_param(socket_fd, dh_params)
    if ret != SUCCESS:
        print("[ERROR] 获取机械臂DH参数失败，程序退出!")
        return -1
    print("[INFO] 机械臂DH参数: ", end="")
    print("alpha=" + str(list(dh_params.alpha)) + ", a=" + str(list(dh_params.a))
          + ", theta=" + str(list(dh_params.theta)) + ", d=" + str(list(dh_params.d))
          + ", eulerAngle=" + str(dh_params.eulerAngle)
          + ", mountingAngle=" + str(dh_params.mountingAngle))
    print("")

    # ----获取指定关节参数----
    show_robot_joint_param(socket_fd)

    # ----查询六维力传感器力信息----
    query_sensor_6d_data(socket_fd)

    # ----查询指定关节位置----
    query_joint_position(socket_fd)

    # ----查询关节软件版本号----
    show_joint_software_version(socket_fd)

    # ----查询碰撞防护等级----
    query_collision_detection_param(socket_fd)

    # ----获取电流环拖动示教灵敏度----
    query_current_teach_sensitivity(socket_fd)

    # ----获取工具包络球参数----
    query_tool_coordinate_range(socket_fd)

    # ----查询机器人类型----
    query_robot_type(socket_fd)

    # ----查询当前末端线速度和关节速度----
    query_line_speed_and_joint_speed(socket_fd)

    # ----查询当前速度----
    query_current_speed(socket_fd)

    # ----查询点位是否可达----
    query_pos_reachable(socket_fd)

    # ----查询笛卡尔空间参数----
    query_cartesian_params(socket_fd)

    # ----查询各关节电机当前转速----
    query_motor_speed(socket_fd)

    # ----查询各关节电机当前扭矩----
    query_motor_torque(socket_fd)

    # ----查询各关节电机当前电流----
    query_motor_current(socket_fd)

    # ----查询各关节电机当前负载----
    query_motor_payload(socket_fd)

    # ----查询各关节电压----
    query_joint_voltage(socket_fd)

    # ----查询各关节电机温度----
    query_joint_temperature(socket_fd)

    # 使能下电
    # disable_servo(socket_fd)

    # 断开控制器连接
    print("[INFO] 断开控制器连接...")
    ret = disconnect_robot(socket_fd)
    if ret != SUCCESS:
        print("[ERROR] 断开连接失败，程序退出!")
        return -1
    print("[INFO] 断开连接成功")

    return 0


if __name__ == "__main__":
    exit(main())
