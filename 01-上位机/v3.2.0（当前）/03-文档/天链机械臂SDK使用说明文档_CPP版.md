<div align="center">

# 天链机械臂 SDK 使用说明文档

## C++ 开发接口手册
**支持平台：Linux(x86‑64、ARM)、Windows**

**（Ver.3.2）**
**天链机器人有限责任公司**
**销售联系（Tel）：18090080872**

----- ----- ----- ----- -----

| 版本号 | 修改内容 | 修改日期 | 修改人 |
| :---: | :---: | :---: | :---: |
| V1.0 | 完成说明文档初步全部撰写 | 2026.5.28 | 刘鑫 |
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
  - [3.1 在自有 C++ 项目中接入](#31-在自有-c-项目中接入)
  - [3.2 推荐构建方式：CMake Presets](#32-推荐构建方式cmake-presets)
  - [3.3 传统编译方式](#33-传统编译方式)
  - [3.4 Windows 调试版库](#34-windows-调试版库)
- [四．SDK接口说明](#四sdk接口说明)
  - [4.1 接口通用规则](#41-接口通用规则)
  - [4.2 连接管理接口](#42-连接管理接口)
    - [4.2.1 connect_robot - 创建机械臂双端口连接控制句柄](#421-connect_robot---创建机械臂双端口连接控制句柄)
    - [4.2.2 disconnect_robot - 关闭机械臂通信句柄](#422-disconnect_robot---关闭机械臂通信句柄)
    - [4.2.3 get_connection_status - 获取控制器连接状态](#423-get_connection_status---获取控制器连接状态)
    - [4.2.4 get_controller_network_config - 获取控制器网络配置](#424-get_controller_network_config---获取控制器网络配置)
    - [4.2.5 set_controller_network_config - 设置控制器网络配置](#425-set_controller_network_config---设置控制器网络配置)
  - [4.3 日志管理接口](#43-日志管理接口)
    - [4.3.1 log_download_by_quantity - 保存日志到文件](#431-log_download_by_quantity---保存日志到文件)
    - [4.3.2 set_log_level - 设置日志级别](#432-set_log_level---设置日志级别)
  - [4.4 基础状态查询接口](#44-基础状态查询接口)
    - [4.4.1 get_current_position - 获取机械臂当前坐标信息](#441-get_current_position---获取机械臂当前坐标信息)
    - [4.4.2 get_robot_running_state - 获取机器人运行状态](#442-get_robot_running_state---获取机器人运行状态)
    - [4.4.3 get_servo_state - 获取伺服状态](#443-get_servo_state---获取伺服状态)
    - [4.4.4 get_current_mode - 获取机器人当前模式](#444-get_current_mode---获取机器人当前模式)
    - [4.4.5 get_robot_dh_param - 获取机械臂DH参数](#445-get_robot_dh_param---获取机械臂dh参数)
    - [4.4.6 get_library_version - 读取机械臂软件信息](#446-get_library_version---读取机械臂软件信息)
    - [4.4.7 get_robot_joint_param - 获取指定关节配置参数](#447-get_robot_joint_param---获取指定关节配置参数)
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
    - [4.5.1 clear_error - 清除系统错误](#451-clear_error---清除系统错误)
    - [4.5.2 set_servo_state - 设置伺服就绪状态](#452-set_servo_state---设置伺服就绪状态)
    - [4.5.3 set_servo_poweron - 设置伺服上电状态](#453-set_servo_poweron---设置伺服上电状态)
    - [4.5.4 set_servo_poweroff - 设置伺服下电状态](#454-set_servo_poweroff---设置伺服下电状态)
    - [4.5.5 set_speed - 设置速度](#455-set_speed---设置速度)
    - [4.5.6 restore_default_param_DH - 恢复机械臂默认DH参数](#456-restore_default_param_dh---恢复机械臂默认dh参数)
    - [4.5.7 set_cartesian_params - 设置机器人笛卡尔参数](#457-set_cartesian_params---设置机器人笛卡尔参数)
    - [4.5.8 restore_network_factory_settings - 恢复网络出厂设置](#458-restore_network_factory_settings---恢复网络出厂设置)
    - [4.5.9 set_robot_joint_param - 设置当前机器人关节参数](#459-set_robot_joint_param---设置当前机器人关节参数)
    - [4.5.10 set_controller_ip - 配置控制器有线网口IP](#4510-set_controller_ip---配置控制器有线网口ip)
    - [4.5.11 set_robot_dh_param - 设置机器人 DH 参数](#4511-set_robot_dh_param---设置机器人-dh-参数)
    - [4.5.12 set_zero_pos_deviation - 设置零位偏差](#4512-set_zero_pos_deviation---设置零位偏差)
    - [4.5.13 set_axis_zero_position - 指定关节当前位置为零位/标定当前状态下的零位](#4513-set_axis_zero_position---指定关节当前位置为零位标定当前状态下的零位)
    - [4.5.14 set_receive_error_or_warnning_message_callback - 设置错误警告回调](#4514-set_receive_error_or_warnning_message_callback---设置错误警告回调)
  - [4.6 六维力传感器查询接口](#46-六维力传感器查询接口)
    - [4.6.1 set_six_dimensional_force_communication_params - 设置六维力传感器通讯参数](#461-set_six_dimensional_force_communication_params---设置六维力传感器通讯参数)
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
    - [4.8.6 get_joint_temperature - 获取各关节电机温度](#486-get_joint_temperature---获取各关节电机温度)
  - [4.9 作业运动控制接口](#49-作业运动控制接口)
    - [4.9.1 job_create - 创建作业文件名](#491-job_create---创建作业文件名)
    - [4.9.2 job_open - 打开指定作业文件](#492-job_open---打开指定作业文件)
    - [4.9.3 job_insert_moveJ - 作业里添加关节空间运动](#493-job_insert_movej---作业里添加关节空间运动)
    - [4.9.4 job_insert_moveL - 作业里添加笛卡尔空间直线运动](#494-job_insert_movel---作业里添加笛卡尔空间直线运动)
    - [4.9.5 job_insert_moveC - 作业里添加笛卡尔空间圆弧运动](#495-job_insert_movec---作业里添加笛卡尔空间圆弧运动)
    - [4.9.6 job_run - 启动指定作业文件](#496-job_run---启动指定作业文件)
    - [4.9.7 job_get_all_jobfile_name - 获取全部作业文件名](#497-job_get_all_jobfile_name---获取全部作业文件名)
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
    - [4.11.10 get_target_coord_pos_value - 获取目标坐标位置值](#41110-get_target_coord_pos_value---获取目标坐标位置值)
    - [4.11.11 get_local_pos_p_value - 获取本地位置变量 P 值](#41111-get_local_pos_p_value---获取本地位置变量-p-值)
    - [4.11.12 set_default_cartesian_params - 设置笛卡尔参数为默认值](#41112-set_default_cartesian_params---设置笛卡尔参数为默认值)
  - [4.12 工具手相关接口](#412-工具手相关接口)
    - [4.12.1 set_tool_hand_number - 设置工具手编号](#4121-set_tool_hand_number---设置工具手编号)
    - [4.12.2 get_tool_hand_number - 获取当前工具手编号](#4122-get_tool_hand_number---获取当前工具手编号)
    - [4.12.3 set_tool_hand_param - 设置工具手参数](#4123-set_tool_hand_param---设置工具手参数)
    - [4.12.4 get_tool_hand_param - 获取当前工具手参数](#4124-get_tool_hand_param---获取当前工具手参数)
    - [4.12.5 set_tool_coordinate_range - 设置工具包络球参数（工具坐标范围参数）](#4125-set_tool_coordinate_range---设置工具包络球参数工具坐标范围参数)
    - [4.12.6 get_tool_coordinate_range - 获取工具包络球参数（工具坐标范围参数）](#4126-get_tool_coordinate_range---获取工具包络球参数工具坐标范围参数)
  - [4.13 示教操作接口](#413-示教操作接口)
    - [4.13.1 robot_start_jogging - 开始点动](#4131-robot_start_jogging---开始点动)
    - [4.13.2 robot_stop_jogging - 停止点动](#4132-robot_stop_jogging---停止点动)
  - [4.14 全局路点管理接口](#414-全局路点管理接口)
    - [4.14.1 set_global_position - 新增/设置全局路点](#4141-set_global_position---新增设置全局路点)
    - [4.14.2 get_global_position - 查询全局 GP 点位](#4142-get_global_position---查询全局-gp-点位)
    - [4.14.3 set_global_string - 设置全局字符串变量](#4143-set_global_string---设置全局字符串变量)
    - [4.14.4 get_global_string - 获取全局字符串变量](#4144-get_global_string---获取全局字符串变量)
    - [4.14.5 get_global_sync_position - 获取全局同步位置](#4145-get_global_sync_position---获取全局同步位置)
    - [4.14.6 get_global_variant - 获取全局变量](#4146-get_global_variant---获取全局变量)
  - [4.15 模式与 IO 控制接口](#415-模式与-io-控制接口)
    - [4.15.1 set_current_mode - 设置机器人模式（切换示教模式和运动模式）](#4151-set_current_mode---设置机器人模式切换示教模式和运动模式)
    - [4.15.2 set_digital_output - 设置数字 IO 输出](#4152-set_digital_output---设置数字-io-输出)
    - [4.15.3 get_digital_output - 查询数字 IO 输出](#4153-get_digital_output---查询数字-io-输出)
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
    - [4.18.1 queue_motion_set_status - 打开、关闭队列运动模式](#4181-queue_motion_set_status---打开关闭队列运动模式)
    - [4.18.2 queue_motion_push_back_moveJ - 队列运动模式的本地队列最后插入一条move J运动](#4182-queue_motion_push_back_movej---队列运动模式的本地队列最后插入一条move-j运动)
    - [4.18.3 queue_motion_push_back_moveL - 队列运动模式的本地队列最后插入一条move L运动](#4183-queue_motion_push_back_movel---队列运动模式的本地队列最后插入一条move-l运动)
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
    - [4.20.3 RobotModel<DOF> - 构造与基础查询](#4203-robotmodeldof---构造与基础查询)
    - [4.20.4 set_tool - 工具手变换（TCP 相对法兰）](#4204-set_tool---工具手变换tcp-相对法兰)
    - [4.20.5 fk - 正运动学解算](#4205-fk---正运动学解算)
    - [4.20.6 ik - 逆运动学解算](#4206-ik---逆运动学解算)
    - [4.20.7 选解与 form 分支](#4207-选解与-form-分支)
    - [4.20.8 arm_angle_of - 关节角转臂角 ψ（仅 7 轴）](#4208-arm_angle_of---关节角转臂角-ψ仅-7-轴)
    - [4.20.9 ik_all - 逆解全解枚举](#4209-ik_all---逆解全解枚举)
    - [4.20.10 arm_angle_ranges - 臂角可行区间（仅 7 轴）](#42010-arm_angle_ranges---臂角可行区间仅-7-轴)
    - [4.20.11 ik_arm_angle_samples - 臂角采样求解（仅 7 轴）](#42011-ik_arm_angle_samples---臂角采样求解仅-7-轴)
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

本说明文档为四川天链机器人股份有限公司研发生产的超轻量协作机器人TCB系列C++开发包SDK使用说明文档，通过该文档，用户能够更好使用SDK控制TCB机械臂执行相应任务，更加便捷地进行二次开发。

# 二．支持的操作系统、软件版本与运行依赖

1. 操作系统：Linux（x86_64 / ARM64）、Windows（x64）。

2. 语言标准与编译器：C++17；Linux 侧使用 GCC 11 及以上（Ubuntu 22.04 自带版本，发布产物即由该工具链构建），ARM64 交叉编译使用 `gcc-aarch64-linux-gnu` / `g++-aarch64-linux-gnu`（同为 GCC 11）；Windows 侧使用 MSVC（发布产物由 Visual Studio 2026 构建，本地开发 preset 使用 Visual Studio 18 2026 生成器）。

3. Linux 编译与运行库基线：发布产物在 Ubuntu 22.04 环境下构建，编译与运行依赖 glibc 2.35 及以上、libstdc++ 3.4.30 及以上（即 Ubuntu 22.04 自带的 GCC 11 运行库），可直接运行在 Ubuntu 22.04 及以上的 x86_64 / ARM64 发行版；程序另需链接 `libpthread`。

4. Windows 运行库：Release 版动态链接 MSVC 运行库，目标机器需安装 Microsoft Visual C++ 2015–2022 可再发行组件包（`msvcp140.dll` / `vcruntime140.dll` / `vcruntime140_1.dll`）；Debug 版依赖 Visual Studio 的调试运行库，仅安装了 Visual Studio 的机器可用，不随分发包提供。

# 三．工程接入与编译

**注意：每一次修改代码后，需要进行编译，才能进行使用。**

## 3.1 在自有 C++ 项目中接入

交付目录中 `include/` 为对外头文件、`lib/` 为各平台库（完整目录组成见分发包内 README 的「目录结构」一节）。使用 SDK 只需一行 `#include`：

```cpp
#include "tl_api.h"  // SDK 汇总头（namespace tl）

using namespace tl;  // 或显式 tl:: 前缀
```

编译时把 `01-头文件/include/` 加入头文件包含路径，并链接 `02-库文件/<平台>/` 下的 `libtl_host.so`（Linux）/ `tl_host.lib`（Windows）。

> 若使用 install 分发包布局，则对应为 `include/` 与 `lib/<平台>/`。

## 3.2 推荐构建方式：CMake Presets

工程提供 `CMakePresets.json`，一键配置和编译。**以下命令需在 `04-示例/cpp/` 目录下执行**（preset 的源码目录即此目录）：

**Linux x86_64：**

```bash
cmake --preset linux-native
cmake --build --preset linux-native
```

**Linux ARM64（交叉编译）：**

```bash
cmake --preset linux-arm64
cmake --build --preset linux-arm64
```

**Windows（Visual Studio x64 Release）：**

```powershell
cmake --preset windows-x86
cmake --build --preset windows-x86
```

运行时 CMake 已自动嵌入 RPATH（Linux）或拷贝 DLL 到输出目录（Windows），无需额外设置。

## 3.3 传统编译方式

**Linux：**

```bash
g++ -std=c++17 my_program.cpp -o my_program -I"01-头文件/include" "02-库文件/linux-x86/libtl_host.so" -lpthread
export LD_LIBRARY_PATH="02-库文件/linux-x86:$LD_LIBRARY_PATH"
./my_program
```

**Windows（MSVC）：**

```powershell
cl /EHsc /std:c++17 /utf-8 my_program.cpp /I"01-头文件\include" "02-库文件\windows\tl_host.lib"
```

> `/utf-8` 建议必加：SDK 头文件为 UTF-8 且含大量中文注释，缺此选项时 zh-CN 控制台会刷 C4819（开 `/WX` 则直接失败）。

编译后需将 `tl_host.dll` 放在与可执行文件同一目录或 `PATH` 中。

**Windows（MinGW）：**

```bash
g++ -std=c++17 my_program.cpp -o my_program.exe -I"01-头文件/include" "02-库文件/windows/tl_host.dll"
```

## 3.4 Windows 调试版库

需要在调试器中单步跟踪 SDK 内部调用时，改用 `02-库文件/windows/debug/` 下的库（自建的调试版程序须与调试版库配套使用）：

```powershell
cl /EHsc /MDd /Od /Zi /std:c++17 my_program.cpp /I.\include .\lib\windows\debug\tl_host.lib
```

调试版依赖 Visual Studio 的调试运行库（仅装了 Visual Studio 的机器可用），并把同目录下的 `tl_host.pdb` 放在 `tl_host.dll` 旁，调试器才能定位到库内代码。正式发布请使用 `02-库文件/windows/` 下的 Release 版库。Linux 平台只提供 Release 版库。

# 四．SDK接口说明

**除特殊说明外，否则默认所有接口在不同模式下通用。**

## 4.1 接口通用规则

1. **头文件包含**：使用C++接口需包含 include/tl_interface.h 等对应头文件。

2. **句柄要求**：除标注为本地计算、无需连接控制器的接口外，接口的第一个参数为 connect_robot 返回的有效 SOCKETFD（即 int 类型）。

3. **返回值约定**：

    -   0（SUCCESS）：执行成功

    -   非 0：执行失败，具体错误码见附录。

4.  **数据结构**：

    -   向量类型：std::vector< double >或 std::vector< int >。

    -   结构体类型：ModbusMasterParameter、MoveCmd、RobotDHParam、ToolParam等。

5.  **坐标系约定**：

    -   0：关节坐标系（Joint）

    -   1：直角坐标系（Cartesian）

    -   2：工具坐标系（Tool）

    -   3：用户坐标系（User）

6.  **端口分工**：

    -   6001（指令端口）：常规接口通道 —— 运动指令、IO、作业、Modbus、坐标查询等。

    -   7000（实时端口）：伺服高频与实时状态通道 —— `open_servoJ` / `set_servoJ_pos` / `close_servoJ`（10ms 周期透传）、周期同步速度 / 周期同步扭矩（CSV / CST，见 5.1.4 ~ 5.1.10）、伺服插值（见 5.2 节）、恒力驻留（见 5.3 节）。

    -   仅做常规运动控制时只需连接 6001 端口；使用上述 7000 端口功能时才需额外连接 7000，两者分别返回独立句柄。

    -   7000 端口的 servoJ 会话由 servoJ 透传、周期同步速度（CSV）、周期同步扭矩（CST）、伺服插值、恒力驻留五组接口共用，**任意时刻只能开启其中一组**，切换前必须先关闭当前组（详见 5.1.4 / 5.1.7 节互斥说明、5.2 节使用限制与 5.3 节互斥说明）。

7.  **上电 / 下电**：上电必须分两步——`set_servo_state(socketFd, 1)`（伺服就绪，即 ServoState::READY）→ 延时 500ms → `set_servo_poweron(socketFd)`（上电使能）；下电调用 `set_servo_poweroff(socketFd)`。上电或切换运行模式后建议延时 2s 再下发运动指令。下电后网络会自动断开，此时 `disconnect_robot` 返回 -1 属正常现象，无需处理。

8.  **清错后恢复**：清除错误后不能直接上电，须按顺序操作：`clear_error` → `set_servo_poweroff` → `set_servo_state(socketFd, 1)` → `set_servo_poweron`。

9. **运动控制特点**：

    -   非阻塞：`robot_movej` / `robot_movel` 下发后立即返回，需自行等待到位（可轮询 `get_robot_running_state`，或延时足够时间）。

    -   队列运动：`queue_motion_set_status(socketFd, true)` 打开时会在控制器侧执行上电，成功后需延时 2s 等待状态就绪（否则运动时可能猛冲），再逐条 `queue_motion_push_back_moveJ/moveL` 添加轨迹点，最后由 `queue_motion_send_to_controller(socketFd, size)` 一次性下发。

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

**相关示例代码：examples\\cpp\\ex_connect.cpp**

### 4.2.1 connect_robot - 创建机械臂双端口连接控制句柄

**方法**： SOCKETFD connect_robot(const std::string& ip, const std::string& port);

**功能描述**：建立与机械臂控制器的网络通信通道。需要分别连接指令端口（6001）和实时端口（7000）以获得两个独立的句柄。

**参数**：

-   ip：机械臂控制器 IP 地址，例如 "192.168.1.13"。

-   port：端口号字符串，指令通道 "6001"，实时跟踪通道 "7000"。

**返回值**：

-   '> 0：成功，返回套接字句柄。

-   <=0：失败，返回负错误码。

**使用示例**：
```cpp
    // 连接控制器
    std::cout << "[INFO] 连接控制器..." << std::endl;
    auto socket_fd = tl::connect_robot(ip, port);
    if (socket_fd < 0) {
        std::cerr << "[ERROR] 连接失败，程序退出!"<< std::endl;
        return -1;
    }
    std::cout << "[INFO] 连接成功 (socket=" << socket_fd << ")" << std::endl;

    std::cout << "[INFO] 延时2s" << std::endl;
    std::this_thread::sleep_for(std::chrono::milliseconds(2000));
```

### 4.2.2 disconnect_robot - 关闭机械臂通信句柄

**方法**： Result disconnect_robot(SOCKETFD socketFd);

**功能描述**： 安全关闭指定的网络连接，释放资源。

**参数**：

-   socketFd：要关闭的句柄。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：
```cpp
    // 断开控制器连接
    std::cout << "[INFO] 断开控制器连接..." << std::endl;
    auto ret = tl::disconnect_robot(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 断开连接失败，程序退出!"<< std::endl;
        return -1;
    }
    std::cout << "[INFO] 断开连接成功" << std::endl;

    return 0;
```

### 4.2.3 get_connection_status - 获取控制器连接状态

**方法**：Result get_connection_status(SOCKETFD socketFd);

**功能描述**：获得控制器连接状态。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：
```cpp
    // 获取控制器连接状态
    std::cout << "[INFO] 获取控制器连接状态..." << std::endl;
    auto conn_ret = tl::get_connection_status(socket_fd);
    if (conn_ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取连接状态失败，错误码: " << conn_ret << std::endl;
    } else {
        std::cout << "[INFO] 连接状态正常 (status=" << conn_ret << ")" << std::endl;
    }
```

### 4.2.4 get_controller_network_config - 获取控制器网络配置

**方法**：Result get_controller_network_config(SOCKETFD socketFd, std::string& name, std::string& address,std::string& gateway, std::string& dns);

**功能描述**：获取控制器当前的网络配置信息。

**参数**：

-   socketFd：已连接的句柄。

-   name：网络接口名称。

-   address：IP地址

-   gateway：网关地址

-   dns：DNS地址

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：
```cpp
    // 获取控制器网络配置
    std::cout << "[INFO] 获取控制器网络配置..." << std::endl;
    std::string net_name, net_address, net_gateway, net_dns;
    auto net_ret = tl::get_controller_network_config(socket_fd, net_name, net_address, net_gateway, net_dns);
    if (net_ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取控制器网络配置失败，错误码: " << net_ret << std::endl;
    } else {
        std::cout << "[INFO] 网络接口: " << net_name
                  << "，IP: " << net_address
                  << "，网关: " << net_gateway
                  << "，DNS: " << net_dns << std::endl;
    }
```


### 4.2.5 set_controller_network_config - 设置控制器网络配置

**方法**：Result set_controller_network_config(SOCKETFD socketFd, const std::string& name, const std::string& ip, const std::string& gateway, const std::string& dns);

**功能描述**：设置控制器的网络配置信息。

**参数**：

-   socketFd：已连接的句柄。

-   name：要修改的网络接口名称

-   ip：新的 IP 地址

-   gateway：网关地址，传空字符串表示不配置网关

-   dns：DNS 服务器地址，传空字符串表示不配置 DNS

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：
```cpp
    // 设置控制器网络配置（危险操作，默认注释）
    // ⚠️ 危险: 错误配置会导致控制器网络断连，且可能无法重新连接
    // 取消下面代码的注释前，请确认 name/IP/网关/DNS 参数正确，
    // 并将 IP 改为你实际想要配置的地址（网关/DNS 传空字符串表示不配置）
    //
    // std::cout << "[INFO] 设置控制器网络配置..." << std::endl;
    // auto set_ret = tl::set_controller_network_config(socket_fd, "eth0", "192.168.1.14", "", "");
    // if (set_ret != tl::Result::SUCCESS) {
    //     std::cerr << "[ERROR] 设置控制器网络配置失败，错误码: " << set_ret << std::endl;
    // } else {
    //     std::cout << "[INFO] 设置控制器网络配置成功，新IP: 192.168.1.14" << std::endl;
    // }
```

## 4.3 日志管理接口

**头文件：include/tl_interface.h**

**相关示例代码：examples\\cpp\\ex_log_download.cpp**

### 4.3.1 log_download_by_quantity - 保存日志到文件

**方法**：Result log_download_by_quantity(SOCKETFD socketFd, int counts,const std::string& directoryPath);

**功能描述**：从控制器下载指定数量的日志条目并保存到本地文件。

**参数**：

-   socketFd：已连接的句柄。

-   counts：文件数量

-   directoryPath：目录的完整路径，字符串格式

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：
```cpp
    // 下载日志

    std::cout << "[INFO] 开始下载日志..." << std::endl;
    auto ret = log_download_by_quantity(socket_fd, count, log_path);
    if (ret != Result::SUCCESS) {
        std::cerr << "[ERROR] 日志下载失败，程序退出!" << std::endl;
        return -1;
    }
    std::cout << "[INFO] 日志下载完成" << std::endl;
```


### 4.3.2 set_log_level - 设置日志级别

**方法**：void set_log_level(LogLevel level);

**功能描述**：设置 SDK 本地库的全局日志输出级别。该接口为本地配置，**无需连接控制器**（不依赖 socket_fd）；设置后仅输出级别 ≥ 当前级别的日志，默认级别为 `INFO`（一般）。

**参数**：

-   level：日志级别，取值见下表 LogLevel 枚举。

**LogLevel 枚举说明**：

| 枚举值 | 数值 | 说明 |
| :---: | :---: | :---: |
| DEBUG | 0 | 调试：输出全部日志（最详细），用于问题排查 |
| INFO | 1 | 一般：输出常规信息（系统默认级别） |
| WARNING | 2 | 警告：仅输出警告及以上级别的日志 |
| ERROR | 3 | 错误：仅输出错误级别的日志（最精简） |

**返回值**：

-   无（void，不返回任何值）。

**使用示例**：
```cpp
    // 仅输出警告和错误信息（减少日志量）
    tl::set_log_level(tl::WARNING);

    // 输出全部日志（最详细，便于调试）
    tl::set_log_level(tl::DEBUG);
```

## 4.4 基础状态查询接口

**头文件：include/tl_interface.h**
**相关示例代码：examples\\cpp\\ex_info_query.cpp**

### 4.4.1 get_current_position - 获取机械臂当前坐标信息

**方法**：Result get_current_position(SOCKETFD socketFd, Coord coord, std::vector< double >& pos);

**功能描述**：获取机械臂当前在指定坐标系下的位置数据。

**参数**：

-   socketFD：已连接的句柄。

-   coord 坐标系 Coord::JOINT / Coord::BASE / Coord::TOOL / Coord::USER（分别对应关节，直角，工具，用户）。

-   pos：输出参数，存储位置数据（长度自动适配）；需要说明，当坐标系为直角坐标系时，返回 [X,Y,Z,RX,RY,RZ]（mm, rad），姿态角统一为弧度，与运动指令的弧度契约一致。

**返回值**：

-   0：成功。

-   非 0：失败。

**使用示例**：
```cpp
    // ----获取机械臂当前坐标----
    std::cout << "[INFO] **********获取机械臂当前坐标**********" << std::endl;
    tl::Coord coord = tl::Coord::JOINT;
    std::vector<double> current_position;
    auto ret = tl::get_current_position(socket_fd, coord, current_position);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取机械臂当前坐标失败，程序退出!" << std::endl;
        return -1;
    }
    std::cout << "[INFO] 机械臂当前坐标: ";
    for (const auto& pos : current_position) {
        std::cout << pos << " ";
    }
    std::cout << std::endl;
    std::cout << std::endl;
```

### 4.4.2 get_robot_running_state - 获取机器人运行状态

**方法**：Result get_robot_running_state(SOCKETFD socketFd, RunState& status);

**功能描述**：获取当前作业文件的运行状态，执行前需要延时0.1秒。

**参数**：

-   socketFd：已连接的句柄。

-   status 输出：RunState::STOP（停止）/ RunState::PAUSE（暂停）/ RunState::RUNNING（运行）

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----获取机械臂运行状态----
    std::cout << "[INFO] **********获取机械臂运行状态**********" << std::endl;
    tl::RunState status;
    ret = tl::get_robot_running_state(socket_fd, status);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取机械臂运行状态失败，程序退出!" << std::endl;
        return -1;
    }
    switch (status)
    {
        case tl::RunState::STOP:
            std::cout << "[INFO] 机械臂处于停止状态 (status = " << static_cast<int>(status) << ")" << std::endl;
            break;
        case tl::RunState::PAUSE:
            std::cout << "[INFO] 机械臂处于暂停状态 (status = " << static_cast<int>(status) << ")" << std::endl;
            break;
        case tl::RunState::RUNNING:
            std::cout << "[INFO] 机械臂处于运行状态 (status = " << static_cast<int>(status) << ")" << std::endl;
            break;
        default:
            break;
    }
    std::cout << std::endl;
```

### 4.4.3 get_servo_state - 获取伺服状态

**方法**：Result get_servo_state(SOCKETFD socketFd, ServoState& status);

**功能描述**：获取机械臂当前伺服状态信息。

**参数**：

-   socketFd：已连接的句柄。

-   status 输出：ServoState::STOP / READY / ALARM / RUNNINGstatus (分别对应停止状态, 就绪状态, 报警状态, 运行状态)

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
  // 2. 检查伺服状态
  tl::ServoState state;
  auto ret = tl::get_servo_state(socket_fd, state);
  if (ret != tl::Result::SUCCESS) {
    std::cerr << "[ERROR] 获取伺服状态失败: " << ret << std::endl;
    return;
  }
  std::cout << "  [信息] 当前伺服状态: " << static_cast<int>(state)
            << " (STOP=停止 READY=就绪 ALARM=报警 RUNNING=运行)" << std::endl;

  if (state == tl::ServoState::ALARM) {
    std::cerr << "[ERROR] 伺服处于报警状态，无法上电，请排查报警原因后重试" << std::endl;
    return;
  }

  if (state == tl::ServoState::RUNNING) {
    std::cout << "[INFO] 机械臂已在使能上电状态" << std::endl;
    return;
  }

  // 3. 上电流程
  if (state == tl::ServoState::STOP) {
    std::cout << "  [信息] 伺服处于停止状态，设置就绪..." << std::endl;
    ret = tl::set_servo_state(socket_fd, tl::ServoState::READY);
    if (ret != tl::Result::SUCCESS && ret != tl::Result::OPERATION_NOT_ALLOWED) {
      std::cerr << "[ERROR] 设置伺服就绪失败: " << ret << std::endl;
      return;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
  }
```

### 4.4.4 get_current_mode - 获取机器人当前模式

**方法**：Result get_current_mode(SOCKETFD socketFd, RobotMode& mode);

**功能描述**：获取机械臂当前模式。

**参数**：

-   socketFd：已连接的句柄。

-   mode 输出：RobotMode::TEACH（示教）/ RobotMode::REMOTE（远程）/ RobotMode::RUN（运行）

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
        // 先获取当前模式
        tl::RobotMode current_mode;
        tl::Result ret = tl::get_current_mode(sock, current_mode);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取当前模式失败: " << ret << std::endl;
            tl::disconnect_robot(sock);
            return -1;
        }
        std::cout << "  [信息] 当前模式: " << static_cast<int>(current_mode) << " (RobotMode::TEACH/REMOTE/RUN)" << std::endl;
```

### 4.4.5 get_robot_dh_param - 获取机械臂DH参数

**方法**：Result get_robot_dh_param(SOCKETFD socketFd, RobotDHParam& param);

**功能描述**：获取机械臂当前的 DH 几何参数（运动学标定数据）。

**参数**：

-   socketFd：已连接的句柄。

-   param：输出参数，RobotDHParam 结构体，主要成员：

    -   alpha[7]：1-7 轴 DH 参数 alpha，单位 deg

    -   a[7]：1-7 轴 DH 参数 a，单位 mm

    -   theta[7]：1-7 轴 DH 参数 theta，单位 deg

    -   d[7]：1-7 轴 DH 参数 d，单位 mm

    -   eulerAngle：欧拉角模式

    -   mountingAngle：机器人安装角度，单位 deg

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取机械臂DH参数
    std::cout << "[INFO] **********获取机械臂DH参数**********" << std::endl;
    tl::RobotDHParam dh_params;
    auto ret = tl::get_robot_dh_param(socket_fd, dh_params);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取机械臂DH参数失败，程序退出!" << std::endl;
        return -1;
    }
    std::cout << "[INFO] 机械臂DH参数: ";
    std::cout << "alpha=[";
    for (int i = 0; i < 6; ++i) std::cout << (i ? "," : "") << dh_params.alpha[i];
    std::cout << "], a=[";
    for (int i = 0; i < 6; ++i) std::cout << (i ? "," : "") << dh_params.a[i];
    std::cout << "], theta=[";
    for (int i = 0; i < 6; ++i) std::cout << (i ? "," : "") << dh_params.theta[i];
    std::cout << "], d=[";
    for (int i = 0; i < 6; ++i) std::cout << (i ? "," : "") << dh_params.d[i];
    std::cout << "], eulerAngle=" << dh_params.eulerAngle
              << ", mountingAngle=" << dh_params.mountingAngle << std::endl;
    std::cout << std::endl;
```

### 4.4.6 get_library_version - 读取机械臂软件信息

**方法**：std::string get_library_version();

**功能描述**：获取 SDK 库版本信息。

**参数**：

-   无

**返回值**：

-   非空字符串：成功，返回版本信息字符串，格式 "<sdk版本>(Base:<base版本>)"，如 "V3.0.1-alpha.1-...-20260827(Base:2.0.4-...)"。

-   空字符串：失败（库未正确加载）。

**使用示例**：
```cpp
    // 获取 SDK 版本
    std::string version = tl::get_library_version();
    std::cout << "[INFO] SDK 版本: " << version << std::endl;
```

### 4.4.7 get_robot_joint_param - 获取指定关节配置参数

**方法**：Result get_robot_joint_param(SOCKETFD socketFd, int id, RobotJointParam& param);

**功能描述**：获取指定关节的运动与硬件参数（减速比、编码器分辨率、限位、转速等）。

**参数**：

-   socketFd：已连接的句柄。

-   id：关节编号，取值范围 [1,6]（6 轴，对应 J1~J6）；7 轴为 [1,7]（对应 J1~J7）。

-   param：输出参数，RobotJointParam 结构体，主要成员：

    -   reduceRatio：减速比

    -   encoderResolution：编码器分辨率数值

    -   maxAcc：最大加速度

    -   maxDec：最大减速度

    -   maxPos：正向软限位

    -   minPos：负向软限位

    -   maxRotSpeed：最大转速

    -   ratedRotSpeed：电机额定转速

    -   motorDirection：电机方向

    -   axisDirection：关节轴正方向

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取指定关节参数
    std::cout << "[INFO] **********获取指定关节参数**********" << std::endl;
    int joint_id = 1;  // J1 轴
    tl::RobotJointParam joint_param;
    ret = tl::get_robot_joint_param(socket_fd, joint_id, joint_param);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取关节" << joint_id << "参数失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[INFO] 关节" << joint_id << "参数:" << std::endl;
    std::cout << "  减速比=" << joint_param.reduceRatio
              << ", 额定转速=" << joint_param.ratedRotSpeed
              << ", 最大加速度=" << joint_param.maxAcc
              << ", 电机方向=" << joint_param.motorDirection
              << ", 正向软限位=" << joint_param.maxPos
              << ", 负向软限位=" << joint_param.minPos << std::endl;
    std::cout << std::endl;
```
### 4.4.8 query_joint_software_version - 查询指定关节（轴）的软件版本号

**方法**：Result query_joint_software_version(SOCKETFD socketFd, int axisNum, std::string& version_string);

**功能描述**：查询指定关节（轴）的软件版本号（SDO 0x100A）。

**参数**：

-   socketFd：已连接的句柄。

-   axisNum：轴编号。

-   version_string：输出参数，用于接收查询到的软件版本号字符串。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询关节软件版本号
    std::cout << "[INFO] **********查询关节软件版本号**********" << std::endl;
    {
        int query_axis = 1;  // 查询 J1 轴
        std::string joint_version;
        auto ret = tl::query_joint_software_version(socket_fd, query_axis, joint_version);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 查询关节" << query_axis << "软件版本号失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 关节" << query_axis << "软件版本号: " << joint_version << std::endl;
        }
    }
    std::cout << std::endl;
```

### 4.4.9 get_robot_state - 获取机器人整体状态

**方法**：Result get_robot_state(SOCKETFD socketFd, RobotState param);

**功能描述**：通过 7000 端口查询机器人整体状态。需要连接 7000 端口。

**参数**：

-   socketFd：已连接的句柄（7000 端口）。

-   param：RobotState 结构体（输入配置），主要成员：

    -   channel：查询的通道，最多 9 个通道

    -   stop：为 true 时停止持续发送

    -   mode：0-查询只回复一次，1-查询持续回复

    -   interval：仅 mode=1 时有效，回复时间范围 [10,60000] ms

    -   ioState：查询 IO

    -   position：0-关节坐标，1-基坐标

    -   dataildmotionpos：机械臂的运动点位

    -   programRunStatus：运行状态

    -   servoStatus：伺服状态

    -   operationMode：操作模式

    -   globalSpeed：全局速度

    -   syncPosition：外部轴坐标

    -   jointSpeed：关节速度

    -   jointTorque：关节力矩

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 回调函数：收到控制器状态时被调用（在独立线程中触发，不能做耗时操作）
    void on_robot_state(const char* message)
    {
        if (message != nullptr) {
            std::cout << "[回调] 收到状态: " << message << std::endl;
        }
    }

    // ----查询机器人状态与注册状态回调（7000 端口，需先连接）----
    std::cout << "[INFO] **********查询机器人状态（7000 端口）**********" << std::endl;
    {
        std::string port_7000 = "7000";
        auto sock_7000 = tl::connect_robot(ip, port_7000);
        if (sock_7000 < 0) {
            std::cerr << "[ERROR] 连接 7000 端口失败，错误码: " << sock_7000 << std::endl;
        } else {
            std::cout << "[INFO] 7000 端口连接成功 (socket=" << sock_7000 << ")" << std::endl;

            // 注册状态回调（回调在独立线程触发，不能做耗时操作）
            ret = tl::robot_state_callback(sock_7000, on_robot_state);
            if (ret != tl::Result::SUCCESS) {
                std::cerr << "[ERROR] 注册状态回调失败，错误码: " << ret << std::endl;
            } else {
                std::cout << "[INFO] 状态回调注册成功" << std::endl;
            }

            // 查询机器人状态（单次回复）
            tl::RobotState robot_state;
            robot_state.channel = 1;
            robot_state.stop = false;
            robot_state.mode = 0;             // 0-查询只回复一次 1-持续回复
            robot_state.interval = 1000;
            robot_state.position = 0;         // 0-关节坐标 1-直角坐标
            robot_state.servoStatus = true;
            robot_state.programRunStatus = true;
            ret = tl::get_robot_state(sock_7000, robot_state);
            if (ret != tl::Result::SUCCESS) {
                std::cerr << "[ERROR] 查询机器人状态失败，错误码: " << ret << std::endl;
            } else {
                std::cout << "[INFO] 状态查询请求已发送，等待回调..." << std::endl;
                std::this_thread::sleep_for(std::chrono::seconds(1));
            }

            // 停止持续推送并断开 7000
            tl::RobotState stop_param;
            stop_param.channel = 1;
            stop_param.stop = true;
            tl::get_robot_state(sock_7000, stop_param);
            tl::disconnect_robot(sock_7000);
            std::cout << "[INFO] 7000 端口已断开" << std::endl;
        }
    }
    std::cout << std::endl;
```

### 4.4.10 get_robot_type - 获取机器人类型

**方法**：Result get_robot_type(SOCKETFD socketFd, RobotType& type);

**功能描述**：获取机器人类型（枚举重载）。返回 RobotType 枚举，标识机器人机械结构类型。

**参数**：

-   socketFd：已连接的句柄。

-   type：输出参数，RobotType 枚举，常用取值如下表：

**RobotType 枚举说明**：

| 枚举值 | 数值 | 说明 |
| :---: | :---: | :---: |
| NONE | 5 | 未使用 |
| SIX_AXIS_SERIAL | 6 | 六轴串联多关节 |
| FOUR_AXIS_SCARA | 7 | 四轴 SCARA |
| FOUR_AXIS_PALLETIZING | 8 | 四轴码垛 |
| FOUR_AXIS_SERIAL | 9 | 四轴机器人 |
| SINGLE_AXIS | 10 | 一轴机器人 |
| FIVE_AXIS_SERIAL | 11 | 五轴机器人 |
| SIX_AXIS_COLLABORATIVE | 12 | 六轴协作 |
| TWO_AXIS_SCARA | 13 | 二轴 SCARA |
| THREE_AXIS_SCARA | 14 | 三轴 SCARA |
| THREE_AXIS_CARTESIAN | 15 | 三轴直角机器人 |
| THREE_AXIS_SPECIAL | 16 | 三轴直角异形一机器人 |
| SEVEN_AXIS_SERIAL | 17 | 七轴串联多关节机器人 |
| SCARA_SPECIAL_1 | 18 | 四轴 SCARA 异型一机器人 |
| FOUR_AXIS_PALLETIZING_LEAD | 19 | 四轴码垛丝杆机器人 |

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----查询机器人类型----
    std::cout << "[INFO] **********查询机器人类型**********" << std::endl;
    {
        tl::RobotType robot_type;
        ret = tl::get_robot_type(socket_fd, robot_type);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取机器人类型失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 机器人类型编号: " << static_cast<int>(robot_type) << std::endl;
        }
    }
    std::cout << std::endl;
```

### 4.4.11 get_current_line_speed_and_joint_speed - 获取当前线速度与关节速度

**方法**：Result get_current_line_speed_and_joint_speed(SOCKETFD socketFd, double& line_speed, std::vector< double >& joint_speed, std::vector< double >& joint_speed_sync);

**功能描述**：获取当前末端线速度和关节速度。

**参数**：

-   socketFd：已连接的句柄。

-   line_speed：输出参数，末端线速度，单位 [mm/s]。

-   joint_speed：输出参数，关节速度，长度 7，单位 [度/s]。

-   joint_speed_sync：输出参数，外部轴关节速度，长度 5，单位 [度/s]。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----查询当前末端线速度和关节速度----
    std::cout << "[INFO] **********查询当前末端线速度和关节速度**********" << std::endl;
    {
        double line_speed = 0;
        std::vector<double> joint_speed;
        std::vector<double> joint_speed_sync;
        ret = tl::get_current_line_speed_and_joint_speed(socket_fd, line_speed, joint_speed, joint_speed_sync);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取当前末端线速度和关节速度失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 末端线速度: " << line_speed << " mm/s" << std::endl;
            std::cout << "[INFO] 关节速度: ";
            for (const auto& val : joint_speed) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
            std::cout << "[INFO] 外部轴关节速度: ";
            for (const auto& val : joint_speed_sync) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
        }
    }
    std::cout << std::endl;
```

### 4.4.12 get_pos_reachable - 查询点位可达性

**方法**：Result get_pos_reachable(SOCKETFD socketFd, std::vector< double > pos, std::string movetype, bool& result);

**功能描述**：检测目标点位是否可达。

**参数**：

-   socketFd：已连接的句柄。

-   pos：目标点位坐标数据，vector 长度 14：

    -   [0] 坐标系 0:关节 1:直角 2:工具 3:用户

    -   [1] 单位 0:角度 1:弧度

    -   [2] 形态

    -   [3] 工具手坐标序号

    -   [4] 用户坐标序号

    -   [5][6] 备用

    -   [7-13] 点位信息

-   movetype：移动方式，"MOVJ" 或 "MOVL"。

-   result：输出参数，点位是否可达（true=可达）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----查询点位是否可达（示例点位，可自行修改）----
    std::cout << "[INFO] **********查询点位是否可达**********" << std::endl;
    {
        // 目标点位 14 位: [0]坐标系 0关节 1直角 2工具 3用户 [1]0角度制 1弧度制 [2]形态 [3]工具号 [4]用户坐标号 [5][6]备用 [7-13]点位值
        std::vector<double> pos(14, 0);
        pos[0] = 0;  // 关节坐标系
        pos[1] = 0;  // 角度制
        pos[7] = 0.0;   // J1
        pos[8] = 0.0;   // J2
        pos[9] = 0.0;   // J3
        pos[10] = 0.0;  // J4
        pos[11] = 0.0;  // J5
        pos[12] = 0.0;  // J6
        std::string movetype = "MOVJ";
        bool reachable = false;
        ret = tl::get_pos_reachable(socket_fd, pos, movetype, reachable);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 查询点位是否可达失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 点位 " << movetype << " 是否可达: " << (reachable ? "可达" : "不可达") << std::endl;
        }
    }
    std::cout << std::endl;
```

### 4.4.13 robot_state_callback - 注册机器人状态回调

**方法**：Result robot_state_callback(SOCKETFD socketFd, void (*function)(const char* state));

**功能描述**：注册 7000 端口状态返回的回调函数。需要连接 7000 端口。

**参数**：

-   socketFd：已连接的句柄（7000 端口）。

-   function：回调函数指针，签名 void (const char* state)，收到控制器状态时在独立线程中触发。

**返回值**：

-   0：成功。

-   -4：操作不允许（OPERATION_NOT_ALLOWED）。

-   非0：失败。

**注意事项**：

-   socketFd 必须是已连接 7000 端口的句柄，在 6001 连接上调用会失败。

-   回调收到的字符串为控制器原始状态帧（JSON），SDK 不解析、不判空，回调内需自行判空；帧内字段由 `get_robot_state` 的查询开关决定。

-   回调在控制器接收线程中触发，函数内只做轻量处理，禁止耗时操作与抛异常。

**使用示例**：
```cpp
    // 回调函数：收到控制器状态时被调用
    void on_robot_state(const char* message)
    {
        if (message != nullptr) {
            std::cout << "[回调] 收到状态: " << message << std::endl;
        }
    }

    // 注册回调（7000 端口）
    auto ret = tl::robot_state_callback(sock_7000, on_robot_state);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 注册回调失败，错误码: " << ret << std::endl;
    } else {
        std::cout << "[INFO] 回调注册成功" << std::endl;
    }
```

### 4.4.14 get_speed - 获取速度

**方法**：Result get_speed(SOCKETFD socketFd, int& speed);

**功能描述**：获取当前全局速度倍率。

**参数**：

-   socketFd：已连接的句柄。

-   speed：输出参数，当前速度百分比。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询当前速度
    int speed = -1;
    auto ret = tl::get_speed(sock, speed);
    if (ret == tl::Result::SUCCESS) {
        std::cout << "  [信息] 当前全局速度: " << speed << "%" << std::endl;
    } else {
        std::cerr << "[ERROR] 获取速度失败，错误码: " << ret << std::endl;
    }
```

### 4.4.15 get_cartesian_params - 获取笛卡尔参数

**方法**：Result get_cartesian_params(SOCKETFD socketFd, CartesianParam& param);

**功能描述**：获取笛卡尔空间运动参数。

**参数**：

-   socketFd：已连接的句柄。

-   param：输出参数，CartesianParam 结构体，主要成员：

    -   maxSpeed{1000}：最大线速度 (mm/s)

    -   maxAcc{3}：最大线加速度 (mm/s²)

    -   maxDec{-3}：最大线减速度 (mm/s²)

    -   maxAttitudeVel{500}：最大姿态角速度 (deg/s)

    -   speedLimitMode{0}：速度限制方式 0:位姿 1:位置

    -   posResolution{0.01}：绝对位置分辨率，范围 [0.0001, 0.1]

    -   maxJerk{10000}：最大线加加速度 (mm/s³)

    -   interpType{0}：插补方式 0:S型 1:梯形

    -   minAccTime{100}：最小加速时间 (ms)

    -   minDecTime{100}：最小减速时间 (ms)

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----查询笛卡尔空间参数----
    std::cout << "[INFO] **********查询笛卡尔空间参数**********" << std::endl;
    {
        tl::CartesianParam cartesian_param;
        ret = tl::get_cartesian_params(socket_fd, cartesian_param);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取笛卡尔空间参数失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 笛卡尔空间参数:" << std::endl;
            std::cout << "  最大线速度: " << cartesian_param.maxSpeed << " mm/s" << std::endl;
            std::cout << "  最大线加速度: " << cartesian_param.maxAcc << " mm/s^2" << std::endl;
            std::cout << "  最大线减速度: " << cartesian_param.maxDec << " mm/s^2" << std::endl;
            std::cout << "  最大姿态角速度: " << cartesian_param.maxAttitudeVel << " deg/s" << std::endl;
            std::cout << "  速度限制方式: " << cartesian_param.speedLimitMode << " (0-位姿 1-位置)" << std::endl;
            std::cout << "  绝对位置分辨率: " << cartesian_param.posResolution << std::endl;
            std::cout << "  最大线加加速度: " << cartesian_param.maxJerk << " mm/s^3" << std::endl;
            std::cout << "  插补方式: " << cartesian_param.interpType << " (0-S型 1-梯形)" << std::endl;
            std::cout << "  最小加速时间: " << cartesian_param.minAccTime << " ms" << std::endl;
            std::cout << "  最小减速时间: " << cartesian_param.minDecTime << " ms" << std::endl;
        }
    }
    std::cout << std::endl;
```

### 4.4.16 get_joint_position - 查询指定关节位置

**方法**：Result get_joint_position(SOCKETFD socketFd, int axisNum, std::vector< double >& pos);

**功能描述**：查询指定关节（轴）在基坐标系中的位置。

**参数**：

-   socketFd：socket（6001 指令端口）。

-   axisNum：关节轴号（1 ~ N，N 为机器人轴数，如 1 表示 J1）。

-   pos：输出参数，指定关节位置（容器长度 7）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    std::vector<double> pos;
    auto ret = tl::get_joint_position(socket_fd, 1, pos);
    if (ret == tl::Result::SUCCESS) {
        std::cout << "[信息] J1 位置:";
        for (double v : pos) {
            std::cout << " " << v;
        }
        std::cout << std::endl;
    } else {
        std::cerr << "[ERROR] 查询 J1 位置失败，错误码: " << ret << std::endl;
    }
```

## 4.5 伺服状态与系统参数设置接口

**头文件：include/tl_interface.h**

### 4.5.1 clear_error - 清除系统错误

**方法**：Result clear_error(SOCKETFD socketFd);

**功能描述**：复位控制器的当前报警状态（清除红色错误）。在机械臂发生碰撞、超限位等错误后，排除物理故障后调用此接口清除报警。清错后需要手动进行下电操作，释放控制器的占用状态才可以继续上电（清错后不能直接上电，先下电再上电）。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非0：失败（如错误仍未清除需手动排除故障）。

**使用示例**：
```cpp
    print_separator("清错与伺服复位");
    ret = tl::clear_error(sock_6001);
    print_result("clear_error", ret);
    std::this_thread::sleep_for(std::chrono::milliseconds(300));
```

### 4.5.2 set_servo_state - 设置伺服就绪状态

**方法**： Result set_servo_state(SOCKETFD socketFd, ServoState state);

**功能描述**：控制电机抱闸与使能。state=READY=使能（解锁抱闸），state=STOP=去使能（抱闸锁死）。

**参数**：

-   socketFd：已连接的句柄。

-   state ServoState::STOP（停止）/ ServoState::READY（就绪）。

**返回值**：

-   0：成功。

-   -4：操作不允许（如未清除报警）。

-   其他非0：失败。

**使用示例**：
```cpp
    std::cout << "  [信息] 伺服处于停止状态，设置就绪..." << std::endl;
    ret = tl::set_servo_state(socket_fd, tl::ServoState::READY);
    if (ret != tl::Result::SUCCESS && ret != tl::Result::OPERATION_NOT_ALLOWED) {
      std::cerr << "[ERROR] 设置伺服就绪失败: " << ret << std::endl;
      return;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
```

### 4.5.3 set_servo_poweron - 设置伺服上电状态

**方法**：Result set_servo_poweron(SOCKETFD socketFd);

**功能描述**：闭合强电接触器，为电机供电。需先调用 set_servo_state(1)。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   -4：操作不允许（如未清除报警）。

-   其他非0：失败。

**使用示例**：
```cpp
void enable_servo(const int socket_fd)
{
  std::cout << "--- 检查伺服状态 ---" << std::endl;

  // 1. 先清除控制器错误和报警，再下电复位确保状态同步
  tl::clear_error(socket_fd);
  std::this_thread::sleep_for(std::chrono::milliseconds(300));
  tl::set_servo_poweroff(socket_fd);
  std::this_thread::sleep_for(std::chrono::milliseconds(300));

  // 2. 检查伺服状态
  tl::ServoState state;
  auto ret = tl::get_servo_state(socket_fd, state);
  if (ret != tl::Result::SUCCESS) {
    std::cerr << "[ERROR] 获取伺服状态失败: " << ret << std::endl;
    return;
  }
  std::cout << "  [信息] 当前伺服状态: " << static_cast<int>(state)
            << " (STOP=停止 READY=就绪 ALARM=报警 RUNNING=运行)" << std::endl;

  if (state == tl::ServoState::ALARM) {
    std::cerr << "[ERROR] 伺服处于报警状态，无法上电，请排查报警原因后重试" << std::endl;
    return;
  }

  if (state == tl::ServoState::RUNNING) {
    std::cout << "[INFO] 机械臂已在使能上电状态" << std::endl;
    return;
  }

  // 3. 上电流程
  if (state == tl::ServoState::STOP) {
    std::cout << "  [信息] 伺服处于停止状态，设置就绪..." << std::endl;
    ret = tl::set_servo_state(socket_fd, tl::ServoState::READY);
    if (ret != tl::Result::SUCCESS && ret != tl::Result::OPERATION_NOT_ALLOWED) {
      std::cerr << "[ERROR] 设置伺服就绪失败: " << ret << std::endl;
      return;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
  }

  std::cout << "  [信息] 上电使能..." << std::endl;
  ret = tl::set_servo_poweron(socket_fd);
  if (ret != tl::Result::SUCCESS) {
    std::cerr << "[ERROR] 上电失败: " << ret << std::endl;
    return;
  }
  std::this_thread::sleep_for(std::chrono::seconds(2));

  // 4. 确认结果
  tl::get_servo_state(socket_fd, state);
  if (state == tl::ServoState::RUNNING) {
    std::cout << "[INFO] 机械臂使能上电成功（servo_state = " << static_cast<int>(state) << "）" << std::endl;
  } else {
    std::cerr << "[ERROR] 机械臂使能上电失败（servo_state = " << static_cast<int>(state) << "）" << std::endl;
  }
}
```

### 4.5.4 set_servo_poweroff - 设置伺服下电状态

**方法**：Result set_servo_poweroff(SOCKETFD socketFd);

**功能描述**：切断强电，电机抱闸锁死。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   -4：操作不允许（如未清除报警）。

-   其他非0：失败。

**使用示例**：
```cpp
void disable_servo(const int socket_fd)
{
  tl::ServoState state;
  tl::get_servo_state(socket_fd, state);
  switch (state)
  {
    case tl::ServoState::READY:
        std::cout << "[INFO] 机械臂已使能下电" << std::endl;
        break;
    case tl::ServoState::RUNNING:
        tl::set_servo_poweroff(socket_fd);
        tl::get_servo_state(socket_fd, state);
        std::cout << "[INFO] 机械臂使能下电成功（servo_state = " << static_cast<int>(state) << "）" << std::endl;
        return;
    default:
        break;
  }
  std::cout << "[INFO] 机械臂使能下电失败（servo_state = " << static_cast<int>(state) << "）" << std::endl;
}
```

### 4.5.5 set_speed - 设置速度

**方法**： Result set_speed(SOCKETFD socketFd, int speed);

**功能描述**：设置全局自动运行速度百分比（1~100）。

**参数**：

-   socketFd：已连接的句柄。

-   speed：速度百分比。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置全局速度
    ret = tl::set_speed(socket_fd, 30);
    std::this_thread::sleep_for(std::chrono::milliseconds(200));
```

### 4.5.6 restore_default_param_DH - 恢复机械臂默认DH参数

**方法**：Result restore_default_param_DH(SOCKETFD socketFd, int robotNum);

**功能描述**：恢复机械臂默认DH参数。

**参数**：

-   socketFd：已连接的句柄。

-   robotNum：机器人编号(1-4)

**返回值**：

-   Result：

-   0：成功。

-   非0：失败

-   DHparam DH：参数。

**使用示例**：
```cpp
    // // ⚠️ 以下功能不建议测试，请在专业人员指导下使用
    // // ============================================================
    // // 6. 恢复机械臂默认 DH 参数
    // // ============================================================
    // print_separator("恢复机械臂默认 DH 参数");

    // ret = restore_default_param_DH(sock, 1);
    // print_result("restore_default_param_DH (robot=1)", ret);
    // std::cout << std::endl;
```

### 4.5.7 set_cartesian_params - 设置机器人笛卡尔参数

**方法**：Result set_cartesian_params(SOCKETFD socketFd, const CartesianParam& param);

**功能描述**：配置笛卡尔空间运动动力学约束参数，限定末端执行器最大直线速度、直线加速度、旋转角速度与角加速度，实现轨迹平滑度与运行安全管控。

**参数**：

-   socketFd：已连接的句柄。

-   param 包含笛卡尔空间运动参数的结构体

**返回值**：

-   Result：

-   0：成功。

-   非0：失败

**使用示例**：
```cpp
    // // ⚠️ 以下功能不建议测试，请在专业人员指导下使用
    // // ============================================================
    // // 8. 设置笛卡尔参数
    // // ============================================================
    // print_separator("设置笛卡尔参数");

    // {
    //     CartesianParam cart_param;
    //     cart_param.maxSpeed = 500.0;         // 最大线速度 (mm/s)
    //     cart_param.maxAcc = 5.0;             // 最大线加速度 (mm/s^2)
    //     cart_param.maxDec = -5.0;            // 最大线减速度 (mm/s^2)
    //     cart_param.maxAttitudeVel = 180.0;   // 最大姿态角速度 (deg/s)
    //     cart_param.speedLimitMode = 1;       // 速度限制方式: 0=位姿, 1=位置

    //     std::cout << std::fixed << std::setprecision(2);
    //     ret = set_cartesian_params(sock, cart_param);
    //     if (ret == Result::SUCCESS) {
    //         std::cout << "[成功] 设置笛卡尔参数" << std::endl;
    //         std::cout << "  最大线速度: " << cart_param.maxSpeed << " mm/s" << std::endl;
    //         std::cout << "  最大线加速度: " << cart_param.maxAcc << " mm/s^2" << std::endl;
    //         std::cout << "  最大线减速度: " << cart_param.maxDec << " mm/s^2" << std::endl;
    //         std::cout << "  最大姿态角速度: " << cart_param.maxAttitudeVel << " deg/s" << std::endl;
    //         std::cout << "  速度限制方式: " << (cart_param.speedLimitMode == 0 ? "位姿" : "位置") << std::endl;
    //     } else {
    //         std::cerr << "[ERROR] 设置笛卡尔参数失败，错误码: " << ret << std::endl;
    //     }
    // }
    // std::cout << std::endl;
```

### 4.5.8 restore_network_factory_settings - 恢复网络出厂设置

**方法**：Result restore_network_factory_settings(SOCKETFD socketFd);

**功能描述**：执行控制器网络参数恢复出厂操作，重置通讯 IP
地址为默认固定地址，属于高危配置操作。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   Result：

-   0：成功。

-   非0：失败

**使用示例**：
```cpp
    // ============================================================
    // 10. 恢复网络出厂设置（危险操作，默认注释）
    // ============================================================
    // ⚠️  危险: 恢复网络出厂设置会重置控制器 IP 为 192.168.1.13
    //    取消下面代码的注释前，请确认当前网络环境允许 IP 变更
    //
    // print_separator("恢复网络出厂设置");
    // ret = restore_network_factory_settings(sock);
    // print_result("restore_network_factory_settings", ret);
    // std::cout << std::endl;
```

### 4.5.9 set_robot_joint_param - 设置当前机器人关节参数

**方法**：Result set_robot_joint_param(SOCKETFD socketFd, int id, RobotJointParam& param);

**功能描述**：对指定单关节进行运动与硬限位参数配置，设定各关节最大运行速度、加速度及正负向机械位置软限位，约束关节运动边界保障本体运行安全。

**参数**：

-   socketFd：已连接的句柄。

-   id：关节编号，取值范围 [1,6]（6轴，对应 J1~J6）；7轴为 [1,7]（对应 J1~J7）。

-   param：结构体参数。

**返回值**：

-   Result：

-   0：成功。

-   非0：失败

**使用示例**：
```cpp
    // // ============================================================
    // // 7. 设置关节参数（遍历关节 1~6）
    // // ============================================================
    // print_separator("设置关节参数");

    // {
    //     RobotJointParam joint_param;
    //     joint_param.reducRatio = 1;          // 减速比
    //     joint_param.encoderResolution = 2;    // 编码器位数
    //     joint_param.posSWLimit = 3;           // 轴正限位
    //     joint_param.negSWLimit = -4;          // 轴反限位
    //     joint_param.ratedRotSpeed = 5;        // 电机额定正转速
    //     joint_param.ratedDeRotSpeed = -6;     // 电机额定反转速
    //     joint_param.maxRotSpeed = 2;          // 电机最大正转速
    //     joint_param.maxDeRotSpeed = -2;       // 电机最大反转速
    //     joint_param.ratedVel = 300;           // 额定正速度 (度/秒)
    //     joint_param.deRatedVel = -300;        // 额定反速度 (度/秒)
    //     joint_param.maxAcc = 2;               // 最大加速度 (度/秒^2)
    //     joint_param.maxDecel = -2;            // 最大减速度 (度/秒^2)
    //     joint_param.direction = -1;           // 模型方向: 1=正向, -1=反向

    //     // 遍历关节 1~6
    //     for (int joint_id = 1; joint_id <= 6; ++joint_id) {
    //         std::cout << "--- 关节 " << joint_id << " ---" << std::endl;
    //         ret = set_robot_joint_param(sock, joint_id, joint_param);
    //         if (ret == Result::SUCCESS) {
    //             std::cout << "  [成功] 设置关节 " << joint_id << " 参数" << std::endl;
    //         } else {
    //             std::cout << "  [失败] 设置关节 " << joint_id << " 参数，错误码: " << ret << std::endl;
    //         }
    //     }

    //     // 打印参数（仅供示意，TODO: 各关节应根据实际需求独立设置参数值）
    //     std::cout << "\n========== 机器人关节参数设置 (仅供参考) ==========" << std::endl;
    //     std::cout << "  减速比: " << joint_param.reducRatio << std::endl;
    //     std::cout << "  编码器位数: " << joint_param.encoderResolution << std::endl;
    //     std::cout << "  正限位: " << joint_param.posSWLimit << " 度" << std::endl;
    //     std::cout << "  反限位: " << joint_param.negSWLimit << " 度" << std::endl;
    //     std::cout << "  额定正转速: " << joint_param.ratedRotSpeed << " RPM" << std::endl;
    //     std::cout << "  额定反转速: " << joint_param.ratedDeRotSpeed << " RPM" << std::endl;
    //     std::cout << "  最大正转速: " << joint_param.maxRotSpeed << " RPM" << std::endl;
    //     std::cout << "  最大反转速: " << joint_param.maxDeRotSpeed << " RPM" << std::endl;
    //     std::cout << "  额定正速度: " << joint_param.ratedVel << " 度/秒" << std::endl;
    //     std::cout << "  额定反速度: " << joint_param.deRatedVel << " 度/秒" << std::endl;
    //     std::cout << "  最大加速度: " << joint_param.maxAcc << " 度/秒^2" << std::endl;
    //     std::cout << "  最大减速度: " << joint_param.maxDecel << " 度/秒^2" << std::endl;
    //     std::cout << "  模型方向: " << (joint_param.direction == 1 ? "正向" : "反向") << std::endl;
    //     std::cout << "================================================" << std::endl;
    // }
    // std::cout << std::endl;
```

### 4.5.10 set_controller_ip - 配置控制器有线网口IP

**方法**：Result set_controller_ip(SOCKETFD socketFd, const std::string& name, const std::string& address, const std::string& gateway, const std::string& dns);

**功能描述**：配置控制器有线网口 IP

**参数**：

-   socketFd：已连接的句柄。

-   name：网卡设备名称。

-   address：ip地址。

-   gateway：网关地址。

-   dns：DNS服务器地址。

**返回值**：

-   Result：

-   0：成功。

-   非0：失败

**使用示例**：
```cpp
    // ============================================================
    // 9. 配置有线网口 IP 地址（危险操作，默认注释）
    // ============================================================
    // ⚠️  危险: 错误配置会导致控制器网络断连，仅能在已知网络参数时使用
    //    取消下面代码的注释前，请确认 IP/网关/DNS 参数正确
    //
    // print_separator("配置有线网口 IP 地址");
    // ret = set_controller_ip(sock, "eth0", "192.168.1.14", "192.168.1.1", "8.8.8.8");
    // print_result("set_controller_ip", ret);
    // print_separator("配置有线网口 IP 地址完成, 新IP: 192.168.1.14");
    // std::cout << std::endl;
```

### 4.5.11 set_robot_dh_param - 设置机器人 DH 参数

**方法**：Result set_robot_dh_param(SOCKETFD socketFd, const RobotDHParam& param);

**功能描述**：设置当前机器人DH参数。

**参数**：

-   socketFd：已连接的句柄。

-   param：alpha[7]{0} 1-7轴DH参数alpha，单位：deg；a[7]{0} 1-7轴DH参数a，单位：mm；theta[7]{0}1-7轴DH参数theta，单位：deg；d[7]{0} 1-7轴DH参数d，单位：mm；eulerAngle{0} 欧拉角模式等参数。

**返回值**：

-   0：成功。

-   非0：失败

### 4.5.12 set_zero_pos_deviation - 设置零位偏差

**方法**：Result set_zero_pos_deviation(SOCKETFD socketFd, int axis, double shift);

**功能描述**：设置指定关节的零位偏差（零点偏移）。

**参数**：

-   socketFd：已连接的句柄。

-   axis：轴号（1-7）。

-   shift：偏移量（-360° < shift < 360°）。

**返回值**：

-   0：成功。

-   非 0：失败。

### 4.5.13 set_axis_zero_position - 指定关节当前位置为零位/标定当前状态下的零位

**方法**：Result set_axis_zero_position(SOCKETFD socketFd, int axis);

**功能描述**：将当前关节位置记录为零位。axis=0 表示所有轴，axis=1~6 表示单轴。

**警告**：仅在机械臂物理对齐零刻度线后调用，否则将导致坐标系错乱，引发撞机风险！

**参数**：

-   socket_fd：已连接的句柄。

-   axis：轴号（0=全轴，1~6=单轴）

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----设置指定关节零位（危险操作，默认注释）----
    // ⚠️  危险: set_axis_zero_position 会修改机器人关节零位标定，
    //    错误的值会导致所有后续运动出现定位偏差，严重时可能造成机械碰撞。
    //    仅在专业指导下、确认当前零位确需校正时使用。
    //    取消下面代码的注释前，请确认 axis 值正确且已理解全部后果。
    //
    // std::cout << "[INFO] **********设置指定关节零位**********" << std::endl;
    // int axis = 1;
    // ret = set_axis_zero_position(socket_fd, axis);
    // if (ret != Result::SUCCESS) {
    //     std::cerr << "[ERROR] 设置指定关节零位失败，程序退出!" << std::endl;
    //     return -1;
    // }
    // std::cout << "[INFO] 设置指定关节零位成功" << std::endl;
    // std::cout << std::endl;
```

### 4.5.14 set_receive_error_or_warnning_message_callback - 设置错误警告回调

**方法**：Result set_receive_error_or_warnning_message_callback(SOCKETFD socketFd,
                                                      void (*function)(int messageType, const char *message,
                                                                       int messageCode));

**功能描述**：注册异步错误/警告回调函数。当控制器产生错误或警告时，会异步调用该回调。

**参数**：

-   socketFd：已连接的句柄。

-   function：指向回调函数的指针。该回调函数在接收到错误或警告信息时被调用。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ---- 注册错误/警告回调 ----
    print_separator("注册错误回调");
    ret = tl::set_receive_error_or_warnning_message_callback(sock, on_error_or_warning);
    print_result("set_receive_error_or_warnning_message_callback", ret);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 注册回调失败" << std::endl;
        tl::disconnect_robot(sock);
        return -1;
    }
```

## 4.6 六维力传感器查询接口
**头文件：include/tl_force.h**
**相关示例代码：04-示例\cpp\ex_six_axis_force.cpp、ex_six_axis_force_drag.cpp、ex_error_zero.cpp**

### 4.6.1 set_six_dimensional_force_communication_params - 设置六维力传感器通讯参数

**方法**：Result set_six_dimensional_force_communication_params(SOCKETFD socketFd, SixDimensionalForceCommunicationParams& params);

**功能描述**：配置机械臂末端六维力传感器的通讯参数（通讯类型、拖拽使能、自动连接、方向及 EtherCAT/Modbus 等参数）。

**参数**：

-   socketFd：已连接的句柄。

-   params：输入参数，SixDimensionalForceCommunicationParams 结构体，主要成员：

    -   sensorDragEnable：传感器拖拽使能（默认 true）

    -   originDataInitialPara：原始数据初始参数

    -   sensorCommunicationType：通讯类型，0=EtherCAT，1=Modbus RTU，2=Modbus TCP

    -   startupAutoConnectSensor：启动时自动连接传感器（默认 false）

    -   YDirection：Y 方向（1=正，-1=反）

    -   ZDirection：Z 方向（1=正，-1=反）

    -   etherCat_mapNum：EtherCAT 映射数量
    
    -   modbus_rtu_slaveID / modbus_rtu_port / modbus_rtu_baudRate 等：Modbus RTU 通讯参数

    -   modbus_tcp_IP / modbus_tcp_port 等：Modbus TCP 通讯参数

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 1. 设置六维力传感器通讯参数（EtherCAT 通讯类型）
    tl::SixDimensionalForceCommunicationParams comm_params;
    comm_params.sensorCommunicationType = 0;     // 0: EtherCAT
    comm_params.startupAutoConnectSensor = true; // 启动自动连接传感器
    comm_params.sensorDragEnable = true;         // 传感器拖拽使能
    comm_params.etherCat_mapNum = 1;             // EtherCAT 映射数量
    comm_params.YDirection = -1;                 // Y 方向（-1 反）
    comm_params.ZDirection = -1;                 // Z 方向（-1 反）

    auto ret = tl::set_six_dimensional_force_communication_params(socket_fd, comm_params);
    if (ret == tl::Result::SUCCESS) {
        std::cout << "[成功] 设置六维力传感器通讯参数" << std::endl;
    } else {
        std::cerr << "[失败] 设置六维力传感器通讯参数失败! ret = " << ret << std::endl;
    }
```

### 4.6.2 get_six_dimensional_force_communication_params - 获取六维力传感器通讯参数

**方法**：Result get_six_dimensional_force_communication_params(SOCKETFD socketFd, SixDimensionalForceCommunicationParams& params);

**功能描述**：获取六维力传感器当前的通讯参数配置。

**参数**：

-   socketFd：已连接的句柄。

-   params：输出参数，SixDimensionalForceCommunicationParams 结构体，成员同 4.6.1。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询当前通讯参数（可在此基础上修改字段后写回，避免覆盖无关配置）
    tl::SixDimensionalForceCommunicationParams comm_params;
    auto ret = tl::get_six_dimensional_force_communication_params(socket_fd, comm_params);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询六维力传感器通讯参数失败! ret = " << ret << std::endl;
        return -1;
    }
    std::cout << "  通讯类型: " << comm_params.sensorCommunicationType
              << " (0=EtherCAT 1=ModbusRTU 2=ModbusTCP)" << std::endl;
    std::cout << "  传感器拖拽使能: " << (comm_params.sensorDragEnable ? "开启" : "关闭") << std::endl;
```

### 4.6.3 get_sensor_base_param - 获取六维力传感器的基础参数

**方法**：Result get_sensor_base_param(SOCKETFD socketFd, SensorBaseParam& baseParam);

**功能描述**：获取六维力传感器的基础参数（质量、质心、标零状态）。

**参数**：

-   socketFd：已连接的句柄。

-   baseParam：输出参数，SensorBaseParam 结构体，主要成员：

    -   sensorMass：传感器质量，单位 [kg]
    -   sensorMassCenterX：质心 X，单位 [mm]
    -   sensorMassCenterY：质心 Y，单位 [mm]
    -   sensorMassCenterZ：质心 Z，单位 [mm]
    -   saveZero：是否已标零（true=已标零）

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询标定后的基础参数
    tl::SensorBaseParam base_param;
    auto ret = tl::get_sensor_base_param(socket_fd, base_param);
    if (ret == tl::Result::SUCCESS) {
        std::cout << "  传感器质量: " << base_param.sensorMass << std::endl;
        std::cout << "  质心 - X: " << base_param.sensorMassCenterX
                  << ", Y: " << base_param.sensorMassCenterY
                  << ", Z: " << base_param.sensorMassCenterZ << std::endl;
        std::cout << "  标零状态: " << (base_param.saveZero ? "已标零" : "未标零") << std::endl;
    }
```

### 4.6.4 mark_base_sensor - 执行六维力传感器标定

**方法**：Result mark_base_sensor(SOCKETFD socketFd, bool& success);

**功能描述**：完成六维力传感器零点偏移与正交耦合误差校准，消除自重及安装偏差带来的力信号零漂，保证后续力控采集数据精度。

**参数**：

-   socketFd：已连接的句柄。

-   success：输出参数，标定是否成功（true=成功）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 标定六维力传感器零位/重心
    // 操作前请确保:
    //   1. 机械臂末端无负载或已安装标准负载
    //   2. 机械臂处于竖直姿态（关节各轴在合理位置）
    //   3. 周围安全，标定过程中机械臂会缓慢运动
    std::cout << "[INFO] 即将执行六维力传感器标定，请确认 (y/n): ";
    char confirm = 'n';
    std::cin >> confirm;

    if (confirm == 'y' || confirm == 'Y') {
        bool calib_success = false;
        auto ret = tl::mark_base_sensor(socket_fd, calib_success);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 标定六维力传感器失败，错误码: " << ret << std::endl;
        } else if (calib_success) {
            std::cout << "[INFO] 标定六维力传感器成功" << std::endl;
        } else {
            std::cerr << "[ERROR] 标定六维力传感器失败，标定结果为 false" << std::endl;
        }
    }
```

### 4.6.5 get_sensor_6d_data - 获取六维力传感器数据

**方法**：Result get_sensor_6d_data(SOCKETFD socketFd, Sensor6DData& sensorData);

**功能描述**：获取机械臂末端六维力传感器数据（原始数据与去皮后数据）。

**参数**：

-   socketFd：已连接的句柄。

-   sensorData：输出参数，Sensor6DData 结构体，主要成员：

    -   sensorConnected：传感器连接状态（true=已连接）

    -   fxData / fyData / fzData：原始力数据 Fx / Fy / Fz，单位 [N]

    -   mxData / myData / mzData：原始力矩数据 Mx / My / Mz，单位 [N·m]

    -   fxDataSubBase / fyDataSubBase / fzDataSubBase：去皮后力数据，单位 [N]

    -   mxDataSubBase / myDataSubBase / mzDataSubBase：去皮后力矩数据，单位 [N·m]

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取六维力传感器数据
    tl::Sensor6DData sensor_data;
    auto ret = tl::get_sensor_6d_data(socket_fd, sensor_data);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取六维力传感器数据失败! ret = " << ret << std::endl;
        return -1;
    }

    std::cout << "  传感器连接状态: "
              << (sensor_data.sensorConnected ? "已连接" : "未连接") << std::endl;
    std::cout << std::fixed << std::setprecision(3);

    std::cout << "  --- 传感器原始数据 ---" << std::endl;
    std::cout << "  Fx = " << sensor_data.fxData << " N" << std::endl;
    std::cout << "  Fy = " << sensor_data.fyData << " N" << std::endl;
    std::cout << "  Fz = " << sensor_data.fzData << " N" << std::endl;
    std::cout << "  Mx = " << sensor_data.mxData << " N·m" << std::endl;
    std::cout << "  My = " << sensor_data.myData << " N·m" << std::endl;
    std::cout << "  Mz = " << sensor_data.mzData << " N·m" << std::endl;

    std::cout << "  --- 去皮后数据 ---" << std::endl;
    std::cout << "  Fx = " << sensor_data.fxDataSubBase << " N" << std::endl;
    std::cout << "  Fy = " << sensor_data.fyDataSubBase << " N" << std::endl;
    std::cout << "  Fz = " << sensor_data.fzDataSubBase << " N" << std::endl;
    std::cout << "  Mx = " << sensor_data.mxDataSubBase << " N·m" << std::endl;
    std::cout << "  My = " << sensor_data.myDataSubBase << " N·m" << std::endl;
    std::cout << "  Mz = " << sensor_data.mzDataSubBase << " N·m" << std::endl;
```

### 4.6.6 get_payload_param_by_sensor - 获取六维力传感器负载参数

**方法**：Result get_payload_param_by_sensor(SOCKETFD socketFd, PayloadParamBySensor& param);

**功能描述**：获取基于六维力传感器标定的负载参数（负载质量与质心）。

**参数**：

-   socketFd：已连接的句柄。

-   param：输出参数，PayloadParamBySensor 结构体，主要成员：

    -   payloadMass：负载质量，单位 [kg]

    -   payloadMassCenterX：负载质心 X，单位 [mm]

    -   payloadMassCenterY：负载质心 Y，单位 [mm]

    -   payloadMassCenterZ：负载质心 Z，单位 [mm]

**返回值**：

-   0：成功。

-   非0：失败。

## 4.7 碰撞检测接口
**头文件：include/tl_interface.h**
**相关示例代码：04-示例\cpp\ex_collision_detect.cpp**

### 4.7.1 get_collision_detection_param - 查询碰撞防护等级

**方法**：Result get_collision_detection_param(SOCKETFD socketFd, CollisionPara& param);

**功能描述**：查询碰撞防护等级（旧版阈值接口）：读取各轴碰撞检测阈值、指令位置响应时间、误差允许时间与机器人轴数。24.03+ 固件推荐改用 get_collision（CollisionSafeParam）。

**参数**：

-   socketFd：已连接的句柄。

-   param：输出参数，CollisionPara 结构体主要成员：

    -   collisionDetection_run：碰撞检测阈值（指令），第几位为第几轴，参数范围 [1,10000]

    -   collisionDetection_teach：碰撞检测阈值（点动），第几位为第几轴，参数范围 [1,10000]

    -   position_delay_time_ms_value：指令位置响应时间，参数范围 (0,99] ms

    -   error_enable_time_ms_value：误差允许时间，参数范围 [0,99] ms

    -   axisum：机器人轴数，默认为六轴（6）

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    tl::CollisionPara param;
    auto ret = tl::get_collision_detection_param(sock, param);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询碰撞防护等级失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 碰撞检测阈值（指令）:";
    for (double v : param.collisionDetection_run) {
        std::cout << " " << v;
    }
    std::cout << std::endl;
```

### 4.7.2 set_collision - 设置碰撞防护参数

**方法**：Result set_collision(SOCKETFD socketFd, const CollisionSafeParam& param);

**功能描述**：设置碰撞防护参数（24.03+ 固件）。可将各轴碰撞检测系数写入控制器；伺服执行响应时间影响碰撞保护实时性，不建议手动修改，建议沿用查询到的原值。

**参数**：

-   socketFd：已连接的句柄。

-   param：输入参数，CollisionSafeParam 结构体主要成员：

    -   safe_coeff：碰撞检测系数，第几位为第几轴（逐轴系数，无量纲）

    -   servo_execution_delay：伺服执行响应时间，第几位为第几轴，单位 ms

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询当前碰撞参数，基于原值修改后写回，避免覆盖无关配置
    tl::CollisionSafeParam cur_param;
    auto ret = tl::get_collision(sock, cur_param);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询碰撞参数失败（当前固件可能不支持 get_collision）" << std::endl;
        return -1;
    }

    tl::CollisionSafeParam set_param = cur_param;
    // 演示: 所有轴碰撞检测系数统一设为 98（系数无量纲）
    set_param.safe_coeff.assign(set_param.safe_coeff.size(), 98.0);
    // 伺服执行响应时间建议沿用查询原值，不手动设置

    ret = tl::set_collision(sock, set_param);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置碰撞参数失败（当前固件可能不支持 set_collision）" << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置碰撞参数成功（系数=98）" << std::endl;
```

### 4.7.3 get_collision - 获取碰撞防护参数

**方法**：Result get_collision(SOCKETFD socketFd, CollisionSafeParam& param);

**功能描述**：获取碰撞防护参数（24.03+ 固件）。

**参数**：

-   socketFd：已连接的句柄。

-   param：输出参数，CollisionSafeParam 结构体主要成员：

    -   safe_coeff：碰撞检测系数，第几位为第几轴（逐轴系数，无量纲）

    -   servo_execution_delay：伺服执行响应时间，第几位为第几轴，单位 ms

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询当前碰撞防护参数
    tl::CollisionSafeParam collision_param;
    auto ret = tl::get_collision(sock, collision_param);
    if (ret == tl::Result::SUCCESS) {
        std::cout << "  碰撞检测系数(每轴): ";
        for (const auto& val : collision_param.safe_coeff) {
            std::cout << val << " ";
        }
        std::cout << std::endl;
        std::cout << "  伺服执行响应时间 [ms](每轴): ";
        for (const auto& val : collision_param.servo_execution_delay) {
            std::cout << val << " ";
        }
        std::cout << std::endl;
    }
```


## 4.8 电机与关节监控接口
**头文件：include/tl_interface.h**
**相关示例代码：04-示例\cpp\ex_info_query.cpp**

### 4.8.1 get_current_motor_speed - 获取各关节电机当前转速

**方法**：Result get_current_motor_speed(SOCKETFD socketFd, std::vector< int >& motor_speed, std::vector< int >& motor_speed_sync);

**功能描述**：获取当前各关节电机转速。

**参数**：

-   socketFd：已连接的句柄。

-   motor_speed：输出参数，机器人本体电机转速，长度 7，单位 [RPM]。

-   motor_speed_sync：输出参数，外部轴电机转速，长度 5，单位 [RPM]。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----查询各关节电机当前转速----
    std::cout << "[INFO] **********查询各关节电机当前转速**********" << std::endl;
    {
        std::vector<int> motor_speed;        // 机器人本体电机转速，长度 7
        std::vector<int> motor_speed_sync;   // 外部轴电机转速，长度 5
        auto ret = tl::get_current_motor_speed(socket_fd, motor_speed, motor_speed_sync);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取电机转速失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 电机转速 (本体, RPM): ";
            for (const auto& val : motor_speed) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
            std::cout << "[INFO] 电机转速 (外部轴, RPM): ";
            for (const auto& val : motor_speed_sync) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
        }
    }
    std::cout << std::endl;
```

### 4.8.2 get_current_motor_torque - 获取各关节电机当前扭矩

**方法**：Result get_current_motor_torque(SOCKETFD socketFd, std::vector< int >& motor_torque, std::vector< int >& motor_torque_sync);

**功能描述**：获取当前各关节电机扭矩。

数值为**额定扭矩的千分比（0.1%）**：`1000` = 100% 额定扭矩，`1` = 0.1% 额定扭矩；换算绝对扭矩需乘以各关节额定扭矩。

**参数**：

-   socketFd：已连接的句柄。

-   motor_torque：输出参数，机器人本体电机扭矩，长度 7，单位：额定扭矩的 0.1%（‰）。

-   motor_torque_sync：输出参数，外部轴电机扭矩，长度 5，单位：额定扭矩的 0.1%（‰）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----查询各关节电机当前扭矩----
    std::cout << "[INFO] **********查询各关节电机当前扭矩**********" << std::endl;
    {
        std::vector<int> motor_torque;       // 机器人本体电机扭矩，长度 7
        std::vector<int> motor_torque_sync;  // 外部轴电机扭矩，长度 5
        auto ret = tl::get_current_motor_torque(socket_fd, motor_torque, motor_torque_sync);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取电机扭矩失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 电机扭矩 (本体, ‰): ";
            for (const auto& val : motor_torque) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
            std::cout << "[INFO] 电机扭矩 (外部轴, ‰): ";
            for (const auto& val : motor_torque_sync) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
        }
    }
    std::cout << std::endl;
```

### 4.8.3 get_current_motor_current - 获取各关节电机当前电流

**方法**：Result get_current_motor_current(SOCKETFD socketFd, std::vector< double >& motor_current);

**功能描述**：获取当前各关节电机电流（仅本体轴，不含外部轴）。

**参数**：

-   socketFd：已连接的句柄。

-   motor_current：输出参数，机器人本体各关节电流，长度 7，单位 mA。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----查询各关节电机当前电流----
    std::cout << "[INFO] **********查询各关节电机当前电流**********" << std::endl;
    {
        std::vector<double> motor_current;  // 机器人本体各关节电流，长度 7，单位 mA
        auto ret = tl::get_current_motor_current(socket_fd, motor_current);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取电机电流失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 电机电流 (本体, mA): ";
            for (const auto& val : motor_current) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
        }
    }
    std::cout << std::endl;
```

### 4.8.4 get_current_motor_payload - 获取各关节电机当前负载

**方法**：Result get_current_motor_payload(SOCKETFD socketFd, std::vector< double >& motor_payload, std::vector< double >& motor_payload_sync);

**功能描述**：获取当前各关节电机负载。

**参数**：

-   socketFd：已连接的句柄。

-   motor_payload：输出参数，机器人本体电机负载，长度 7，单位 [%]。

-   motor_payload_sync：输出参数，外部轴电机负载，长度 5，单位 [%]。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----查询各关节电机当前负载----
    std::cout << "[INFO] **********查询各关节电机当前负载**********" << std::endl;
    {
        std::vector<double> motor_payload;       // 机器人本体电机负载，长度 7
        std::vector<double> motor_payload_sync;  // 外部轴电机负载，长度 5
        auto ret = tl::get_current_motor_payload(socket_fd, motor_payload, motor_payload_sync);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取电机负载失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 电机负载 (本体, %): ";
            for (const auto& val : motor_payload) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
            std::cout << "[INFO] 电机负载 (外部轴, %): ";
            for (const auto& val : motor_payload_sync) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
        }
    }
    std::cout << std::endl;
```

### 4.8.5 get_joint_voltage - 获取各关节电压

**方法**：Result get_joint_voltage(SOCKETFD socketFd, std::vector< double >& joint_voltage);

**功能描述**：获取当前各关节电压（仅本体轴，不含外部轴）。

**参数**：

-   socketFd：已连接的句柄。

-   joint_voltage：输出参数，机器人本体各关节电压，长度 7，单位 V。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----查询各关节电压----
    std::cout << "[INFO] **********查询各关节电压**********" << std::endl;
    {
        std::vector<double> joint_voltage;  // 机器人本体各关节电压，长度 7，单位 V
        auto ret = tl::get_joint_voltage(socket_fd, joint_voltage);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取关节电压失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 关节电压 (本体, V): ";
            for (const auto& val : joint_voltage) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
        }
    }
    std::cout << std::endl;
```

### 4.8.6 get_joint_temperature - 获取各关节电机温度

**方法**：Result get_joint_temperature(SOCKETFD socketFd, std::vector< double >& temperatures);

**功能描述**：获取当前各关节电机温度（单位：摄氏度 ℃）。

**参数**：

-   socketFd：已连接的句柄。

-   temperatures：输出参数，各关节温度列表。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // ----查询各关节电机温度----
    std::cout << "[INFO] **********查询各关节电机温度**********" << std::endl;
    {
        std::vector<double> temperatures;  // 各关节温度
        auto ret = tl::get_joint_temperature(socket_fd, temperatures);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取关节温度失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 关节温度 (℃): ";
            for (const auto& val : temperatures) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
        }
    }
    std::cout << std::endl;
```

## 4.9 作业运动控制接口
**头文件：include/tl_job_operate.h**
**相关示例代码：04-示例\cpp\ex_job_control.cpp**

### 4.9.1 job_create - 创建作业文件名

**方法**：Result job_create(SOCKETFD socketFd, const std::string& jobName);

**功能描述**：在控制器内新建一个空的作业文件（自动防止重名）。

**参数**：

-   socketFd：已连接的句柄。

-   jobName：作业文件名。

**返回值**：

-   0：成功。

-   非0：失败（如文件已存在）。

**使用示例**：
```cpp
    // 创建作业文件
    std::string job_name = "TEST_CPP";
    auto ret = tl::job_create(socket_fd, job_name);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 创建作业文件失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 创建作业文件成功" << std::endl;
```

### 4.9.2 job_open - 打开指定作业文件

**方法**：Result job_open(SOCKETFD socketFd, const std::string& jobName);

**功能描述**：打开已存在的作业文件，使其成为当前激活程序（后续插入指令将写入该文件）。

**参数**：

-   socketFd：已连接的句柄。

-   jobName：作业文件名（如 "MY_JOB" 或 "MY_JOB.JOB"）。

**返回值**：

-   0：成功。

-   非0：失败（文件不存在等）。

**使用示例**：
```cpp
    // 打开作业文件
    auto ret = tl::job_open(socket_fd, job_name);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 打开作业文件失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 打开作业文件成功" << std::endl;
```

### 4.9.3 job_insert_moveJ - 作业里添加关节空间运动

**方法**：Result job_insert_moveJ(SOCKETFD socketFd, int line, MoveCmd moveCmd);

**功能描述**：在作业文件指定行插入一条关节空间运动（MoveJ）指令。

**参数**：

-   socketFd：已连接的句柄。

-   line：行号（从1开始）。

-   moveCmd：运动命令结构体，需设置以下成员：

    -   targetPosType：目标位置类型，PosType 枚举（data / PType / E_TYPE / RP_TYPE / AP_TYPE / GPType / GEType）

    -   targetPosName：目标位置名称（如 "P0001"）

    -   coord：坐标系，Coord 枚举（JOINT / BASE / TOOL / USER）

    -   velocity：速度，关节插补（MoveJ）为速度百分比，范围 (1,100]，单位 %；直线/圆弧/样条插补（MoveL / MoveC / MoveS）为末端线速度，范围 (1,1000]，单位 mm/s

    -   acc：加速度，范围 (1,100]，单位 %

    -   dec：减速度，范围 (1,100]，单位 %

    -   pl：平滑度（0 表示精确到达）

    -   targetPosValue：目标位置数据，长度 14（前 7 位本体值，后 7 位外部轴值）

**返回值**：

-   0：成功。

-   非0：失败（行号越界、参数错误等）。

**使用示例**：
```cpp
    // 作业文件插入 MoveJ（P 变量模式）
    int line = 1;
    tl::MoveCmd cmd;
    cmd.targetPosType = tl::PosType::PType;   // 使用 P 变量
    cmd.targetPosName = "P0001";
    cmd.coord         = tl::Coord::JOINT;     // 关节坐标系
    cmd.velocity      = 40;
    cmd.acc           = 10;
    cmd.dec           = 10;
    cmd.pl            = 0;                    // 精确到达
    cmd.targetPosValue = {0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
                          0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0};

    auto ret = tl::job_insert_moveJ(socket_fd, line, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 作业文件插入 MoveJ 失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 作业文件插入 MoveJ 成功" << std::endl;
```

### 4.9.4 job_insert_moveL - 作业里添加笛卡尔空间直线运动

**方法**：Result job_insert_moveL(SOCKETFD socketFd, int line, MoveCmd moveCmd);

**功能描述**：插入笛卡尔空间直线运动（MoveL）指令。

**参数**：

-   socketFd：已连接的句柄。

-   line：行号（从1开始）。

-   moveCmd：运动命令结构体，成员同 4.9.3，但 velocity 为末端线速度，范围 (1,1000]，单位 mm/s。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 作业文件插入 MoveL（P 变量模式）
    int line = 2;
    tl::MoveCmd cmd;
    cmd.targetPosType = tl::PosType::PType;
    cmd.targetPosName = "P0002";
    cmd.coord         = tl::Coord::BASE;      // 基坐标系（直角）
    cmd.velocity      = 40;
    cmd.acc           = 10;
    cmd.dec           = 10;
    cmd.pl            = 0;
    cmd.targetPosValue = {280, 0.0, 380, 3.14, 0.0, 0.0};  // X, Y, Z, Rx, Ry, Rz

    auto ret = tl::job_insert_moveL(socket_fd, line, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 作业文件插入 MoveL 失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 作业文件插入 MoveL 成功" << std::endl;
```

### 4.9.5 job_insert_moveC - 作业里添加笛卡尔空间圆弧运动

**方法**：Result job_insert_moveC(SOCKETFD socketFd, int line, MoveCmd moveCmd);

**功能描述**：插入笛卡尔空间圆弧运动（MoveC）指令。通常需要连续插入两条 MoveC 指令，第一条为圆弧中间点，第二条为终点。

**参数**：

-   socketFd：已连接的句柄。

-   line：行号（从1开始）。

-   moveCmd：运动命令结构体，成员同 4.9.3，但 velocity 为末端线速度，范围 (1,1000]，单位 mm/s。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 作业文件插入 MoveC（圆弧中间点 + 终点，共两条）
    int line = 3;
    tl::MoveCmd cmd;
    cmd.targetPosType = tl::PosType::PType;
    cmd.targetPosName = "P0003";
    cmd.coord         = tl::Coord::TOOL;      // 工具坐标系
    cmd.velocity      = 40;
    cmd.acc           = 10;
    cmd.dec           = 10;
    cmd.pl            = 0;

    // 第一条：圆弧中间点
    cmd.targetPosValue = {270, 0.0, 380, 3.14, 0.0, 0.0};
    auto ret = tl::job_insert_moveC(socket_fd, line, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 作业文件插入 MoveC（中间点）失败，错误码: " << ret << std::endl;
        return -1;
    }

    // 第二条：圆弧终点
    cmd.targetPosValue = {240, 0.0, 380, 3.14, 0.0, 0.0};
    ret = tl::job_insert_moveC(socket_fd, line, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 作业文件插入 MoveC（终点）失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 作业文件插入 MoveC 成功" << std::endl;
```

### 4.9.6 job_run - 启动指定作业文件

**方法**：Result job_run(SOCKETFD socketFd, const std::string& jobName);

**功能描述**：启动运行已打开的作业文件（运行作业文件需要先伺服上电）。

**参数**：

-   socketFd：已连接的句柄。

-   jobName：作业文件名。

**返回值**：

-   0：成功。

-   非0：失败（文件未打开、未使能等）。

**使用示例**：
```cpp
    // 运行作业文件
    auto ret = tl::job_run(socket_fd, job_name);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 运行作业文件失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 运行作业文件成功" << std::endl;
```

### 4.9.7 job_get_all_jobfile_name - 获取全部作业文件名

**方法**：Result job_get_all_jobfile_name(SOCKETFD socketFd, std::vector< std::vector< std::string >>& robotsFile);

**功能描述**：获取控制器内所有作业文件列表（按机器人分组，通常只有一组）。

**参数**：

-   socketFd：已连接的句柄。

-   robotsFile：输出参数，二维字符串数组，每个元素是一个分组内的文件名列表。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取所有作业文件名
    std::vector<std::vector<std::string>> all_job_names;
    auto ret = tl::job_get_all_jobfile_name(socket_fd, all_job_names);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取作业文件名失败，错误码: " << ret << std::endl;
        return -1;
    }

    int i = 1;
    for (const auto& names : all_job_names) {
        for (const auto& name : names) {
            std::cout << "[信息] 作业文件 " << i++ << " 名称: " << name << std::endl;
        }
    }
```

## 4.10 实时运动控制接口
**头文件：include/tl_interface.h**
**相关示例代码：04-示例\cpp\ex_move_control.cpp**

### 4.10.1 robot_movej - 关节空间运动到目标位姿

**方法**：Result robot_movej(SOCKETFD socketFd, MoveCmd moveCmd);

**功能描述**：立即下发关节角度数据，驱动机械臂实时运动到目标位置（在线点对点控制）。不依赖作业文件（该功能需要在示教模式下使用）。

**参数**：

-   socketFd：已连接的句柄。

-   moveCmd：运动命令结构体，需设置以下成员：

    -   targetPosType：目标位置类型，PosType 枚举（data / PType / E_TYPE / RP_TYPE / AP_TYPE / GPType / GEType）

    -   targetPosName：目标位置名称（使用 P 变量模式时可为空）

    -   coord：坐标系，Coord 枚举（JOINT / BASE / TOOL / USER），范围 0~3

    -   velocity：速度，范围 0 < velocity ≤ 100，单位 %

    -   acc：加速度，范围 0 < acc ≤ 100

    -   dec：减速度，范围 0 < dec ≤ 100

    -   pl：平滑度（0 表示精确到达）

    -   targetPosValue：目标位置数据，n 个轴就赋值前 n 位数组，其余置 0；关节坐标下单位为度

**返回值**：

-   0：成功。

-   非0：失败（如超限位、未使能等）。

**使用示例**：
```cpp
    // MoveJ 运动控制
    tl::MoveCmd cmd;
    cmd.targetPosType  = tl::PosType::PType;
    cmd.targetPosName  = "";
    cmd.coord          = tl::Coord::JOINT;   // 关节坐标系
    cmd.velocity       = 40;                 // 速度，单位 %
    cmd.acc            = 10;
    cmd.dec            = 10;
    cmd.pl             = 0;                  // 精确到达
    cmd.targetPosValue = std::vector<double>{
        20.0, 10.0, -10.0, 0.0, 0.0, 0.0, 0.0}; // 关节坐标下单位为度

    auto ret = tl::robot_movej(socket_fd, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] MoveJ运动控制失败，错误码: " << ret << std::endl;
        return -1;
    }
    // 等待运动到位
    wait_motion_done(socket_fd, 30);
    std::cout << "[信息] MoveJ运动控制成功" << std::endl;
```

### 4.10.2 robot_movel - 笛卡尔空间直线运动到目标位姿

**方法**：Result robot_movel(SOCKETFD socketFd, MoveCmd moveCmd);

**功能描述**：立即下发直角坐标数据，驱动机械臂末端沿直线运动到目标位姿。

**参数**：

-   socketFd：已连接的句柄。

-   moveCmd：运动命令结构体，需设置以下成员：

    -   targetPosType：目标位置类型，PosType 枚举（data / PType / E_TYPE / RP_TYPE / AP_TYPE / GPType / GEType）

    -   targetPosName：目标位置名称（使用 P 变量模式时可为空）

    -   coord：坐标系，Coord 枚举（JOINT / BASE / TOOL / USER），范围 0~3

    -   velocity：速度，范围 0 < velocity ≤ 1000，单位 mm/s

    -   acc：加速度，范围 0 < acc ≤ 100

    -   dec：减速度，范围 0 < dec ≤ 100

    -   pl：平滑度（0 表示精确到达）

    -   targetPosValue：目标位置数据，直角坐标下位移单位 mm、旋转单位弧度，如 [X, Y, Z, RX, RY, RZ]

**返回值**：

-   0：成功。

-   非0：失败（如超限位、未使能等）。

**使用示例**：
```cpp
    // MoveL 运动控制
    tl::MoveCmd cmd;
    cmd.targetPosType  = tl::PosType::PType;
    cmd.targetPosName  = "";
    cmd.coord          = tl::Coord::BASE;    // 基坐标系（直角）
    cmd.velocity       = 40;                 // 速度，单位 mm/s
    cmd.acc            = 10;
    cmd.dec            = 10;
    cmd.pl             = 0;
    cmd.targetPosValue = std::vector<double>{
        280, 90.0, 270, 3.14, 0.0, 0.0}; // 直角坐标下位移单位 mm，旋转单位弧度

    auto ret = tl::robot_movel(socket_fd, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] MoveL运动控制失败，错误码: " << ret << std::endl;
        return -1;
    }
    // 等待运动到位
    wait_motion_done(socket_fd, 30);
    std::cout << "[信息] MoveL运动控制成功" << std::endl;
```

### 4.10.3 robot_go_home - 机器人回原点（home）

**方法**：Result robot_go_home(SOCKETFD socketFd);

**功能描述**：回到设定的零点。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 回到设定的零点
    auto ret = tl::robot_go_home(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 回到零点失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 机器人回到零点成功" << std::endl;
```

### 4.10.4 robot_go_to_reset_position - 机器人回到复位位置

**方法**：Result robot_go_to_reset_position(SOCKETFD socketFd);

**功能描述**：回到控制器预设的复位点。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非0：失败（如控制器未配置复位点）。

**使用示例**：
```cpp
    // 回到控制器预设的复位点
    auto ret = tl::robot_go_to_reset_position(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 回到复位点失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 机器人回到复位位置成功" << std::endl;
```

## 4.11 坐标系与用户坐标管理接口
**头文件：include/tl_interface.h**
**相关示例代码：04-示例\cpp\ex_coord_transform.cpp**

### 4.11.1 set_user_coordinate_data - 设置用户坐标

**方法**：Result set_user_coordinate_data(SOCKETFD socketFd, int userNum, const UserCoordParam& param);

**功能描述**：设置（标定）用户坐标系参数。推荐使用 UserCoordParam 结构体重载版本（含类型/联动信息），旧版 vector< double > 参数已废弃。

**参数**：

-   socketFd：已连接的句柄。

-   userNum：用户坐标编号。

-   param：用户坐标参数结构体，可设置以下成员：

    -   location_type：用户坐标类型，0：静态 1：联动 2：动态

    -   name：用户坐标名称

    -   position[6]：用户坐标参数 [X, Y, Z, A, B, C]

    -   related_type：联动对象类型，0：机器人 1：外部轴

    -   related_num：联动对象编号

    -   related_coord_type：联动坐标类型，0：直角 1：工具 2：用户

    -   related_coord_num：联动坐标编号

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置用户坐标系（编号 1，与基坐标重合）
    int userNum = 1;
    tl::UserCoordParam user_coord;
    user_coord.location_type = 0;          // 静态
    user_coord.name          = "USER01";
    user_coord.position[0]   = 0.0;        // X (mm)
    user_coord.position[1]   = 0.0;        // Y (mm)
    user_coord.position[2]   = 0.0;        // Z (mm)
    user_coord.position[3]   = 0.0;        // A (rad)
    user_coord.position[4]   = 0.0;        // B (rad)
    user_coord.position[5]   = 0.0;        // C (rad)

    auto ret = tl::set_user_coordinate_data(socket_fd, userNum, user_coord);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置用户坐标系失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置用户坐标系成功" << std::endl;
```

### 4.11.2 set_user_coord_number - 设置用户坐标编号

**方法**：Result set_user_coord_number(SOCKETFD socketFd, int userNum);

**功能描述**：设置当前使用的用户坐标编号，后续运动将基于该用户坐标系。

**参数**：

-   socketFd：已连接的句柄。

-   userNum：用户坐标编号。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置用户坐标编号为 2
    int userNum = 2;
    auto ret = tl::set_user_coord_number(socket_fd, userNum);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置用户坐标编号失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置用户坐标编号成功" << std::endl;
```

### 4.11.3 set_user_coord_para - 设置用户坐标参数

**方法**：Result set_user_coord_para(SOCKETFD socketFd, int userNum, const UserCoordParam& param);

**功能描述**：设置指定用户坐标编号的参数，参数结构体成员同 4.11.1。

**参数**：

-   socketFd：已连接的句柄。

-   userNum：用户坐标编号。

-   param：用户坐标参数结构体（UserCoordParam）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置用户坐标参数（编号 1）
    int userNum = 1;
    tl::UserCoordParam user_coord;
    user_coord.location_type = 0;
    user_coord.name          = "USER01";
    user_coord.position[0]   = 100.0;      // X (mm)
    user_coord.position[1]   = 0.0;        // Y (mm)
    user_coord.position[2]   = 0.0;        // Z (mm)
    // A/B/C 默认 0

    auto ret = tl::set_user_coord_para(socket_fd, userNum, user_coord);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置用户坐标参数失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置用户坐标参数成功" << std::endl;
```

### 4.11.4 get_user_coord_para - 获取当前使用的用户坐标的参数

**方法**：Result get_user_coord_para(SOCKETFD socketFd, int userNum, UserCoordParam& param);

**功能描述**：查询指定编号的用户坐标参数（返回 UserCoordParam 结构体，含类型/联动信息），旧版 vector< double > 输出已废弃。

**参数**：

-   socketFd：已连接的句柄。

-   userNum：用户坐标编号。

-   param：输出，用户坐标参数结构体（UserCoordParam）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取用户坐标参数（编号 1）
    int userNum = 1;
    tl::UserCoordParam user_para;
    auto ret = tl::get_user_coord_para(socket_fd, userNum, user_para);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取用户坐标参数失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 用户坐标名称: " << user_para.name << std::endl;
    std::cout << "[信息] 用户坐标位置: ["
              << user_para.position[0] << ", "
              << user_para.position[1] << ", "
              << user_para.position[2] << ", "
              << user_para.position[3] << ", "
              << user_para.position[4] << ", "
              << user_para.position[5] << "]" << std::endl;
```

### 4.11.5 get_user_coord_number - 获取当前使用的用户坐标编号

**方法**：Result get_user_coord_number(SOCKETFD socketFd, int& userNum);

**功能描述**：获取当前使用的用户坐标编号。

**参数**：

-   socketFd：已连接的句柄。

-   userNum：输出，当前使用的用户坐标编号。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取当前用户坐标编号
    int userNum = 0;
    auto ret = tl::get_user_coord_number(socket_fd, userNum);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取用户坐标编号失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 当前用户坐标编号: " << userNum << std::endl;
```

### 4.11.6 get_current_coord - 获取当前工作坐标系

**方法**：Result get_current_coord(SOCKETFD socketFd, Coord& coord);

**功能描述**：获取机器人当前工作坐标系（推荐使用 Coord 枚举重载版本，int 输出旧版已废弃）。

**参数**：

-   socketFd：已连接的句柄。

-   coord：输出，当前工作坐标系，Coord 枚举（JOINT / BASE / TOOL / USER）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取当前工作坐标系
    tl::Coord coord;
    auto ret = tl::get_current_coord(socket_fd, coord);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取当前工作坐标系失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 当前坐标系编号: " << static_cast<int>(coord) << std::endl;
```

### 4.11.7 set_current_coord - 切换示教运动坐标系

**方法**：Result set_current_coord(SOCKETFD socketFd, Coord coord);

**功能描述**：切换示教运动坐标系（推荐使用 Coord 枚举重载版本，int 旧版已废弃）。

**参数**：

-   socketFd：已连接的句柄。

-   coord：目标坐标系，Coord 枚举（JOINT / BASE / TOOL / USER）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 切换当前工作坐标系为基坐标系
    auto ret = tl::set_current_coord(socket_fd, tl::Coord::BASE);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置当前工作坐标系失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置当前工作坐标系成功" << std::endl;
```

### 4.11.8 calibration_oxy - 三点法自动设置用户坐标系

**方法**：Result calibration_oxy(SOCKETFD socketFd, int userNum, std::string xyo);

**功能描述**：三点法用户坐标系标定。依次手动移动机械臂到原点 O、X 方向点、Y 方向点，分别调用本接口标定，最后用 calculate_user_coordinate 计算用户坐标。

**参数**：

-   socketFd：已连接的句柄。

-   userNum：用户坐标编号。

-   xyo：标定类型，取值 'X' / 'Y' / 'O'。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 三点法标定（需先手动移动机械臂到对应位置）
    // 步骤1: 移动到原点 O，标定 O
    auto ret = tl::calibration_oxy(socket_fd, 1, "O");
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 标定原点 O 失败，错误码: " << ret << std::endl;
        return -1;
    }

    // 步骤2: 移动到 X 方向点，标定 X
    ret = tl::calibration_oxy(socket_fd, 1, "X");
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 标定 X 方向点失败，错误码: " << ret << std::endl;
        return -1;
    }

    // 步骤3: 移动到 Y 方向点，标定 Y
    ret = tl::calibration_oxy(socket_fd, 1, "Y");
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 标定 Y 方向点失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 三点标定完成，下一步请调用 calculate_user_coordinate 计算坐标" << std::endl;
```

### 4.11.9 calculate_user_coordinate - 计算用户坐标

**方法**：Result calculate_user_coordinate(SOCKETFD socketFd, int userNumber);

**功能描述**：根据三点法标定的 O / X / Y 数据计算用户坐标系（需先完成 calibration_oxy 标定）。

**参数**：

-   socketFd：已连接的句柄。

-   userNumber：用户坐标编号。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 计算用户坐标（三点法标定完成后调用）
    auto ret = tl::calculate_user_coordinate(socket_fd, 1);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 计算用户坐标失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 用户坐标计算成功" << std::endl;
```

### 4.11.10 get_target_coord_pos_value - 获取目标坐标位置值

**方法**：Result get_target_coord_pos_value(SOCKETFD socketFd, std::string name, Coord targetCoord, std::vector< double >& targetPos);

**功能描述**：获取指定点位在目标坐标系下的位置值（推荐使用 Coord 枚举重载版本，int 旧版已废弃）。

**参数**：

-   socketFd：已连接的句柄。

-   name：点位名（P 点、GP 点、E 点、GE 点），如 "GP0001"。

-   targetCoord：目标坐标系，Coord 枚举（JOINT / BASE / TOOL / USER）。

-   targetPos：输出，转换后的位置，14 位点位（坐标系, 角度/弧度, 形态/左右手, 工具号, 用户坐标号, 预留, 预留, 1~7 轴）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取全局点位 GP0001 在基坐标系下的位置值
    std::vector<double> target_pos;
    auto ret = tl::get_target_coord_pos_value(socket_fd, "GP0001", tl::Coord::BASE, target_pos);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取目标坐标位置值失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] GP0001 在基坐标系下的位置（共 " << target_pos.size() << " 位）:" << std::endl;
    for (size_t i = 0; i < target_pos.size(); ++i) {
        std::cout << "  [" << i << "] " << target_pos[i] << std::endl;
    }
```

### 4.11.11 get_local_pos_p_value - 获取本地位置变量 P 值

**方法**：Result get_local_pos_p_value(SOCKETFD socketFd, std::string name, std::vector< double >& pos);

**功能描述**：获取本地位置变量 P 点的位置值。

**参数**：

-   socketFd：已连接的句柄。

-   name：点位名，范围 P0001 - P9999。

-   pos：输出，转换后的位置，14 位点位（坐标系, 角度/弧度, 形态/左右手, 工具号, 用户坐标号, 预留, 预留, 1~7 轴）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取本地位置变量 P0001 的值
    std::vector<double> pos;
    auto ret = tl::get_local_pos_p_value(socket_fd, "P0001", pos);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取本地位置变量 P 值失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] P0001 的位置（共 " << pos.size() << " 位）:" << std::endl;
    for (size_t i = 0; i < pos.size(); ++i) {
        std::cout << "  [" << i << "] " << pos[i] << std::endl;
    }
```

### 4.11.12 set_default_cartesian_params - 设置笛卡尔参数为默认值

**方法**：Result set_default_cartesian_params(SOCKETFD socketFd);

**功能描述**：将机械臂末端（笛卡尔）相关参数恢复为默认值。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置机械臂末端参数为默认值
    auto ret = tl::set_default_cartesian_params(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置笛卡尔参数为默认值失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置笛卡尔参数为默认值成功" << std::endl;
```

## 4.12 工具手相关接口
**头文件：include/tl_interface.h**
**相关示例代码：04-示例\cpp\ex_tool_hand_number.cpp、04-示例\cpp\ex_coord_tool.cpp、04-示例\cpp\ex_info_query.cpp**

### 4.12.1 set_tool_hand_number - 设置工具手编号

**方法**：Result set_tool_hand_number(SOCKETFD socketFd, int toolNum);

**功能描述**：设定末端工具对应的工具组编号，用于控制器匹配工具坐标系、负载参数及碰撞检测包络配置。

**参数**：

-   socketFd：已连接的句柄。

-   toolNum：工具手编号。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置工具手编号为 2
    int tool_num = 2;
    auto ret = tl::set_tool_hand_number(socket_fd, tool_num);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置工具手编号失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置工具手编号成功（toolNum = " << tool_num << "）" << std::endl;
```

### 4.12.2 get_tool_hand_number - 获取当前工具手编号

**方法**：Result get_tool_hand_number(SOCKETFD socketFd, int& toolNum);

**功能描述**：获取当前使用的工具手编号。

**参数**：

-   socketFd：已连接的句柄。

-   toolNum：输出，当前使用的工具手编号。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取当前工具手编号（set 后需加延迟再 get，确保读取到最新值）
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
    int get_tool_num = -1;
    auto ret = tl::get_tool_hand_number(socket_fd, get_tool_num);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取工具手编号失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 当前工具手编号: " << get_tool_num << std::endl;
```

### 4.12.3 set_tool_hand_param - 设置工具手参数

**方法**：Result set_tool_hand_param(SOCKETFD socketFd, int toolNum, ToolParam param);

**功能描述**：设置指定工具手的参数（工具坐标系偏移、负载等）。

**参数**：

-   socketFd：已连接的句柄。

-   toolNum：工具手编号。

-   param：工具手参数结构体（ToolParam），可设置以下成员：

    -   X / Y / Z：X / Y / Z 轴偏移，单位 mm

    -   A / B / C：绕 A / B / C 轴旋转，单位 度

    -   payloadMass：负载质量，单位 kg

    -   payloadInertia：负载惯量

    -   payloadMassCenter_X / Y / Z：负载质心，单位 mm

    -   note：注释

    -   maxToolRangeX / Y / Z、minToolRangeX / Y / Z：工具干涉区最大 / 最小范围

    -   toolHandMethod：工具手方式，0：控制点 1：立方体

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置工具手参数（编号 1）
    int tool_num = 1;
    tl::ToolParam tool_param;
    tool_param.X = 0;     // X 轴偏移 (mm)
    tool_param.Y = 0;     // Y 轴偏移 (mm)
    tool_param.Z = 0;     // Z 轴偏移 (mm)
    tool_param.A = 0;     // 绕 A 轴旋转 (度)
    tool_param.B = 0;     // 绕 B 轴旋转 (度)
    tool_param.C = 0;     // 绕 C 轴旋转 (度)

    auto ret = tl::set_tool_hand_param(socket_fd, tool_num, tool_param);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置工具手参数失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置工具手参数成功" << std::endl;
```

### 4.12.4 get_tool_hand_param - 获取当前工具手参数

**方法**：Result get_tool_hand_param(SOCKETFD socketFd, int toolNum, ToolParam& param);

**功能描述**：获取指定工具手的参数（结构体成员同 4.12.3）。

**参数**：

-   socketFd：已连接的句柄。

-   toolNum：工具手编号。

-   param：输出，工具手参数结构体（ToolParam）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取工具手参数（编号 1）
    int tool_num = 1;
    tl::ToolParam tool_param;
    auto ret = tl::get_tool_hand_param(socket_fd, tool_num, tool_param);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取工具手参数失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 工具手 " << tool_num << " 参数:" << std::endl;
    std::cout << "  X=" << tool_param.X << " Y=" << tool_param.Y
              << " Z=" << tool_param.Z << std::endl;
    std::cout << "  A=" << tool_param.A << " B=" << tool_param.B
              << " C=" << tool_param.C << std::endl;
```

### 4.12.5 set_tool_coordinate_range - 设置工具包络球参数（工具坐标范围参数）

**方法**：Result set_tool_coordinate_range(SOCKETFD socketFd, int tool_number, const ToolCoordinateRange& range_param);

**功能描述**：设置工具坐标范围参数（工具包络球），用于碰撞检测包络计算。

**参数**：

-   socketFd：已连接的句柄。

-   tool_number：工具编号。

-   range_param：工具坐标范围参数结构体（ToolCoordinateRange）：

    -   min_range_x / max_range_x：X 轴最小 / 最大范围

    -   min_range_y / max_range_y：Y 轴最小 / 最大范围

    -   min_range_z / max_range_z：Z 轴最小 / 最大范围

    -   tool_hand_method：工具握持方式

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置工具坐标范围参数（编号 1）
    int tool_number = 1;
    tl::ToolCoordinateRange range_param;
    range_param.min_range_x = -500.0;
    range_param.max_range_x = 500.0;
    range_param.min_range_y = -400.0;
    range_param.max_range_y = 400.0;
    range_param.min_range_z = -300.0;
    range_param.max_range_z = 300.0;
    range_param.tool_hand_method = 1;

    auto ret = tl::set_tool_coordinate_range(socket_fd, tool_number, range_param);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置工具" << tool_number << "坐标范围参数失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置工具坐标范围参数成功" << std::endl;
```

### 4.12.6 get_tool_coordinate_range - 获取工具包络球参数（工具坐标范围参数）

**方法**：Result get_tool_coordinate_range(SOCKETFD socketFd, int tool_number, ToolCoordinateRange& range_param);

**功能描述**：获取指定工具的坐标范围参数（工具包络球，结构体成员同 4.12.5）。

**参数**：

-   socketFd：已连接的句柄。

-   tool_number：工具编号。

-   range_param：输出，工具坐标范围参数结构体（ToolCoordinateRange）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取工具坐标范围参数（编号 1）
    int tool_number = 1;
    tl::ToolCoordinateRange range_param;
    auto ret = tl::get_tool_coordinate_range(socket_fd, tool_number, range_param);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取工具" << tool_number << "坐标范围参数失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << std::fixed << std::setprecision(4);
    std::cout << "[信息] 工具 " << tool_number << " 坐标范围参数:" << std::endl;
    std::cout << "  X轴范围: [" << range_param.min_range_x
              << ", " << range_param.max_range_x << "] mm" << std::endl;
    std::cout << "  Y轴范围: [" << range_param.min_range_y
              << ", " << range_param.max_range_y << "] mm" << std::endl;
    std::cout << "  Z轴范围: [" << range_param.min_range_z
              << ", " << range_param.max_range_z << "] mm" << std::endl;
    std::cout << "  工具握持方式: " << range_param.tool_hand_method << std::endl;
```

## 4.13 示教操作接口
**头文件：include/tl_interface.h**
**相关示例代码：04-示例\cpp\ex_teach_control.cpp**

### 4.13.1 robot_start_jogging - 开始点动

**方法**：Result robot_start_jogging(SOCKETFD socketFd, int axis, bool dir);

**功能描述**：开始示教点动，驱动指定轴沿指定方向连续运动（需在示教模式下使用，且会直接驱动机器人运动，运行前请确保安全区域无人）。

**参数**：

-   socketFd：已连接的句柄。

-   axis：轴号。

-   dir：方向，true 正方向 / false 反方向。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 示教点动（需先切换为示教模式）
    auto ret = tl::set_current_mode(socket_fd, tl::RobotMode::TEACH);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 切换示教模式失败，错误码: " << ret << std::endl;
        return -1;
    }

    // 开始点动：轴 1，正方向
    int axis = 1;
    bool direction = true;
    ret = tl::robot_start_jogging(socket_fd, axis, direction);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 示教点动失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 示教点动成功" << std::endl;

    // 点动运行一段时间后，调用 robot_stop_jogging 停止
    std::this_thread::sleep_for(std::chrono::seconds(5));
```

### 4.13.2 robot_stop_jogging - 停止点动

**方法**：Result robot_stop_jogging(SOCKETFD socketFd, int axis);

**功能描述**：停止指定轴的点动运动。

**参数**：

-   socketFd：已连接的句柄。

-   axis：轴号。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 停止轴 1 的点动
    int axis = 1;
    auto ret = tl::robot_stop_jogging(socket_fd, axis);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 停止点动失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 停止点动成功" << std::endl;
```

## 4.14 全局路点管理接口
**头文件：include/tl_interface.h**
**相关示例代码：04-示例\cpp\ex_global_position.cpp**

### 4.14.1 set_global_position - 新增/设置全局路点

**方法**：Result set_global_position(SOCKETFD socketFd, std::string posName, std::vector< double > pos);

**功能描述**：创建或修改一个持久化的全局位置变量（路点），可通过名称直接调用。

**参数**：

-   socketFd：已连接的句柄。

-   posName：全局位置名，如 "GP0001"。

-   pos：14 位点位数组，含义如下：

    -   [0]：坐标系，0：关节 1：基坐标 2：工具 3：用户

    -   [1]：0 角度制 / 1 弧度制

    -   [2]：形态

    -   [3]：工具手坐标序号

    -   [4]：用户坐标序号

    -   [5] [6]：备用

    -   [7-13]：点位信息

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置全局路点
    std::string posName = "GP_test0";
    std::vector<double> posInfo {0, 1, 2, 3, 4, 5, 6};
    auto ret = tl::set_global_position(socket_fd, posName, posInfo);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置全局路点失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置全局路点成功" << std::endl;
```

### 4.14.2 get_global_position - 查询全局 GP 点位

**方法**：Result get_global_position(SOCKETFD socketFd, std::string posName, std::vector< double >& pos);

**功能描述**：查询指定名称的全局 GP 点位。

**参数**：

-   socketFd：已连接的句柄。

-   posName：全局位置名，如 "GP0001"。

-   pos：输出，全局点位数组，长度 14；前 7 位为点位的坐标、姿态等信息，后 7 位为机器人位置。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询全局路点
    std::vector<double> queriedPos;
    auto ret = tl::get_global_position(socket_fd, posName, queriedPos);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询全局路点失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 查询全局路点成功，位置为:";
    for (const auto& pos : queriedPos) {
        std::cout << " " << pos;
    }
    std::cout << std::endl;
```

### 4.14.3 set_global_string - 设置全局字符串变量

**方法**：Result set_global_string(SOCKETFD socketFd, const std::string& varName, const std::string& varValue);

**功能描述**：设置全局字符串变量的值。

**参数**：

-   socketFd：已连接的句柄。

-   varName：变量名，如 "GS001"。

-   varValue：字符串变量值。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置全局字符串变量
    auto ret = tl::set_global_string(socket_fd, "GS001", "hello");
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置全局字符串变量失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置全局字符串变量成功" << std::endl;
```

### 4.14.4 get_global_string - 获取全局字符串变量

**方法**：Result get_global_string(SOCKETFD socketFd, const std::string& varName, std::string& value);

**功能描述**：查询全局字符串变量的值。

**参数**：

-   socketFd：已连接的句柄。

-   varName：变量名，如 "GS001"。

-   value：输出，变量值。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取全局字符串变量
    std::string value;
    auto ret = tl::get_global_string(socket_fd, "GS001", value);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取全局字符串变量失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 全局字符串变量 GS001 = " << value << std::endl;
```

### 4.14.5 get_global_sync_position - 获取全局同步位置

**方法**：Result get_global_sync_position(SOCKETFD socketFd, const std::string& posName, std::vector< double >& pos);

**功能描述**：查询全局 GE 点位（含外部轴）。

**参数**：

-   socketFd：已连接的句柄。

-   posName：全局位置名，如 "GE0001"。

-   pos：输出，全局点位数组，长度 21；前 7 位为点位的坐标、姿态等信息，中间 7 位为机器人位置，后 7 位为外部轴位置。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取全局同步位置（GE 点）
    std::vector<double> pos;
    auto ret = tl::get_global_sync_position(socket_fd, "GE0001", pos);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取全局同步位置失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] GE0001 位置（共 " << pos.size() << " 位）:" << std::endl;
    for (size_t i = 0; i < pos.size(); ++i) {
        std::cout << "  [" << i << "] " << pos[i] << std::endl;
    }
```

### 4.14.6 get_global_variant - 获取全局变量

**方法**：Result get_global_variant(SOCKETFD socketFd, const std::string& varName, double& value);

**功能描述**：查询全局变量的值。

**参数**：

-   socketFd：已连接的句柄。

-   varName：全局变量名，支持形式如 "GI001" / "GD001" / "GB001"。

-   value：输出，变量值。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取全局变量
    double value = 0.0;
    auto ret = tl::get_global_variant(socket_fd, "GD001", value);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取全局变量失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 全局变量 GD001 = " << value << std::endl;
```

## 4.15 模式与 IO 控制接口
**头文件：include/tl_interface.h、include/tl_io.h**
**相关示例代码：04-示例\cpp\ex_digital_io.cpp、04-示例\cpp\ex_move_control.cpp**

### 4.15.1 set_current_mode - 设置机器人模式（切换示教模式和运动模式）

**方法**：Result set_current_mode(SOCKETFD socketFd, RobotMode mode);

**功能描述**：切换控制器运行模式：示教模式（手动）、远程模式、运行模式（自动运行作业）。推荐使用 RobotMode 枚举重载版本，int 旧版已废弃。切换为运行模式后将自动进入伺服上电状态，无须额外上电。

**参数**：

-   socketFd：已连接的句柄。

-   mode：目标模式，RobotMode 枚举：

    -   RobotMode::TEACH：示教模式

    -   RobotMode::REMOTE：远程模式

    -   RobotMode::RUN：运行模式

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 切换为示教模式
    auto ret = tl::set_current_mode(socket_fd, tl::RobotMode::TEACH);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 切换示教模式失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 已切换为示教模式" << std::endl;
```

### 4.15.2 set_digital_output - 设置数字 IO 输出

**方法**：Result set_digital_output(SOCKETFD socketFd, int port, IoLevel value);

**功能描述**：设置指定数字输出端口的状态。推荐使用 IoLevel 枚举重载版本，int 旧版已废弃。

**参数**：

-   socketFd：已连接的句柄。

-   port：输出端口号，范围【1，最大端口数】。

-   value：输出电平，IoLevel 枚举：

    -   IoLevel::OFF：输出关闭（低电平）

    -   IoLevel::ON：输出打开（高电平）

**返回值**：

-   0：成功。

-   非0：失败（如端口号越界）。

**使用示例**：
```cpp
    // 设置数字 IO 输出（端口 1 输出高电平）
    int io_port = 1;
    auto ret = tl::set_digital_output(socket_fd, io_port, tl::IoLevel::ON);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置数字 IO 输出失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置数字 IO 输出成功" << std::endl;
```

### 4.15.3 get_digital_output - 查询数字 IO 输出

**方法**：Result get_digital_output(SOCKETFD socketFd, std::vector< int >& out);

**功能描述**：一次获取所有数字输出端口的电平状态（通常 64 路）。

**参数**：

-   socketFd：已连接的句柄。

-   out：输出，存储各端口状态（0 或 1）的数组，长度 64。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询所有数字输出
    std::vector<int> output_values;
    auto ret = tl::get_digital_output(socket_fd, output_values);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询数字 IO 输出失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 查询数字 IO 输出成功，状态为:";
    for (const auto& state : output_values) {
        std::cout << " " << state;
    }
    std::cout << std::endl;
```

### 4.15.4 get_digital_input - 获取所有 IO 输入状态

**方法**：Result get_digital_input(SOCKETFD socketFd, std::vector< int >& in);

**功能描述**：一次获取所有数字输入端口的电平状态（通常 64 路）。

**参数**：

-   socketFd：已连接的句柄。

-   in：输出，存储各输入端口状态的数组，长度 64。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取所有数字输入状态
    std::vector<int> input_values;
    auto ret = tl::get_digital_input(socket_fd, input_values);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取数字 IO 输入失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 获取数字 IO 输入成功，状态为:";
    for (const auto& state : input_values) {
        std::cout << " " << state;
    }
    std::cout << std::endl;
```

### 4.15.5 set_analog_output - 设置模拟量输出

**方法**：Result set_analog_output(SOCKETFD socketFd, int port, double value);

**功能描述**：设置指定模拟量输出端口的数值。

**参数**：

-   socketFd：已连接的句柄。

-   port：端口号。

-   value：数值，范围 0≤value≤10。

**返回值**：

-   0：成功。

-   非0：失败（如数值越界）。

**使用示例**：
```cpp
    // 设置模拟量输出（端口 1，输出 5.0V）
    int port = 1;
    auto ret = tl::set_analog_output(socket_fd, port, 5.0);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置模拟量输出失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置模拟量输出成功" << std::endl;
```

### 4.15.6 get_analog_input - 获取模拟量输入

**方法**：Result get_analog_input(SOCKETFD socketFd, std::vector< double >& ain);

**功能描述**：一次获取所有模拟量输入端口的数值。

**参数**：

-   socketFd：已连接的句柄。

-   ain：输出，模拟量输入数组，最大长度 64。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取所有模拟量输入
    std::vector<double> analog_input;
    auto ret = tl::get_analog_input(socket_fd, analog_input);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取模拟量输入失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 获取模拟量输入成功，共 " << analog_input.size() << " 路" << std::endl;
```

### 4.15.7 get_analog_output - 获取模拟量输出

**方法**：Result get_analog_output(SOCKETFD socketFd, std::vector< double >& aout);

**功能描述**：一次获取所有模拟量输出端口的数值。

**参数**：

-   socketFd：已连接的句柄。

-   aout：输出，模拟量输出数组，最大长度 64。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取所有模拟量输出
    std::vector<double> analog_output;
    auto ret = tl::get_analog_output(socket_fd, analog_output);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取模拟量输出失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 获取模拟量输出成功，共 " << analog_output.size() << " 路" << std::endl;
```

### 4.15.8 get_io_type - 获取 IO 类型

**方法**：Result get_io_type(SOCKETFD socketFd, IOtype& io_type);

**功能描述**：获取 IO 型号和端口数量信息。

**参数**：

-   socketFd：已连接的句柄。

-   io_type：输出，IOtype 结构体：

    -   num：IO 板数量

    -   type：IO 型号列表

    -   io_port_sum：IO 端口数量，二维数组，每块 IO 板为 [数字输入端口数, 数字输出端口数, 模拟输入端口数, 模拟输出端口数]

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取 IO 类型信息
    tl::IOtype io_type;
    auto ret = tl::get_io_type(socket_fd, io_type);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取 IO 类型失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] IO 板数量: " << io_type.num << std::endl;
    for (size_t i = 0; i < io_type.type.size(); ++i) {
        std::cout << "  IO 板 " << i << " 型号: " << io_type.type[i] << std::endl;
    }
```

### 4.15.9 get_IO_reset_function - 获取 IO 复位功能

**方法**：Result get_IO_reset_function(SOCKETFD socketFd, int robotNum, IoResetType type, std::vector< int >& enable, std::vector< int >& value);

**功能描述**：获取 IO 复位相关参数。推荐使用 IoResetType 枚举重载版本，int 旧版已废弃。

**参数**：

-   socketFd：已连接的句柄。

-   robotNum：机器人编号（1-4）。

-   type：复位类型，IoResetType 枚举：

    -   IoResetType::REMOTE_IO：远程 IO 复位

    -   IoResetType::MODE_STOP：切模式停止

    -   IoResetType::PROGRAM_ERROR：程序报错

-   enable：输出，是否复位容器，大小为所有 IO 板输出端口数。

-   value：输出，复位值容器，大小为所有 IO 板输出端口数。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取远程 IO 复位参数
    std::vector<int> enable;
    std::vector<int> value;
    auto ret = tl::get_IO_reset_function(socket_fd, 1, tl::IoResetType::REMOTE_IO, enable, value);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取 IO 复位功能失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 获取 IO 复位功能成功，端口数: " << enable.size() << std::endl;
```

## 4.16 算法接口
**头文件：include/tl_interface.h、include/tl_utility.h**
**相关示例代码：04-示例\cpp\ex_coord_transform.cpp**

### 4.16.1 get_origin_coord_to_target_coord - 坐标转换算法

**方法**：Result get_origin_coord_to_target_coord(SOCKETFD socketFd, Coord originCoord, std::vector< double > originPos, Coord targetCoord, std::vector< double >& targetPos, bool& convert_state, int form = 0, const std::vector< double >& reference_pos = {});

**功能描述**：在不同坐标系之间进行空间坐标转换。从关节坐标系转换为直角坐标系时为正运动学解算，从直角坐标系转换为关节坐标系时为逆运动学解算。接口仅做纯数学数值运算，不会驱动机械臂运动、不会触发伺服下电；逆解失败（奇异点位姿、目标位姿超出可达空间）时返回 EXCEPTION（-5）。推荐使用 Coord 枚举重载版本，int 旧版已废弃。接口依赖机械臂通信链路，建立连接后才可调用。工具坐标系（TOOL）转换由控制器端实现（语义与控制器端一致，SDK 透传）；如需以调用时刻当前 TCP 为原点的工具坐标系位姿互转，请使用 get_forward_kinematics / get_inverse_kinematics / convert_cartesian_coord。

> **⚠ 废弃提示**：带 `convert_state` 出参的重载已废弃——该出参冗余，逆解结果已反映在返回值。请使用无 `convert_state` 的枚举重载，或语义更明确的 `get_forward_kinematics` / `get_inverse_kinematics` / `convert_cartesian_coord`。

**参数**：

-   socketFd：已连接的句柄。

-   originCoord：原坐标系，Coord 枚举（JOINT / BASE / TOOL / USER）。

-   originPos：要进行转换的坐标值 [X, Y, Z, A, B, C]：

    -   关节坐标：0-6 轴，范围 [-10000, 10000]（度）

    -   基坐标：0-2 轴范围 [-10000, 10000]（mm），3-6 轴范围 [-3.1416, 3.1416]（rad）

    -   工具坐标：同基坐标

    -   用户坐标：同基坐标

-   targetCoord：目标坐标系，Coord 枚举（JOINT / BASE / TOOL / USER）。

-   targetPos：输出，转换后的坐标值（点位数组）。

-   convert_state：输出，true 逆解成功 / false 逆解失败。

-   form：形态（默认 0，与控制器协议对齐）。

-   reference_pos：参考点（默认空）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 正解：关节坐标 → 基坐标
    std::vector<double> joint_pos = {10, 20, 30, 0, 0, 0}; // 关节角度 [°]
    std::vector<double> cartesian_pos;
    bool convert_state = false;
    auto ret = tl::get_origin_coord_to_target_coord(
        socket_fd, tl::Coord::JOINT, joint_pos, tl::Coord::BASE, cartesian_pos, convert_state);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 坐标转换失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 正解成功: 位移 X=" << cartesian_pos[0]
              << " Y=" << cartesian_pos[1] << " Z=" << cartesian_pos[2] << " (mm)" << std::endl;

    // 逆解：基坐标 → 关节坐标
    std::vector<double> joint_back;
    ret = tl::get_origin_coord_to_target_coord(
        socket_fd, tl::Coord::BASE, cartesian_pos, tl::Coord::JOINT, joint_back, convert_state);
    if (ret != tl::Result::SUCCESS || !convert_state) {
        std::cerr << "[ERROR] 逆解失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 逆解成功，关节角度:";
    for (const auto& j : joint_back) {
        std::cout << " " << j;
    }
    std::cout << std::endl;
```

### 4.16.2 get_quat2rpy - 四元数 转 欧拉角

**方法**：Result get_quat2rpy(SOCKETFD socketFd, std::vector< double > quat_vector, std::vector< double >& rpy_res);

**功能描述**：将四元数转换为欧拉角，接口依赖机械臂通信链路，建立连接后才可调用。

**参数**：

-   socketFd：已连接的句柄。

-   quat_vector：输入，四元数向量，4 元素 [w, x, y, z]（w 在首位；须为单位四元数）。

-   rpy_res：输出，欧拉角向量，3 元素 [rx, ry, rz]（弧度）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 四元数转欧拉角
    std::vector<double> quat = {1.0, 0.0, 0.0, 0.0}; // [w, x, y, z]
    std::vector<double> rpy;
    auto ret = tl::get_quat2rpy(socket_fd, quat, rpy);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 四元数转欧拉角失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 欧拉角 [rad]: Rx=" << rpy[0]
              << " Ry=" << rpy[1] << " Rz=" << rpy[2] << std::endl;
```

### 4.16.3 get_rpy2quat - 欧拉角 转 四元数

**方法**：Result get_rpy2quat(SOCKETFD socketFd, std::vector< double > rpy_vector, std::vector< double >& quat_res);

**功能描述**：将欧拉角转换为四元数，接口依赖机械臂通信链路，建立连接后才可调用。

**参数**：

-   socketFd：已连接的句柄。

-   rpy_vector：输入，欧拉角向量，3 元素 [rx, ry, rz]（弧度）。

-   quat_res：输出，四元数向量，4 元素 [w, x, y, z]（w 在首位）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 欧拉角转四元数
    std::vector<double> rpy = {0.2, 0.3, 0.5}; // rad
    std::vector<double> quat;
    auto ret = tl::get_rpy2quat(socket_fd, rpy, quat);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 欧拉角转四元数失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 四元数 [w, x, y, z]: "
              << quat[0] << ", " << quat[1] << ", " << quat[2] << ", " << quat[3] << std::endl;
```

### 4.16.4 get_rpy2r - 欧拉角 转 旋转矩阵

**方法**：Result get_rpy2r(SOCKETFD socketFd, std::vector< double > rpy_vector, std::vector< double >& r_res);

**功能描述**：将欧拉角转换为旋转矩阵，接口依赖机械臂通信链路，建立连接后才可调用。

**参数**：

-   socketFd：已连接的句柄。

-   rpy_vector：输入，欧拉角向量，3 元素 [rx, ry, rz]（弧度）。

-   r_res：输出，旋转矩阵 9 元素，行主序。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 欧拉角转旋转矩阵
    std::vector<double> rpy = {0.0, 0.0, M_PI_2}; // rad
    std::vector<double> rot_mat;
    auto ret = tl::get_rpy2r(socket_fd, rpy, rot_mat);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 欧拉角转旋转矩阵失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 旋转矩阵（3x3，行主序）:" << std::endl;
    for (int i = 0; i < 3; ++i) {
        std::cout << "  " << rot_mat[i * 3] << " " << rot_mat[i * 3 + 1] << " " << rot_mat[i * 3 + 2] << std::endl;
    }
```

### 4.16.5 get_tr2r - 位姿 转 旋转矩阵

**方法**：Result get_tr2r(SOCKETFD socketFd, std::vector< double > tr_matrix, std::vector< double >& r_res);

**功能描述**：将位姿矩阵（4x4 齐次变换矩阵）转换为旋转矩阵（3x3），提取旋转部分，平移部分丢弃，接口依赖机械臂通信链路，建立连接后才可调用。

**参数**：

-   socketFd：已连接的句柄。

-   tr_matrix：输入，位姿矩阵，vector 长度 16（行主序，R 部分无量纲，T 部分单位 mm）。

-   r_res：输出，旋转矩阵，vector 长度 9（行主序）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 位姿矩阵转旋转矩阵（构造绕 Z 转 90°、平移 (100, 200, 300) mm 的位姿矩阵）
    double cos90 = cos(M_PI_2), sin90 = sin(M_PI_2);
    std::vector<double> tr_in = {
        cos90, -sin90, 0.0, 100.0,
        sin90,  cos90, 0.0, 200.0,
        0.0,    0.0,   1.0, 300.0,
        0.0,    0.0,   0.0, 1.0
    };
    std::vector<double> R;
    auto ret = tl::get_tr2r(socket_fd, tr_in, R);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 位姿转旋转矩阵失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 旋转矩阵（3x3，行主序）:" << std::endl;
    for (int i = 0; i < 3; ++i) {
        std::cout << "  " << R[i * 3] << " " << R[i * 3 + 1] << " " << R[i * 3 + 2] << std::endl;
    }
```

### 4.16.6 get_r2tr - 旋转矩阵 转 位姿矩阵

**方法**：Result get_r2tr(SOCKETFD socketFd, std::vector< double > r_matrix, std::vector< double >& tr_res);

**功能描述**：将旋转矩阵（3x3）转换为位姿矩阵（4x4 齐次变换矩阵），平移部分输出为 0。接口依赖机械臂通信链路，建立连接后才可调用。

**参数**：

-   socketFd：已连接的句柄。

-   r_matrix：输入，旋转矩阵，vector 长度 9（行主序）。

-   tr_res：输出，位姿矩阵，vector 长度 16（行主序，R 部分无量纲，T 部分为 0）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 旋转矩阵转位姿矩阵（R 为前面 get_tr2r 的输出）
    std::vector<double> tr_out;
    auto ret = tl::get_r2tr(socket_fd, R, tr_out);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 旋转矩阵转位姿矩阵失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 位姿矩阵（4x4，行主序，平移部分为 0）:" << std::endl;
    for (int i = 0; i < 4; ++i) {
        std::cout << "  " << tr_out[i * 4] << " " << tr_out[i * 4 + 1] << " "
                  << tr_out[i * 4 + 2] << " " << tr_out[i * 4 + 3] << std::endl;
    }
```

### 4.16.7 get_forward_kinematics - 正运动学解算

**方法**：Result get_forward_kinematics(SOCKETFD socketFd, Coord frame, const std::vector< double >& joints, std::vector< double >& pose);

**功能描述**：将关节角解算为指定位姿坐标系下的 TCP 位姿。接口仅做纯数学数值运算，不会驱动机械臂运动、不会触发伺服下电。BASE / USER 由控制器解算；TOOL 由 SDK 在基坐标系结果上做工具坐标系变换（工具原点即 TCP，TCP 在自身工具坐标系下恒为原点位姿）。

**参数**：

-   socketFd：已连接的句柄。

-   frame：输出位姿所在坐标系，Coord 枚举（BASE / TOOL / USER），不支持 JOINT（传入返回 PARAM_ERR）。

-   joints：输入关节角，6 或 7 元素（度；7 元素时第 7 位为外部轴，6 轴机器人补 0；6 元素视为无外部轴）。

-   pose：输出，位姿 7 元素 [X, Y, Z, RX, RY, RZ]（位移 mm + 姿态 rad，第 7 位为外部轴透传）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    std::vector<double> joint_pos = {0, 0, 0, 0, 0, 0, 0}; // 关节角度 [°]
    std::vector<double> pose;
    auto ret = tl::get_forward_kinematics(socket_fd, tl::Coord::BASE, joint_pos, pose);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 正解失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] TCP 位姿: X=" << pose[0] << " Y=" << pose[1] << " Z=" << pose[2] << " (mm)" << std::endl;
```

### 4.16.8 get_inverse_kinematics - 逆运动学解算
**方法**：Result get_inverse_kinematics(SOCKETFD socketFd, Coord frame, const std::vector< double >& pose, std::vector< double >& joints, int form = 0, const std::vector< double >& reference_pos = {});

**功能描述**：将指定位姿坐标系下的目标位姿逆解为关节角。接口仅做纯数学数值运算，不会驱动机械臂运动、不会触发伺服下电；入参/坐标系非法返回 PARAM_ERR，奇异点位姿、目标位姿超出可达空间等解算失败返回 EXCEPTION（-5）并清空 joints。BASE / USER 由控制器解算；TOOL 输入位姿锚定在调用时刻的当前工具坐标系（工具系随机械臂运动，SDK 取当前 TCP 位姿构造工具系变换后交控制器逆解）。

**参数**：

-   socketFd：已连接的句柄。

-   frame：输入位姿所在坐标系，Coord 枚举（BASE / TOOL / USER），不支持 JOINT（传入返回 PARAM_ERR）。

-   pose：输入位姿，6 或 7 元素 [X, Y, Z, RX, RY, RZ]（位移 mm + 姿态 rad；7 元素时第 7 位为外部轴透传，6 元素视为无外部轴）。

-   joints：输出，关节角 7 元素（度）。


-   form：形态（默认 0）。

-   reference_pos：参考点（默认空，逆解优先选择离参考点最近的形态）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 工具坐标系下沿工具 Z 方向前进 50mm 的目标点逆解
    std::vector<double> target_tool = {0, 0, 50, 0, 0, 0, 0}; // 工具坐标系下 [mm, rad]
    std::vector<double> target_joints;
    auto ret = tl::get_inverse_kinematics(
        socket_fd, tl::Coord::TOOL, target_tool, target_joints);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 逆解失败，错误码: " << ret << std::endl;
        return -1;
    }
```

### 4.16.9 convert_cartesian_coord - 笛卡尔坐标系间转换

**方法**：Result convert_cartesian_coord(SOCKETFD socketFd, Coord from, const std::vector< double >& pos, Coord to, std::vector< double >& out);

**功能描述**：在基坐标、工具、用户坐标系之间直接转换位姿，不经关节解算。接口仅做纯数学数值运算，不会驱动机械臂运动、不会触发伺服下电。工具坐标系参与的转换由 SDK 本地经基坐标系枢纽完成（工具坐标系位姿 = 当前 TCP 位姿，锚定调用时刻）；基坐标与用户坐标间转换由控制器解算；同坐标系输入原样返回。

**参数**：

-   socketFd：已连接的句柄。

-   from：输入位姿所在坐标系，Coord 枚举（BASE / TOOL / USER），不支持 JOINT（传入返回 PARAM_ERR）。

-   pos：输入位姿，6 或 7 元素 [X, Y, Z, RX, RY, RZ]（位移 mm + 姿态 rad；7 元素时第 7 位为外部轴透传，6 元素视为无外部轴）。

-   to：输出位姿所在坐标系，Coord 枚举（BASE / TOOL / USER），不支持 JOINT（传入返回 PARAM_ERR）。

-   out：输出，位姿 7 元素（位移 mm + 姿态 rad，第 7 位为外部轴透传）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 基坐标系位姿转换为工具坐标系表达
    std::vector<double> pose_base = {430.7, -41.4, 415.3, -3.13, -0.08, 0.46}; // [mm, rad]
    std::vector<double> pose_tool;
    auto ret = tl::convert_cartesian_coord(
        socket_fd, tl::Coord::BASE, pose_base, tl::Coord::TOOL, pose_tool);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 坐标系转换失败，错误码: " << ret << std::endl;
        return -1;
    }
```

### 4.16.10 本地坐标变换接口（无需连接控制器）

以下 4.16.11 ~ 4.16.18 为本组 `include/tl_utility.h` 提供的**纯本地数学工具接口**（不再属于 `tl_interface.h`）：结果语义与 4.16.2 ~ 4.16.6 的 `get_*` 接口一致，但不依赖控制器连接、不发送报文、不抛异常（`noexcept`），可在任意时刻调用。接口均为**按值返回定长 `std::array`**（元素个数编译期确定）——无 `Result` 返回值、无出参参数、无错误码；输入不做有限性校验，NaN/Inf 按浮点语义传播，调用方需要时自行校验。约定：位移单位 mm、姿态角弧度，旋转序与控制器位姿一致（`R = Rx·Ry·Rz`），矩阵行主序。本组接口以**单头文件（header-only）** 实现、随调用方代码直接内联：`r2tr` / `tr2r` 在所有编译器上均为 `constexpr`；其余接口在 GCC 下为 `constexpr`（可直接用于常量表达式与 `static_assert`），Clang/MSVC 因 C++17 数学函数非 `constexpr` 退化为 `inline`（运行期求值，仍可内联）。本组接口仍可与控制器端 `get_*`（4.16.2 ~ 4.16.6）对照验证数学约定。下方示例需包含 `<array>` 与 `#include "tl_utility.h"`（或一站式聚合头 `#include "tl_api.h"`）。

### 4.16.11 quat2rpy - 四元数转欧拉角（本地实现）

**方法**：std::array< double, 3 > quat2rpy(const std::array< double, 4 >& quat) noexcept;

**功能描述**：将四元数转换为欧拉角，纯本地计算，无需连接控制器。

**参数**：

-   quat：输入四元数，4 元素 [w, x, y, z]（w 在首位，不校验单位性）。

**返回值**：

-   直接返回欧拉角，3 元素 [rx, ry, rz]（弧度）；入参元素个数在编译期确定，无需运行时校验。


**使用示例**：
```cpp
    std::array<double, 4> quat = {0.7071068, 0.0, 0.0, 0.7071068};
    std::array<double, 3> rpy = tl::quat2rpy(quat);   // 无需 socket，无错误码
    std::cout << "[信息] 欧拉角 [rad]: Rx=" << std::fixed << std::setprecision(6) << rpy[0]
              << " Ry=" << rpy[1] << " Rz=" << rpy[2] << std::endl;
```

### 4.16.12 rpy2quat - 欧拉角转四元数（本地实现）

**方法**：std::array< double, 4 > rpy2quat(const std::array< double, 3 >& rpy) noexcept;

**功能描述**：将欧拉角转换为四元数，纯本地计算，无需连接控制器。与 `quat2rpy` 互逆。

**参数**：

-   rpy：输入欧拉角，3 元素 [rx, ry, rz]（弧度）。

**返回值**：

-   直接返回四元数，4 元素 [w, x, y, z]（w 在首位，保证 w ≥ 0）；入参元素个数在编译期确定，无需运行时校验。

**使用示例**：
```cpp
    std::array<double, 3> rpy_in = {0.2, 0.3, 0.5};   // rad
    std::array<double, 4> quat = tl::rpy2quat(rpy_in);
    std::cout << "[信息] 四元数 [w, x, y, z]: "
              << std::fixed << std::setprecision(6)
              << quat[0] << ", " << quat[1] << ", " << quat[2] << ", " << quat[3] << std::endl;
```

### 4.16.13 rpy2r - 欧拉角转旋转矩阵（本地实现）

**方法**：std::array< double, 9 > rpy2r(const std::array< double, 3 >& rpy) noexcept;

**功能描述**：将欧拉角转换为旋转矩阵（`R = Rx(rx)·Ry(ry)·Rz(rz)`），纯本地计算，无需连接控制器。与 `r2rpy` 互逆。

**参数**：

-   rpy：输入欧拉角，3 元素 [rx, ry, rz]（弧度）。

**返回值**：

-   直接返回旋转矩阵，9 元素，行主序；入参元素个数在编译期确定，无需运行时校验。

**使用示例**：
```cpp
    std::array<double, 3> rpy = {0.0, 0.0, 1.5707963};   // rad
    std::array<double, 9> rot_mat = tl::rpy2r(rpy);
    std::cout << "[信息] 旋转矩阵（行主序）:" << std::endl;
    for (int r = 0; r < 3; ++r) {
        std::cout << "  ";
        for (int c = 0; c < 3; ++c) {
            std::cout << std::fixed << std::setprecision(6) << std::setw(12) << rot_mat[r * 3 + c];
        }
        std::cout << std::endl;
    }
```

### 4.16.14 r2rpy - 旋转矩阵转欧拉角（本地实现）

**方法**：std::array< double, 3 > r2rpy(const std::array< double, 9 >& r_matrix) noexcept;

**功能描述**：将旋转矩阵转换为欧拉角，纯本地计算，无需连接控制器。与 `rpy2r` 互逆。

**参数**：

-   r_matrix：输入旋转矩阵，9 元素，行主序。

**返回值**：

-   直接返回欧拉角，3 元素 [rx, ry, rz]（弧度）；入参元素个数在编译期确定，无需运行时校验。

> **@note** 万向节锁（|ry| = π/2）处约定 rx/rz 的分解，仍保持旋转等价。

**使用示例**：
```cpp
    // 绕 Z 轴旋转 90° 的旋转矩阵（行主序）
    std::array<double, 9> rot_mat = {0.0, -1.0, 0.0,
                                     1.0, 0.0, 0.0,
                                     0.0, 0.0, 1.0};
    std::array<double, 3> rpy_out = tl::r2rpy(rot_mat);   // 与 rpy2r 互逆
    std::cout << "[信息] 欧拉角 [rad]: Rx=" << std::fixed << std::setprecision(6) << rpy_out[0]
              << " Ry=" << rpy_out[1] << " Rz=" << rpy_out[2] << std::endl;
```

### 4.16.15 r2tr - 旋转矩阵转位姿矩阵（本地实现）

**方法**：std::array< double, 16 > r2tr(const std::array< double, 9 >& r_matrix) noexcept;

**功能描述**：将旋转矩阵补成 4×4 位姿矩阵（平移分量置 0），纯本地计算，无需连接控制器。

**参数**：

-   r_matrix：输入旋转矩阵，9 元素，行主序。

**返回值**：

-   直接返回位姿矩阵，16 元素，行主序 [R|0; 0 0 0 1]（平移分量置 0）；入参元素个数在编译期确定，无需运行时校验。

**使用示例**：
```cpp
    // 绕 Z 轴旋转 90° 的旋转矩阵（行主序）
    std::array<double, 9> rot_mat = {0.0, -1.0, 0.0,
                                     1.0, 0.0, 0.0,
                                     0.0, 0.0, 1.0};
    std::array<double, 16> tr = tl::r2tr(rot_mat);
    std::cout << "[信息] 位姿矩阵（行主序）:" << std::endl;
    for (int r = 0; r < 4; ++r) {
        std::cout << "  ";
        for (int c = 0; c < 4; ++c) {
            std::cout << std::fixed << std::setprecision(6) << std::setw(12) << tr[r * 4 + c];
        }
        std::cout << std::endl;
    }
```

### 4.16.16 tr2r - 位姿矩阵转旋转矩阵（本地实现）

**方法**：std::array< double, 9 > tr2r(const std::array< double, 16 >& tr_matrix) noexcept;

**功能描述**：取位姿矩阵左上 3×3 得到旋转矩阵，纯本地计算，无需连接控制器。

**参数**：

-   tr_matrix：输入位姿矩阵，16 元素，行主序 [R|t; 0 0 0 1]。

**返回值**：

-   直接返回旋转矩阵，9 元素，行主序；入参元素个数在编译期确定，无需运行时校验。

**使用示例**：
```cpp
    std::array<double, 6> pose = {430.7, -41.4, 415.3, -3.13, -0.08, 0.46};  // [mm, rad]
    std::array<double, 16> tr_mat = tl::pose2tr(pose);
    std::array<double, 9> rot = tl::tr2r(tr_mat);
    std::cout << "[信息] 旋转矩阵（行主序）:" << std::endl;
    for (int r = 0; r < 3; ++r) {
        std::cout << "  ";
        for (int c = 0; c < 3; ++c) {
            std::cout << std::fixed << std::setprecision(6) << std::setw(12) << rot[r * 3 + c];
        }
        std::cout << std::endl;
    }
```

### 4.16.17 pose2tr - 位姿转齐次变换矩阵（本地实现）

**方法**：std::array< double, 16 > pose2tr(const std::array< double, 6 >& pose) noexcept;

**功能描述**：将位姿（位移 + 欧拉角）转换为齐次变换矩阵，纯本地计算，无需连接控制器。与 `tr2pose` 互逆。

**参数**：

-   pose：输入位姿，6 元素 [x, y, z, rx, ry, rz]（位移 mm + 欧拉角弧度）。

**返回值**：

-   直接返回齐次变换矩阵，16 元素，行主序 [R|t; 0 0 0 1]；入参元素个数在编译期确定，无需运行时校验。

**使用示例**：
```cpp
    std::array<double, 6> pose = {430.7, -41.4, 415.3, -3.13, -0.08, 0.46};  // [mm, rad]
    std::array<double, 16> tr_mat = tl::pose2tr(pose);
    std::cout << "[信息] 齐次变换矩阵（行主序）:" << std::endl;
    for (int r = 0; r < 4; ++r) {
        std::cout << "  ";
        for (int c = 0; c < 4; ++c) {
            std::cout << std::fixed << std::setprecision(6) << std::setw(12) << tr_mat[r * 4 + c];
        }
        std::cout << std::endl;
    }
```

### 4.16.18 tr2pose - 齐次变换矩阵转位姿（本地实现）

**方法**：std::array< double, 6 > tr2pose(const std::array< double, 16 >& tr_matrix) noexcept;

**功能描述**：将齐次变换矩阵转换为位姿（平移 + 欧拉角），纯本地计算，无需连接控制器。与 `pose2tr` 互逆。

**参数**：

-   tr_matrix：输入齐次变换矩阵，16 元素，行主序 [R|t; 0 0 0 1]。

**返回值**：

-   直接返回位姿，6 元素 [x, y, z, rx, ry, rz]（平移 mm + 欧拉角弧度）；入参元素个数在编译期确定，无需运行时校验。

> **@note** 万向节锁约定同 `r2rpy`。

**使用示例**：
```cpp
    std::array<double, 6> pose = {430.7, -41.4, 415.3, -3.13, -0.08, 0.46};  // [mm, rad]
    std::array<double, 16> tr_mat = tl::pose2tr(pose);
    std::array<double, 6> pose_out = tl::tr2pose(tr_mat);   // 与 pose2tr 互逆
    std::cout << "[信息] 位姿 [mm, rad]: x=" << std::fixed << std::setprecision(6) << pose_out[0]
              << " y=" << pose_out[1] << " z=" << pose_out[2]
              << " rx=" << pose_out[3] << " ry=" << pose_out[4] << " rz=" << pose_out[5] << std::endl;
```

### 4.16.19 deg2rad - 角度转弧度

**方法**：constexpr double deg2rad(double deg) noexcept;

**定长数组版本**：template< std::size_t N > constexpr std::array< double, N > deg2rad(const std::array< double, N >& deg) noexcept;

**std::vector 版本**：inline std::vector< double > deg2rad(const std::vector< double >& deg);

**功能描述**：将角度换算为弧度。标量/数组版为纯算术实现（`inline constexpr`，不依赖数学库内建），可直接用于**常量表达式**——各编译器均可在编译期求值（与 4.16.11 ~ 4.16.18 的本地变换接口不同：后者在 GCC 下可常量求值，Clang/MSVC 退化为 inline 运行期求值；`std::vector` 版非 `constexpr`）。本接口是**标量/数组/向量单位换算工具**，不是坐标变换：只换算单位，不改变姿态表示（欧拉角进、欧拉角出），也不涉及坐标系之间的变换。

**参数**：

-   deg：输入角度，单位度。标量版为单个 double；数组版为定长 std::array< double, N >；向量版为 std::vector< double >（后两者均逐元素换算）。

**返回值**：

-   直接返回换算结果，单位弧度：标量版为 double，数组版为同长度 std::array< double, N >，向量版为同长度 std::vector< double >（新分配）；无 Result 返回值、无错误码。数组/向量版各元素为对应输入的换算结果。

> **@note** 数组/向量版**逐元素**换算，仅适用于纯角度数组或向量（如欧拉角 `[rx, ry, rz]`、关节角）。混合单位的位姿（如 `[x, y, z, rx, ry, rz]`）**不可**整体换算——位移分量不应换算，请只对角度分量调用标量版（见下方示例）。

> **@note** `std::vector` 版本不是 `constexpr`（C++17 的 `std::vector` 元素访问不是常量表达式），且返回新向量（一次堆分配）；需要常量表达式或零分配时请用标量/数组版。

**使用示例**：
```cpp
    // 标量版：常量表达式，编译期求值
    constexpr double kHalfTurn = tl::deg2rad(180.0);   // 180° -> π rad
    static_assert(kHalfTurn > 3.14159 && kHalfTurn < 3.14160, "180 度应为 π 弧度");

    // 数组版：纯角度数组（欧拉角）逐元素换算
    std::array<double, 3> rpy_deg = {0.0, 0.0, 90.0};      // 度
    std::array<double, 3> rpy_rad = tl::deg2rad(rpy_deg);  // 弧度
    std::cout << "[信息] Rz: " << rpy_deg[2] << " deg = "
              << std::fixed << std::setprecision(6) << rpy_rad[2] << " rad" << std::endl;

    // 向量版：控制器查询到的关节角（度，7 元素含外部轴）整体换算为弧度
    std::vector<double> joints_deg = {0.0, -20.0, 30.5, -0.125, 89.99, -180.0, 0.0};
    std::vector<double> joints_rad = tl::deg2rad(joints_deg);

    // 混合单位位姿 [mm, 度]：只换算角度分量，位移分量保持原值
    std::array<double, 6> pose_deg = {430.7, -41.4, 415.3, -179.4, -4.6, 26.4};
    std::array<double, 6> pose_rad = pose_deg;
    for (std::size_t i = 3; i < 6; ++i) {
        pose_rad[i] = tl::deg2rad(pose_deg[i]);
    }
```

### 4.16.20 rad2deg - 弧度转角度

**方法**：constexpr double rad2deg(double rad) noexcept;

**定长数组版本**：template< std::size_t N > constexpr std::array< double, N > rad2deg(const std::array< double, N >& rad) noexcept;

**std::vector 版本**：inline std::vector< double > rad2deg(const std::vector< double >& rad);

**功能描述**：将弧度换算为角度。标量/数组版为纯算术实现（`inline constexpr`，不依赖数学库内建），可直接用于**常量表达式**——各编译器均可在编译期求值（`std::vector` 版非 `constexpr`）。内部为**除以换算因子**（`rad / (M_PI / 180.0)`，而非先乘 180.0 再除以 π），与 SDK 既有度/弧度归一处理**逐位一致**，可安全用于控制器端角度数据的往返换算。与 `deg2rad` 一样，本接口是标量/数组/向量单位换算工具，不是坐标变换。

**参数**：

-   rad：输入弧度。标量版为单个 double；数组版为定长 std::array< double, N >；向量版为 std::vector< double >（后两者均逐元素换算）。

**返回值**：

-   直接返回换算结果，单位度：标量版为 double，数组版为同长度 std::array< double, N >，向量版为同长度 std::vector< double >（新分配）；无 Result 返回值、无错误码。数组/向量版各元素为对应输入的换算结果。

> **@note** 数组/向量版**逐元素**换算，仅适用于纯角度数组或向量（如欧拉角 `[rx, ry, rz]`、关节角）。混合单位的位姿**不可**整体换算——位移分量不应换算，请只对角度分量调用标量版。

> **@note** `std::vector` 版本不是 `constexpr`（C++17 的 `std::vector` 元素访问不是常量表达式），且返回新向量（一次堆分配）；需要常量表达式或零分配时请用标量/数组版。

**使用示例**：
```cpp
    // 标量版：常量表达式，编译期求值
    constexpr double kQuarterTurn = tl::rad2deg(1.5707963267948966);   // π/2 rad -> 90°
    constexpr double kRzDeg = tl::rad2deg(tl::deg2rad(26.4));          // 往返换算，≈ 26.4

    // 数组版：控制器返回的弧度姿态角逐元素换算为角度
    std::array<double, 3> rpy_rad = {0.0, 0.0, 1.5707963};   // rad
    std::array<double, 3> rpy_deg = tl::rad2deg(rpy_rad);

    // 向量版：弧度姿态角整体换算为角度
    std::vector<double> rpy_rad_vec = {0.0, 0.0, 1.5707963};   // rad
    std::vector<double> rpy_deg_vec = tl::rad2deg(rpy_rad_vec);

    std::cout << "[信息] 象限角 " << kQuarterTurn << " deg（往返校验 " << kRzDeg << " deg）"
              << std::endl;
    std::cout << "[信息] 欧拉角 [deg]: Rx=" << std::fixed << std::setprecision(6) << rpy_deg[0]
              << " Ry=" << rpy_deg[1] << " Rz=" << rpy_deg[2]
              << "（向量版 Rz=" << rpy_deg_vec[2] << "）" << std::endl;
```

## 4.17 modbus通信接口
**头文件：include/tl_modbus.h**
**相关示例代码：04-示例\cpp\ex_inspire_claw.cpp**

### 4.17.1 modbus_set_master_parameter - 设置 Modbus RTU 主站参数

**方法**：Result modbus_set_master_parameter(SOCKETFD socketFd, int id, const ModbusMasterParameter& param);

**功能描述**：配置 Modbus RTU 或 TCP 主站参数。

**参数**：

-   socketFd：已连接的句柄。

-   id：配方 id 参数，最多保存 9 个 id。

-   param：主站参数结构体（ModbusMasterParameter）：

    -   type：主站类型，支持 "TCP" / "RTU"

    -   startAddress：false 起始地址为 1；true 起始地址为 0

    -   TCP：Modbus TCP 参数（type="TCP" 时使用，含 IP、port、endian_type）

    -   RTU：Modbus RTU 参数（type="RTU" 时使用）：

        -   slaveId：从站号

        -   port：端口

        -   baudrate：波特率

        -   checkBit：奇偶校验位，"None" / "Even" / "Odd"

        -   dataBit：数据位，5/6/7/8

        -   stopBit：停止位，1/2

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 配置 RTU 主站（配方 id=1）
    int id = 1;
    tl::ModbusMasterParameter param;
    param.type          = "RTU";
    param.startAddress  = true;   // 起始地址 0
    param.RTU.slaveId   = 1;      // 从站号
    param.RTU.port      = 1;      // 端口
    param.RTU.baudrate  = 115200; // 波特率
    param.RTU.checkBit  = "None"; // 奇偶校验位
    param.RTU.dataBit   = 8;      // 数据位
    param.RTU.stopBit   = 1;      // 停止位

    auto ret = tl::modbus_set_master_parameter(socket_fd, id, param);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置 Modbus 主站参数失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置 Modbus 主站参数成功" << std::endl;
```

### 4.17.2 modbus_open_master - 打开 Modbus 主站

**方法**：Result modbus_open_master(SOCKETFD socketFd, int id);

**功能描述**：打开 Modbus 主站（需与 modbus_set_master_parameter 设置的 id 对应）。

**参数**：

-   socketFd：已连接的句柄。

-   id：配方 id 参数，最多保存 9 个 id，需与 modbus_set_master_parameter 设置的 id 对应。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 打开 Modbus 主站（配方 id=1）
    int id = 1;
    auto ret = tl::modbus_open_master(socket_fd, id);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 打开 Modbus 主站失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 打开 Modbus 主站成功" << std::endl;
```

### 4.17.3 modbus_write_multiple_holding_registers - 写多个保持寄存器

**方法**：Result modbus_write_multiple_holding_registers(SOCKETFD socketFd, int id, int address, const std::vector< int >& data);

**功能描述**：写多个保持寄存器（功能码 10H）。

**参数**：

-   socketFd：已连接的句柄。

-   id：配方 id 参数，最多保存 9 个 id。

-   address：起始寄存器地址。

-   data：写入的寄存器数据。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 写多个保持寄存器（从地址 0 开始写 3 个寄存器）
    int id = 1;
    std::vector<int> data = {100, 200, 300};
    auto ret = tl::modbus_write_multiple_holding_registers(socket_fd, id, 0, data);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 写多个保持寄存器失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 写多个保持寄存器成功" << std::endl;
```

### 4.17.4 modbus_read_holding_registers - Modbus RTU 读取多个保持寄存器

**方法**：Result modbus_read_holding_registers(SOCKETFD socketFd, int id, int address, int quantity, std::vector< int >& data);

**功能描述**：读取多个保持寄存器（功能码 03H）。

**参数**：

-   socketFd：已连接的句柄。

-   id：配方 id 参数，最多保存 9 个 id。

-   address：起始地址。

-   quantity：读取数量。

-   data：输出，读取数据（失败时输出向量被清空）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 读取保持寄存器（从地址 0 读 3 个）
    int id = 1;
    std::vector<int> data;
    auto ret = tl::modbus_read_holding_registers(socket_fd, id, 0, 3, data);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 读取保持寄存器失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 读取保持寄存器成功:";
    for (const auto& v : data) {
        std::cout << " " << v;
    }
    std::cout << std::endl;
```

### 4.17.5 modbus_write_signal_coil_status - Modbus RTU协议写线圈

**方法**：Result modbus_write_signal_coil_status(SOCKETFD socketFd, int id, int address, int data);

**功能描述**：写单个线圈状态（功能码 05H）。

**参数**：

-   socketFd：已连接的句柄。

-   id：配方 id 参数，最多保存 9 个 id。

-   address：线圈地址。

-   data：写入的线圈状态值。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 写单个线圈（地址 0，置 1）
    int id = 1;
    auto ret = tl::modbus_write_signal_coil_status(socket_fd, id, 0, 1);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 写线圈状态失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 写线圈状态成功" << std::endl;
```

### 4.17.6 modbus_write_signal_holding_registers - Modbus RTU协议写保持寄存器

**方法**：Result modbus_write_signal_holding_registers(SOCKETFD socketFd, int id, int address, int data);

**功能描述**：写单个保持寄存器（功能码 06H）。

**参数**：

-   socketFd：已连接的句柄。

-   id：配方 id 参数，最多保存 9 个 id。

-   address：寄存器地址。

-   data：写入的寄存器数据。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 写单个保持寄存器（地址 10，写入 1000）
    int id = 1;
    auto ret = tl::modbus_write_signal_holding_registers(socket_fd, id, 10, 1000);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 写保持寄存器失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 写保持寄存器成功" << std::endl;
```

### 4.17.7 modbus_read_coil_status - Modbus读线圈状态

**方法**：Result modbus_read_coil_status(SOCKETFD socketFd, int id, int address, int quantity, std::vector< int >& data);

**功能描述**：读取线圈状态（功能码 01H）。

**参数**：

-   socketFd：已连接的句柄。

-   id：配方 id 参数，最多保存 9 个 id。

-   address：起始地址。

-   quantity：读取数量。

-   data：输出，读取数据（失败时输出向量被清空）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 读取线圈状态（从地址 0 读 8 个）
    int id = 1;
    std::vector<int> data;
    auto ret = tl::modbus_read_coil_status(socket_fd, id, 0, 8, data);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 读取线圈状态失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 读取线圈状态成功:";
    for (const auto& v : data) {
        std::cout << " " << v;
    }
    std::cout << std::endl;
```

### 4.17.8 modbus_read_input_status - Modbus读取输入状态

**方法**：Result modbus_read_input_status(SOCKETFD socketFd, int id, int address, int quantity, std::vector< int >& data);

**功能描述**：读取输入状态（功能码 02H）。

**参数**：

-   socketFd：已连接的句柄。

-   id：配方 id 参数，最多保存 9 个 id。

-   address：起始地址。

-   quantity：读取数量。

-   data：输出，读取数据（失败时输出向量被清空）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 读取输入状态（从地址 0 读 8 个）
    int id = 1;
    std::vector<int> data;
    auto ret = tl::modbus_read_input_status(socket_fd, id, 0, 8, data);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 读取输入状态失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 读取输入状态成功:";
    for (const auto& v : data) {
        std::cout << " " << v;
    }
    std::cout << std::endl;
```

### 4.17.9 modbus_read_input_registers - Modbus 读输入寄存器

**方法**：Result modbus_read_input_registers(SOCKETFD socketFd, int id, int address, int quantity, std::vector< int >& data);

**功能描述**：读取输入寄存器（功能码 04H）。

**参数**：

-   socketFd：已连接的句柄。

-   id：配方 id 参数，最多保存 9 个 id。

-   address：起始地址。

-   quantity：读取数量。

-   data：输出，读取数据（失败时输出向量被清空）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 读取输入寄存器（从地址 0 读 3 个）
    int id = 1;
    std::vector<int> data;
    auto ret = tl::modbus_read_input_registers(socket_fd, id, 0, 3, data);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 读取输入寄存器失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 读取输入寄存器成功:";
    for (const auto& v : data) {
        std::cout << " " << v;
    }
    std::cout << std::endl;
```

## 4.18 队列运动接口
**头文件：include/tl_queue_operate.h**
**相关示例代码：04-示例\cpp\ex_queue_motion.cpp**

### 4.18.1 queue_motion_set_status - 打开、关闭队列运动模式

**方法**：Result queue_motion_set_status(SOCKETFD socketFd, bool status);

**功能描述**：打开或关闭控制器的队列运动模式。无论打开还是关闭，都会清空远端控制器已存储的队列。打开队列模式（status=true）时控制器会先执行伺服下电再上电；关闭队列模式（status=false）退出后控制器会执行伺服下电，后续如需继续运动需重新执行上电流程。

**参数**：

-   socketFd：已连接的句柄。

-   status：true 打开 / false 关闭。

**注意**：打开队列会执行上电操作，打开队列成功后需延时 2s 等待相关状态就绪，否则有可能会导致运动时猛冲。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 打开队列运动模式
    auto ret = tl::queue_motion_set_status(socket_fd, true);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 打开队列运动模式失败，错误码: " << ret << std::endl;
        return -1;
    }
    // 打开队列会执行上电，需延时 2s 等待相关状态就绪，否则有可能会导致运动时猛冲
    std::this_thread::sleep_for(std::chrono::milliseconds(2000));
    std::cout << "[信息] 队列运动模式已打开" << std::endl;
```

### 4.18.2 queue_motion_push_back_moveJ - 队列运动模式的本地队列最后插入一条move J运动

**方法**：Result queue_motion_push_back_moveJ(SOCKETFD socketFd, MoveCmd moveCmd);

**功能描述**：在队列运动模式的本地队列末尾插入一条 MoveJ（关节空间运动）指令。

**参数**：

-   socketFd：已连接的句柄。

-   moveCmd：运动命令结构体，需设置以下成员：

    -   coord：坐标系，Coord 枚举（JOINT / BASE / TOOL / USER）

    -   targetPosValue：目标点坐标，长度 14（前 7 位本体，后 7 位外部轴）

    -   velocity：速度百分比，范围 (1, 100]，单位 %（MoveJ；MoveL / MoveC / MoveS 为末端线速度，范围 (1,1000]，单位 mm/s）

    -   acc：加速度，范围 (1, 100]，单位 %

    -   dec：减速度，范围 (1, 100]，单位 %

    -   pl：多条轨迹之间平滑参数，范围 [0, 5]

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 插入一条 MoveJ 指令
    tl::MoveCmd cmd;
    cmd.coord        = tl::Coord::JOINT;   // 关节坐标系
    cmd.velocity     = 30;                 // 速度百分比 %（MoveJ）
    cmd.acc          = 50;
    cmd.dec          = 50;
    cmd.pl           = 0;                  // 平滑参数
    cmd.targetPosValue.resize(14, 0.0);
    cmd.targetPosValue[0] = 30;            // J1 = 30°
    cmd.targetPosValue[1] = 20;            // J2 = 20°

    auto ret = tl::queue_motion_push_back_moveJ(socket_fd, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 插入 MoveJ 指令失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 插入 MoveJ 指令成功" << std::endl;
```

### 4.18.3 queue_motion_push_back_moveL - 队列运动模式的本地队列最后插入一条move L运动

**方法**：Result queue_motion_push_back_moveL(SOCKETFD socketFd, MoveCmd moveCmd);

**功能描述**：在队列运动模式的本地队列末尾插入一条 MoveL（笛卡尔直线运动）指令。

**参数**：

-   socketFd：已连接的句柄。

-   moveCmd：运动命令结构体，成员同 4.18.2，velocity 范围 (1, 1000]，单位 mm/s。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 插入一条 MoveL 指令
    tl::MoveCmd cmd;
    cmd.coord        = tl::Coord::BASE;    // 基坐标系
    cmd.velocity     = 100;                // mm/s
    cmd.acc          = 50;
    cmd.dec          = 50;
    cmd.pl           = 0;
    cmd.targetPosValue.resize(14, 0.0);
    cmd.targetPosValue[0] = 300;           // X (mm)
    cmd.targetPosValue[1] = 0;             // Y (mm)
    cmd.targetPosValue[2] = 300;           // Z (mm)
    cmd.targetPosValue[3] = 3.141;         // Rx (rad)
    cmd.targetPosValue[4] = 0;             // Ry (rad)
    cmd.targetPosValue[5] = 0;             // Rz (rad)

    auto ret = tl::queue_motion_push_back_moveL(socket_fd, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 插入 MoveL 指令失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 插入 MoveL 指令成功" << std::endl;
```

### 4.18.4 queue_motion_push_back_moveC - 队列运动本地队列末尾插入一条 MoveC 运动

**方法**：Result queue_motion_push_back_moveC(SOCKETFD socketFd, MoveCmd moveCmd);

**功能描述**：在队列运动模式的本地队列末尾插入一条 MoveC（圆弧运动）指令。

**参数**：

-   socketFd：已连接的句柄。

-   moveCmd：运动命令结构体，成员同 4.18.2，velocity 范围 (1, 1000]，单位 mm/s。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 插入一条 MoveC 指令
    tl::MoveCmd cmd;
    cmd.coord        = tl::Coord::BASE;    // 基坐标系
    cmd.velocity     = 100;                // mm/s
    cmd.acc          = 50;
    cmd.dec          = 50;
    cmd.pl           = 0;
    cmd.targetPosValue.resize(14, 0.0);
    cmd.targetPosValue[0] = 280;           // X (mm)
    cmd.targetPosValue[1] = 0;             // Y (mm)
    cmd.targetPosValue[2] = 380;           // Z (mm)
    cmd.targetPosValue[3] = 3.141;         // Rx (rad)
    cmd.targetPosValue[4] = 0;
    cmd.targetPosValue[5] = 0;

    auto ret = tl::queue_motion_push_back_moveC(socket_fd, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 插入 MoveC 指令失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 插入 MoveC 指令成功" << std::endl;
```

### 4.18.5 queue_motion_push_back_moveS - 队列运动本地队列末尾插入一条 MoveS 运动

**方法**：Result queue_motion_push_back_moveS(SOCKETFD socketFd, MoveCmd moveCmd);

**功能描述**：在队列运动模式的本地队列末尾插入一条 MoveS（样条运动）指令。

**参数**：

-   socketFd：已连接的句柄。

-   moveCmd：运动命令结构体，成员同 4.18.2，velocity 范围 (1, 1000]，单位 mm/s。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 插入一条 MoveS 指令
    tl::MoveCmd cmd;
    cmd.coord        = tl::Coord::BASE;    // 基坐标系
    cmd.velocity     = 100;                // mm/s
    cmd.acc          = 50;
    cmd.dec          = 50;
    cmd.pl           = 0;
    cmd.targetPosValue.resize(14, 0.0);
    cmd.targetPosValue[0] = 300;           // X (mm)
    cmd.targetPosValue[1] = 100;           // Y (mm)
    cmd.targetPosValue[2] = 300;           // Z (mm)
    cmd.targetPosValue[3] = 3.141;         // Rx (rad)

    auto ret = tl::queue_motion_push_back_moveS(socket_fd, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 插入 MoveS 指令失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 插入 MoveS 指令成功" << std::endl;
```

### 4.18.6 queue_motion_send_to_controller - 将本地队列的前size个数据发送到控制器

**方法**：Result queue_motion_send_to_controller(SOCKETFD socketFd, int size, bool isContinue = false);

**功能描述**：将本地队列的前 size 个数据发送到控制器。控制器接收到队列后会立即开始运动，调用前请先调用 queue_motion_set_status(true)。

**参数**：

-   socketFd：已连接的句柄。

-   size：要发送的队列大小，范围 [0, 31]；size = 0 时将当前运动队列全部指令发送。

-   isContinue：是否继续发送，true 继续发送（可继续发送点位，机器人不运动）；false 不继续（机器人接收点位后立刻运动），默认 false。

**返回值**：

-   0：成功。

-   非0：失败（如传入的 size 超过队列长度）。

**使用示例**：
```cpp
    // 将本地队列全部指令发送到控制器
    auto ret = tl::queue_motion_send_to_controller(socket_fd, 0, false);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 发送队列到控制器失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 发送队列到控制器成功" << std::endl;
```

### 4.18.7 queue_motion_get_status - 查询队列模式状态

**方法**：Result queue_motion_get_status(SOCKETFD socketFd, bool& status);

**功能描述**：查询控制器当前是否已打开队列运动模式。

**参数**：

-   socketFd：已连接的句柄。

-   status：输出，true 已打开 / false 关闭。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询队列模式状态
    bool status = false;
    auto ret = tl::queue_motion_get_status(socket_fd, status);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询队列模式状态失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 队列模式状态: " << (status ? "已打开" : "已关闭") << std::endl;
```

### 4.18.8 queue_motion_size - 查询当前运动队列的长度

**方法**：Result queue_motion_size(SOCKETFD socketFd, int& size);

**功能描述**：查询当前本地运动队列的长度。

**参数**：

-   socketFd：已连接的句柄。

-   size：输出，当前运动队列长度。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询本地队列长度
    int size = 0;
    auto ret = tl::queue_motion_size(socket_fd, size);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询队列长度失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 本地队列长度: " << size << " 条指令" << std::endl;
```

### 4.18.9 queue_motion_get_queuelen - 查询当前运动队列剩余的指令数量

**方法**：Result queue_motion_get_queuelen(SOCKETFD socketFd, int& len);

**功能描述**：查询控制器当前运动队列剩余的指令数量。

**参数**：

-   socketFd：已连接的句柄。

-   len：输出，当前运动队列剩余的指令数量。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询剩余队列指令数
    int len = 0;
    auto ret = tl::queue_motion_get_queuelen(socket_fd, len);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询剩余队列指令数失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 剩余队列指令数: " << len << std::endl;
```

### 4.18.10 queue_motion_suspend - 暂停连续运动（轨迹暂停）

**方法**：Result queue_motion_suspend(SOCKETFD socketFd);

**功能描述**：暂停连续运动（轨迹暂停）。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 暂停连续运动
    auto ret = tl::queue_motion_suspend(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 暂停连续运动失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 已暂停连续运动" << std::endl;
```

### 4.18.11 queue_motion_restart - 暂停后再次运行运动队列（继续当前轨迹运动）

**方法**：Result queue_motion_restart(SOCKETFD socketFd);

**功能描述**：暂停后再次运行运动队列（继续当前轨迹运动）。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 恢复连续运动
    auto ret = tl::queue_motion_restart(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 恢复连续运动失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 已恢复连续运动" << std::endl;
```

### 4.18.12 queue_motion_stop - 停止队列运动

**方法**：Result queue_motion_stop(SOCKETFD socketFd);

**功能描述**：停止连续运动。**该接口已废弃**，建议使用 queue_motion_stop_not_power_off 替代。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 停止队列运动（已废弃，推荐使用 queue_motion_stop_not_power_off）
    auto ret = tl::queue_motion_stop(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 停止队列运动失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 已停止队列运动" << std::endl;
```

### 4.18.13 queue_motion_stop_not_power_off - 停止连续运动保持上电状态（轨迹缓停）

**方法**：Result queue_motion_stop_not_power_off(SOCKETFD socketFd);

**功能描述**：停止连续运动并保持上电状态（轨迹缓停）。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 停止连续运动（保持上电）
    auto ret = tl::queue_motion_stop_not_power_off(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 停止连续运动失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 已停止连续运动（保持上电）" << std::endl;
```

### 4.18.14 queue_motion_clear_Data - 清空本地队列数据

**方法**：Result queue_motion_clear_Data(SOCKETFD socketFd);

**功能描述**：清空缓存的运动队列数据。仅清除上位机侧缓存的队列数据，不清除已经下发给控制器的队列；控制器已接收的队列会继续执行，如需停止需调用 queue_motion_stop。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 清空本地队列数据
    auto ret = tl::queue_motion_clear_Data(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 清空本地队列数据失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 已清空本地队列数据" << std::endl;
```

## 4.19 拖拽示教与轨迹记录回放
**头文件：include/tl_interface.h、include/tl_track.h**
**相关示例代码：04-示例\cpp\ex_track_queue_drag.cpp、04-示例\cpp\ex_six_axis_force_drag.cpp、04-示例\cpp\ex_teach_control.cpp**

### 4.19.1 set_darg_mode - 设置拖拽示教的拖拽方式

**方法**：Result set_darg_mode(SOCKETFD socketFd, DragMode mode);

**功能描述**：配置机械臂拖拽示教执行模式，可选择力矩柔顺拖拽、位置锁定拖拽等不同拖动方式，适配现场不同示教操作需求。推荐使用 DragMode 枚举重载版本，int 旧版已废弃。需在切换拖拽类型（set_teach_type）之前设置。

**参数**：

-   socketFd：已连接的句柄。

-   mode：拖拽方式，DragMode 枚举：

    -   DragMode::NONE：无（关闭拖拽）

    -   DragMode::TORQUE：力矩模式

    -   DragMode::POSITION：位置模式（22.07 版本无位置模式）

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置拖拽方式为力矩模式
    auto ret = tl::set_darg_mode(socket_fd, tl::DragMode::TORQUE);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置拖拽模式失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置拖拽模式成功（TORQUE）" << std::endl;
```

### 4.19.2 set_teach_type - 设置示教模式类型

**方法**：Result set_teach_type(SOCKETFD socketFd, TeachType type);

**功能描述**：设置示教模式类型。推荐使用 TeachType 枚举重载版本，int 旧版已废弃。

**参数**：

-   socketFd：已连接的句柄。

-   type：示教模式类型，TeachType 枚举：

    -   TeachType::JOG：点动

    -   TeachType::DRAG：拖拽

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 切换为拖拽示教类型
    auto ret = tl::set_teach_type(socket_fd, tl::TeachType::DRAG);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置示教类型失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 已切换为拖拽示教类型" << std::endl;
```

### 4.19.3 get_teach_type - 查询示教模式类型

**方法**：Result get_teach_type(SOCKETFD socketFd, TeachType& type);

**功能描述**：查询当前的示教模式类型。推荐使用 TeachType 枚举重载版本，int 旧版已废弃。

**参数**：

-   socketFd：已连接的句柄。

-   type：输出，示教模式类型，TeachType 枚举（JOG / DRAG）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询示教模式类型
    tl::TeachType type;
    auto ret = tl::get_teach_type(socket_fd, type);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询示教模式类型失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 当前示教模式类型: " << static_cast<int>(type)
              << " (0=点动 1=拖拽)" << std::endl;
```

### 4.19.4 set_current_teach_sensitivity - 设置电流环拖动示教灵敏度

**方法**：Result set_current_teach_sensitivity(SOCKETFD socketFd, const std::vector< double >& sensitivity);

**功能描述**：设置电流环拖动示教灵敏度。

**参数**：

-   socketFd：已连接的句柄。

-   sensitivity：各关节电流环拖动示教灵敏度参数向量，按实际轴数排列（6 轴为 J1-J6，7 轴为 J1-J7），范围 [0, 3]，数值越小灵敏度越低。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 设置电流环拖动示教灵敏度（J1-J6 均为 1.5）
    std::vector<double> sensitivity = {1.5, 1.5, 1.5, 1.5, 1.5, 1.5};
    auto ret = tl::set_current_teach_sensitivity(socket_fd, sensitivity);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置电流环拖动示教灵敏度失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 设置电流环拖动示教灵敏度成功" << std::endl;
```

### 4.19.5 get_current_teach_sensitivity - 获取电流环拖动示教灵敏度

**方法**：Result get_current_teach_sensitivity(SOCKETFD socketFd, std::vector< double >& sensitivity);

**功能描述**：获取各关节电流环拖动示教灵敏度参数。

**参数**：

-   socketFd：已连接的句柄。

-   sensitivity：输出，各关节电流环拖动示教灵敏度参数向量，按实际轴数排列。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取电流环拖动示教灵敏度
    std::vector<double> sensitivity;
    auto ret = tl::get_current_teach_sensitivity(socket_fd, sensitivity);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取电流环拖动示教灵敏度失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 各关节灵敏度:";
    for (const auto& s : sensitivity) {
        std::cout << " " << s;
    }
    std::cout << std::endl;
```

### 4.19.6 get_drag_info_robot - 获取拖拽信息

**方法**：Result get_drag_info_robot(SOCKETFD socketFd, int& mode, int& port, int& value);

**功能描述**：获取当前拖拽模式信息（拖拽模式值、拖拽 IO 端口号和 IO 值）。

**参数**：

-   socketFd：已连接的句柄。

-   mode：输出，拖拽模式值。

-   port：输出，拖拽 IO 端口号。

-   value：输出，拖拽 IO 值。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 获取拖拽信息
    int mode = 0, port = 0, value = 0;
    auto ret = tl::get_drag_info_robot(socket_fd, mode, port, value);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取拖拽信息失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 拖拽模式: " << mode
              << ", IO 端口: " << port << ", IO 值: " << value << std::endl;
```

### 4.19.7 get_drag_thread_is_end - 查询拖拽是否结束

**方法**：Result get_drag_thread_is_end(SOCKETFD socketFd, bool& endFlag);

**功能描述**：查询拖拽是否已结束。

**参数**：

-   socketFd：已连接的句柄。

-   endFlag：输出，true 拖拽结束 / false 拖拽中。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询拖拽是否结束
    bool drag_finished = false;
    auto ret = tl::get_drag_thread_is_end(socket_fd, drag_finished);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询拖拽结束标志失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 拖拽是否结束: " << (drag_finished ? "是" : "否") << std::endl;
```

### 4.19.8 drag_trajectory_get_list - 查询拖动轨迹列表

**方法**：Result drag_trajectory_get_list(SOCKETFD socketFd, std::vector< std::string >& trajectoryFiles);

**功能描述**：查询控制器中保存的全部拖动轨迹文件名（.json 与 .txt 两种格式，含后缀、不含目录），用于回放或导出前确认现有轨迹。

**参数**：

-   socketFd：已连接的句柄。

-   trajectoryFiles：输出参数，轨迹文件名列表；查询成功时覆盖原内容，无轨迹时为空列表。

**返回值**：

-   0：成功。

-   非0：失败。

**注意**：需控制器固件 24.03 及以上版本支持；失败时不修改 trajectoryFiles。

**使用示例**：
```cpp
    // 查询控制器中保存的拖动轨迹文件名
    std::vector<std::string> trajectory_files;
    auto ret = tl::drag_trajectory_get_list(socket_fd, trajectory_files);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询拖动轨迹列表失败，错误码: " << ret << std::endl;
    } else if (trajectory_files.empty()) {
        std::cout << "[INFO] 控制器中暂无拖动轨迹" << std::endl;
    } else {
        std::cout << "[INFO] 控制器中共有 " << trajectory_files.size()
                  << " 个拖动轨迹:" << std::endl;
        for (const auto& name : trajectory_files) {
            std::cout << "  - " << name << std::endl;
        }
    }
```

### 4.19.9 drag_trajectory_export - 导出拖动轨迹

**方法**：Result drag_trajectory_export(SOCKETFD socketFd, const std::string& directoryPath);

**功能描述**：把控制器中保存的全部拖动轨迹（.json 与 .txt 两种格式）导出到本地目录并保持原文件格式，用于备份或迁移到其他控制器。

**参数**：

-   socketFd：已连接的句柄。

-   directoryPath：本地保存目录，末级目录不存在时自动创建，父目录须存在。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 导出控制器中的全部拖动轨迹到本地目录
    std::string directory_path = "./drag_trajectory";
    auto ret = tl::drag_trajectory_export(socket_fd, directory_path);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 导出拖动轨迹失败，错误码: " << ret << std::endl;
    } else {
        std::cout << "[INFO] 拖动轨迹已导出到 " << directory_path << std::endl;
    }
```

### 4.19.10 drag_trajectory_import - 导入拖动轨迹

**方法**：Result drag_trajectory_import(SOCKETFD socketFd, const std::string& directoryPath);

**功能描述**：把本地目录中的全部拖动轨迹文件导入控制器（导出文件的回灌）。

**参数**：

-   socketFd：已连接的句柄。

-   directoryPath：包含 .json 或 .txt 轨迹文件的本地目录。

**注意**：控制器中存在同名轨迹时将被覆盖。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 把本地目录中的轨迹导入控制器（同名轨迹将被覆盖）
    std::string directory_path = "./drag_trajectory";
    auto ret = tl::drag_trajectory_import(socket_fd, directory_path);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 导入拖动轨迹失败，错误码: " << ret << std::endl;
    } else {
        std::cout << "[INFO] 已从 " << directory_path << " 导入拖动轨迹（同名覆盖）" << std::endl;
    }
```

### 4.19.11 drag_trajectory_playback - 回放拖动轨迹

**方法**：Result drag_trajectory_playback(SOCKETFD socketFd, const std::string& trajectoryName, int velocity);

**功能描述**：回放控制器中指定的拖动轨迹，机械臂按轨迹自动运动。

**参数**：

-   socketFd：已连接的句柄。

-   trajectoryName：控制器中的轨迹文件名，含 .json 或 .txt 后缀。

-   velocity：回放速度，范围 [1,100]。

**注意**：回放会使机械臂自动运动，请确认工作区域安全；回放需机械臂处于使能状态。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 回放指定轨迹并等待执行完成
    std::string trajectory_name = "轨迹名.json";
    int velocity = 50;   // 回放速度 [1,100]
    auto ret = tl::drag_trajectory_playback(socket_fd, trajectory_name, velocity);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 回放拖动轨迹失败，错误码: " << ret << std::endl;
    } else {
        // 先等待进入运行态（命令下发到实际起跑存在延迟），再等待回到停止；
        // 每 0.5s 轮询一次、最多 120s，避免回放异常或断连时死等
        tl::RunState run_state = tl::RunState::STOP;
        bool started = false;
        for (int tick = 0; tick < 240; ++tick) {
            std::this_thread::sleep_for(std::chrono::milliseconds(500));
            if (tl::get_robot_running_state(socket_fd, run_state) != tl::Result::SUCCESS) {
                continue;
            }
            if (!started) {
                started = (run_state != tl::RunState::STOP);
            } else if (run_state == tl::RunState::STOP) {
                std::cout << "[INFO] 轨迹回放完成" << std::endl;
                break;
            }
        }
    }
```

### 4.19.12 drag_trajectory_delete - 删除拖动轨迹

**方法**：Result drag_trajectory_delete(SOCKETFD socketFd, const std::string& trajectoryName);

**功能描述**：删除控制器中指定的拖动轨迹。

**参数**：

-   socketFd：已连接的句柄。

-   trajectoryName：控制器中的轨迹文件名，含 .json 或 .txt 后缀。

**注意**：删除后不可恢复，删除前请先确认已导出备份。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 删除指定轨迹
    std::string trajectory_name = "轨迹名.json";
    auto ret = tl::drag_trajectory_delete(socket_fd, trajectory_name);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 删除拖动轨迹失败，错误码: " << ret << std::endl;
    } else {
        std::cout << "[INFO] 已删除 " << trajectory_name << std::endl;
    }
```

### 4.19.13 track_record_start - 轨迹记录开始

**方法**：Result track_record_start(SOCKETFD socketFd, double maxSamplingNum, double samplingInterval);

**功能描述**：开始记录拖动示教轨迹（需先进入拖拽示教模式）。

**参数**：

-   socketFd：已连接的句柄。

-   maxSamplingNum：最大采样点数，范围 [200, 12000]。

-   samplingInterval：采样间隔，范围 [0.03, 1]。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 开始轨迹记录
    double max_sampling_num = 10000;   // 最大采样点数
    double sampling_interval = 1;      // 采样间隔 (s)
    auto ret = tl::track_record_start(socket_fd, max_sampling_num, sampling_interval);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 轨迹记录开始失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 轨迹记录已开始" << std::endl;
```

### 4.19.14 get_track_record_status - 轨迹记录开启状态查询

**方法**：Result get_track_record_status(SOCKETFD socketFd, bool& recordStart);

**功能描述**：查询轨迹记录是否处于开启状态。

**参数**：

-   socketFd：已连接的句柄。

-   recordStart：输出，true 开启 / false 关闭。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 查询轨迹记录状态
    bool record_status = false;
    auto ret = tl::get_track_record_status(socket_fd, record_status);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 查询轨迹记录状态失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 轨迹记录状态: " << (record_status ? "开启" : "关闭") << std::endl;
```

### 4.19.15 track_record_stop - 轨迹记录关闭

**方法**：Result track_record_stop(SOCKETFD socketFd);

**功能描述**：关闭轨迹记录。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 关闭轨迹记录
    auto ret = tl::track_record_stop(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 轨迹记录关闭失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 轨迹记录已关闭" << std::endl;
```

### 4.19.16 track_record_save - 保存拖动示教轨迹

**方法**：Result track_record_save(SOCKETFD socketFd, std::string trajName);

**功能描述**：将当前录制的轨迹保存到控制器。

**参数**：

-   socketFd：已连接的句柄。

-   trajName：保存的轨迹名称。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 保存轨迹
    std::string traj_name = "traj_01";
    auto ret = tl::track_record_save(socket_fd, traj_name);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 轨迹记录保存失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 轨迹记录已保存（trajName = " << traj_name << "）" << std::endl;
```

### 4.19.17 track_record_playback - 轨迹回放

**方法**：Result track_record_playback(SOCKETFD socketFd, int vel);

**功能描述**：回放已保存的拖动示教轨迹（回放前建议先退出拖拽模式、切回点动）。

**参数**：

-   socketFd：已连接的句柄。

-   vel：回放速度。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 轨迹回放
    int vel = 100;  // 回放速度
    auto ret = tl::track_record_playback(socket_fd, vel);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 轨迹回放失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 轨迹回放开始（vel = " << vel << "）" << std::endl;
```

### 4.19.18 track_record_delete - 轨迹清除

**方法**：Result track_record_delete(SOCKETFD socketFd);

**功能描述**：清除控制器内缓存的当前录制轨迹数据，释放轨迹占用存储空间。

**参数**：

-   socketFd：已连接的句柄。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 轨迹清除
    auto ret = tl::track_record_delete(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 轨迹清除失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 轨迹清除成功" << std::endl;
```

## 4.20 本地运动学接口（无需连接控制器）

**头文件：include/tl_robot_model.h**
**相关示例代码：04-示例\cpp\ex_local_kinematics.cpp**

本地运动学在 SDK 内完成正逆解算，不经控制器往返（省去一次网络往返），适合逐点逆解密集的场合（如自行插值下发伺服）。除 `make_model` 需要已连接的控制器（仅读取参数、不下发指令）外，其余接口均为**纯本地计算**：不连接控制器、不发送报文，可在任意时刻调用。**只处理机器人基坐标系（BASE）位姿**；工具手（TCP）变换由求解器内部承担（`set_tool`），工具系 / 用户系换算仍用 `convert_cartesian_coord` / `get_origin_coord_to_target_coord`。

```text
关节角 (deg)  --RobotModel<N>::fk -->  位姿 [X,Y,Z(mm), A,B,C(rad)]
      ^                                             |   未设置工具手：法兰位姿
      └---------  RobotModel<N>::ik  <---------┘   设置工具手后：工具末端位姿
```

| 接口 | 说明 | 轴数 |
|---|---|---|
| `RobotModel<DOF>` | 求解器：构造、模型合法性、工具手、正逆解 | 6 / 7 |
| `fk` | 正解：关节角 → 基坐标系位姿 | 6 / 7 |
| `ik` | 逆解：位姿 → 关节角（可指定 `form` 分支或臂角 ψ） | 6 / 7 |
| `ik_all` | 全解枚举：一次给出全部候选分支（≤ 8 支） | 6 / 7 |
| `arm_angle_of` | 关节角 → 臂角 ψ | 7 |
| `arm_angle_ranges` | 限位约束下的 ψ 可行区间（避障 / 规划入口） | 7 |
| `ik_arm_angle_samples` | 给定 ψ 区间采样逐点求解 | 7 |
| `make_model` | 由控制器参数构造求解器（需已连接控制器，实验性） | 6 / 7 |

### 4.20.1 单位与约定

-   关节角与关节限位一律为**度**（deg），与 `MoveCmd` 关节坐标、servoJ 向量、`get_forward_kinematics` / `get_inverse_kinematics` 保持一致。

-   位姿为 6 元素 `[X, Y, Z, A, B, C]`：位移 mm、姿态角 rad，旋转序 `R = Rx(A) · Ry(B) · Rz(C)`（与 `tl_utility.h` 的本地坐标变换一致）。

-   DH 参数 `alpha` / `theta` 为度、`a` / `d` 为 mm（与 `get_robot_dh_param` 的 `RobotDHParam` 一致）。

-   轴数在编译期固定：只提供 `tl::RobotModel<6>` / `tl::RobotModel<7>` 两套实例（Python 侧 `RobotModel6` / `RobotModel7`），其他轴数编译期报错。

-   外部轴（协议点位第 7 位）不参与本地解算。

-   C++ 侧入参 / 出参为定长 `std::array`（长度 = 轴数，编译期确定、无堆分配）；Python 侧传同长度 list / tuple（长度不符抛 `TypeError`）。

### 4.20.2 类型与常量

**JointLimit（关节限位，度）**：

-   min：下限 (deg)。

-   max：上限 (deg)，须大于 min。

**DHLink（标准 DH 连杆参数，非改进型）**：

-   a：连杆长度 a (mm)。

-   alpha：关节扭转角 alpha (deg)。

-   d：关节偏距 d (mm)。

-   theta：关节零位偏置 theta (deg)。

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

> **⚠ 注意**：运动学的成败判断一律按 `KinematicsStatus` 比较。它与连接类接口的 `Result` 是**两套枚举**——`KinematicsStatus::PARAM_ERR`（-1）与 `Result::PARAM_ERR`（-3）不是同一个值，两者混用不会报错但比较恒为假。仅 `OK`、`SINGULAR_*`、`BRANCH_SWITCHED` 表示成功并写出有效解；`UNREACHABLE` / `NO_SOLUTION` / `LIMIT_EXCEEDED` / `NOT_CONVERGED` / `PARAM_ERR` 为失败，出参不可用。`BRANCH_SWITCHED` 在默认路径也可能返回，其余细化状态仅在显式传入 opts（`form != 0`、指定有限臂角或非默认 `psi_samples`）时参与判定（仅改 `branch_policy` 不启用）。

**BranchPolicy（分支策略）**：

-   NEAREST (0)：候选集内按参考点距离选最近；7 轴相位 2 全周网格（`psi_samples`）仅在该策略下启用。

-   PREFER_FORM (1)：优先沿用参考关节角所属 form；无同支解时换支并返回 `BRANCH_SWITCHED`；同支解与参考点距离超过 0.25 rad 时改取更近候选（可能同支），换支时返回 `BRANCH_SWITCHED`；不做全周网格（默认）。

-   LOCK_FORM (2)：只接受参考关节角的 form；同支无解时返回该次求解的失败状态（`NO_SOLUTION` / `LIMIT_EXCEEDED` / `UNREACHABLE` / `NOT_CONVERGED`），不写出、不换支。

**IKOptions（per-call 求解参数）**：

```cpp
struct IKOptions
{
  int form{0};                                      // 0 = 自动；1..8 = 指定分支
  double arm_angle_rad{kArmAngleNone};              // 臂角 ψ (rad)，仅 7 轴有限值生效
  BranchPolicy branch_policy{BranchPolicy::PREFER_FORM};// 分支策略
  int psi_samples{kDefaultPsiSamples};              // 7 轴全周兜底网格点数（仅 NEAREST 生效；0 = 不做）
};
```

> **⚠ 注意**：`BRANCH_SWITCHED` 在默认路径也可能返回；`SINGULAR_ELBOW` / `SINGULAR_SHOULDER` / `SINGULAR_ARM_ANGLE` 仅在对应字段显式非默认时启用。`form != 0` 时 `branch_policy` 不参与选支，但仍控制相位 2；`arm_angle_rad` 为有限值时是硬约束（6 轴返回 `PARAM_ERR`）。

**IKSolution（单条候选解，`ik_all` / `ik_arm_angle_samples` 出参）**：

-   q：关节角 7 元素（deg），前 axes 项有效（6 轴为 6，第 7 项恒为 0）。配置限位时取限位窗口内的等价表示，未配置限位时折到 (-π, π]，即规范代表。

-   form：形态编号（1..8，定义见 4.20.7）。

-   axes：q 的有效长度（= 求解器轴数）。

-   arm_angle_rad：该解对应的臂角 ψ (rad)；6 轴无臂角概念，恒为 `kArmAngleNone`。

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

**常量**：

-   kMaxBranches = 8：全解支数的结构性上界（`ik_all` 可先 `out.reserve(kMaxBranches)` 规避分配）。

-   kMaxArmAngleRangesPerForm = 4：单个 form 的 ψ 可行段数参考上限，仅供 `reserve` 提示，非硬性约束。

-   kMaxSamplePoints = 65536：`ik_arm_angle_samples` 的采样点数上限，超出返回 `PARAM_ERR`。

-   kArmAngleNone：臂角「未指定」的 NaN 占位（6 轴解的 `arm_angle_rad` 恒为该值，也是 `ik` / `ik_all` 的默认入参）。

**KinematicsModel（内部模型）**：由 `RobotModel<DOF>` 持有，用户侧无须构造。

### 4.20.3 RobotModel<DOF> - 构造与基础查询

**方法**：

```cpp
    RobotModel();                                          // 空模型
    RobotModel(const Links& links);                        // 仅连杆参数（不校验限位）
    RobotModel(const Links& links, const Limits& limits);  // 连杆参数 + 关节限位
    bool is_valid() const;
    const Links& links() const;
    bool has_limits() const;
    static constexpr int axes;                             // 轴数（= 模板参数 DOF）
```

**功能描述**：构造本地运动学求解器，轴数在编译期由模板参数固定（6 或 7）。默认构造为空模型；传入连杆参数（标准 DH，长度 = 轴数）即完成建模；需要限位校验时再传一份同样长度的关节限位数组，**不传 = 不校验限位**。构造**不校验入参合法性、不抛异常**：非法模型由 `is_valid()` 报告，调用正逆解时一律返回 `PARAM_ERR`。

**参数**：

-   links：连杆参数（标准 DH，长度 = 轴数）。

-   limits：关节限位 (deg，长度 = 轴数)，须每轴 min < max。

**返回值**：

-   is_valid()：true 表示模型合法（连杆参数为有限值；带限位时每轴 min < max 且限位为有限值）。

-   links()：连杆参数数组。

-   has_limits()：true 表示逆解会做限位校验。

**使用示例**：
```cpp
    // 6 轴：由 DH 参数构造（不校验限位）
    tl::RobotModel<6>::Links links6{};
    links6[0] = {0.0, 90.0, 263.0, 0.0};   // {a(mm), alpha(deg), d(mm), theta(deg)}
    // ... 其余 5 轴
    tl::RobotModel<6> kin6(links6);
    std::cout << "[信息] 轴数=" << tl::RobotModel<6>::axes
              << " 模型合法=" << kin6.is_valid() << std::endl;

    // 7 轴：连杆参数 + 关节限位
    tl::RobotModel<7>::Links links7{};
    tl::RobotModel<7>::Limits limits7{};
    // ... 逐轴填写连杆参数与限位（deg）
    tl::RobotModel<7> kin7(links7, limits7);
    if (!kin7.is_valid()) {
        std::cerr << "[ERROR] 模型非法，正逆解将返回 PARAM_ERR" << std::endl;
    }
```

### 4.20.4 set_tool - 工具手变换（TCP 相对法兰）

**方法**：

```cpp
    KinematicsStatus set_tool(const Poses& tool) noexcept;
    const Poses& tool() const noexcept;
```

**功能描述**：设置 / 回读求解器的工具手变换。`set_tool` 入参表示**工具末端坐标系在法兰坐标系中的位姿**，6 元素 `[X, Y, Z, A, B, C]`（位移 mm、姿态角 rad）；全零 = 无工具手（恒等变换，也是构造后的默认值），此时全部接口行为与不含工具手的实现完全一致。设置后：`fk` 输出**工具末端**位姿，`ik` / `ik_all` / `ik_arm_angle_samples` / `arm_angle_ranges` 的位姿入参按**工具末端**位姿解释——内部先反解工具变换得到法兰位姿再求解，解析层只看法兰位姿，因此同一组法兰位姿下带工具手与不带工具手的解与 `form` 分支编号完全一致。`arm_angle_of` 与工具手无关。控制器侧启用工具手后 `Coord::BASE` 位姿同为工具末端位姿，与设置工具手后的本地结果可直接对表。

**参数**：

-   tool：工具手位姿，6 元素 `[X, Y, Z, A, B, C]`（mm + rad）；全零 = 无工具手。

**返回值**：

-   OK：成功。

-   PARAM_ERR：入参含非有限值（此时不改写当前工具手）。

> **⚠ 线程安全**：`set_tool` 改写对象内部状态，**非线程安全**——设置一次、多次求解的用法不受影响，不要与并发的解算调用同时进行。（`links()` 等只读方法与其余 `const` 方法可并发调用。）

**使用示例**：
```cpp
    tl::RobotModel<6>::Poses tool = {0.0, 0.0, 120.0, 0.0, 0.0, 0.0}; // 工具沿法兰 Z 前伸 120mm
    auto ret = kin6.set_tool(tool);
    if (ret != tl::KinematicsStatus::OK) {
        std::cerr << "[ERROR] 工具手设置失败" << std::endl;
    }
    tl::RobotModel<6>::Poses current = kin6.tool();  // 回读当前工具手
```

### 4.20.5 fk - 正运动学解算

**方法**：

```cpp
    KinematicsStatus fk(const Joints& joints, Poses& pose) const noexcept;
```

**功能描述**：关节角 → 基坐标系位姿。**不校验关节限位**（正解在限位外同样有定义）；模型量级异常（连乘溢出为非有限值）时返回 `PARAM_ERR`，不外泄 `inf` / `NaN`。未设置工具手时输出法兰位姿，设置后输出工具末端位姿。

**参数**：

-   joints：关节角 (deg，长度 = 轴数)。

-   pose：输出，位姿 6 元素 `[X, Y, Z, A, B, C]`（mm + rad）；未成功时不被改写。

**返回值**：

-   OK：成功。

-   PARAM_ERR：入参 / 模型非法（正解不涉及分支与限位校验）。

**使用示例**：
```cpp
    tl::RobotModel<6>::Joints joints = {30.0, 60.0, -30.0, 20.0, 40.0, 50.0};
    tl::RobotModel<6>::Poses pose{};
    auto ret = kin6.fk(joints, pose);
    if (ret != tl::KinematicsStatus::OK) {
        std::cerr << "[ERROR] 正解失败" << std::endl;
        return -1;
    }
    std::cout << "[信息] 位姿: X=" << pose[0] << " Y=" << pose[1] << " Z=" << pose[2] << " (mm)" << std::endl;
```

### 4.20.6 ik - 逆运动学解算

**方法**：

```cpp
    KinematicsStatus ik(const Poses& pose, Joints& joints, const Joints& ref_joints) const noexcept;
    KinematicsStatus ik(const Poses& pose, Joints& joints, const Joints& ref_joints,
                        const IKOptions& opts) const noexcept;
```

**功能描述**：基坐标系位姿 → 关节角。`opts.form = 0` 为推荐用法：默认 `branch_policy = PREFER_FORM`，优先沿用 `ref_joints` 所属 form；无同支解时换支并返回 `BRANCH_SWITCHED`；同支解与参考点距离超过 0.25 rad 时改取更近候选（可能同支），换支时返回 `BRANCH_SWITCHED`。7 轴 S-R-S 的自运动自由度先按参考点臂角 ψ(ref) 解析选取，该支无解或解不够连续时在 ψ(ref) ± 12° 内精搜。`opts.form ∈ [1,8]` 为分支编号（见 4.20.7）。三参重载等价于默认 `IKOptions{}`。

**求解路径**：6 轴标准球腕与 7 轴 S-R-S 结构使用**闭式解 + 数值精修**；闭式候选本身不受参考点远近限制（7 轴默认仍只在 ψ(ref)±12° 内精搜，全周兜底需 `branch_policy = NEAREST`），并能区分「位置不可达」与「候选全部越限」；结构不在闭式覆盖内时返回 `NO_SOLUTION`。

**参数**：

-   pose：目标位姿（BASE），6 元素 `[X, Y, Z, A, B, C]`（mm + rad）；工具手语义见 4.20.4。

-   ref_joints：参考关节角 (deg，长度 = 轴数)，用于自动选解与等效角归一。**无默认值（必填）**，避免选解被静默锚定在某个隐含参考点；只想指定 `form` 时仍须显式给出参考点，离线一次性求解可传关节角零位。

-   opts：per-call 参数，字段见上。`opts.form`：0 = 自动（按 `branch_policy` 选解）；1~8 = 指定分支。`opts.arm_angle_rad`：有限值时 7 轴按该 ψ 求解（硬约束），6 轴返回 `PARAM_ERR`；NaN = 不指定。`opts.branch_policy` 还控制相位 2：仅 `NEAREST` 启用全周网格。

-   joints：输出，关节角 (deg，长度 = 轴数)；未成功时不被改写。

**返回值**：

-   OK：成功。

-   BRANCH_SWITCHED：成功；PREFER_FORM 下无同支解或改取更近候选时换支写出（默认路径也可能返回）。

-   SINGULAR_WRIST：成功且处于腕奇异邻域（解有效）。

-   SINGULAR_ELBOW / SINGULAR_SHOULDER / SINGULAR_ARM_ANGLE：成功并写出解（仅对应 `IKOptions` 字段显式非默认时）。

-   UNREACHABLE / NO_SOLUTION / LIMIT_EXCEEDED / NOT_CONVERGED：求解失败（区分见 `KinematicsStatus`）。

-   PARAM_ERR：入参 / 模型非法（模型不合法、位姿或参考角含非有限值、`form` 越界、6 轴指定有限臂角）。

**使用示例**：
```cpp
    tl::RobotModel<6>::Joints ref = joints;         // 上一周期关节角（保持解连续）
    tl::RobotModel<6>::Joints solved{};
    auto ret = kin6.ik(pose, solved, ref);          // 等价于默认 IKOptions{}
    if (ret == tl::KinematicsStatus::OK || ret == tl::KinematicsStatus::SINGULAR_WRIST) {
        std::cout << "[信息] 逆解 J1=" << solved[0] << " J3=" << solved[2] << std::endl;
    } else {
        std::cerr << "[ERROR] 逆解失败，状态: " << static_cast<int>(ret) << std::endl;
    }

    // 指定分支：参考点仍须显式给出
    tl::IKOptions opts;
    opts.form = 2;
    ret = kin6.ik(pose, solved, ref, opts);

    // 连续性模式：锁定上一周期 form；换支时返回 BRANCH_SWITCHED（解仍写出）
    tl::IKOptions lock;
    lock.branch_policy = tl::BranchPolicy::LOCK_FORM;
    ret = kin6.ik(pose, solved, ref, lock);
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

### 4.20.8 arm_angle_of - 关节角转臂角 ψ（仅 7 轴）

**方法**：

```cpp
    KinematicsStatus arm_angle_of(const Joints& joints, double& arm_angle_rad) const noexcept;
```

**功能描述**：把 7 轴冗余臂的自运动自由度参数化为**臂角 ψ**（定义见 4.20.13）。本接口是 ψ 定义的**唯一权威实现**，可用来反查数值精修后解的实际臂角。ψ 取值域 `[-π, π)`（rad，任意 2π 等价表示合法），与工具手无关。

**参数**：

-   joints：关节角 (deg，长度 = 轴数)。

-   arm_angle_rad：输出，臂角 ψ (rad)；未成功时不被改写。

**返回值**：

-   OK：成功。

-   NO_SOLUTION：ψ 无定义（参考平面退化、上臂与肩心-腕心连线共线，或结构不在闭式覆盖内）。

-   PARAM_ERR：6 轴调用 / 模型或入参非法。

**使用示例**：
```cpp
    double psi = 0.0;
    auto ret = kin7.arm_angle_of(joints7, psi);
    if (ret == tl::KinematicsStatus::OK) {
        std::cout << "[信息] 臂角 ψ=" << psi << " rad" << std::endl;
    }
```

### 4.20.9 ik_all - 逆解全解枚举

**方法**：

```cpp
    KinematicsStatus ik_all(const Poses& pose, std::vector<IKSolution>& out,
                            double arm_angle_rad = kArmAngleNone,
                            bool include_out_of_limit = false) const;
```

**功能描述**：一次给出该位姿下的全部分支（≤ 8 支），免去逐 `form` 循环试解。**6 轴**：写入全部存在的分支（`form` 编号定义同 `ik`），与控制器端全解一致；指定臂角时被忽略——注意与本类 `ik` 有意不同（后者对 6 轴给有限臂角返回 `PARAM_ERR`）。默认只写入限位内且收敛的解；`include_out_of_limit = true` 时越限候选也写入，以其 `limit_joint` 标明越限轴号；此时若全部写入候选均越限，聚合状态仍为 `LIMIT_EXCEEDED`，但 `out` 非空（诊断用途）。

**参数**：

-   pose：目标位姿，6 元素 `[X, Y, Z, A, B, C]`（mm + rad）；工具手语义见 4.20.4。

-   out：输出，候选解集，按 `form` 升序；失败时空。

-   arm_angle_rad：臂角 ψ (rad)；仅 7 轴有意义，未指定按 `PARAM_ERR` 拒绝。

-   include_out_of_limit：是否写入越限候选（默认 false）。

**返回值**：

-   OK：成功。

-   SINGULAR_WRIST：成功且至少一支处于腕奇异邻域。

-   UNREACHABLE / NO_SOLUTION / LIMIT_EXCEEDED / NOT_CONVERGED：求解失败。

-   PARAM_ERR：入参 / 模型非法，或 7 轴未指定臂角。

**使用示例**：
```cpp
    std::vector<tl::IKSolution> sols;
    sols.reserve(tl::kMaxBranches);              // 需要零分配时先预留
    auto ret = kin6.ik_all(pose, sols);     // 6 轴：一次给全
    for (const auto& s : sols) {
        std::cout << "[信息] form=" << s.form << " J1=" << s.q[0]
                  << " status=" << static_cast<int>(s.status)
                  << " 越限关节=" << s.limit_joint << std::endl;
    }

    sols.clear();
    ret = kin7.ik_all(pose, sols, psi);     // 7 轴：必须给臂角

    sols.clear();
    ret = kin6.ik_all(pose, sols, tl::kArmAngleNone, true);  // 连越限候选一起看
```

### 4.20.10 arm_angle_ranges - 臂角可行区间（仅 7 轴）

**方法**：

```cpp
    KinematicsStatus arm_angle_ranges(const Poses& pose, std::vector<ArmAngleRange>& out) const;
```

**功能描述**：**避障 / 避开限位的主入口**——给出每个 `form` 在 ψ 上的**可行闭区间集合**，按 `(form, lo)` 升序（每条自带 `form` 标签、不跨 `form` 合并）。同一 `form` 的多个可行段互不相邻（其间必有不可行带，不跨 `form` 合并）；跨 ±π 的段拆成 `[lo, π]` 与 `[-π, hi]` 两条（端点原因 `WRAP`）；整圈可行（如未配置限位）时每个 `form` 给出一条 `lo = -π、hi = π` 的段（两端 `WRAP`）。要在「哪些臂角可行」上做规划时用它，再对选定 ψ 调 `ik` / `ik_all`。允许空结果（该位姿下所有 `form` 都无可行 ψ，**不是错误**）。

同一 `form` 可有**多段**：某个关节的 ψ 轨迹可能两次穿越同一限位，在可行段中间留下很窄的不可行带（实测可窄至约 0.05 rad）。实现按 ψ 全周 256 点网格扫描 + 边界二分（边界精度约 1e-4 rad），窄于网格步长（约 0.025 rad）的段可能漏检；单次耗时约 4 ms，属规划 / 离线路径（非实时），请按需缓存结果。

**参数**：

-   pose：目标位姿，6 元素 `[X, Y, Z, A, B, C]`（mm + rad）；工具手语义见 4.20.4。

-   out：输出，ψ 可行区间，按 `(form, lo)` 升序；失败时空。

**返回值**：

-   OK：成功。

-   UNREACHABLE：位置不可达。

-   NO_SOLUTION：ψ 无定义。

-   PARAM_ERR：入参 / 模型非法，或 6 轴调用。

**使用示例**：
```cpp
    std::vector<tl::ArmAngleRange> ranges;
    ranges.reserve(8 * tl::kMaxArmAngleRangesPerForm);   // 仅提示，非硬性
    auto ret = kin7.arm_angle_ranges(pose, ranges);
    for (const auto& r : ranges) {
        std::cout << "[信息] form=" << r.form << " ψ ∈ [" << r.lo << ", " << r.hi
                  << "] (原因 " << static_cast<int>(r.lo_reason) << "/"
                  << static_cast<int>(r.hi_reason) << ")" << std::endl;
    }
```

### 4.20.11 ik_arm_angle_samples - 臂角采样求解（仅 7 轴）

**方法**：

```cpp
    KinematicsStatus ik_arm_angle_samples(const Poses& pose, std::vector<IKSolution>& out,
                                          double lo, double hi, double step) const;
```

**功能描述**：在 ψ ∈ [lo, hi] 上按 `step` 逐点求支（**离散采样，非全集**；全周即 `lo = -π, hi = π`），用于「臂角扫描 + 自己挑」的场合。每点全部支（≤ 8）都写入、不做 `form` 筛选（按 `s.form` 自行筛），按 `(ψ, form)` 升序；采样点为 `ψ_j = lo + j·step`（`j = 0 .. floor((hi − lo) / step + 1e-12)`），不额外补 `hi`（`hi` 只界定范围）。出参 `arm_angle_rad` 原样回显采样值，`lo` / `hi` 超出 `[-π, π)` 时不折叠。

**参数**：

-   pose：目标位姿，6 元素 `[X, Y, Z, A, B, C]`（mm + rad）；工具手语义见 4.20.4。

-   out：输出，采样解集，按 `(ψ, form)` 升序；失败时空。

-   lo / hi：ψ 下界 / 上界 (rad)。

-   step：采样步长 (rad)，须 > 0。

**返回值**：

-   OK：成功。

-   SINGULAR_WRIST：成功且至少一支处于腕奇异邻域。

-   UNREACHABLE / NO_SOLUTION / LIMIT_EXCEEDED / NOT_CONVERGED：求解失败。

-   PARAM_ERR：入参 / 模型非法、6 轴调用，或采样点数超过 `kMaxSamplePoints`。

**使用示例**：
```cpp
    std::vector<tl::IKSolution> samples;
    auto ret = kin7.ik_arm_angle_samples(pose, samples, -M_PI, M_PI, 0.1);
    for (const auto& s : samples) {
        std::cout << "[信息] ψ=" << s.arm_angle_rad << " form=" << s.form << std::endl;
    }
```

### 4.20.12 make_model - 由控制器参数构造求解器

**方法**：

```cpp
    template <int DOF>
    Result make_model(SOCKETFD socket_fd, RobotModel<DOF>& out);
```

**功能描述**：一步由已连接的控制器参数构造求解器（模板参数由实参推导，如 `tl::make_model(socket_fd, kin6)`）。**6 轴 / 7 轴**：均读控制器 DH（`get_robot_dh_param`，1–7 段，取前 DOF 段）并逐轴读关节限位（`get_robot_joint_param`，J1..JDOF）。控制器须已完成 DH 与限位标定；回读的 DH 出现退化段（中间段 a、d 均为零且 alpha 为 0 或 180；末段 a、alpha、d 全零）时返回 `PARAM_ERR`，不产生可用模型。

**参数**：

-   socket_fd：已连接的控制器套接字（6001 端口）。

-   out：输出，构造出的求解器；成功时被整体覆盖，失败时不被改写。

**返回值**：

-   0：成功。

-   -1（RECEIVE_FAILED）：读取失败。

-   -2（DISCONNECT）：未连接。

-   -3（PARAM_ERR）：参数错误（机型不符、DH / 限位非法）。

-   -4 / -5 / -6：原样透传。

> **⚠️ 实验性接口**：`make_model` 读参构造为实验性接口（6 轴 / 7 轴均适用），接口与行为可能随版本调整，生产环境使用前请充分验证。

**使用示例**：
```cpp
    tl::RobotModel<6> kin6;
    auto ret = tl::make_model(socket_fd, kin6);   // 模板参数由 kin6 推导
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 由控制器参数建模失败，错误码: " << ret << std::endl;
        return -1;
    }
    kin6.set_tool(tool);                          // 该路径构造出的求解器无工具手，需要时自行设置
```

### 4.20.13 7 轴臂角与形态详述

7 轴 S-R-S 冗余臂对同一目标位姿有无穷多解（自运动自由度）。臂角 ψ 把这个自由度参数化：**给定 ψ，逆解退化为至多 8 个离散分支**，与 `form ∈ [1,8]` 一一对应；需要「按指定臂角求解」「枚举同一臂角上的全部分支」「沿臂角避障 / 避开限位」时用它。

**ψ 的定义**（`arm_angle_of`，仅 7 轴）：记肩心 `S`、腕心 `W`、`û = normalize(W − S)`；参考向量取基坐标系 z 轴，正交基 `n1 = normalize(e_z − (e_z·û)·û)`、`n2 = û × n1`；`ψ = atan2(z2⊥·n2, z2⊥·n1)`，其中 `z2` 为肩部第 2 连杆坐标系的 z 轴（即实际上臂方向）、`z2⊥` 为其在 `û` 垂面内的分量。`ψ = 0` 表示上臂落在「`û` 与 z 轴张成的平面」内、朝 +z 一侧（肘部抬起）；`ψ > 0` 表示绕 `û` 按右手方向（从肩心看向腕心）旋转；取值域 `[-π, π)`、单位 **rad**，任意 2π 等价表示合法。`arm_angle_of` 是 ψ 定义的唯一权威实现，可用来反查数值精修后解的实际臂角。

**ψ 无定义的位形**（冗余参数化的算法奇异，任何参数化都无法消除）：① `û ∥ z`（目标位于肩心正上 / 正下方）；② 上臂与 `û` 共线（肘全伸或全折，此时任意 ψ 给出同一条上臂方向）。这两类位形 `arm_angle_of` 与「指定 ψ 求解」都返回 `NO_SOLUTION`。

**ψ 的结构覆盖**（与上面两类算法奇异无关，是本库的闭式覆盖范围判断）：结构不在闭式覆盖内（7 轴非 S-R-S、或上臂与前臂等长（`d3 = d5`，腕心可与肩心重合、自运动参数化在该点退化））时，`arm_angle_of` 与「指定 ψ 求解」都返回 `NO_SOLUTION`——这类结构的 ψ 不在本库定义范围内（指定值无从验证，故一并拒绝）；四参 `ik`（`form = 0`）的数值兜底路径不受影响。

**`arm_angle_rad` 传非有限值**（NaN / ±Inf）等同「不指定臂角」，走自动路径（**不会**报错）；只有有限值才作硬约束——6 轴给有限臂角返回 `PARAM_ERR`（无冗余自由度，不静默忽略）。

**`ik` 行为矩阵**（`opts.form` / `opts.arm_angle_rad`；`ref_joints` 只用于自动选解、分支策略与 2π 等价角归一）：

| `opts.form` | 臂角 `opts.arm_angle_rad` | 6 轴 | 7 轴 |
|---|---|---|---|
| `0` | 不指定 | PREFER_FORM：优先参考 form；参考 form 不可判定时取最近支 | 参考 form 优先；该支无解或不够连续时在 ψ(ref) ± 12° 内精搜 |
| `1..8` | 不指定 | 该分支的解 | 在该 form 子族内取 `ref_joints` 推出的 ψ；越限时沿 ψ 搜索，并在匹配候选中取离参考点最近者 |
| `0` / `1..8` | 指定 ψ | `PARAM_ERR`（6 轴无冗余自由度，**不静默忽略**） | ψ 为硬约束（不满足即无解），`form ≠ 0` 时同时校验分支；8 支中取离参考点最近者 |

**`opts.branch_policy`**：`PREFER_FORM` 为默认，优先沿用 `ref_joints` 所属 form；无同支解时换支并返回 `BRANCH_SWITCHED`；同支解与参考点距离超过 0.25 rad 时改取更近候选（可能同支），换支时返回 `BRANCH_SWITCHED`（解仍写出）；`LOCK_FORM` 只接受参考 form，同支无解时返回该次求解的失败状态（`NO_SOLUTION` / `LIMIT_EXCEEDED` / `UNREACHABLE` / `NOT_CONVERGED`）且不写出；参考 form 无法唯一判定（位形处于分支重合）时两者按 `NEAREST` 处理。`NEAREST` 按候选距离取最近，并启用 7 轴相位 2 全周网格兜底。

**`opts.psi_samples`**：7 轴相位 2 全周网格点数，仅 `branch_policy = NEAREST` 生效，0 = 不做，最大 16。

**7 轴 `form` 位序**：`form = 4*a + 2*b + c + 1`（与 6 轴同位、含义不同），三位都在「该位两支重合」时无意义——此时该位取任意值都算匹配（判据量的正弦低于阈值，或腕奇异）：

| 位 | 7 轴含义 | 判定 |
|---|---|---|
| a（bit2） | 肩部滚转侧：同一 ψ 上绕 `û` 的两族参数化（在解算框架内 J1 / J2 / J4 的连杆角同时反号） | `sin(t2) ≥ 0` 取 0 |
| b（bit1） | 肘部弯曲侧 | `sin(t4) ≥ 0` 取 0 |
| c（bit0） | 腕部翻转侧：腕部 ZYZ 分解的两支之一 | `sin(t6) · sign(α5) ≤ 0` 取 0 |

（`t2` / `t4` / `t6` 为对应连杆角的 DH 角度量。外部工具的 shoulder-left/right、elbow-up/down、wrist-flip/noflip 之类标签只是这些判据的别名，本库不再提供额外接口；与外部工具对照时请先用同一批位姿核对位值对应关系。**7 轴 `form` 为本库定义，不保证与控制器 `configuration` 一致——不要把它回写进 `MoveCmd.configuration`**；6 轴的编号契约不受影响，仍可直接互相沿用。）

**工具手与 ψ**：ψ 由法兰位姿定义（`arm_angle_of` 入参是关节角，与工具手无关），`arm_angle_ranges` / `ik_arm_angle_samples` / 固定 ψ 的 `ik` 在设置工具手后仍按同一 ψ 语义工作——只有位姿入参从法兰位姿换成工具末端位姿，内部换算回法兰后再做全部判定。

**碰撞检查不在 SDK 职责内**：`arm_angle_of` / 固定 ψ 求解只保证几何与限位约束，工作空间内的障碍物由调用方在自己的模型里筛。

### 4.20.14 性能与适用性

x86_64 Release 实测单次逆解：6 轴约 3~4 µs；7 轴 S-R-S 常规位形约 8 µs（机器空闲时实测：400 个随机位形均值 7.2 / p99 8.8 / 最大 9.3 µs；并发负载下可观察到 1.5 倍左右波动）；默认 `PREFER_FORM` 只做 ψ(ref)±12° 精搜，通常在 10 µs 量级；显式 `NEAREST` 且参考点远离目标、需触发全周 16 点网格时，单次可升至 100–200 µs（约占 4 ms 周期的 5%）。

-   **标准球腕 6 轴**与 **S-R-S 7 轴**（判据：全部连杆长度 `a = 0`、`d2 = d4 = d6 = 0`、`d3 > 0`、`d5 > 0`、`d3` 与 `d5` 之差大于结构容差（真机量级约 1 mm；等长时腕心可与肩心重合、自运动参数化在该点退化）、关节扭转角 `alpha1~alpha6` 为 ±90° 且 `alpha6 = -alpha5`（`alpha7` 任意）；真机 7 轴即属此类）走**闭式解 + 数值精修**：闭式候选本身不受参考点远近限制（7 轴默认 ψ 精搜仍在参考 ψ ±12° 内），7 轴冗余自由度按自运动参数解析选取（参数取自 `ref_joints`，解与上一周期连续），并能区分「位置不可达」与「候选越限」。

-   **结构覆盖**：本地逆解仅支持标准球腕 6 轴与 S-R-S 7 轴；结构不覆盖时返回 `NO_SOLUTION`，不返回错误解。

-   除 `set_tool` 外，`RobotModel` 不持有可变状态：`const` 方法可并发调用（工作区在调用栈上，单解入口不分配堆内存、不抛异常）；`ik_all` / `arm_angle_ranges` / `ik_arm_angle_samples` 的出参为 `std::vector`、会分配，且不标 `noexcept`。

### 4.20.15 使用示例

```cpp
    // 1) 6 轴：由连杆参数构造 → 正解 → 逆解（参考点 = 上一周期关节角）
    tl::RobotModel<6>::Links links6{};
    // ... 逐轴填写 {a, alpha, d, theta}
    tl::RobotModel<6> kin6(links6);

    tl::RobotModel<6>::Joints joints = {30.0, 60.0, -30.0, 20.0, 40.0, 50.0};
    tl::RobotModel<6>::Poses pose{};
    kin6.fk(joints, pose);

    tl::RobotModel<6>::Joints solved{};
    auto status = kin6.ik(pose, solved, joints);      // 等价于默认 IKOptions{}
    if (status == tl::KinematicsStatus::OK || status == tl::KinematicsStatus::SINGULAR_WRIST) {
        // 成功：SINGULAR_WRIST 仅标记腕奇异邻域，解仍有效
    }

    // 2) 6 轴分支枚举：编号与控制器 configuration 一致
    for (int form = 1; form <= 8; ++form) {
        tl::RobotModel<6>::Joints q{};
        tl::IKOptions opts;
        opts.form = form;
        auto ret = kin6.ik(pose, q, joints, opts);
        // ret == NO_SOLUTION 表示该分支在此位姿无解
    }

    // 3) 7 轴：连杆参数 + 关节限位；臂角 ψ 与固定臂角逆解
    tl::RobotModel<7>::Links links7{};
    tl::RobotModel<7>::Limits limits7{};
    // ... 逐轴填写
    tl::RobotModel<7> kin7(links7, limits7);

    tl::RobotModel<7>::Joints joints7 = {30.0, 60.0, -30.0, 20.0, 40.0, 50.0, 10.0};
    tl::RobotModel<7>::Poses pose7{};
    kin7.fk(joints7, pose7);

    double psi = 0.0;
    kin7.arm_angle_of(joints7, psi);                          // 关节角 → ψ

    tl::RobotModel<7>::Joints solved7{};
    tl::IKOptions psi_opts;
    psi_opts.arm_angle_rad = psi;
    auto ret = kin7.ik(pose7, solved7, joints7, psi_opts); // ψ 为硬约束

    // 4) 固定 ψ 下枚举离散分支（≤ 8 支）
    std::vector<tl::IKSolution> sols;
    sols.reserve(tl::kMaxBranches);
    kin7.ik_all(pose7, sols, psi);

    // 5) 规划：每个 form 在 ψ 上的可行区间
    std::vector<tl::ArmAngleRange> ranges;
    kin7.arm_angle_ranges(pose7, ranges);

    // 6) 由控制器参数直接建模（需已连接 6001 端口）
    tl::RobotModel<6> kin_from_ctrl;
    if (tl::make_model(socket_fd, kin_from_ctrl) == tl::Result::SUCCESS) {
        // kin_from_ctrl 工具手为恒等变换；需要时 kin_from_ctrl.set_tool(...)
    }
```

# 五．7000端口与伺服扩展接口


## 5.1 以下功能在连接7000端口后使用
**头文件：include/tl_servo_ext.h**
**相关示例代码：04-示例\cpp\ex_servoj.cpp、ex_servo_csv.cpp、ex_servo_cst.cpp**

### 5.1.1 open_servoJ - 打开关节跟踪模式

**方法**：Result open_servoJ(SOCKETFD socketFd, std::vector< double > vmax, std::vector< double > amax, std::vector< double > jmax);

**功能描述**：打开关节跟踪模式（底层 servoJ 透传）。连接 7000 端口后调用本接口即可进入透传模式，之后可高频调用 set_servoJ_pos 实时下发关节角。

**参数**：

-   socketFd：socket（7000 伺服端口）。

-   vmax：关节最大速度约束（固定 7 元素，°/s）。

-   amax：关节最大加速度约束（固定 7 元素，°/s²）。

-   jmax：关节最大加加速度约束（固定 7 元素，°/s³）。

**返回值**：

-   0：成功。

-   非0：失败（任一约束向量长度 ≠ 7 时返回参数错误）。

**使用示例**：
```cpp
    // 打开 servoJ 关节实时跟踪模式
    // 注意: SDK 底层协议要求 servoJ 相关向量固定为 7 元素，
    //       6 轴机器人在第 7 元素（索引 6）补 0，7 轴机器人为真实 J7 约束值
    std::vector<double> vmax = {30.0, 30.0, 30.0, 30.0, 30.0, 30.0, 30.0};  // °/s
    std::vector<double> amax = {60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0};  // °/s²
    std::vector<double> jmax = {100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0}; // °/s³

    auto ret = tl::open_servoJ(socket_fd, vmax, amax, jmax);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] open_servoJ 失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 关节跟踪模式已打开" << std::endl;
```

### 5.1.2 close_servoJ - 关闭关节跟踪模式

**方法**：Result close_servoJ(SOCKETFD socketFd);

**功能描述**：关闭关节跟踪模式（底层 servoJ 透传），停止实时关节角下发。

**参数**：

-   socketFd：socket（7000 伺服端口）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 关闭 servoJ 关节跟踪模式
    auto ret = tl::close_servoJ(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[WARN] close_servoJ 返回: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 关节跟踪模式已关闭" << std::endl;
```

### 5.1.3 set_servoJ_pos - 设置实时跟踪关节位置

**方法**：Result set_servoJ_pos(SOCKETFD socketFd, std::vector< double > q);

**功能描述**：实时发送目标关节角到控制器（透传模式，10ms 周期高频调用）。控制器直接响应，实现平滑实时跟踪。

**参数**：

-   socketFd：socket（7000 伺服端口）。

-   q：目标关节角，7 元素向量（度）；6 轴机器人在第 7 元素（索引 6）补 0（外部轴），7 轴机器人第 7 元素为真实 J7 关节角。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    // 高频发送关节角（J1 从 0° 平滑转到 30°）
    std::vector<double> q = {0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0};
    for (int i = 0; i < 200; ++i) {
        q[0] += (30.0 / 200.0);       // 每次增加 0.15°
        auto ret = tl::set_servoJ_pos(socket_fd, q);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] set_servoJ_pos 失败，错误码: " << ret << std::endl;
            return -1;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(10)); // 100Hz
    }
    std::cout << "[信息] J1=30° 到位" << std::endl;
```

### 5.1.4 open_servo_csv_mode - 打开周期同步速度模式

**方法**：Result open_servo_csv_mode(SOCKETFD socketFd);

**功能描述**：打开周期同步速度模式（CSV），之后可按固定周期调用 set_servo_csv_velocity 下发关节目标速度。

**参数**：

-   socketFd：socket（7000 伺服端口）。

**返回值**：

-   0：成功。

-   非0：失败。

**注意**：需控制器 24.03 及以上版本；需先连接 7000 端口，并与 close_servo_csv_mode 成对调用。

**互斥**：同一 7000 端口同一时刻只能运行 servoJ、伺服插值、恒力驻留、CSV、CST 中的一种模式；CSV 不能与其余模式同时开启，开启前请先关闭当前模式（如 close_servoJ / close_servo_movej(movel) / close_constforce / close_servo_cst_mode）。

**使用示例**：
```cpp
    // 打开周期同步速度模式
    auto ret = tl::open_servo_csv_mode(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] open_servo_csv_mode 失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 周期同步速度模式已打开" << std::endl;
```

### 5.1.5 close_servo_csv_mode - 关闭周期同步速度模式

**方法**：Result close_servo_csv_mode(SOCKETFD socketFd);

**功能描述**：关闭周期同步速度模式，停止速度下发。

**参数**：

-   socketFd：socket（7000 伺服端口）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    auto ret = tl::close_servo_csv_mode(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[WARN] close_servo_csv_mode 返回: " << ret << std::endl;
    }
```

### 5.1.6 set_servo_csv_velocity - 下发周期同步速度

**方法**：Result set_servo_csv_velocity(SOCKETFD socketFd, const std::vector< double >& targetVelocity);

**功能描述**：在周期同步速度模式下，按固定周期下发各关节目标速度。

**参数**：

-   socketFd：socket（7000 伺服端口）。

-   targetVelocity：各关节目标速度（°/s），固定 7 元素；6 轴机器人第 7 元素（索引 6）补 0（外部轴），7 轴机器人第 7 元素为真实 J7 速度。

**返回值**：

-   0：成功。

-   非0：失败（向量长度 ≠ 7 时返回参数错误）。

**使用示例**：
```cpp
    // 以 10°/s 正向旋转 J1，其余轴保持 0
    std::vector<double> velocity = {10.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0};
    auto ret = tl::set_servo_csv_velocity(socket_fd, velocity);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] set_servo_csv_velocity 失败，错误码: " << ret << std::endl;
        return -1;
    }
```

### 5.1.7 open_servo_cst_mode - 打开周期同步扭矩模式

**方法**：Result open_servo_cst_mode(SOCKETFD socketFd);

**功能描述**：打开周期同步扭矩模式（CST），之后可按固定周期调用 set_servo_cst_torque 下发关节目标扭矩。

**⚠️ 安全警告**：扭矩模式直接向关节下发力矩，控制器不做位置闭环，无法保证轨迹安全。关节实际运动由重力、惯量、摩擦（含启动扭矩 / 静摩擦死区）等动力学共同决定，内置重力补偿只抵消重力项，启动扭矩与摩擦仍需自行处理；参数或时序不当可能造成关节失控、超程或撞机。确需使用时请先在仿真或离线动力学模型中完成算法验证，真机调试必须接急停按钮、从小力矩短时间开始，并确保关节行程内无人无遮挡。

**参数**：

-   socketFd：socket（7000 伺服端口）。

**返回值**：

-   0：成功。

-   非0：失败。

**注意**：需控制器 24.03 及以上版本；需先连接 7000 端口，并与 close_servo_cst_mode 成对调用。

**互斥**：同一 7000 端口同一时刻只能运行 servoJ、伺服插值、恒力驻留、CSV、CST 中的一种模式；CST 不能与其余模式同时开启，开启前请先关闭当前模式（如 close_servoJ / close_servo_movej(movel) / close_constforce / close_servo_csv_mode）。

**使用示例**：
```cpp
    // 打开周期同步扭矩模式
    auto ret = tl::open_servo_cst_mode(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] open_servo_cst_mode 失败，错误码: " << ret << std::endl;
        return -1;
    }
    std::cout << "[信息] 周期同步扭矩模式已打开" << std::endl;
```

### 5.1.8 close_servo_cst_mode - 关闭周期同步扭矩模式

**方法**：Result close_servo_cst_mode(SOCKETFD socketFd);

**功能描述**：关闭周期同步扭矩模式，停止扭矩下发。

**参数**：

-   socketFd：socket（7000 伺服端口）。

**返回值**：

-   0：成功。

-   非0：失败。

**使用示例**：
```cpp
    auto ret = tl::close_servo_cst_mode(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[WARN] close_servo_cst_mode 返回: " << ret << std::endl;
    }
```

### 5.1.9 set_servo_cst_torque - 下发周期同步扭矩

**方法**：Result set_servo_cst_torque(SOCKETFD socketFd, const std::vector< double >& targetTorque);

**功能描述**：在周期同步扭矩模式下，按固定周期下发各关节目标扭矩。

**参数**：

-   socketFd：socket（7000 伺服端口）。

-   targetTorque：各关节目标扭矩，固定 7 元素；单位为额定扭矩的 0.1%，范围 [-1000,1000]；6 轴机器人第 7 元素（索引 6）补 0（外部轴），7 轴机器人第 7 元素为真实 J7 扭矩。

**返回值**：

-   0：成功。

-   非0：失败（向量长度 ≠ 7 时返回参数错误）。

**使用示例**：
```cpp
    // 给 J1 施加 5% 额定扭矩（50 × 0.1%）
    std::vector<double> torque = {50.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0};
    auto ret = tl::set_servo_cst_torque(socket_fd, torque);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] set_servo_cst_torque 失败，错误码: " << ret << std::endl;
        return -1;
    }
```

### 5.1.10 set_servo_cst_gravity_compensation_enable - 设置周期同步扭矩重力补偿开关

**方法**：Result set_servo_cst_gravity_compensation_enable(SOCKETFD socketFd, bool enable);

**功能描述**：设置周期同步扭矩（CST）模式下是否由控制器叠加重力补偿。开启后 set_servo_cst_torque 下发的是重力之外的附加转矩；关闭时为纯扭矩透传。

**参数**：

-   socketFd：socket（7000 伺服端口）。

-   enable：true=由控制器叠加重力补偿；false=纯扭矩透传（默认关闭）。

**返回值**：

-   0：成功。

-   非0：失败。

**注意**：可在 open_servo_cst_mode 之前或运行期间调用；开启后不要再在应用层自行叠加重力项，否则补偿会重复计算。

**使用示例**：
```cpp
    // 开启重力补偿：后续下发的扭矩为重力之外的附加转矩
    auto ret = tl::set_servo_cst_gravity_compensation_enable(socket_fd, true);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 设置重力补偿开关失败，错误码: " << ret << std::endl;
        return -1;
    }
```

## 5.2 伺服插值运动（servo_movej / servo_movel）

**头文件：include/tl_servo_ext.h**

**相关示例代码：04-示例\cpp\ex_servo_movej.cpp、04-示例\cpp\ex_servo_movel.cpp**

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

-   需先连接 7000 端口并调用对应 `open_servo_movej` / `open_servo_movel` 开启跟踪模式；未开启时调用 `servo_movej` / `servo_movel` 返回 `OPERATION_NOT_ALLOWED`（-4）。
-   `servo_movej` 与 `servo_movel` 共用同一个后台插值线程与 7000 端口 servoJ 会话；`open_servo_movej` / `open_servo_movel` 行为完全一致（同一会话，引用计数管理），SDK 不为二者设互斥。
-   恒力驻留控制（见 5.3 节）同样独占 7000 端口的 servoJ 会话，**不能与本节接口同时运行**：同时下发会互相冲突破坏运动。SDK 不做互斥检测，须由调用方保证串行——先 `close_servo_movej` / `close_servo_movel` 再 `open_constforce`；恒力运行中亦不得调用 `open_servo_movej` / `open_servo_movel`，需先 `close_constforce`。
-   `servo_movej` / `servo_movel` 只传 6001 控制端口 socket：7000 伺服 socket 在 `open_*` 开启跟踪模式时已登记，后台插值线程固定使用该连接下发 servoJ 数据流，接口不再接收 7000 socket。
-   运动前需完成上电（`set_servo_state(1)` → `set_servo_poweron`）。

### 5.2.1 open_servo_movej - 开启关节空间伺服跟踪模式

**方法**：Result open_servo_movej(SOCKETFD socketFd, double vmax_pct = 30.0, double amax_pct = 30.0, double jmax_pct = 30.0);

**功能描述**：将百分比速度约束换算为绝对约束并开启底层 servoJ 跟踪，同时启动后台 250Hz 插值发送线程（引用计数管理，可嵌套开启）。是 `servo_movej` 的前置开关。

**参数**：

-   socketFd：已连接 7000 伺服端口的句柄。

-   vmax_pct：最大速度百分比，范围 (0,100]，默认 30。

-   amax_pct：最大加速度百分比，范围 (0,100]，默认 30。

-   jmax_pct：最大加加速度百分比，范围 (0,100]，默认 30。

**返回值**：

-   0：成功。

-   -2：未连接（DISCONNECT）。

-   其他非 0：底层 `open_servoJ` 错误码。

**使用示例**：
```cpp
    // 开启关节空间伺服跟踪（默认 30% 速度/加速度/加加速度约束）
    auto ret = tl::open_servo_movej(sock_7000);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] open_servo_movej 失败，错误码: " << ret << std::endl;
        return -1;
    }
```

### 5.2.2 close_servo_movej - 关闭关节空间伺服跟踪模式

**方法**：Result close_servo_movej(SOCKETFD socketFd);

**功能描述**：与 `open_servo_movej` 成对调用。引用计数归零时停止后台发送线程并关闭 servoJ。

**参数**：

-   socketFd：已连接 7000 伺服端口的句柄。

**返回值**：

-   0：成功。

-   非0：底层 `close_servoJ` 错误码。

**使用示例**：
```cpp
    // 运动完成后关闭跟踪模式
    tl::wait_servo();
    auto ret = tl::close_servo_movej(sock_7000);
```

### 5.2.3 open_servo_movel - 开启笛卡尔空间伺服跟踪模式

**方法**：Result open_servo_movel(SOCKETFD socketFd, double vmax_pct = 30.0, double amax_pct = 30.0, double jmax_pct = 30.0);

**功能描述**：与 `open_servo_movej` 行为一致（同一底层 servoJ），仅作为 `servo_movel` 的配套开关。

**参数**：

-   socketFd：已连接 7000 伺服端口的句柄。

-   vmax_pct / amax_pct / jmax_pct：最大速度 / 加速度 / 加加速度百分比，范围 (0,100]，默认均为 30。

**返回值**：

-   0：成功。

-   -2：未连接（DISCONNECT）。

-   其他非 0：底层 `open_servoJ` 错误码。

**使用示例**：
```cpp
    auto ret = tl::open_servo_movel(sock_7000, 20.0, 20.0, 20.0);
```

### 5.2.4 close_servo_movel - 关闭笛卡尔空间伺服跟踪模式

**方法**：Result close_servo_movel(SOCKETFD socketFd);

**功能描述**：与 `open_servo_movel` 成对调用。引用计数归零时停止后台发送线程并关闭 servoJ。

**参数**：

-   socketFd：已连接 7000 伺服端口的句柄。

**返回值**：

-   0：成功。

-   非0：底层 `close_servoJ` 错误码。

**使用示例**：
```cpp
    tl::wait_servo();
    auto ret = tl::close_servo_movel(sock_7000);
```

### 5.2.5 servo_movej - 关节空间伺服运动

**方法**：Result servo_movej(SOCKETFD socketFd, const std::vector<double>& target, double step_size = 0.72);

**功能描述**：从最后发送的插补点（无历史时为当前关节角）到目标关节角做线性插值，逐点入流式队列，后台线程以 250Hz 周期逐点发送。异步、非阻塞：新目标即时接管——清空未发送旧点并从最后发送点衔接，高频连续下发无批次间停顿。

**参数**：

-   socketFd：TCP socket（6001 控制端口），用于查询当前关节角。

-   target：目标关节角，6 或 7 个元素（度）。插值点统一按 7 元素下发；传 6 元素时第 7 位（外部轴）保持当前值不动。

-   step_size：插值步长（关节角，度），范围 [0.01, 20]，超出自动截断；≤0 时使用默认 0.72。建议按 `vmax` 计算：等效进给速度 = step_size × 250Hz，不超过 vmax 绝对速度（300 × vmax_pct/100 度/秒），即 step_size ≤ 1.2 × vmax_pct/100；默认 0.72 对应等效 180 度/秒（需 vmax_pct ≥ 60）。超出限速时控制器按 vmax 兜底，机器人将滞后于最后发送的插补点，下次下发以该点衔接会出现实际跳变。

**返回值**：

-   0：成功。

-   -4：未先调用 `open_servo_movej`（OPERATION_NOT_ALLOWED）。

-   -2：未连接（DISCONNECT）。

-   -3：参数错误（PARAM_ERR）。

**使用示例**：
```cpp
    // 关节角目标：J3→90°、J5→90°，立即返回
    std::vector<double> target = {0.0, 0.0, 90.0, 0.0, 90.0, 0.0};
    auto ret = tl::servo_movej(sock_6001, target);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] servo_movej 失败，错误码: " << ret << std::endl;
    }
    tl::wait_servo();   // 等待本轮插值发送完毕
```

### 5.2.6 servo_movel - 笛卡尔空间直线伺服运动

**方法**：Result servo_movel(SOCKETFD socketFd, const std::vector<double>& target_pose, Coord coord = Coord::BASE, double step_size = 2.0);

**功能描述**：目标位姿经控制器逆解后逐点入流式队列，后台线程以 250Hz 周期逐点发送；新目标即时接管（清空未发送旧点）。逆解中途失败时，已入队部分继续执行到该点为止，并返回逆解错误码。

**参数**：

-   socketFd：TCP socket（6001 控制端口），用于查询当前位姿/逆解。

-   target_pose：目标位姿 [X,Y,Z,RX,RY,RZ]（mm, rad），6 或 7 个元素。

-   coord：目标位姿所在坐标系，支持 `Coord::BASE`（基坐标系，默认）/ `Coord::TOOL`（工具坐标系）/ `Coord::USER`（用户坐标系）。TOOL/USER 于接管时刻（机器人静止）一次性换算到基坐标系，之后直线插值与逐点逆解均在基坐标系内进行，避免流式下发期间坐标系重锚定漂移；传 `Coord::JOINT` 返回 `PARAM_ERR`。

-   step_size：笛卡尔采样密度，即相邻采样点的最大关节增量（度），范围 [0.01, 20]，超出自动截断；≤0 时使用默认 2.0。逆解结果不做关节级插值，直线精度取决于采样密度。建议按 `vmax` 计算：等效进给速度 = step_size × 250Hz，不超过 vmax 绝对速度（300 × vmax_pct/100 度/秒），即 step_size ≤ 1.2 × vmax_pct/100；默认 2.0 对应等效 500 度/秒，即使 vmax_pct=100 也超出，对衔接精度有要求时建议显式传更小的 step_size。

**返回值**：

-   0：成功。

-   -4：未先调用 `open_servo_movel`（OPERATION_NOT_ALLOWED）。

-   -2：未连接（DISCONNECT）。

-   -3：参数错误（PARAM_ERR）。

-   其他非 0：逆解失败错误码。

> **@note** 流式模式下单点逆解位于 6001 往返关键路径上：单点逆解耗时应显著小于 4ms（250Hz 周期），否则实际下发速率随逆解耗时下降，需评估控制器 servoJ 流超时容忍度。

**使用示例**：
```cpp
    // 基坐标系直线运动：沿 Z 轴向上 50mm（姿态保持）
    std::vector<double> pose = {400.0, 0.0, 350.0, 0.0, 3.1415926, 0.0};
    auto ret = tl::servo_movel(sock_6001, pose, tl::Coord::BASE, 0.5);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] servo_movel 失败，错误码: " << ret << std::endl;
    }
    tl::wait_servo();
```

### 5.2.7 wait_servo - 等待排队运动执行完毕

**方法**：void wait_servo();

**功能描述**：阻塞等待已入队插补点发送完毕（队列为空且线程空闲）；未开启跟踪模式或已关闭时立即返回。

**参数**：无。

**返回值**：无。

**使用示例**：
```cpp
    tl::wait_servo();   // 阻塞至本批运动发送完成
```

### 5.2.8 cancel_servo - 取消当前运动并清空排队任务

**方法**：void cancel_servo();

**功能描述**：清空未发送的插补点，运动随即停止（最多补发一个已取出的点）。

**参数**：无。

**返回值**：无。

**使用示例**：
```cpp
    tl::cancel_servo();   // 紧急停止本轮插值运动
```

### 5.2.9 servo_busy - 查询是否有任务执行或排队

**方法**：bool servo_busy();

**功能描述**：查询后台插值线程是否正在发送或队列非空。

**参数**：无。

**返回值**：

-   true：后台线程正在发送或队列非空。

-   false：空闲或跟踪模式未开启。

**使用示例**：
```cpp
    while (tl::servo_busy()) {
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
```

## 5.3 恒力驻留控制

**头文件：include/tl_constant_force.h**

**相关示例代码：04-示例\cpp\ex_constant_force.cpp**

> **⚠️ 实验性接口**：本节接口为实验性接口，接口与行为可能随版本调整，生产环境使用前请充分验证。

恒力驻留控制将「读力 → 滤波 → 导纳补偿 → 逆解 → servoJ 下发」的闭环放在 SDK 后台线程中持续运行，无时长上限，由 `close_constforce()` 或安全自动停止终止。

**运行前提**：机器人已上电、已运动到接触位，且六维力传感器正常连接。

**与伺服插值的互斥**：恒力控制与 5.2 节 `servo_movej` / `servo_movel` 均独占 7000 端口的 servoJ 会话，**不能同时使用**。需先 `close_servo_movej` / `close_servo_movel` 再 `open_constforce`；恒力运行中亦不得开启伺服插值（需先 `close_constforce`）。

### 5.3.1 恒力相关结构体

**ConstantForceParams（恒力驻留控制参数）**：

-   filter_alpha[6]：EMA 滤波系数 [Fx,Fy,Fz,Mx,My,Mz]，每维独立，范围 (0,1]，默认 `{0.15, 0.15, 0.3, 0.15, 0.15, 0.15}`。

-   deadband[6]：死区阈值 [Fx,Fy,Fz,Mx,My,Mz]（力 N / 力矩 N·m），小于该值置零。

-   desired_wrench[6]：初始期望六维力/力矩 [Fx,Fy,Fz,Mx,My,Mz]（N, N·m）= 重力补偿 + 目标接触力，以传感器/末端坐标系表达；运行中改力请用 `set_constforce_desired_wrench`。

-   admittance：导纳参数 `AdmittanceParams`（M/B/K/单步限幅/控制周期，SI 单位）。力控轴 `stiffness` 设为 0 可实现零稳态误差。

-   servo：伺服限幅 `ServoLimits`（`v` / `a` / `j` 速度/加速度/加加速度百分比，默认 100 / 100 / 50）。

-   sensor_loss_timeout_ms：传感器连续断连超时（ms），超过则自动停止（安全底线），默认 500；≤0 禁用自动停止。

**AdmittanceParams（导纳参数，六维对角形式）**：

-   mass[6]：惯性 M，须 > 0（线轴 kg，角轴 kg·m²），默认 `{8, 8, 8, 0.5, 0.5, 0.5}`。

-   damping[6]：阻尼 B，≥ 0（线轴 N/(m/s)，角轴 N·m/(rad/s)），默认 `{150, 150, 150, 2, 2, 2}`。

-   stiffness[6]：刚度 K，≥ 0（线轴 N/m），默认 `{80, 80, 80, 3, 3, 3}`；力控轴设 0。

-   max_delta[6]：单周期位姿增量限幅（线轴 m，姿态 rad），默认 0.5mm / 5mrad。

-   control_period：控制周期 dt（秒），须 > 0 且 ≤ 1.0，默认 0.01（100Hz）。

**ConstForceStatus（恒力控制运行时状态）**：

-   running：后台闭环是否运行中。

-   sensor_wrench[6]：最近一次原始六维力（滤波前）。

-   filtered_wrench[6]：最近一次滤波+死区后的六维力（喂给导纳）。

-   desired_wrench[6]：当前期望六维力/力矩。

-   target_pose[6]：当前目标位姿 [X,Y,Z,RX,RY,RZ]（mm, rad）。

-   last_result：结束原因（0=正常，-5=传感器断连自动停止，其他异常码）。

### 5.3.2 open_constforce - 开启恒力驻留控制

**方法**：Result open_constforce(SOCKETFD socketFd, SOCKETFD socket_servo, const std::vector<double>& base_pose, const ConstantForceParams& params = {}, ForceSensorCallback sensor_callback = {});

**功能描述**：异步开启恒力驻留控制，立即返回。后台线程持续运行：传感器读取 → EMA 滤波 → 死区 → 导纳补偿 → 工具系→基系旋转 → 逆解 → `set_servoJ_pos` 下发。

**参数**：

-   socketFd：TCP socket（6001），用于逆解与内置传感器读取；恒力运行期间勿在主线程并发调用该连接上的接口。

-   socket_servo：TCP socket（7000），用于 servoJ 下发。

-   base_pose：初始目标位姿 [X,Y,Z,RX,RY,RZ]（mm, rad），至少 6 个元素；后台闭环以此为基准，运行中可用 `set_constforce_target_pose` 实时更新。

-   params：恒力参数（含导纳配置与初始期望力），缺省值即可运行。

-   sensor_callback：六维力传感器读取回调，可省略。默认空 → 内置读取：经 socketFd 调 `get_sensor_6d_data` 取控制器端去皮分量；外置/自定义数据源时传入（回调在后台线程中同步调用，返回 true 时必须填充 wrench）。

**返回值**：

-   0：成功。

-   -3：参数错误（PARAM_ERR）。

-   -2：未连接（DISCONNECT）。

-   -4：已在运行（OPERATION_NOT_ALLOWED）。

> **@warning** 传感器回调闭包捕获的对象必须存活到 `close_constforce()` 返回之后才能销毁。

> **@warning** 导纳参数（M/B/K/单步限幅/控制周期）在 open 时一次性写入，运行中不支持修改；期望力运行中可用 `set_constforce_desired_wrench` 实时更新。

> **@warning** `open_constforce` 与 `close_constforce` 需串行调用（非线程安全）。

**使用示例**：
```cpp
    // 以「当前位姿 + 目标偏移」为基准开启恒力闭环
    tl::ConstantForceParams params;
    params.desired_wrench = {0.0, 0.0, -10.0, 0.0, 0.0, 0.0};   // 重力补偿 + 目标接触力
    params.admittance.stiffness = {80.0, 80.0, 0.0, 3.0, 3.0, 3.0}; // Z 轴力控（K=0）

    std::vector<double> base_pose = {400.0, 0.0, 300.0, 0.0, 3.1415926, 0.0};
    auto ret = tl::open_constforce(sock_6001, sock_7000, base_pose, params);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] open_constforce 失败，错误码: " << ret << std::endl;
    }
```

### 5.3.3 set_constforce_target_pose - 更新恒力控制目标位姿

**方法**：Result set_constforce_target_pose(const std::vector<double>& target_pose);

**功能描述**：实时更新恒力控制的目标位姿（运动接口）。后台闭环每周期读取最新目标位姿，下一周期即以新目标为基准做导纳补偿；主线程可据此实现直线移动、扫动等轨迹（轨迹平滑由调用方保证，大跨度跳变会直接反映到关节指令上）。

**参数**：

-   target_pose：新目标位姿 [X,Y,Z,RX,RY,RZ]（mm, rad），至少 6 个元素。

**返回值**：

-   0：成功。

-   -3：长度不足或含非有限值（PARAM_ERR）。

-   -4：恒力闭环未在运行（OPERATION_NOT_ALLOWED，如传感器断连超时自动停止后）。

**使用示例**：
```cpp
    std::vector<double> next_pose = {400.0, 20.0, 300.0, 0.0, 3.1415926, 0.0};
    auto ret = tl::set_constforce_target_pose(next_pose);
```

### 5.3.4 set_constforce_desired_wrench - 更新恒力控制期望力

**方法**：Result set_constforce_desired_wrench(const std::array<double, 6>& desired_wrench);

**功能描述**：实时更新恒力控制的期望力（力接口）。期望力即导纳控制的目标六维力（重力补偿 + 目标接触力），导纳每周期按「传感器力 − 期望力」求力误差。运行中调整立即改变稳态接触力，无需 `close`/`open` 重来——7000 端口伺服会话与导纳累计运动状态（接触位置）保持连续，不产生重新进给的冲击；适用于按压力分级加载/卸载、按工艺阶段切换目标力。

**参数**：

-   desired_wrench：期望六维力/力矩 [Fx,Fy,Fz,Mx,My,Mz]（N, N·m），以传感器/末端坐标系表达（与 open 时 `ConstantForceParams::desired_wrench` 同系），含重力补偿项——改变末端姿态后偏置需重算。

**返回值**：

-   0：成功。

-   -3：含非有限值（PARAM_ERR）。

-   -4：恒力闭环未在运行（OPERATION_NOT_ALLOWED）。

> **@warning** 期望力整组原子生效（六维同一周期切换）；调整量表现为力误差跳变，由导纳动力学平滑消化，大跨度调整建议由调用方分步逼近。

**使用示例**：
```cpp
    // 运行中把目标接触力下调一半（连续加载/卸载）
    std::array<double, 6> wrench = {0.0, 0.0, -5.0, 0.0, 0.0, 0.0};
    auto ret = tl::set_constforce_desired_wrench(wrench);
```

### 5.3.5 get_constforce_status - 查询恒力控制状态

**方法**：Result get_constforce_status(ConstForceStatus& status);

**功能描述**：查询恒力控制运行时状态（线程安全）。返回运行标志、当前设定值（target_pose / desired_wrench，由 open 与 set 接口即时写入）、原始/滤波后六维力与结束原因（后台闭环每控制周期更新）。未 open 时返回 SUCCESS 且 running=false；`close_constforce` 后各项保留最后一次值（running=false）。

**参数**：

-   status：输出参数，状态快照（见 5.3.1 节 `ConstForceStatus`）。

**返回值**：

-   0：成功。

**使用示例**：
```cpp
    tl::ConstForceStatus status;
    tl::get_constforce_status(status);
    std::cout << "运行中: " << status.running
              << "  当前接触力 Fz: " << status.filtered_wrench[2] << " N" << std::endl;
```

### 5.3.6 close_constforce - 关闭恒力控制

**方法**：Result close_constforce();

**功能描述**：关闭恒力控制并阻塞等待后台循环退出（幂等，可随时调用）。三种场景：

1.  后台循环运行中 → 置停止标志 → join → 返回结束原因。
2.  线程已自行退出（断连超时 / `open_servoJ` 失败）→ join 已退出线程 → 返回结束原因。
3.  未 open 过或已 close 过 → 无可清理内容，返回 SUCCESS。

**返回值**：

-   0：用户主动关闭，或无可清理内容。

-   -5：传感器断连超时自动停止（EXCEPTION）。

-   其他非 0：底层 `open_servoJ` 原始错误码。

> **@note** 必须调用本函数完成清理（join 后台线程）；不调用则后台线程泄漏，进程退出时 `std::terminate`。Python 同理，进程退出前需先 `close_constforce()`。

> **@warning** 禁止在传感器回调内调用本函数：回调运行于后台线程，此处 join 自身线程会抛出 `std::system_error` 并终止进程。回调中需要停止时请返回 false（计入断连计数，触发安全自动停止）。

**使用示例**：
```cpp
    tl::Result reason = tl::close_constforce();
```

# 六． 示例索引

`04-示例/cpp/` 下每个源文件都是可直接编译运行的独立程序，覆盖一类典型使用场景；下表列出各示例覆盖的接口与适用场景。编译运行方法与完整源码见 `04-示例/cpp/README.md`。

| 示例文件 | 覆盖接口 | 适用场景 |
|---|---|---|
| `ex_connect.cpp` | 连接控制器 → 获取 SDK 版本 → 断开 | 验证通信 |
| `ex_info_query.cpp` | 位置/运行状态/关节角/DH/电机与关节参数 | 读取机器人信息 |
| `ex_servo.cpp` | 伺服状态机：就绪→上电→运行→下电→停止，速度查询/设置 | 伺服状态与速度控制 |
| `ex_move_control.cpp` | `robot_movej` / `robot_movel` | 基础运动控制 |
| `ex_queue_motion.cpp` | 队列：开启→编排 MoveJ/MoveL→下发执行 | 预编排多段轨迹 |
| `ex_servoj.cpp` | `servoJ` 关节实时跟踪（7000 端口，10 ms 周期） | 实时关节控制 |
| `ex_servo_movej.cpp` | 250 Hz 插值关节空间伺服运动（实验性） | 平滑伺服运动 |
| `ex_servo_movel.cpp` | 250 Hz 插值笛卡尔直线伺服运动（实验性） | 平滑直线伺服 |
| `ex_digital_io.cpp` | 数字 IO 输出/输入读写、模式切换 | IO 控制 |
| `ex_interfer.cpp` | 干涉区判断（位置触发 / 工具触发） | 干涉区检测 |
| `ex_servo_csv.cpp` | CSV 周期同步速度伺服 | 周期同步速度控制 |
| `ex_servo_cst.cpp` | CST 周期同步扭矩伺服 | 周期同步扭矩控制 |
| `ex_inspire_claw.cpp` | 因时 EG2-4C2 Modbus RTU：开度/速度/抓力（0 闭合，1000 张开） | Modbus 夹爪控制 |
| `ex_omnipicker_claw.cpp` | OmniPicker Modbus RTU：位置/速度/力矩/加减速 + 触发与状态码 | Modbus 夹爪控制 |
| `ex_job_control.cpp` | 创建作业→插 MoveJ/L→列作业→运行 | 作业文件管理 |
| `ex_coord_tool.cpp` | 工具手参数、用户坐标系、坐标编号与当前坐标系设置 | 坐标系与工具管理 |
| `ex_coord_transform.cpp` | RPY↔四元数↔旋转矩阵、TR↔R、坐标系互转、正逆解 + servoJ | 坐标变换 |
| `ex_local_kinematics.cpp` | 本地正逆解：正解、逆解、6/7 轴 form、臂角 ψ、全解枚举 | 离线逐点逆解/规划 |
| `ex_user_coord_compare.cpp` | 同一坐标值在两个用户坐标系下各运动一次并对比 | 理解用户坐标系语义 |
| `ex_error_callback.cpp` | 错误/警告回调注册，用不可达点触发 | 异常处理与消息监听 |
| `ex_collision_detect.cpp` | 碰撞参数 get/set、碰撞后清错自动恢复 | 碰撞防护与恢复 |
| `ex_robot_state_callback.cpp` | 7000 端口状态订阅：ACS/MCS/关节速度/力矩与实测周期/帧率统计 | 实时状态订阅 |
| `ex_error_zero.cpp` | 清除错误、设置指定关节零位 | 错误恢复与零位标定 |
| `ex_global_position.cpp` | 设置/查询全局路点 | 全局路点管理 |
| `ex_tool_hand_number.cpp` | 设置/获取工具手编号 | 多工具手切换 |
| `ex_track_queue_drag.cpp` | 拖拽示教 + 轨迹记录/回放 | 示教复现 |
| `ex_log_download.cpp` | 下载控制器日志到本地 | 诊断/调试 |
| `ex_teach_control.cpp` | 切换示教模式 → 关节点动 | 手动操作与示教 |
| `ex_teleop_f710_servoj.cpp` | F710 手柄遥操作（SDL2），250 Hz 笛卡尔速度积分 | 手柄实时遥操作 |
| `ex_tool_coord_move.cpp` | 工具坐标系下增量点动（servoJ + 逆解） | 工具坐标定向运动 |
| `ex_admittance_control.cpp` | 力传感器 → 导纳补偿 → 伺服运动 | 柔顺/力控交互 |
| `ex_constant_force.cpp` | 恒力驻留控制（实验性） | 恒力接触 |
| `ex_massage.cpp` | 恒力按摩控制（直接力控，实验性） | 力控移动 |
| `ex_six_axis_force.cpp` | 六维力传感器通讯参数设置与数据读取 | 力传感器数据 |
| `ex_six_axis_force_drag.cpp` | 六维力拖动示教：设参启用拖拽，实时读力，超时/结束自动退出 | 力控拖动示教 |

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

**服务热线：18090080872**

四川天链机器人股份有限公司

地址：四川省绵阳高新区火炬西街南段10号

http://www.tlibot.com

E-mail:TLIBOT@163.com

本产品的额定功率、规格、外部尺寸等

如需改良而进行变更，恕不另行通告。

技术数据和插图仅作为供货参考，保留更改权利。
