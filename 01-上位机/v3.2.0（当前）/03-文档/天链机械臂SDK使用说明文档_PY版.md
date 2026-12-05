<div align="center">

# 天链机械臂 SDK 使用说明文档

## Py 开发接口手册
**支持平台：Linux(x86‑64、ARM)、Windows**

**（Ver.3.2）**
**天链机器人有限责任公司**
**销售联系（Tel）：18090080872**

----- ----- ----- ----- -----

| 版本号 | 修改内容 | 修改日期 | 修改人 |
| :---: | :---: | :---: | :---: |
| V1.0 | 完成说明文档初步全部撰写 | 2026.4.25 | 何向阳 |
| V2.0 | 文档内容修改完善 | 2026.8.07 | 曹芩滔 |
| V3.0.2 | 发布版本文档内容修改完善 | 2026.8.31 | 刘鑫 |
| V3.1.0 | 发布版本文档内容修改完善 | 2026.9.12 | ShiHongchao |
| V3.2.0 | 发布版本文档内容修改完善 | 2026.11.23 | — |

----- ----- ----- ----- -----
</div>

# **目录**

- [一．概述](#一概述)
- [二．支持的操作系统、软件版本与运行依赖](#二支持的操作系统软件版本与运行依赖)
- [三．工程接入与编译](#三工程接入与编译)
  - [3.1 Python 项目接入](#31-python-项目接入)
- [四．SDK接口说明](#四sdk接口说明)
  - [4.1 接口通用规则](#41-接口通用规则)
  - [4.2 连接管理接口](#42-连接管理接口)
    - [4.2.1 connect_robot - 创建机械臂连接控制句柄](#421-connect_robot---创建机械臂连接控制句柄)
    - [4.2.2 disconnect_robot - 关闭所有机械臂连接](#422-disconnect_robot---关闭所有机械臂连接)
    - [4.2.3 get_connection_status - 获取控制器连接状态](#423-get_connection_status---获取控制器连接状态)
    - [4.2.4 get_controller_network_config - 获取控制器网络配置](#424-get_controller_network_config---获取控制器网络配置)
    - [4.2.5 set_controller_network_config - 设置控制器网络配置](#425-set_controller_network_config---设置控制器网络配置)
  - [4.3 日志管理接口](#43-日志管理接口)
    - [4.3.1 log_download_by_quantity - 保存日志到文件](#431-log_download_by_quantity---保存日志到文件)
    - [4.3.2 set_log_level - 设置日志级别](#432-set_log_level---设置日志级别)
  - [4.4 基础状态查询接口](#44-基础状态查询接口)
    - [4.4.1 get_current_position - 获取机械臂当前坐标信息](#441-get_current_position---获取机械臂当前坐标信息)
    - [4.4.2 get_robot_running_state - 获取作业文件运行状态](#442-get_robot_running_state---获取作业文件运行状态)
    - [4.4.3 get_servo_state - 获取伺服状态](#443-get_servo_state---获取伺服状态)
    - [4.4.4 get_current_mode - 获取机器人当前模式](#444-get_current_mode---获取机器人当前模式)
    - [4.4.5 get_robot_dh_param - 获取机械臂 DH 参数](#445-get_robot_dh_param---获取机械臂-dh-参数)
    - [4.4.6 get_library_version - 读取机械臂软件信息](#446-get_library_version---读取机械臂软件信息)
    - [4.4.7 get_robot_joint_param - 获取关节参数](#447-get_robot_joint_param---获取关节参数)
    - [4.4.8 query_joint_software_version - 查询指定关节（轴）的软件版本号](#448-query_joint_software_version---查询指定关节轴的软件版本号)
    - [4.4.9 get_robot_state - 获取机器人整体状态](#449-get_robot_state---获取机器人整体状态)
    - [4.4.10 get_robot_type - 获取机器人类型](#4410-get_robot_type---获取机器人类型)
    - [4.4.11 get_current_line_speed_and_joint_speed - 获取当前线速度与关节速度](#4411-get_current_line_speed_and_joint_speed---获取当前线速度与关节速度)
    - [4.4.12 get_pos_reachable - 查询点位可达性](#4412-get_pos_reachable---查询点位可达性)
    - [4.4.13 robot_state_callback - 注册机器人状态回调](#4413-robot_state_callback---注册机器人状态回调)
    - [4.4.14 get_speed - 获取速度](#4414-get_speed---获取速度)
    - [4.4.15 get_cartesian_params - 获取笛卡尔参数](#4415-get_cartesian_params---获取笛卡尔参数)
    - [4.4.16 get_joint_position - 查询指定关节位置](#4416-get_joint_position---查询指定关节位置)
  - [4.5 伺服状态与系统参数设置接口](#45-伺服状态与系统参数设置接口)
    - [4.5.1 clear_error - 清除系统错误/清除关节错误代码](#451-clear_error---清除系统错误清除关节错误代码)
    - [4.5.2 set_servo_state - 设置伺服就绪状态(使能)](#452-set_servo_state---设置伺服就绪状态使能)
    - [4.5.3 set_servo_poweron - 设置伺服上电状态(先使能)](#453-set_servo_poweron---设置伺服上电状态先使能)
    - [4.5.4 set_servo_poweroff - 设置伺服下电状态](#454-set_servo_poweroff---设置伺服下电状态)
    - [4.5.5 set_speed - 设置速度](#455-set_speed---设置速度)
    - [4.5.6 restore_default_param_DH - 恢复机械臂默认DH参数](#456-restore_default_param_dh---恢复机械臂默认dh参数)
    - [4.5.7 set_cartesian_params - 设置机器人笛卡尔参数](#457-set_cartesian_params---设置机器人笛卡尔参数)
    - [4.5.8 restore_network_factory_settings - 恢复网络出厂设置](#458-restore_network_factory_settings---恢复网络出厂设置)
    - [4.5.9 set_robot_joint_param - 设置当前机器人关节参数](#459-set_robot_joint_param---设置当前机器人关节参数)
    - [4.5.10 set_controller_ip - 配置控制器有线网口IP](#4510-set_controller_ip---配置控制器有线网口ip)
    - [4.5.11 set_robot_dh_param - 设置机器人 DH 参数](#4511-set_robot_dh_param---设置机器人-dh-参数)
    - [4.5.12 set_zero_pos_deviation - 设置零位偏差](#4512-set_zero_pos_deviation---设置零位偏差)
    - [4.5.13 set_axis_zero_position - 标定当前状态下的零位/指定关节当前位置为零位](#4513-set_axis_zero_position---标定当前状态下的零位指定关节当前位置为零位)
    - [4.5.14 set_receive_error_or_warnning_message_callback - 设置错误警告回调](#4514-set_receive_error_or_warnning_message_callback---设置错误警告回调)
  - [4.6 六维力传感器查询接口](#46-六维力传感器查询接口)
    - [4.6.1 set_six_dimensional_force_communication_params - 配置六维力传感器数据](#461-set_six_dimensional_force_communication_params---配置六维力传感器数据)
    - [4.6.2 get_six_dimensional_force_communication_params - 获取六维力传感器通讯参数](#462-get_six_dimensional_force_communication_params---获取六维力传感器通讯参数)
    - [4.6.3 get_sensor_base_param - 获取六维力传感器的基础参数](#463-get_sensor_base_param---获取六维力传感器的基础参数)
    - [4.6.4 mark_base_sensor - 执行六维力传感器标定](#464-mark_base_sensor---执行六维力传感器标定)
    - [4.6.5 get_sensor_6d_data - 获取六维力传感器数据](#465-get_sensor_6d_data---获取六维力传感器数据)
    - [4.6.6 get_payload_param_by_sensor - 获取六维力传感器负载参数](#466-get_payload_param_by_sensor---获取六维力传感器负载参数)
  - [4.7 碰撞检测接口](#47-碰撞检测接口)
    - [4.7.1 get_collision_detection_param - 查询碰撞防护等级](#471-get_collision_detection_param---查询碰撞防护等级)
    - [4.7.2 set_collision - 设置碰撞防护参数](#472-set_collision---设置碰撞防护参数)
    - [4.7.3 get_collision - 获取碰撞防护参数](#473-get_collision---获取碰撞防护参数)
  - [4.8 电机与关节监控接口](#48-电机与关节监控接口)
    - [4.8.1 get_current_motor_speed - 获取各关节电机当前转速](#481-get_current_motor_speed---获取各关节电机当前转速)
    - [4.8.2 get_current_motor_torque - 获取各关节电机当前扭矩](#482-get_current_motor_torque---获取各关节电机当前扭矩)
    - [4.8.3 get_current_motor_current - 获取各关节电机当前电流](#483-get_current_motor_current---获取各关节电机当前电流)
    - [4.8.4 get_current_motor_payload - 获取各关节电机当前负载](#484-get_current_motor_payload---获取各关节电机当前负载)
    - [4.8.5 get_joint_voltage - 获取各关节电压](#485-get_joint_voltage---获取各关节电压)
    - [4.8.6 get_joint_temperature - 获取关节电机温度](#486-get_joint_temperature---获取关节电机温度)
  - [4.9 作业运动控制接口](#49-作业运动控制接口)
    - [4.9.1 job_insert_moveJ - 作业里添加关节运动关节空间运动](#491-job_insert_movej---作业里添加关节运动关节空间运动)
    - [4.9.2 job_insert_moveL - 作业里添加关节运动笛卡尔空间直线运动](#492-job_insert_movel---作业里添加关节运动笛卡尔空间直线运动)
    - [4.9.3 job_insert_moveC - 作业里添加关节运动笛卡尔空间圆弧运动](#493-job_insert_movec---作业里添加关节运动笛卡尔空间圆弧运动)
    - [4.9.4 job_open - 打开指定作业文件](#494-job_open---打开指定作业文件)
    - [4.9.5 job_create - 创建作业文件名](#495-job_create---创建作业文件名)
    - [4.9.6 job_get_all_jobfile_name - 获取全部作业文件名](#496-job_get_all_jobfile_name---获取全部作业文件名)
    - [4.9.7 job_run - 启动指定作业文件](#497-job_run---启动指定作业文件)
  - [4.10 实时运动控制接口](#410-实时运动控制接口)
    - [4.10.1 robot_movej - 关节空间运动到目标位姿](#4101-robot_movej---关节空间运动到目标位姿)
    - [4.10.2 robot_movel - 笛卡尔空间直线运动到目标位姿](#4102-robot_movel---笛卡尔空间直线运动到目标位姿)
    - [4.10.3 robot_go_home - 机器人回原点（home）](#4103-robot_go_home---机器人回原点home)
    - [4.10.4 robot_go_to_reset_position - 机器人回到复位位置](#4104-robot_go_to_reset_position---机器人回到复位位置)
  - [4.11 坐标系与用户坐标管理接口](#411-坐标系与用户坐标管理接口)
    - [4.11.1 set_user_coordinate_data - 设置用户坐标](#4111-set_user_coordinate_data---设置用户坐标)
    - [4.11.2 set_user_coord_number - 设置用户坐标编号](#4112-set_user_coord_number---设置用户坐标编号)
    - [4.11.3 set_user_coord_para - 设置用户坐标参数](#4113-set_user_coord_para---设置用户坐标参数)
    - [4.11.4 get_user_coord_para - 获取当前使用的用户坐标的参数](#4114-get_user_coord_para---获取当前使用的用户坐标的参数)
    - [4.11.5 get_user_coord_number - 获取当前使用的用户坐标编号](#4115-get_user_coord_number---获取当前使用的用户坐标编号)
    - [4.11.6 get_current_coord - 获取当前工作坐标系](#4116-get_current_coord---获取当前工作坐标系)
    - [4.11.7 set_current_coord - 切换示教运动坐标系](#4117-set_current_coord---切换示教运动坐标系)
    - [4.11.8 calibration_oxy - 三点法自动设置用户坐标系](#4118-calibration_oxy---三点法自动设置用户坐标系)
    - [4.11.9 calculate_user_coordinate - 计算用户坐标](#4119-calculate_user_coordinate---计算用户坐标)
    - [4.11.10 get_target_coord_pos_value - 获取指定坐标下的位置](#41110-get_target_coord_pos_value---获取指定坐标下的位置)
    - [4.11.11 get_local_pos_p_value - 获取本地位置变量 P 值](#41111-get_local_pos_p_value---获取本地位置变量-p-值)
    - [4.11.12 set_default_cartesian_params - 设置笛卡尔参数为默认值](#41112-set_default_cartesian_params---设置笛卡尔参数为默认值)
  - [4.12 工具手相关接口](#412-工具手相关接口)
    - [4.12.1 get_tool_hand_number - 获取当前使用的工具手编号](#4121-get_tool_hand_number---获取当前使用的工具手编号)
    - [4.12.2 set_tool_hand_number - 设置工具手编号](#4122-set_tool_hand_number---设置工具手编号)
    - [4.12.3 set_tool_hand_param - 设置工具手参数](#4123-set_tool_hand_param---设置工具手参数)
    - [4.12.4 get_tool_hand_param - 获取当前工具手参数](#4124-get_tool_hand_param---获取当前工具手参数)
    - [4.12.5 set_tool_coordinate_range - 设置工具包络球参数（工具坐标范围参数）](#4125-set_tool_coordinate_range---设置工具包络球参数工具坐标范围参数)
    - [4.12.6 get_tool_coordinate_range - 获取工具包络球参数（工具坐标范围参数）](#4126-get_tool_coordinate_range---获取工具包络球参数工具坐标范围参数)
  - [4.13 示教操作接口](#413-示教操作接口)
    - [4.13.1 robot_start_jogging - 点动](#4131-robot_start_jogging---点动)
    - [4.13.2 robot_stop_jogging - 停止点动](#4132-robot_stop_jogging---停止点动)
  - [4.14 全局路点管理接口](#414-全局路点管理接口)
    - [4.14.1 set_global_position - 新增全局路点/设置全局路点](#4141-set_global_position---新增全局路点设置全局路点)
    - [4.14.2 get_global_position - 查询全局 GP 点位](#4142-get_global_position---查询全局-gp-点位)
    - [4.14.3 set_global_string - 设置全局字符串变量](#4143-set_global_string---设置全局字符串变量)
    - [4.14.4 get_global_string - 获取全局字符串变量](#4144-get_global_string---获取全局字符串变量)
    - [4.14.5 get_global_sync_position - 获取全局同步位置](#4145-get_global_sync_position---获取全局同步位置)
    - [4.14.6 get_global_variant - 获取全局变量](#4146-get_global_variant---获取全局变量)
  - [4.15 模式与 IO 控制接口](#415-模式与-io-控制接口)
    - [4.15.1 set_current_mode - 设置机器人模式（切换示教模式和运动模式）](#4151-set_current_mode---设置机器人模式切换示教模式和运动模式)
    - [4.15.2 set_digital_output - 设置数字 IO 输出](#4152-set_digital_output---设置数字-io-输出)
    - [4.15.3 get_digital_output - 获取所有数字 IO 输出](#4153-get_digital_output---获取所有数字-io-输出)
    - [4.15.4 get_digital_input - 获取所有 IO 输入状态](#4154-get_digital_input---获取所有-io-输入状态)
    - [4.15.5 set_analog_output - 设置模拟量输出](#4155-set_analog_output---设置模拟量输出)
    - [4.15.6 get_analog_input - 获取模拟量输入](#4156-get_analog_input---获取模拟量输入)
    - [4.15.7 get_analog_output - 获取模拟量输出](#4157-get_analog_output---获取模拟量输出)
    - [4.15.8 get_io_type - 获取 IO 类型](#4158-get_io_type---获取-io-类型)
    - [4.15.9 get_IO_reset_function - 获取 IO 复位功能](#4159-get_io_reset_function---获取-io-复位功能)
  - [4.16 算法接口](#416-算法接口)
    - [4.16.1 get_origin_coord_to_target_coord - 坐标转换算法](#4161-get_origin_coord_to_target_coord---坐标转换算法)
    - [4.16.2 get_quat2rpy - 四元数 转 欧拉角](#4162-get_quat2rpy---四元数-转-欧拉角)
    - [4.16.3 get_rpy2quat - 欧拉角 转 四元数](#4163-get_rpy2quat---欧拉角-转-四元数)
    - [4.16.4 get_rpy2r - 欧拉角 转 旋转矩阵](#4164-get_rpy2r---欧拉角-转-旋转矩阵)
    - [4.16.5 get_tr2r - 位姿 转 旋转矩阵](#4165-get_tr2r---位姿-转-旋转矩阵)
    - [4.16.6 get_r2tr - 旋转矩阵 转 位姿矩阵](#4166-get_r2tr---旋转矩阵-转-位姿矩阵)
    - [4.16.7 get_forward_kinematics - 正运动学解算](#4167-get_forward_kinematics---正运动学解算)
    - [4.16.8 get_inverse_kinematics - 逆运动学解算](#4168-get_inverse_kinematics---逆运动学解算)
    - [4.16.9 convert_cartesian_coord - 笛卡尔坐标系间转换](#4169-convert_cartesian_coord---笛卡尔坐标系间转换)
    - [4.16.10 本地坐标变换接口（无需连接控制器）](#41610-本地坐标变换接口无需连接控制器)
    - [4.16.11 quat2rpy - 四元数转欧拉角（本地实现）](#41611-quat2rpy---四元数转欧拉角本地实现)
    - [4.16.12 rpy2quat - 欧拉角转四元数（本地实现）](#41612-rpy2quat---欧拉角转四元数本地实现)
    - [4.16.13 rpy2r - 欧拉角转旋转矩阵（本地实现）](#41613-rpy2r---欧拉角转旋转矩阵本地实现)
    - [4.16.14 r2rpy - 旋转矩阵转欧拉角（本地实现）](#41614-r2rpy---旋转矩阵转欧拉角本地实现)
    - [4.16.15 r2tr - 旋转矩阵转位姿矩阵（本地实现）](#41615-r2tr---旋转矩阵转位姿矩阵本地实现)
    - [4.16.16 tr2r - 位姿矩阵转旋转矩阵（本地实现）](#41616-tr2r---位姿矩阵转旋转矩阵本地实现)
    - [4.16.17 pose2tr - 位姿转齐次变换矩阵（本地实现）](#41617-pose2tr---位姿转齐次变换矩阵本地实现)
    - [4.16.18 tr2pose - 齐次变换矩阵转位姿（本地实现）](#41618-tr2pose---齐次变换矩阵转位姿本地实现)
    - [4.16.19 deg2rad - 角度转弧度](#41619-deg2rad---角度转弧度)
    - [4.16.20 rad2deg - 弧度转角度](#41620-rad2deg---弧度转角度)
  - [4.17 modbus通信接口](#417-modbus通信接口)
    - [4.17.1 modbus_set_master_parameter - 设置 Modbus RTU 主站参数](#4171-modbus_set_master_parameter---设置-modbus-rtu-主站参数)
    - [4.17.2 modbus_open_master - 打开 Modbus 主站](#4172-modbus_open_master---打开-modbus-主站)
    - [4.17.3 modbus_write_multiple_holding_registers - 写多个保持寄存器](#4173-modbus_write_multiple_holding_registers---写多个保持寄存器)
    - [4.17.4 modbus_read_holding_registers - Modbus RTU 读取多个保持寄存器](#4174-modbus_read_holding_registers---modbus-rtu-读取多个保持寄存器)
    - [4.17.5 modbus_write_signal_coil_status - Modbus RTU协议写线圈](#4175-modbus_write_signal_coil_status---modbus-rtu协议写线圈)
    - [4.17.6 modbus_write_signal_holding_registers - Modbus RTU协议写保持寄存器](#4176-modbus_write_signal_holding_registers---modbus-rtu协议写保持寄存器)
    - [4.17.7 modbus_read_coil_status - Modbus读线圈状态](#4177-modbus_read_coil_status---modbus读线圈状态)
    - [4.17.8 modbus_read_input_status - Modbus读取输入状态](#4178-modbus_read_input_status---modbus读取输入状态)
    - [4.17.9 modbus_read_input_registers - Modbus 读输入寄存器](#4179-modbus_read_input_registers---modbus-读输入寄存器)
  - [4.18 队列运动接口](#418-队列运动接口)
    - [4.18.1 queue_motion_set_status - 打开/关闭队列运动模式](#4181-queue_motion_set_status---打开关闭队列运动模式)
    - [4.18.2 queue_motion_push_back_moveJ队列运动模式的本地队列最后插入一条moveJ运动](#4182-queue_motion_push_back_movej队列运动模式的本地队列最后插入一条movej运动)
    - [4.18.3 queue_motion_push_back_moveL队列运动模式的本地队列最后插入一条move L运动](#4183-queue_motion_push_back_movel队列运动模式的本地队列最后插入一条move-l运动)
    - [4.18.4 queue_motion_push_back_moveC - 队列运动本地队列末尾插入一条 MoveC 运动](#4184-queue_motion_push_back_movec---队列运动本地队列末尾插入一条-movec-运动)
    - [4.18.5 queue_motion_push_back_moveS - 队列运动本地队列末尾插入一条 MoveS 运动](#4185-queue_motion_push_back_moves---队列运动本地队列末尾插入一条-moves-运动)
    - [4.18.6 queue_motion_send_to_controller - 将本地队列的前size个数据发送到控制器](#4186-queue_motion_send_to_controller---将本地队列的前size个数据发送到控制器)
    - [4.18.7 queue_motion_get_status - 查询队列模式状态](#4187-queue_motion_get_status---查询队列模式状态)
    - [4.18.8 queue_motion_size - 查询当前运动队列的长度](#4188-queue_motion_size---查询当前运动队列的长度)
    - [4.18.9 queue_motion_get_queuelen - 查询当前运动队列剩余的指令数量](#4189-queue_motion_get_queuelen---查询当前运动队列剩余的指令数量)
    - [4.18.10 queue_motion_suspend - 暂停连续运动（轨迹暂停）](#41810-queue_motion_suspend---暂停连续运动轨迹暂停)
    - [4.18.11 queue_motion_restart - 暂停后再次运行运动队列（继续当前轨迹运动）](#41811-queue_motion_restart---暂停后再次运行运动队列继续当前轨迹运动)
    - [4.18.12 queue_motion_stop - 停止队列运动](#41812-queue_motion_stop---停止队列运动)
    - [4.18.13 queue_motion_stop_not_power_off - 停止连续运动保持上电状态（轨迹缓停）](#41813-queue_motion_stop_not_power_off---停止连续运动保持上电状态轨迹缓停)
    - [4.18.14 queue_motion_clear_Data - 清空本地队列数据](#41814-queue_motion_clear_data---清空本地队列数据)
  - [4.19 拖拽示教与轨迹记录回放](#419-拖拽示教与轨迹记录回放)
    - [4.19.1 set_darg_mode - 设置拖拽示教的拖拽方式](#4191-set_darg_mode---设置拖拽示教的拖拽方式)
    - [4.19.2 set_teach_type - 设置示教模式类型](#4192-set_teach_type---设置示教模式类型)
    - [4.19.3 get_teach_type - 查询示教模式类型](#4193-get_teach_type---查询示教模式类型)
    - [4.19.4 set_current_teach_sensitivity - 设置电流环拖动示教灵敏度](#4194-set_current_teach_sensitivity---设置电流环拖动示教灵敏度)
    - [4.19.5 get_current_teach_sensitivity - 获取电流环拖动示教灵敏度](#4195-get_current_teach_sensitivity---获取电流环拖动示教灵敏度)
    - [4.19.6 get_drag_info_robot - 获取拖拽信息](#4196-get_drag_info_robot---获取拖拽信息)
    - [4.19.7 get_drag_thread_is_end - 查询拖拽是否结束](#4197-get_drag_thread_is_end---查询拖拽是否结束)
    - [4.19.8 drag_trajectory_get_list - 查询拖动轨迹列表](#4198-drag_trajectory_get_list---查询拖动轨迹列表)
    - [4.19.9 drag_trajectory_export - 导出拖动轨迹](#4199-drag_trajectory_export---导出拖动轨迹)
    - [4.19.10 drag_trajectory_import - 导入拖动轨迹](#41910-drag_trajectory_import---导入拖动轨迹)
    - [4.19.11 drag_trajectory_playback - 回放拖动轨迹](#41911-drag_trajectory_playback---回放拖动轨迹)
    - [4.19.12 drag_trajectory_delete - 删除拖动轨迹](#41912-drag_trajectory_delete---删除拖动轨迹)
    - [4.19.13 track_record_start - 轨迹记录开始](#41913-track_record_start---轨迹记录开始)
    - [4.19.14 get_track_record_status - 轨迹记录开启状态查询](#41914-get_track_record_status---轨迹记录开启状态查询)
    - [4.19.15 track_record_stop - 轨迹记录关闭](#41915-track_record_stop---轨迹记录关闭)
    - [4.19.16 track_record_save - 保存拖动示教轨迹](#41916-track_record_save---保存拖动示教轨迹)
    - [4.19.17 track_record_playback - 轨迹回放](#41917-track_record_playback---轨迹回放)
    - [4.19.18 track_record_delete - 轨迹清除](#41918-track_record_delete---轨迹清除)
  - [4.20 本地运动学接口（无需连接控制器）](#420-本地运动学接口无需连接控制器)
    - [4.20.1 单位与约定](#4201-单位与约定)
    - [4.20.2 类型与常量](#4202-类型与常量)
    - [4.20.3 RobotModel6 与 RobotModel7 - 构造与基础查询](#4203-robotmodel6-与-robotmodel7---构造与基础查询)
    - [4.20.4 set_tool - 工具手变换（TCP 相对法兰）](#4204-set_tool---工具手变换tcp-相对法兰)
    - [4.20.5 fk - 正运动学解算](#4205-fk---正运动学解算)
    - [4.20.6 ik - 逆运动学解算](#4206-ik---逆运动学解算)
    - [4.20.7 选解与 form 分支](#4207-选解与-form-分支)
    - [4.20.8 arm_angle_of - 关节角转臂角 ψ（仅 RobotModel7）](#4208-arm_angle_of---关节角转臂角-ψ仅-robotmodel7)
    - [4.20.9 ik_all - 逆解全解枚举](#4209-ik_all---逆解全解枚举)
    - [4.20.10 arm_angle_ranges - 臂角可行区间（仅 RobotModel7）](#42010-arm_angle_ranges---臂角可行区间仅-robotmodel7)
    - [4.20.11 ik_arm_angle_samples - 臂角采样求解（仅 RobotModel7）](#42011-ik_arm_angle_samples---臂角采样求解仅-robotmodel7)
    - [4.20.12 make_model - 由控制器参数构造求解器](#42012-make_model---由控制器参数构造求解器)
    - [4.20.13 7 轴臂角与形态详述](#42013-7-轴臂角与形态详述)
    - [4.20.14 性能与适用性](#42014-性能与适用性)
    - [4.20.15 使用示例](#42015-使用示例)
- [五．7000端口与伺服扩展接口](#五7000端口与伺服扩展接口)
  - [5.1 以下功能在连接7000端口后使用](#51-以下功能在连接7000端口后使用)
    - [5.1.1 open_servoJ - 打开关节跟踪模式](#511-open_servoj---打开关节跟踪模式)
    - [5.1.2 close_servoJ - 关闭关节跟踪模式](#512-close_servoj---关闭关节跟踪模式)
    - [5.1.3 set_servoJ_pos - 设置实时跟踪关节位置](#513-set_servoj_pos---设置实时跟踪关节位置)
    - [5.1.4 open_servo_csv_mode - 打开周期同步速度模式](#514-open_servo_csv_mode---打开周期同步速度模式)
    - [5.1.5 close_servo_csv_mode - 关闭周期同步速度模式](#515-close_servo_csv_mode---关闭周期同步速度模式)
    - [5.1.6 set_servo_csv_velocity - 下发周期同步速度](#516-set_servo_csv_velocity---下发周期同步速度)
    - [5.1.7 open_servo_cst_mode - 打开周期同步扭矩模式](#517-open_servo_cst_mode---打开周期同步扭矩模式)
    - [5.1.8 close_servo_cst_mode - 关闭周期同步扭矩模式](#518-close_servo_cst_mode---关闭周期同步扭矩模式)
    - [5.1.9 set_servo_cst_torque - 下发周期同步扭矩](#519-set_servo_cst_torque---下发周期同步扭矩)
    - [5.1.10 set_servo_cst_gravity_compensation_enable - 设置周期同步扭矩重力补偿开关](#5110-set_servo_cst_gravity_compensation_enable---设置周期同步扭矩重力补偿开关)
  - [5.2 伺服插值运动（servo_movej / servo_movel）](#52-伺服插值运动servo_movej--servo_movel)
    - [5.2.1 open_servo_movej - 开启关节空间伺服跟踪模式](#521-open_servo_movej---开启关节空间伺服跟踪模式)
    - [5.2.2 close_servo_movej - 关闭关节空间伺服跟踪模式](#522-close_servo_movej---关闭关节空间伺服跟踪模式)
    - [5.2.3 open_servo_movel - 开启笛卡尔空间伺服跟踪模式](#523-open_servo_movel---开启笛卡尔空间伺服跟踪模式)
    - [5.2.4 close_servo_movel - 关闭笛卡尔空间伺服跟踪模式](#524-close_servo_movel---关闭笛卡尔空间伺服跟踪模式)
    - [5.2.5 servo_movej - 关节空间伺服运动](#525-servo_movej---关节空间伺服运动)
    - [5.2.6 servo_movel - 笛卡尔空间直线伺服运动](#526-servo_movel---笛卡尔空间直线伺服运动)
    - [5.2.7 wait_servo - 等待排队运动执行完毕](#527-wait_servo---等待排队运动执行完毕)
    - [5.2.8 cancel_servo - 取消当前运动并清空排队任务](#528-cancel_servo---取消当前运动并清空排队任务)
    - [5.2.9 servo_busy - 查询是否有任务执行或排队](#529-servo_busy---查询是否有任务执行或排队)
  - [5.3 恒力驻留控制](#53-恒力驻留控制)
    - [5.3.1 恒力相关结构体](#531-恒力相关结构体)
    - [5.3.2 open_constforce - 开启恒力驻留控制](#532-open_constforce---开启恒力驻留控制)
    - [5.3.3 set_constforce_target_pose - 更新恒力控制目标位姿](#533-set_constforce_target_pose---更新恒力控制目标位姿)
    - [5.3.4 set_constforce_desired_wrench - 更新恒力控制期望力](#534-set_constforce_desired_wrench---更新恒力控制期望力)
    - [5.3.5 get_constforce_status - 查询恒力控制状态](#535-get_constforce_status---查询恒力控制状态)
    - [5.3.6 close_constforce - 关闭恒力控制](#536-close_constforce---关闭恒力控制)
- [六． 示例索引](#六-示例索引)
- [附录（一）](#附录一)

# 一．概述

本说明文档为四川天链机器人股份有限公司研发生产的超轻量协作机器人TCB系列Python开发包SDK使用说明文档，通过该文档，用户能够更好使用SDK控制TCB机械臂执行相应任务，更加便捷地进行二次开发。

# 二．支持的操作系统、软件版本与运行依赖

1.  操作系统：目前支持 Linux（x86_64 / ARM64）、Windows（x64）。

2.  软件版本：Python 3.10，本 SDK 基于 Python 3.10 版本开发，使用前确保不同版本之间的兼容性。

3.  Linux 编译与运行库基线：发布产物在 Ubuntu 22.04 环境下构建，编译与运行依赖 glibc 2.35 及以上、libstdc++ 3.4.30 及以上（即 Ubuntu 22.04 自带的 GCC 11 运行库），可直接运行在 Ubuntu 22.04 及以上的 x86_64 / ARM64 发行版；程序另需链接 `libpthread`。

4.  Windows 运行库：Release 版动态链接 MSVC 运行库，目标机器需安装 Microsoft Visual C++ 2015–2022 可再发行组件包（`msvcp140.dll` / `vcruntime140.dll` / `vcruntime140_1.dll`）；Debug 版依赖 Visual Studio 的调试运行库，仅安装了 Visual Studio 的机器可用，不随分发包提供。

5.  运行时依赖：绑定以自包含单模块发布，无需额外的 `libtl_host.so` / `tl_host.dll`。

# 三．工程接入与编译

## 3.1 Python 项目接入

Python 绑定为自产单模块 `_tl_host`，统一入口 `tl_interface.py`（函数名与 C++ 一致，含伺服插值/恒力）。三平台 API 签名一致；把目标平台的 `02-库文件/<平台>/python` 目录加入 `sys.path` 后即可导入（install 分发包则为 `lib/<平台>/python`），示例程序已内置下述平台自动检测逻辑：

```python
import sys, os, time, platform

_script_dir = os.path.dirname(os.path.abspath(__file__))
# 自动检测平台，添加对应 SDK Python 绑定路径
if platform.system() == "Windows":
    sys.path.append(os.path.join(_script_dir, "02-库文件/windows/python"))
    # 绑定模块 _tl_host 已自包含（静态并入 SDK 实现），无需 tl_host.dll / add_dll_directory
elif platform.machine() in ("aarch64", "arm64"):
    sys.path.append(os.path.join(_script_dir, "02-库文件/linux-arm64/python"))
else:
    sys.path.append(os.path.join(_script_dir, "02-库文件/linux-x86/python"))

from tl_interface import *  # 全部 SDK API（含伺服插值/恒力）

# 连接控制器
sock_tcp = connect_robot("192.168.1.13", "6001")
sock_7000 = connect_robot("192.168.1.13", "7000")

# 伺服就绪 → 上电
set_servo_state(sock_tcp, 1)
time.sleep(0.5)
set_servo_poweron(sock_tcp)

# 扩展伺服运动：后台 250Hz 线程插值，非阻塞入队
open_servo_movej(sock_7000, vmax_pct=30)
servo_movej(sock_tcp, [0, 0, 90, 0, 90, 0])                        # 关节角目标，立即返回（7000 socket 已在 open 时登记）
wait_servo()                                                      # 阻塞等待完成
close_servo_movej(sock_7000)

# 下电 → 断开
set_servo_poweroff(sock_tcp)
disconnect_robot(sock_tcp)
disconnect_robot(sock_7000)
```

> **⚠️ 实验性接口**：`servo_movej` / `servo_movel` 系列与恒力控制（`open_constforce` / `close_constforce` / `set_constforce_target_pose` / `set_constforce_desired_wrench` / `get_constforce_status`）为实验性接口，接口与行为可能随版本调整，生产环境使用前请充分验证。

> **⚠️ Python 版本要求**
> `.pyd`/`.so` 扩展模块编译目标为 **Python 3.10**。
> - Linux: `python3.10 04-示例/py/ex_connect.py`
> - Windows: `py -3.10 04-示例\py\ex_connect.py`

# 四．SDK接口说明

Sdk接口说明提供python参考用法，具体参数类型可以在对应cpp中文件查看.sdk支持c++,python进行二次开发。

## 4.1 接口通用规则

1.  **导入方式**：本文档接口基于python通过import tl_interface as tl导入

2.  **句柄要求**：所有接口第一个参数必须是connect_robot返回的有效 socket 句柄

3.  **返回值约定**：

    -   0：执行成功

    -   非 0：执行失败

4.  **数据类型**：

    -   向量类型：使用tl.VectorDouble()或tl.VectorInt()创建

    -   结构体类型：使用tl.MoveCmd()、tl.RobotDHParam()等创建

5.  **坐标系约定**：

    -   0：关节坐标系

    -   1：直角坐标系

    -   2：工具坐标系

    -   3：用户坐标系

6.  **端口分工**：

    -   6001（指令端口）：常规接口通道 —— 运动指令、IO、作业、Modbus、坐标查询等。

    -   7000（实时端口）：伺服高频与实时状态通道 —— `open_servoJ` / `set_servoJ_pos` / `close_servoJ`（10ms 周期透传）、周期同步速度 / 周期同步扭矩（CSV / CST，见 5.1.4 ~ 5.1.10）、伺服插值（见 5.2 节）、恒力驻留（见 5.3 节）。

    -   仅做常规运动控制时只需连接 6001 端口；使用上述 7000 端口功能时才需额外连接 7000，两者分别返回独立句柄。

    -   7000 端口的 servoJ 会话由 servoJ 透传、周期同步速度（CSV）、周期同步扭矩（CST）、伺服插值、恒力驻留五组接口共用，**任意时刻只能开启其中一组**，切换前必须先关闭当前组（详见 5.1.4 / 5.1.7 节互斥说明、5.2 节使用限制与 5.3 节互斥说明）。

7.  **上电 / 下电**：上电必须分两步——`set_servo_state(sock, 1)`（伺服就绪）→ 延时 500ms → `set_servo_poweron(sock)`（上电使能）；下电调用 `set_servo_poweroff(sock)`。上电或切换运行模式后建议延时 2s 再下发运动指令。下电后网络会自动断开，此时 `disconnect_robot` 返回 -1 属正常现象，无需处理。

8.  **清错后恢复**：清除错误后不能直接上电，须按顺序操作：`clear_error` → `set_servo_poweroff` → `set_servo_state(sock, 1)` → `set_servo_poweron`。

9. **运动控制特点**：

    -   非阻塞：`robot_movej` / `robot_movel` 下发后立即返回，需自行等待到位（可轮询 `get_robot_running_state`，或延时足够时间）。

    -   队列运动：`queue_motion_set_status(sock, True)` 打开时会在控制器侧执行上电，成功后需延时 2s 等待状态就绪（否则运动时可能猛冲），再逐条 `queue_motion_push_back_moveJ/moveL` 添加轨迹点，最后由 `queue_motion_send_to_controller(sock, size)` 一次性下发。

    -   扩展伺服：`servo_movej` / `servo_movel` 由 SDK 后台线程按 250Hz 插值执行，可用 `wait_servo()` 阻塞等待完成。

10. **7 元素向量约定**：涉及伺服实时数据的接口统一使用 **7 元素**向量以兼容 6 轴与 7 轴机型（如 `open_servoJ` 的 `vmax` / `amax` / `jmax`、`set_servoJ_pos` 的 `q`）：6 轴机型在第 7 元素（索引 6）补 0（外部轴），7 轴机型第 7 元素为真实 J7 关节角；应按实际轴数动态填充，其余保持 0。

**典型调用流程（基础运动）**：

```text
连接控制器（6001 端口）
  ↓
清错
  ↓
伺服就绪 → 上电使能
  ↓
运动控制 / IO / 作业 / 查询 ...
  ↓
下电
  ↓
断开连接
```

## 4.2 连接管理接口

**头文件：include/tl_interface.h**

**相关示例代码：04-示例/py/ex_connect.py**

### 4.2.1 connect_robot - 创建机械臂连接控制句柄

**方法**：connect_robot(const std::string& ip, const std::string& port);

**功能描述**：建立与机械臂控制器的网络通信通道。需要分别连接指令端口（6001）和实时端口（7000）以获得两个独立的句柄。

**参数**：

-   ip：机械臂控制器 IP 地址，例如 \"192.168.1.13\"。

-   port：端口号字符串，指令通道 \"6001\"，实时跟踪通道 \"7000\"。

**返回值**：

-   int：已连接的句柄

    -   1：连接成功，返回有效的 socket 句柄

    -   ≤ 0：连接失败

**使用示例**：

```python
import tl_interface as tl

# 创建机械臂连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

if socket_fd > 0:

    print(f"机械臂连接成功！控制器句柄：{socket_fd}")

else:

    print(f"连接失败，控制器返回句柄：{socket_fd}")
```

### 4.2.2 disconnect_robot - 关闭所有机械臂连接

**方法**：disconnect_robot(socket_fd);

**功能描述**：断开控制器。

**参数**：

-   socket_fd：已连接的句柄，由connect_robot返回

**返回值**：

-   None

**使用示例**：

```python
import tl_interface as tl

# 先建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 断开连接

tl.disconnect_robot(socket_fd)

print("已成功断开与控制器的连接")
```

**最佳实践**：

-   建议使用try-finally结构确保断开连接

-   断开连接前建议先下使能

### 4.2.3 get_connection_status - 获取控制器连接状态

**方法**：get_connection_status(socketFd);

**功能描述**：获得控制器连接状态。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret = tl.get_connection_status(socket_fd)

if ret == 0:
    print("控制器已连接")
else:
    print(f"控制器连接状态查询失败，错误码：{ret}")
```

### 4.2.4 get_controller_network_config - 获取控制器网络配置

**方法**：get_controller_network_config(socketFd);

**功能描述**：获取控制器当前的网络配置信息。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   tuple：(ret, name, address, gateway, dns)，name 网络接口名称、address IP 地址、gateway 网关、dns DNS

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret, name, address, gateway, dns = tl.get_controller_network_config(socket_fd)

if ret == 0:
    print(f"IP：{address}，网关：{gateway}")
```

### 4.2.5 set_controller_network_config - 设置控制器网络配置

**方法**：set_controller_network_config(socketFd, name, ip, gateway, dns);

**功能描述**：设置控制器网络配置。

**参数**：

-   socketFd：已连接的句柄。

-   name：要修改的网络接口名称。

-   ip：新的 IP 地址。

-   gateway：网关地址，传空字符串表示不配置网关。

-   dns：DNS 服务器地址，传空字符串表示不配置 DNS。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret = tl.set_controller_network_config(socket_fd, "eth0", "192.168.1.14", "192.168.1.1", "")
```

## 4.3 日志管理接口

**头文件：include/tl_interface.h**

**相关示例代码：04-示例/py/ex_log_download.py**

### 4.3.1 log_download_by_quantity - 保存日志到文件

**方法**：log_download_by_quantity(SOCKETFD socketFd, int counts,const std::string& directoryPath);

**参数**：

-   socketFd：已连接的句柄。

-   counts：文件数量。

-   directoryPath：目录的完整路径，字符串格式。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print("[INFO] 开始下载日志...")

ret = log_download_by_quantity(socket_fd, count, log_path)

if ret != SUCCESS:

    print("[ERROR] 日志下载失败，程序退出!")

    return -1

print("[INFO] 日志下载完成")
```

### 4.3.2 set_log_level - 设置日志级别

**方法**：set_log_level(level);

**功能描述**：设置日志级别。

**参数**：

-   level：日志级别，0=DEBUG 1=INFO 2=WARNING 3=ERROR。

**返回值**：

-   无

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

tl.set_log_level(1)  # 设置为 INFO 级别
```

## 4.4 基础状态查询接口

**头文件：include/tl_interface.h**

### 4.4.1 get_current_position - 获取机械臂当前坐标信息

**方法**：get_current_position(socketFd, coord, pos);

**功能描述**：获取机器人当前位置。

**参数**：

-   socketFd：已连接的句柄。

-   coord：坐标系类型：0-关节坐标系 1-直角坐标系 2-工具坐标系 3-用户坐标系。

-   pos：输出参数，存储位置数据（长度自动适配）；直角/工具/用户坐标系返回 [X,Y,Z,RX,RY,RZ]（mm, rad），姿态角统一为弧度。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 获取关节坐标系下的当前位置

current_pos = tl.VectorDouble()

coord = 0 # 关节坐标系

ret = tl.get_current_position(socket_fd, coord, current_pos)

if ret == 0:

    pos_list = list(current_pos)

    print(f"获取位置成功：{pos_list}")

else:

    print(f"获取位置失败，错误码：{ret}")
```

### 4.4.2 get_robot_running_state - 获取作业文件运行状态

**方法**：get_robot_running_state(SOCKETFD socketFd, int& status);

**功能描述**：获取当前作业文件的运行状态，执行前需要延时0.1秒。

**参数**：

-   socketFd：已连接的句柄。

-   status：程序运行状态，0 停止 1 暂停 2 运行。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

time.sleep(0.1)

status = 0

ret, status = tl.get_robot_running_state(socket_fd, status)

if ret != SUCCESS:

    print("[ERROR] 获取机械臂运行状态失败，程序退出!")

else:

    if status == 0:

        print("[INFO] 机械臂处于停止状态 (status = " + str(status) + ")")

    elif status == 1:

        print("[INFO] 机械臂处于暂停状态 (status = " + str(status) + ")")

    elif status == 2:

        print("[INFO] 机械臂处于运行状态 (status = " + str(status) + ")")
```

### 4.4.3 get_servo_state - 获取伺服状态

**方法**：get_servo_state(SOCKETFD socketFd, int& status);

**功能描述**：获取机械臂当前伺服状态信息。

**参数**：

-   socketFd：已连接的句柄。

-   status 接收获取结果 0：停止状态 1：就绪状态 2：报警状态 3：运行状态。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
 # 2. 检查伺服状态

state = -1

ret, state = get_servo_state(socket_fd, state)

if ret != SUCCESS:

    print(f"[ERROR] 获取伺服状态失败: {ret}")

    return

print(f"  [信息] 当前伺服状态: {state} (0=停止 1=就绪 2=报警 3=运行)")

if state == 2:

    print("[ERROR] 伺服处于报警状态，无法上电，请排查报警原因后重试")

    return

if state == 3:

    print("[INFO] 机械臂已在使能上电状态")

    return
```

### 4.4.4 get_current_mode - 获取机器人当前模式

**方法**：get_current_mode(SOCKETFD socketFd, int& mode);

**功能描述**：获取机械臂当前模式。

**参数**：

-   socketFd：已连接的句柄

-   mode：当前模式 0：示教 1：远程 2：运行。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ---- 检查模式并确保伺服运行 ----

# 先获取当前模式

current_mode = -1

ret, current_mode = get_current_mode(sock, current_mode)

if ret != SUCCESS or current_mode < 0:

    print("[ERROR] 获取当前模式失败: " + str(ret))

    disconnect_robot(sock)

    return -1

print("  [信息] 当前模式: " + str(current_mode) + " (0=示教 1=远程 2=运行)")
```

### 4.4.5 get_robot_dh_param - 获取机械臂 DH 参数

**方法**：get_robot_dh_param(SOCKETFD socketFd, RobotDHParam& param);

**参数**：

-   socketFd：已连接的句柄。

-   param：输出参数，RobotDHParam 结构体，包含 alpha/a/theta/d（标准 DH 参数双精度数组）、eulerAngle（欧拉角）、mountingAngle（安装角）等成员。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

dh_params = tl.RobotDHParam()

ret = tl.get_robot_dh_param(socket_fd, dh_params)

if ret == 0:

    print("alpha=" + str(list(dh_params.alpha)))

    print("a=" + str(list(dh_params.a)))

    print("theta=" + str(list(dh_params.theta)))

    print("d=" + str(list(dh_params.d)))

    print("eulerAngle=" + str(dh_params.eulerAngle))

    print("mountingAngle=" + str(dh_params.mountingAngle))

else:

    print(f"获取机械臂DH参数失败，错误码：{ret}")
```

### 4.4.6 get_library_version - 读取机械臂软件信息

**方法**：get_library_version();

**功能描述**：获取 SDK 库版本信息。

**参数**：

-   None

**返回值**：

-   str：成功返回版本信息字符串，格式 "<sdk版本>(Base:<base版本>)"，如 "V3.0.1-alpha.1-...-20260827(Base:2.0.4-...)"。

**使用示例**：

```python
import tl_interface as tl

# 获取库版本

version = tl.get_library_version()

print(f"机器人库版本 = {version}")
```

### 4.4.7 get_robot_joint_param - 获取关节参数

**方法**：get_robot_joint_param(socketFd, id, param);

**功能描述**：获取指定关节参数。

**参数**：

-   socketFd：已连接的句柄。

-   id：关节轴号，1\~7 代表第 1\~7 轴。

-   param：输出参数，用于存储关节参数的结构体。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 创建关节参数对象

joint_param = tl.RobotJointParam()

# 获取第 1 轴参数

ret = tl.get_robot_joint_param(socket_fd, 1, joint_param)

if ret == 0:

    print(f"返回值(ret) = {ret}")

    print(f"减速比 = {joint_param.reduceRatio}")

    print(f"额定转速 = {joint_param.ratedRotSpeed}")

    print(f"最大加速度 = {joint_param.maxAcc}")

    print(f"电机方向 = {joint_param.motorDirection}")

    print(f"正向软限位 = {joint_param.maxPos}")

    print(f"负向软限位 = {joint_param.minPos}")

else:

    print(f"获取关节参数失败，错误码：{ret}")
```

### 4.4.8 query_joint_software_version - 查询指定关节（轴）的软件版本号

**方法**：query_joint_software_version(socketFd, axisNum);

**功能描述**：查询指定关节（轴）的软件版本号。

**参数**：

-   socketFd：已连接的句柄。

-   axisNum：轴编号

**返回值**：

-   tuple：(ret, version)，ret 为执行结果，version 为查询到的软件版本号字符串。

-   0：成功。

-   非 0：失败。

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 查询 J1~J7 关节软件版本号

for i in range(1, 8):

    ret, version = tl.query_joint_software_version(socket_fd, i)

    if ret == 0:

        print(f"关节{i} 软件版本: {version}")

    else:

        print(f"查询关节{i}软件版本失败，错误码: {ret}")
```

### 4.4.9 get_robot_state - 获取机器人整体状态

**方法**：get_robot_state(socketFd, param);

**功能描述**：7000 端口查询状态。

**参数**：

-   socketFd：已连接的句柄（7000 端口）。

-   param：RobotState 结构体，查询参数（channel 查询通道，最多 9 个通道；ioState 查询 IO；position 0-关节坐标 1-基坐标；dataildmotionpos 机械臂运动点位；programRunStatus 运行状态；servoStatus 伺服状态；operationMode 操作模式；globalSpeed 全局速度；syncPosition 外部轴坐标；jointSpeed 关节速度；jointTorque 关节力矩等）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 7000 端口建立连接（机器人状态查询走 7000）

socket_fd_7000 = tl.connect_robot("192.168.1.13", "7000")

# 构造查询参数（单次回复）

param = tl.RobotState()

param.channel = 1

param.stop = False

param.mode = 0                # 0-查询只回复一次 1-持续回复

param.interval = 1000

param.position = 0            # 0-关节坐标 1-直角坐标

param.servoStatus = True

param.programRunStatus = True

ret = tl.get_robot_state(socket_fd_7000, param)

if ret == 0:

    print("机器人状态查询请求已发送，等待回调")

# 停止持续推送并断开

stop_param = tl.RobotState()

stop_param.channel = 1

stop_param.stop = True

tl.get_robot_state(socket_fd_7000, stop_param)

tl.disconnect_robot(socket_fd_7000)
```

### 4.4.10 get_robot_type - 获取机器人类型

**方法**：get_robot_type(socketFd, type);

**功能描述**：获取机器人类型（返回机器人类型编号）。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   tuple：(ret, type)，ret 为执行结果，type 为机器人类型编号

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 传 RobotType 枚举（此处用 NONE 占位，实际按需选择）

ret, robot_type = tl.get_robot_type(socket_fd, tl.RobotType.NONE)

if ret == 0:

    print(f"机器人类型编号：{int(robot_type)}")
```

### 4.4.11 get_current_line_speed_and_joint_speed - 获取当前线速度与关节速度

**方法**：get_current_line_speed_and_joint_speed(socketFd, joint_speed, joint_speed_sync);

**功能描述**：获取当前末端线速度和关节速度。

**参数**：

-   socketFd：已连接的句柄。

-   joint_speed：输出参数，关节速度，长度 7，单位 度/s（需传入 VectorDouble 实例）。

-   joint_speed_sync：输出参数，外部轴关节速度，长度 5，单位 度/s（需传入 VectorDouble 实例）。

**返回值**：

-   tuple：(ret, line_speed)，ret 为执行结果、line_speed 为末端线速度 mm/s

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 出参必须传 VectorDouble 实例

joint_speed = tl.VectorDouble()        # 关节速度，长度 7

joint_speed_sync = tl.VectorDouble()   # 外部轴关节速度，长度 5

ret, line_speed = tl.get_current_line_speed_and_joint_speed(socket_fd, joint_speed, joint_speed_sync)

if ret == 0:

    print(f"末端线速度: {line_speed} mm/s")

    print(f"关节速度: {list(joint_speed)}")

    print(f"外部轴关节速度: {list(joint_speed_sync)}")
```

### 4.4.12 get_pos_reachable - 查询点位可达性

**方法**：get_pos_reachable(socketFd, pos, movetype, result);

**功能描述**：检测目标点位是否可达。

**参数**：

-   socketFd：已连接的句柄。

-   pos：目标点位坐标数据，vector 长度 14（[0]坐标系 0:关节 1:直角 2:工具 3:用户；[1]单位 0:角度 1:弧度；[2]形态；[3]工具手坐标序号；[4]用户坐标序号；[5][6]备用；[7-13]点位信息）。

-   movetype：移动方式，"MOVJ" 或 "MOVL"。

-   result：输出参数，点位是否可达（true=可达）。

**返回值**：

-   tuple：(ret, result)，ret 为执行结果、result 为点位是否可达

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 目标点位 14 位: [7-13] 为点位值

pos = tl.VectorDouble([0, 0, 0, 0, 0, 0, 0, 20.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0])

ret, reachable = tl.get_pos_reachable(socket_fd, pos, "MOVJ", False)

if ret == 0:

    print(f"点位可达：{reachable}")
```

### 4.4.13 robot_state_callback - 注册机器人状态回调

**方法**：robot_state_callback(socketFd, function);

**功能描述**：7000 端口状态返回的回调函数，状态变化时自动调用 function。

**参数**：

-   socketFd：已连接的句柄（7000 端口）。

-   function：回调函数，接收状态字符串参数。

**返回值**：

-   0：成功

-   -4：操作不允许（OPERATION_NOT_ALLOWED）。

-   非 0：失败

**注意事项**：

-   socketFd 必须是已连接 7000 端口的句柄，在 6001 连接上调用会失败。

-   回调收到的字符串为控制器原始状态帧（JSON），SDK 不解析（空帧以空字符串传入）；帧内字段由 `get_robot_state` 的查询开关决定。

-   回调在控制器接收线程中触发，函数内只做轻量处理，禁止耗时操作与抛异常。

-   Python 绑定为进程级单回调：所有 7000 连接共享最近一次注册的回调，后注册会覆盖先注册；回调对象保留到下次注册或进程退出。

**使用示例**：

```python
import tl_interface as tl

# 7000 端口建立连接（状态回调走 7000）

socket_fd_7000 = tl.connect_robot("192.168.1.13", "7000")

# 定义状态回调（回调在独立线程触发，不能做耗时操作）

def on_robot_state(state):

    print(f"[回调] 收到状态：{state}")

# 注册回调

ret = tl.robot_state_callback(socket_fd_7000, on_robot_state)

if ret == 0:

    print("状态回调注册成功")
```

### 4.4.14 get_speed - 获取速度

**方法**：get_speed(socketFd, speed);

**功能描述**：获得当前模式的速度。

**参数**：

-   socketFd：已连接的句柄。

-   speed：速度大小，0~100。

**返回值**：

-   tuple：(ret, speed)，ret 为执行结果、speed 为当前速度 0~100

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

speed = 0

ret, speed = tl.get_speed(socket_fd, speed)

if ret == 0:

    print(f"当前速度: {speed} (0<speed≤100 百分比)")

else:

    print(f"获取速度失败，错误码：{ret}")
```

### 4.4.15 get_cartesian_params - 获取笛卡尔参数

**方法**：get_cartesian_params(socketFd, param);

**功能描述**：获取笛卡尔空间参数。

**参数**：

-   socketFd：已连接的句柄。

-   param：CartesianParam 输出参数（maxSpeed 最大线速度 mm/s；maxAcc 最大线加速度 mm/s^2；maxDec 最大线减速度 mm/s^2；maxAttitudeVel 最大姿态角速度 deg/s；speedLimitMode 速度限制方式；posResolution 绝对位置分辨率；maxJerk 最大线加加速度 mm/s^3 等）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

param = tl.CartesianParam()

ret = tl.get_cartesian_params(socket_fd, param)

if ret == 0:

    print(f"最大线速度：{param.maxSpeed} mm/s")
```

### 4.4.16 get_joint_position - 查询指定关节位置

**方法**：get_joint_position(socketFd, axisNum, pos);

**功能描述**：查询指定关节在基坐标系中的位置。

**参数**：

-   socketFd：已连接的句柄。

-   axisNum：关节轴号（如 1 表示 J1 轴）。

-   pos：输出参数，关节位置坐标（需传入 VectorDouble 实例）。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

pos = tl.VectorDouble()        # 输出参数，需传入 VectorDouble 实例

# 查询 J1 轴位置

ret = tl.get_joint_position(socket_fd, 1, pos)

if ret == 0:

    print(f"J1 位置: {list(pos)}")

else:

    print(f"查询失败，错误码：{ret}")
```

## 4.5 伺服状态与系统参数设置接口

**头文件：include/tl_interface.h**

### 4.5.1 clear_error - 清除系统错误/清除关节错误代码

**方法**：clear_error(SOCKETFD socketFd);

**功能描述**：复位控制器的当前报警状态（清除红色错误）。在机械臂发生碰撞、超限位等错误后，排除物理故障后调用此接口清除报警。清错后需要手动进行下电操作，释放控制器的占用状态才可以继续上电（清错后不能直接上电，先下电再上电）。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 1. 先清除控制器错误和报警，再下电复位确保状态同步

clear_error(socket_fd)

time.sleep(0.3)

set_servo_poweroff(socket_fd)

time.sleep(0.3)
```

### 4.5.2 set_servo_state - 设置伺服就绪状态(使能)

**方法**：set_servo_state(SOCKETFD socketFd, int state);

**功能描述**：控制电机抱闸与使能。state=1=使能（解锁抱闸），state=0=去使能（抱闸锁死）。

**参数**：

-   socketFd：已连接的句柄。

-   state：1使能，0去使能。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 设置伺服就绪（READY=使能抱闸）

ret = tl.set_servo_state(socket_fd, tl.ServoState.READY)

if ret == 0:

    print("  [信息] 伺服就绪设置成功")

else:

    print(f"[ERROR] 设置伺服就绪失败: {ret}")
```

### 4.5.3 set_servo_poweron - 设置伺服上电状态(先使能)

**方法**：set_servo_poweron(SOCKETFD socketFd);

**功能描述**：机器人上电。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
def enable_servo(socket_fd):

    """使能上电 ------
先清错，再检查伺服状态，报警则报错退出，最后上电"""

    print("--- 检查伺服状态 ---")

    # 1. 先清除控制器错误和报警，再下电复位确保状态同步

    ret = clear_error(socket_fd)

    time.sleep(0.3)

    set_servo_poweroff(socket_fd)

    time.sleep(0.3)

    # 2. 检查伺服状态

    state = -1

    ret, state = get_servo_state(socket_fd, state)

    if ret != SUCCESS:

        print(f"[ERROR] 获取伺服状态失败: {ret}")

        return

    print(f"  [信息] 当前伺服状态: {state} (0=停止 1=就绪 2=报警 3=运行)")

    if state == 2:

        print("[ERROR]伺服处于报警状态，无法上电，请排查报警原因后重试")

        return

    if state == 3:

        print("[INFO] 机械臂已在使能上电状态")

        return

    # 3. 上电流程

    if state == 0:

        print("  [信息] 伺服处于停止状态，设置就绪...")

        ret = set_servo_state(socket_fd, 1)

        if ret != SUCCESS and ret != OPERATION_NOT_ALLOWED:

            print(f"[ERROR] 设置伺服就绪失败: {ret}")

            return

        time.sleep(0.5)

    print("  [信息] 上电使能...")

    ret = set_servo_poweron(socket_fd)

    if ret != SUCCESS:

        print(f"[ERROR] 上电失败: {ret}")

        return

    time.sleep(2)

    # 4. 确认结果

    _, state = get_servo_state(socket_fd, state)

    if state == 3:

        print("[INFO] 机械臂使能上电成功（servo_state = " + str(state) + "）")

    else:

        print("[ERROR] 机械臂使能上电失败（servo_state = " + str(state) + "）")
```

### 4.5.4 set_servo_poweroff - 设置伺服下电状态

**方法**：set_servo_poweroff(SOCKETFD socketFd);

**功能描述**：机器人下电。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
def disable_servo(socket_fd):

    """使能伺服下电"""

    state = -1

    _, state = get_servo_state(socket_fd, state)

    if state == 1:

        print("[INFO] 机械臂已使能下电")

    elif state == 3:

        set_servo_poweroff(socket_fd)

        _, state = get_servo_state(socket_fd, state)

        print("[INFO] 机械臂使能下电成功（servo_state = " + str(state) + "）")

        return

    print("[INFO] 机械臂使能下电失败（servo_state = " + str(state) + "）")
```

### 4.5.5 set_speed - 设置速度

**方法**：set_speed(SOCKETFD socketFd, int speed);

**功能描述**：设置当前模式的速度。

**参数**：

-   socketFd：已连接的句柄。

-   speed :速度大小0-100。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
test_speeds = [50, 80, 30]

for spd in test_speeds:

    print("\\n[步骤 5] 设置全局速度: " + str(spd) + "%")

    ret = set_speed(sock, spd)

    print("set_speed", ret)

    time.sleep(0.2)

    current_speed = -1

    ret, current_speed = get_speed(sock, current_speed)

    if ret == SUCCESS:

        print("  [信息] 读取确认: 当前速度 = " + str(current_speed) + "%")
```

### 4.5.6 restore_default_param_DH - 恢复机械臂默认DH参数

**方法**：restore_default_param_DH(SOCKETFD socketFd, int robotNum);

**功能描述**：恢复机械臂默认DH参数。

**参数**：

-   socketFd：已连接的句柄。

-   robotNum：机器人编号(1-4)。

**返回值**：

-   0：成功

-   非 0：失败

-   DHparam DH：参数

**使用示例**：

```python
# 该功能不建议测试，请在专业人员指导下使用

def demo_restore_default_param_DH(sock):

    """恢复机械臂默认DH参数"""

    print("恢复默认DH参数")

    robot_num = 1  # TODO: 根据实际机器人编号调整（1-4）

    ret = restore_default_param_DH(sock, robot_num)

    print("restore_default_param_DH", ret)

    print()
```

### 4.5.7 set_cartesian_params - 设置机器人笛卡尔参数

**方法**：set_cartesian_params(SOCKETFD socketFd, const CartesianParam& param);

**功能描述**：配置笛卡尔空间运动动力学约束参数，限定末端执行器最大直线速度、直线加速度、旋转角速度与角加速度，实现轨迹平滑度与运行安全管控。

**参数**：

-   socketFd：已连接的句柄。

-   param 包含笛卡尔空间运动参数的结构体。

**返回值**：

-   0：成功。

-   非 0：失败

**使用示例**：

```python
 # 以下功能不建议测试，请在专业人员指导下使用

def demo_set_cartesian_params(sock):

    """设置笛卡尔参数（最大线速度/线加速度/角速度）"""

    print("设置笛卡尔参数")

    print("  [信息] 以下数值需根据真实机械臂手册调整")

    param = CartesianParam()

    param.maxSpeed = 500.0                # TODO: 最大线速度(mm/s)

    param.maxAcc = 1000.0                 # TODO: 最大线加速度(mm/s²)

    param.maxDec = 1000.0                 # TODO: 最大线减速度(mm/s²)

    param.maxAttitudeVel = 100.0          # TODO: 最大姿态角速度(°/s)

    param.speedLimitMode = 0              # TODO: 速度限制方式（0=位姿，1=位置）

    ret = set_cartesian_params(sock, param)

    print("set_cartesian_params", ret)

    print()
```

### 4.5.8 restore_network_factory_settings - 恢复网络出厂设置

**方法**：restore_network_factory_settings(SOCKETFD socketFd);

**功能描述**：执行控制器网络参数恢复出厂操作，重置通讯 IP 地址为默认固定地址，属于高危配置操作。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非 0：失败

**使用示例**：

```python
def demo_restore_network_factory_settings(sock):

    """恢复网络出厂设置（危险操作，会重置所有网络参数并可能断连）"""

    print("恢复网络出厂设置")

    print("  [警告] 恢复网络出厂设置会重置控制器所有网络参数！")

    print("  [警告] 执行后需要重新配置网络才能连接！")

    ret = restore_network_factory_settings(sock)

    print("restore_network_factory_settings", ret)

    print()
```

### 4.5.9 set_robot_joint_param - 设置当前机器人关节参数

**方法**：set_robot_joint_param(SOCKETFD socketFd, int id, RobotJointParam& param);

**功能描述**：对指定单关节进行运动与硬限位参数配置，设定各关节最大运行速度、加速度及正负向机械位置软限位，约束关节运动边界保障本体运行安全。

**参数**：

-   socketFd：已连接的句柄。

-   id：关节参数\[1,6\]。

-   param：结构体参数。

**返回值**：

-   0：成功。

-   非 0：失败

**使用示例**：

```python
 # 以下功能不建议测试，请在专业人员指导下使用

def demo_set_robot_joint_param(sock):

    """设置关节参数（最大速度/加速度/位置限位）"""

    print("设置关节参数")

    print("  [信息] 遍历设置关节1~6的参数，以下数值需根据真实机械臂手册调整")

    for axis_id in range(1, 7):

        param = RobotJointParam()

        # --- 运动学参数（不可随意修改，需按实际减速比/编码器设置）---

        param.reduceRatio = 100.0          # TODO: 减速比

        param.encoderResolution = 17       # TODO: 编码器分辨率

        param.motorDirection = 1           # TODO: 电机方向（1=正向，-1=反向）

        # --- 位置限位（单位：度）---

        param.maxPos = 180.0               # TODO: 轴正限位(°)

        param.minPos = -180.0              # TODO: 轴反限位(°)

        # --- 速度参数（单位：度/秒）---

        param.ratedRotSpeed = 100.0        # TODO: 电机额定转速

        param.maxRotSpeed = 150.0          # TODO: 电机最大转速

        # --- 加减速度 ---

        param.maxAcc = 100.0               # TODO: 最大加速度

        param.maxDec = 100.0               # TODO: 最大减速度

        ret = set_robot_joint_param(sock, axis_id, param)

        print("set_robot_joint_param (关节%d)" % axis_id, ret)

    print()
```

### 4.5.10 set_controller_ip - 配置控制器有线网口IP

**方法**：set_controller_ip(SOCKETFD socketFd, std::string name, std::string address, std::string gateway, std::string dns);

**功能描述**：配置控制器有线网口 IP。

**参数**：

-   socketFd：已连接的句柄。

-   name：网卡设备名称。

-   address：ip地址。

-   gateway：网关地址。

-   dns：DNS服务器地址。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 危险操作：修改控制器 IP 会立即生效并导致 TCP 断连，请确认新 IP 与电脑在同一网段

# TODO: 根据实际网络环境修改以下参数

name = "eth0"            # 网口名称

address = "192.168.1.14"  # 目标 IP 地址

gateway = "192.168.1.1"   # 网关地址

dns = "8.8.8.8"           # DNS 服务器

ret = tl.set_controller_ip(socket_fd, name, address, gateway, dns)

if ret == 0:

    print("set_controller_ip 成功")

else:

    print(f"set_controller_ip 失败，错误码：{ret}")   
```

### 4.5.11 set_robot_dh_param - 设置机器人 DH 参数

**方法**：set_robot_dh_param(socketFd, param);

**功能描述**：设置当前机器人 DH 参数。

**参数**：

-   socketFd：已连接的句柄。

-   param：RobotDHParam 结构体（alpha[7] 1-7轴DH参数alpha 单位 deg；a[7] 1-7轴DH参数a 单位 mm；theta[7] 1-7轴DH参数theta 单位 deg；d[7] 1-7轴DH参数d 单位 mm；eulerAngle 欧拉角模式；mountingAngle 安装角度 单位 deg）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

param = RobotDHParam()

param.alpha = [0, 0, 0, 0, 0, 0, 0]

ret = tl.set_robot_dh_param(socket_fd, param)
```

### 4.5.12 set_zero_pos_deviation - 设置零位偏差

**方法**：set_zero_pos_deviation(socketFd, axis, shift);

**功能描述**：设置零点偏移。

**参数**：

-   socketFd：已连接的句柄。

-   axis：轴号（1-7）。

-   shift：偏移量（-360 < shift < 360）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret = tl.set_zero_pos_deviation(socket_fd, 1, 0.5)
```

### 4.5.13 set_axis_zero_position - 标定当前状态下的零位/指定关节当前位置为零位

**方法**：set_axis_zero_position(SOCKETFD socketFd, int axis);

**功能描述**：将当前关节位置记录为零位。axis=0 表示所有轴，axis=1\~6 表示单轴。

**警告：**仅在机械臂物理对齐零刻度线后调用，否则将导致坐标系错乱，引发撞机风险！

**参数**：

-   socketFd：已连接的句柄。

-   axis：轴号，1\~7 代表第 1\~7 轴，0 表示全部轴。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

import time

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 设置所有轴原点

axis = 0 # 0表示全部关节

ret = tl.set_axis_zero_position(socket_fd, axis)

print(f"设置轴原点返回值(ret) = {ret}")

time.sleep(1)
```

### 4.5.14 set_receive_error_or_warnning_message_callback - 设置错误警告回调

**方法**：set_receive_error_or_warnning_message_callback(SOCKETFD socketFd,void(\*function) (int messageType, const char\* message, int messageCode));

**功能描述**：注册异步错误/警告回调函数。当控制器产生错误或警告时，会异步调用该回调。

**参数**：

-   socketFd：已连接的句柄。

-   function：指向回调函数的指针。该回调函数在接收到错误或警告信息时被调用。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 定义错误/警告回调（在独立线程触发，不能做耗时操作）

def error_warning_callback(message_type, message, code):

    print(f"[回调] type={message_type} message={message} code={code}")

# 注册回调

ret = tl.set_receive_error_or_warnning_message_callback(socket_fd, error_warning_callback)

if ret == 0:

    print(" [成功] 回调注册成功，后续收到错误/警告会自动触发")

else:

    print(f" [失败] 回调注册失败，错误码：{ret}")
```

## 4.6 六维力传感器查询接口

**头文件：include/tl_force.h**

### 4.6.1 set_six_dimensional_force_communication_params - 配置六维力传感器数据

**方法**：set_six_dimensional_force_communication_params(SOCKETFD socketFd, SixDimensionalForceCommunicationParams& param);

**功能描述**：配置机械臂末端六维力传感器。

**参数**：

-   socketFd：已连接的句柄。

-   commParams：输入参数，用于存储六维力传感器通讯参数。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 1. 设置六维力传感器通讯参数

commParams = SixDimensionalForceCommunicationParams()

commParams.sensorCommunicationType = 0 # 0: EtherCAT

commParams.startupAutoConnectSensor = True # 启动自动连接传感器

commParams.sensorDragEnable = True # 传感器拖拽使能

commParams.etherCat_mapNum = 1 # EtherCAT 参数

commParams.YDirection = -1 # y反方向

commParams.ZDirection = -1 # z反方向

ret = set_six_dimensional_force_communication_params(socketFd, commParams)

if ret == SUCCESS:

    print("设置六维力传感器通讯参数成功!")

else:

    print(f"设置六维力传感器通讯参数失败! ret = {ret}")
```

### 4.6.2 get_six_dimensional_force_communication_params - 获取六维力传感器通讯参数

**方法**：get_six_dimensional_force_communication_params(socketFd, params);

**功能描述**：获取六维力传感器通讯参数。

**参数**：

-   socketFd：已连接的句柄。

-   params：SixDimensionalForceCommunicationParams 输出参数（sensorCommunicationType 通讯类型；sensorDragEnable 传感器拖拽使能；originDataInitialPara 原始数据初始参数；startupAutoConnectSensor 启动自动连接传感器；YDirection Y 方向；ZDirection Z 方向；etherCat_mapNum EtherCAT 等）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

params = SixDimensionalForceCommunicationParams()

ret = tl.get_six_dimensional_force_communication_params(socket_fd, params)
```

### 4.6.3 get_sensor_base_param - 获取六维力传感器的基础参数

**方法**：get_sensor_base_param(SOCKETFD socketFd, SensorBaseParam& baseParam);

**功能说明**：获取六维力传感器的基础参数（质量、质心、标零状态）。

**参数**：

-   socketFd：已连接的句柄。

-   baseParam 用于接收传感器基础参数的结构体。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 查询标定后的基础参数

base_param = SensorBaseParam()

ret = get_sensor_base_param(socket_fd, base_param)

if ret == SUCCESS:

    print("  传感器质量: " + str(base_param.sensorMass))

    print("  质心 - X: " + str(base_param.sensorMassCenterX)

          + ", Y: " + str(base_param.sensorMassCenterY)

          + ", Z: " + str(base_param.sensorMassCenterZ))
```

### 4.6.4 mark_base_sensor - 执行六维力传感器标定

**方法**：mark_base_sensor(SOCKETFD socketFd, bool& success);

**功能描述**：完成六维力传感器零点偏移与正交耦合误差校准，消除自重及安装偏差带来的力信号零漂，保证后续力控采集数据精度。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ----标定六维力传感器零位/重心----

# 操作前请确保:

#   1. 机械臂末端无负载或已安装标准负载

#   2. 机械臂处于竖直姿态（关节各轴在合理位置）

#   3. 周围安全，标定过程中机械臂会缓慢运动

print("[INFO]**********标定六维力传感器零位/重心**********")

print("[INFO] 即将执行六维力传感器标定，请确认:")

print("  1. 机械臂末端无负载（或已安装标准负载）")

print("  2. 机械臂周围安全无人")

confirm = input("  是否继续? (y/n): ")

if confirm.lower() == 'y':

    success = False

    ret, success = mark_base_sensor(socket_fd, success)

    if ret != SUCCESS:

        print("[ERROR] 标定六维力传感器失败，错误码: " + str(ret))

    elif success:

        print("[INFO] 标定六维力传感器成功")

        # 查询标定后的基础参数

        base_param = SensorBaseParam()

        ret = get_sensor_base_param(socket_fd, base_param)

        if ret == SUCCESS:

            print("  传感器质量: " + str(base_param.sensorMass))

            print("  质心 - X: " + str(base_param.sensorMassCenterX)

                  + ", Y: " + str(base_param.sensorMassCenterY)

                  + ", Z: " + str(base_param.sensorMassCenterZ))

            print("  标零状态: " + ("已标零" if base_param.saveZero else "未标零"))

    else:

        print("[ERROR] 标定六维力传感器失败，标定结果为 false")

else:

    print("  [信息] 用户取消标定")

print("")
```

### 4.6.5 get_sensor_6d_data - 获取六维力传感器数据

**方法**：get_sensor_6d_data(socketFd, sensorData);

**功能描述**：获取六维力传感器数据。

**参数**：

-   socketFd：已连接的句柄。

-   sensorData：输出参数，用于存储力和力矩的结构体。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 2. 获取六维力传感器数据

sensorData = Sensor6DData()

ret = get_sensor_6d_data(socketFd, sensorData)

if ret == SUCCESS:

    print("获取六维力传感器数据成功!")

    print(f"传感器连接状态: {'已连接' if sensorData.sensorConnected else '未连接'}")

    print("--- 传感器原始数据 ---")

    print(f"Fx = {sensorData.fxData:.3f} N")

    print(f"Fy = {sensorData.fyData:.3f} N")

    print(f"Fz = {sensorData.fzData:.3f} N")

    print(f"Mx = {sensorData.mxData:.3f} N·m")

    print(f"My = {sensorData.myData:.3f} N·m")

    print(f"Mz = {sensorData.mzData:.3f} N·m")

    print("--- 去皮后数据 ---")

    print(f"Fx = {sensorData.fxDataSubBase:.3f} N")

    print(f"Fy = {sensorData.fyDataSubBase:.3f} N")

    print(f"Fz = {sensorData.fzDataSubBase:.3f} N")

    print(f"Mx = {sensorData.mxDataSubBase:.3f} N·m")

    print(f"My = {sensorData.myDataSubBase:.3f} N·m")

    print(f"Mz = {sensorData.mzDataSubBase:.3f} N·m")

else:

    print(f"获取六维力传感器数据失败! ret = {ret}")
```

### 4.6.6 get_payload_param_by_sensor - 获取六维力传感器负载参数

**方法**：get_payload_param_by_sensor(socketFd, param);

**功能描述**：获取传感器负载参数。

**参数**：

-   socketFd：已连接的句柄。

-   param：PayloadParamBySensor 输出参数（payloadMass 负载质量 kg；payloadMassCenterX/Y/Z 负载质心 mm）。

**返回值**：

-   tuple：(ret, param)

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

param = PayloadParamBySensor()

ret, param = tl.get_payload_param_by_sensor(socket_fd, param)
```

## 4.7 碰撞检测接口

**头文件：include/tl_interface.h**

### 4.7.1 get_collision_detection_param - 查询碰撞防护等级

**方法**：get_collision_detection_param(SOCKETFD socketFd, CollisionPara& param);

**功能描述**：查询碰撞防护等级（旧版阈值接口）：读取各轴碰撞检测阈值、指令位置响应时间、误差允许时间与机器人轴数。24.03+ 固件推荐改用 get_collision（CollisionSafeParam）。

**参数**：

-   socketFd：已连接的句柄。

-   param：输出参数，CollisionPara 结构体（collisionDetection_run 碰撞检测阈值-指令；collisionDetection_teach 碰撞检测阈值-点动；position_delay_time_ms_value 指令位置响应时间；error_enable_time_ms_value 误差允许时间；axisum 机器人轴数，默认 6）。

**返回值**：

-   0：成功

-   非 0：失败

-   param：结构体内部参数填充

**使用示例**：

```python
"""查询碰撞防护等级"""

print("[INFO]**********查询碰撞防护等级**********")

param = tl.CollisionPara()

ret = tl.get_collision_detection_param(socket_fd, param)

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
```

### 4.7.2 set_collision - 设置碰撞防护参数

**方法**：set_collision(socketFd, param);

**功能描述**：设置碰撞防护参数（24.03+ 固件）。将各轴碰撞检测系数与伺服执行响应时间写入控制器；伺服执行响应时间影响碰撞保护实时性，不建议手动修改，建议沿用查询到的原值。

**参数**：

-   socketFd：已连接的句柄。

-   param：CollisionSafeParam 结构体（safe_coeff 碰撞检测系数，逐轴无量纲；servo_execution_delay 伺服执行响应时间，逐轴，单位 ms）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 基于查询结果修改，避免覆盖无关配置
param = tl.CollisionSafeParam()

ret = tl.get_collision(socket_fd, param)

if ret == 0:

    # 演示：所有轴碰撞检测系数统一设为 98（无量纲）
    param.safe_coeff = tl.VectorDouble([98.0] * len(param.safe_coeff))

    ret = tl.set_collision(socket_fd, param)

    if ret == 0:
        print("[信息] 设置碰撞参数成功（系数=98）")
    else:
        print(f"[ERROR] 设置碰撞参数失败，错误码：{ret}")
else:
    print(f"[ERROR] 查询碰撞参数失败，错误码：{ret}")
```

### 4.7.3 get_collision - 获取碰撞防护参数

**方法**：get_collision(socketFd, param);

**功能描述**：获取碰撞防护参数（24.03+ 固件）。

**参数**：

-   socketFd：已连接的句柄。

-   param：CollisionSafeParam 输出参数（safe_coeff 碰撞检测系数，逐轴无量纲；servo_execution_delay 伺服执行响应时间，逐轴，单位 ms）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

param = tl.CollisionSafeParam()

ret = tl.get_collision(socket_fd, param)

if ret == 0:
    print(f"碰撞检测系数(每轴): {list(param.safe_coeff)}")
    print(f"伺服执行响应时间 [ms](每轴): {list(param.servo_execution_delay)}")
```


## 4.8 电机与关节监控接口

**头文件：include/tl_interface.h**

### 4.8.1 get_current_motor_speed - 获取各关节电机当前转速

**方法**：get_current_motor_speed(socketFd, motor_speed, motor_speed_sync);

**功能描述**：获取当前电机转速。

**参数**：

-   socketFd：已连接的句柄。

-   motor_speed：输出参数，机器人本体电机转速，长度 7，单位 [RPM]（需传入 VectorInt 实例）。

-   motor_speed_sync：输出参数，外部轴电机转速，长度 5，单位 [RPM]（需传入 VectorInt 实例）。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

motor_speed = tl.VectorInt()        # 机器人本体电机转速，长度 7

motor_speed_sync = tl.VectorInt()   # 外部轴电机转速，长度 5

ret = tl.get_current_motor_speed(socket_fd, motor_speed, motor_speed_sync)

# 打印结果

print(f"返回值: {ret}")

print(f"本体电机转速: {list(motor_speed)}")

print(f"外部轴电机转速: {list(motor_speed_sync)}")
```

### 4.8.2 get_current_motor_torque - 获取各关节电机当前扭矩

**方法**：get_current_motor_torque(socketFd, motor_torque, motor_torque_sync);

**功能描述**：获取当前电机扭矩。

- 数值为**额定扭矩的千分比（0.1%）**：`1000` = 100% 额定扭矩，`1` = 0.1% 额定扭矩；换算绝对扭矩需乘以各关节额定扭矩。

**参数**：

-   socketFd：已连接的句柄。

-   motor_torque：输出参数，机器人本体电机扭矩，长度 7，单位：额定扭矩的 0.1%（‰）（需传入 VectorInt 实例）。

-   motor_torque_sync：输出参数，外部轴电机扭矩，长度 5，单位：额定扭矩的 0.1%（‰）（需传入 VectorInt 实例）。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

motor_torque = tl.VectorInt()        # 机器人本体电机扭矩，长度 7

motor_torque_sync = tl.VectorInt()   # 外部轴电机扭矩，长度 5

ret = tl.get_current_motor_torque(socket_fd, motor_torque, motor_torque_sync)

# 打印结果

print(f"返回值: {ret}")

print(f"本体电机扭矩: {list(motor_torque)}")

print(f"外部轴电机扭矩: {list(motor_torque_sync)}")
```

### 4.8.3 get_current_motor_current - 获取各关节电机当前电流

**方法**：get_current_motor_current(socketFd, motor_current);

**功能描述**：获取当前电机电流（仅本体轴，不含外部轴）。

**参数**：

-   socketFd：已连接的句柄。

-   motor_current：输出参数，机器人本体各关节电流，长度 7，单位 mA（需传入 VectorDouble 实例）。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：

```python
import tl_interface as tl

# 建立连接
socket_fd = tl.connect_robot("192.168.1.13", "6001")

motor_current = tl.VectorDouble()   # 机器人本体各关节电流，长度 7，单位 mA

ret = tl.get_current_motor_current(socket_fd, motor_current)

# 打印结果
print(f"返回值: {ret}")
print(f"本体电机电流(mA): {list(motor_current)}")
```

### 4.8.4 get_current_motor_payload - 获取各关节电机当前负载

**方法**：get_current_motor_payload(socketFd, motor_payload, motor_payload_sync);

**功能描述**：获取当前电机负载。

**参数**：

-   socketFd：已连接的句柄。

-   motor_payload：输出参数，机器人本体电机负载，长度 7，单位 [%]（需传入 VectorDouble 实例）。

-   motor_payload_sync：输出参数，外部轴电机负载，长度 5，单位 [%]（需传入 VectorDouble 实例）。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

motor_payload = tl.VectorDouble()        # 机器人本体电机负载，长度 7

motor_payload_sync = tl.VectorDouble()   # 外部轴电机负载，长度 5

ret = tl.get_current_motor_payload(socket_fd, motor_payload, motor_payload_sync)

# 打印结果

print(f"返回值: {ret}")

print(f"本体电机负载: {list(motor_payload)}")

print(f"外部轴电机负载: {list(motor_payload_sync)}")
```

### 4.8.5 get_joint_voltage - 获取各关节电压

**方法**：get_joint_voltage(socketFd, joint_voltage);

**功能描述**：获取关节电压（仅本体轴，不含外部轴）。

**参数**：

-   socketFd：已连接的句柄。

-   joint_voltage：输出参数，机器人本体各关节电压，长度 7，单位 V（需传入 VectorDouble 实例）。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：

```python
import tl_interface as tl

# 建立连接
socket_fd = tl.connect_robot("192.168.1.13", "6001")

joint_voltage = tl.VectorDouble()   # 机器人本体各关节电压，长度 7，单位 V

ret = tl.get_joint_voltage(socket_fd, joint_voltage)

# 打印结果
print(f"返回值: {ret}")
print(f"本体关节电压(V): {list(joint_voltage)}")
```

### 4.8.6 get_joint_temperature - 获取关节电机温度

**方法**：get_joint_temperature(socketFd, temperatures);

**功能描述**：获取关节温度。

**参数**：

-   socketFd：已连接的句柄。

-   temperatures：输出参数，用于存储输出的信息。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

joint_temperature = tl.VectorDouble()

ret = tl.get_joint_temperature(socket_fd, joint_temperature)

# 打印结果

print(f"返回值: {ret}")

print(f"关节温度: {list(joint_temperature)}")
```

## 4.9 作业运动控制接口

**头文件：include/tl_interface.h**

### 4.9.1 job_insert_moveJ - 作业里添加关节运动关节空间运动

**方法**：job_insert_moveJ(SOCKETFD socketFd, int line, MoveCmd moveCmd);

**功能描述**：在作业文件指定行插入一条关节空间运动（MoveJ）指令，需使用P 变量模式。

**参数**：

-   socketFd：已连接的句柄。

-   line：插入的位置行号。

-   moveCmd：运动指令结构体MoveCmd，包含目标位置和运动参数

    -   targetPosType：设为 PosType::PType。

    -   targetPosName：点位变量名，如 \"P0001\"。

    -   coord：0（关节坐标系）。

    -   targetPosValue：std::vector\<double\>，长度至少6，存储目标角度（度）。

    -   velocity：速度百分比（1\~100）。

    -   acc、dec：加速度/减速度百分比。

    -   pl：平滑度（0表示精确到达）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

cmd = tl.MoveCmd()

cmd.targetPosType = tl.PosType.PType

cmd.targetPosName = "P0001"

cmd.coord = 0                # 关节坐标系

cmd.velocity = 40

cmd.acc = 10

cmd.dec = 10

cmd.pl = 0

cmd.targetPosValue = tl.VectorDouble([0.0] * 14)

ret = tl.job_insert_moveJ(socket_fd, 1, cmd)

if ret == 0:

    print("[INFO] 作业文件插入MoveJ成功")

else:

    print(f"[ERROR] 作业文件插入MoveJ失败，错误码：{ret}")
```

### 4.9.2 job_insert_moveL - 作业里添加关节运动笛卡尔空间直线运动

**方法**：job_insert_moveL(SOCKETFD socketFd, int line, MoveCmd moveCmd);

**功能描述**：插入笛卡尔空间直线运动（MoveL）指令。

**参数**：

-   socketFd：已连接的句柄。

-   line：插入的位置行号。

-   moveCmd：运动指令结构体MoveCmd，包含目标位置和运动参数。

    -   targetPosType：设为 PosType::PType。

    -   targetPosName：点位变量名，如 \"P0001\"。

    -   coord：1（直角坐标系）。

    -   targetPosValue：\[X(mm), Y(mm), Z(mm), RX(rad), RY(rad),RZ(rad)\]。

    -   velocity：末端线速度，范围 (1\~1000]，单位 mm/s（直线插补；关节插补 MoveJ 为速度百分比 %）。

    -   acc、dec：加速度/减速度，范围 (1\~100]，单位 %。

    -   pl：平滑度（0表示精确到达）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

cmd = tl.MoveCmd()

cmd.targetPosName = "P0002"

cmd.coord = 1                       # 直角坐标系

cmd.velocity = 40

cmd.acc = 10

cmd.dec = 10

cmd.pl = 0

cmd.targetPosValue = tl.VectorDouble([280, 0.0, 380, 3.14, 0.0, 0.0])

ret = tl.job_insert_moveL(socket_fd, 2, cmd)

if ret == 0:

    print("[INFO] 作业文件插入MoveL成功")

else:

    print(f"[ERROR] 作业文件插入MoveL失败，错误码：{ret}")
```

### 4.9.3 job_insert_moveC - 作业里添加关节运动笛卡尔空间圆弧运动

**方法**：job_insert_moveC(SOCKETFD socketFd, int line, MoveCmd moveCmd);

**功能描述**：插入笛卡尔空间圆弧运动（MoveC）指令。通常需要连续插入两条 MoveC 指令，第一条为圆弧中间点，第二条为终点。

**参数**：

-   socketFd：已连接的句柄。

-   line：插入的位置行号。

-   MoveCmd：运动指令结构体，包含目标位置和运动参数。

    -   targetPosType：设为 PosType::PType。

    -   targetPosName：点位变量名，如 \"P0001\"。

    -   coord：1（直角坐标系）。

    -   targetPosValue：为终点坐标，\[X(mm), Y(mm), Z(mm), RX(rad),RY(rad), RZ(rad)\]。

    -   velocity：末端线速度，范围 (1\~1000]，单位 mm/s（圆弧插补；关节插补 MoveJ 为速度百分比 %）。

    -   acc、dec：加速度/减速度，范围 (1\~100]，单位 %。

    -   pl：平滑度（0表示精确到达）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

cmd = tl.MoveCmd()

cmd.targetPosName = "P0003"

cmd.coord = 2                       # 工具坐标系

cmd.velocity = 40

cmd.acc = 10

cmd.dec = 10

cmd.pl = 0

cmd.targetPosValue = tl.VectorDouble([270, 0.0, 380, 3.14, 0.0, 0.0])

ret = tl.job_insert_moveC(socket_fd, 3, cmd)

if ret == 0:

    print("[INFO] 作业文件插入MoveC成功")

else:

    print(f"[ERROR] 作业文件插入MoveC失败，错误码：{ret}")
```

### 4.9.4 job_open - 打开指定作业文件

**方法**：job_open(SOCKETFD socketFd, const std::string& jobName);

**功能描述**：打开已存在的作业文件，使其成为当前激活程序（后续插入指令将写入该文件）。

**参数**：

-   socketFd：已连接的句柄。

-   jobName：作业文件名称。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

jobName = "TEST_PY"

ret = tl.job_open(socket_fd, jobName)

if ret == 0:

    print("[INFO] 打开作业文件成功")

else:

    print(f"[ERROR] 打开作业文件失败，错误码：{ret}")
```

### 4.9.5 job_create - 创建作业文件名

**方法**：job_create(SOCKETFD socketFd, const std::string& jobName);

**功能描述**：在控制器内新建一个空的作业文件（自动防止重名）。

**参数**：

-   socketFd：已连接的句柄。

-   jobName：作业文件名称。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ----创建作业文件----

jobName = "TEST_PY"

print("[INFO] **********创建作业文件**********")

ret = job_create(socket_fd, jobName)

if ret != SUCCESS:

    print("[ERROR] 创建作业文件失败，程序退出!")

    return -1

print("[INFO] 创建作业文件成功")
```

### 4.9.6 job_get_all_jobfile_name - 获取全部作业文件名

**方法**：job_get_all_jobfile_name(SOCKETFD socketFd,std::vector\<std::vector\<std::string\>\>& robotsFile);

**功能描述**：获取控制器内所有作业文件列表（按机器人分组，通常只有一组）。

**参数**：

-   socketFd：已连接的句柄。

-   robotsFile：作业文件名称，二维数组，一维长度是4，对应4个机器人。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

all_job_names = tl.VectorVectorString()

ret = tl.job_get_all_jobfile_name(socket_fd, all_job_names)

if ret == 0:

    i = 1

    for job_names in all_job_names:

        for name in job_names:

            print(f"作业文件 {i} 名称: {name}")

            i += 1

else:

    print(f"获取作业文件名失败，错误码：{ret}")
```

### 4.9.7 job_run - 启动指定作业文件

**方法**： job_run(SOCKETFD socketFd, const std::string& jobName);

**功能描述**：启动运行已打开的作业文件（**运行作业文件需要先伺服上电**）。

**参数**：

-   socketFd：已连接的句柄。

-   jobName：作业文件名称。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ----运行作业文件----

print("[INFO] **********运行作业文件**********")

jobName = "TEST_PY"

ret = job_run(socket_fd, jobName)

if ret != SUCCESS:

    print("[ERROR] 运行作业文件失败，程序退出!")

    return -1

print("[INFO] 运行作业文件成功")

print()
```

## 4.10 实时运动控制接口

**头文件：include/tl_interface.h**

### 4.10.1 robot_movej - 关节空间运动到目标位姿

**方法**：robot_movej(SOCKETFD socketFd,MoveCmd moveCmd);

**功能描述**：立即下发关节角度数据，驱动机械臂实时运动到目标位置（在线点对点控制）。不依赖作业文件（**该功能需要在示教模式下使用**）。

**参数**：

-   socketFd：已连接的句柄。

-   moveCmd：运动指令结构体，包含目标位置和运动参数。

-   targetPosValue 点位数组，n个轴就赋值前n位数组，其余置0。

-   vel 速度，参数范围：0\<vel≤100 单位 %。

-   coord 坐标系，参数范围：0≤coord≤3。

-   acc 加速度，参数范围：0\<acc≤100。

-   dec 减速度，参数范围：0\<dec≤100。

-   isSync 是否同步模式 true同步 false不同步。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：注意使用时要先上电

```python
# ---- MoveJ运动控制 ----

print("[INFO]**********MoveJ运动控制**********")

cmd = MoveCmd()

cmd.targetPosType = PosType_PType

cmd.targetPosName = ""

cmd.coord = 0 # 关节坐标系

cmd.velocity = 40 # 关节速度百分比 (1,100]

cmd.acc = 10

cmd.dec = 10

cmd.pl = 0 # 平滑参数 [0,5]

cmd.targetPosValue = VectorDouble([

20.0, 10.0, -10.0,

0.0, 0.0, 0.0, 0.0]) # 关节坐标下单位为度

ret = robot_movej(socket_fd, cmd)

if ret != SUCCESS:

    print("[ERROR] MoveJ运动控制失败，程序退出!")

    return -1

# 等待运动到位

wait_motion_done(socket_fd, 30)

print("[INFO] MoveJ运动控制成功")
```

### 4.10.2 robot_movel - 笛卡尔空间直线运动到目标位姿

**方法**：robot_movel(SOCKETFD socketFd, MoveCmd moveCmd);

**功能描述**：在笛卡尔空间中，控制机械臂从当前位姿沿直线运动至目标位姿。（**该功能需要在示教模式下使用**）。

**参数**

-   socketFd：已连接的句柄（机器人连接成功后返回的 ID）。

-   move_cmd：运动指令结构体，包含笛卡尔目标位姿及运动参数。

-   coord = 1（直角坐标系）。

-   targetPosValue 7维：\[X(mm), Y(mm), Z(mm), RX(rad), RY(rad),RZ(rad), 0\]。

-   vel 速度，参数范围：0\<vel≤100 单位 %。

-   coord 坐标系，参数范围：0≤coord≤3。

-   acc 加速度，参数范围：0\<acc≤100。

-   dec 减速度，参数范围：0\<dec≤100。

**返回值**

-   0：成功

-   非 0：失败

**使用示例**：注意使用时要先上电

```python
# ---- MoveL运动控制 ----

print("[INFO] **********MoveL运动控制**********")

cmd.targetPosName = ""

cmd.coord = 1 # 直角坐标系

cmd.targetPosValue = VectorDouble([

280, 90.0, 270,

3.14, 0.0, 0.0]) # 直角坐标下位移单位是mm，旋转单位是弧度

ret = robot_movel(socket_fd, cmd)

if ret != SUCCESS:

    print("[ERROR] MoveL运动控制失败，程序退出!")

    return -1

# 等待运动到位

wait_motion_done(socket_fd, 30)

print("[INFO] MoveL运动控制成功")
```

### 4.10.3 robot_go_home - 机器人回原点（home）

**方法**：robot_go_home(socketFd);

**功能描述**：回到设定的零点。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret = tl.robot_go_home(socket_fd)

if ret == 0:

    print("机器人已回原点")
```

### 4.10.4 robot_go_to_reset_position - 机器人回到复位位置

**方法**：robot_go_to_reset_position(socketFd);

**功能描述**：回到控制器预设的复位点（若控制器未配置复位点，接口可能返回错误码）。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret = tl.robot_go_to_reset_position(socket_fd)
```

## 4.11 坐标系与用户坐标管理接口

**头文件：include/tl_interface.h**

### 4.11.1 set_user_coordinate_data - 设置用户坐标

**方法**：set_user_coordinate_data(SOCKETFD socketFd,int userNum, std::vector\<double\> pos);

**功能描述**：标定用户坐标。

**参数**：

-   socketFd：已连接的句柄。

-   userNum：用户坐标系编号。

-   pos：坐标系数据结构体。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ----配置用户坐标系----

print("[INFO] **********配置用户坐标系**********")

userNum = 1

user_coord = [10, 20, 30, 0, 0, 0, 0]

ret = set_user_coordinate_data(socket_fd, userNum, user_coord)

if ret != SUCCESS:

    print("[ERROR] 配置用户坐标系失败，程序退出!")

    sys.exit(-1)

print("[INFO] 配置用户坐标系成功")

print()
```

### 4.11.2 set_user_coord_number - 设置用户坐标编号

**方法**：set_user_coord_number(SOCKETFD socketFd, int userNum);

**参数**：

-   socketFd：已连接的句柄。

-   userNum：用户坐标系编号。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 设置用户坐标编号

coord_num = 1

# ret = tl.set_user_coord_number(socket_fd, coord_num)

# if ret == 0:

# print(f"用户坐标编号 {coord_num} 设置成功")

# else:

# print(f"用户坐标编号设置失败，错误码：{ret}")

print("设置用户坐标编号接口使用示例")

print(f"目标坐标编号: {coord_num}")

print("请参考具体SDK文档实现用户坐标编号设置")
```

### 4.11.3 set_user_coord_para - 设置用户坐标参数

**方法**：set_user_coord_para(socketFd, userNum, param);

**功能描述**：设置用户坐标参数。

**参数**：

-   socketFd：已连接的句柄。

-   userNum：用户坐标编号。

-   param：UserCoordParam 结构体（location_type 用户坐标类型；name 用户坐标名称；position[6] 用户坐标参数；related_type 联动对象类型；related_num 联动对象编号；related_coord_type 联动坐标类型；related_coord_num 联动坐标编号）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

param = UserCoordParam()

param.position = [100.0, 0.0, 0.0, 0.0, 0.0, 0.0]

ret = tl.set_user_coord_para(socket_fd, 1, param)
```

### 4.11.4 get_user_coord_para - 获取当前使用的用户坐标的参数

**方法**：get_user_coord_para(SOCKETFD socketFd,int userNum,std::vector\<double\>& pos);

**功能描述**：读取当前激活工件坐标系的原点偏移与欧拉旋转姿态参数。

**参数**：

-   socketFd：已连接的句柄。

-   userNum：用户坐标编号。

-   pos 用户坐标参数。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
def test_get_user_coord_para(arm, ctx):

    """获取用户坐标参数"""

    pos = VectorDouble()

    ret = get_user_coord_para(arm.socket_fd, 0, pos)

    if ret == SUCCESS:

        values = [pos[i] for i in range(min(6, len(pos)))]

        return True, f"用户坐标参数: {print_vector(values)}"

    return True, f"获取返回: {ret}"
```

### 4.11.5 get_user_coord_number - 获取当前使用的用户坐标编号

**方法**：get_user_coord_number(SOCKETFD socketFd, int& userNum);

**功能描述**：读取控制器当前生效的工件坐标系索引号。

**参数**：

-   socketFd：已连接的句柄。

-   userNum：用户坐标编号。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
def test_get_user_coord_number(arm, ctx):

    """获取当前用户坐标编号"""

    num = -1

    ret, num = get_user_coord_number(arm.socket_fd, num)

    if ret == SUCCESS:

        return True, f"用户坐标编号: {num}"

return True, f"获取返回: {ret}"
```

### 4.11.6 get_current_coord - 获取当前工作坐标系

**方法**：get_current_coord(SOCKETFD socketFd, int& coord);

**功能描述**：获取机器人当前坐标系。

**参数**：

-   socketFd：已连接的句柄。

-   coord：输出参数，0：关节 1：直角 2：工具 3：用户。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ----获取当前工作坐标系----

print("[INFO] **********获取当前工作坐标系**********")

coord = -1

ret, coord = get_current_coord(socket_fd, coord)

if ret != SUCCESS:

    print("[ERROR] 获取当前工作坐标系失败，程序退出!")

    sys.exit(-1)

print("[INFO] 当前坐标系编号为：" + str(coord))
```

### 4.11.7 set_current_coord - 切换示教运动坐标系

**方法**：set_current_coord(SOCKETFD socketFd, int coord);

**功能描述**：设置机器人当前坐标系。

**参数**：

-   socketFd：已连接的句柄。

-   coord：坐标系类型。

    -   0：关节坐标系。

    -   1：直角坐标系。

    -   2：工具坐标系。

    -   3：用户坐标系。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 设置当前坐标系为关节坐标系

coord = 0

ret = tl.set_current_coord(socket_fd, coord)

print(f"设置当前坐标系返回值(ret) = {ret}")
```

### 4.11.8 calibration_oxy - 三点法自动设置用户坐标系

**方法**：calibration_oxy(SOCKETFD socketFd, int userNum, std::string xyo);

**功能描述**：通过输入原点、X 轴点、Y 轴点三组坐标，以三点法计算生成工件用户坐标系。

**参数**：

-   socketFd：已连接的句柄。

-   userNum：用户坐标编号。

-   xyo：值 \'X\' \'Y\' \'O\'。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ----三点法自动设置用户坐标系----

print("[INFO] **********三点法自动设置用户坐标系**********")

print("[INFO] 请将机械臂移动到用户坐标系原点O后按Enter键继续...")

input()

ret = calibration_oxy(socket_fd, 1, "O")

if ret != SUCCESS:

    print("[ERROR] 标定原点O失败，错误码: " + str(ret))

    sys.exit(-1)

print("[INFO] 请将机械臂移动到X轴正方向上一点后按Enter键继续...")

input()

ret = calibration_oxy(socket_fd, 1, "X")

if ret != SUCCESS:

    print("[ERROR] 标定X轴方向点失败，错误码: " + str(ret))

    sys.exit(-1)

print("[INFO] 请将机械臂移动到XY平面内Y轴正方向上一点后按Enter键继续...")

input()

ret = calibration_oxy(socket_fd, 1, "Y")

if ret != SUCCESS:

    print("[ERROR] 标定Y轴方向点失败，错误码: " + str(ret))

    sys.exit(-1)

ret = calculate_user_coordinate(socket_fd, 1)

if ret != SUCCESS:

    print("[ERROR] 计算用户坐标系失败，错误码: " + str(ret))

    sys.exit(-1)

print("[INFO] 三点法标定用户坐标系成功")
```

### 4.11.9 calculate_user_coordinate - 计算用户坐标

**方法**：calculate_user_coordinate(socketFd, userNumber);

**功能描述**：计算用户坐标。

**参数**：

-   socketFd：已连接的句柄。

-   userNumber：用户坐标编号。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret = tl.calculate_user_coordinate(socket_fd, 1)
```

### 4.11.10 get_target_coord_pos_value - 获取指定坐标下的位置

**方法**：get_target_coord_pos_value(socketFd, name, targetCoord, targetPos);

**功能描述**：获取指定点位在目标坐标系下的位置。

**参数**：

-   socketFd：已连接的句柄。

-   name：点位名（P 点、GP 点、E 点、GE 点），如 "GP0001"。

-   targetCoord：目标坐标系，0 关节、1 基坐标、2 工具、3 用户。

-   targetPos：输出参数，14 位点位数组。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

target_pos = VectorDouble()

ret = tl.get_target_coord_pos_value(socket_fd, "GP0001", 0, target_pos)
```

### 4.11.11 get_local_pos_p_value - 获取本地位置变量 P 值

**方法**：get_local_pos_p_value(socketFd, name, pos);

**功能描述**：获取局部 P 点。

**参数**：

-   socketFd：已连接的句柄。

-   name：点位名，范围 P0001 - P9999。

-   pos：输出参数，14 位点位数组。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

pos = VectorDouble()

ret = tl.get_local_pos_p_value(socket_fd, "P0001", pos)
```

### 4.11.12 set_default_cartesian_params - 设置笛卡尔参数为默认值

**方法**：set_default_cartesian_params(SOCKETFD socketFd);

**功能描述**：设置机械臂末端的笛卡尔参数为默认值。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ----设置机械臂末端参数为默认值----

print("[INFO] **********设置机械臂末端参数为默认值**********")

ret = set_default_cartesian_params(socket_fd)

if ret != SUCCESS:

    print("[ERROR] 设置机械臂末端参数为默认值失败，错误码: " + str(ret))

    sys.exit(-1)

print("[INFO] 设置机械臂末端参数为默认值成功")
```

## 4.12 工具手相关接口

**头文件：include/tl_interface.h**

### 4.12.1 get_tool_hand_number - 获取当前使用的工具手编号

**方法**：get_tool_hand_number(socket_fd, tool_num);

**功能描述**：获取当前使用的工具手编号。

**参数**：

-   socket_fd：已连接的句柄。

-   tool_num：输出参数，用于存储工具号的整数变量。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 定义整数变量，用于接收结果

toolNum = 0

# 获取工具号

ret = tl.get_tool_hand_number(socket_fd, toolNum)

print(f"获取工具号返回值(ret) = {ret}")

print(f"当前工具号 = {toolNum}")
```

### 4.12.2 set_tool_hand_number - 设置工具手编号

**方法**：set_tool_hand_number(SOCKETFD socketFd, int toolNum);

**功能描述**：设定末端工具对应工具组编号，用于控制器匹配工具坐标系、负载参数及碰撞检测包络配置。

**参数**：

-   socketFd：已连接的句柄。

-   toolNum：工具手编号。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
test_cases = [

    (1,  "正常值"),

    (2,  "正常值"),

    (10, "较大值"),

    (0,  "边界值: 0"),

    (20, "边界值: 20"),

]

for tool_num, desc in test_cases:

    print("\\n  --- 设置 toolNum=%d (%s) ---" % (tool_num, desc))

    ret = set_tool_hand_number(sock, tool_num)

    if ret != SUCCESS:

        print_fail("set_tool_hand_number(%d)" % tool_num, ret)

        fail_count += 1

        continue

    time.sleep(0.1)
```

### 4.12.3 set_tool_hand_param - 设置工具手参数

**方法**：set_tool_hand_param(SOCKETFD socketFd, int toolNum, ToolParam param);

**功能描述**：配置指定编号的工具手坐标系偏移参数（TCP）。

**参数**：

-   socketFd：已连接的句柄。

-   toolNum：工具手编号。

-   param：要修改的参数 长度6 X轴偏移量 Y轴偏移量 Z轴偏移量 绕A轴旋转量绕B轴旋转量 绕C轴旋转量。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 注意: set_tool_hand_param/set_user_coordinate_data 涉及配置修改，

#       错误的值可能导致路径偏差，请确认参数正确。

# ----设置工具手参数---

print("[INFO] **********设置工具手参数**********")

tool_num = 1

tool_param = ToolParam()

tool_param.X = 10

tool_param.Y = 10

tool_param.Z = 10

tool_param.A = 0

tool_param.B = 0

tool_param.C = 0

ret = set_tool_hand_param(socket_fd, tool_num, tool_param)

if ret != SUCCESS:

    print("[ERROR] 设置工具手参数失败，程序退出!")

    sys.exit(-1)

print("[INFO] 设置工具手参数成功")

print()
```

### 4.12.4 get_tool_hand_param - 获取当前工具手参数

**方法**：get_tool_hand_param(SOCKETFD socketFd,int toolNum, ToolParam& param);

**功能描述**：读取当前选定工具手的TCP六维偏移姿态、末端负载重量、转动惯量以及负载质心坐标，为动力学计算与运动平顺性控制提供负载数据。

**参数**：

-   socketFd：已连接的句柄。

-   toolNum：工具手编号。

-   param：工具手参数，ToolParam结构体。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
def test_get_tool_param(arm, ctx):

    """获取工具手参数"""

    tp = ToolParam()

    try:

        ret = get_tool_hand_param(arm.socket_fd, 0, tp)

        if ret == SUCCESS:

            return True, (f"工具参数: X={tp.X:.3f} Y={tp.Y:.3f} "

                          f"Z={tp.Z:.3f} A={tp.A:.3f} B={tp.B:.3f} C={tp.C:.3f}")

        return True, f"获取返回: {ret}"

    except Exception as e:

        return True, f"接口异常: {e}"
```

### 4.12.5 set_tool_coordinate_range - 设置工具包络球参数（工具坐标范围参数）

**方法**：set_tool_coordinate_range(SOCKETFD socketFd, int tool_number, const ToolCoordinateRange& range_param);

**功能描述**：配置末端工具包络球体边界参数，用于机械臂运动过程中的碰撞干涉预判与自碰撞检测，限定工具实际占用空间范围。

**参数**：

-   socket_fd：已连接的句柄。

-   tool_number：工具编号。

-   range_param；工具坐标范围参数结构体。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
    # ----设置工具包络球参数----

print("[INFO] **********设置工具包络球参数**********")

tool_number = 0

range_param = ToolCoordinateRange()

range_param.max_range_x = 200

range_param.min_range_x = -200

range_param.max_range_y = 200

range_param.min_range_y = -200

range_param.max_range_z = 200

range_param.min_range_z = -200

range_param.tool_hand_method = 0

ret = set_tool_coordinate_range(socket_fd, tool_number, range_param)

if ret != SUCCESS:

    print("[ERROR] 设置工具包络球参数失败，错误码: " + str(ret))

    sys.exit(-1)

print("[INFO] 设置工具包络球参数成功")
```

### 4.12.6 get_tool_coordinate_range - 获取工具包络球参数（工具坐标范围参数）

**方法**：get_tool_coordinate_range(SOCKETFD socketFd, int tool_number, ToolCoordinateRange& range_param);

**功能描述**：读取末端执行器包络球体空间尺寸参数，为机械臂运动碰撞检测、路径干涉校验提供工具实体边界数据。

**参数**：

-   socketFd：已连接的句柄。

-   tool_number：工具编号。

-   range_param：工具坐标范围参数结构体。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
"""获取工具包络球参数（get_tool_coordinate_range）"""

print("[INFO] **********获取工具包络球参数**********")

tool_number = 0

range_param = ToolCoordinateRange()

ret = get_tool_coordinate_range(socket_fd, tool_number, range_param)

if ret != SUCCESS:

    print("[ERROR] 获取工具包络球参数失败，错误码: " + str(ret))

    return

print("[INFO] X轴范围: [" + str(range_param.min_range_x) + ", " + str(range_param.max_range_x)+"]")

print("[INFO] Y轴范围: [" + str(range_param.min_range_y) + ", " + str(range_param.max_range_y)+"]")

print("[INFO] Z轴范围: [" + str(range_param.min_range_z) + ", " + str(range_param.max_range_z)+"]")

print("[INFO] 工具握持方式: " + str(range_param.tool_hand_method))

print("")
```

## 4.13 示教操作接口

**头文件：include/tl_interface.h**

### 4.13.1 robot_start_jogging - 点动

**方法**：robot_start_jogging(SOCKETFD socketFd, int axis, bool dir);

**功能描述**：使指定轴向指定方向连续运动。注意：该指令需要周期性调用才能维持运动（通常每40ms调用一次），或与robot_stop_jogging 配合使用，支持**直角坐标系**和**关节坐标系**的点动。

**参数**：

-   socketFd：已连接的句柄。

-   axis：轴号，1\~7 代表第 1\~7 轴。

-   dir:方向。true 正向 false 反向。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# robot_start_jogging 会直接驱动机器人运动，运行前确保安全区域无人

axis = 1

direction = True

ret = tl.robot_start_jogging(socket_fd, axis, direction)

if ret == 0:

    print("[INFO] 示教点动成功")

else:

    print(f"[ERROR] 示教点动失败，错误码：{ret}")
```

### 4.13.2 robot_stop_jogging - 停止点动

**方法**：robot_stop_jogging(SOCKETFD socketFd, int axis);

**功能描述**：使指定轴停止点动。

**参数**：

-   socketFd：已连接的句柄。

-   axis：轴号（1\~6）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print("[INFO] **********停止点动**********")

axis = 1

ret = robot_stop_jogging(arm.socket_fd, axis)

if ret != SUCCESS:

    print("[ERROR] 停止点动失败，程序退出!")

    sys.exit(-1)

print("[INFO] 停止点动成功")
```

## 4.14 全局路点管理接口

**头文件：include/tl_interface.h**

### 4.14.1 set_global_position - 新增全局路点/设置全局路点

**方法**：set_global_position(SOCKETFD socketFd, std::string posName, std::vector\<double\> posInfo);

**功能描述**：设置全局GP点位。

**参数**：

-   socketNd：已连接的句柄。

-   posName：全局路点名称（如 \"GP0001\"）。

-   posInfo：位置坐标数据列表，Python列表格式（list）。根据底层运动规划，要求传入 7 维双精度浮点数：

    -   直角坐标系模式：承载 \[X, Y, Z, RX, RY, RZ\]，分别对应空间三维毫米位姿、欧拉角弧度。

    -   关节坐标系模式：承载 1 \~ 7 轴的各关节目标运行度数。对于标准 6 轴机械臂，第 7 位请传入 0.0 作为物理占位符。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ----设置全局路点----

print("[INFO] **********设置全局路点**********")

posName = "GP_test0"

posInfo = [0, 1, 2, 3, 4, 5, 6]

ret = set_global_position(socket_fd, posName, posInfo)

if ret != SUCCESS:

    print("[ERROR] 设置全局路点失败，程序退出!")

    sys.exit(-1)

print("[INFO] 设置全局路点成功")
```

### 4.14.2 get_global_position - 查询全局 GP 点位

**方法**：get_global_position(SOCKETFD socketFd, std::string posName, std::vector\<double\>& pos);

**参数**：

-   socketFd：已连接的句柄。

-   posName：坐标名称。

-   pos：输出参数，用于存储坐标值的向量。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ----查询全局路点----

print("[INFO] **********查询全局路点**********")

queriedPos = VectorDouble()

ret = get_global_position(socket_fd, posName, queriedPos)

if ret != SUCCESS:

    print("[ERROR] 查询全局路点失败，程序退出!")

    sys.exit(-1)

print("[INFO] 查询全局路点成功，位置为：", end="")

for pos in queriedPos:

    print(str(pos) + " ", end="")
```

### 4.14.3 set_global_string - 设置全局字符串变量

**方法**：set_global_string(socketFd, varName, varValue);

**功能描述**：设置字符串全局变量。

**参数**：

-   socketFd：已连接的句柄。

-   varName：变量名，如 "GS001"。

-   varValue：字符串变量值。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret = tl.set_global_string(socket_fd, "GS001", "hello")
```

### 4.14.4 get_global_string - 获取全局字符串变量

**方法**：get_global_string(socketFd, varName, value);

**功能描述**：查询字符串全局变量。

**参数**：

-   socketFd：已连接的句柄。

-   varName：变量名，如 "GS001"。

-   value：出参占位，传入字符串初始值（如 `""`），查询结果由返回值元组第二项给出。

**返回值**：

-   tuple：(ret, value)，value 为变量值

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

value = ""  # 占位参数（std::string& 出参）

ret, value = tl.get_global_string(socket_fd, "GS001", value)
```

### 4.14.5 get_global_sync_position - 获取全局同步位置

**方法**：get_global_sync_position(socketFd, posName, pos);

**功能描述**：查询全局 GE 点位。

**参数**：

-   socketFd：已连接的句柄。

-   posName：全局位置名，如 "GE0001"。

-   pos：输出参数，21 位点位数组（前 7 位坐标姿态、中间 7 位机器人位置、后 7 位外部轴位置）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

pos = VectorDouble()

ret = tl.get_global_sync_position(socket_fd, "GE0001", pos)
```

### 4.14.6 get_global_variant - 获取全局变量

**方法**：get_global_variant(socketFd, varName, value);

**功能描述**：查询全局变量。

**参数**：

-   socketFd：已连接的句柄。

-   varName：全局变量名，支持 "GI001" / "GD001" / "GB001" 等形式。

-   value：出参占位，传入数值占位值（如 `0.0`），查询结果由返回值元组第二项给出。

**返回值**：

-   tuple：(ret, value)，ret 为执行结果，value 为变量值

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

value = 0.0  # 占位参数（double& 出参）

ret, value = tl.get_global_variant(socket_fd, "GI001", value)

if ret == 0:

    print(f"全局变量值：{value}")
```

## 4.15 模式与 IO 控制接口

**头文件：include/tl_interface.h**

### 4.15.1 set_current_mode - 设置机器人模式（切换示教模式和运动模式）

**方法**：set_current_mode(SOCKETFD socketFd, int mode);

**功能描述**：切换控制器运行模式：0=示教模式（手动），1=远程模式，2=自动模式（运行作业）。

**参数**：

-   socketFd：已连接的句柄。

-   mode：模式

    -   0：示教模式。

    -   1：远程模式。

    -   2：运行模式，切换为运行模式后将自动进入伺服上电状态，无须额外上电。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

import time

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 设置机器人当前模式

# mode 参数说明：

# 模式 0：示教 1：远程 2：运行

mode = 2 # 运行模式

ret = tl.set_current_mode(socket_fd, mode)

print(f"设置模式返回值(ret) = {ret}")
```

### 4.15.2 set_digital_output - 设置数字 IO 输出

**方法**：set_digital_output(SOCKETFD socketFd, int port, int value);

**功能描述**：设置指定数字输出端口的状态。value：1高电平，0低电平。

**参数**：

-   socketFd：已连接的句柄。

-   port：输出端口号，从1开始到最大端口号。

-   value：输出值

    -   1：ON。

    -   0：OFF。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ----设置数字 IO 输出----

print("[INFO] **********设置数字 IO 输出**********")

io_port = 1

value = 0

ret = set_digital_output(socket_fd, io_port, value)

if ret != SUCCESS:

    print("[ERROR] 设置数字 IO 输出失败，程序退出!")

    return -1

print("[INFO] 设置数字 IO 输出成功")
```

**注意**：port的值不能设置为0，否则将会报错\[0x7180\]参数错误

### 4.15.3 get_digital_output - 获取所有数字 IO 输出

**方法**：get_digital_output(SOCKETFD socketFd, std::vector\<int\>& out);

**功能描述**：读取所有数字输出端口的电平状态（通常64路）。

**参数**：

-   socketFd：已连接的句柄。

-   out：输出参数，用于存储所有数字输出状态的向量。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ----查询数字 IO 输出----

print("[INFO] **********查询数字 IO 输出**********")

outputValues = VectorInt()

ret = get_digital_output(socket_fd, outputValues)

if ret != SUCCESS:

    print("[ERROR] 查询数字 IO 输出失败，程序退出!")

    return -1

print("[INFO] 查询数字 IO 输出成功，状态为：", end="")

for state in outputValues:

    print("%d " % state, end="")
```

### 4.15.4 get_digital_input - 获取所有 IO 输入状态

**方法**：get_digital_input(SOCKETFD socketFd,std::vector\<int\>& in);

**参数**：

-   socketFd：已连接的句柄。

-   in：输出参数，用于存储所有数字输入状态的向量。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print("[INFO] **********获取所有 IO输入状态**********")

inputValues = VectorInt()

ret = get_digital_input(socket_fd, inputValues)

if ret != SUCCESS:

    print("[ERROR] 查询数字 IO 输入失败，程序退出!")

    return -1

print("[INFO] 查询数字 IO 输入成功，状态为：", end="")

for state in inputValues:

    print("%d " % state, end="")
```

### 4.15.5 set_analog_output - 设置模拟量输出

**方法**：set_analog_output(socketFd, port, value);

**功能描述**：设置模拟输出。

**参数**：

-   socketFd：已连接的句柄。

-   port：端口号。

-   value：数值，参数范围 0≤value≤10。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret = tl.set_analog_output(socket_fd, 1, 5.0)
```

### 4.15.6 get_analog_input - 获取模拟量输入

**方法**：get_analog_input(socketFd, ain);

**功能描述**：查询模拟输入。

**参数**：

-   socketFd：已连接的句柄。

-   ain：输出参数，模拟输入数组，最大长度 64。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ain = VectorDouble()

ret = tl.get_analog_input(socket_fd, ain)
```

### 4.15.7 get_analog_output - 获取模拟量输出

**方法**：get_analog_output(socketFd, aout);

**功能描述**：查询模拟输出。

**参数**：

-   socketFd：已连接的句柄。

-   aout：输出参数，模拟输出数组，最大长度 64。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

aout = VectorDouble()

ret = tl.get_analog_output(socket_fd, aout)
```

### 4.15.8 get_io_type - 获取 IO 类型

**方法**：get_io_type(socketFd, io_type);

**功能描述**：IO 型号查询。

**参数**：

-   socketFd：已连接的句柄。

-   io_type：IOtype 输出参数（num IO 板数量；type IO 型号；io_port_sum IO 端口数量一维数组：[数字输入、数字输出、模拟输入、模拟输出端口数量]）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

io_type = IOtype()

ret = tl.get_io_type(socket_fd, io_type)
```

### 4.15.9 get_IO_reset_function - 获取 IO 复位功能

**方法**：get_IO_reset_function(socketFd, robotNum, type);

**功能描述**：获取 IO 复位相关参数。

**参数**：

-   socketFd：已连接的句柄。

-   robotNum：机器人编号（1-4）。

-   type：设置类型，1 远程IO复位 / 2 切模式停止 / 3 程序报错。

**返回值**：

-   tuple：(ret, enable, value)，enable 复位使能容器、value 复位值容器

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret, enable, value = tl.get_IO_reset_function(socket_fd, 1, 1)
```

## 4.16 算法接口

**头文件：include/tl_interface.h、include/tl_utility.h**

### 4.16.1 get_origin_coord_to_target_coord - 坐标转换算法

**方法**：get_origin_coord_to_target_coord(SOCKETFD socketFd, int originCoord, std::vector\<double\> originPos, int targetCoord,std::vector\<double\>& targetPos,int form = 0,const std::vector\<double\>& reference_pos={});

**功能描述**：在不同坐标系之间进行空间坐标转换，当从关节坐标系转换为直角坐标系时为正运动学解算，当从直角坐标系转换为关节坐标系时为逆运动学解算（接口仅做纯数学数值运算，不会驱动机械臂运动、不会触发伺服下电；遇到奇异点位姿、目标位姿超出可达空间时，直接返回非 0错误码）;接口依赖机械臂通信链路，建立机械臂连接后才可调用。工具坐标系（TOOL）转换由控制器端实现（语义与控制器端一致，SDK 透传）；如需以调用时刻当前 TCP 为原点的工具坐标系位姿互转，请使用 get_forward_kinematics / get_inverse_kinematics / convert_cartesian_coord。

**参数**：

-   socketFd：已连接的句柄。

-   originCoord：原坐标系，0 1 2 3 关节 直角 工具 用户。

-   originPos：原坐标数据。

-   targetCoord：目标坐标系，0 1 2 3 关节 直角 工具 用户

-   targetPos：转换后的坐标。

-   form：形态。

-   reference_pos：参考点。

**返回值**：

-   0：成功

-   非 0：失败

**修正**：当前版本逆解不会下电，只会返回错误码

**使用示例**：

```python
# ============================================================

# 3. 坐标系转换（获取机器人当前位姿在不同坐标系下的表示）

# ============================================================

# 单位说明:

#   关节坐标 [J1..J6] --- 度 °

#   直角坐标 [X,Y,Z,Rx,Ry,Rz] --- 位移 mm，姿态 rad

#   工具/用户坐标 --- 同直角坐标

print_separator("坐标系转换")

print("--- 3. get_origin_coord_to_target_coord ---")

print("  坐标系: 0=关节(°)  1=直角(mm+rad)  2=工具(mm+rad) 3=用户(mm+rad)")

# 从关节坐标系(0) 转换到直角坐标系(1)

# 关节角度: J1=10°, J2=20°, J3=30°, J4=0°, J5=0°, J6=0°

joint_pos = VectorDouble()

joint_pos.push_back(10.0)

joint_pos.push_back(20.0)

joint_pos.push_back(30.0)

joint_pos.push_back(0.0)

joint_pos.push_back(0.0)

joint_pos.push_back(0.0)

joint_pos.push_back(0.0)

cartesian_pos = VectorDouble()

origin_reference_pos = VectorDouble([0]*7)

ret = get_origin_coord_to_target_coord(sock, 0, joint_pos, 1, cartesian_pos, 0, origin_reference_pos)

print_result("get_origin_coord_to_target_coord (关节→直角) 正解", ret)

print_vector("输入关节角度 [°]", joint_pos)

if ret == SUCCESS:

    print("  输出直角坐标 --- 前3位为位移[mm]，后3位为姿态[rad]:")

    print_vector("  直角坐标", cartesian_pos)

    if len(cartesian_pos) >= 6:

        print("    位移 X=" + str(cartesian_pos[0]) + "mm, Y=" + str(cartesian_pos[1])

              + "mm, Z=" + str(cartesian_pos[2]) + "mm")

        print("    姿态 Rx=" + str(cartesian_pos[3]) + "rad, Ry=" + str(cartesian_pos[4])

              + "rad, Rz=" + str(cartesian_pos[5]) + "rad")

        print("    姿态换算(°): Rx=" + str(cartesian_pos[3] *180.0 / math.pi)

              + ", Ry=" + str(cartesian_pos[4] * 180.0 / math.pi)

              + ", Rz=" + str(cartesian_pos[5] * 180.0 / math.pi))

# 逆解: 直角坐标系(1) → 关节坐标系(0)

# 使用正解输出的直角坐标作为输入，验证正反解一致性

if ret == SUCCESS and len(cartesian_pos) >= 6:

    joint_back = VectorDouble()

    ret = get_origin_coord_to_target_coord(sock, 1, cartesian_pos, 0, joint_back, 0, origin_reference_pos)

    print_result("get_origin_coord_to_target_coord (直角→关节) 逆解", ret)

    print("  输入直角坐标:")

    print("    位移 [mm]: X=" + str(cartesian_pos[0]) + ", Y=" + str(cartesian_pos[1])

          + ", Z=" + str(cartesian_pos[2]))

    print("    姿态 [rad]: Rx=" + str(cartesian_pos[3]) + ",Ry=" + str(cartesian_pos[4])

          + ", Rz=" + str(cartesian_pos[5]))

    if ret == SUCCESS:

        print_vector("  逆解关节角度 [°]", joint_back)

        # 对比原始关节角度，计算误差

        err = 0.0

        for i in range(min(len(joint_pos), len(joint_back))):

            err += abs(joint_pos[i] - joint_back[i])

        print("  正反解误差 (应接近0): " + str(err))
```

### 4.16.2 get_quat2rpy - 四元数 转 欧拉角

**方法**：get_quat2rpy(SOCKETFD socketFd, std::vector\<double\> quat_vector, std::vector\<double\>& rpy_res);

**功能介绍**：将标准四元数（x, y, z, w）转换为Rx-Ry-Rz（绕机体 X、Y、Z 轴依次旋转）顺序的 RPY 欧拉角，输出单位为弧度；接口依赖机械臂通信链路，建立机械臂连接后才可调用。

**参数**：

-   socketFd：已连接的句柄。

-   quat_vector: 被转换的四元数。

-   rpy_res: 接收欧拉角结果。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# RPY ↔ 四元数 正反验证

rpy_in = tl.VectorDouble([0.2, 0.3, 0.5])   # rad

quat = tl.VectorDouble()

rpy_out = tl.VectorDouble()

ret = tl.get_rpy2quat(socket_fd, rpy_in, quat)

if ret == 0:

    print("输入欧拉角 [rad]: " + str(list(rpy_in)))

    print("中间四元数 [x,y,z,w]: " + str(list(quat)))

ret = tl.get_quat2rpy(socket_fd, quat, rpy_out)

if ret == 0:

    print("还原欧拉角 [rad]: " + str(list(rpy_out)))

else:

    print(f"坐标转换失败，错误码：{ret}")
```

### 4.16.3 get_rpy2quat - 欧拉角 转 四元数

**方法**：get_rpy2quat(SOCKETFD socketFd, std::vector\<double\> rpy_vector, std::vector\<double\>& quat_res);

**功能介绍**：按Rx-Ry-Rz 机体轴旋转顺序，将 RPY 欧拉角转换为标准四元数（x, y, z, w）；调用前必须完成机械臂 Socket 通信连接，否则接口执行失败。

**参数**：

-   socketFd：已连接的句柄。

-   quat_vector：被转换的欧拉角。

-   rpy_res ：接收四元素的结果。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 1a. 欧拉角 → 四元数 → 欧拉角（正反验证）

print("--- 1a. RPY ↔ 四元数 正反验证 ---")

rpy_in = [0.2, 0.3, 0.5]  # rad

quat = VectorDouble()

rpy_out = VectorDouble()

ret = get_rpy2quat(sock, rpy_in, quat)

print("get_rpy2quat (RPY→四元数)", ret)

if ret != SUCCESS:

    sys.exit(-1)

print_vector("  输入欧拉角 [rad]", rpy_in)

print_vector("  中间四元数 [x, y, z, w]", quat)

ret = get_quat2rpy(sock, quat, rpy_out)

print("get_quat2rpy (四元数→RPY)", ret)

if ret != SUCCESS:

    sys.exit(-1)

print_vector("  还原欧拉角 [rad]", rpy_out)
```

### 4.16.4 get_rpy2r - 欧拉角 转 旋转矩阵

**方法**：get_rpy2r(SOCKETFD socketFd, std::vector\<double\> rpy_vector, std::vector\<double\>& r_res);

**功能介绍**：按照Rx-Ry-Rz 机体轴旋转顺序，将 RPY 欧拉角换算为 3×3 旋转矩阵；需先建立机械臂 Socket通信连接才可调用接口，矩阵存储采用行主序排布。

**参数**：

-   socketFd：已连接的句柄。

-   rpy_vector：被转换的欧拉角。

-   r_res：接收旋转矩阵的结果。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 1b. 欧拉角 → 旋转矩阵

print("\\n--- 1b. get_rpy2r: 欧拉角转旋转矩阵 ---")

rpy = [0.0, 0.0, math.pi / 2]  # rad

rot_mat = VectorDouble()

ret = get_rpy2r(sock, rpy, rot_mat)

print("get_rpy2r", ret)

print_vector("输入欧拉角 [rad]", rpy)

if ret == SUCCESS:

    print_matrix("输出旋转矩阵 (3x3, 行主序, 无量纲)", rot_mat, 3, 3)
```

### 4.16.5 get_tr2r - 位姿 转 旋转矩阵

**方法**：get_tr2r(SOCKETFD socketFd, std::vector\<double\> tr_matrix, std::vector\<double\>& r_res);

**功能介绍**：从标准 4×4 齐次位姿（TR）矩阵中剥离提取左上角 3×3 旋转子矩阵；调用前必须建立机械臂 Socket 通信连接，位姿平移分量单位为 mm，矩阵整体采用行主序存储。

**参数**：

-   socketFd：已连接的句柄。

-   tr_matrix:被转换的位姿矩阵。

-   r_res:接收旋转矩阵的结果。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ============================================================

# 2. 位姿矩阵 ↔ 旋转矩阵 --- 正反验证

# ============================================================

# 单位说明:

# 旋转矩阵 R (3×3) --- 无量纲

# 平移向量 T [Tx,Ty,Tz] --- 毫米 mm

# 位姿矩阵 TR (4×4) --- R 部分无量纲，T 部分单位 mm

# 位姿矩阵 (行主序 16 元素):

# [Rxx Rxy Rxz Tx] 第 0 行

# [Ryx Ryy Ryz Ty] 第 1 行

# [Rzx Rzy Rzz Tz] 第 2 行

# [ 0 0 0 1] 第 3 行

print_separator("位姿矩阵 ↔ 旋转矩阵")

# 2a. TR → R → TR（正反验证）

print("--- 2a. TR ↔ R 正反验证 ---")

# 构造一个绕 Z 转 90°、平移 (100, 200, 300) mm 的位姿矩阵

cos90 = math.cos(math.pi / 2)

sin90 = math.sin(math.pi / 2)

tr_in = [

cos90, -sin90, 0.0, 100.0,

sin90, cos90, 0.0, 200.0,

0.0, 0.0, 1.0, 300.0,

0.0, 0.0, 0.0, 1.0

]

R = VectorDouble()

tr_out = VectorDouble()

ret = get_tr2r(sock, tr_in, R)

print_result("get_tr2r (TR→R)", ret)

if ret != SUCCESS:

    sys.exit(-1)

print_matrix("输入位姿矩阵 (4x4, R无量纲, T:mm)", tr_in, 4, 4)

print_matrix("中间旋转矩阵 (3x3, 无量纲)", R, 3, 3)

ret = get_r2tr(sock, R, tr_out)

print_result("get_r2tr (R→TR)", ret)

if ret != SUCCESS:

    sys.exit(-1)

print_matrix("还原位姿矩阵 (4x4, R无量纲, T:mm)", tr_out, 4, 4)

# 说明: get_tr2r 只提取旋转矩阵，平移 T 在此丢弃；

# get_r2tr 的输入不含平移，还原出的 TR 平移部分恒为 0。

# SDK 无 "R+T 构造 TR" 接口，完整位姿矩阵需由调用方自行拼装 T。

print(" 注: get_tr2r 仅输出旋转矩阵，平移 T 不参与往返；")

print(" 还原位姿矩阵的平移部分为 0，需调用方另行拼装。")

# 对比旋转部分（TR→R→TR 链路仅保证旋转信息无损）

# 注意: 行主序 4x4 中旋转块位于 0,1,2, 4,5,6, 8,9,10，

# 位置 3/7/11 是平移列，不能按连续 0..8 遍历。

if len(tr_out) >= 16 and len(tr_in) >= 16:

    rot_idx = [0, 1, 2, 4, 5, 6, 8, 9, 10]

    r_err = 0.0

    for k in rot_idx:

        r_err += abs(tr_out[k] - tr_in[k])

    print(" 旋转矩阵误差 (应接近0): " + str(r_err))
```

### 4.16.6 get_r2tr - 旋转矩阵 转 位姿矩阵

**方法**：get_r2tr(SOCKETFD socketFd, std::vector\<double\>r_matrix, std::vector\<double\>& tr_res);

**功能介绍**：将 3×3 旋转矩阵补全平移项，生成标准 4×4 齐次位姿（TR）矩阵；默认平移分量全部置 0，矩阵采用行主序存储，平移量单位为 mm，调用前需先建立机械臂 Socket通信连接。

**参数**：

-   socketFd：已连接的句柄。

-   r_matrix：被转换的旋转矩阵。

-   tr_res：接收位姿矩阵结果。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ============================================================

# 2. 位姿矩阵 ↔ 旋转矩阵 --- 正反验证

# ============================================================

# 单位说明:

#   旋转矩阵 R (3×3)     --- 无量纲

#   平移向量 T [Tx,Ty,Tz] --- 毫米 mm

#   位姿矩阵 TR (4×4)  --- R 部分无量纲，T 部分单位 mm

# 位姿矩阵 (行主序 16 元素):

#   [Rxx Rxy Rxz Tx]  第 0 行

#   [Ryx Ryy Ryz Ty]  第 1 行

#   [Rzx Rzy Rzz Tz]  第 2 行

#   [  0   0   0  1]  第 3 行

print_separator("位姿矩阵 ↔ 旋转矩阵")

# 2a. TR → R → TR（正反验证）

print("--- 2a. TR ↔ R 正反验证 ---")

# 构造一个绕 Z 转 90°、平移 (100, 200, 300) mm 的位姿矩阵

cos90 = math.cos(math.pi / 2)

sin90 = math.sin(math.pi / 2)

tr_in = [

    cos90, -sin90, 0.0, 100.0,

    sin90,  cos90, 0.0, 200.0,

    0.0,    0.0,   1.0, 300.0,

    0.0,    0.0,   0.0, 1.0

]

R = VectorDouble()

tr_out = VectorDouble()

ret = get_tr2r(sock, tr_in, R)

print_result("get_tr2r (TR→R)", ret)

if ret != SUCCESS:

    sys.exit(-1)

print_matrix("输入位姿矩阵 (4x4, R无量纲, T:mm)", tr_in, 4, 4)

print_matrix("中间旋转矩阵 (3x3, 无量纲)", R, 3, 3)

ret = get_r2tr(sock, R, tr_out)

print_result("get_r2tr (R→TR)", ret)

if ret != SUCCESS:

    sys.exit(-1)

print_matrix("还原位姿矩阵 (4x4, R无量纲, T:mm)", tr_out, 4, 4)

# 说明: get_tr2r 只提取旋转矩阵，平移 T 在此丢弃；

# get_r2tr 的输入不含平移，还原出的 TR 平移部分恒为 0。

# SDK 无 "R+T 构造 TR" 接口，完整位姿矩阵需由调用方自行拼装 T。

print("  注: get_tr2r 仅输出旋转矩阵，平移 T 不参与往返；")

print("      还原位姿矩阵的平移部分为 0，需调用方另行拼装。")

# 对比旋转部分（TR→R→TR 链路仅保证旋转信息无损）

# 注意: 行主序 4x4 中旋转块位于 0,1,2, 4,5,6, 8,9,10，

#       位置 3/7/11 是平移列，不能按连续 0..8 遍历。

if len(tr_out) >= 16 and len(tr_in) >= 16:

    rot_idx = [0, 1, 2, 4, 5, 6, 8, 9, 10]

    r_err = 0.0

    for k in rot_idx:

        r_err += abs(tr_out[k] - tr_in[k])

    print("  旋转矩阵误差 (应接近0): " + str(r_err))
```

### 4.16.7 get_forward_kinematics - 正运动学解算

**方法**：get_forward_kinematics(SOCKETFD socketFd, Coord frame, VectorDouble joints, VectorDouble pose);

**功能描述**：将关节角解算为指定位姿坐标系下的 TCP 位姿。接口仅做纯数学数值运算，不会驱动机械臂运动、不会触发伺服下电。BASE / USER 由控制器解算；TOOL 由 SDK 在基坐标系结果上做工具坐标系变换（工具原点即 TCP，TCP 在自身工具坐标系下恒为原点位姿）。

**参数**：

-   socketFd：已连接的句柄。

-   frame：输出位姿所在坐标系，Coord 枚举（BASE / TOOL / USER），不支持 JOINT（传入返回 PARAM_ERR）。

-   joints：输入关节角，6 或 7 元素 VectorDouble（度；7 元素时第 7 位为外部轴，6 轴机器人补 0；6 元素视为无外部轴）。

-   pose：输出，位姿 7 元素 [X, Y, Z, RX, RY, RZ]（位移 mm + 姿态 rad，第 7 位为外部轴透传）；预建 VectorDouble 传入回写。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```python
joint_pos = VectorDouble([0, 0, 0, 0, 0, 0, 0])  # 关节角度 [°]
pose = VectorDouble()
ret = get_forward_kinematics(sock, Coord.BASE, joint_pos, pose)
if ret != SUCCESS:
    print("[ERROR] 正解失败，错误码: " + str(ret))
else:
    print("[信息] TCP 位姿: X=" + str(pose[0]) + " Y=" + str(pose[1]) + " Z=" + str(pose[2]) + " (mm)")
```

### 4.16.8 get_inverse_kinematics - 逆运动学解算
**方法**：get_inverse_kinematics(SOCKETFD socketFd, Coord frame, VectorDouble pose, VectorDouble joints, int form = 0, const std::vector\<double\>& reference_pos = {});

**功能描述**：将指定位姿坐标系下的目标位姿逆解为关节角。接口仅做纯数学数值运算，不会驱动机械臂运动、不会触发伺服下电。BASE / USER 由控制器解算；TOOL 输入位姿锚定在调用时刻的当前工具坐标系（工具系随机械臂运动，SDK 取当前 TCP 位姿构造工具系变换后交控制器逆解）。逆解结果反映在返回值。

**参数**：

-   socketFd：已连接的句柄。

-   frame：输入位姿所在坐标系，Coord 枚举（BASE / TOOL / USER），不支持 JOINT（传入返回 PARAM_ERR）。

-   pose：输入位姿，6 或 7 元素 [X, Y, Z, RX, RY, RZ]（位移 mm + 姿态 rad；7 元素时第 7 位为外部轴透传，6 元素视为无外部轴）。

-   joints：输出，关节角 7 元素（度）；预建 VectorDouble 传入回写。

-   form：形态（默认 0）。

-   reference_pos：参考点（默认空，逆解优先选择离参考点最近的形态）。

**返回值**：

-   0：成功。

-   非0：失败（含逆解失败）。

**使用示例**：
```python
# 工具坐标系下沿工具 Z 方向前进 50mm 的目标点逆解
target_tool = VectorDouble([0, 0, 50, 0, 0, 0, 0])  # 工具坐标系下 [mm, rad]
target_joints = VectorDouble()
ret = get_inverse_kinematics(sock, Coord.TOOL, target_tool, target_joints)
if ret != SUCCESS:
    print("[ERROR] 逆解失败，错误码: " + str(ret))
```

### 4.16.9 convert_cartesian_coord - 笛卡尔坐标系间转换

**方法**：convert_cartesian_coord(SOCKETFD socketFd, Coord from_coord, VectorDouble pos, Coord to, VectorDouble out);

**功能描述**：在基坐标、工具、用户坐标系之间直接转换位姿，不经关节解算。接口仅做纯数学数值运算，不会驱动机械臂运动、不会触发伺服下电。工具坐标系参与的转换由 SDK 本地经基坐标系枢纽完成（锚定调用时刻的当前工具坐标系）；基坐标与用户坐标间转换由控制器解算；同坐标系输入原样返回。

**参数**：

-   socketFd：已连接的句柄。

-   from_coord：输入位姿所在坐标系，Coord 枚举（BASE / TOOL / USER），不支持 JOINT（传入返回 PARAM_ERR）。

-   pos：输入位姿，6 或 7 元素 [X, Y, Z, RX, RY, RZ]（位移 mm + 姿态 rad；7 元素时第 7 位为外部轴透传，6 元素视为无外部轴）。

-   to：输出位姿所在坐标系，Coord 枚举（BASE / TOOL / USER），不支持 JOINT（传入返回 PARAM_ERR）。

-   out：输出，位姿 7 元素（位移 mm + 姿态 rad，第 7 位为外部轴透传）；预建 VectorDouble 传入回写。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```python
# 基坐标系位姿转换为工具坐标系表达
pose_base = VectorDouble([430.7, -41.4, 415.3, -3.13, -0.08, 0.46, 0.0])  # [mm, rad]
pose_tool = VectorDouble()
ret = convert_cartesian_coord(sock, Coord.BASE, pose_base, Coord.TOOL, pose_tool)
if ret != SUCCESS:
    print("[ERROR] 坐标系转换失败，错误码: " + str(ret))
```



### 4.16.10 本地坐标变换接口（无需连接控制器）

以下 4.16.11 ~ 4.16.18 为本组本地数学工具接口（C++ 实现位于 `include/tl_utility.h`，不再属于 `tl_interface.h`）：结果语义与 4.16.2 ~ 4.16.6 的 `get_*` 接口一致，但为**纯本地数学计算**——不依赖控制器连接、不发送报文，可在任意时刻调用（无需 socketFd）。接口**按值直接返回结果**（Python 侧为 `list`），**无 `Result` 返回值、无出参参数、无错误码**；入参可传 `list` / `tuple` / `VectorDouble`，元素个数须精确匹配，不符抛 `TypeError`；不做 NaN/Inf 校验（NaN/Inf 按浮点语义传播），调用方需要时自行校验。约定：位移单位 mm、姿态角弧度，旋转序与控制器位姿一致（`R = Rx·Ry·Rz`），矩阵行主序。本组接口仍可与控制器端 `get_*`（4.16.2 ~ 4.16.6）对照验证数学约定。此外，同一头文件 `include/tl_utility.h` 还提供角度↔弧度换算工具 `deg2rad` / `rad2deg`（见 4.16.19 / 4.16.20）：Python 侧标量入参返回 `float`，序列入参（可传 list / `VectorDouble`，元素类型 `double`）逐元素换算并返回同长度 `VectorDouble`；C++ 侧另有定长 `std::array<double, N>` 逐元素重载（元素个数编译期确定，Python 侧由序列重载覆盖，详见 C++ 版文档 6.16.19 / 6.16.20）。

### 4.16.11 quat2rpy - 四元数转欧拉角（本地实现）

**方法**：rpy = quat2rpy(quat);

**功能描述**：将四元数转换为欧拉角，纯本地计算，无需连接控制器。

**参数**：

-   quat：输入四元数，4 元素 [w, x, y, z]（w 在首位，不校验单位性）；可传 list / tuple / `VectorDouble`，元素个数须为 4，不符抛 `TypeError`。

**返回值**：

-   直接返回欧拉角，3 元素 [rx, ry, rz]（弧度），Python 侧为 `list`；无需出参。

**使用示例**：

```python
import tl_interface as tl

rpy = tl.quat2rpy([1.0, 0.0, 0.0, 0.0])          # 无需 socket，直接返回 list
print(f"rpy = {rpy}")

# 入参同样可传 VectorDouble / tuple
rpy = tl.quat2rpy(tl.VectorDouble([1.0, 0.0, 0.0, 0.0]))
```

### 4.16.12 rpy2quat - 欧拉角转四元数（本地实现）

**方法**：quat = rpy2quat(rpy);

**功能描述**：将欧拉角转换为四元数，纯本地计算，无需连接控制器。与 `quat2rpy` 互逆。

**参数**：

-   rpy：输入欧拉角，3 元素 [rx, ry, rz]（弧度）；可传 list / tuple / `VectorDouble`，元素个数须为 3，不符抛 `TypeError`。

**返回值**：

-   直接返回四元数，4 元素 [w, x, y, z]（w 在首位，保证 w ≥ 0），Python 侧为 `list`；无需出参。

**使用示例**：

```python
quat = tl.rpy2quat([0.2, 0.3, 0.5])   # rad
print(f"quat = {quat}")
```

### 4.16.13 rpy2r - 欧拉角转旋转矩阵（本地实现）

**方法**：r = rpy2r(rpy);

**功能描述**：将欧拉角转换为旋转矩阵（`R = Rx(rx)·Ry(ry)·Rz(rz)`），纯本地计算，无需连接控制器。与 `r2rpy` 互逆。

**参数**：

-   rpy：输入欧拉角，3 元素 [rx, ry, rz]（弧度）；可传 list / tuple / `VectorDouble`，元素个数须为 3，不符抛 `TypeError`。

**返回值**：

-   直接返回旋转矩阵，9 元素，行主序，Python 侧为 `list`；无需出参。

**使用示例**：

```python
rot_mat = tl.rpy2r([0.0, 0.0, 1.5707963])
print(f"R = {rot_mat}")
```

### 4.16.14 r2rpy - 旋转矩阵转欧拉角（本地实现）

**方法**：rpy = r2rpy(r_matrix);

**功能描述**：将旋转矩阵转换为欧拉角，纯本地计算，无需连接控制器。与 `rpy2r` 互逆。

**参数**：

-   r_matrix：输入旋转矩阵，9 元素，行主序；可传 list / tuple / `VectorDouble`，元素个数须为 9，不符抛 `TypeError`。

**返回值**：

-   直接返回欧拉角，3 元素 [rx, ry, rz]（弧度），Python 侧为 `list`；无需出参。

> **@note** 万向节锁（|ry| = π/2）处约定 rx/rz 的分解，仍保持旋转等价。

**使用示例**：

```python
# 绕 Z 轴旋转 90° 的旋转矩阵（行主序）
rot_mat = [0.0, -1.0, 0.0,
           1.0, 0.0, 0.0,
           0.0, 0.0, 1.0]
rpy = tl.r2rpy(rot_mat)               # 与 rpy2r 互逆
print(f"rpy = {rpy}")
```

### 4.16.15 r2tr - 旋转矩阵转位姿矩阵（本地实现）

**方法**：tr = r2tr(r_matrix);

**功能描述**：将旋转矩阵补成 4×4 位姿矩阵（平移分量置 0），纯本地计算，无需连接控制器。

**参数**：

-   r_matrix：输入旋转矩阵，9 元素，行主序；可传 list / tuple / `VectorDouble`，元素个数须为 9，不符抛 `TypeError`。

**返回值**：

-   直接返回位姿矩阵，16 元素，行主序 [R|0; 0 0 0 1]（平移分量置 0），Python 侧为 `list`；无需出参。

**使用示例**：

```python
# 绕 Z 轴旋转 90° 的旋转矩阵（行主序）
rot_mat = [0.0, -1.0, 0.0,
           1.0, 0.0, 0.0,
           0.0, 0.0, 1.0]
tr = tl.r2tr(rot_mat)
print(f"TR = {tr}")
```

### 4.16.16 tr2r - 位姿矩阵转旋转矩阵（本地实现）

**方法**：r = tr2r(tr_matrix);

**功能描述**：取位姿矩阵左上 3×3 得到旋转矩阵，纯本地计算，无需连接控制器。

**参数**：

-   tr_matrix：输入位姿矩阵，16 元素，行主序 [R|t; 0 0 0 1]；可传 list / tuple / `VectorDouble`，元素个数须为 16，不符抛 `TypeError`。

**返回值**：

-   直接返回旋转矩阵，9 元素，行主序，Python 侧为 `list`；无需出参。

**使用示例**：

```python
pose = [430.7, -41.4, 415.3, -3.13, -0.08, 0.46]   # [mm, rad]
tr_mat = tl.pose2tr(pose)
rot = tl.tr2r(tr_mat)
print(f"R = {rot}")
```

### 4.16.17 pose2tr - 位姿转齐次变换矩阵（本地实现）

**方法**：tr = pose2tr(pose);

**功能描述**：将位姿（位移 + 欧拉角）转换为齐次变换矩阵，纯本地计算，无需连接控制器。与 `tr2pose` 互逆。

**参数**：

-   pose：输入位姿，6 元素 [x, y, z, rx, ry, rz]（位移 mm + 欧拉角弧度）；可传 list / tuple / `VectorDouble`，元素个数须为 6，不符抛 `TypeError`。

**返回值**：

-   直接返回齐次变换矩阵，16 元素，行主序 [R|t; 0 0 0 1]，Python 侧为 `list`；无需出参。

**使用示例**：

```python
tr_mat = tl.pose2tr([430.7, -41.4, 415.3, -3.13, -0.08, 0.46])   # [mm, rad]
print(f"TR = {tr_mat}")
```

### 4.16.18 tr2pose - 齐次变换矩阵转位姿（本地实现）

**方法**：pose = tr2pose(tr_matrix);

**功能描述**：将齐次变换矩阵转换为位姿（平移 + 欧拉角），纯本地计算，无需连接控制器。与 `pose2tr` 互逆。

**参数**：

-   tr_matrix：输入齐次变换矩阵，16 元素，行主序 [R|t; 0 0 0 1]；可传 list / tuple / `VectorDouble`，元素个数须为 16，不符抛 `TypeError`。

**返回值**：

-   直接返回位姿，6 元素 [x, y, z, rx, ry, rz]（平移 mm + 欧拉角弧度），Python 侧为 `list`；无需出参。

> **@note** 万向节锁约定同 `r2rpy`。

**使用示例**：

```python
tr_mat = tl.pose2tr([430.7, -41.4, 415.3, -3.13, -0.08, 0.46])   # [mm, rad]
pose = tl.tr2pose(tr_mat)             # 与 pose2tr 互逆
print(f"pose = {pose}")
```

### 4.16.19 deg2rad - 角度转弧度

**方法**：rad = deg2rad(deg);（标量）/ rad_vec = deg2rad(deg_vec);（序列）

**功能描述**：将角度换算为弧度，纯本地计算，无需连接控制器（C++ 实现位于 `include/tl_utility.h`）。与 `rad2deg` 互为逆换算。本接口只做单位换算、不改变姿态表示（欧拉角进、欧拉角出），也不涉及坐标系之间的变换。标量版为纯算术 `constexpr` 实现（C++ 侧可在编译期求值）；序列版逐元素换算并返回新容器。

**参数**：

-   deg：标量版为角度（度），单个 float；序列版为角度序列（如欧拉角 `[rx, ry, rz]`、关节角），可传 list / `VectorDouble`（元素按数值转换，长度不限）。元组不受支持，与 SDK 其余 `std::vector` 入参一致。

**返回值**：

-   标量版直接返回弧度（float），与标准库 `math.radians` 逐位一致；序列版直接返回同长度 `VectorDouble`（弧度）；无 `Result` 返回值、无出参参数、无错误码。

> **@note** 序列版**逐元素**换算，仅适用于纯角度数据。混合单位的位姿（如 `[x, y, z, rx, ry, rz]`）**不可**整体换算——位移分量不应换算，请只对角度分量调用标量版（见下方示例）。

**使用示例**：

```python
import tl_interface as tl

# 标量：180° -> π rad（与 math.radians 逐位一致）
print(tl.deg2rad(180.0))

# 序列：控制器查询到的关节角（度）整体换算为弧度
joints_rad = tl.deg2rad([0.0, -20.0, 30.5, -0.125, 89.99, -180.0, 0.0])
print(list(joints_rad))

# 混合单位位姿 [mm, 度]：只换算角度分量
pose = [430.7, -41.4, 415.3, -179.4, -4.6, 26.4]
pose[3:] = list(tl.deg2rad(pose[3:]))
print(pose)
```

### 4.16.20 rad2deg - 弧度转角度

**方法**：deg = rad2deg(rad);（标量）/ deg_vec = rad2deg(rad_vec);（序列）

**功能描述**：将弧度换算为角度，纯本地计算，无需连接控制器（C++ 实现位于 `include/tl_utility.h`）。与 `deg2rad` 互为逆换算。只做单位换算、不改变姿态表示，也不涉及坐标系之间的变换；标量版为纯算术 `constexpr` 实现，序列版逐元素换算并返回新容器。

**参数**：

-   rad：标量版为弧度，单个 float；序列版为弧度序列，可传 list / `VectorDouble`（元素按数值转换，长度不限）。元组不受支持，与 SDK 其余 `std::vector` 入参一致。

**返回值**：

-   标量版直接返回角度（度，float），与标准库 `math.degrees` 数值等价（允许 1 ulp 差异）；序列版直接返回同长度 `VectorDouble`（度）；无 `Result` 返回值、无出参参数、无错误码。

> **@note** 序列版**逐元素**换算，仅适用于纯角度数据；混合单位的位姿不可整体换算（位移分量不应换算）。

**使用示例**：

```python
import tl_interface as tl

# 标量：π rad -> 180°
print(tl.rad2deg(3.141592653589793))

# 序列：把弧度表示的欧拉角换算成度显示
rpy_deg = tl.rad2deg([0.0, 0.0, 1.5707963267948966])
print(list(rpy_deg))
```

## 4.17 modbus通信接口

**头文件：include/tl_interface.h**

### 4.17.1 modbus_set_master_parameter - 设置 Modbus RTU 主站参数

**方法**：modbus_set_master_parameter(SOCKETFD socketFd, int id, const ModbusMasterParameter& param);

**功能描述**：配置 Modbus RTU 或 TCP主站参数。此接口用于设置通信协议栈参数。

**参数**：

-   socketFd：已连接的句柄。

-   master_id：主站 ID（0\~8）。

-   param：ModbusMasterParameter 结构体，包含 type（\"RTU\" 或\"TCP\"），startAddress，以及嵌套的 RTU 或 TCP 子结构。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 2.1 设置 RTU 主站参数

param_rtu = ModbusMasterParameter()

param_rtu.type = "RTU"

param_rtu.startAddress = True

param_rtu.RTU.slaveId = 2             # 灵巧手从站 ID

param_rtu.RTU.port = 1                # 控制器串口号（根据接线修改）

param_rtu.RTU.baudrate = 115200       # 波特率

param_rtu.RTU.checkBit = "None"

param_rtu.RTU.dataBit = 8

param_rtu.RTU.stopBit = 1

ret = modbus_set_master_parameter(sock, 1, param_rtu)

print_result("modbus_set_master_parameter (id=1, RTU slaveId=2)", ret)

if ret != SUCCESS:

    disconnect_robot(sock)

    return -1

print("  从站ID: %d（灵巧手）" % param_rtu.RTU.slaveId)
```

### 4.17.2 modbus_open_master - 打开 Modbus 主站

**方法**：modbus_open_master(SOCKETFD socketFd, int id);

**功能描述**：激活指定的 Modbus 主站通道，开始总线通信。

**参数**：

-   socketFd：已连接的句柄。

-   master_id：主站 ID（0\~8）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：在打开前先配置Modbus RTU 参数

```python
# 2.2 打开 Modbus 主站

ret = modbus_open_master(sock, 1)

print_result("modbus_open_master (id=1)", ret)

if ret != SUCCESS:

    disconnect_robot(sock)

    return -1

time.sleep(0.5)
```

### 4.17.3 modbus_write_multiple_holding_registers - 写多个保持寄存器

**方法**：modbus_write_multiple_holding_registers(SOCKETFD socketFd, int id, int address, const std::vector\<int\>& data);

**参数**：

-   socketFd：已连接的句柄。

-   master_id：主站 ID（0\~8）。

-   address：寄存器起始地址。

-   data：待写入的数据列表。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 功能码 10H: 写多个保持寄存器（id=0, 起始地址 10）

write_data = tl.VectorInt([100, 200, 300])

ret = tl.modbus_write_multiple_holding_registers(socket_fd, 0, 10, write_data)

if ret == 0:

    print("  写入数据: " + str(list(write_data)))

else:

    print(f"写多个保持寄存器失败，错误码：{ret}")
```

### 4.17.4 modbus_read_holding_registers - Modbus RTU 读取多个保持寄存器

**方法**：modbus_read_holding_registers(SOCKETFD socketFd, int id, int address, int quantity, std::vector\<int\>& data);

**功能描述**：使用功能码03读取保持寄存器。

**参数**：

-   socketFd：已连接的句柄。

-   id：主站 ID（0\~8）。

-   address：寄存器起始地址。

-   quantity: 要读取的寄存器个数。

-   data: 读取到的数据（输出向量）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print_separator("TCP --- 03H 读保持寄存器")

read_data = VectorInt()

ret = modbus_read_holding_registers(sock, 0, 0, 3, read_data)

print_result("modbus_read_holding_registers (addr=0, qty=3)", ret)

if ret == SUCCESS:

    print("  保持寄存器[0\~2]: ", end="")

    for i in range(len(read_data)):

        print("%d" % read_data[i], end=" ")

    print()

    if len(read_data) > 0 and read_data[0] == 5678:

        print("  [验证] 06H 写入与 03H 读取一致")
```

### 4.17.5 modbus_write_signal_coil_status - Modbus RTU协议写线圈

**方法**：modbus_write_signal_coil_status(SOCKETFD socketFd, int id, int address, int data);

**功能描述**：基于 Modbus RTU协议向指定从站通道写入单路线圈状态，通过寄存器地址与写入数值完成数字量输出点位控制。

**参数**：

-   socketFd：已连接的句柄。

-   id：主站通道编号（0\~8）。

-   address：起始寄存器地址。

-   data：写入的参数

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print_separator("TCP --- 05H 写单线圈")

ret = modbus_write_signal_coil_status(sock, 0, 0, 0xFF00)

print_result("modbus_write_signal_coil_status (addr=0, ON)", ret)

time.sleep(0.2)
```

### 4.17.6 modbus_write_signal_holding_registers - Modbus RTU协议写保持寄存器

**方法**：modbus_write_signal_holding_registers(SOCKETFD socketFd, int id, int address, int data);

**功能描述**： 通过 Modbus RTU总线协议，对指定通讯通道的保持寄存器地址写入单个寄存器数值。

**参数**：

-   socketFd：已连接的句柄。

-   id：主站通道编号（0\~8）。

-   address：起始寄存器地址。

-   data：写入的参数

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print_separator("Modbus-RTU --- 06H 写单寄存器")

ret = modbus_write_signal_holding_registers(sock, 0, 0, 5678)

print_result("modbus_write_signal_holding_registers (addr=0, val=5678)", ret)
```

### 4.17.7 modbus_read_coil_status - Modbus读线圈状态

**方法**：modbus_read_coil_status(SOCKETFD socketFd, int id, int address, int quantity, std::vector\<int\>& data);

**功能描述**： 通过 Modbus RTU总线协议功能码01H读取线圈（离散输出）状态；每个线圈返回 0 (断开) /1 (闭合)。

**参数**：

-   socketFd：已连接的句柄。

-   id：主站通道编号（0\~8）。

-   address：起始线圈地址。

-   quantity：需要读取的线圈数量。

-   data：输出参数，存放读到的线圈状态，每个元素取值为 0 或 1。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print_separator("Modbus-RTU --- 01H 读线圈状态")

read_data = VectorInt()

ret = modbus_read_coil_status(sock, 0, 0, 1, read_data)

print_result("modbus_read_coil_status (addr=0, qty=1)", ret)

if ret == SUCCESS and len(read_data) > 0:

    print("  线圈[0] = %d" % read_data[0])
```

### 4.17.8 modbus_read_input_status - Modbus读取输入状态

**方法**：modbus_read_input_status(SOCKETFD socketFd, int id, int address, int quantity, std::vector\<int\>& data);

**功能描述**： 通过 Modbus RTU 总线协议，功能码02H，读取离散输入（输入状态），每个点位为比特位，取值0/1；离散输入为从站侧只读点位，不可写入。

**参数**：

-   socketFd：已连接的句柄。

-   id：主站通道编号（0\~8）。

-   address：起始离散输入地址。

-   quantity：待读取的离散输入点位数量。

-   data：输出参数，存储读到的离散输入状态，每个元素取值为 0 或 1。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print_separator("Modbus-RTU --- 02H 读输入状态")

read_data = VectorInt()

ret = modbus_read_input_status(sock, 0, 0, 4, read_data)

print_result("modbus_read_input_status (addr=0, qty=4)", ret)

if ret == SUCCESS:

    print("  输入状态: ", end="")

    for i in range(len(read_data)):

        print("%d" % read_data[i], end=" ")

    print()
```

### 4.17.9 modbus_read_input_registers - Modbus 读输入寄存器

**方法**：modbus_read_input_registers(SOCKETFD socketFd, int id, int address, int quantity, std::vector\<int\>& data);

**功能描述**： 通过 Modbus RTU 总线协议，功能码04H，读取从站的输入寄存器。输入寄存器为从站只读 16位寄存器，常用于采集传感器、模拟量等外部数据。

**参数**：

-   socketFd：已连接的句柄。

-   id：主站通道编号（0\~8）。

-   address：输入寄存器的起始地址。

-   quantity：待读取的输入寄存器数量。

-   data：输出参数。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print_separator("Modbus-RTU --- 04H 读输入寄存器")

read_data = VectorInt()

ret = modbus_read_input_registers(sock, 0, 0, 3, read_data)

print_result("modbus_read_input_registers (addr=0, qty=3)", ret)

if ret == SUCCESS:

    print("  输入寄存器: ", end="")

    for i in range(len(read_data)):

        print("%d" % read_data[i], end=" ")

    print()
```

## 4.18 队列运动接口

**头文件：include/tl_interface.h**

### 4.18.1 queue_motion_set_status - 打开/关闭队列运动模式

**方法**：queue_motion_set_status(SOCKETFD socketFd, bool status);

**功能描述**：打开或关闭控制器的队列运动模式。无论打开还是关闭，都会清空远端控制器已存储的队列。打开队列模式（status=True）时控制器会先执行伺服下电再上电；关闭队列模式（status=False）退出后控制器会执行伺服下电，后续如需继续运动需重新执行上电流程。

**参数**：

-   socketFd：已连接的句柄。

-   status：bool 型，True 打开，False 关闭。

**注意**：打开队列会执行上电操作，打开队列成功后需延时 2s 等待相关状态就绪，否则有可能会导致运动时猛冲。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import time

# 1. 打开队列运动模式（会清空远端队列）

ret = queue_motion_set_status(sock, True)

print_result("queue_motion_set_status(true)", ret)

if ret != SUCCESS:

    return False

# 打开队列会执行上电，需延时 2s 等待相关状态就绪，否则有可能会导致运动时猛冲

time.sleep(2)
```

### 4.18.2 queue_motion_push_back_moveJ队列运动模式的本地队列最后插入一条moveJ运动

**方法**：queue_motion_push_back_moveJ(SOCKETFD socketFd, MoveCmd moveCmd);

**功能描述**：向本地队列尾部添加一条关节运动指令。

**参数**：

-   socketFd：已连接的句柄。

-   moveCmd：结构体。

-   targetPosValue 目标点坐标 长度14（前 7 位本体，后 7 位外部轴）。

-   velocity 速度百分比，范围(1,100\]，单位 %（MoveJ；MoveL / MoveC / MoveS 为末端线速度 mm/s）。

-   acc，dec 加速度/减速度，参数范围(1,100\]，单位 %。

-   pl 多条轨迹之间平滑参数 参数范围\[0,5\]。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# ============================================================

# MoveCmd 构建函数

# ============================================================

# @brief 构建 MoveCmd（关节坐标模式）

# @param joints 6 个关节角度值，单位 °（度），顺序 [J1, J2, J3, J4, J5, J6]

# @param vel 百分比 % (1,100]，最大关节速度的百分比，实际受全局速度限制

# @param acc 百分比 % (1,100]

# @param dec 百分比 % (1,100]

# @param pl 平滑参数 [0,5]

# @note 实际速度还受控制器全局速度档位限制

def make_movej_cmd(joints, vel=30, acc=50, dec=50, pl=0):

    cmd = MoveCmd()

    cmd.coord = 0 # 关节坐标系

    cmd.velocity = vel

    cmd.acc = acc

    cmd.dec = dec

    cmd.pl = pl

    # 填充 targetPosValue（前7位为关节值，后7位为外部轴，补零到14位）

    # 注意: 需要 VectorDouble 类型，不能用 Python list 直接赋值

    target = VectorDouble()

    for i in range(14):

        target.append(joints[i] if i < len(joints) else 0.0)

    cmd.targetPosValue = target

    return cmd

r = queue_motion_push_back_moveJ(sock, make_movej_cmd([0, 20, 0, 0, 0, 0], 30))

print(" push_back_moveJ: J1=0°, J2=20°")

print_result("push_back_moveJ", r)

if r != SUCCESS:

    return False
```

### 4.18.3 queue_motion_push_back_moveL队列运动模式的本地队列最后插入一条move L运动

**方法**：queue_motion_push_back_moveL(SOCKETFD socketFd, MoveCmd moveCmd);

**功能描述**：向本地队列尾部添加一条直线运动指令。

**参数**：

-   socketFd：已连接的句柄。

-   moveCmd：结构体。

-   targetPos 目标点坐标 长度7位。

-   velocity 参数范围(1,1000\] mm/s。

-   acc，dec 参数范围(1,100\]。

-   pl 多条轨迹之间平滑参数 参数范围\[0,5\]。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# @brief 构建 MoveCmd（直角坐标模式）

# @param pose 位姿 [X, Y, Z, Rx, Ry, Rz]，位置单位 mm，姿态单位 °

# @param vel 末端线速度 mm/s (1,1000]（注意与 MoveJ 的百分比 % 不同）

# @param acc 百分比 % (1,100]

# @param dec 百分比 % (1,100]

# @param pl 平滑参数 [0,5]

# @note 实际速度还受控制器全局速度档位限制

def make_movel_cmd(pose, vel=100, acc=50, dec=50, pl=0):

    cmd = MoveCmd()

    cmd.coord = 1 # 直角坐标系，可切换到 2：工具坐标系，3：用户坐标系

    cmd.velocity = vel

    cmd.acc = acc

    cmd.dec = dec

    cmd.pl = pl

    # 填充 targetPosValue（前7位为位姿值，后7位为外部轴，补零到14位）

    target = VectorDouble()

    for i in range(14):

        target.append(pose[i] if i < len(pose) else 0.0)

    cmd.targetPosValue = target

    return cmd

r = queue_motion_push_back_moveL(sock, make_movel_cmd([400, 100, 300, 3.141, 0, 0], 30))

print("  push_back_moveL:  X=400, Y=100, Z=300")

print_result("push_back_moveL", r)

if r != SUCCESS:

    return False
```

### 4.18.4 queue_motion_push_back_moveC - 队列运动本地队列末尾插入一条 MoveC 运动

**方法**：queue_motion_push_back_moveC(socketFd, moveCmd);

**功能描述**：队列运动模式的本地队列最后插入一条 MoveC 运动。

**参数**：

-   socketFd：已连接的句柄。

-   moveCmd：MoveCmd 结构体（targetPosValue 目标点坐标长度 7 位；velocity 参数范围 (1,1000] mm/s；acc、dec 参数范围 (1,100]；pl 平滑参数 [0,5]）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

cmd = MoveCmd()

cmd.coord = 1

cmd.velocity = 100

cmd.targetPosValue = VectorDouble([100.0, 0.0, 200.0, 0.0, 0.0, 0.0, 0.0])

ret = tl.queue_motion_push_back_moveC(socket_fd, cmd)
```

### 4.18.5 queue_motion_push_back_moveS - 队列运动本地队列末尾插入一条 MoveS 运动

**方法**：queue_motion_push_back_moveS(socketFd, moveCmd);

**功能描述**：队列运动模式的本地队列最后插入一条 MoveS 运动。

**参数**：

-   socketFd：已连接的句柄。

-   moveCmd：MoveCmd 结构体（同 MoveC）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

cmd = MoveCmd()

cmd.coord = 1

cmd.velocity = 100

cmd.targetPosValue = VectorDouble([100.0, 0.0, 200.0, 0.0, 0.0, 0.0, 0.0])

ret = tl.queue_motion_push_back_moveS(socket_fd, cmd)
```

### 4.18.6 queue_motion_send_to_controller - 将本地队列的前size个数据发送到控制器

**方法**：queue_motion_send_to_controller(SOCKETFD socketFd,int size,bool isContinue = false);

**功能描述**：将本地队列的前size个数据发送到控制器。

**参数**：

-   socketFd：已连接的句柄。

-   size：要发送的队列大小 size =0时将当前运动队列全部指令发送，范围\[0,31\]。

-   is_continue：是否选择继续发送，true -继续；false-不继续，继续发送时可以继续发送点位，机器人不运动；不继续时机器人接收点位后立刻运动，默认为false。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 4. 发送队列到控制器并等待执行完成

print(" [信息] 发送队列到控制器...")

ret = queue_motion_send_to_controller(sock, 0, False)

print_result("send_to_controller", ret)

if ret != SUCCESS:

    queue_motion_set_status(sock, False)

    return False

# 注意：控制器接收到队列后，将立马开始运动。调用前请先调用 queue_motion_set_status(true)。
# 是否选择继续发送：true-继续（可继续发送点位，机器人不运动）；false-不继续（机器人接收点位后立刻运动，默认 false）
```

### 4.18.7 queue_motion_get_status - 查询队列模式状态

**方法**：queue_motion_get_status(SOCKETFD socketFd, bool& status);

**功能描述**：查询控制器当前是否打开队列运动模式。

**参数**：

-   socketFd：已连接的句柄。

-   status 用来存储返回值 false-关闭 true-已打开。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

status = False

_, status = tl.queue_motion_get_status(socket_fd, status)

print("  [信息] 队列模式状态: " + ("已开启" if status else "已关闭"))
```

### 4.18.8 queue_motion_size - 查询当前运动队列的长度

**方法**：queue_motion_size(SOCKETFD socketFd, int& size);

**功能描述**：查询当前运动队列的长度。

**参数**：

-   socketFd：已连接的句柄。

-   size：返回的队列长度。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 3. 查询本地队列长度

# 注意: size 为输出参数

size = 0

ret, size = queue_motion_size(sock, size)

if ret == SUCCESS:

    print("  [信息] 本地队列长度: " + str(size) + " 条指令")
```

### 4.18.9 queue_motion_get_queuelen - 查询当前运动队列剩余的指令数量

**方法**：queue_motion_get_queuelen(SOCKETFD socketFd, int& len);

**功能描述**：查询当前运动队列剩余的指令数量。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 辅助：等待队列剩余数减少到 target_len

def wait_queue_len(sock, target_len):

    while True:

        time.sleep(0.2)

        length = -1

        _, length = queue_motion_get_queuelen(sock, length)

        if length <= target_len or length == -1:

            break
```

### 4.18.10 queue_motion_suspend - 暂停连续运动（轨迹暂停）

**方法**：queue_motion_suspend(SOCKETFD socketFd);

**功能描述**：暂停队列正在执行的连续运动轨迹，伺服维持使能锁定，调用恢复指令即可从断点继续运行。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
r = queue_motion_suspend(sock)

print("暂停 (suspend)", r)

time.sleep(2)
```

### 4.18.11 queue_motion_restart - 暂停后再次运行运动队列（继续当前轨迹运动）

**方法**：queue_motion_restart(SOCKETFD socketFd);

**功能描述**：恢复已暂停的运动队列任务，从轨迹中断断点处继续执行剩余运动路径。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
r = queue_motion_restart(sock)

print_result("恢复 (restart)", r)

print(" [信息] 等待第 1 条完成...")

wait_queue_len(sock, 3)

print(" [信息] 第 1 条完成") 
```

### 4.18.12 queue_motion_stop - 停止队列运动

**方法**：queue_motion_stop(socketFd);

**功能描述**：停止队列运动（暂停后可通过 restart 恢复）。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret = tl.queue_motion_stop(socket_fd)
```

### 4.18.13 queue_motion_stop_not_power_off - 停止连续运动保持上电状态（轨迹缓停）

**方法**：queue_motion_stop_not_power_off(SOCKETFD socketFd);

**功能描述**：对队列中待执行运动指令执行平滑缓停，伺服驱动器保持上电使能状态，可直接继续下发运动任务。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
r = queue_motion_stop_not_power_off(sock)

print("停止保持上电 (stop_not_power_off)", r)

time.sleep(1)
```

### 4.18.14 queue_motion_clear_Data - 清空本地队列数据

**方法**：queue_motion_clear_Data(socketFd);

**功能描述**：清空缓存的运动队列数据。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret = tl.queue_motion_clear_Data(socket_fd)
```

## 4.19 拖拽示教与轨迹记录回放

**头文件：include/tl_interface.h、include/tl_track.h**

### 4.19.1 set_darg_mode - 设置拖拽示教的拖拽方式

**方法**：set_darg_mode(SOCKETFD socketFd, int mode);

**功能描述**：配置机械臂拖拽示教执行模式，可选择力矩柔顺拖拽、位置锁定拖拽等不同拖动方式，适配现场不同示教操作需求。

**参数**：

-   socketFd：已连接的句柄。

-   mode：拖拽模式。推荐使用 DragMode 枚举（DragMode.NONE / DragMode.TORQUE / DragMode.POSITION）；int 旧版已废弃。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 推荐用枚举：DragMode.NONE=关闭 / DragMode.TORQUE=力矩模式 / DragMode.POSITION=位置模式

print_title("测试2: set_darg_mode(DragMode.TORQUE) 力矩模式")

ret = set_darg_mode(sock, DragMode.TORQUE)

if ret == SUCCESS:

    print_ok("set_darg_mode(DragMode.TORQUE) 力矩模式已开启")

    pass_count += 1

else:

    print_fail("set_darg_mode(DragMode.TORQUE)", ret)

    fail_count += 1
```

### 4.19.2 set_teach_type - 设置示教模式类型

**方法**：set_teach_type(SOCKETFD socketFd, int type);

**功能描述**：设置机器人本地示教操作类型，可切换为点动单轴微调模式或力矩拖拽直接拖动模式，满足点位精细校准与快速示教两种作业需求。

**参数**：

-   socketFd：已连接的句柄。

-   type ：0 点动 1 拖拽。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print_title("测试2b: set_teach_type(1) 切换到拖拽")

ret = set_teach_type(sock, 1)

if ret == SUCCESS:

    print_ok("已切换到拖拽模式")

else:

    print_fail("set_teach_type(1)", ret)
```

### 4.19.3 get_teach_type - 查询示教模式类型

**方法**：get_teach_type(SOCKETFD socketFd, int& type);

**功能描述**：查询示教模式下是何种操作类型。

**参数**：

-   socketFd：已连接的句柄。

-   type ：0 点动 1 拖拽。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 确认

teach_type = -1

ret, teach_type = get_teach_type(sock, teach_type)

if ret == SUCCESS:

    name = {0: "点动", 1: "拖拽"}.get(teach_type, "未知")

    print_ok("确认: teach_type=%d (%s)" % (teach_type, name))
```

### 4.19.4 set_current_teach_sensitivity - 设置电流环拖动示教灵敏度

**方法**：set_current_teach_sensitivity(SOCKETFD socketFd, const std::vector\<double\>& friction_offsets);

**功能描述**：用于配置拖动示教模式下各关节电流环力矩触发阈值，调节手动拖拽示教时关节柔顺度与外力感知灵敏度**。**

**参数**：

-   socketFd：已连接的句柄。

-   friction_offsets：包含6个关节电流环拖动示教灵敏度参数的向量，顺序为J1-J6，范围应在0-3之间。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

friction_offsets = tl.VectorDouble()

friction_offsets.append(1)   # J1

friction_offsets.append(1)   # J2

friction_offsets.append(1)   # J3

friction_offsets.append(1)   # J4

friction_offsets.append(1)   # J5

friction_offsets.append(1)   # J6

ret = tl.set_current_teach_sensitivity(socket_fd, friction_offsets)

if ret == 0:

    print("[INFO] 设置电流环拖动示教灵敏度成功")

else:

    print(f"[ERROR] 设置电流环拖动示教灵敏度失败，错误码: {ret}")
```

### 4.19.5 get_current_teach_sensitivity - 获取电流环拖动示教灵敏度

**方法**：get_current_teach_sensitivity(SOCKETFD socketFd,std::vector\<double\>& friction_offsets);

**功能描述**：读取拖动示教模式下各轴电流环力矩检测阈值，获取当前手动拖拽柔顺度与外力触发灵敏度配置参数。

**参数**：

-   socketFd：已连接的句柄。

-   friction_offsets：输出参数，用于接收6个关节电流环拖动示教灵敏度参数的向量，顺序为J1-J6。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

# 建立连接

socket_fd = tl.connect_robot("192.168.1.13", "6001")

friction_offsets = tl.VectorDouble()

ret = tl.get_current_teach_sensitivity(socket_fd, friction_offsets)

if ret == 0:

    print("[INFO] 各关节电流环拖动示教灵敏度: ", end="")

    for i in range(len(friction_offsets)):

        print("J" + str(i + 1) + "=" + str(friction_offsets[i]) + " ", end="")

    print("")

else:

    print(f"[ERROR] 获取电流环拖动示教灵敏度失败，错误码: {ret}")
```

### 4.19.6 get_drag_info_robot - 获取拖拽信息

**方法**：get_drag_info_robot(socketFd);

**功能描述**：获取拖拽模式信息。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   tuple：(ret, mode, port, value)，mode 拖拽模式值、port 拖拽 IO 端口号、value 拖拽 IO 值

-   0：成功

-   非 0：失败

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

ret, mode, port, value = tl.get_drag_info_robot(socket_fd)
```

### 4.19.7 get_drag_thread_is_end - 查询拖拽是否结束

**方法**：get_drag_thread_is_end(SOCKETFD socketFd, bool& endFlag);

**功能描述**：查询拖拽是否已经结束。

**参数**：

-   socketFd：已连接的句柄。

-   endFlag：拖拽结束标志位，True 结束 False 未结束。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 查询拖拽线程是否结束（绑定返回 [ret, endFlag] 列表）

ret, drag_finished = get_drag_thread_is_end(sock, False)

if ret != SUCCESS:

    print("[ERROR] 查询拖拽结束状态失败! ret = " + str(ret))

    break

if drag_finished:

    print("\\n[INFO] 检测到拖拽已结束")

    break
```

### 4.19.8 drag_trajectory_get_list - 查询拖动轨迹列表

**方法**：drag_trajectory_get_list(socketFd, trajectory_files);

**功能描述**：查询控制器中保存的全部拖动轨迹文件名（.json 与 .txt 两种格式，含后缀、不含目录），用于回放或导出前确认现有轨迹。

**参数**：

-   socketFd：已连接的句柄。

-   trajectory_files：输出参数，须传入 `VectorString` 实例（传普通 list 会进入临时副本，不会回填）；查询成功时覆盖原内容，无轨迹时为空列表。

**返回值**：

-   0：成功。

-   非 0：失败。

**注意**：需控制器固件 24.03 及以上版本支持；失败时不修改 trajectory_files。

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 查询控制器中保存的拖动轨迹文件名
trajectory_files = tl.VectorString()
ret = tl.drag_trajectory_get_list(socket_fd, trajectory_files)
if ret == tl.SUCCESS:
    if len(trajectory_files) == 0:
        print("[INFO] 控制器中暂无拖动轨迹")
    else:
        print("[INFO] 控制器中共有 %d 个拖动轨迹:" % len(trajectory_files))
        for name in trajectory_files:
            print("  - " + name)
else:
    print("[ERROR] 查询拖动轨迹列表失败，错误码: " + str(ret))
```

### 4.19.9 drag_trajectory_export - 导出拖动轨迹

**方法**：drag_trajectory_export(socketFd, directory_path);

**功能描述**：把控制器中保存的全部拖动轨迹（.json 与 .txt 两种格式）导出到本地目录并保持原文件格式，用于备份或迁移到其他控制器。

**参数**：

-   socketFd：已连接的句柄。

-   directory_path：本地保存目录，末级目录不存在时自动创建，父目录须存在。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 导出控制器中的全部拖动轨迹到本地目录
directory_path = "./drag_trajectory"
ret = tl.drag_trajectory_export(socket_fd, directory_path)
if ret == tl.SUCCESS:
    print("[INFO] 拖动轨迹已导出到 " + directory_path)
else:
    print("[ERROR] 导出拖动轨迹失败，错误码: " + str(ret))
```

### 4.19.10 drag_trajectory_import - 导入拖动轨迹

**方法**：drag_trajectory_import(socketFd, directory_path);

**功能描述**：把本地目录中的全部拖动轨迹文件导入控制器（导出文件的回灌）。

**参数**：

-   socketFd：已连接的句柄。

-   directory_path：包含 .json 或 .txt 轨迹文件的本地目录。

**注意**：控制器中存在同名轨迹时将被覆盖。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 把本地目录中的轨迹导入控制器（同名轨迹将被覆盖）
directory_path = "./drag_trajectory"
ret = tl.drag_trajectory_import(socket_fd, directory_path)
if ret == tl.SUCCESS:
    print("[INFO] 已从 " + directory_path + " 导入拖动轨迹（同名覆盖）")
else:
    print("[ERROR] 导入拖动轨迹失败，错误码: " + str(ret))
```

### 4.19.11 drag_trajectory_playback - 回放拖动轨迹

**方法**：drag_trajectory_playback(socketFd, trajectory_name, velocity);

**功能描述**：回放控制器中指定的拖动轨迹，机械臂按轨迹自动运动。

**参数**：

-   socketFd：已连接的句柄。

-   trajectory_name：控制器中的轨迹文件名，含 .json 或 .txt 后缀。

-   velocity：回放速度，范围 [1,100]。

**注意**：回放会使机械臂自动运动，请确认工作区域安全；回放需机械臂处于使能状态。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：

```python
import tl_interface as tl
import time

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 回放指定轨迹并等待执行完成
trajectory_name = "轨迹名.json"
velocity = 50   # 回放速度 [1,100]
ret = tl.drag_trajectory_playback(socket_fd, trajectory_name, velocity)
if ret == tl.SUCCESS:
    # 先等待进入运行态（命令下发到实际起跑存在延迟），再等待回到停止；
    # 每 0.5s 轮询一次、最多 120s，避免回放异常或断连时死等
    run_state = tl.RunState.STOP
    started = False
    for _ in range(240):
        time.sleep(0.5)
        ret, run_state = tl.get_robot_running_state(socket_fd, run_state)
        if ret != tl.SUCCESS:
            continue
        if not started:
            started = (run_state != tl.RunState.STOP)
        elif run_state == tl.RunState.STOP:
            print("[INFO] 轨迹回放完成")
            break
else:
    print("[ERROR] 回放拖动轨迹失败，错误码: " + str(ret))
```

### 4.19.12 drag_trajectory_delete - 删除拖动轨迹

**方法**：drag_trajectory_delete(socketFd, trajectory_name);

**功能描述**：删除控制器中指定的拖动轨迹。

**参数**：

-   socketFd：已连接的句柄。

-   trajectory_name：控制器中的轨迹文件名，含 .json 或 .txt 后缀。

**注意**：删除后不可恢复，删除前请先确认已导出备份。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：

```python
import tl_interface as tl

socket_fd = tl.connect_robot("192.168.1.13", "6001")

# 删除指定轨迹
trajectory_name = "轨迹名.json"
ret = tl.drag_trajectory_delete(socket_fd, trajectory_name)
if ret == tl.SUCCESS:
    print("[INFO] 已删除 " + trajectory_name)
else:
    print("[ERROR] 删除拖动轨迹失败，错误码: " + str(ret))
```

### 4.19.13 track_record_start - 轨迹记录开始

**方法**：track_record_start(SOCKETFD socketFd, double maxSamplingNum, double samplingInterval);

**功能描述**：启动机器人运动轨迹采集任务，配置最大采样总点数与点位采样时间间隔，用于记录拖拽示教过程中的连续运动路径。

**参数**：

-   socketFd：已连接的句柄。

-   maxSamplingNum：最大采样点数 \[200,12000\]。

-   samplingInterval：采样间隔 \[0.03,1\]。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
MAX_SAMPLES = 500

SAMPLE_INTERVAL = 1

ret = track_record_start(sock, MAX_SAMPLES, SAMPLE_INTERVAL)

if ret != SUCCESS:

    print_fail("track_record_start", ret)
```

### 4.19.14 get_track_record_status - 轨迹记录开启状态查询

**方法**：get_track_record_status(SOCKETFD socketFd, bool& recordStart);

**功能描述**：查询轨迹录制功能当前运行状态，通过出参返回轨迹记录是否处于开启采集状态。

**参数**：

-   socketFd：已连接的句柄。

-   recordStart：记录状态 true 开启 false 关闭。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
# 查询轨迹记录状态

print_title("测试1: 查询初始记录状态")

recordStart = False

ret, recordStart = get_track_record_status(sock, recordStart)

if ret == SUCCESS:

    print_ok("初始状态: %s (ret=%d)" % ("记录中" if recordStart else "未记录", ret))

else:

    print_fail("get_track_record_status", ret)
```

### 4.19.15 track_record_stop - 轨迹记录关闭

**方法**：track_record_stop(SOCKETFD socketFd);

**功能描述**：终止机器人连续运动轨迹采样录制。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
ret = track_record_stop(sock)

if ret == SUCCESS:

    print_ok("track_record_stop")

else:

    print_fail("track_record_stop", ret)
```

### 4.19.16 track_record_save - 保存拖动示教轨迹

**方法**：track_record_save(SOCKETFD socketFd, std::string trajName);

**功能描述**：将已采集完成的拖拽示教轨迹以指定名称存储至控制器，实现轨迹文件持久化留存以便后续调用回放。

**参数**：

-   socketFd：已连接的句柄。

-   trajName：保存名字。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print_title("测试5: 保存轨迹")

# 按示教器格式生成轨迹名

TRAJ_NAME = time.strftime("轨迹名-%m月%d日%H时%M分%S", time.localtime())

ret = track_record_save(sock, TRAJ_NAME)

if ret == SUCCESS:

    print_ok("轨迹已保存为: %s" % TRAJ_NAME)

else:

    print_fail("track_record_save('%s')" % TRAJ_NAME, ret)
```

### 4.19.17 track_record_playback - 轨迹回放

**方法**：track_record_playback(SOCKETFD socketFd, int vel);

**功能描述**：调用已录制完成的轨迹文件进行复现运行，可通过传入速度参数设定轨迹回放的整体运行速率。

**参数**：

-   socketFd：已连接的句柄。

-   vel：速度。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print("\\n  [用例A] 低速回放 (vel=20)")

ret = track_record_playback(sock, 20)

if ret == SUCCESS:

    print_ok("低速回放已开始，等待完成...")

    if wait_playback_done(sock, timeout=120):

        print_ok("低速回放完成")

    else:

        print("  [WARN] 低速回放等待超时")
```

### 4.19.18 track_record_delete - 轨迹清除

**方法**：track_record_delete(SOCKETFD socketFd);

**功能描述**：清空控制器内缓存的当前录制轨迹数据，释放轨迹占用存储空间。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**：

```python
print_title("测试8: 清除轨迹数据")

ret = track_record_delete(sock)

if ret == SUCCESS:

    print_ok("track_record_delete")

else:

    print_fail("track_record_ delete", ret)
```

## 4.20 本地运动学接口（无需连接控制器）

**头文件：include/tl_robot_model.h**
**相关示例代码：04-示例/py/ex_local_kinematics.py**

本地运动学在 SDK 内完成正逆解算，不经控制器往返（省去一次网络往返），适合逐点逆解密集的场合（如自行插值下发伺服）。除 `make_model` 需要已连接的控制器（仅读取参数、不下发指令）外，其余接口均为**纯本地计算**：不连接控制器、不发送报文，可在任意时刻调用。**只处理机器人基坐标系（BASE）位姿**；工具手（TCP）变换由求解器内部承担（`set_tool`），工具系 / 用户系换算仍用 `convert_cartesian_coord` / `get_origin_coord_to_target_coord`。

```text
关节角 (deg)  --kin.fk---->  位姿 [X,Y,Z(mm), A,B,C(rad)]
      ^                                 |      未设置工具手：法兰位姿
      └----------  kin.ik  <-------┘      设置工具手后：工具末端位姿
```

| 接口 | 说明 | 轴数 |
|---|---|---|
| `RobotModel6` / `RobotModel7` | 求解器：构造、模型合法性、工具手、正逆解 | 6 / 7 |
| `fk` | 正解：关节角 → 基坐标系位姿 | 6 / 7 |
| `ik` | 逆解：位姿 → 关节角（可指定 `form` 分支或臂角 ψ） | 6 / 7 |
| `ik_all` | 全解枚举：一次给出全部候选分支（≤ 8 支） | 6 / 7 |
| `arm_angle_of` | 关节角 → 臂角 ψ | 7 |
| `arm_angle_ranges` | 限位约束下的 ψ 可行区间（避障 / 规划入口） | 7 |
| `ik_arm_angle_samples` | 给定 ψ 区间采样逐点求解 | 7 |
| `make_model` | 由控制器参数构造求解器（需已连接控制器，实验性） | 6 / 7 |

外部轴（协议点位第 7 位）不参与本地解算；本地解算出的关节角为 6 / 7 元素（按求解器轴数）。

### 4.20.1 单位与约定

-   关节角与关节限位一律为**度**（deg），与关节坐标、servoJ 向量、`get_forward_kinematics` / `get_inverse_kinematics` 保持一致。

-   位姿为 6 元素 `[X, Y, Z, A, B, C]`：位移 mm、姿态角 rad，旋转序 `R = Rx(A) · Ry(B) · Rz(C)`（与本地坐标变换 `rpy2r` / `pose2tr` 等一致）。

-   DH 参数 `alpha` / `theta` 为度、`a` / `d` 为 mm（与 `get_robot_dh_param` 的 `RobotDHParam` 一致）。

-   轴数在编译期固定：只提供 `RobotModel6` / `RobotModel7` 两个类，入参序列长度须精确匹配轴数（不符抛 `TypeError`）。

-   入参关节角 / 位姿可传 list 或 tuple（`VectorDouble` 也可传，但走通用序列协议，每次调用多约 5 µs）。

-   正逆解**只返回一个状态值**：Python 侧返回 `KinematicsStatus` 枚举。返回值按模块元组约定给出「状态 + 结果」——正解 `(status, pose)`、逆解 `(status, joints)`，非成功时 pose / joints 为**空列表**。

> **⚠ 注意**：运动学的成败判断一律按 `KinematicsStatus` 比较。`from tl_interface import *` 会同时导入模块级 `SUCCESS` / `PARAM_ERR` 等常量（属 `Result`）与 `KinematicsStatus` 枚举：`status == PARAM_ERR` 不会报错但**恒为假**，须比较枚举成员本身（`import tl_interface as tl` 时写 `tl.KinematicsStatus.PARAM_ERR`，star-import 时写 `KinematicsStatus.PARAM_ERR`），或直接判 `status not in (KinematicsStatus.OK, KinematicsStatus.SINGULAR)`。

### 4.20.2 类型与常量

**JointLimit（关节限位，度）**：

-   min：下限 (deg)。

-   max：上限 (deg)，须大于 min。

**DHLink（标准 DH 连杆参数，非改进型）**：

-   a：连杆长度 a (mm)。

-   alpha：关节扭转角 alpha (deg)。

-   d：关节偏距 d (mm)。

-   theta：关节零位偏置 theta (deg)。

Python 侧两者均以空构造 + 属性赋值的方式填写：

```python
link = DHLink()
link.a, link.alpha, link.d, link.theta = 0.0, 90.0, 263.0, 0.0

limit = JointLimit()
limit.min, limit.max = -179.0, 179.0
```

**KinematicsStatus（求解状态，正逆解统一的返回值）**：

| 取值 | 含义 |
|---|---|
| OK (0) | 成功：解在限位内且非奇异邻域 |
| SINGULAR_WRIST (1) | 成功：处于腕奇异邻域（6 轴 sin(q5) 绝对值 < 1e-6；7 轴 sin(q6) 绝对值 < 1e-6），解仍有效，仅提示该位形下关节速率易放大 |
| SINGULAR_ELBOW (2) | 成功：肘部奇异（仅 IKOptions 细化路径） |
| SINGULAR_SHOULDER (3) | 成功：肩部奇异（仅 IKOptions 细化路径） |
| SINGULAR_ARM_ANGLE (4) | 成功：臂角无定义（仅 7 轴自由 ψ 路径；解仍写出） |
| BRANCH_SWITCHED (5) | 成功：PREFER_FORM 下无同支解或改取更近候选时换支写出 |
| UNREACHABLE (6) | 失败：目标位置超出可达范围（闭式分支不存在） |
| NO_SOLUTION (7) | 失败：指定 form 的分支无解 |
| LIMIT_EXCEEDED (8) | 失败：存在几何解但全部候选越界 |
| NOT_CONVERGED (9) | 失败：数值精修未收敛 |
| PARAM_ERR (-1) | 失败：入参 / 模型非法 |

> 仅 `OK`、`SINGULAR_*`、`BRANCH_SWITCHED` 表示成功并写出有效解；`UNREACHABLE` / `NO_SOLUTION` / `LIMIT_EXCEEDED` / `NOT_CONVERGED` / `PARAM_ERR` 为失败，结果为空列表/None。`BRANCH_SWITCHED` 在默认调用路径也可能返回，其余细化状态（`SINGULAR_ELBOW` / `SINGULAR_SHOULDER` / `SINGULAR_ARM_ANGLE`）仅在显式传入 opts（`form != 0`、指定有限臂角或非默认 `psi_samples`）时参与判定（仅改 `branch_policy` 不启用）。

**BranchPolicy（分支策略）**：

-   NEAREST：候选集内按参考点距离选最近；7 轴相位 2 全周网格（`psi_samples`）仅在该策略下启用。

-   PREFER_FORM：优先沿用参考关节角所属 form；无同支解时换支并返回 `BRANCH_SWITCHED`；同支解与参考点距离超过 0.25 rad 时改取更近候选（可能同支），换支时返回 `BRANCH_SWITCHED`；不做全周网格（默认）。

-   LOCK_FORM：只接受参考关节角的 form；同支无解时返回该次求解的失败状态（`NO_SOLUTION` / `LIMIT_EXCEEDED` / `UNREACHABLE` / `NOT_CONVERGED`），不写出、不换支。

**IKOptions（per-call 求解参数）**：

```python
opts = IKOptions()
opts.form = 0                          # 0 = 自动；1..8 = 指定分支
opts.arm_angle_rad = None              # 臂角 ψ (rad)，仅 7 轴有限值生效
opts.branch_policy = BranchPolicy.PREFER_FORM   # 分支策略（默认）
opts.psi_samples = 16                  # 7 轴全周兜底网格点数（仅 NEAREST 生效；0 = 不做）
```

> `BRANCH_SWITCHED` 在默认路径也可能返回；`SINGULAR_ELBOW` / `SINGULAR_SHOULDER` / `SINGULAR_ARM_ANGLE` 仅在对应字段显式非默认时启用。`form != 0` 时 `branch_policy` 不参与选支，但仍控制相位 2；`arm_angle_rad` 为有限值时是硬约束（6 轴返回 `PARAM_ERR`）。

**IKSolution（单条候选解，`ik_all` / `ik_arm_angle_samples` 出参）**：

-   q：关节角 list（deg，长度 = 轴数；6 轴为 6 项）。配置限位时取限位窗口内的等价表示，未配置限位时折到 (-π, π]，即规范代表。

-   form：形态编号（1..8，定义见 4.20.7）。

-   arm_angle_rad：该解对应的臂角 ψ (rad)；6 轴无臂角概念，恒为 `None`。

-   limit_joint：首个越限关节号（1..轴数）；-1 = 限位内。

-   status：该候选的奇异类型（`OK` / `SINGULAR_WRIST` / `SINGULAR_ELBOW` / `SINGULAR_SHOULDER` / `SINGULAR_ARM_ANGLE`）。

**ArmAngleRange（ψ 可行闭区间，rad；仅 7 轴）**：

-   lo / hi：区间下界 / 上界（ψ 按 2π 周期等价）。

-   form：该区间所属的 form（1..8）。

-   lo_reason / hi_reason：端点原因 `ArmAngleBound`。

-   lo_joint / hi_joint：仅对应端点原因为 `JOINT_LIMIT` 时有意义（绑定的关节号，1 起、即 J1..J7），否则为 -1。

**ArmAngleBound（ψ 区间端点原因）**：

-   NONE (-1)：无效占位（出参初始化用，SDK 不会返回）。

-   WRAP (0)：区间边界是 ψ 的 ±π 绕组边界，非约束造成。

-   JOINT_LIMIT (1)：某关节限位绑定该端点，关节号见 `lo_joint` / `hi_joint`。

-   SINGULAR (2)：腕奇异绑定该端点；端点处无解或无法归因时也保守记此值。

**数值上限**（定义在 C++ 头文件 `tl_robot_model.h`，Python 侧不单独暴露名称，但对应上限同样生效）：

-   全解支数上限 8：`ik_all` 一次最多给出 8 支。

-   单个 form 的 ψ 可行段数参考上限 4：非硬性约束，仅供估算条数。

-   `ik_arm_angle_samples` 的采样点数上限 65536，超出返回 `PARAM_ERR`。

### 4.20.3 RobotModel6 与 RobotModel7 - 构造与基础查询

**方法**：

```text
    RobotModel6(links)            RobotModel6(links, limits)
    RobotModel7(links)            RobotModel7(links, limits)

    RobotModel6.axes              # 类属性：轴数（编译期固定）
    kin.links                     # 只读属性：连杆参数
    kin.has_limits                # 只读属性：是否校验关节限位
    kin.is_valid()
    kin.set_tool(tool)            # 见 4.20.4
    kin.tool                      # 只读属性：当前工具手
```

**功能描述**：构造本地运动学求解器，轴数由**类名**固定（`RobotModel6` / `RobotModel7`）。传入连杆参数（标准 DH，长度 = 轴数）即完成建模；需要限位校验时再传一份同样长度的 `JointLimit` 序列（**不传 = 不校验限位**）。构造**不校验入参合法性、不抛异常**：非法模型由 `is_valid()` 报告，调用正逆解时一律返回 `PARAM_ERR`；**数组长度与实例轴数不符时直接抛 `TypeError`**（类型层面拒绝，不会传到求解器）。

**参数**：

-   links：`DHLink` 序列，长度 = 轴数。

-   limits：`JointLimit` 序列，长度 = 轴数，须每轴 min < max。

**返回值**：

-   is_valid()：True 表示模型合法（连杆参数为有限值；带限位时每轴 min < max 且限位为有限值）。

-   has_limits：True 表示逆解会做限位校验。

**使用示例**：

```python
kin6 = RobotModel6(links)                 # 6 轴：不校验限位
kin7 = RobotModel7(links7, limits7)       # 7 轴：连杆参数 + 关节限位

print(RobotModel6.axes, kin6.is_valid(), kin6.has_limits)
```

### 4.20.4 set_tool - 工具手变换（TCP 相对法兰）

**方法**：`kin.set_tool(tool)`  →  `KinematicsStatus`；`kin.tool`（只读，属性访问）

**功能描述**：设置 / 回读求解器的工具手变换。`set_tool` 入参表示**工具末端坐标系在法兰坐标系中的位姿**，6 元素 `[X, Y, Z, A, B, C]`（位移 mm、姿态角 rad）；全零 = 无工具手（恒等变换，也是构造后的默认值），此时全部接口行为与不含工具手的实现完全一致。设置后：`fk` 输出**工具末端**位姿，`ik` / `ik_all` / `ik_arm_angle_samples` / `arm_angle_ranges` 的位姿入参按**工具末端**位姿解释——内部先反解工具变换得到法兰位姿再求解，解析层只看法兰位姿，因此同一组法兰位姿下带工具手与不带工具手的解与 `form` 分支编号完全一致。`arm_angle_of` 与工具手无关。控制器侧启用工具手后 `Coord.BASE` 位姿同为工具末端位姿，与设置工具手后的本地结果可直接对表。

**参数**：

-   tool：工具手位姿，6 元素 list / tuple `[X, Y, Z, A, B, C]`（mm + rad）；全零 = 无工具手。

**返回值**：

-   KinematicsStatus.OK：成功。

-   KinematicsStatus.PARAM_ERR：入参含非有限值（此时不改写当前工具手）。

> **⚠ 线程安全**：`set_tool` 改写对象内部状态，**非线程安全**——设置一次、多次求解的用法不受影响，不要与并发的解算调用同时进行。

**使用示例**：

```python
ret = kin6.set_tool([0.0, 0.0, 120.0, 0.0, 0.0, 0.0])   # 工具沿法兰 Z 前伸 120mm
if ret != KinematicsStatus.OK:
    print("[ERROR] 工具手设置失败")

print(kin6.tool)                                        # 回读当前工具手（6 元素 list）
```

### 4.20.5 fk - 正运动学解算

**方法**：`kin.fk(joints)`  →  `(status, pose)`

**功能描述**：关节角 → 基坐标系位姿。**不校验关节限位**（正解在限位外同样有定义）；模型量级异常（连乘溢出为非有限值）时返回 `PARAM_ERR`，不外泄 `inf` / `NaN`。未设置工具手时输出法兰位姿，设置后输出工具末端位姿。

**参数**：

-   joints：关节角 (deg)，长度 = 轴数。

**返回值**：

-   status：`KinematicsStatus.OK` 成功；`KinematicsStatus.PARAM_ERR` 入参 / 模型非法。

-   pose：位姿 list，6 元素 `[X, Y, Z, A, B, C]`（mm + rad）；非成功时为**空列表**。

**使用示例**：

```python
status, pose = kin6.fk([30.0, 60.0, -30.0, 20.0, 40.0, 50.0])
if status != KinematicsStatus.OK:
    sys.exit("正解失败 (status=%s)" % status)
print("位姿: X=%.4f Y=%.4f Z=%.4f mm" % tuple(pose[:3]))
```

### 4.20.6 ik - 逆运动学解算

**方法**：`kin.ik(pose, reference_joints, options=None)`  →  `(status, joints)`

**功能描述**：基坐标系位姿 → 关节角。`options` 省略时等价于默认 `IKOptions()`：默认 `branch_policy = PREFER_FORM`，优先沿用 `reference_joints` 所属 form；无同支解时换支并返回 `BRANCH_SWITCHED`；同支解与参考点距离超过 0.25 rad 时改取更近候选（可能同支），换支时返回 `BRANCH_SWITCHED`。7 轴 S-R-S 的自运动自由度先按参考点臂角 ψ(ref) 解析选取，该支无解或解不够连续时在 ψ(ref) ± 12° 内精搜。`options.form ∈ [1,8]` 为分支编号（见 4.20.7）。

**求解路径**：6 轴标准球腕与 7 轴 S-R-S 结构使用**闭式解 + 数值精修**；闭式候选本身不受参考点远近限制（7 轴默认仍只在 ψ(ref)±12° 内精搜，全周兜底需 `BranchPolicy.NEAREST`），并能区分「位置不可达」与「候选全部越限」；结构不在闭式覆盖内时返回 `NO_SOLUTION`。

**参数**：

-   pose：目标位姿（BASE），6 元素 `[X, Y, Z, A, B, C]`（mm + rad）；工具手语义见 4.20.4。

-   reference_joints：参考关节角 (deg，长度 = 轴数)，用于自动选解与等效角归一。**第二个位置参数、无默认值（必填）**；离线一次性求解可传关节角零位。

-   options：`IKOptions` 或 `None`（默认）。字段含义见上；`form = 0` 时按 `branch_policy` 选解；`branch_policy` 还控制相位 2（仅 `NEAREST` 启用全周网格）；`arm_angle_rad` 为有限值时 7 轴按该 ψ 求解（硬约束），6 轴返回 `PARAM_ERR`。

**返回值**：

-   status：`OK` / `SINGULAR_WRIST` / `BRANCH_SWITCHED` 均为成功；`SINGULAR_ELBOW` / `SINGULAR_SHOULDER` / `SINGULAR_ARM_ANGLE` 仅在对应 `IKOptions` 字段显式非默认时作为成功返回；其余取值为失败原因；`PARAM_ERR` 表示入参 / 模型非法（模型不合法、位姿或参数含非有限值、`form` 越界、6 轴指定有限臂角等）。

-   joints：关节角 list（deg，长度 = 轴数）；非成功时为**空列表**。

**使用示例**：

```python
status, joints = kin6.ik(pose, ref)             # ref = 上一周期关节角（解连续，默认行为）
status, joints = kin6.ik(pose, [0.0] * kin6.axes)   # 离线一次性求解可传零位

opts = IKOptions()                              # 指定分支
opts.form = 2
status, joints = kin6.ik(pose, ref, opts)

lock = IKOptions()                              # 连续性模式：锁定上一周期 form
lock.branch_policy = BranchPolicy.LOCK_FORM
status, joints = kin6.ik(pose, ref, lock)

if status not in (KinematicsStatus.OK, KinematicsStatus.SINGULAR_WRIST,
                  KinematicsStatus.SINGULAR_ELBOW, KinematicsStatus.SINGULAR_SHOULDER,
                  KinematicsStatus.SINGULAR_ARM_ANGLE,
                  KinematicsStatus.BRANCH_SWITCHED):
    ...                                          # 其余取值为失败原因
```

### 4.20.7 选解与 form 分支

`form = 4*a + 2*b + c + 1`（a = 肩、b = 肘、c = 腕，各取 0/1）：

| `form` | a 肩（bit2） | b 肘（bit1） | c 腕（bit0） |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 1 |
| 3 | 0 | 1 | 0 |
| 4 | 0 | 1 | 1 |
| 5 | 1 | 0 | 0 |
| 6 | 1 | 0 | 1 |
| 7 | 1 | 1 | 0 |
| 8 | 1 | 1 | 1 |

-   **6 轴**（仅标准球腕结构）：各位的含义与控制器 `configuration` 一致——肩 = 腕心在 J1 轴线前方取 1，肘 = −90° < J3 < 90° 取 1，腕 = 五轴与小臂共线处往下翻取 1——编号可直接互相沿用。

-   **7 轴**（S-R-S 结构）：位的含义不同、为本库自定，给定臂角 ψ 时解为至多 8 个离散分支、与 8 个 `form` 一一对应，但**不等价于**控制器 `configuration`（详见 4.20.13）。

-   6 轴非标准球腕结构与 7 轴非 S-R-S 结构**不支持分支枚举**，传 `form ≠ 0` 返回 `NO_SOLUTION`。

### 4.20.8 arm_angle_of - 关节角转臂角 ψ（仅 RobotModel7）

**方法**：`kin.arm_angle_of(joints)`  →  `(status, psi)`

**功能描述**：把 7 轴冗余臂的自运动自由度参数化为**臂角 ψ**（定义见 4.20.13）。本接口是 ψ 定义的**唯一权威实现**，可用来反查数值精修后解的实际臂角。ψ 取值域 `[-π, π)`（rad，任意 2π 等价表示合法），与工具手无关。

**参数**：

-   joints：关节角 (deg)，长度 = 轴数。

**返回值**：

-   status：`OK` 成功；`NO_SOLUTION` ψ 无定义（参考平面退化、上臂与肩心-腕心连线共线，或结构不在闭式覆盖内）；`PARAM_ERR` 6 轴调用 / 模型或入参非法。

-   psi：臂角 (rad)；非 `OK` 时为 `None`。

**使用示例**：

```python
status, psi = kin7.arm_angle_of(joints7)     # 关节角 (deg) → 臂角 ψ (rad)；无定义时返回 (NO_SOLUTION, None)
```

### 4.20.9 ik_all - 逆解全解枚举

**方法**：`kin.ik_all(pose, arm_angle_rad=None, include_out_of_limit=False)`  →  `(status, sols)`

**功能描述**：一次给出该位姿下的全部分支（≤ 8 支），免去逐 `form` 循环试解。**6 轴**：写入全部存在的分支（`form` 编号定义同 `ik`），与控制器端全解一致；指定臂角时被忽略——注意与本类 `ik` 有意不同（后者对 6 轴给有限臂角返回 `PARAM_ERR`）。默认只写入限位内且收敛的解；`include_out_of_limit=True` 时越限候选也写入，以其 `limit_joint` 标明越限轴号；此时若全部写入候选均越限，聚合状态仍为 `LIMIT_EXCEEDED`，但 `sols` 非空（诊断用途）。

**参数**：

-   pose：目标位姿，6 元素 `[X, Y, Z, A, B, C]`（mm + rad）；工具手语义见 4.20.4。

-   arm_angle_rad：臂角 ψ (rad)；仅 7 轴有意义，默认 `None`（未指定按 `PARAM_ERR` 拒绝）。

-   include_out_of_limit：是否写入越限候选（默认 False）。

**返回值**：

-   status：`OK` 成功；`SINGULAR_WRIST` 成功且至少一支处于腕奇异邻域；`UNREACHABLE` / `NO_SOLUTION` / `LIMIT_EXCEEDED` / `NOT_CONVERGED` 求解失败；`PARAM_ERR` 入参 / 模型非法，或 7 轴未指定臂角。

-   sols：`IKSolution` 列表，按 `form` 升序；失败或无可解时为空列表。每条含 `form` / `q` / `arm_angle_rad` / `limit_joint` / `status`。

**使用示例**：

```python
status, sols = kin6.ik_all(pose)                 # 6 轴：一次给全（≤ 8 支）
for s in sols:
    print(s.form, s.q, s.status, s.limit_joint)

status, sols = kin7.ik_all(pose, arm_angle_rad=psi)   # 7 轴：必须给臂角
status, sols = kin6.ik_all(pose, include_out_of_limit=True)  # 连越限候选一起看
```

### 4.20.10 arm_angle_ranges - 臂角可行区间（仅 RobotModel7）

**方法**：`kin.arm_angle_ranges(pose)`  →  `(status, ranges)`

**功能描述**：**避障 / 避开限位的主入口**——给出每个 `form` 在 ψ 上的**可行闭区间集合**，按 `(form, lo)` 升序（每条自带 `form` 标签、不跨 `form` 合并）。同一 `form` 的多个可行段互不相邻；跨 ±π 的段拆成 `[lo, π]` 与 `[-π, hi]` 两条（端点原因 `WRAP`）；整圈可行（如未配置限位）时每个 `form` 给出一条 `lo = -π、hi = π` 的段（两端 `WRAP`）。要在「哪些臂角可行」上做规划时用它，再对选定 ψ 调 `ik` / `ik_all`。允许空结果（该位姿下所有 `form` 都无可行 ψ，**不是错误**）。

同一 `form` 可有**多段**：某个关节的 ψ 轨迹可能两次穿越同一限位，在可行段中间留下很窄的不可行带（实测可窄至约 0.05 rad）。实现按 ψ 全周 256 点网格扫描 + 边界二分（边界精度约 1e-4 rad），窄于网格步长（约 0.025 rad）的段可能漏检；单次耗时约 4 ms，属规划 / 离线路径（非实时），请按需缓存结果。

**参数**：

-   pose：目标位姿，6 元素 `[X, Y, Z, A, B, C]`（mm + rad）；工具手语义见 4.20.4。

**返回值**：

-   status：`OK` 成功；`UNREACHABLE` 位置不可达；`NO_SOLUTION` ψ 无定义；`PARAM_ERR` 入参 / 模型非法、或 6 轴调用。

-   ranges：`ArmAngleRange` 列表，按 `(form, lo)` 升序；失败时为空列表。

**使用示例**：

```python
status, ranges = kin7.arm_angle_ranges(pose)
for r in ranges:
    ...   # r.form / r.lo / r.hi / r.lo_reason / r.hi_reason / r.lo_joint / r.hi_joint
```

### 4.20.11 ik_arm_angle_samples - 臂角采样求解（仅 RobotModel7）

**方法**：`kin.ik_arm_angle_samples(pose, lo, hi, step)`  →  `(status, sols)`

**功能描述**：在 ψ ∈ [lo, hi] 上按 `step` 逐点求支（**离散采样，非全集**；全周即 `lo=-π, hi=π`），用于「臂角扫描 + 自己挑」的场合。每点全部支（≤ 8）都写入、不做 `form` 筛选（按 `s.form` 自行筛），按 `(ψ, form)` 升序；采样点为 `ψ_j = lo + j·step`（`j = 0 .. floor((hi − lo) / step + 1e-12)`），不额外补 `hi`（`hi` 只界定范围）。出参 `arm_angle_rad` 原样回显采样值，`lo` / `hi` 超出 `[-π, π)` 时不折叠。

**参数**：

-   pose：目标位姿，6 元素 `[X, Y, Z, A, B, C]`（mm + rad）；工具手语义见 4.20.4。

-   lo / hi：ψ 下界 / 上界 (rad)。

-   step：采样步长 (rad)，须 > 0。

**返回值**：

-   status：`OK` 成功；`SINGULAR_WRIST` 成功且至少一支处于腕奇异邻域；`UNREACHABLE` / `NO_SOLUTION` / `LIMIT_EXCEEDED` / `NOT_CONVERGED` 求解失败；`PARAM_ERR` 入参 / 模型非法、6 轴调用，或采样点数超过上限 65536。

-   sols：`IKSolution` 列表，按 `(ψ, form)` 升序；失败时为空列表。

**使用示例**：

```python
import math

status, sols = kin7.ik_arm_angle_samples(pose, -math.pi, math.pi, 0.1)
```

### 4.20.12 make_model - 由控制器参数构造求解器

**方法**：`make_model(socketFd, axes=6)`  →  `(ret, model)`

**功能描述**：一步由已连接的控制器参数构造求解器。**6 轴 / 7 轴**（`axes=6` / `axes=7`）：均读控制器 DH（`get_robot_dh_param`，1–7 段，取前 `axes` 段）并逐轴读关节限位（`get_robot_joint_param`，J1..Jaxes）。控制器须已完成 DH 与限位标定；回读的 DH 出现退化段（中间段 a、d 均为零且 alpha 为 0 或 180；末段 a、alpha、d 全零）时返回 `PARAM_ERR`，不产生可用模型。

**参数**：

-   socketFd：已连接的控制器套接字（6001 端口）。

-   axes：轴数，仅接受 6 / 7，其余抛 `ValueError`；默认 6。

**返回值**：

-   ret：0（SUCCESS）成功；-1（RECEIVE_FAILED）读取失败；-2（DISCONNECT）未连接；-3（PARAM_ERR）参数错误（机型不符、DH / 限位非法）。

-   model：构造出的求解器（`RobotModel6` / `RobotModel7`）；失败时为 `None`。

> **⚠️ 实验性接口**：`make_model` 读参构造为实验性接口（6 轴 / 7 轴均适用），接口与行为可能随版本调整，生产环境使用前请充分验证。

**使用示例**：

```python
ret, kin = make_model(fd)                  # 6 轴：读控制器 DH + 逐轴关节限位（J1..J6）
ret, kin7 = make_model(fd, axes=7)         # 7 轴：读控制器 DH（1~7 段）+ 逐轴关节限位（J1~J7）
if ret != SUCCESS:
    ...                                    # 失败时 kin / kin7 为 None
```

### 4.20.13 7 轴臂角与形态详述

7 轴 S-R-S 冗余臂对同一目标位姿有无穷多解（自运动自由度）。臂角 ψ 把这个自由度参数化：**给定 ψ，逆解退化为至多 8 个离散分支**，与 `form ∈ [1,8]` 一一对应；需要「按指定臂角求解」「枚举同一臂角上的全部分支」「沿臂角避障 / 避开限位」时用它。

**ψ 的定义**（`arm_angle_of`，仅 7 轴）：记肩心 `S`、腕心 `W`、`û = normalize(W − S)`；参考向量取基坐标系 z 轴，正交基 `n1 = normalize(e_z − (e_z·û)·û)`、`n2 = û × n1`；`ψ = atan2(z2⊥·n2, z2⊥·n1)`，其中 `z2` 为肩部第 2 连杆坐标系的 z 轴（即实际上臂方向）、`z2⊥` 为其在 `û` 垂面内的分量。`ψ = 0` 表示上臂落在「`û` 与 z 轴张成的平面」内、朝 +z 一侧（肘部抬起）；`ψ > 0` 表示绕 `û` 按右手方向（从肩心看向腕心）旋转；取值域 `[-π, π)`、单位 **rad**，任意 2π 等价表示合法。`arm_angle_of` 是 ψ 定义的唯一权威实现，可用来反查数值精修后解的实际臂角。

**ψ 无定义的位形**（冗余参数化的算法奇异，任何参数化都无法消除）：① `û ∥ z`（目标位于肩心正上 / 正下方）；② 上臂与 `û` 共线（肘全伸或全折，此时任意 ψ 给出同一条上臂方向）。这两类位形 `arm_angle_of` 与「指定 ψ 求解」都返回 `NO_SOLUTION`。

**ψ 的结构覆盖**（与上面两类算法奇异无关，是本库的闭式覆盖范围判断）：结构不在闭式覆盖内（7 轴非 S-R-S、或上臂与前臂等长（`d3 = d5`，腕心可与肩心重合、自运动参数化在该点退化））时，`arm_angle_of` 与「指定 ψ 求解」都返回 `NO_SOLUTION`——这类结构的 ψ 不在本库定义范围内（指定值无从验证，故一并拒绝）；四参 `ik`（`form = 0`）的数值兜底路径不受影响。

**`arm_angle_rad` 传非有限值**（`None` / NaN / ±Inf）等同「不指定臂角」，走自动路径（**不会**报错）；只有有限值才作硬约束——6 轴给有限臂角返回 `PARAM_ERR`（无冗余自由度，不静默忽略）。

**`ik` 行为矩阵**（`reference_joints` 只用于自动选解与 2π 等价角归一）：

| `form` | 臂角 `arm_angle_rad` | 6 轴 | 7 轴 |
|---|---|---|---|
| `0` | 不指定 | 限位内离 `reference_joints` 最近的支 | 以 `reference_joints` 推出的 ψ 为初值，再沿零空间朝 `reference_joints` 对齐 |
| `1..8` | 不指定 | 该分支的解 | 在该 form 子族内取 `reference_joints` 推出的 ψ；越限时沿 ψ 搜索，并在匹配候选中取离参考点最近者 |
| `0` / `1..8` | 指定 ψ | `PARAM_ERR`（6 轴无冗余自由度，**不静默忽略**） | ψ 为硬约束（不满足即无解），`form ≠ 0` 时同时校验分支；8 支中取离参考点最近者 |

**7 轴 `form` 位序**：`form = 4*a + 2*b + c + 1`（与 6 轴同位、含义不同），三位都在「该位两支重合」时无意义——此时该位取任意值都算匹配（判据量的正弦低于阈值，或腕奇异）：

| 位 | 7 轴含义 | 判定 |
|---|---|---|
| a（bit2） | 肩部滚转侧：同一 ψ 上绕 `û` 的两族参数化（在解算框架内 J1 / J2 / J4 的连杆角同时反号） | `sin(t2) ≥ 0` 取 0 |
| b（bit1） | 肘部弯曲侧 | `sin(t4) ≥ 0` 取 0 |
| c（bit0） | 腕部翻转侧：腕部 ZYZ 分解的两支之一 | `sin(t6) · sign(α5) ≤ 0` 取 0 |

（`t2` / `t4` / `t6` 为对应连杆角的 DH 角度量。外部工具的 shoulder-left/right、elbow-up/down、wrist-flip/noflip 之类标签只是这些判据的别名，本库不再提供额外接口；与外部工具对照时请先用同一批位姿核对位值对应关系。**7 轴 `form` 为本库定义，不保证与控制器 `configuration` 一致——不要把它回写进运动指令的 `configuration`**；6 轴的编号契约不受影响，仍可直接互相沿用。）

**工具手与 ψ**：ψ 由法兰位姿定义（`arm_angle_of` 入参是关节角，与工具手无关），`arm_angle_ranges` / `ik_arm_angle_samples` / 固定 ψ 的 `ik` 在设置工具手后仍按同一 ψ 语义工作——只有位姿入参从法兰位姿换成工具末端位姿，内部换算回法兰后再做全部判定。

**碰撞检查不在 SDK 职责内**：`arm_angle_of` / 固定 ψ 求解只保证几何与限位约束，工作空间内的障碍物由调用方在自己的模型里筛。

### 4.20.14 性能与适用性

x86_64 Release 实测单次逆解：6 轴约 3~4 µs；7 轴 S-R-S 常规位形约 8 µs（机器空闲时实测：400 个随机位形均值 7.2 / p99 8.8 / 最大 9.3 µs；并发负载下可观察到 1.5 倍左右波动）；默认 `PREFER_FORM` 只做 ψ(ref)±12° 精搜，通常在 10 µs 量级；显式 `NEAREST` 且参考点远离目标、需触发全周 16 点网格时，单次可升至 100–200 µs（约占 4 ms 周期的 5%）。

-   **标准球腕 6 轴**与 **S-R-S 7 轴**（判据：全部连杆长度 `a = 0`、`d2 = d4 = d6 = 0`、`d3 > 0`、`d5 > 0`、`d3` 与 `d5` 之差大于结构容差（真机量级约 1 mm；等长时腕心可与肩心重合、自运动参数化在该点退化）、关节扭转角 `alpha1~alpha6` 为 ±90° 且 `alpha6 = -alpha5`（`alpha7` 任意）；真机 7 轴即属此类）走**闭式解 + 数值精修**：闭式候选本身不受参考点远近限制（7 轴默认 ψ 精搜仍在参考 ψ ±12° 内），7 轴冗余自由度按自运动参数解析选取（参数取自 `reference_joints`，解与上一周期连续），并能区分「位置不可达」与「候选越限」。

-   **结构覆盖**：本地逆解仅支持标准球腕 6 轴与 S-R-S 7 轴；结构不覆盖时返回 `NO_SOLUTION`，不返回错误解。

-   Python 调用开销：定长序列入参按长度校验后转换，单次调用约几微秒量级（传 `VectorDouble` 会走通用序列协议、每次多约 5 µs）。

### 4.20.15 使用示例

```python
import math
import sys

import tl_interface as tl
from tl_interface import *          # noqa: F403

# 1) 离线构造：DHLink / JointLimit 序列（长度必须等于求解器轴数）
def make_dh_links(rows):
    links = []
    for a, alpha, d, theta in rows:
        link = DHLink()
        link.a, link.alpha, link.d, link.theta = a, alpha, d, theta
        links.append(link)
    return links

kin6 = RobotModel6(make_dh_links([
    (0.0, 90.0, 263.0, 0.0),        # J1
    (320.5, 0.0, 0.0, 90.0),        # J2
    (0.0, 90.0, 0.0, 0.0),          # J3
    (0.0, 90.0, 279.5, 0.0),        # J4
    (0.0, -90.0, 0.0, 90.0),        # J5
    (0.0, 0.0, 161.5, 0.0),         # J6
]))

# 2) 正解 / 逆解（reference_joints 必填，离线可传零位）
joints = [30.0, 60.0, -30.0, 20.0, 40.0, 50.0]
status, pose = kin6.fk(joints)
status, solved = kin6.ik(pose, joints)             # 默认 IKOptions：自动选解，解连续
if status not in (KinematicsStatus.OK, KinematicsStatus.SINGULAR_WRIST,
                  KinematicsStatus.SINGULAR_ELBOW, KinematicsStatus.SINGULAR_SHOULDER,
                  KinematicsStatus.SINGULAR_ARM_ANGLE,
                  KinematicsStatus.BRANCH_SWITCHED):
    sys.exit("逆解失败 (status=%s)" % status)

# 3) form 分支枚举（仅标准球腕 6 轴；编号与控制器 configuration 一致）
for form in range(1, 9):
    opts = IKOptions()
    opts.form = form
    status, q = kin6.ik(pose, joints, opts)

# 4) 7 轴：连杆参数 + 关节限位；臂角 ψ 与固定臂角逆解
limits = []
for lo, hi in ((-179.0, 179.0), (-135.0, 135.0), (-179.0, 179.0),
               (-245.0, 65.0), (-179.0, 179.0), (-245.0, 65.0), (-179.0, 179.0)):
    item = JointLimit()
    item.min, item.max = lo, hi
    limits.append(item)

kin7 = RobotModel7(make_dh_links([
    (0.0, -90.0, 263.0, 0.0),       # J1
    (0.0, 90.0, 0.0, 0.0),          # J2
    (0.0, -90.0, 320.5, 0.0),       # J3
    (0.0, -90.0, 0.0, -90.0),       # J4
    (0.0, 90.0, 279.5, 0.0),        # J5
    (0.0, -90.0, 0.0, 90.0),        # J6
    (0.0, 0.0, 161.5, 0.0),         # J7
]), limits)

joints7 = [30.0, 60.0, -30.0, 20.0, 40.0, 50.0, 10.0]
status, pose7 = kin7.fk(joints7)
status, psi = kin7.arm_angle_of(joints7)                 # 关节角 → 臂角 ψ (rad)
psi_opts = IKOptions()
psi_opts.arm_angle_rad = psi
status, joints = kin7.ik(pose7, joints7, psi_opts)   # ψ 为硬约束

# 5) 固定 ψ 下枚举离散分支（≤ 8 支），以及 ψ 可行区间（规划 / 避障入口）
status, sols = kin7.ik_all(pose7, arm_angle_rad=psi)
status, ranges = kin7.arm_angle_ranges(pose7)
status, samples = kin7.ik_arm_angle_samples(pose7, -math.pi, math.pi, 0.1)

# 6) 由控制器参数直接建模（需已连接 6001 端口）
ret, kin_from_ctrl = tl.make_model(sock_tcp)             # axes 默认 6
if ret == tl.SUCCESS:
    ...                                                  # 工具手为恒等变换，需要时 set_tool
```

# 五．7000端口与伺服扩展接口

## 5.1 以下功能在连接7000端口后使用

**头文件：include/tl_interface.h**
**相关示例代码：04-示例\py\ex_servoj.py、ex_servo_csv.py、ex_servo_cst.py**

**相关示例代码：04-示例/py/** **ex_servoj.py**

### 5.1.1 open_servoJ - 打开关节跟踪模式

**方法**：open_servoJ(SOCKETFD socketFd, std::vector\<double\> vmax, std::vector\<double\> amax, std::vector\<double\> jmax);

**功能描述**：激活高速流式伺服跟踪模式（ServoJ）。需提供各轴的最大速度、加速度、加加速度限制。

**参数**：

-   socketFd：已连接的机械臂高速实时跟踪控制通道（通常固定为 7000端口）句柄，整型格式（int）。

-   vmax：关节最大速度约束（固定 7 元素，°/s）。

-   amax：关节最大加速度约束（固定 7 元素，°/s²）。

-   jmax：关节最大加加速度约束（固定 7 元素，°/s³）。

**返回值**：

· **0**：激活成功。代表控制器成功进入高速流式透传就绪态。

· · **非 0 整型值**：激活失败。代表系统当前有未清除的报警，或者当前运行模式不允许进入高频控制。

· · **-2 / -1**：断连异常或未捕获的运行时异常。

**使用示例**

```python
import tl_interface as tl

# 7000 端口建立连接（servoJ 走 7000）

sock_servo = tl.connect_robot("192.168.1.13", "7000")

# 速度/加速度/加加速度约束（7 元素，单位 °/s, °/s², °/s³）

vmax = tl.VectorDouble([30.0] * 7)

amax = tl.VectorDouble([60.0] * 7)

jmax = tl.VectorDouble([100.0] * 7)

ret = tl.open_servoJ(sock_servo, vmax, amax, jmax)

if ret == 0:

    print("[信息] open_servoJ 成功")

else:

    print(f"[ERROR] open_servoJ 失败，错误码：{ret}")
```

**说明**：

启动关节位置实时跟踪模式，必须先调用该接口，才能使用 set_servoJ_pos发送实时关节位置。

### 5.1.2 close_servoJ - 关闭关节跟踪模式

**方法**：close_servoJ(SOCKETFD socketFd);

**功能描述**：退出伺服跟踪模式，恢复常规轨迹规划。

**参数**：

-   socketFd：已连接的机械臂高速实时跟踪控制通道（通常固定为 7000端口）句柄，整型格式（int）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**

```python
# ---- 关闭 servoJ 模式 ----

ret = close_servoJ(sock_servo)

print_result("close_servoJ", ret)
```

**说明**：

关闭关节实时跟踪模式，退出实时控制状态。

### 5.1.3 set_servoJ_pos - 设置实时跟踪关节位置

**方法**：set_servoJ_pos(SOCKETFD socketFd, std::vector\<double\>q);

**功能描述**：在跟踪模式下实时发送目标关节角度。需以固定周期（如10ms，最快4ms）持续调用。

**参数**：

-   socketFd：已连接的机械臂高速实时跟踪控制通道（通常固定为 7000端口）句柄，整型格式（int）。

-   q：目标关节角度（单位：°），固定 7 元素（6 轴机器人第 7 元素（外部轴）填 0，7 轴机器人第 7 元素为真实 J7 关节角）。

**返回值**：

-   0：成功

-   非 0：失败

**说明**：

在**已打开跟踪模式**下，实时发送关节角度，机械臂会立即跟踪到目标位置。

```python
# /

#  ex_servoj.py

#  \@brief 关节实时跟踪（servoJ）示例程序

#  \@attention

#  - 确保机械臂供电正常、网络通信正常

#  - 需要双端口连接: 6001（控制）+ 7000（伺服高频透传）

#  - servoJ 周期约 10ms，回调内不要做耗时操作

#  - 默认控制器 IP 为 192.168.1.13，可根据实际环境修改

#  - 运行模式:透传模式（实时的将关节数据下发给控制器，控制器直接响应。连接7000端口后，并调用open_servoJ即可进入透传模式）

#  \*   - 开始前需: 双端口连接(6001+7000) → 上电 → open_servoJ

#  \*   - 退出前需: close_servoJ → set_current_mode(0) → disconnect_robot(双端口)

#  \* \@note 运行步骤

#  \*       运行: python3 ex_servoj.py

#  \*/

import sys

import os

import platform

# 基于脚本所在目录构建 SDK Python 绑定的绝对路径

_script_dir = os.path.dirname(os.path.abspath(__file__))

# 自动检测平台，添加对应 SDK Python 绑定路径

if platform.system() == \"Windows\":

    sys.path.append(os.path.join(_script_dir, \"../../02-库文件/windows/python\"))

elif platform.machine() in (\"aarch64\", \"arm64\"):

    sys.path.append(os.path.join(_script_dir, \"../../02-库文件/linux-arm64/python\"))

else:

    sys.path.append(os.path.join(_script_dir, \"../../02-库文件/linux-x86/python\"))

# Windows: 将 tl_host.dll 所在目录加入 DLL 搜索路径

if platform.system() == \"Windows\":

    _dll_dir = os.path.join(_script_dir, \"../../02-库文件/windows\")

    os.add_dll_directory(_dll_dir)

from tl_interface import *

import time

# ============================================================

# 工具函数

# ============================================================

def print_result(msg, ret):

    \"\"\"输出操作结果

    @param msg 操作描述

    @param ret 返回码（Result枚举值）

    \"\"\"

    if ret == SUCCESS:

        print(\"  \[成功\] \" + msg)

    else:

        print(\"  \[失败\] \" + msg + \"，错误码: \" + str(ret))

def print_separator(title):

    \"\"\"输出分隔标题\"\"\"

    print(\"\\n========== \" + title + \" ==========\")

# ============================================================

# 主函数

# ============================================================

def main():

    # \-\-\-- 获取 SDK 版本 \-\-\--

    version = get_library_version()

    print(\"\[信息\] SDK 版本: \" + version)

    # \-\-\-- 双端口连接 \-\-\--

    print_separator(\"双端口连接\")

    sock = connect_robot(\"192.168.1.13\", \"6001\")

    if sock <= 0:

        print(\"\[ERROR\] 连接 6001 端口失败\")

        return -1

    sock_servo = connect_robot(\"192.168.1.13\", \"7000\")

    if sock_servo <= 0:

        print(\"\[ERROR\] 连接 7000 端口失败\")

        disconnect_robot(sock)

        return -1

    print(\"\[信息\] 双端口连接成功 (6001=\" + str(sock) + \", 7000=\" + str(sock_servo) + \")\")

    # \-\-\-- 清错 \-\-\--

    clear_error(sock)

    time.sleep(0.3)

    # \-\-\-- 下电复位 \-\-\--

    set_servo_poweroff(sock)

    time.sleep(0.3)

    # \-\-\-- 切换示教模式并设置伺服就绪 \-\-\--

    print_separator(\"切换示教模式\")

    ret = set_current_mode(sock, 0)

    if ret != SUCCESS:

        print(f\"\[ERROR\] 切换示教模式失败: {ret}\")

        disconnect_robot(sock)

        disconnect_robot(sock_servo)

        return -1

    print(\"  \[信息\] 已切换为示教模式\")

    time.sleep(0.3)

    print(\"  \[信息\] 设置伺服就绪\...\")

    ret = set_servo_state(sock, 1)

    if ret != SUCCESS and ret != OPERATION_NOT_ALLOWED:

        print(f\"\[ERROR\] 设置伺服就绪失败: {ret}\")

        disconnect_robot(sock)

        disconnect_robot(sock_servo)

        return -1

    print_result(\"set_servo_state(1)\", ret)

    time.sleep(0.5)

    # \-\-\-- 伺服上电 \-\-\--

    print_separator("伺服上电")

    ret = set_servo_poweron(sock)

    print_result("set_servo_poweron", ret)

    time.sleep(2)

    # ============================================================

    # 打开 servoJ 模式

    # ============================================================

    print_separator(\"servoJ 关节实时跟踪\")

    # 速度/加速度/加加速度约束（7 元素，单位 °/s, °/s², °/s³）

    # 注意: SDK 底层协议要求 servoJ 相关向量固定为 7 元素，传 6 元素会导致控制器协议解析错乱并断开 7000 连接

    vmax = [30.0, 30.0, 30.0, 30.0, 30.0, 30.0, 30.0]

    amax = [60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0]

    jmax = [100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0]

    ret = open_servoJ(sock_servo, vmax, amax, jmax)

    print_result(\"open_servoJ\", ret)

    if ret != SUCCESS:

        set_servo_poweroff(sock)

        disconnect_robot(sock)

        disconnect_robot(sock_servo)

        return -1

    # \-\-\-- 动作 1: J1 从 0° 平滑转到 30° \-\-\--

    print(\"\\n\-\-- 动作 1: J1 转到 30° \-\--\")

    # q 必须为 7 元素，与 open_servoJ 一致

    q = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

    for i in range(200):

        q[0] += (30.0 / 200.0)       # 每次增加 0.15°

        set_servoJ_pos(sock_servo, q)

        time.sleep(0.01)              # 100Hz

    print(\"  \[信息\] J1=30° 到位\")

    time.sleep(1.0)

    # \-\-\-- 动作 2: J1 回到 0°，同时 J2 转到 20° \-\-\--

    print(\"\\n\-\-- 动作 2: J1 回零, J2 转到 20° \-\--\")

    # q 必须为 7 元素

    q = [30.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

    for i in range(200):

        q[0] -= (30.0 / 200.0)       # J1 逐步回到 0°

        q[1] += (20.0 / 200.0)       # J2 逐步增加到 20°

        set_servoJ_pos(sock_servo, q)

        time.sleep(0.01)

    print(\"  \[信息\] J1=0°, J2=20° 到位\")

    time.sleep(1.0)

    # \-\-\-- 动作 3: J1=0°, J2 回到 0°, J3 转到 15° \-\-\--

    print(\"\\n\-\-- 动作 3: J2 回零, J3 转到 15° \-\--\")

    # q 必须为 7 元素

    q = [0.0, 20.0, 0.0, 0.0, 0.0, 0.0, 0.0]

    for i in range(200):

        q[1] -= (20.0 / 200.0)       # J2 逐步回到 0°

        q[2] += (15.0 / 200.0)       # J3 逐步增加到 15°

        set_servoJ_pos(sock_servo, q)

        time.sleep(0.01)

    print(\"  \[信息\] J2=0°, J3=15° 到位\")

    time.sleep(1.0)

    # \-\-\-- 动作 4: 所有轴回到零位 \-\-\--

    print(\"\\n\-\-- 动作 4: 所有轴回零 \-\--\")

    # q 必须为 7 元素

    q = [0.0, 0.0, 15.0, 0.0, 0.0, 0.0, 0.0]

    for i in range(150):

        q[2] -= (15.0 / 150.0)       # J3 逐步回到 0°

        set_servoJ_pos(sock_servo, q)

        time.sleep(0.01)

    print(\"  \[信息\] 所有轴回零到位\")

    time.sleep(1.0)

    # \-\-\-- 关闭 servoJ 模式 \-\-\--

    ret = close_servoJ(sock_servo)

    print_result(\"close_servoJ\", ret)

    print(\"\\n  \[信息\] servoJ 运动全部完成\")

    # ============================================================

    # 切回示教模式（自动下电）& 断开

    # ============================================================

    print_separator(\"切回示教模式\")

    ret = set_current_mode(sock, 0)

    print_result(\"set_current_mode(0) 切回示教模式（自动下电）\", ret)

    time.sleep(0.3)

    disconnect_robot(sock)

    disconnect_robot(sock_servo)

    print(\"\[信息\] 已断开连接\")

    print(\"\\n\[信息\] servoJ 示例程序运行完毕\")

    return 0

if __name__ == \"\_\_main\_\_\":

    main()
```

### 5.1.4 open_servo_csv_mode - 打开周期同步速度模式

**方法**：open_servo_csv_mode(socketFd: int) -> Result

**功能描述**：打开周期同步速度模式（CSV），之后可按固定周期调用 set_servo_csv_velocity 下发关节目标速度。

**参数**：

-   socketFd：已连接的机械臂高速实时跟踪控制通道（通常固定为 7000端口）句柄，整型格式（int）。

**返回值**：

-   0：成功

-   非 0：失败

**注意**：需控制器 24.03 及以上版本；需先连接 7000 端口，并与 close_servo_csv_mode 成对调用。

**互斥**：同一 7000 端口同一时刻只能运行 servoJ、伺服插值、恒力驻留、CSV、CST 中的一种模式；CSV 不能与其余模式同时开启，开启前请先关闭当前模式（如 close_servoJ / close_servo_movej(movel) / close_constforce / close_servo_cst_mode）。

**使用示例**

```python
# 打开周期同步速度模式
ret = tl.open_servo_csv_mode(sock_servo)

if ret == 0:
    print("[信息] 周期同步速度模式已打开")
else:
    print(f"[ERROR] open_servo_csv_mode 失败，错误码：{ret}")
```

### 5.1.5 close_servo_csv_mode - 关闭周期同步速度模式

**方法**：close_servo_csv_mode(socketFd: int) -> Result

**功能描述**：关闭周期同步速度模式，停止速度下发。

**参数**：

-   socketFd：已连接的机械臂高速实时跟踪控制通道（通常固定为 7000端口）句柄，整型格式（int）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**

```python
ret = tl.close_servo_csv_mode(sock_servo)

if ret != 0:
    print(f"[WARN] close_servo_csv_mode 返回：{ret}")
```

### 5.1.6 set_servo_csv_velocity - 下发周期同步速度

**方法**：set_servo_csv_velocity(socketFd: int, targetVelocity: VectorDouble) -> Result

**功能描述**：在周期同步速度模式下，按固定周期下发各关节目标速度。

**参数**：

-   socketFd：已连接的机械臂高速实时跟踪控制通道（通常固定为 7000端口）句柄，整型格式（int）。

-   targetVelocity：各关节目标速度（°/s），固定 7 元素；6 轴机器人第 7 元素（索引 6）补 0（外部轴），7 轴机器人第 7 元素为真实 J7 速度。

**返回值**：

-   0：成功

-   非 0：失败（向量长度 ≠ 7 时返回参数错误）

**使用示例**

```python
# 以 10°/s 正向旋转 J1，其余轴保持 0
velocity = tl.VectorDouble([10.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0])

ret = tl.set_servo_csv_velocity(sock_servo, velocity)

if ret == 0:
    print("[信息] 速度已下发")
else:
    print(f"[ERROR] set_servo_csv_velocity 失败，错误码：{ret}")
```

### 5.1.7 open_servo_cst_mode - 打开周期同步扭矩模式

**方法**：open_servo_cst_mode(socketFd: int) -> Result

**功能描述**：打开周期同步扭矩模式（CST），之后可按固定周期调用 set_servo_cst_torque 下发关节目标扭矩。

**⚠️ 安全警告**：扭矩模式直接向关节下发力矩，控制器不做位置闭环，无法保证轨迹安全。关节实际运动由重力、惯量、摩擦（含启动扭矩 / 静摩擦死区）等动力学共同决定，内置重力补偿只抵消重力项，启动扭矩与摩擦仍需自行处理；参数或时序不当可能造成关节失控、超程或撞机。确需使用时请先在仿真或离线动力学模型中完成算法验证，真机调试必须接急停按钮、从小力矩短时间开始，并确保关节行程内无人无遮挡。

**参数**：

-   socketFd：已连接的机械臂高速实时跟踪控制通道（通常固定为 7000端口）句柄，整型格式（int）。

**返回值**：

-   0：成功

-   非 0：失败

**注意**：需控制器 24.03 及以上版本；需先连接 7000 端口，并与 close_servo_cst_mode 成对调用。

**互斥**：同一 7000 端口同一时刻只能运行 servoJ、伺服插值、恒力驻留、CSV、CST 中的一种模式；CST 不能与其余模式同时开启，开启前请先关闭当前模式（如 close_servoJ / close_servo_movej(movel) / close_constforce / close_servo_csv_mode）。

**使用示例**

```python
# 打开周期同步扭矩模式
ret = tl.open_servo_cst_mode(sock_servo)

if ret == 0:
    print("[信息] 周期同步扭矩模式已打开")
else:
    print(f"[ERROR] open_servo_cst_mode 失败，错误码：{ret}")
```

### 5.1.8 close_servo_cst_mode - 关闭周期同步扭矩模式

**方法**：close_servo_cst_mode(socketFd: int) -> Result

**功能描述**：关闭周期同步扭矩模式，停止扭矩下发。

**参数**：

-   socketFd：已连接的机械臂高速实时跟踪控制通道（通常固定为 7000端口）句柄，整型格式（int）。

**返回值**：

-   0：成功

-   非 0：失败

**使用示例**

```python
ret = tl.close_servo_cst_mode(sock_servo)

if ret != 0:
    print(f"[WARN] close_servo_cst_mode 返回：{ret}")
```

### 5.1.9 set_servo_cst_torque - 下发周期同步扭矩

**方法**：set_servo_cst_torque(socketFd: int, targetTorque: VectorDouble) -> Result

**功能描述**：在周期同步扭矩模式下，按固定周期下发各关节目标扭矩。

**参数**：

-   socketFd：已连接的机械臂高速实时跟踪控制通道（通常固定为 7000端口）句柄，整型格式（int）。

-   targetTorque：各关节目标扭矩，固定 7 元素；单位为额定扭矩的 0.1%，范围 [-1000,1000]；6 轴机器人第 7 元素（索引 6）补 0（外部轴），7 轴机器人第 7 元素为真实 J7 扭矩。

**返回值**：

-   0：成功

-   非 0：失败（向量长度 ≠ 7 时返回参数错误）

**使用示例**

```python
# 给 J1 施加 5% 额定扭矩（50 × 0.1%）
torque = tl.VectorDouble([50.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0])

ret = tl.set_servo_cst_torque(sock_servo, torque)

if ret == 0:
    print("[信息] 扭矩已下发")
else:
    print(f"[ERROR] set_servo_cst_torque 失败，错误码：{ret}")
```

### 5.1.10 set_servo_cst_gravity_compensation_enable - 设置周期同步扭矩重力补偿开关

**方法**：set_servo_cst_gravity_compensation_enable(socketFd: int, enable: bool) -> Result

**功能描述**：设置周期同步扭矩（CST）模式下是否由控制器叠加重力补偿。开启后 set_servo_cst_torque 下发的是重力之外的附加转矩；关闭时为纯扭矩透传。

**参数**：

-   socketFd：已连接的机械臂高速实时跟踪控制通道（通常固定为 7000端口）句柄，整型格式（int）。

-   enable：True=由控制器叠加重力补偿；False=纯扭矩透传（默认关闭）。

**返回值**：

-   0：成功

-   非 0：失败

**注意**：可在 open_servo_cst_mode 之前或运行期间调用；开启后不要再在应用层自行叠加重力项，否则补偿会重复计算。

**使用示例**

```python
# 开启重力补偿：后续下发的扭矩为重力之外的附加转矩
ret = tl.set_servo_cst_gravity_compensation_enable(sock_servo, True)

if ret == 0:
    print("[信息] 重力补偿已开启")
else:
    print(f"[ERROR] 设置重力补偿开关失败，错误码：{ret}")
```

## 5.2 伺服插值运动（servo_movej / servo_movel）

> **⚠️ 实验性接口**：本节接口（`open_servo_movej` / `close_servo_movej` / `open_servo_movel` / `close_servo_movel` / `servo_movej` / `servo_movel` / `wait_servo` / `cancel_servo` / `servo_busy`）为实验性接口，接口与行为可能随版本调整，生产环境使用前请充分验证。

伺服插值由 SDK 后台线程按固定周期（250Hz，4ms）对目标轨迹线性插值，并逐点通过 7000 端口的伺服会话下发，实现高频连续、无批次间停顿的运动衔接。典型调用流程：

```text
连接 6001 端口 + 连接 7000 端口
  ↓
伺服就绪 → 上电使能 → 切换模式
  ↓
open_servo_movej / open_servo_movel      # 开启跟踪模式与后台插值线程
  ↓
servo_movej / servo_movel                # 入队目标，立即返回（可连续多次调用）
  ↓
wait_servo()                             # 阻塞等待插补点发送完毕
  ↓
close_servo_movej / close_servo_movel    # 关闭跟踪模式
  ↓
下电 → 断开连接
```

**使用限制**：

-   需先连接 7000 端口并调用对应 `open_servo_movej` / `open_servo_movel` 开启跟踪模式；未开启时调用 `servo_movej` / `servo_movel` 返回 `-4`（OPERATION_NOT_ALLOWED）。
-   `servo_movej` 与 `servo_movel` 共用同一个后台插值线程与 7000 端口 servoJ 会话；`open_servo_movej` / `open_servo_movel` 行为完全一致（同一会话，引用计数管理），SDK 不为二者设互斥。
-   恒力驻留控制（见 5.3 节）同样独占 7000 端口的 servoJ 会话，**不能与本节接口同时运行**：两者同时下发会互相冲突破坏运动，须由调用方保证串行——先 `close_servo_movej` / `close_servo_movel` 再 `open_constforce`；恒力运行中亦不得调用 `open_servo_movej` / `open_servo_movel`，需先 `close_constforce`。
-   `servo_movej` / `servo_movel` 只传 6001 控制端口 socket：7000 伺服 socket 在 `open_*` 开启跟踪模式时已登记，后台插值线程固定使用该连接下发 servoJ 数据流。
-   运动前需完成上电（`set_servo_state(sock, 1)` → `set_servo_poweron(sock)`）。

### 5.2.1 open_servo_movej - 开启关节空间伺服跟踪模式

**方法**：open_servo_movej(socketFd, vmax_pct=30.0, amax_pct=30.0, jmax_pct=30.0);

**功能描述**：将百分比速度约束换算为绝对约束并开启底层 servoJ 跟踪，同时启动后台 250Hz 插值发送线程（引用计数管理，可嵌套开启）。是 `servo_movej` 的前置开关。

**参数**：

-   socketFd：已连接 7000 伺服端口的句柄。

-   vmax_pct / amax_pct / jmax_pct：最大速度 / 加速度 / 加加速度百分比，范围 (0,100]，默认均为 30。

**返回值**：

-   0：成功。

-   -2：未连接（DISCONNECT）。

-   其他非 0：底层 `open_servoJ` 错误码。

**使用示例**：

```python
import tl_interface as tl

ret = tl.open_servo_movej(sock_7000)          # 默认 30% 速度/加速度/加加速度约束
if ret != tl.SUCCESS:
    print(f"[ERROR] open_servo_movej 失败，错误码：{ret}")
```

### 5.2.2 close_servo_movej - 关闭关节空间伺服跟踪模式

**方法**：close_servo_movej(socketFd);

**功能描述**：与 `open_servo_movej` 成对调用。引用计数归零时停止后台发送线程并关闭 servoJ。

**参数**：

-   socketFd：已连接 7000 伺服端口的句柄。

**返回值**：

-   0：成功。

-   非 0：底层 `close_servoJ` 错误码。

**使用示例**：

```python
tl.wait_servo()
ret = tl.close_servo_movej(sock_7000)
```

### 5.2.3 open_servo_movel - 开启笛卡尔空间伺服跟踪模式

**方法**：open_servo_movel(socketFd, vmax_pct=30.0, amax_pct=30.0, jmax_pct=30.0);

**功能描述**：与 `open_servo_movej` 行为一致（同一底层 servoJ），仅作为 `servo_movel` 的配套开关。

**参数**：

-   socketFd：已连接 7000 伺服端口的句柄。

-   vmax_pct / amax_pct / jmax_pct：最大速度 / 加速度 / 加加速度百分比，范围 (0,100]，默认均为 30。

**返回值**：

-   0：成功。

-   -2：未连接（DISCONNECT）。

-   其他非 0：底层 `open_servoJ` 错误码。

**使用示例**：

```python
ret = tl.open_servo_movel(sock_7000, 20.0, 20.0, 20.0)
```

### 5.2.4 close_servo_movel - 关闭笛卡尔空间伺服跟踪模式

**方法**：close_servo_movel(socketFd);

**功能描述**：与 `open_servo_movel` 成对调用。引用计数归零时停止后台发送线程并关闭 servoJ。

**参数**：

-   socketFd：已连接 7000 伺服端口的句柄。

**返回值**：

-   0：成功。

-   非 0：底层 `close_servoJ` 错误码。

**使用示例**：

```python
tl.wait_servo()
ret = tl.close_servo_movel(sock_7000)
```

### 5.2.5 servo_movej - 关节空间伺服运动

**方法**：servo_movej(socketFd, target, step_size=0.72);

**功能描述**：从最后发送的插补点（无历史时为当前关节角）到目标关节角做线性插值，逐点入流式队列，后台线程以 250Hz 周期逐点发送。异步、非阻塞：新目标即时接管——清空未发送旧点并从最后发送点衔接，高频连续下发无批次间停顿。

**参数**：

-   socketFd：TCP socket（6001 控制端口），用于查询当前关节角。

-   target：目标关节角，6 或 7 个元素（度），可传 list。插值点统一按 7 元素下发；传 6 元素时第 7 位（外部轴）保持当前值不动。

-   step_size：插值步长（关节角，度），范围 [0.01, 20]，超出自动截断；≤0 时使用默认 0.72。建议按 `vmax` 计算：等效进给速度 = step_size × 250Hz，不超过 vmax 绝对速度（300 × vmax_pct/100 度/秒），即 step_size ≤ 1.2 × vmax_pct/100；默认 0.72 对应等效 180 度/秒（需 vmax_pct ≥ 60）。

**返回值**：

-   0：成功。

-   -4：未先调用 `open_servo_movej`（OPERATION_NOT_ALLOWED）。

-   -2：未连接（DISCONNECT）。

-   -3：参数错误（PARAM_ERR）。

**使用示例**：

```python
# 关节角目标：J3→90°、J5→90°，立即返回
ret = tl.servo_movej(sock_6001, [0.0, 0.0, 90.0, 0.0, 90.0, 0.0])
if ret != tl.SUCCESS:
    print(f"[ERROR] servo_movej 失败，错误码：{ret}")

tl.wait_servo()          # 等待本轮插值发送完毕
```

### 5.2.6 servo_movel - 笛卡尔空间直线伺服运动

**方法**：servo_movel(socketFd, target_pose, coord=Coord.BASE, step_size=2.0);

**功能描述**：目标位姿经控制器逆解后逐点入流式队列，后台线程以 250Hz 周期逐点发送；新目标即时接管（清空未发送旧点）。逆解中途失败时，已入队部分继续执行到该点为止，并返回逆解错误码。

**参数**：

-   socketFd：TCP socket（6001 控制端口），用于查询当前位姿/逆解。

-   target_pose：目标位姿 [X,Y,Z,RX,RY,RZ]（mm, rad），6 或 7 个元素，可传 list。

-   coord：目标位姿所在坐标系，支持 `Coord.BASE`（基坐标系，默认）/ `Coord.TOOL`（工具坐标系）/ `Coord.USER`（用户坐标系）。TOOL/USER 于接管时刻（机器人静止）一次性换算到基坐标系，之后直线插值与逐点逆解均在基坐标系内进行；传 `Coord.JOINT` 返回 `-3`。

-   step_size：笛卡尔采样密度，即相邻采样点的最大关节增量（度），范围 [0.01, 20]，超出自动截断；≤0 时使用默认 2.0。建议 step_size ≤ 1.2 × vmax_pct/100（等效进给速度 = step_size × 250Hz）；默认 2.0 对应等效 500 度/秒，即使 vmax_pct=100 也超出，对衔接精度有要求时建议显式传更小的 step_size。

**返回值**：

-   0：成功。

-   -4：未先调用 `open_servo_movel`（OPERATION_NOT_ALLOWED）。

-   -2：未连接（DISCONNECT）。

-   -3：参数错误（PARAM_ERR）。

-   其他非 0：逆解失败错误码。

**使用示例**：

```python
# 基坐标系直线运动（姿态保持）
ret = tl.servo_movel(sock_6001, [400.0, 0.0, 350.0, 0.0, 3.1415926, 0.0],
                     tl.Coord.BASE, 0.5)
tl.wait_servo()
```

### 5.2.7 wait_servo - 等待排队运动执行完毕

**方法**：wait_servo();

**功能描述**：阻塞等待已入队插补点发送完毕（队列为空且线程空闲）；未开启跟踪模式或已关闭时立即返回。

**参数**：无。

**返回值**：无。

**使用示例**：

```python
tl.wait_servo()          # 阻塞至本批运动发送完成
```

### 5.2.8 cancel_servo - 取消当前运动并清空排队任务

**方法**：cancel_servo();

**功能描述**：清空未发送的插补点，运动随即停止（最多补发一个已取出的点）。

**参数**：无。

**返回值**：无。

**使用示例**：

```python
tl.cancel_servo()        # 紧急停止本轮插值运动
```

### 5.2.9 servo_busy - 查询是否有任务执行或排队

**方法**：servo_busy();

**功能描述**：查询后台插值线程是否正在发送或队列非空。

**参数**：无。

**返回值**：

-   True：后台线程正在发送或队列非空。

-   False：空闲或跟踪模式未开启。

**使用示例**：

```python
while tl.servo_busy():
    time.sleep(0.1)
```

## 5.3 恒力驻留控制

> **⚠️ 实验性接口**：本节接口为实验性接口，接口与行为可能随版本调整，生产环境使用前请充分验证。

恒力驻留控制将「读力 → 滤波 → 导纳补偿 → 逆解 → servoJ 下发」的闭环放在 SDK 后台线程中持续运行，无时长上限，由 `close_constforce()` 或安全自动停止终止。Python 侧无独立示例文件，可参考本节用法与 `04-示例/cpp/ex_constant_force.cpp`。

**运行前提**：机器人已上电、已运动到接触位，且六维力传感器正常连接。

**与伺服插值的互斥**：恒力控制与 5.2 节 `servo_movej` / `servo_movel` 均独占 7000 端口的 servoJ 会话，**不能同时使用**。需先 `close_servo_movej` / `close_servo_movel` 再 `open_constforce`；恒力运行中亦不得开启伺服插值（需先 `close_constforce`）。

> **⚠️ 必须成对调用**：开启恒力后必须在进程退出前调用 `close_constforce()`（join 后台线程）。不调用会导致进程退出时崩溃（`std::terminate`）。

### 5.3.1 恒力相关结构体

**ConstantForceParams（恒力驻留控制参数）**：

-   filter_alpha：EMA 滤波系数 [Fx,Fy,Fz,Mx,My,Mz]，每维独立，范围 (0,1]，默认 `[0.15, 0.15, 0.3, 0.15, 0.15, 0.15]`。

-   deadband：死区阈值 [Fx,Fy,Fz,Mx,My,Mz]（力 N / 力矩 N·m），小于该值置零。

-   desired_wrench：初始期望六维力/力矩 [Fx,Fy,Fz,Mx,My,Mz]（N, N·m）= 重力补偿 + 目标接触力，以传感器/末端坐标系表达。

-   admittance：导纳参数 `AdmittanceParams`（M/B/K/单步限幅/控制周期，SI 单位）。力控轴 `stiffness` 设为 0 可实现零稳态误差。

-   servo：伺服限幅 `ServoLimits`（`v` / `a` / `j` 速度/加速度/加加速度百分比，默认 100 / 100 / 50）。

-   sensor_loss_timeout_ms：传感器连续断连超时（ms），超过则自动停止（安全底线），默认 500；≤0 禁用自动停止。

> **注意**：六元素字段在 Python 中为 list，读取返回副本（下标赋值不写回，修改须整体赋值），写入接受任意 6 元素序列（含 tuple），长度不符抛 `TypeError`。

**AdmittanceParams（导纳参数）**：

-   mass：惯性 M，须 > 0，默认 `[8, 8, 8, 0.5, 0.5, 0.5]`。

-   damping：阻尼 B，≥ 0，默认 `[150, 150, 150, 2, 2, 2]`。

-   stiffness：刚度 K（力控轴设 0），默认 `[80, 80, 80, 3, 3, 3]`。

-   max_delta：单周期位姿增量限幅（线轴 m，姿态 rad），默认 0.5mm / 5mrad。

-   control_period：控制周期 dt（秒），须 > 0 且 ≤ 1.0，默认 0.01（100Hz）。

**ConstForceStatus（恒力控制运行时状态）**：

-   running：后台闭环是否运行中。

-   sensor_wrench：最近一次原始六维力（滤波前）。

-   filtered_wrench：最近一次滤波+死区后的六维力（喂给导纳）。

-   desired_wrench：当前期望六维力/力矩。

-   target_pose：当前目标位姿 [X,Y,Z,RX,RY,RZ]（mm, rad）。

-   last_result：结束原因（0=正常，-5=传感器断连自动停止，其他异常码）。

### 5.3.2 open_constforce - 开启恒力驻留控制

**方法**：open_constforce(socketFd, socket_servo, base_pose, params=ConstantForceParams(), sensor_callback=None);

**功能描述**：异步开启恒力驻留控制，立即返回。后台线程持续运行：传感器读取 → EMA 滤波 → 死区 → 导纳补偿 → 工具系→基系旋转 → 逆解 → `set_servoJ_pos` 下发。

**参数**：

-   socketFd：TCP socket（6001），用于逆解与内置传感器读取；恒力运行期间勿在主线程并发调用该连接上的接口。

-   socket_servo：TCP socket（7000），用于 servoJ 下发。

-   base_pose：初始目标位姿 [X,Y,Z,RX,RY,RZ]（mm, rad），至少 6 个元素；运行中可用 `set_constforce_target_pose` 实时更新。

-   params：`ConstantForceParams` 实例，缺省值即可运行。

-   sensor_callback：六维力传感器读取回调，可省略。默认 None → 内置读取：经 socketFd 调 `get_sensor_6d_data` 取控制器端去皮分量；外置/自定义数据源时传入返回 6 元素序列 [Fx,Fy,Fz,Mx,My,Mz]（N, N·m）的回调。

**返回值**：

-   0：成功。

-   -3：参数错误（PARAM_ERR，如 base_pose 长度不足）。

-   -2：未连接（DISCONNECT）。

-   -4：已在运行（OPERATION_NOT_ALLOWED）。

**使用示例**：

```python
import tl_interface as tl

# 以「当前位姿 + 目标偏移」为基准开启恒力闭环
base_pose = tl.VectorDouble()
tl.get_current_position(sock_6001, tl.Coord.BASE, base_pose)
base_pose[2] -= 100.0                     # 沿 Z 轴向下 100mm 逼近接触

params = tl.ConstantForceParams()
params.desired_wrench = [0.0, 0.0, -10.0, 0.0, 0.0, 0.0]     # 重力补偿 + 目标接触力
params.admittance.stiffness = [80.0, 80.0, 0.0, 3.0, 3.0, 3.0]  # Z 轴力控（K=0）

ret = tl.open_constforce(sock_6001, sock_7000, list(base_pose)[:6], params)
if ret != tl.SUCCESS:
    print(f"[ERROR] open_constforce 失败，错误码：{ret}")
```

### 5.3.3 set_constforce_target_pose - 更新恒力控制目标位姿

**方法**：set_constforce_target_pose(target_pose);

**功能描述**：实时更新恒力控制的目标位姿（运动接口）。后台闭环每周期读取最新目标位姿，下一周期即以新目标为基准做导纳补偿；主线程可据此实现直线移动、扫动等轨迹（轨迹平滑由调用方保证，大跨度跳变会直接反映到关节指令上）。

**参数**：

-   target_pose：新目标位姿 [X,Y,Z,RX,RY,RZ]（mm, rad），至少 6 个元素。

**返回值**：

-   0：成功。

-   -3：长度不足或含非有限值（PARAM_ERR）。

-   -4：恒力闭环未在运行（OPERATION_NOT_ALLOWED）。

**使用示例**：

```python
ret = tl.set_constforce_target_pose([400.0, 20.0, 300.0, 0.0, 3.1415926, 0.0])
```

### 5.3.4 set_constforce_desired_wrench - 更新恒力控制期望力

**方法**：set_constforce_desired_wrench(desired_wrench);

**功能描述**：实时更新恒力控制的期望力（力接口）。期望力即导纳控制的目标六维力（重力补偿 + 目标接触力），导纳每周期按「传感器力 − 期望力」求力误差。运行中调整立即改变稳态接触力，无需 `close`/`open` 重来——7000 端口伺服会话与导纳累计运动状态（接触位置）保持连续，不产生重新进给的冲击；适用于按压力分级加载/卸载、按工艺阶段切换目标力。

**参数**：

-   desired_wrench：期望六维力/力矩 [Fx,Fy,Fz,Mx,My,Mz]（N, N·m），以传感器/末端坐标系表达（与 open 时 `ConstantForceParams.desired_wrench` 同系），含重力补偿项——改变末端姿态后偏置需重算。

**返回值**：

-   0：成功。

-   -3：含非有限值（PARAM_ERR）。

-   -4：恒力闭环未在运行（OPERATION_NOT_ALLOWED）。

**使用示例**：

```python
# 运行中把目标接触力下调一半（连续加载/卸载）
ret = tl.set_constforce_desired_wrench([0.0, 0.0, -5.0, 0.0, 0.0, 0.0])
```

### 5.3.5 get_constforce_status - 查询恒力控制状态

**方法**：get_constforce_status(status);

**功能描述**：查询恒力控制运行时状态（线程安全）。返回运行标志、当前设定值（target_pose / desired_wrench）、原始/滤波后六维力与结束原因。未 open 时 `running=False`；`close_constforce` 后各项保留最后一次值（`running=False`）。

**参数**：

-   status：输出参数，需传入 `ConstForceStatus()` 实例。

**返回值**：

-   0：成功。

**使用示例**：

```python
status = tl.ConstForceStatus()
tl.get_constforce_status(status)
print(f"运行中: {status.running}  当前接触力 Fz: {status.filtered_wrench[2]} N")
```

### 5.3.6 close_constforce - 关闭恒力控制

**方法**：close_constforce();

**功能描述**：关闭恒力控制并阻塞等待后台循环退出（幂等，可随时调用）。

**返回值**：

-   0：用户主动关闭，或无可清理内容。

-   -5：传感器断连超时自动停止（EXCEPTION）。

-   其他非 0：底层 `open_servoJ` 原始错误码。

> **@warning** 禁止在传感器回调内调用本函数（回调运行于后台线程，会因 join 自身线程而终止进程）。回调中需要停止时请返回读取失败，触发安全自动停止。

**使用示例**：

```python
reason = tl.close_constforce()
```

# 六． 示例索引

`04-示例/py/` 下每个脚本都是可直接运行的独立程序，覆盖一类典型使用场景；下表列出各示例覆盖的接口与适用场景。运行方法与完整源码见 `04-示例/py/README.md`。

| 示例文件 | 覆盖接口 | 适用场景 |
|---|---|---|
| `ex_connect.py` | 连接控制器 → 获取 SDK 版本 → 断开 | 验证通信 |
| `ex_info_query.py` | 位置/运行状态/关节角/DH/电机与关节参数 | 读取机器人信息 |
| `ex_servo.py` | 伺服状态机：就绪→上电→运行→下电→停止，速度查询/设置 | 伺服状态与速度控制 |
| `ex_move_control.py` | `robot_movej` / `robot_movel` | 基础运动控制 |
| `ex_local_kinematics.py` | 本地正逆解：正解、逆解、6/7 轴 form、臂角 ψ、全解枚举 | 离线逐点逆解/规划 |
| `ex_queue_motion.py` | 队列：开启→编排 MoveJ/MoveL→下发执行 | 预编排多段轨迹 |
| `ex_servoj.py` | `servoJ` 关节实时跟踪（7000 端口，10 ms 周期） | 实时关节控制 |
| `ex_servo_movej.py` | 250 Hz 插值关节空间伺服运动（实验性） | 平滑伺服运动 |
| `ex_servo_movel.py` | 250 Hz 插值笛卡尔直线伺服运动（实验性） | 平滑直线伺服 |
| `ex_digital_io.py` | 数字 IO 输出/输入读写、模式切换 | IO 控制 |
| `ex_interfer.py` | 干涉区判断（位置触发 / 工具触发） | 干涉区检测 |
| `ex_servo_csv.py` | CSV 周期同步速度伺服 | 周期同步速度控制 |
| `ex_servo_cst.py` | CST 周期同步扭矩伺服 | 周期同步扭矩控制 |
| `ex_inspire_claw.py` | 因时 EG2 Modbus RTU：开度/速度/抓力（0 闭合，1000 张开） | Modbus 夹爪控制 |
| `ex_omnipicker_claw.py` | OmniPicker Modbus RTU：位置/速度/力矩/加减速 + 触发与状态码 | Modbus 夹爪控制 |
| `ex_job_control.py` | 创建作业→插 MoveJ/L→列作业→运行 | 作业文件管理 |
| `ex_coord_tool.py` | 工具手参数、用户坐标系、坐标编号与当前坐标系设置 | 坐标系与工具管理 |
| `ex_coord_transform.py` | RPY↔四元数↔旋转矩阵、TR↔R、正逆解 + servoJ | 坐标变换 |
| `ex_handeye_calibration.py` | 基于 Intel D435i 的眼在手手眼标定 | 手眼标定 |
| `ex_handeye_verify.py` | 识别棋盘格解算目标位姿并前往，验证标定结果 | 验证手眼标定 |
| `ex_error_callback.py` | 错误/警告回调注册，用不可达点触发 | 异常处理与消息监听 |
| `ex_robot_state_callback.py` | 7000 端口状态订阅：ACS/MCS/关节速度/力矩与实测周期/帧率统计 | 实时状态订阅 |
| `ex_error_zero.py` | 清除错误、设置指定关节零位 | 错误恢复与零位标定 |
| `ex_global_position.py` | 设置/查询全局路点 | 全局路点管理 |
| `ex_log_download.py` | 下载控制器日志到本地 | 诊断/调试 |
| `ex_teach_control.py` | 切换示教模式 → 关节点动 | 手动操作与示教 |
| `ex_teleop_f710_servoj.py` | F710 手柄遥操作（SDL2），250 Hz 笛卡尔速度积分 | 手柄实时遥操作 |
| `ex_set_tool_hand_number.py` | 设置/获取工具手编号 | 多工具手切换 |
| `ex_track_queue_drag.py` | 拖拽示教 + 轨迹记录/回放 | 示教复现 |
| `ex_six_axis_force.py` | 六维力传感器通讯参数设置与数据读取 | 力传感器数据 |
| `ex_six_axis_force_drag.py` | 六维力拖动示教（与 C++ 示例对应） | 力控拖动示教 |

# 附录（一）

**返回值说明**

  ---- ---- ----

| 返回值 | 常量 | 说明 |
| :---: | :---: | :---: |                                 
| 0 | SUCCESS | 成功 |
| -1 | RECEIVE_FAILED | 接收失败 |
| -2 | DISCONNECT | 未连接 |
| -3 | PARAM_ERR | 参数错误 |
| -4 | OPERATION_NOT_ALLOWED | 操作不被允许 |
| -5 | EXCEPTION | 异常 |
| -6 | TIMEOUT | 超时 |

  ---- ---- ----

**部分接口可以看cpp 文件的代码注释**

服务热线：**18090080872**

四川天链机器人股份有限公司

地址：四川省绵阳高新区火炬西街南段10号

http://www.tlibot.com

E-mail:TLIBOT@163.com

本产品的额定功率、规格、外部尺寸等

如需改良而进行变更，恕不另行通告。

技术数据和插图仅作为供货参考，保留更改权利。

