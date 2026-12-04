# TL SDK Python 绑定类型存根（自动生成，勿手改）
from typing import Any, ClassVar, Iterator, List, Tuple, Callable, Optional, overload, Union

# ---- 连接 / 伺服 / 状态 / 运动 / 坐标 / 工具 / 传感器 ----
def set_log_level(level: LogLevel) -> None:
    """
    @brief 设置日志级别
    @param level 日志级别（LogLevel 枚举）
    """
def get_library_version() -> str:
    """
    @brief 获取 SDK 库版本信息（包含 SDK 版本 + Base 版本）
    @return 版本信息字符串，格式 "<sdk版本>(Base:<base版本>)"
    """
def set_connect_timeout_seconds(timeoutSeconds: int) -> Result:
    """
    @brief 设置连接超时时间，连接超过限制时间后直接返回错误
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def connect_robot(ip: str, port: str) -> int:
    """
    @brief 连接控制器
    @param ip 控制器ip,"192.168.1.13"
    @param port 端口号,"6001"
    @use 此函数是同步方式连接，因此函数会阻塞，直到返回连接结果。
    @return -1-失败
    """
def connect_robot_udp(ip: str, port: str) -> int:
    """
    @brief 连接控制器 （7000 伺服端口）
    @param ip 控制器ip,"192.168.1.13"
    @param port 端口号,"7000"
    @return 成功返回 socket 句柄；失败返回 -1
    """
def disconnect_robot(socketFd: int) -> Result:
    """
    @brief 断开控制器
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_connection_status(socketFd: int) -> Result:
    """
    @brief 获得控制器连接状态
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_reconnect(socketFd: int, reconnect: bool) -> Result:
    """
    @brief 设置是否打开断开后自动重连功能 默认关闭
    @param reconnect true 打开
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_receive_error_or_warnning_message_callback(socketFd: int, function: Callable[..., object]) -> Result:
    """
    @brief 设置接收错误或警告信息的回调函数。
    @param function
    指向回调函数的指针。该回调函数在接收到错误或警告信息时被调用。
    @note 回调函数由用户实现，用于处理接收到的错误信息。
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_controller_ip(socketFd: int, name: str, address: str, gateway: str, dns: str) -> Result:
    """
    @brief 配置控制器有线网口 IP
    @param name 配置名
    @param address ip地址
    @param gateway 网关
    @param dns DNS
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_controller_network_config(socketFd: int, name: str, ip: str, gateway: str, dns: str) -> Result:
    """
    @brief 设置控制器网络配置
    @param name 要修改的网络接口名称
    @param ip 新的 IP 地址
    @param gateway 网关地址，传空字符串表示不配置网关
    @param dns DNS 服务器地址，传空字符串表示不配置 DNS
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def restore_network_factory_settings(socketFd: int) -> Result:
    """
    @brief 恢复网络出厂设置（IP 恢复为 192.168.1.13，网关 192.168.1.1，DNS 置空）
    @warning
    高危配置操作：会立即重置控制器网络参数并导致断连，执行后需重新配置网络才能连接
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_controller_network_config(socketFd: int) -> Tuple:
    """
    @brief 获取控制器当前的网络配置信息
    @param name 输出：网络接口名称
    @param address 输出：IP 地址
    @param gateway 输出：网关地址
    @param dns 输出：DNS 地址
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_controller_id(socketFd: int) -> Tuple:
    """
    @brief 获取控制器序列号 ID
    @param id 输出：控制器序列号 ID 字符串
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def clear_error(socketFd: int) -> Result:
    """
    @brief 伺服清错
    @note
    出错前如果时伺服运行状态，清错后需要手动进行下电操作，释放控制器的占用状态才可以继续上电（清错后不能直接上电，先下电再上电）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def set_servo_state(socketFd: int, state: int) -> Result: ...
@overload
def set_servo_state(socketFd: int, state: ServoState) -> Result:
    """
    @brief 设置伺服状态（枚举重载）
    @param state ServoState::STOP（停止）/ ServoState::READY（就绪）
    @note 推荐使用本枚举重载版本，避免魔法数字
    @warning 设置伺服就绪应该先确保系统没有错误 clear_servo_error(SOCKETFD
    socketFd)
    该函数只有伺服状态为0（停止状态）或1（就绪状态）时调用生效，伺服状态为2（报警状态）或3（运行状态）时不能直接设置伺服状态
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def get_servo_state(socketFd: int, status: int) -> Tuple: ...
@overload
def get_servo_state(socketFd: int, status: ServoState) -> Tuple:
    """
    @brief 获取伺服状态（枚举重载）
    @param status 输出：ServoState::STOP / READY / ALARM / RUNNING
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_servo_poweron(socketFd: int) -> Result:
    """
    @brief 机器人上电
    @attention 调用该函数之前需要先调用set_servo_state(SOCKETFD
    socketFd,1)将伺服设置为1（就绪状态） ,机器人上电成功后调用
    get_servo_state(SOCKETFD socketFd)为3伺服运行状态
    @return 机器人当前伺服状态servoStatus
    该函数只有伺服状态为1（就绪状态）时调用生效
    """
def set_servo_poweroff(socketFd: int) -> Result:
    """
    @brief 机器人下电
    @attention 机器人下电成功后调用 get_servo_state(SOCKETFD
    socketFd)为1伺服就绪状态
    @return 机器人当前伺服状态servoStatus
    该函数只有伺服状态为3（运行状态）时调用生效
    """
def get_robot_state(socketFd: int, param: RobotState) -> Result:
    """
    @brief 7000端口查询状态
    需要连接7000端口
      SOCKETFD fd7000 = connect_robot("192.168.1.13","7000");

    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
     未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
     操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def get_robot_running_state(socketFd: int, status: int) -> Tuple: ...
@overload
def get_robot_running_state(socketFd: int, status: RunState) -> Tuple:
    """
    @brief 获取程序运行状态（枚举重载）
    @param status 输出：RunState::STOP（停止）/ RunState::PAUSE（暂停）/
    RunState::RUNNING（运行）
    @attention 队列运动全部执行完后状态为暂停（PAUSE），需调用
    queue_motion_set_status(false) 关闭队列模式后状态才变为停止（STOP）
    @note 控制器为事件循环异步处理，下发指令（如关闭队列模式）后立即查询本接口，
          有几率读到尚未更新的旧状态，建议查询前延时 200ms 再获取
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_robot_dh_param(socketFd: int, param: RobotDHParam) -> Result:
    """
    @brief 设置当前机器人DH参数
    @param param 结构体参数（标准 DH 参数：alpha[7]/a[7]/theta[7]/d[7] +
    eulerAngle/mountingAngle；设置时按控制器实际轴数发送对应项数）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def restore_default_param_DH(socketFd: int, robotNum: int) -> Result:
    """
    @brief 恢复机械臂默认DH参数
    @param robotNum 机器人编号，0
    为默认（单机器人模式）；多机器人模式下为机器人序号
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_robot_dh_param(socketFd: int, param: RobotDHParam) -> Result:
    """
    @brief 获取当前机器人DH参数
    @param param 结构体参数（标准 DH 参数：alpha[7]/a[7]/theta[7]/d[7] +
    eulerAngle/mountingAngle；6 轴机型第 7 项不使用；读取失败时不改写出参）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_collision_detection_param(socketFd: int, param: CollisionPara) -> Result:
    """
    @brief 查询碰撞防护等级
    @param param 接收获取结果
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_collision(socketFd: int, param: CollisionSafeParam) -> Result:
    """
    @brief 获取碰撞安全参数（24.03+ 固件，CollisionSafeParam 版本）
    @param param 输出：碰撞安全参数（结构体 CollisionSafeParam 详见 tl_types.h）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_collision(socketFd: int, param: CollisionSafeParam) -> Result:
    """
    @brief 设置碰撞安全参数（24.03+ 固件，CollisionSafeParam 版本）
    @param param 碰撞安全参数（结构体 CollisionSafeParam 详见 tl_types.h）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_current_teach_sensitivity(socketFd: int, sensitivity: VectorDouble) -> Result:
    """
    @brief 获取电流环拖动示教灵敏度
    @param sensitivity
    输出参数，用于接收各关节电流环拖动示教灵敏度参数的向量，按实际轴数排列（6轴为
    J1-J6，7轴为 J1-J7）
    @return Result 操作结果，SUCCESS表示成功，其他值表示失败
    """
def query_joint_software_version(socketFd: int, axisNum: int) -> Tuple:
    """
    @brief 查询指定关节（轴）的软件版本号 (SDO 0x100A)
    @param[out] version 输出参数，用于接收查询到的软件版本号字符串
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_joint_position(socketFd: int, axisNum: int, pos: VectorDouble) -> Result:
    """
    @brief 获取指定关节在基坐标系中的位置
    @param axisNum 指定查询的关节（1~N，N 为机器人轴数）
    @param pos 输出：指定关节位置（容器长度 7）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_axis_sdo(socketFd: int, axisNum: int, index: int, subindex: int, size: int) -> Tuple:
    """
    @brief 读取轴的 SDO 值
    @param axisNum 轴号
    @param index 对象字典索引
    @param subindex 子索引
    @param size 数据大小（8 / 16 / 32 位）
    @param value 输出：读取到的数值
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def get_robot_type(socketFd: int, type: int) -> Tuple: ...
@overload
def get_robot_type(socketFd: int, type: RobotType) -> Tuple:
    """
    @brief 获取机器人类型（枚举重载）
    @param type 输出：机器人类型 RobotType 枚举
     - RobotType::SIX_AXIS_SERIAL 六轴串联多关节
     - RobotType::FOUR_AXIS_SCARA 四轴 SCARA
     - RobotType::FOUR_AXIS_PALLETIZING 四轴码垛
     - RobotType::FOUR_AXIS_SERIAL 四轴串联多关节
     - RobotType::SINGLE_AXIS 单轴
     - RobotType::FIVE_AXIS_SERIAL 五轴串联多关节
     - RobotType::SIX_AXIS_COLLABORATIVE 六轴协作
     - RobotType::TWO_AXIS_SCARA 二轴 SCARA
     - RobotType::THREE_AXIS_SCARA 三轴 SCARA
     - RobotType::THREE_AXIS_CARTESIAN 三轴直角
     - RobotType::THREE_AXIS_SPECIAL 三轴异形
     - RobotType::SEVEN_AXIS_SERIAL 七轴串联多关节
     - RobotType::SCARA_SPECIAL_1 SCARA 异形一
     - RobotType::FOUR_AXIS_PALLETIZING_LEAD 四轴码垛丝杆
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_robot_switch(socketFd: int, robot: int) -> Tuple:
    """
    @brief 获取当前机器人编号（多机器人模式下用于区分机器人）
    @param robot 输出：当前机器人编号（多机器人模式下的机器人序号）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_robot_joint_param(socketFd: int, id: int, param: RobotJointParam) -> Result:
    """
    @brief 设置当前机器人指定关节参数
    @param id 关节编号，取值范围 [1,6]（6轴，对应 J1~J6）；7轴为 [1,7]（对应
    J1~J7）
    @param param 关节参数（结构体）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_robot_joint_param(socketFd: int, id: int, param: RobotJointParam) -> Result:
    """
    @brief 获取指定关节参数
    @param id 关节编号，取值范围 [1,6]（6轴，对应 J1~J6）；7轴为 [1,7]（对应
    J1~J7）
    @param param 输出：关节参数（结构体）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_cartesian_params(socketFd: int, param: CartesianParam) -> Result:
    """
    @brief 获取笛卡尔空间参数
    @param param 输出：用于接收笛卡尔空间运动参数的结构体
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_cartesian_params(socketFd: int, param: CartesianParam) -> Result:
    """
    @brief 设置笛卡尔空间参数
    @param param
    笛卡尔空间运动参数结构体（最大线速度/线加速度/线减速度/角速度等，详见
    CartesianParam）
    @warning
    危险操作：错误的参数限制可能导致轨迹规划异常或运动超限，确认参数来源后再调用
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def robot_state_callback(socketFd: int, function: Callable[..., object]) -> Result:
    """
    @brief 7000端口状态返回的回调函数
    需要连接7000端口
      SOCKETFD fd7000 = connect_robot("192.168.1.13","7000");

    @note 回调收到的字符串为控制器原始状态帧（JSON），SDK 不解析、不判空；帧内
    字段由 get_robot_state 的查询开关决定
    @note 回调在控制器接收线程中执行，函数内只做轻量处理，禁止耗时操作与抛异常
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
     未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED 操作不允许；
     -5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def robot_movej(socketFd: int, moveCmd: MoveCmd) -> Result:
    """
    @brief 关节运动（MoveJ，关节空间插补）
    @param moveCmd 运动指令结构体（字段说明详见 MoveCmd）
    @param moveCmd.velocity 速度：**速度百分比**，范围 (1,100]，单位 %
    @param moveCmd.acc 加速度，范围 (1,100]，单位 %
    @param moveCmd.dec 减速度，范围 (1,100]，单位 %
    @param moveCmd.coord 坐标系（0 关节 / 1 直角 / 2 工具 / 3 用户）
    @param moveCmd.targetPosValue 目标点位数组，n 个轴就赋值前 n 位，其余置 0
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    @attention 传递关节角时，超出 [-180°, 180°] 的数值会被截断到
    ±180°；直角坐标（工具/用户坐标系）不受此限制
    @note 与 robot_movel 的速度单位不同：本接口的 velocity 为百分比，
    robot_movel 的 velocity 为末端线速度 mm/s，勿混用
    """
def robot_movel(socketFd: int, moveCmd: MoveCmd) -> Result:
    """
    @brief 直线运动（MoveL，笛卡尔空间直线插补）
    @param moveCmd 运动指令结构体（字段说明详见 MoveCmd）
    @param moveCmd.velocity 速度：**末端线速度**，范围 (1,1000]，单位 mm/s
    @param moveCmd.acc 加速度，范围 (1,100]，单位 %
    @param moveCmd.dec 减速度，范围 (1,100]，单位 %
    @param moveCmd.coord 坐标系（0 关节 / 1 直角 / 2 工具 / 3 用户）
    @param moveCmd.targetPosValue 目标点位数组，n 个轴就赋值前 n 位，其余置 0
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    @note 与 robot_movej 的速度单位不同：本接口的 velocity 为 mm/s，
    robot_movej 的 velocity 为速度百分比 %
    """
def set_speed(socketFd: int, speed: int) -> Result:
    """
    @brief 设置当前模式的速度（旧版兼容：类型=0 速度档位, segment/micro_dot 默认
    0）
    @param speed 速度百分比, 0<speed≤100（仅 type=0 生效）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT 超时
    """
def get_speed(socketFd: int, speed: int) -> Tuple:
    """
    @brief 获得当前模式的速度（旧版兼容：输出 int speed）
    @param speed 速度百分比, 0<speed≤100
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT 超时
    """
@overload
def set_current_mode(socketFd: int, mode: int) -> Result: ...
@overload
def set_current_mode(socketFd: int, mode: RobotMode) -> Result:
    """
    @brief 设置机器人当前模式（枚举重载）
    @param mode RobotMode::TEACH（示教）/ RobotMode::REMOTE（远程）/
    RobotMode::RUN（运行）
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def get_current_mode(socketFd: int, mode: int) -> Tuple: ...
@overload
def get_current_mode(socketFd: int, mode: RobotMode) -> Tuple:
    """
    @brief 获取机器人当前模式（枚举重载）
    @param mode 输出：RobotMode::TEACH（示教）/ RobotMode::REMOTE（远程）/
    RobotMode::RUN（运行）
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def get_current_position(socketFd: int, coord: int, pos: VectorDouble) -> Result: ...
@overload
def get_current_position(socketFd: int, coord: Coord, pos: VectorDouble) -> Result:
    """
    @brief 获取机器人当前位置（枚举坐标系重载）
    @param coord 坐标系 Coord::JOINT / Coord::BASE / Coord::TOOL / Coord::USER
    @param pos 出参 存储返回结果点位的容器
    @note 单位约定：Coord::JOINT 返回关节角（度）；Coord::BASE / Coord::TOOL /
    Coord::USER 返回 [X,Y,Z,RX,RY,RZ]（mm,
    rad），姿态角统一为弧度，与运动指令的弧度契约一致
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def get_current_coord(socketFd: int, coord: int) -> Tuple: ...
@overload
def get_current_coord(socketFd: int, coord: Coord) -> Tuple:
    """
    @brief 获取机器人当前坐标系（枚举重载）
    @param coord 出参 坐标系 Coord::JOINT / Coord::BASE / Coord::TOOL /
    Coord::USER
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def set_current_coord(socketFd: int, coord: int) -> Result: ...
@overload
def set_current_coord(socketFd: int, coord: Coord) -> Result:
    """
    @brief 设置机器人当前坐标系（枚举重载）
    @param coord 坐标系 Coord::JOINT / Coord::BASE / Coord::TOOL / Coord::USER
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_global_position(socketFd: int, posName: str, pos: VectorDouble) -> Result:
    """
    @brief 查询全局GP点位
    @param posName 全局位置名 例如 "GP0001"
    @param pos 全局点位数组 长度14
    前7位为点位的坐标、姿态等信息，后7位为机器人位置
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_global_position(socketFd: int, posName: str, pos: VectorDouble) -> Result:
    """
    @brief 设置全局GP点位
    @param posName 需要修改全局位置名 例如 "GP0001"
    @param pos[14] [0]坐标系 0：关节 1：基坐标 2：工具 3：用户  [1]:0 角度制
    1弧度制 [2]形态 [3]工具手坐标序号 [4]用户坐标序号 [5][6] 备用 [7-13] 点位信息
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def robot_start_jogging(socketFd: int, axis: int, dir: bool) -> Result:
    """
    @brief 开始点动
    @param axis 轴号
    @param dir 方向
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def robot_stop_jogging(socketFd: int, axis: int) -> Result:
    """
    @brief 停止点动
    @param axis 轴号
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_current_teach_sensitivity(socketFd: int, sensitivity: VectorDouble) -> Result:
    """
    @brief 设置电流环拖动示教灵敏度
    @param sensitivity
    包含各关节电流环拖动示教灵敏度参数的向量，按实际轴数排列（6轴为 J1-J6，7轴为
    J1-J7），范围应在0-3之间
    @return Result 操作结果，SUCCESS表示成功，其他值表示失败
    """
@overload
def set_darg_mode(socketFd: int, mode: int) -> Result: ...
@overload
def set_darg_mode(socketFd: int, mode: DragMode) -> Result:
    """
    @brief 设置拖拽示教的拖拽方式（枚举重载）
    @param mode DragMode::NONE（无，关闭拖拽）/ DragMode::TORQUE（力矩模式）/
    DragMode::POSITION（位置模式）
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def set_teach_type(socketFd: int, type: int) -> Result: ...
@overload
def set_teach_type(socketFd: int, type: TeachType) -> Result:
    """
    @brief 设置示教模式类型（枚举重载）
    @param type TeachType::JOG（点动）/ TeachType::DRAG（拖拽）
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def get_teach_type(socketFd: int, type: int) -> Tuple: ...
@overload
def get_teach_type(socketFd: int, type: TeachType) -> Tuple:
    """
    @brief 获取示教模式类型（枚举重载）
    @param type 输出：TeachType::JOG（点动）/ TeachType::DRAG（拖拽）
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def robot_go_home(socketFd: int) -> Result:
    """
    @brief 回到设定的零点
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def robot_go_to_reset_position(socketFd: int) -> Result:
    """
    @brief 回到控制器预设的复位点
    @note 若控制器未配置复位点，接口可能返回错误码
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_quat2rpy(socketFd: int, quat_vector: VectorDouble, rpy_res: VectorDouble) -> Result:
    """
    @brief 四元数转欧拉角（由控制器计算）
    @param quat_vector 输入：四元数向量，4 元素 [w, x, y, z]（w
    在首位；须为单位四元数）
    @param rpy_res 输出：欧拉角向量，3 元素 [rx, ry, rz]（弧度）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_rpy2quat(socketFd: int, rpy_vector: VectorDouble, quat_res: VectorDouble) -> Result:
    """
    @brief 欧拉角转四元数（由控制器计算）
    @param rpy_vector 输入：欧拉角向量，3 元素 [rx, ry, rz]（弧度）
    @param quat_res 输出：四元数向量，4 元素 [w, x, y, z]（w 在首位）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_r2tr(socketFd: int, r_matrix: VectorDouble, tr_res: VectorDouble) -> Result:
    """
    @brief 旋转矩阵转位姿
    @param r_matrix 被转换的旋转矩阵，vector长度 = 9（行主序）
    @param tr_res 接收位姿矩阵结果，vector长度 = 16（行主序）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_rpy2r(socketFd: int, rpy_vector: VectorDouble, r_res: VectorDouble) -> Result:
    """
    @brief 欧拉角转旋转矩阵（由控制器计算）
    @param rpy_vector 输入：欧拉角向量，3 元素 [rx, ry, rz]（弧度）
    @param r_res 输出：旋转矩阵 9 元素，行主序
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_tr2r(socketFd: int, tr_matrix: VectorDouble, r_res: VectorDouble) -> Result:
    """
    @brief 位姿转旋转矩阵
    @param tr_matrix 被转换的位姿矩阵，vector长度 = 16（行主序）
    @param r_res 接收旋转矩阵结果，vector长度 = 9（行主序）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_tool_hand_number(socketFd: int, toolNum: int) -> Tuple:
    """
    @brief 获取当前使用的工具手编号
    @param toolNum 工具手编号
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_tool_hand_number(socketFd: int, toolNum: int) -> Result:
    """
    @brief 设置工具手编号
    @param toolNum 工具手编号
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_tool_hand_param(socketFd: int, toolNum: int, param: ToolParam) -> Result:
    """
    @brief 设置工具手参数
    @param toolNum 工具手编号
    @param param 要修改的参数 长度6 X轴偏移量 Y轴偏移量 Z轴偏移量 绕A轴旋转量
    绕B轴旋转量 绕C轴旋转量
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_tool_hand_param(socketFd: int, toolNum: int, param: ToolParam) -> Result:
    """
    @brief 获取当前工具手参数
    @param toolNum 工具手编号
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_tool_coordinate_range(socketFd: int, tool_number: int, range_param: ToolCoordinateRange) -> Result:
    """
    @brief 获取工具坐标范围参数
    @param tool_number 工具编号
    @param[out] range_param 工具坐标范围参数结构体
    @return Result 操作结果
    """
def set_tool_coordinate_range(socketFd: int, tool_number: int, range_param: ToolCoordinateRange) -> Result:
    """
    @brief 设置工具坐标范围参数
    @param tool_number 工具编号
    @param range_param 工具坐标范围参数结构体
    @return Result 操作结果
    """
def set_user_coord_number(socketFd: int, userNum: int) -> Result:
    """
    @brief 设置用户坐标编号
    @param userNum 用户坐标编号
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def set_user_coordinate_data(socketFd: int, userNum: int, pos: VectorDouble) -> Result: ...
@overload
def set_user_coordinate_data(socketFd: int, userNum: int, param: UserCoordParam) -> Result:
    """
    @brief 标定用户坐标（新版：UserCoordParam 结构体，含类型/联动）
    @param userNum 用户坐标编号
    @param param 用户坐标参数结构体
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_default_cartesian_params(socketFd: int) -> Result:
    """
    @brief 设置笛卡尔参数为默认值
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def calculate_user_coordinate(socketFd: int, userNumber: int) -> Result:
    """
    @brief 计算坐标
    @param userNumber 用户坐标编号
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def calibration_oxy(socketFd: int, userNum: int, xyo: str) -> Result:
    """
    @brief 标定OXY
    @param userNum 用户坐标编号
    @param xyo 值 'X' 'Y' 'O'
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def calibration_oxy_robot(socketFd: int, robotNum: int, userNum: int, xyo: str) -> Result:
    """
    @brief 标定OXY（指定机器人编号）
    @param robotNum 机器人编号（多机器人模式下用于区分机器人）
    @param userNum 用户坐标编号
    @param xyo 值 'X' 'Y' 'O'
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def get_origin_coord_to_target_coord(socketFd: int, originCoord: int, originPos: VectorDouble, targetCoord: int, targetPos: VectorDouble, form: Optional[object] = None, reference_pos: Optional[object] = None) -> Any: ...
@overload
def get_origin_coord_to_target_coord(socketFd: int, originCoord: Coord, originPos: VectorDouble, targetCoord: Coord, targetPos: VectorDouble, form: Optional[object] = None, reference_pos: Optional[object] = None) -> Any:
    """
    @brief 原坐标值转换为其他坐标值（枚举坐标系，无 convert_state 简化版）
    @param originCoord 原坐标系 Coord::JOINT / Coord::BASE / Coord::TOOL /
    Coord::USER
    @param originPos 要进行转换的坐标值 [0,1,2,3,4,5,6]
    @param targetCoord 目标坐标系 Coord::JOINT / Coord::BASE / Coord::TOOL /
    Coord::USER
    @param targetPos 转换后的坐标值（点位数组）
    @param form 形态（默认 0，与控制器协议对齐）
    @param reference_pos 参考点（默认空）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常（含逆解失败，如奇异点/不可达）；-6=TIMEOUT 超时
    @note 逆解结果反映在返回值，调用方只需检查返回值。
    @note 推荐使用枚举重载（Coord::JOINT / Coord::BASE / Coord::TOOL /
    Coord::USER），避免魔法数字
    @note 工具坐标系（TOOL）转换语义与控制器一致（SDK 不做本地变换）；
          需要"以当前 TCP 为原点"的工具坐标系位姿互转，请使用
    get_forward_kinematics / get_inverse_kinematics / convert_cartesian_coord。
    """
def get_forward_kinematics(socketFd: int, frame: Coord, joints: VectorDouble, pose: VectorDouble) -> Result:
    """
    @brief 正运动学解算：关节角 → 指定坐标系下的 TCP 位姿
    @param frame 输出位姿所在坐标系 Coord::BASE / Coord::TOOL /
    Coord::USER（不支持 Coord::JOINT，传入返回 PARAM_ERR）
    @param joints 输入关节角，6 或 7 元素（度制；7 元素时第 7 位为外部轴，6
    轴机器人补 0；6 元素视为无外部轴）
    @param pose 输出位姿，7 元素 [x, y, z, rx, ry, rz]（位移 mm + 姿态弧度，第 7
    位为外部轴透传）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    @note BASE/USER 由控制器解算；TOOL 由 SDK
    在基坐标系结果上做工具坐标系变换（工具原点即 TCP， 工具坐标系位姿 = 当前 TCP
    位姿）。TCP 在自身工具坐标系下恒为原点位姿，属数学上正确的语义。
    @warning TOOL 输出锚定调用时刻的当前 TCP
    位姿，仅适用于机械臂静止或对锚定时刻不敏感的场景。
    """
def get_inverse_kinematics(socketFd: int, frame: Coord, pose: VectorDouble, joints: VectorDouble, form: Optional[object] = None, reference_pos: Optional[object] = None) -> Any:
    """
    @brief 逆运动学解算：指定坐标系下的目标位姿 → 关节角
    @param frame 输入位姿所在坐标系 Coord::BASE / Coord::TOOL /
    Coord::USER（不支持 Coord::JOINT，传入返回 PARAM_ERR）
    @param pose 输入位姿，6 或 7 元素（位移 mm + 姿态弧度；7 元素时第 7
    位为外部轴透传，6 元素视为无外部轴）
    @param joints 输出关节角，7 元素（度制）
    @param form 形态
    @param reference_pos 参考点（逆解优先选择离参考点最近的形态）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-5=EXCEPTION
    异常（含逆解失败，如奇异点/不可达）；-6=TIMEOUT 超时
    @note BASE/USER 由控制器解算；TOOL 输入位姿锚定在调用时刻的当前工具坐标系
          （工具系随机械臂运动，SDK 取当前 TCP
    位姿构造工具系变换后交控制器逆解）。
    @note 逆解结果反映在返回值：无论固件以错误码还是 convert_state 标记逆解失败，
          本接口统一返回非 SUCCESS（含逆解失败折叠为
    EXCEPTION），调用方只需检查返回值； 逆解失败时 joints 输出被清空，成功时为 7
    元素。
    @warning TOOL 输入位姿锚定调用时刻的当前 TCP
    位姿，仅适用于机械臂静止或对锚定时刻不敏感的场景。
    """
def convert_cartesian_coord(socketFd: int, from_coord: Coord, pos: VectorDouble, to: Coord, out: VectorDouble) -> Result:
    """
    @brief 笛卡尔坐标系间转换：基坐标/工具坐标/用户坐标位姿互转（不经关节解算）
    @param from 输入位姿所在坐标系 Coord::BASE / Coord::TOOL /
    Coord::USER（不支持 Coord::JOINT，传入返回 PARAM_ERR）
    @param pos 输入位姿，6 或 7 元素 [x, y, z, rx, ry, rz]（位移 mm + 姿态弧度；7
    元素时第 7 位为外部轴透传，6 元素视为无外部轴）
    @param to 输出位姿所在坐标系 Coord::BASE / Coord::TOOL / Coord::USER（不支持
    Coord::JOINT，传入返回 PARAM_ERR）
    @param out 输出位姿，7 元素（位移 mm + 姿态弧度，第 7 位为外部轴透传）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    @note TOOL 参与的转换由 SDK 本地经基坐标系枢纽完成（工具坐标系位姿 = 当前 TCP
    位姿，锚定调用时刻）； BASE / USER
    间转换由控制器解算。同坐标系输入原样返回并补齐为 7 元素（第 7 位外部轴补
    0）。
    @warning TOOL 参与的转换锚定调用时刻的当前 TCP
    位姿，仅适用于机械臂静止或对锚定时刻不敏感的场景。
    """
def get_pos_reachable(socketFd: int, pos: VectorDouble, movetype: str, result: bool) -> Tuple:
    """
    @brief 检测目标点位是否可达
    @param socketFd 控制端口 socket 句柄
    @param pos 目标点位坐标数据，vector 长度 14
           [0] 坐标系 0：关节 1：直角 2：工具 3：用户
           [1] 0：角度制 1：弧度制
           [2] 形态
           [3] 工具手坐标序号
           [4] 用户坐标序号
           [5][6] 备用
           [7-13] 点位信息
    @param movetype 移动方式 "MOVJ" 或 "MOVL"
    @param result 输出：点位是否可达（true=可达）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_four_point(socketFd: int, result: VectorDouble) -> Result:
    """
    @brief 查询四点标定结果
    @param result 输出：四点标定结果（查询到的标记点数据）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_user_coord_number(socketFd: int, userNum: int) -> Tuple:
    """
    @brief 获取当前使用的用户坐标编号
    @param userNum 输出：当前使用的用户坐标编号
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def get_user_coord_para(socketFd: int, userNum: int, pos: VectorDouble) -> Result: ...
@overload
def get_user_coord_para(socketFd: int, userNum: int, param: UserCoordParam) -> Result:
    """
    @brief 查询用户坐标参数（新版：UserCoordParam 结构体，含类型/联动）
    @param userNum 用户坐标编号
    @param param 输出：用户坐标参数结构体
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
def set_user_coord_para(socketFd: int, userNum: int, param: UserCoordParam) -> Result:
    """
    @brief 设置用户坐标参数（新版：UserCoordParam 结构体）
    @param userNum 用户坐标编号
    @param param 用户坐标参数结构体
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
def set_global_string(socketFd: int, varName: str, varValue: str) -> Result:
    """
    @brief 设置字符串全局变量
    @param varName 变量名，如 "GS001"
    @param varValue 字符串变量值
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
def get_global_string(socketFd: int, varName: str, value: str) -> Tuple:
    """
    @brief 查询字符串全局变量
    @param varName 变量名，如 "GS001"
    @param value 输出：变量值
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
def set_axis_zero_position(socketFd: int, axis: int) -> Result:
    """
    @brief 设置本体轴零点位置
    @param axis 轴号（0=全部轴，1-7=指定轴）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
def set_zero_pos_deviation(socketFd: int, axis: int, shift: float) -> Result:
    """
    @brief 设置零点偏移
    @param axis 轴号 (1-7)
    @param shift 偏移量 (-360° < shift < 360°)
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
def get_single_cycle(socketFd: int, single_cycle: VectorInt) -> Result:
    """
    @brief 获取编码器单圈值
    @param single_cycle 输出：单圈值数组，长度7
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
@overload
def tool_hand_2_or_20_point_calibrate(socketFd: int, point: int, toolNum: int, calibrationType: int) -> Result: ...
@overload
def tool_hand_2_or_20_point_calibrate(socketFd: int, point: int, toolNum: int, calibrationType: CalibrationType) -> Result:
    """
    @brief 记录工具手标定点（CalibrationType 枚举重载）
    @param point 标定点下标 0-19
    @param toolNum 工具手编号 1-999
    @param calibrationType CalibrationType::POINT_2 / POINT_12 / POINT_15 /
    POINT_20 / POINT_21
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
@overload
def tool_hand_2_or_20_point_calibrate_caculate(socketFd: int, toolNum: int, calibrationType: int, noCalZero: bool = False) -> Result: ...
@overload
def tool_hand_2_or_20_point_calibrate_caculate(socketFd: int, toolNum: int, calibrationType: CalibrationType, noCalZero: bool = False) -> Result:
    """
    @brief 计算工具手标定结果（CalibrationType 枚举重载）
    @param toolNum 工具手编号 1-999
    @param calibrationType CalibrationType::POINT_2 / POINT_12 / POINT_15 /
    POINT_20 / POINT_21
    @param noCalZero true=不校准零点 false=校准零点
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
@overload
def tool_hand_2_or_20_point_calibrate_clear(socketFd: int, point: int, toolNum: int, calibrationType: int) -> Result: ...
@overload
def tool_hand_2_or_20_point_calibrate_clear(socketFd: int, point: int, toolNum: int, calibrationType: CalibrationType) -> Result:
    """
    @brief 清除工具手标定点状态（CalibrationType 枚举重载）
    @param point 标定点下标 0-19（20=全部清除）
    @param toolNum 工具手编号 1-999
    @param calibrationType CalibrationType::POINT_2 / POINT_12 / POINT_15 /
    POINT_20 / POINT_21
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
@overload
def tool_hand_7_point_calibrate(socketFd: int, point: int, toolNum: int, calibrationType: int = 7) -> Result: ...
@overload
def tool_hand_7_point_calibrate(socketFd: int, point: int, toolNum: int, calibrationType: CalibrationType) -> Result:
    """
    @brief 记录工具手 4/6/7 点标定点（CalibrationType 枚举重载）
    @param point 标定点下标 0-6
    @param toolNum 工具手编号 1-999
    @param calibrationType CalibrationType::POINT_6 / CalibrationType::POINT_7
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
@overload
def tool_hand_7_point_calibrate_caculate(socketFd: int, toolNum: int, calibrationType: int = 7) -> Result: ...
@overload
def tool_hand_7_point_calibrate_caculate(socketFd: int, toolNum: int, calibrationType: CalibrationType) -> Result:
    """
    @brief 计算工具手 4/6/7 点标定结果（CalibrationType 枚举重载）
    @param toolNum 工具手编号 1-999
    @param calibrationType CalibrationType::POINT_6 / CalibrationType::POINT_7
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
@overload
def tool_hand_7_point_calibrate_clear(socketFd: int, point: int, toolNum: int, calibrationType: int = 7) -> Result: ...
@overload
def tool_hand_7_point_calibrate_clear(socketFd: int, point: int, toolNum: int, calibrationType: CalibrationType) -> Result:
    """
    @brief 清除工具手 4/6/7 点标定点（CalibrationType 枚举重载）
    @param point 标定点下标 0-6
    @param toolNum 工具手编号 1-999
    @param calibrationType CalibrationType::POINT_6 / CalibrationType::POINT_7
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
def get_payload_param_by_sensor(socketFd: int, param: PayloadParamBySensor) -> Tuple:
    """
    @brief 获取传感器负载参数
    @param param 输出：负载参数结构体
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED …；-6=TIMEOUT
    """
def get_joint_voltage(socketFd: int, joint_voltage: VectorDouble) -> Result:
    """
    @brief 获取关节电压（仅本体轴，不含外部轴）
    @param joint_voltage 输出：机器人本体各关节电压，长度 7，单位 [V]
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_joint_temperature(socketFd: int, temperatures: VectorDouble) -> Result:
    """
    @brief 获取关节温度
    @param temperatures 输出：各关节温度
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_current_motor_current(socketFd: int, motor_current: VectorDouble) -> Result:
    """
    @brief 获取当前电机电流（仅本体轴，不含外部轴）
    @param motor_current 输出：机器人本体各关节电流，长度 7，单位 [mA]
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_current_motor_torque(socketFd: int, motor_torque: VectorInt, motor_torque_sync: VectorInt) -> Result:
    """
    @brief 获取当前电机扭矩
    @param[out] motor_torque 输出：机器人本体电机扭矩，长度 7，单位：额定扭矩的 0.1%（‰，1000 =
    100% 额定扭矩）
    @param[out] motor_torque_sync 输出：外部轴电机扭矩，长度 5，单位：额定扭矩的 0.1%（‰，1000 =
    100% 额定扭矩）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_current_motor_speed(socketFd: int, motor_speed: VectorInt, motor_speed_sync: VectorInt) -> Result:
    """
    @brief 获取当前电机转速
    @param motor_speed 输出：机器人本体电机转速，长度 7，单位 [RPM]
    @param motor_speed_sync 输出：外部轴电机转速，长度 5，单位 [RPM]
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_current_motor_payload(socketFd: int, motor_payload: VectorDouble, motor_payload_sync: VectorDouble) -> Result:
    """
    @brief 获取当前电机负载
    @param motor_payload 输出：机器人本体电机负载，长度 7，单位 [%]
    @param motor_payload_sync 输出：外部轴电机负载，长度 5，单位 [%]
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_current_line_speed_and_joint_speed(socketFd: int, joint_speed: VectorDouble, joint_speed_sync: VectorDouble) -> Tuple:
    """
    @brief 获取当前末端线速度和关节速度
    @param line_speed 输出：末端线速度，单位 [mm/s]
    @param joint_speed 输出：关节速度，长度 7，单位 [度/s]
    @param joint_speed_sync 输出：外部轴关节速度，长度 5，单位 [度/s]
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_global_sync_position(socketFd: int, posName: str, pos: VectorDouble) -> Result:
    """
    @brief 查询全局 GE 点位
    @param posName 全局位置名，例如 "GE0001"
    @param pos
    输出：全局点位数组，长度21；前7位为点位的坐标、姿态等信息，中间7位为机器人位置，后7位为外部轴位置
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_global_variant(socketFd: int, varName: str, value: float) -> Tuple:
    """
    @brief 查询全局变量
    @param varName 全局变量名，支持形式如 "GI001" / "GD001" / "GB001"
    @param value 输出：变量值
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def get_target_coord_pos_value(socketFd: int, name: str, targetCoord: int, targetPos: VectorDouble) -> Result: ...
@overload
def get_target_coord_pos_value(socketFd: int, name: str, targetCoord: Coord, targetPos: VectorDouble) -> Result:
    """
    @brief 获取指定坐标下的位置（枚举坐标系重载）
    @param name 点位名（P点、GP点、E点、GE点），如 "GP0001"
    @param targetCoord 目标坐标系 Coord::JOINT / Coord::BASE / Coord::TOOL /
    Coord::USER
    @param targetPos
    输出：转换后的位置，14位点位（坐标系,角度/弧度,形态/左右手,工具号,用户坐标号,预留,预留,1轴,2轴,3轴,4轴,5轴,6轴,7轴）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    @note 推荐使用枚举重载（Coord::JOINT / Coord::BASE / Coord::TOOL /
    Coord::USER），避免魔法数字
    """
def get_local_pos_p_value(socketFd: int, name: str, pos: VectorDouble) -> Result:
    """
    @brief 获取局部 P 点
    @param name 点位名，范围 P0001 - P9999
    @param pos
    输出：转换后的位置，14位点位（坐标系,角度/弧度,形态/左右手,工具号,用户坐标号,预留,预留,1轴,2轴,3轴,4轴,5轴,6轴,7轴）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_drag_thread_is_end(socketFd: int, endFlag: bool) -> Tuple:
    """
    @brief 获取拖拽结束标志
    @param endFlag 输出：true 拖拽结束
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_drag_info_robot(socketFd: int) -> Tuple:
    """
    @brief 获取拖拽模式信息
    @param mode 输出：拖拽模式值
    @param port 输出：拖拽 IO 端口号
    @param value 输出：拖拽 IO 值
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_drag_param(socketFd: int, param: DragTorqueParam) -> Result:
    """
    @brief 获取拖拽力矩参数（24.03+ 固件，DragTorqueParam 版本）
    @param param 输出：拖拽力矩参数（结构体 DragTorqueParam 详见 tl_types.h）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_drag_param(socketFd: int, param: DragTorqueParam) -> Result:
    """
    @brief 设置拖拽力矩参数（24.03+ 固件，DragTorqueParam 版本）
    @param param 拖拽力矩参数（结构体 DragTorqueParam 详见 tl_types.h）
    @note 参数按整组下发覆盖控制器当前值：建议先用 get_drag_param 读回现值，只修改目标
    字段后整体写回，避免其余字段被默认值覆盖
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_position_dragParams(socketFd: int, param: DragParam) -> Result:
    """
    @brief 设置位置拖动参数（位置拖动模式下的笛卡尔线速度限制与关节速度限制，24.03+ 固件）
    @param param 位置拖动参数（结构体 DragParam 详见 tl_types.h；drag_sensor_coeff 与
    drag_change_rate 需按 [X, Y, Z, A, B, C] 六项给出）
    @note 本接口无对应的查询接口，且为整组覆盖：控制器直接写入下发值、不做默认值填补，
    未显式赋值的字段以结构体默认值下发——drag_mode 默认 0（自由拖动，与本接口的位置拖动
    用途不符）、start_threshold_F/M 与 dragInPosMaxVel/dragInPosMaxAngleVel 默认 0，
    请按现场配置完整构造后再调用
    @note 与 get_drag_param / set_drag_param（拖拽力矩参数 DragTorqueParam）不是同一组参数
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_pos_trigger_interfer(socketFd: int, pos: VectorDouble) -> Tuple:
    """
    @brief 判断世界坐标系下某点是否触发干涉区
    @param pos 点的世界坐标 [x, y, z]
    @param[out] returnVal true 为触发，false 为不触发
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_tool_trigger_interfer(socketFd: int, pos: VectorDouble) -> Tuple:
    """
    @brief 判断带工具手的干涉区立方体在某位置是否触发干涉区
    @param pos 工具手在世界坐标系下的位姿 [x, y, z, a, b, c]；a, b, c 为角度制
    @param[out] returnVal true 为触发，false 为不触发
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
# ---- 本地数学工具（坐标 / 姿态变换） ----
@overload
def deg2rad(deg: float) -> float: ...
@overload
def deg2rad(deg: VectorDouble) -> VectorDouble:
    """
    @brief 向量逐元素角度转弧度。
    @note 返回新向量（一次堆分配）；同为逐元素换算，仅适用于纯角度向量（如关节角、欧拉角），
    混合单位的位姿不可整体换算（位移分量不应换算）。非 constexpr：C++17 的 std::vector 元素
    访问不是常量表达式。
    @param[in] deg 角度向量（度）
    @return 弧度向量
    """
@overload
def rad2deg(rad: float) -> float: ...
@overload
def rad2deg(rad: VectorDouble) -> VectorDouble:
    """
    @brief 向量逐元素弧度转角度。
    @note 返回新向量（一次堆分配）；同为逐元素换算，仅适用于纯角度向量（如关节角、欧拉角），
    混合单位的位姿不可整体换算（位移分量不应换算）。非 constexpr：C++17 的 std::vector 元素
    访问不是常量表达式。
    @param[in] rad 弧度向量
    @return 角度向量
    """
def quat2rpy(quat: Union[VectorDouble, List[float], Tuple[float, ...]]) -> List[float]:
    """
    @brief 四元数转欧拉角。
    @note 旋转序与控制器位姿一致（R = Rx·Ry·Rz）；GCC 下可常量求值。
    @param[in] quat 四元数，4 元素 [w, x, y, z]（w 在首位；不校验单位性）
    @return 欧拉角，3 元素 [rx, ry, rz]（弧度）
    """
def rpy2quat(rpy: Union[VectorDouble, List[float], Tuple[float, ...]]) -> List[float]:
    """
    @brief 欧拉角转四元数。
    @note 旋转序与控制器位姿一致（R = Rx·Ry·Rz）；GCC 下可常量求值。
    @param[in] rpy 欧拉角，3 元素 [rx, ry, rz]（弧度）
    @return 四元数，4 元素 [w, x, y, z]（w 在首位，w >= 0）
    """
def rpy2r(rpy: Union[VectorDouble, List[float], Tuple[float, ...]]) -> List[float]:
    """
    @brief 欧拉角转旋转矩阵。
    @note 旋转序与控制器位姿一致：R = Rx(rx) * Ry(ry) * Rz(rz)；GCC 下可常量求值。
    @param[in] rpy 欧拉角，3 元素 [rx, ry, rz]（弧度）
    @return 旋转矩阵，9 元素，行主序
    """
def r2rpy(r_matrix: Union[VectorDouble, List[float], Tuple[float, ...]]) -> List[float]:
    """
    @brief 旋转矩阵转欧拉角。
    @note 旋转序与控制器位姿一致（R = Rx·Ry·Rz），与 rpy2r 互逆（|ry| = π/2 万向节锁处
    约定 rx/rz，分解保持旋转）；GCC 下可常量求值。
    @param[in] r_matrix 旋转矩阵，9 元素，行主序
    @return 欧拉角，3 元素 [rx, ry, rz]（弧度）
    """
def r2tr(r_matrix: Union[VectorDouble, List[float], Tuple[float, ...]]) -> List[float]:
    """
    @brief 旋转矩阵转位姿矩阵。
    @note 平移分量置 0；纯算术，各编译器均可常量求值。
    @param[in] r_matrix 旋转矩阵，9 元素，行主序
    @return 位姿矩阵，16 元素，行主序 [R|0; 0 0 0 1]
    """
def tr2r(tr_matrix: Union[VectorDouble, List[float], Tuple[float, ...]]) -> List[float]:
    """
    @brief 位姿矩阵转旋转矩阵。
    @note 取位姿矩阵左上 3x3，平移分量不参与；纯取址，各编译器均可常量求值。
    @param[in] tr_matrix 位姿矩阵，16 元素，行主序 [R|t; 0 0 0 1]
    @return 旋转矩阵，9 元素，行主序
    """
def pose2tr(pose: Union[VectorDouble, List[float], Tuple[float, ...]]) -> List[float]:
    """
    @brief 位姿坐标转齐次变换矩阵。
    @note 旋转序与控制器位姿一致：R = Rx(rx) * Ry(ry) * Rz(rz)；GCC 下可常量求值。
    @param[in] pose 位姿坐标，6 元素 [x, y, z, rx, ry, rz]（位移 + 欧拉角，弧度）
    @return 齐次变换矩阵，16 元素，行主序 [R|t; 0 0 0 1]
    """
def tr2pose(tr_matrix: Union[VectorDouble, List[float], Tuple[float, ...]]) -> List[float]:
    """
    @brief 齐次变换矩阵转位姿坐标。
    @note 旋转序与控制器位姿一致（R = Rx·Ry·Rz），与 pose2tr 互逆（万向节锁约定同 r2rpy）；
    GCC 下可常量求值。
    @param[in] tr_matrix 齐次变换矩阵，16 元素，行主序 [R|t; 0 0 0 1]
    @return 位姿坐标，6 元素 [x, y, z, rx, ry, rz]（平移 + 欧拉角，弧度）
    """
# ---- 本地运动学（正逆解 / 臂角 / 全解） ----
def make_model(socketFd: int, axes: int = 6) -> Tuple:
    """
    @brief 由控制器参数构造本地运动学求解器（需要连接控制器）。
    @note 1) 6 轴 / 7 轴均读控制器 DH（1~7 段，取前 DOF 段）与逐轴关节限位（J1~JDOF）后构造；
          2) 控制器机型轴数与 DOF 不符时返回 PARAM_ERR；
          3) 工具手为恒等变换，需要工具手时构造后调用 RobotModel::set_tool；
          4) 成功时整体覆盖 out（原对象的 tool 一并重置），失败时 out 不被改写；
          5) Python 侧同名入口 make_model(socketFd, axes)，axes 即本模板的 DOF。
    @param[in] socket_fd 已连接的控制器套接字（6001 端口）
    @param[out] out 构造出的求解器；成功时被整体覆盖，失败时不被改写
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 读取失败；-2=DISCONNECT 未连接；-3=PARAM_ERR
    参数错误（机型不符、DH / 限位非法）；-4/-5/-6 原样透传
    @warning 模型参数取自控制器回读值，控制器须已完成 DH 与关节限位标定；回读的 DH 出现退化段
    （中间段 a、d 均为零且 alpha 为 0 或 180；末段 a、alpha、d 全零）时返回
    PARAM_ERR，不上抛可用模型。
    @attention 实验性接口：接口与行为可能随版本调整。
    """
# ---- IO（数字 / 模拟 / 远程） ----
def get_io_type(socketFd: int, io_type: IOtype) -> Result:
    """
    @brief IO型号查询
    @param io_type IO型号和端口号，详见 IOtype 结构体
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def set_digital_output(socketFd: int, port: int, value: int) -> Result: ...
@overload
def set_digital_output(socketFd: int, port: int, value: IoLevel) -> Result:
    """
    @brief 设置数字输出（IoLevel 枚举重载）
    @param port 端口号 【1，最大端口数】
    @param value IoLevel::OFF（输出关闭）/ IoLevel::ON（输出打开）
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误（如端口号越界）；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_digital_output(socketFd: int, out: VectorInt) -> Result:
    """
    @brief 一次获取所有数字输出
    @param out 存储结果的数组，长度为64
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_digital_input(socketFd: int, in_: VectorInt) -> Result:
    """
    @brief 一次获取所有数字输入
    @param in 存储结果的数组，长度为64
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_analog_output(socketFd: int, port: int, value: float) -> Result:
    """
    @brief 设置模拟输出
    @param port 端口号
    @param value 数值，参数范围：0≤value≤10
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误（如数值越界）；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_analog_output(socketFd: int, aout: VectorDouble) -> Result:
    """
    @brief 查询模拟输出
    @param aout 模拟输出数组，最大长度为 64
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_analog_input(socketFd: int, ain: VectorDouble) -> Result:
    """
    @brief 查询模拟输入
    @param ain 模拟输入数组，最大长度为 64
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
@overload
def get_IO_reset_function(socketFd: int, robotNum: int, type: int) -> Tuple: ...
@overload
def get_IO_reset_function(socketFd: int, robotNum: int, type: IoResetType) -> Tuple:
    """
    @brief 获取IO复位相关参数（IoResetType 枚举重载）
    @param robotNum 机器人编号(1-4)
    @param type IoResetType::REMOTE_IO（远程IO复位）/
    IoResetType::MODE_STOP（切模式停止）/ IoResetType::PROGRAM_ERROR（程序报错）
    @param enable
    输出：是否复位容器，大小为所有IO板输出端口数，从第二块IO板开始，每一块IO板的起始位置为上一块IO板的末位端口的顺延
    @param value
    输出：复位值容器，大小为所有IO板输出端口数，从第二块IO板开始，每一块IO板的起始位置为上一块IO板的末位端口的顺延
    @note 推荐使用本枚举重载版本，避免魔法数字
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
# ---- 高频伺服（servoJ / servo_movej / servo_movel） ----
def open_servo_movej(socketFd: int, vmax_pct: float = 30.0, amax_pct: float = 30.0, jmax_pct: float = 30.0) -> Result:
    """
    @brief 开启伺服跟踪模式（servo_movej 前置）
    @attention 实验性接口：接口与行为可能随版本调整

    将百分比速度约束换算为绝对约束并开启底层 servoJ 跟踪，
    同时启动后台 250Hz 插值发送线程（引用计数管理，可嵌套开启）。

    @param socketFd TCP socket（7000 伺服端口）
    @param vmax_pct 最大速度百分比，范围 (0,100]，默认 30
    @param amax_pct 最大加速度百分比，范围 (0,100]，默认 30
    @param jmax_pct 最大加加速度百分比，范围 (0,100]，默认 30
    @return SUCCESS / DISCONNECT（未连接）/ 底层 open_servoJ 错误码

    @warning 需先连接 7000 端口；与 close_servo_movej 成对调用
    @warning 与恒力驻留控制（open_constforce）不能同时使用：两者均独占 7000
    端口的 servoJ 会话，SDK 不做互斥检测，须由调用方保证——先 close_constforce
    再开启伺服跟踪
    """
def close_servo_movej(socketFd: int) -> Result:
    """
    @brief 关闭伺服跟踪模式（servo_movej）
    @attention 实验性接口：接口与行为可能随版本调整
    @param socketFd TCP socket（7000 伺服端口）
    @return SUCCESS / 底层 close_servoJ 错误码
    @note 引用计数归零时停止后台发送线程并关闭 servoJ
    """
def open_servo_movel(socketFd: int, vmax_pct: float = 30.0, amax_pct: float = 30.0, jmax_pct: float = 30.0) -> Result:
    """
    @brief 开启伺服跟踪模式（servo_movel 前置）
    @attention 实验性接口：接口与行为可能随版本调整

    与 open_servo_movej 行为一致（同一底层 servoJ），仅作为 servo_movel
    的配套开关。

    @param socketFd TCP socket（7000 伺服端口）
    @param vmax_pct 最大速度百分比，范围 (0,100]，默认 30
    @param amax_pct 最大加速度百分比，范围 (0,100]，默认 30
    @param jmax_pct 最大加加速度百分比，范围 (0,100]，默认 30
    @return SUCCESS / DISCONNECT（未连接）/ 底层 open_servoJ 错误码

    @warning 需先连接 7000 端口；与 close_servo_movel 成对调用
    @warning 与恒力驻留控制（open_constforce）不能同时使用：两者均独占 7000
    端口的 servoJ 会话，SDK 不做互斥检测，须由调用方保证——先 close_constforce
    再开启伺服跟踪
    """
def close_servo_movel(socketFd: int) -> Result:
    """
    @brief 关闭伺服跟踪模式（servo_movel）
    @attention 实验性接口：接口与行为可能随版本调整
    @param socketFd TCP socket（7000 伺服端口）
    @return SUCCESS / 底层 close_servoJ 错误码
    @note 引用计数归零时停止后台发送线程并关闭 servoJ
    """
def servo_movej(socketFd: int, target: VectorDouble, step_size: float = 0.72) -> Result:
    """
    @brief Servo MoveJ 关节空间伺服运动（异步，非阻塞）
    @attention 实验性接口：接口与行为可能随版本调整

    从最后发送的插补点（无历史时为当前关节角）到目标关节角做线性插值，
    逐点入流式队列，后台线程以 250Hz 周期逐点发送；
    新目标即时接管：清空未发送旧点并从最后发送点衔接，高频连续下发无批次间停顿。

    @param socketFd TCP socket（6001 控制端口）：用于查询当前关节角
    @note 只传 6001：7000 伺服 socket 在 open_servo_movej 开启跟踪模式时已登记，
          后台 250Hz 插值线程统一使用该连接发送 servoJ 数据流，本接口无需也无法
          更换——若在此另传 socket，将与 open 时 servoJ 会话所属连接不一致，导致
          下发失败，因此接口不再接收 7000 socket
    @param target 目标关节角，6 或 7 个元素；插值点统一按 7 元素下发，传 6
    元素时第 7 位（外部轴）保持当前值不动
    @param step_size 插值步长（关节角，度），<=0 时使用默认 0.72，有效范围 [0.01,
    20]，超出截断； 建议按 vmax 计算：等效进给速度 = step_size ×
    250Hz（后台发送周期 4ms），不超过 vmax 绝对速度（300 × vmax_pct/100
    度/秒），即 step_size ≤ 1.2 × vmax_pct/100； 超出时控制器按 vmax
    兜底限速，机器人将滞后于最后发送的插补点，下次下发以该点
                     衔接会出现实际跳变。默认 0.72 对应等效 180 度/秒（需
    vmax_pct ≥ 60）
    @return SUCCESS / OPERATION_NOT_ALLOWED（未先 open_servo_movej）/
            DISCONNECT（未连接）/ PARAM_ERR（参数错误）

    @warning 需先调用 open_servo_movej 开启跟踪模式
    @warning 仅支持关节角输入，笛卡尔位姿目标请使用 servo_movel
    """
def servo_movel(socketFd: int, target_pose: VectorDouble, coord: Coord = Coord.BASE, step_size: float = 2.0) -> Result:
    """
    @brief Servo MoveL 笛卡尔直线伺服运动（异步，非阻塞）
    @attention 实验性接口：接口与行为可能随版本调整

    目标位姿经控制器逆解后逐点入流式队列，后台线程以 250Hz 周期逐点发送；
    新目标即时接管（清空未发送旧点）。
    逆解中途失败时，已入队部分继续执行到该点为止，并返回逆解错误码。

    @param socketFd TCP socket（6001 控制端口）：用于查询当前位姿/逆解
    @note 只传 6001：7000 伺服 socket 在 open_servo_movel 开启跟踪模式时已登记，
          后台 250Hz 插值线程统一使用该连接发送 servoJ 数据流，本接口无需也无法
          更换——若在此另传 socket，将与 open 时 servoJ 会话所属连接不一致，导致
          下发失败，因此接口不再接收 7000 socket
    @param target_pose 目标位姿 [X,Y,Z,RX,RY,RZ]（mm, rad），6 或 7 个元素
    @param coord 目标位姿所在坐标系，支持 Coord::BASE（基坐标系，默认）/
    Coord::TOOL（工具坐标系）/ Coord::USER（用户坐标系）。TOOL/USER
    于接管时刻（机器人静止）一次性换算到基坐标系，
                 之后直线插值与逐点逆解均在基坐标系内进行，避免流式下发期间坐标系重锚定漂移；传
    Coord.JOINT 返回 PARAM_ERR
    @param step_size 笛卡尔采样密度：相邻采样点的最大关节增量（度），≤0
    时使用默认 2.0，有效范围 [0.01, 20]，超出截断； IK
    结果不做关节级插值，直线精度取决于采样密度。 建议按 vmax 计算：等效进给速度 =
    step_size × 250Hz，不超过 vmax 绝对速度 （300 × vmax_pct/100 度/秒），即
    step_size ≤ 1.2 × vmax_pct/100；超出时控制器按 vmax
    兜底限速，机器人滞后于点流。注意默认 2.0 对应等效 500 度/秒，即使
    vmax_pct=100 也超出，对衔接精度有要求时建议显式传更小的 step_size
    @return SUCCESS / OPERATION_NOT_ALLOWED（未先 open_servo_movel）/
            DISCONNECT（未连接）/ PARAM_ERR（参数错误）/ 逆解失败错误码

    @warning 需先调用 open_servo_movel 开启跟踪模式
    @warning 仅支持笛卡尔位姿输入（BASE/TOOL/USER），关节角目标请使用 servo_movej
    @note 流式模式下单点逆解位于 6001 往返关键路径上：单点逆解耗时应显著小于
    4ms（250Hz 周期），否则实际下发速率随逆解耗时下降，需评估控制器 servoJ
    流超时容忍度
    """
def wait_servo() -> None:
    """
    @brief 阻塞等待排队运动执行完毕
    @attention 实验性接口：接口与行为可能随版本调整

    等待已入队插补点发送完毕（队列为空且线程空闲）；未开启跟踪模式或已关闭时立即返回。
    """
def cancel_servo() -> None:
    """
    @brief 取消当前运动并清空排队任务
    @attention 实验性接口：接口与行为可能随版本调整

    清空未发送的插补点，运动随即停止（最多补发一个已取出的点）。
    """
def servo_busy() -> bool:
    """
    @brief 是否有任务执行或排队中
    @attention 实验性接口：接口与行为可能随版本调整
    @return true=后台线程正在发送或队列非空 / false=空闲或跟踪模式未开启
    """
def open_servoJ(socketFd: int, vmax: VectorDouble, amax: VectorDouble, jmax: VectorDouble) -> Result:
    """
    @brief 打开关节跟踪模式（底层 servoJ 透传）
    @param socketFd socket（7000 伺服端口）
    @param vmax 速度约束，7 元素向量（度/秒）
    @param amax 加速度约束，7 元素向量（度/秒²）
    @param jmax 加加速度约束，7 元素向量（度/秒³）
    @return SUCCESS / PARAM_ERR（任一约束向量长度 ≠ 7）/ 底层错误码
    @note SDK 底层协议统一使用 7 元素 vector 兼容 6/7
    轴机械臂，三个约束向量必须固定为 7 元素： 6 轴机器人在第 7 元素（索引 6）补
    0（外部轴），7 轴机器人第 7 元素为真实 J7 约束值。 与 set_servoJ_pos 的 q
    长度约定保持一致。
    @warning 约束向量传 6 元素会导致 vector marshaling
    长度不足，控制器协议解析错乱并断开 7000 连接； 不要硬编码 6
    轴写死，应根据实际轴数动态写入约束值，剩余元素保持 0（vector 初始化即置零）
    """
def close_servoJ(socketFd: int) -> Result:
    """
    @brief 关闭关节跟踪模式（底层 servoJ 透传）
    @param socketFd socket（7000 伺服端口）
    @return SUCCESS / 底层错误码
    """
def set_servoJ_pos(socketFd: int, q: VectorDouble) -> Result:
    """
    @brief 发送跟踪关节位置（底层 servoJ 透传，10ms 周期高频调用）
    @param socketFd socket（7000 伺服端口）
    @param q 目标关节角，7 元素向量（度）；6 轴机器人在第 7 元素（索引 6）补
    0（外部轴）， 7 轴机器人第 7 元素为真实 J7 关节角
    @return SUCCESS / PARAM_ERR（q 长度 ≠ 7）/ 底层错误码
    @note 与 open_servoJ 的 vmax/amax/jmax 长度约定一致：固定 7 元素，
          按实际轴数动态写入，剩余元素保持 0（vector 初始化即置零）
    """
def open_servo_csv_mode(socketFd: int) -> Result:
    """
    @brief 打开周期同步速度模式（CSV，TCP 7000 连接）
    @param socketFd socket（7000 伺服端口）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def close_servo_csv_mode(socketFd: int) -> Result:
    """
    @brief 关闭周期同步速度模式
    @param socketFd socket（7000 伺服端口）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_servo_csv_velocity(socketFd: int, targetVelocity: VectorDouble) -> Result:
    """
    @brief 下发周期同步速度
    @param socketFd socket（7000 伺服端口）
    @param targetVelocity 各关节目标速度，单位 度/秒，长度为 7
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_servo_cst_gravity_compensation_enable(socketFd: int, enable: bool) -> Result:
    """
    @brief 设置周期同步扭矩模式的重力补偿开关。
    @note 默认关闭；开启后 set_servo_cst_torque 下发的是重力之外的附加扭矩；
    可在打开 CST 模式前或运行期间设置
    @param[in] socketFd socket（7000 伺服端口）
    @param[in] enable true=由控制器叠加重力补偿，false=纯扭矩透传
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def open_servo_cst_mode(socketFd: int) -> Result:
    """
    @brief 打开周期同步扭矩模式（CST，TCP 7000 连接）
    @param socketFd socket（7000 伺服端口）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def close_servo_cst_mode(socketFd: int) -> Result:
    """
    @brief 关闭周期同步扭矩模式
    @param socketFd socket（7000 伺服端口）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_servo_cst_torque(socketFd: int, targetTorque: VectorDouble) -> Result:
    """
    @brief 下发周期同步扭矩
    @param socketFd socket（7000 伺服端口）
    @param targetTorque 各关节目标扭矩，单位：额定扭矩的 0.1%，范围 [-1000,
    1000]，长度为 7
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
# ---- 恒力驻留控制 ----
def open_constforce(socketFd: int, socket_servo: int, base_pose: VectorDouble, params: ConstantForceParams = ConstantForceParams(), sensor_callback: Optional[object] = None) -> Result:
    """
    @brief 开启恒力驻留控制（异步，立即返回）
    @attention 实验性接口：接口与行为可能随版本调整

    后台线程持续运行，无时长上限：
      传感器读取 → EMA 滤波 → 死区 → 导纳补偿 → 工具系→基系旋转 → IK →
    set_servoJ_pos

    @param socketFd        TCP socket (6001)：IK 与内置传感器读取使用；
    恒力运行期间勿在主线程并发调用该连接上的接口
    @param socket_servo    TCP socket (7000)：servoJ
    @param base_pose       初始目标位姿 [X,Y,Z,RX,RY,RZ] (mm,
    rad)，至少 6 个元素；后台闭环以此为基准；运行中可用
    set_constforce_target_pose 实时更新
    @param params          恒力参数（含导纳配置与初始期望力），缺省值即可运行
    @param sensor_callback 六维力传感器读取回调（std::function，闭包捕获
    数据源对象），可省略；默认空 → 内置读取：经 socketFd 调
    get_sensor_6d_data 取控制器端去皮分量；外置/自定义数据源时传入
    @return SUCCESS / PARAM_ERR（参数错误）/ DISCONNECT（未连接）/
    OPERATION_NOT_ALLOWED（已在运行）

    @warning 传感器回调闭包捕获的对象必须存活到 close_constforce()
    返回之后才能销毁
    @warning 导纳参数（M/B/K/单步限幅/控制周期）在 open 时一次性写入，
    运行中不支持修改（并发数据竞争）；期望力运行中可用
    set_constforce_desired_wrench 实时更新
    @warning 与 servo_movej/movel 异步模式不能同时使用：两者均独占 7000
    端口的 servoJ 会话，同时下发会互相冲突破坏运动。SDK 不做互斥检测，须由
    调用方保证串行——先 close_servo_movej/movel 再 open_constforce；
    恒力运行中亦不得调用 open_servo_movej/movel，需先 close_constforce
    @warning 控制频率由 params.admittance.control_period
    决定，循环定时与导纳积分共享同一时间源
    @warning open_constforce 与 close_constforce 需串行调用（非线程安全）
    """
def set_constforce_target_pose(target_pose: VectorDouble) -> Result:
    """
    @brief 实时更新恒力控制的目标位姿（运动接口）
    @attention 实验性接口：接口与行为可能随版本调整

    后台闭环每周期读取最新目标位姿，下一周期即以新目标为基准做导纳补偿。
    主线程可据此实现任意运动（直线移动、扫动、圆弧等），轨迹平滑由调用方保证
    （大跨度跳变会直接反映到关节指令上）。

    @param target_pose 新目标位姿 [X,Y,Z,RX,RY,RZ] (mm, rad)，至少 6 个元素
    @return SUCCESS / PARAM_ERR（长度不足或含非有限值）/
    OPERATION_NOT_ALLOWED（未在运行）

    @warning 仅恒力闭环存活期间可调用（open_constforce 成功且未 close、后台线程未
             自行停止）；闭环已停止（如传感器断连超时自动停止）时返回
             OPERATION_NOT_ALLOWED，不会静默丢弃设定值
    @warning 与导纳 F_desired 类似，目标位姿更新不保证原子性之外的平滑性，
             大跳变请由调用方分步逼近
    """
def set_constforce_desired_wrench(desired_wrench: List[float]) -> Result:
    """
    @brief 实时更新恒力控制的期望力（力接口）
    @attention 实验性接口：接口与行为可能随版本调整

    期望力即导纳控制的目标六维力（重力补偿 + 目标接触力），导纳每周期按
    (传感器力 − 期望力) 求力误差。后台闭环每周期读取最新期望力，因此运行中
    调整立即改变稳态接触力，无需 close/open 重来：7000 端口伺服会话与导纳
    累计运动状态（接触位置）保持连续，不产生重新进给的冲击。

    @param desired_wrench 期望六维力/力矩 [Fx,Fy,Fz,Mx,My,Mz] (N, N·m)；以
    传感器/末端坐标系表达（与 open 时 ConstantForceParams::desired_wrench
    同系），含重力补偿项——改变末端姿态后偏置需重算
    @return SUCCESS / PARAM_ERR（含非有限值）/
    OPERATION_NOT_ALLOWED（未在运行）

    @warning 仅恒力闭环存活期间可调用（open_constforce 成功且未 close、后台线程未
             自行停止）；闭环已停止（如传感器断连超时自动停止）时返回
             OPERATION_NOT_ALLOWED，不会静默丢弃设定值
    @warning 期望力整组原子生效（六维同一周期切换）；调整量表现为力误差跳变，
             由导纳动力学平滑消化，大跨度调整建议由调用方分步逼近
    """
def get_constforce_status(status: ConstForceStatus) -> Result:
    """
    @brief 查询恒力控制运行时状态（线程安全）
    @attention 实验性接口：接口与行为可能随版本调整

    返回运行时状态：运行标志、当前设定值（target_pose / desired_wrench，由
    open_constforce 与 set_constforce_* 即时写入）、原始/滤波后六维力与结束原因
    （后台闭环每控制周期更新）。未 open 时返回 SUCCESS 且 running=false。
    close_constforce 后各项保留最后一次值（running=false）。

    @param status [out] 状态快照
    @return SUCCESS
    """
def close_constforce() -> Result:
    """
    @brief 关闭恒力控制并阻塞等待后台循环退出（幂等，可随时调用）
    @attention 实验性接口：接口与行为可能随版本调整

    三种场景：
      1. 后台循环运行中 → 置停止标志 → join → 返回结束原因
      2. 线程已自行退出（断连超时 / open_servoJ 失败）→ join 已退出线程 →
    返回结束原因
      3. 未 open 过或已 close 过 → 无可清理内容，返回 SUCCESS

    @return SUCCESS（用户主动关闭，或无可清理内容）/
    EXCEPTION（传感器断连超时自动停止）/ open_servoJ 原始错误码

    @note 必须调用本函数完成清理（join 后台线程）；不调用则 std::thread 泄漏，
          进程退出时 std::terminate。
    @warning 禁止在传感器回调（ForceSensorCallback）内调用本函数：回调运行于后台
             线程，此处 join 自身线程会抛出 std::system_error 并终止进程。
             回调中需要停止时请返回 false（计入断连计数，触发安全自动停止）。
    """
# ---- 队列运动 ----
def queue_motion_set_status(socketFd: int, status: bool) -> Result:
    """
    @brief 打开or关闭控制器的队列运动模式
    @param status 0-关闭 1-打开
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    @warning 无论是打开还是关闭，都将清空远端控制器已经存储的队列
    @note 打开队列模式（status=true）时，控制器会先执行伺服下电再上电；
          关闭队列模式（status=false）退出后，控制器会执行伺服下电，
          后续如需继续运动需重新执行上电流程（set_servo_state(1) →
    set_servo_poweron）
    @note 打开队列会执行上电操作，故而在打开队列成功后需要延时 2s
    等待相关状态就绪，否则有可能会导致运动时猛冲
    """
def queue_motion_get_status(socketFd: int, status: bool) -> Tuple:
    """
    @brief 查询控制器当前是否打开队列运动模式
    @param status 用来存储返回值 0-关闭 1-已打开
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def queue_motion_clear_Data(socketFd: int) -> Result:
    """
    @brief 清空缓存的运动队列数据
    @note 仅清除上位机侧缓存的队列数据，不清除已经下发给控制器的队列；
          控制器已接收的队列会继续执行，如需停止需调用 queue_motion_stop
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def queue_motion_size(socketFd: int, size: int) -> Tuple:
    """
    @brief 查询当前运动队列的长度
    @param[out] size 当前运动队列长度
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def queue_motion_get_queuelen(socketFd: int, len: int) -> Tuple:
    """
    @brief 查询当前运动队列剩余的指令数量
    @param[out] len 当前运动队列剩余的指令数量
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def queue_motion_send_to_controller(socketFd: int, size: int, isContinue: bool = False) -> Result:
    """
    @brief 将本地队列的前size个数据发送到控制器
    @param size 要发送的队列大小 size = 0时将当前运动队列全部指令发送 范围[0,31];
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR
    参数错误（传入的size超过队列长度）；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    @warning
    控制器接受到队列后，将会立马开始运动。调用前请先调用queue_motion_set_status(true);
    @iscontinue 是否选择继续发送，true -继续；false
    -不继续，继续发送时可以继续发送点位，机器人不运动;不继续时机器人接收点位后立刻运动,默认为false
    """
def queue_motion_suspend(socketFd: int) -> Result:
    """
    @brief 暂停连续运动
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def queue_motion_restart(socketFd: int) -> Result:
    """
    @brief 暂停后再次运行运动队列
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def queue_motion_stop_not_power_off(socketFd: int) -> Result:
    """
    @brief 停止连续运动保持上电状态
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def queue_motion_push_back_moveJ(socketFd: int, moveCmd: MoveCmd) -> Result:
    """
    @brief 队列运动模式的本地队列最后插入一条moveJ运动
    @param moveCmd 运动指令结构体（字段说明详见 MoveCmd）：
     targetPosValue 目标点坐标，长度 14（前 7 位本体，后 7 位外部轴）
     velocity 速度百分比，参数范围 (1,100]，单位 %
     acc，dec 加速度/减速度，参数范围 (1,100]，单位 %
     pl 多条轨迹之间平滑参数，参数范围 [0,5]
    @note 关节插补（moveJ）的 velocity 为速度百分比；直线/圆弧/样条插补
    （moveL / moveC / moveS）的 velocity 为末端线速度 mm/s，两者的单位不同
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def queue_motion_push_back_moveL(socketFd: int, moveCmd: MoveCmd) -> Result:
    """
    @brief 队列运动模式的本地队列最后插入一条moveL运动
    @param moveCmd 运动指令结构体（字段说明详见 MoveCmd）：
     targetPosValue 目标点坐标，长度 14（前 7 位本体，后 7 位外部轴）
     velocity 末端线速度，参数范围 (1,1000]，单位 mm/s
     acc，dec 加速度/减速度，参数范围 (1,100]，单位 %
     pl 多条轨迹之间平滑参数，参数范围 [0,5]
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def queue_motion_push_back_moveC(socketFd: int, moveCmd: MoveCmd) -> Result:
    """
    @brief 队列运动模式的本地队列最后插入一条moveC运动
    @param moveCmd 运动指令结构体（字段说明详见 MoveCmd）：
     targetPosValue 目标点坐标，长度 14（前 7 位本体，后 7 位外部轴）
     velocity 末端线速度，参数范围 (1,1000]，单位 mm/s
     acc，dec 加速度/减速度，参数范围 (1,100]，单位 %
     pl 多条轨迹之间平滑参数，参数范围 [0,5]
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def queue_motion_push_back_moveS(socketFd: int, moveCmd: MoveCmd) -> Result:
    """
    @brief 队列运动模式的本地队列最后插入一条moveS运动
    @param moveCmd 运动指令结构体（字段说明详见 MoveCmd）：
     targetPosValue 目标点坐标，长度 14（前 7 位本体，后 7 位外部轴）
     velocity 末端线速度，参数范围 (1,1000]，单位 mm/s
     acc，dec 加速度/减速度，参数范围 (1,100]，单位 %
     pl 多条轨迹之间平滑参数，参数范围 [0,5]
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
# ---- 作业文件 ----
def job_get_all_jobfile_name(socketFd: int, robotsFile: VectorVectorString) -> Result:
    """
    @brief 获取所有作业文件名
    @param robotsFile 二维数组，一维长度是4，对应4个机器人
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def job_create(socketFd: int, jobName: str) -> Result:
    """
    @brief 新建作业文件
    @param jobName 作业文件名 只允许字母开头，字母数字组合
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误（如作业文件名不合法）；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    @test 新建QQQ.JBR job_create(SOCKETFD socketFd,"QQQ");
    """
def job_delete(socketFd: int, jobName: str) -> Result:
    """
    @brief 删除指定的作业文件
    @param jobName 作业文件名
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    @test 删除QQQ.JBR job_delete(SOCKETFD socketFd,"QQQ");
    """
def job_open(socketFd: int, jobName: str) -> Result:
    """
    @brief 打开指定的作业文件
    @param jobName 作业文件名
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    @test 打开QQQ.JBR job_open(SOCKETFD socketFd,"QQQ");
    """
def job_run(socketFd: int, jobName: str) -> Result:
    """
    @brief 运行指定的作业文件
    @param jobName 作业文件名
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    @test 运行QQQ.JBR job_run(SOCKETFD socketFd,"QQQ");
    """
def job_get_current_file(socketFd: int) -> Tuple:
    """
    @brief 获取当前打开的作业文件名称
    @param jobName 输出：当前打开的作业文件
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def job_stop(socketFd: int) -> Result:
    """
    @brief 停止作业文件（不会下电）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def job_get_current_line(socketFd: int) -> Tuple:
    """
    @brief 获取当前打开的作业文件运行到的行数
    @param line 输出：运行到的行数
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def job_upload_by_file(socketFd: int, filePath: str) -> Result:
    """
    @brief 根据文件名上传一个作业文件
    @param filePath 文件的完整路径
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误（如文件不存在）；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def job_download_by_directory(socketFd: int, directoryPath: str, isCover: bool) -> Result:
    """
    @brief 下载所有作业文件到指定文件夹
    @param directoryPath 目录的完整路径
    @param isCover 是否覆盖同名文件，true=覆盖 / false=不覆盖
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误（如目录不存在）；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def log_download_by_quantity(socketFd: int, counts: int, directoryPath: str) -> Result:
    """
    @brief 下载指定数量的日志文件到指定文件夹
    @param counts 文件数量
    @param directoryPath 目录的完整路径
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def job_insert_moveJ(socketFd: int, line: int, moveCmd: MoveCmd) -> Result:
    """
    @brief 向作业文件插入一条moveJ关节运动
    @param line 插入的行号
    @param moveCmd 运动指令参数，详见 MoveCmd；关节插补（moveJ）的 velocity
    为速度百分比，范围 (1,100]，单位 %
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR
    参数错误（如行号越界或参数非法）；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def job_insert_moveL(socketFd: int, line: int, moveCmd: MoveCmd) -> Result:
    """
    @brief 向作业文件插入一条moveL
    @param line 插入的行号
    @param moveCmd 运动指令参数，详见 MoveCmd；直线插补（moveL）的 velocity
    为末端线速度，范围 (1,1000]，单位 mm/s
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR
    参数错误（如行号越界或参数非法）；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def job_insert_moveC(socketFd: int, line: int, moveCmd: MoveCmd) -> Result:
    """
    @brief 向作业文件插入一条moveC
    @param line 插入的行号
    @param moveCmd 运动指令参数，详见 MoveCmd；圆弧插补（moveC）的 velocity
    为末端线速度，范围 (1,1000]，单位 mm/s
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR
    参数错误（如行号越界或参数非法）；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def job_insert_moveS(socketFd: int, line: int, moveCmd: MoveCmd) -> Result:
    """
    @brief 向作业文件插入一条 moveS 样条运动
    @param line 插入的行号
    @param moveCmd 运动指令参数，详见 MoveCmd；样条插补（moveS）的 velocity
    为末端线速度，范围 (1,1000]，单位 mm/s
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR
    参数错误（如行号越界或参数非法）；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def job_insert_imove(socketFd: int, line: int, moveCmd: MoveCmd) -> Result:
    """
    @brief 向作业文件插入一条增量指令 IMOVE
    @param line 插入的行号
    @param moveCmd 运动指令参数，详见 MoveCmd；增量指令需
    targetPosType=3（变量）、targetPosName="RP0001"（控制器协议约定）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR
    参数错误（如行号越界或参数非法）；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
# ---- 轨迹记录 / 拖动轨迹文件管理 ----
def track_record_start(socketFd: int, maxSamplingNum: float, samplingInterval: float) -> Result:
    """
    @brief 轨迹记录开始
    @param maxSamplingNum 最大采样点数 [200,12000]
    @param samplingInterval 采样间隔  [0.03,1]
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def track_record_stop(socketFd: int) -> Result:
    """
    @brief 轨迹记录关闭
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_track_record_status(socketFd: int, recordStart: bool) -> Tuple:
    """
    @brief 轨迹记录开启状态查询
    @param recordStart 记录状态  true 开启  false 关闭
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def track_record_save(socketFd: int, trajName: str) -> Result:
    """
    @brief 轨迹记录保存
    @param trajName 保存的轨迹名称
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def track_record_playback(socketFd: int, vel: int) -> Result:
    """
    @brief 轨迹回放
    @param vel 回放速度
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def track_record_delete(socketFd: int) -> Result:
    """
    @brief 轨迹清除
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def drag_trajectory_get_list(socketFd: int, trajectoryFiles: VectorString) -> Result:
    """
    @brief 查询控制器中保存的拖动轨迹文件列表。
    @note 需控制器固件 24.03 及以上版本支持；返回 .json 与 .txt 两种格式的文件名（含后缀、
    不含目录）。
    @param[out] trajectoryFiles 轨迹文件名列表；查询成功时覆盖原内容，无轨迹时为空列表
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def drag_trajectory_export(socketFd: int, directoryPath: str) -> Result:
    """
    @brief 导出控制器中的全部拖动轨迹。
    @note 需控制器固件 24.03 及以上版本支持；.json 与 .txt 两种格式的轨迹均会导出，且保持原文件格式。
    @param directoryPath 本地保存目录；末级目录不存在时自动创建，父目录须存在
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def drag_trajectory_import(socketFd: int, directoryPath: str) -> Result:
    """
    @brief 导入本地目录中的全部拖动轨迹。
    @note 控制器中存在同名轨迹时将被覆盖；需控制器固件 24.03 及以上版本支持。
    @param directoryPath 包含 .json 或 .txt 轨迹文件的本地目录
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def drag_trajectory_playback(socketFd: int, trajectoryName: str, velocity: int) -> Result:
    """
    @brief 回放指定的拖动轨迹。
    @param trajectoryName 控制器中的轨迹文件名，含 .json 或 .txt 后缀
    @param velocity 回放速度，范围 [1,100]
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def drag_trajectory_delete(socketFd: int, trajectoryName: str) -> Result:
    """
    @brief 删除指定的拖动轨迹。
    @note 删除后不可恢复；需控制器固件 24.03 及以上版本支持。
    @param trajectoryName 控制器中的轨迹文件名，含 .json 或 .txt 后缀
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
# ---- Modbus 主站 ----
def modbus_set_master_parameter(socketFd: int, id: int, param: ModbusMasterParameter) -> Result:
    """
    @brief 设置主站参数
    @param id 配方id参数，最多保存9个id
    @param param 主站参数，详见 ModbusMasterParameter（type："TCP"/"RTU"）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def modbus_open_master(socketFd: int, id: int) -> Result:
    """
    @brief 打开主站
    @param id 配方id参数，最多保存9个id，需与 modbus_set_master_parameter 设置的
    id 对应
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def modbus_read_input_status(socketFd: int, id: int, address: int, quantity: int, data: VectorInt) -> Result:
    """
    @brief 读取输入状态（功能码 02H）
    @param id 配方id参数，最多保存9个id
    @param address 起始地址
    @param quantity 读取数量
    @param data 读取数据（失败时输出向量被清空）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def modbus_read_coil_status(socketFd: int, id: int, address: int, quantity: int, data: VectorInt) -> Result:
    """
    @brief 读取线圈状态（功能码 01H）
    @param id 配方id参数，最多保存9个id
    @param address 起始地址
    @param quantity 读取数量
    @param data 读取数据（失败时输出向量被清空）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def modbus_read_holding_registers(socketFd: int, id: int, address: int, quantity: int, data: VectorInt) -> Result:
    """
    @brief 读取保持寄存器（功能码 03H）
    @param id 配方id参数，最多保存9个id
    @param address 起始地址
    @param quantity 读取数量
    @param data 读取数据（失败时输出向量被清空）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def modbus_read_input_registers(socketFd: int, id: int, address: int, quantity: int, data: VectorInt) -> Result:
    """
    @brief 读取输入寄存器（功能码 04H）
    @param id 配方id参数，最多保存9个id
    @param address 起始地址
    @param quantity 读取数量
    @param data 读取数据（失败时输出向量被清空）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def modbus_write_signal_coil_status(socketFd: int, id: int, address: int, data: int) -> Result:
    """
    @brief 写单个线圈状态（功能码 05H）
    @param id 配方id参数，最多保存9个id
    @param address 线圈地址
    @param data 写入的线圈状态值
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def modbus_write_signal_holding_registers(socketFd: int, id: int, address: int, data: int) -> Result:
    """
    @brief 写单个保持寄存器（功能码 06H）
    @param id 配方id参数，最多保存9个id
    @param address 寄存器地址
    @param data 写入的寄存器数据
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def modbus_write_multiple_holding_registers(socketFd: int, id: int, address: int, data: VectorInt) -> Result:
    """
    @brief 写多个保持寄存器（功能码 10H）
    @param id 配方id参数，最多保存9个id
    @param address 起始寄存器地址
    @param data 写入的寄存器数据
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def read_hand_gesture_sequence(socketFd: int, id: int, start_address: int, address_length: int) -> Tuple:
    """
    @brief 获取运行灵巧手目标手势序列号
    @param id Modbus 从站 ID
    @param start_address 起始地址
    @param address_length 地址长度
    @param data 输出：接收数据
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def read_hand_action_sequence(socketFd: int, id: int, start_address: int, address_length: int) -> Tuple:
    """
    @brief 获取运行灵巧手动作序列号
    @param id Modbus 从站 ID
    @param start_address 起始地址
    @param address_length 地址长度
    @param data 输出：接收数据
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def write_hand_freedom_angle(socketFd: int, id: int, start_address: int, address_length: int, data: VectorString) -> Result:
    """
    @brief 设置灵巧手各自由度角度
    @param id Modbus 从站 ID
    @param start_address 起始地址
    @param address_length 地址长度
    @param data 设置的数据
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def write_hand_speed(socketFd: int, id: int, start_address: int, address_length: int, data: VectorInt) -> Result:
    """
    @brief 设置灵巧手速度
    @param id Modbus 从站 ID
    @param start_address 起始地址
    @param address_length 地址长度
    @param data 设置的数据
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def write_hand_force_threshold(socketFd: int, id: int, start_address: int, address_length: int, data: VectorInt) -> Result:
    """
    @brief 设置灵巧手力阈值
    @param id Modbus 从站 ID
    @param start_address 起始地址
    @param address_length 地址长度
    @param data 设置的数据
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def write_hand_angle_follow(socketFd: int, id: int, start_address: int, address_length: int, data: list[bool]) -> Result:
    """
    @brief 设置灵巧手角度跟随控制
    @param id Modbus 从站 ID
    @param start_address 起始地址
    @param address_length 地址长度
    @param data 设置的数据
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def write_hand_position_follow(socketFd: int, id: int, start_address: int, address_length: int, data: list[bool]) -> Result:
    """
    @brief 设置灵巧手位置跟随控制
    @param id Modbus 从站 ID
    @param start_address 起始地址
    @param address_length 地址长度
    @param data 设置的数据
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def write_gripper_stroke(socketFd: int, id: int, data: VectorInt, addr_list: VectorInt, addr_length: int) -> Result:
    """
    @brief 设置夹爪行程
    @param id Modbus 从站 ID
    @param data 设置的数据
    @param addr_list 表示要写入寄存器地址数组
    @param addr_length 表示要写入的连续寄存器数量
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def write_gripper_release(socketFd: int, id: int, data: list[bool], addr_list: VectorInt, addr_length: int) -> Result:
    """
    @brief 松开夹爪
    @param id Modbus 从站 ID
    @param data 设置的数据
    @param addr_list 表示要写入寄存器地址数组
    @param addr_length 表示要写入的连续寄存器数量
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def write_gripper_force_control_grab(socketFd: int, id: int, data: VectorInt, addr_list: VectorInt, addr_length: int) -> Result:
    """
    @brief 夹爪力控夹取
    @param id Modbus 从站 ID
    @param data 设置的数据（包含三个 int 值）
    @param addr_list 表示要写入寄存器地址数组
    @param addr_length 表示要写入的连续寄存器数量
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def write_gripper_continuous_force_control_grab(socketFd: int, id: int, data: VectorInt, addr_list: VectorInt, addr_length: int) -> Result:
    """
    @brief 夹爪持续力控夹取
    @param id Modbus 从站 ID
    @param data 设置的数据
    @param addr_list 表示要写入寄存器地址数组
    @param addr_length 表示要写入的连续寄存器数量
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def write_gripper_move_to_position(socketFd: int, id: int, data: VectorInt, addr_list: VectorInt, addr_length: int) -> Result:
    """
    @brief 设置夹爪达到指定位置
    @param id Modbus 从站 ID
    @param data 设置的数据
    @param addr_list 表示要写入寄存器地址数组
    @param addr_length 表示要写入的连续寄存器数量
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def read_gripper_status(socketFd: int, id: int, data: VectorString, addr_list: VectorInt, addr_length: int) -> Result:
    """
    @brief 查询夹爪状态
    @param id Modbus 从站 ID
    @param data 输出：接收数据（hex 格式）
    @param addr_list 表示要写入寄存器地址数组
    @param addr_length 表示要写入的连续寄存器数量
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
# ---- tl_clamp.h ----
def set_clamp_param(socketFd: int, param: ClampParam) -> Result:
    """
    @brief 设置夹爪参数
    @param param 夹爪参数（mode 通讯模式 0:modbus_rtu 1:RS485 / speed 速度 /
    force_threshold 力阈值）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_clamp_param(socketFd: int, param: ClampParam) -> Result:
    """
    @brief 查询夹爪参数
    @param param 用于接收夹爪参数（结构体 ClampParam 详见 tl_types.h）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def clamp_claim(socketFd: int, param: ClampParam) -> Result:
    """
    @brief 夹爪夹紧
    @param param 夹爪动作参数（mode/speed/force_threshold，参考当前夹爪参数）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def clamp_claim_release(socketFd: int, param: ClampParam) -> Result:
    """
    @brief 夹爪松开
    @param param 夹爪动作参数（mode/speed/force_threshold，参考当前夹爪参数）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def clamp_continuous_clamping(socketFd: int, param: ClampParam) -> Result:
    """
    @brief 夹爪持续夹紧（保持夹紧力）
    @param param 夹爪动作参数（mode/speed/force_threshold，参考当前夹爪参数）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_clamp_status(socketFd: int, mode: int, status: ClampStatus) -> Result:
    """
    @brief 查询夹爪状态
    @param mode 夹爪模式
    @param status 用于接收夹爪状态（使能/连接/压力/张开度/温度/状态码，结构体
    ClampStatus 详见 tl_types.h）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
# ---- tl_dexterous_hands.h ----
def set_dexterous_hands_param(socketFd: int, param: DexterousHandsParam) -> Result:
    """
    @brief 设置灵巧手参数
    @param param 灵巧手参数（mode 通讯模式 0:modbus_rtu 1:RS485 / speed 速度 /
    force_threshold 按指力阈值，结构体 DexterousHandsParam 详见 tl_types.h）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_dexterous_hands_param(socketFd: int, param: DexterousHandsParam) -> Result:
    """
    @brief 查询灵巧手参数
    @param param 用于接收灵巧手参数（结构体 DexterousHandsParam 详见 tl_types.h）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_dexterous_hands_force_threshold(socketFd: int, mode: int, speed: int, force_threshold: ForceThreshold) -> Result:
    """
    @brief 设置灵巧手力阈值（按指设置）
    @param mode 灵巧手模式
    @param speed 速度
    @param force_threshold 按指力阈值（结构体 ForceThreshold 详见 tl_types.h）
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_gesture_serial_number(socketFd: int, gesture_serial_number: int, mode: int, speed: int, process_number: int) -> Result:
    """
    @brief 执行手势序号
    @param gesture_serial_number 手势序号
    @param mode 灵巧手模式
    @param speed 速度
    @param process_number 工艺号
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_gesture_serial(socketFd: int, gesture_id: int) -> Tuple:
    """
    @brief 查询手势序号对应的手势名
    @param gesture_id 手势序号
    @param gesture_name 用于接收手势名
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def set_action_serial_number(socketFd: int, action_serial_number: int, mode: int, speed: int, process_number: int) -> Result:
    """
    @brief 执行动作序号
    @param action_serial_number 动作序号
    @param mode 灵巧手模式
    @param speed 速度
    @param process_number 工艺号
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_action_serial(socketFd: int, action_id: int) -> Tuple:
    """
    @brief 查询动作序号对应的动作名
    @param action_id 动作序号
    @param action_name 用于接收动作名
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
# ---- tl_force.h ----
def set_six_dimensional_force_communication_params(socketFd: int, params: SixDimensionalForceCommunicationParams) -> Result:
    """
    @brief 设置六维力传感器通讯
    @param params 用于设置六维力传感器通讯参数的结构体
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_six_dimensional_force_communication_params(socketFd: int, params: SixDimensionalForceCommunicationParams) -> Result:
    """
    @brief 获取六维力传感器通讯参数
    @param params 输出：用于接收六维力传感器通讯参数的结构体
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_sensor_6d_data(socketFd: int, sensorData: Sensor6DData) -> Result:
    """
    @brief 获取六维力传感器数据
    @param sensorData 用于接收六维力传感器数据的结构体
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def get_sensor_base_param(socketFd: int, baseParam: SensorBaseParam) -> Result:
    """
    @brief 获取六维力传感器的基础参数（质量、质心、标零状态）
    @param baseParam 用于接收传感器基础参数的结构体
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
def mark_base_sensor(socketFd: int, success: bool) -> Tuple:
    """
    @brief 执行六维力传感器标定
    @param[out] success 标定是否成功的标志
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
# ---- 废弃接口（建议使用替代接口）----
def queue_motion_stop(socketFd: int) -> Result:
    """
    @brief 停止连续运动

    @deprecated 该接口已废弃，建议使用 `queue_motion_stop_not_power_off` 替代。
    @return 0=SUCCESS 成功；-1=RECEIVE_FAILED 接收失败；-2=DISCONNECT
    未连接；-3=PARAM_ERR 参数错误；-4=OPERATION_NOT_ALLOWED
    操作不允许；-5=EXCEPTION 异常；-6=TIMEOUT 超时
    """
class AdmittanceController:
    """
    M-B-K 导纳控制器 — 输入六维传感器力/力矩，输出本周期位姿增量 Δpose[6]。

    位姿六维顺序 [X, Y, Z, RX, RY, RZ]：
    - [0..2] 位移，单位 m
    - [3..5] 角位移，单位 rad

    传感器力矩直通映射：Mx→RX, My→RY, Mz→RZ。
    使用毫米制机器人接口的调用方应在边界处将线位移乘以 1000。

    推荐主循环：configure →（可选 set_desired_wrench）→ 周期调用 step。
    reset / get_relative_pose / get_params 为辅助接口。
    """
    def configure(self, params: AdmittanceParams) -> Result:
        """
        @brief 配置 M/B/K、单步限幅与控制周期。成功后才允许调用 step。
         @return 0=SUCCESS 成功；-3=PARAM_ERR 参数错误（如 M 非正、周期非正）
        """
    def set_desired_wrench(self, desired_wrench: List[float]) -> Result:
        """
        @brief 设置期望六维力/力矩 F_desired，顺序 [Fx,Fy,Fz,Mx,My,Mz]。
         @return 0=SUCCESS 成功；-3=PARAM_ERR 参数错误（含非有限值）
        """
    def step(self, sensor_wrench: List[float]) -> List[float]:
        """
        @brief 单步导纳计算（主循环接口）。
        @param sensor_wrench [Fx,Fy,Fz,Mx,My,Mz] (N, N·m)
        @param delta_pose    [out] [ΔX,ΔY,ΔZ,ΔRX,ΔRY,ΔRZ] (m, rad)，写满 6 个元素（无需预分配）
        @return 0=SUCCESS 成功；-3=PARAM_ERR 参数错误；-5=EXCEPTION 未 configure
        """
    def reset(self) -> Result:
        """
        @brief 复位内部运动状态（速度和累计位姿），保留参数和期望力。
         @return 0=SUCCESS 成功
        """
    def get_relative_pose(self) -> List[float]:
        """
        @brief 读取当前累计相对位姿 [X,Y,Z,RX,RY,RZ] (m, rad)，写满 6 个元素（无需预分配）。
         @return 0=SUCCESS 成功；-5=EXCEPTION 未 configure
        """
    def get_params(self) -> AdmittanceParams:
        """
        @brief 读取当前生效的完整导纳参数（M/B/K/单步限幅/控制周期）。

        返回 configure 时写入的参数快照，便于诊断与日志；控制周期亦可用
        get_control_period() 单独读取。

        @param params [out] 参数快照
        @return 0=SUCCESS 成功；-5=EXCEPTION 未 configure
        """
    def get_control_period(self) -> float:
        """@brief 读取控制周期 dt（秒）。未 configure 时返回 0。"""
    def compensate_pose(self, sensor_wrench: List[float], target_pose: List[float], with_delta: bool = False) -> Any:
        """
        @brief 单周期导纳补偿 — 输入传感器力和目标位姿，输出补偿后位姿

        内部流程:
          step() → 读累计相对位姿
          → [X,Y,Z,RX,RY,RZ] (m,rad) → 缩放 + 叠加到 target_pose (mm,rad)

        传感器方向取反（坐标系对齐）和低通滤波由调用方在传入前处理。

        @param sensor_wrench  当前力传感器数据 [Fx,Fy,Fz,Mx,My,Mz] (N, N·m)
        @param target_pose    本周期目标位姿 [X,Y,Z,RX,RY,RZ] (mm, rad)，至少 6 个元素
        @param out_pose       [out] 补偿后位姿 [X,Y,Z,RX,RY,RZ] (mm, rad)
        @param out_delta      [out] 可选: 本周期导纳增量 (mm, rad)；nullptr 跳过
        @return SUCCESS / PARAM_ERR / EXCEPTION

        @note 失败时 out_pose 回填为 target_pose、out_delta（非 nullptr 时）清零，
              调用方可安全使用出参，无需另行判断未初始化值。
        @note 必须周期性连续调用以维持导纳动力学连续性。
        """
class AdmittanceParams:
    """
    M-B-K 导纳参数（六维对角形式）。

    M/B/K 数组顺序为 [X,Y,Z,RX,RY,RZ]。
    传感器/期望力/力矩顺序为 [Fx,Fy,Fz,Mx,My,Mz]。
    位移使用米，角度使用弧度；力为 N，力矩为 N·m。

    所有字段均带默认初值（与示例 ex_admittance_control.cpp 一致的典型配置），
    直接 configure 默认对象即可运行；按需覆盖具体字段。
    """
    mass: List[float]  # 惯性 M，须 > 0（SI）：线轴 kg，角轴 kg·m²
    damping: List[float]  # 阻尼 B，>= 0（SI）：线轴 N/(m/s)，角轴 N·m/(rad/s)
    stiffness: List[float]  # 刚度 K，>= 0（SI，线轴为 N/m）
    max_delta: List[float]  # 单周期位姿增量限幅：线轴 [0..2] 单位 m，姿态 [3..5] 单位 rad
    control_period: float  # 控制周期 dt（秒），须 > 0 且 <= 1.0；默认 100 Hz
class ArmAngleBound:
    """@brief ψ 可行区间的一个端点原因（NONE = -1 为无效占位）。"""
    NONE: ClassVar[ArmAngleBound]  # 无效占位（出参初始化用）
    WRAP: ClassVar[ArmAngleBound]  # 区间边界是 ψ 的 ±π 绕组边界，非约束造成
    JOINT_LIMIT: ClassVar[ArmAngleBound]  # 某关节限位绑定该端点，关节号见 lo_joint / hi_joint
    SINGULAR: ClassVar[ArmAngleBound]  # 腕奇异绑定该端点；端点处无解或无法归因时也保守记此值
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class ArmAngleRange:
    """
    @brief ψ 可行区间（闭区间，单位 rad；ψ 按 2π 周期等价）。
    @note 下界 / 上界各自带端点原因与（关节限位时）绑定关节号。
    """
    def __init__(self) -> None: ...
    lo: float  # 区间下界 (rad)
    hi: float  # 区间上界 (rad)
    form: int  # 所属 form（1..8）
    lo_reason: ArmAngleBound  # 下界原因
    hi_reason: ArmAngleBound  # 上界原因
    lo_joint: int  # 绑定下界的关节号（1..7），非关节限位时为 -1
    hi_joint: int  # 绑定上界的关节号（1..7），非关节限位时为 -1
class BranchPolicy:
    """@brief 分支策略（form = 0 时控制选支；所有情况下控制 7 轴相位 2 是否启用）。"""
    NEAREST: ClassVar[BranchPolicy]  # 候选集内按参考点距离选最近；允许 7 轴全周网格兜底
    PREFER_FORM: ClassVar[BranchPolicy]  # 优先沿用参考 form；无同支解或同支解过远时改取更近候选（换支则返回 BRANCH_SWITCHED）；不做全周网格
    LOCK_FORM: ClassVar[BranchPolicy]  # 只接受参考关节角的 form；同支无解返回底层失败状态，不写出、不换支；不做全周网格
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class CalibrationType:
    POINT_2: ClassVar[CalibrationType]  # 两点标定
    POINT_6: ClassVar[CalibrationType]  # 六点标定
    POINT_7: ClassVar[CalibrationType]  # 七点标定
    POINT_12: ClassVar[CalibrationType]  # 十二点标定
    POINT_15: ClassVar[CalibrationType]  # 十五点标定
    POINT_20: ClassVar[CalibrationType]  # 二十点标定
    POINT_21: ClassVar[CalibrationType]  # 二十一点标定
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class CartesianParam:
    maxSpeed: float  # 最大线速度 (mm/s)
    maxAcc: float  # 最大线加速度 (mm/s^2)
    maxDec: float  # 最大线减速度 (mm/s^2)
    maxAttitudeVel: float  # 最大姿态角速度 (deg/s)
    speedLimitMode: int  # 速度限制方式 0:位姿，1:位置
    posResolution: float  # 绝对位置分辨率，范围[0.0001, 0.1]
    maxJerk: float  # 最大线加加速度 (mm/s^3)
    interpType: int  # 插补方式 0:S型，1:梯形
    minAccTime: float  # 最小加速时间 (ms)
    minDecTime: float  # 最小减速时间 (ms)
class ClampParam:
    mode: int  # 通讯模式 0 modbus_rtu / 1 RS485
    speed: int  # 速度
    force_threshold: int  # 力阈值
class ClampStatus:
    device_enable: bool  # 设备使能
    device_connect: bool  # 设备连接
    clamp_pressure: int  # 夹爪压力
    clamp_opening_degree: int  # 夹爪张开度
    clamp_temperature: int  # 夹爪温度
    clamp_status: int  # 1 张开到最大且空闲 / 2 闭合到最小且空闲 / 3 停止且空闲 / 4 正在闭合 / 5 正在张开 / 6 闭合遇力控停止
class CollisionPara:
    collisionDetection_run: VectorDouble  # 数组，碰撞检测阈值（指令），第几位为第几轴的碰撞检测阈值，参数范围：1≤vector_collisionDetection_run≤10000
    collisionDetection_teach: VectorDouble  # 数组，碰撞检测阈值（点动），第几位为第几轴的碰撞检测阈值，参数范围：1≤vector_collisionDetection_teach≤10000
    position_delay_time_ms_value: float  # 指令位置响应时间，参数范围：0<position_delay_time_ms_value≤99
    error_enable_time_ms_value: float  # 误差允许时间，参数范围：0≤error_enable_time_ms_value≤99
    axisum: int  # 机器人轴数，默认为六轴机器人
class CollisionSafeParam:
    safe_coeff: VectorDouble  # 碰撞检测系数，第几位为第几轴
    servo_execution_delay: VectorDouble  # 伺服执行响应时间，第几位为第几轴，单位 ms
class ConstForceStatus:
    """
    恒力控制运行时状态（get_constforce_status 输出）。

    力/力矩与运行标志由后台线程每控制周期更新；设定值 target_pose /
    desired_wrench 由 open_constforce 与 set_constforce_* 在调用瞬间写入，
    不经周期快照。主线程任意时刻调用 get_constforce_status 获取最新值
    （线程安全）。
    """
    running: bool  # 后台闭环是否运行中（open 后 true，close/异常停止后 false）
    sensor_wrench: List[float]  # 最近一次原始六维力 [Fx,Fy,Fz,Mx,My,Mz] (N, N·m)（滤波前）
    filtered_wrench: List[float]  # 最近一次滤波+死区后六维力 [Fx,Fy,Fz,Mx,My,Mz] (N, N·m)（喂给导纳）
    desired_wrench: List[float]  # 当前期望六维力/力矩 [Fx,Fy,Fz,Mx,My,Mz] (N, N·m)，以传感器/末端坐标系 表达（与 open 时 params.desired_wrench 同系，含重力补偿项）：open 时取自 params，运行中由 set_constforce_desired_wrench 更新
    target_pose: List[float]  # 当前目标位姿 [X,Y,Z,RX,RY,RZ] (mm, rad)（set_constforce_target_pose 更新）
    last_result: int  # 结束原因：SUCCESS 正常 / EXCEPTION 传感器断连自动停止 / 其他异常码
class ConstantForceParams:
    """
    恒力驻留控制参数。

    力控轴行为通过导纳字段表达：
      admittance.stiffness 中力控轴设 0（零稳态误差），desired_wrench
      含重力补偿 + 目标接触力。
    """
    filter_alpha: List[float]  # EMA 滤波系数 [Fx,Fy,Fz,Mx,My,Mz]，每维独立，(0,1]
    deadband: List[float]  # 死区阈值 [Fx,Fy,Fz,Mx,My,Mz]（力 N / 力矩 N·m），小于该值置零
    admittance: AdmittanceParams  # 导纳参数 M/B/K/单步限幅/控制周期（SI 单位，见 tl_admittance.h）
    desired_wrench: List[float]  # open 时的初始期望六维力/力矩 [Fx,Fy,Fz,Mx,My,Mz] (N, N·m)：重力补偿 + 目标接触力，以传感器/末端坐标系表达；运行中改力请用 set_constforce_desired_wrench（本字段不回写），当前值见 ConstForceStatus::desired_wrench
    servo: ServoLimits  # 伺服限幅（速度/加速度/加加速度百分比）
    sensor_loss_timeout_ms: int  # 传感器连续断连超时 (ms)，超过则自动停止（安全底线），<=0 禁用自动停止
class Coord:
    JOINT: ClassVar[Coord]  # 关节坐标系
    BASE: ClassVar[Coord]  # 基坐标系（直角坐标系）
    TOOL: ClassVar[Coord]  # 工具坐标系
    USER: ClassVar[Coord]  # 用户坐标系
    NONE: ClassVar[Coord]  # 无效值
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class DHLink:
    """@brief 标准 DH 连杆参数（非改进型）。"""
    def __init__(self) -> None: ...
    a: float  # 连杆长度 a (mm)
    alpha: float  # 关节扭转角 alpha (deg)
    d: float  # 关节偏距 d (mm)
    theta: float  # 关节零位偏置 theta (deg)
class DexterousHandsParam:
    mode: int  # 通讯模式 0 modbus_rtu / 1 RS485
    speed: int  # 速度
    force_threshold: ForceThreshold  # 各指力阈值
class DragMode:
    NONE: ClassVar[DragMode]  # 无（关闭拖拽）
    TORQUE: ClassVar[DragMode]  # 力矩模式
    POSITION: ClassVar[DragMode]  # 位置模式
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class DragParam:
    drag_mode: int  # 0 自由 / 1 位置 / 2 姿态
    start_threshold_F: float  # 启动阈值 F
    start_threshold_M: float  # 启动阈值 M
    dragInPosMaxVel: float  # 笛卡尔空间线速度限制
    dragInPosMaxAngleVel: float  # 关节空间速度限制
    drag_change_rate: VectorDouble  # 变化率阈值 [X,Y,Z,A,B,C]
    drag_sensor_coeff: VectorDouble  # 传感器灵敏系数 [X,Y,Z,A,B,C]
class DragTorqueParam:
    deviation_coeff: VectorDouble  # 模型偏差阈值，第几位为第几轴
    start_coeff: VectorDouble  # 关节传感器启动阈值，第几位为第几轴
    start_threshold_F: float  # 六维力启动阈值 F
    start_threshold_M: float  # 六维力启动阈值 M
    friction_offset: VectorDouble  # 摩擦力补偿系数，第几位为第几轴
    joint_vel_limit: int  # 关节速度限制 (°/s)
    resistance_coeff: VectorDouble  # 超限阻力系数，第几位为第几轴
    sensor_coeff: VectorDouble  # 关节传感器灵敏系数，第几位为第几轴
    target_torq_coeff: VectorDouble  # 目标扭矩矫正系数，第几位为第几轴
    wait_cycle: int  # 等待周期
class ForceThreshold:
    thumb: int  # 拇指阈值
    index: int  # 食指阈值
    middle: int  # 中指阈值
    ring: int  # 无名指阈值
    little: int  # 小指阈值
class IKOptions:
    """
    @brief per-call 求解参数；默认构造 = 连续性优先（PREFER_FORM）。
    @note 1) 默认路径可能返回 BRANCH_SWITCHED；SINGULAR_ELBOW / SINGULAR_SHOULDER /
          SINGULAR_ARM_ANGLE 仍需显式修改对应字段才返回；
          2) form != 0 时 branch_policy 不参与选支，但仍控制相位 2；
          3) arm_angle_rad 为有限值时是硬约束，6 轴返回 PARAM_ERR；
          4) 参考关节角的 form 无法唯一判定（处于分支重合位形）时，PREFER_FORM / LOCK_FORM
          退化为 NEAREST 选支，不返回 BRANCH_SWITCHED。
    """
    def __init__(self) -> None: ...
    form: int  # 形态：0 = 自动；1..8 = 指定分支
    arm_angle_rad: Optional[float]  # 臂角 ψ (rad)，仅 7 轴有效；None = 不指定
    branch_policy: BranchPolicy  # 分支策略（form = 0 时控制选支；所有情况下控制相位 2）
    psi_samples: int  # 7 轴相位 2 全周网格点数；仅 NEAREST 生效；默认 16；0 = 不做
class IKSolution:
    """
    @brief 单条候选解（6 / 7 轴的 ik_all、7 轴的 ik_arm_angle_samples 出参）。
    @note 1) q 为规范代表：配置限位时取限位窗口内的等价表示，未配置限位时折到 (-π, π]；
          2) arm_angle_rad 在 6 轴无臂角概念，恒为 kArmAngleNone；
          3) status 只表达奇异类型；限位由 limit_joint 单独表达，二者可同时出现；
          4) 同一候选多个奇异条件同时满足时按优先级只取一个：腕 → 肘 → 肩。
    """
    def __init__(self) -> None: ...
    q: List[float]  # 关节角 (deg，长度 = axes)
    form: int  # 形态编号（1..8）
    axes: int  # q 的有效长度（6 轴 6，7 轴 7）
    arm_angle_rad: Optional[float]  # 该解对应的 ψ (rad)；6 轴为 None
    limit_joint: int  # 首个越限关节号（1..轴数）；-1 = 限位内
    status: KinematicsStatus  # 候选奇异类型：OK / SINGULAR_WRIST / SINGULAR_ELBOW / SINGULAR_SHOULDER / SINGULAR_ARM_ANGLE
class IOtype:
    num: int  # IO板数量
    type: VectorString  # IO型号
    io_port_sum: List[List[int]]  # IO端口数量, 一维数组: [数字输入端口数量,数字输出端口数量,模拟输入端口数量,模拟输出端口数量]
class IoLevel:
    OFF: ClassVar[IoLevel]  # 输出关闭（低电平）
    ON: ClassVar[IoLevel]  # 输出打开（高电平）
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class IoResetType:
    REMOTE_IO: ClassVar[IoResetType]  # 远程IO复位
    MODE_STOP: ClassVar[IoResetType]  # 切模式停止
    PROGRAM_ERROR: ClassVar[IoResetType]  # 程序报错
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class JointLimit:
    """
    @brief 关节限位 (deg)。
    @note 数组长度 = 求解器轴数。
    """
    def __init__(self) -> None: ...
    min: float  # 下限 (deg)
    max: float  # 上限 (deg)，须大于 min
class KinematicsStatus:
    """
    @brief 本地运动学的求解状态（正逆解统一的返回值）。
    @note 1) 正逆解统一以本枚举为返回值，不用 Result 码；
          2) 成功状态：OK、SINGULAR_WRIST / SINGULAR_ELBOW / SINGULAR_SHOULDER /
          SINGULAR_ARM_ANGLE、BRANCH_SWITCHED，均写出出参；
          3) BRANCH_SWITCHED 在默认路径也可能返回；其余细化状态（SINGULAR_ELBOW /
          SINGULAR_SHOULDER / SINGULAR_ARM_ANGLE）仅在显式修改对应 IKOptions 字段时返回；
          4) NOT_CONVERGED 指数值精修未收敛；
          5) PARAM_ERR 表示入参 / 模型非法，此时正逆解都不改写出参。
    """
    OK: ClassVar[KinematicsStatus]  # 成功：解在限位内且非奇异邻域
    SINGULAR_WRIST: ClassVar[KinematicsStatus]  # 成功：处于腕奇异邻域（6 轴 |sin(q5)| < 1e-6；7 轴 |sin(q6)| < 1e-6）
    UNREACHABLE: ClassVar[KinematicsStatus]  # 失败：目标位置超出可达范围（闭式分支不存在）
    NO_SOLUTION: ClassVar[KinematicsStatus]  # 失败：指定 form / ψ 的分支无解
    LIMIT_EXCEEDED: ClassVar[KinematicsStatus]  # 失败：存在几何解但全部候选越界
    NOT_CONVERGED: ClassVar[KinematicsStatus]  # 失败：数值精修未收敛
    SINGULAR_ELBOW: ClassVar[KinematicsStatus]  # 成功：肘奇异（解仍有效）
    SINGULAR_SHOULDER: ClassVar[KinematicsStatus]  # 成功：肩奇异（解仍有效）
    SINGULAR_ARM_ANGLE: ClassVar[KinematicsStatus]  # 成功：7 轴 ψ 无定义（参考平面退化 / 上臂共线），解仍有效
    BRANCH_SWITCHED: ClassVar[KinematicsStatus]  # 成功：解有效但与参考构型不同支（仅 PREFER_FORM）
    PARAM_ERR: ClassVar[KinematicsStatus]  # 失败：入参 / 模型非法
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class LogLevel:
    DEBUG: ClassVar[LogLevel]  # 调试
    INFO: ClassVar[LogLevel]  # 一般（默认）
    WARNING: ClassVar[LogLevel]  # 警告
    ERROR: ClassVar[LogLevel]  # 仅错误
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class ModbusMasterParameter:
    type: int  # 主站类型 "TCP","RTU"
    startAddress: int  # false:起始地址为1；true:起始地址为0
    TCP: ModbusTCPParameter
    RTU: ModbusRTUParameter
class ModbusRTUParameter:
    slaveId: int  # 从站号
    port: int  # 端口
    baudrate: int  # 波特率
    checkBit: str  # 奇偶校验位"None","Even","Odd"
    dataBit: int  # 数据位,5,6,7,8
    stopBit: int  # 停止位,1,2
class ModbusTCPParameter:
    IP: str
    port: int
    endian_type: int  # 浮点数字节序类型，默认 1
class MoveCmd:
    """
    移动指令参数（robot_movej / robot_movel / robot_extra_movej /
    robot_extra_movel / queue_motion_push_back_* / job_insert_move* 共用）

    @attention 关节插补（MoveJ）与直线/圆弧/样条插补（MoveL / MoveC / MoveS）
    共用本结构体，但 velocity 语义不同：关节插补为速度百分比（单位 %），
    直线类插补为末端线速度（单位 mm/s），两者的取值范围也不同（见字段说明），
    混用会导致速度与预期相差数量级。
    @note 单独下发 MoveJ（robot_movej）时只能使用数值点位
    （targetPosType = PosType::data）；作业文件运行模式下只支持变量点位。
    """
    targetPosType: PosType  # 目标位置类型：data 数值点位 / PType、GPType 等变量点位
    targetPosValue: VectorDouble  # 长度 14（前 7 位本体，后 7 位外部轴）
    targetPosName: str  # 点位名/变量名，如 "GP0001"
    coord: Union[int, Coord]  # 坐标系：0 关节 / 1 直角 / 2 工具 / 3 用户
    velocity: float  # 关节插补(MoveJ)：速度百分比 % (1,100]；直线类插补(MoveL/MoveC/MoveS)：末端线速度 mm/s (1,1000]
    acc: float  # 加速度百分比 % (1,100]
    dec: float  # 减速度百分比 % (1,100]
    pl: int  # 平滑参数 [0,5]，0 表示精确到达
class PayloadParamBySensor:
    payloadMass: float  # 负载质量 (kg)
    payloadMassCenterX: float  # 负载质心X (mm)
    payloadMassCenterY: float  # 负载质心Y (mm)
    payloadMassCenterZ: float  # 负载质心Z (mm)
class PosType:
    data: ClassVar[PosType]  # 自定义数组
    PType: ClassVar[PosType]
    E_TYPE: ClassVar[PosType]
    RP_TYPE: ClassVar[PosType]
    AP_TYPE: ClassVar[PosType]
    GPType: ClassVar[PosType]  # 系统内置的全局点位 GP001 只含机器人本体的点位
    GEType: ClassVar[PosType]  # 系统内置的全局点位 GE001 含外部轴的机器人点位
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class Result:
    SUCCESS: ClassVar[Result]
    RECEIVE_FAILED: ClassVar[Result]
    DISCONNECT: ClassVar[Result]
    PARAM_ERR: ClassVar[Result]
    OPERATION_NOT_ALLOWED: ClassVar[Result]
    EXCEPTION: ClassVar[Result]
    TIMEOUT: ClassVar[Result]
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class RobotDHParam:
    alpha: VectorDouble  # 1-7轴DH参数alpha，单位：deg（6轴机型第7项不使用）
    a: VectorDouble  # 1-7轴DH参数a，单位：mm（6轴机型第7项不使用）
    theta: VectorDouble  # 1-7轴DH参数theta，单位：deg（6轴机型第7项不使用）
    d: VectorDouble  # 1-7轴DH参数d，单位：mm（6轴机型第7项不使用）
    eulerAngle: int  # 欧拉角模式
    mountingAngle: float  # 机器人安装角度，单位：deg
class RobotJointParam:
    angleToDistance: float  # 关节角度转距离转换比
    angleToDistanceUnit: int  # 转换比单位枚举值
    axisDirection: int  # 关节轴正方向
    encodeResolutionUnit: str  # 编码器分辨率单位文本
    encoderResolution: int  # 编码器分辨率数值
    maxAcc: float  # 最大加速度
    maxAccJerk: float  # 最大加加速度
    maxDec: float  # 最大减速度
    maxDecJerk: float  # 最大减加速度
    maxPos: float  # 正向软限位
    maxRotSpeed: float  # 最大转速
    minPos: float  # 负向软限位
    motorDirection: int  # 电机方向
    ratedRotSpeed: float  # 电机额定转速
    reduceRatio: float  # 减速比
    reduceRatioEnable: bool  # 是否启用减速比
    reverseClearance: float  # 反向间隙
class RobotMode:
    TEACH: ClassVar[RobotMode]  # 示教模式
    REMOTE: ClassVar[RobotMode]  # 远程模式
    RUN: ClassVar[RobotMode]  # 运行模式
    NONE: ClassVar[RobotMode]  # 无效值
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class RobotModel6:
    """
    @brief 本地机器人模型（当前提供运动学求解；轴数编译期固定）。
    @note 1) 仅 6 轴与 7 轴两套实例，其他轴数在编译期报错；
          2) 构造时接管连杆参数与限位；工具手由 set_tool 设置（默认恒等 = 无工具手）；
          3) 除 set_tool 外对象无可变状态：const 方法可并发调用、不分配堆内存、不抛异常（出参为
          std::vector 的入口除外）；set_tool 改写内部状态，不得与并发的解算调用同时进行。
    @attention 构造不校验入参合法性（不抛异常），非法模型由 is_valid() 报告、调用时返回 PARAM_ERR。
    """
    @overload
    def __init__(self, links: List[DHLink]) -> None: ...
    @overload
    def __init__(self, links: List[DHLink], limits: List[JointLimit]) -> None: ...
    axes: ClassVar[int]  # 轴数
    links: List[DHLink]  # 连杆参数数组
    has_limits: bool  # true 表示逆解会做限位校验
    def is_valid(self) -> bool:
        """
        @brief 模型是否合法。
        @note 判据：连杆参数为有限值；带限位时每轴 min < max 且限位为有限值。不合法时构造照常完成，
        但正逆解一律返回 PARAM_ERR。
        @return true 合法
        """
    def set_tool(self, tool: List[float]) -> KinematicsStatus:
        """
        @brief 设置工具手变换（TCP 相对法兰）。
        @note 1) 入参是工具末端坐标系在法兰坐标系中的位姿，6 元素 [X, Y, Z, A, B, C]（位移 mm、姿态角
              rad）；全零表示无工具手（恒等变换，也是构造后的默认值）；
              2) 设置后 fk 输出工具末端（TCP）位姿；ik / ik_all /
              ik_arm_angle_samples / arm_angle_ranges 的位姿入参按工具末端位姿解释；
              arm_angle_of 与工具手无关；
              3) 本接口改写对象内部状态：不得与并发的解算调用同时进行。
        @param[in] tool 工具手位姿 [X, Y, Z, A, B, C]（mm + rad），全零 = 无工具手
        @return OK=成功；PARAM_ERR=入参含非有限值（此时不改写当前工具手）
        """
    tool: List[float]  # 工具手位姿 [X, Y, Z, A, B, C]（mm + rad）；未设置时全零
    def fk(self, joints: List[float]) -> Tuple:
        """
        @brief 正运动学解算：关节角 → 基坐标系位姿。
        @note 1) 纯计算，不校验关节是否在限位内（正解在限位外同样有定义）；
              2) 模型量级异常时返回 PARAM_ERR，不外泄 inf / NaN；
              3) 设置了工具手时为工具末端位姿、未设置时为法兰位姿（见 set_tool）。
        @param[in] joints 关节角 (deg，长度 = 轴数)
        @param[out] pose 位姿，6 元素 [X, Y, Z, A, B, C]（mm + rad）；未成功时不被改写
        @return OK=成功；PARAM_ERR=入参 / 模型非法（正解不涉及分支与限位校验）
        """
    def ik(self, pose: List[float], reference_joints: List[float], options: Optional[IKOptions] = ...) -> Tuple:
        """
        @brief 逆运动学解算（显式求解参数）。
        @note 1) opts.form ∈ [1,8] 为分支编号 4*肩 + 2*肘 + 腕 + 1（逐值含义见《SDK 使用说明文档》
              「本地运动学接口」），此时 branch_policy 不参与选支，但仍控制相位 2；
              2) opts.branch_policy = PREFER_FORM（默认）：优先沿用 ref_joints 的 form；无同支解时
              换支并返回 BRANCH_SWITCHED；同支解与参考点距离超过 0.25 rad 时改取更近候选（可能
              同支），若换支则返回 BRANCH_SWITCHED（解有效）；LOCK_FORM：同支无解时返回该次求解
              的失败状态（NO_SOLUTION / LIMIT_EXCEEDED / UNREACHABLE / NOT_CONVERGED），不写出、
              不换支；
              3) 默认路径可能返回 BRANCH_SWITCHED；SINGULAR_ELBOW / SINGULAR_SHOULDER /
              SINGULAR_ARM_ANGLE 仅在显式修改对应字段时返回，多个条件同时满足
              按优先级只返回一个：腕 → ψ 无定义（自由 ψ）→ 肘 → 肩 → BRANCH_SWITCHED → OK；
              4) opts.psi_samples 控制 7 轴末级全周网格点数，仅 branch_policy = NEAREST 生效
              （0 = 不做全周网格），取值 [0, kDefaultPsiSamples]；
              5) 6 轴指定有限 ψ 返回 PARAM_ERR；ref_joints 的 form 无法唯一判定（分支重合位形）时
              PREFER_FORM / LOCK_FORM 退化为 NEAREST 选支，仍不做相位 2；
              6) 本地逆解仅支持闭式结构（标准球腕 6 轴 / S-R-S 7 轴），结构不覆盖时返回
              NO_SOLUTION；「存在几何解但全部候选越限」返回 LIMIT_EXCEEDED，优先于 NO_SOLUTION。
        @param[in] pose 目标位姿，6 元素 [X, Y, Z, A, B, C]（mm + rad）；工具手语义见 set_tool
        @param[in] ref_joints 参考关节角 (deg，长度 = 轴数)，用于自动选解与等效角归一
        @param[in] opts 求解参数；默认构造 = 默认重载行为
        @param[out] joints 关节角 (deg，长度 = 轴数)；未成功时不被改写
        @return OK / SINGULAR_* / BRANCH_SWITCHED=成功；其余取值为失败（区分见 KinematicsStatus）；
        PARAM_ERR=入参 / 模型非法（含 form / ψ / psi_samples 越界）
        """
    def arm_angle_of(self, joints: List[float]) -> Tuple:
        """
        @brief 关节角 → 臂角 ψ（仅 7 轴）。
        @note 1) 本接口是 ψ 定义的唯一权威实现；ψ 取值域 [-π, π)（rad，任意 2π 等价表示合法）；
              2) ψ 无定义时返回 NO_SOLUTION：参考平面退化（û ∥ z）、上臂与肩心-腕心连线共线（肘全伸 /
              全折），或结构不在闭式覆盖内（7 轴非 S-R-S 或上臂-前臂等长）；
              3) 6 轴无冗余自由度 → PARAM_ERR。
        @param[in] joints 关节角 (deg，长度 = 轴数)
        @param[out] arm_angle_rad 臂角 (rad)；未成功时不被改写
        @return OK=成功；NO_SOLUTION=ψ 无定义；PARAM_ERR=6 轴调用 / 模型或入参非法
        """
    def ik_all(self, pose: List[float], arm_angle_rad: Optional[float] = ..., include_out_of_limit: bool = False) -> Tuple:
        """
        @brief 逆运动学全解：6 轴返回全部候选分支，7 轴求解目标位姿在给定臂角下的全部候选分支。
        @note 1) 6 轴：写入全部存在的分支（≤ 8 支，form 编号定义同 ik）；指定臂角时被忽略——注意
              与本类 ik 有意不同：后者对 6 轴给有限臂角返回 PARAM_ERR；
              2) 7 轴：写入指定 ψ 下的 ≤ kMaxBranches 支（ψ 是硬约束）；默认 kArmAngleNone（NaN）代表
              未指定 → PARAM_ERR；
              3) 默认只写入限位内且收敛的解，按 form 升序，q 为规范代表；条数可小于 8（个别分支在该
              位姿不存在，如腕奇异时退化），不是错误；
              4) include_out_of_limit = true 时越限候选也写入：limit_joint 给出首个越限关节号
              （1..DOF），-1 表示限位内；status 表达该候选的奇异类型，与限位信息互不覆盖；
              5) 聚合返回值：只要有任一写入候选处于限位内，即按现有语义返回 OK / SINGULAR_WRIST；
              全部写入候选越限时返回 LIMIT_EXCEEDED（此时 out 仍非空，是诊断用途）；
              6) 失败时 out 为空；本接口不标 noexcept，需要零分配可先 out.reserve(kMaxBranches)。
        @param[in] pose 目标位姿，6 元素 [X, Y, Z, A, B, C]（mm + rad）；工具手语义见 set_tool
        @param[out] out 候选解集，按 form 升序；失败时为空
        @param[in] arm_angle_rad 臂角 ψ (rad)，仅 7 轴有意义；默认 kArmAngleNone（NaN）表示未指定
        @param[in] include_out_of_limit 是否写出越限候选（默认 false，保持原行为）
        @return OK=成功；SINGULAR_WRIST=成功且至少一支处于腕奇异邻域；LIMIT_EXCEEDED=候选全部越限
        或不存在限位内解；UNREACHABLE / NO_SOLUTION / NOT_CONVERGED=求解失败；PARAM_ERR=入参 / 模型
        非法、或 7 轴未指定臂角
        """
    def ik_arm_angle_samples(self, pose: List[float], lo: float, hi: float, step: float) -> Tuple:
        """
        @brief ψ ∈ [lo, hi] 内按 step 采样并逐点求分支（离散采样，非全集）。仅 7 轴。
        @note 1) 采样点为 ψ_j = lo + j·step，j = 0 .. floor((hi - lo) / step + 1e-12)，不额外补 hi（hi
              只界定范围）；出参 arm_angle_rad 原样回显采样值，lo / hi 超出 [-π, π) 时不折叠；
              2) 每个采样点的全部支（≤ 8）都写入，按 (ψ, form) 升序；q 为规范代表；
              3) 条数不可预知，失败时 out 为空；本接口不标 noexcept（std::vector 会分配）；
              4) 采样点数超过 kMaxSamplePoints 时返回 PARAM_ERR。
        @param[in] pose 目标位姿，6 元素 [X, Y, Z, A, B, C]（mm + rad）；工具手语义见 set_tool
        @param[out] out 采样解集，按 (ψ, form) 升序；失败时为空
        @param[in] lo 下界 (rad)
        @param[in] hi 上界 (rad)
        @param[in] step 步长 (rad)，须 > 0
        @return OK=成功；SINGULAR_WRIST=成功且至少一支处于腕奇异邻域；UNREACHABLE / NO_SOLUTION /
        LIMIT_EXCEEDED / NOT_CONVERGED=求解失败；PARAM_ERR=入参 / 模型非法、或 6 轴调用
        """
    def arm_angle_ranges(self, pose: List[float]) -> Tuple:
        """
        @brief 限位约束下的 ψ 可行区间集合（仅 7 轴；避障主入口）。
        @note 1) 一次返回全部 8 个 form 的区间，每条自带 form 标签、不跨 form 合并；
              2) 闭区间、按 (form, lo) 升序；同一 form 的多个可行段互不相邻（其间至少隔一个扫描样本的
              不可行带）；跨 ±π 的段拆成 [lo, π] 与 [-π, hi] 两条（端点原因 WRAP）；整圈可行（如未配置
              限位）时给出一条 lo = -π、hi = π 的段（两端 WRAP）；允许空结果（该位姿下所有 form 都无
              可行 ψ，不是错误）；
              3) 条数不可预知，失败时 out 为空；本接口不标 noexcept（std::vector 会分配）；
              4) 按 ψ 全周网格扫描 + 边界二分，窄于网格步长的可行 / 不可行段可能漏检；属规划 / 离线
              路径（非实时），耗时与缓存建议见《SDK 使用说明文档》「本地运动学接口」章节。
        @param[in] pose 目标位姿，6 元素 [X, Y, Z, A, B, C]（mm + rad）；工具手语义见 set_tool
        @param[out] out ψ 可行区间，按 (form, lo) 升序；失败时为空
        @return OK=成功；UNREACHABLE=位置不可达；NO_SOLUTION=ψ 无定义；PARAM_ERR=入参 / 模型非法、
        或 6 轴调用
        """
class RobotModel7:
    """
    @brief 本地机器人模型（当前提供运动学求解；轴数编译期固定）。
    @note 1) 仅 6 轴与 7 轴两套实例，其他轴数在编译期报错；
          2) 构造时接管连杆参数与限位；工具手由 set_tool 设置（默认恒等 = 无工具手）；
          3) 除 set_tool 外对象无可变状态：const 方法可并发调用、不分配堆内存、不抛异常（出参为
          std::vector 的入口除外）；set_tool 改写内部状态，不得与并发的解算调用同时进行。
    @attention 构造不校验入参合法性（不抛异常），非法模型由 is_valid() 报告、调用时返回 PARAM_ERR。
    """
    @overload
    def __init__(self, links: List[DHLink]) -> None: ...
    @overload
    def __init__(self, links: List[DHLink], limits: List[JointLimit]) -> None: ...
    axes: ClassVar[int]  # 轴数
    links: List[DHLink]  # 连杆参数数组
    has_limits: bool  # true 表示逆解会做限位校验
    def is_valid(self) -> bool:
        """
        @brief 模型是否合法。
        @note 判据：连杆参数为有限值；带限位时每轴 min < max 且限位为有限值。不合法时构造照常完成，
        但正逆解一律返回 PARAM_ERR。
        @return true 合法
        """
    def set_tool(self, tool: List[float]) -> KinematicsStatus:
        """
        @brief 设置工具手变换（TCP 相对法兰）。
        @note 1) 入参是工具末端坐标系在法兰坐标系中的位姿，6 元素 [X, Y, Z, A, B, C]（位移 mm、姿态角
              rad）；全零表示无工具手（恒等变换，也是构造后的默认值）；
              2) 设置后 fk 输出工具末端（TCP）位姿；ik / ik_all /
              ik_arm_angle_samples / arm_angle_ranges 的位姿入参按工具末端位姿解释；
              arm_angle_of 与工具手无关；
              3) 本接口改写对象内部状态：不得与并发的解算调用同时进行。
        @param[in] tool 工具手位姿 [X, Y, Z, A, B, C]（mm + rad），全零 = 无工具手
        @return OK=成功；PARAM_ERR=入参含非有限值（此时不改写当前工具手）
        """
    tool: List[float]  # 工具手位姿 [X, Y, Z, A, B, C]（mm + rad）；未设置时全零
    def fk(self, joints: List[float]) -> Tuple:
        """
        @brief 正运动学解算：关节角 → 基坐标系位姿。
        @note 1) 纯计算，不校验关节是否在限位内（正解在限位外同样有定义）；
              2) 模型量级异常时返回 PARAM_ERR，不外泄 inf / NaN；
              3) 设置了工具手时为工具末端位姿、未设置时为法兰位姿（见 set_tool）。
        @param[in] joints 关节角 (deg，长度 = 轴数)
        @param[out] pose 位姿，6 元素 [X, Y, Z, A, B, C]（mm + rad）；未成功时不被改写
        @return OK=成功；PARAM_ERR=入参 / 模型非法（正解不涉及分支与限位校验）
        """
    def ik(self, pose: List[float], reference_joints: List[float], options: Optional[IKOptions] = ...) -> Tuple:
        """
        @brief 逆运动学解算（显式求解参数）。
        @note 1) opts.form ∈ [1,8] 为分支编号 4*肩 + 2*肘 + 腕 + 1（逐值含义见《SDK 使用说明文档》
              「本地运动学接口」），此时 branch_policy 不参与选支，但仍控制相位 2；
              2) opts.branch_policy = PREFER_FORM（默认）：优先沿用 ref_joints 的 form；无同支解时
              换支并返回 BRANCH_SWITCHED；同支解与参考点距离超过 0.25 rad 时改取更近候选（可能
              同支），若换支则返回 BRANCH_SWITCHED（解有效）；LOCK_FORM：同支无解时返回该次求解
              的失败状态（NO_SOLUTION / LIMIT_EXCEEDED / UNREACHABLE / NOT_CONVERGED），不写出、
              不换支；
              3) 默认路径可能返回 BRANCH_SWITCHED；SINGULAR_ELBOW / SINGULAR_SHOULDER /
              SINGULAR_ARM_ANGLE 仅在显式修改对应字段时返回，多个条件同时满足
              按优先级只返回一个：腕 → ψ 无定义（自由 ψ）→ 肘 → 肩 → BRANCH_SWITCHED → OK；
              4) opts.psi_samples 控制 7 轴末级全周网格点数，仅 branch_policy = NEAREST 生效
              （0 = 不做全周网格），取值 [0, kDefaultPsiSamples]；
              5) 6 轴指定有限 ψ 返回 PARAM_ERR；ref_joints 的 form 无法唯一判定（分支重合位形）时
              PREFER_FORM / LOCK_FORM 退化为 NEAREST 选支，仍不做相位 2；
              6) 本地逆解仅支持闭式结构（标准球腕 6 轴 / S-R-S 7 轴），结构不覆盖时返回
              NO_SOLUTION；「存在几何解但全部候选越限」返回 LIMIT_EXCEEDED，优先于 NO_SOLUTION。
        @param[in] pose 目标位姿，6 元素 [X, Y, Z, A, B, C]（mm + rad）；工具手语义见 set_tool
        @param[in] ref_joints 参考关节角 (deg，长度 = 轴数)，用于自动选解与等效角归一
        @param[in] opts 求解参数；默认构造 = 默认重载行为
        @param[out] joints 关节角 (deg，长度 = 轴数)；未成功时不被改写
        @return OK / SINGULAR_* / BRANCH_SWITCHED=成功；其余取值为失败（区分见 KinematicsStatus）；
        PARAM_ERR=入参 / 模型非法（含 form / ψ / psi_samples 越界）
        """
    def arm_angle_of(self, joints: List[float]) -> Tuple:
        """
        @brief 关节角 → 臂角 ψ（仅 7 轴）。
        @note 1) 本接口是 ψ 定义的唯一权威实现；ψ 取值域 [-π, π)（rad，任意 2π 等价表示合法）；
              2) ψ 无定义时返回 NO_SOLUTION：参考平面退化（û ∥ z）、上臂与肩心-腕心连线共线（肘全伸 /
              全折），或结构不在闭式覆盖内（7 轴非 S-R-S 或上臂-前臂等长）；
              3) 6 轴无冗余自由度 → PARAM_ERR。
        @param[in] joints 关节角 (deg，长度 = 轴数)
        @param[out] arm_angle_rad 臂角 (rad)；未成功时不被改写
        @return OK=成功；NO_SOLUTION=ψ 无定义；PARAM_ERR=6 轴调用 / 模型或入参非法
        """
    def ik_all(self, pose: List[float], arm_angle_rad: Optional[float] = ..., include_out_of_limit: bool = False) -> Tuple:
        """
        @brief 逆运动学全解：6 轴返回全部候选分支，7 轴求解目标位姿在给定臂角下的全部候选分支。
        @note 1) 6 轴：写入全部存在的分支（≤ 8 支，form 编号定义同 ik）；指定臂角时被忽略——注意
              与本类 ik 有意不同：后者对 6 轴给有限臂角返回 PARAM_ERR；
              2) 7 轴：写入指定 ψ 下的 ≤ kMaxBranches 支（ψ 是硬约束）；默认 kArmAngleNone（NaN）代表
              未指定 → PARAM_ERR；
              3) 默认只写入限位内且收敛的解，按 form 升序，q 为规范代表；条数可小于 8（个别分支在该
              位姿不存在，如腕奇异时退化），不是错误；
              4) include_out_of_limit = true 时越限候选也写入：limit_joint 给出首个越限关节号
              （1..DOF），-1 表示限位内；status 表达该候选的奇异类型，与限位信息互不覆盖；
              5) 聚合返回值：只要有任一写入候选处于限位内，即按现有语义返回 OK / SINGULAR_WRIST；
              全部写入候选越限时返回 LIMIT_EXCEEDED（此时 out 仍非空，是诊断用途）；
              6) 失败时 out 为空；本接口不标 noexcept，需要零分配可先 out.reserve(kMaxBranches)。
        @param[in] pose 目标位姿，6 元素 [X, Y, Z, A, B, C]（mm + rad）；工具手语义见 set_tool
        @param[out] out 候选解集，按 form 升序；失败时为空
        @param[in] arm_angle_rad 臂角 ψ (rad)，仅 7 轴有意义；默认 kArmAngleNone（NaN）表示未指定
        @param[in] include_out_of_limit 是否写出越限候选（默认 false，保持原行为）
        @return OK=成功；SINGULAR_WRIST=成功且至少一支处于腕奇异邻域；LIMIT_EXCEEDED=候选全部越限
        或不存在限位内解；UNREACHABLE / NO_SOLUTION / NOT_CONVERGED=求解失败；PARAM_ERR=入参 / 模型
        非法、或 7 轴未指定臂角
        """
    def ik_arm_angle_samples(self, pose: List[float], lo: float, hi: float, step: float) -> Tuple:
        """
        @brief ψ ∈ [lo, hi] 内按 step 采样并逐点求分支（离散采样，非全集）。仅 7 轴。
        @note 1) 采样点为 ψ_j = lo + j·step，j = 0 .. floor((hi - lo) / step + 1e-12)，不额外补 hi（hi
              只界定范围）；出参 arm_angle_rad 原样回显采样值，lo / hi 超出 [-π, π) 时不折叠；
              2) 每个采样点的全部支（≤ 8）都写入，按 (ψ, form) 升序；q 为规范代表；
              3) 条数不可预知，失败时 out 为空；本接口不标 noexcept（std::vector 会分配）；
              4) 采样点数超过 kMaxSamplePoints 时返回 PARAM_ERR。
        @param[in] pose 目标位姿，6 元素 [X, Y, Z, A, B, C]（mm + rad）；工具手语义见 set_tool
        @param[out] out 采样解集，按 (ψ, form) 升序；失败时为空
        @param[in] lo 下界 (rad)
        @param[in] hi 上界 (rad)
        @param[in] step 步长 (rad)，须 > 0
        @return OK=成功；SINGULAR_WRIST=成功且至少一支处于腕奇异邻域；UNREACHABLE / NO_SOLUTION /
        LIMIT_EXCEEDED / NOT_CONVERGED=求解失败；PARAM_ERR=入参 / 模型非法、或 6 轴调用
        """
    def arm_angle_ranges(self, pose: List[float]) -> Tuple:
        """
        @brief 限位约束下的 ψ 可行区间集合（仅 7 轴；避障主入口）。
        @note 1) 一次返回全部 8 个 form 的区间，每条自带 form 标签、不跨 form 合并；
              2) 闭区间、按 (form, lo) 升序；同一 form 的多个可行段互不相邻（其间至少隔一个扫描样本的
              不可行带）；跨 ±π 的段拆成 [lo, π] 与 [-π, hi] 两条（端点原因 WRAP）；整圈可行（如未配置
              限位）时给出一条 lo = -π、hi = π 的段（两端 WRAP）；允许空结果（该位姿下所有 form 都无
              可行 ψ，不是错误）；
              3) 条数不可预知，失败时 out 为空；本接口不标 noexcept（std::vector 会分配）；
              4) 按 ψ 全周网格扫描 + 边界二分，窄于网格步长的可行 / 不可行段可能漏检；属规划 / 离线
              路径（非实时），耗时与缓存建议见《SDK 使用说明文档》「本地运动学接口」章节。
        @param[in] pose 目标位姿，6 元素 [X, Y, Z, A, B, C]（mm + rad）；工具手语义见 set_tool
        @param[out] out ψ 可行区间，按 (form, lo) 升序；失败时为空
        @return OK=成功；UNREACHABLE=位置不可达；NO_SOLUTION=ψ 无定义；PARAM_ERR=入参 / 模型非法、
        或 6 轴调用
        """
class RobotState:
    channel: int  # 查询的通道，最多9个通道
    mode: int  # 0-查询只回复一次 1-查询持续回复
    interval: int  # 仅mode = 1时有效，回复时间范围 [10,60000] ms
    position: int  # 0-关节坐标 1-基坐标
    posSum: int  # 当查询机械臂运动点位时，posNum为每帧数据回复的点位数目
    stop: bool  # 为true时停止持续发送
    ioState: bool  # 查询IO
    dataildmotionpos: bool  # 机械臂的运动点位
    programRunStatus: bool  # 运行状态
    servoStatus: bool  # 伺服状态
    operationMode: bool  # 操作模式，
    globalSpeed: bool  # 全局速度，
    syncPosition: bool  # 外部轴坐标
    jointSpeed: bool  # 关节速度
    jointTorque: bool  # 关节力矩
    ioPort: VectorString  # IO端口，可查询的最大数量不可大于IO实际个数 例子:[ “DI1”, “DI16”, “DO1”, “DO3”, “DO17”]
    optional: VectorString  # 查询运动点位返回的坐标类型 "ACS"-关节参数 "MCS"-基坐标参数 "time"-时间戳 "reset"-重置点位记录
class RobotType:
    NONE: ClassVar[RobotType]  # 未使用
    SIX_AXIS_SERIAL: ClassVar[RobotType]  # 六轴串联多关节
    FOUR_AXIS_SCARA: ClassVar[RobotType]  # 四轴 SCARA
    FOUR_AXIS_PALLETIZING: ClassVar[RobotType]  # 四轴码垛
    FOUR_AXIS_SERIAL: ClassVar[RobotType]  # 四轴机器人
    SINGLE_AXIS: ClassVar[RobotType]  # 一轴机器人
    FIVE_AXIS_SERIAL: ClassVar[RobotType]  # 五轴机器人
    SIX_AXIS_COLLABORATIVE: ClassVar[RobotType]  # 六轴协作
    TWO_AXIS_SCARA: ClassVar[RobotType]  # 二轴 SCARA
    THREE_AXIS_SCARA: ClassVar[RobotType]  # 三轴 SCARA
    THREE_AXIS_CARTESIAN: ClassVar[RobotType]  # 三轴直角机器人
    THREE_AXIS_SPECIAL: ClassVar[RobotType]  # 三轴直角异形一机器人
    SEVEN_AXIS_SERIAL: ClassVar[RobotType]  # 七轴串联多关节机器人
    SCARA_SPECIAL_1: ClassVar[RobotType]  # 四轴 SCARA 异型一机器人
    FOUR_AXIS_PALLETIZING_LEAD: ClassVar[RobotType]  # 四轴码垛丝杆机器人
    SIX_AXIS_SPRAY: ClassVar[RobotType]  # 六轴喷涂机器人
    FOUR_AXIS_POLAR: ClassVar[RobotType]  # 四轴极坐标异形机器人
    SIX_AXIS_SPECIAL_2: ClassVar[RobotType]  # 六轴异型二
    DELTA: ClassVar[RobotType]  # delta（四轴并联机器人）
    WINE_TANK: ClassVar[RobotType]  # 酒槽机型
    FOUR_AXIS_CARTESIAN_1: ClassVar[RobotType]  # 四轴直角异型一机器人
    FIVE_AXIS_HYBRID: ClassVar[RobotType]  # 五轴混动机器人
    FOUR_AXIS_SCARA_2: ClassVar[RobotType]  # 四轴 SCARA 异型 2
    SIX_AXIS_SPECIAL_3: ClassVar[RobotType]  # 六轴异型三
    BX_SCARA_SPECIAL: ClassVar[RobotType]  # 三轴 SCARA 异型 1
    DELTA_2D: ClassVar[RobotType]  # delta 2D 并联机器人模型
    THREE_AXIS_SERIAL_1: ClassVar[RobotType]  # 三轴串联异形一
    FIVE_AXIS_COLLAB: ClassVar[RobotType]  # 五轴协作机器人
    FOUR_AXIS_SCARA_3: ClassVar[RobotType]  # 四轴 SCARA 异型三机器人
    CBBARA: ClassVar[RobotType]  # 六轴串联-CBBARA
    FOUR_AXIS_ROTARY_COL: ClassVar[RobotType]  # 高椅立柱旋转四轴
    STEWART: ClassVar[RobotType]  # 六自由度上平台 Stewart 并联机器人
    FOUR_AXIS_YZCC: ClassVar[RobotType]  # 四轴 YZCC 机型
    SIX_AXIS_ZCCABC: ClassVar[RobotType]  # 六轴 ZCCABC 机型
    GANTRY_WELD: ClassVar[RobotType]  # 龙门焊接机型
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class RunState:
    STOP: ClassVar[RunState]  # 停止
    PAUSE: ClassVar[RunState]  # 暂停
    RUNNING: ClassVar[RunState]  # 运行
    NONE: ClassVar[RunState]  # 无效值
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class Sensor6DData:
    sensorConnected: bool
    fxData: float
    fyData: float
    fzData: float
    mxData: float
    myData: float
    mzData: float
    fxDataSubBase: float
    fyDataSubBase: float
    fzDataSubBase: float
    mxDataSubBase: float
    myDataSubBase: float
    mzDataSubBase: float
class SensorBaseParam:
    sensorMass: float  # 质量
    sensorMassCenterX: float  # X方向质心
    sensorMassCenterY: float  # Y方向质心
    sensorMassCenterZ: float  # Z方向质心
    saveZero: bool  # 是否已标零
class ServoLimits:
    """
    伺服限幅百分比 (0-100]。

    透传给 open_servoJ：v/sa/sj 分别对应关节速度/加速度/加加速度上限，
    100 表示不额外限幅（默认），数值越小闭环运动越保守。
    """
    v: float  # 关节速度限制百分比 (0-100)
    a: float  # 关节加速度限制百分比 (0-100)
    j: float  # 关节加加速度限制百分比 (0-100)
class ServoMovePara:
    clearBuffer: bool  # 是否清除之前未开始插补的点位
    targetMode: int  # 0 独立点 / 1 连续轨迹
    sendMode: int  # 0 一次传输全部 / 1 一次传输部分
    runMode: int  # 0 接收完再运动 / 1 边接边运动
    sum: int  # 总传输次数
    count: int  # 当前是第几次
    coord: int  # 0 关节 / 1 直角
    extMove: int  # 外部轴运动标志
    size: int  # 本次传输点位数
    pos: List[VectorDouble]  # 点位，二维[本次点数][7 维]，元素为 VectorDouble
    axisvel: List[VectorDouble]  # 轴速度，二维[本次点数][7 维]
    axisacc: List[VectorDouble]  # 轴加速度，二维[本次点数][7 维]
    timeStamp: VectorDouble  # 到达时间戳 (ms)
class ServoPointMovePara:
    end: bool  # 是否清除之前未开始的点位
    sum: int  # 总帧数
    count: int  # 当前帧
    pos: List[VectorDouble]  # 点位，二维[帧数][12 维：本体 7 + 外部轴 5]
class ServoState:
    STOP: ClassVar[ServoState]  # 停止状态
    READY: ClassVar[ServoState]  # 就绪状态
    ALARM: ClassVar[ServoState]  # 报警状态
    RUNNING: ClassVar[ServoState]  # 运行状态
    NONE: ClassVar[ServoState]  # 无效值
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class SixDimensionalForceCommunicationParams:
    sensorDragEnable: bool  # 传感器拖拽使能// 默认值通常为 true
    originDataInitialPara: int  # 原始数据初始参数
    sensorCommunicationType: int  # 通讯类型 (0: EtherCAT, 1: Modbus RTU, 2: Modbus TCP)
    startupAutoConnectSensor: bool  # 启动自动连接传感器
    YDirection: int  # Y 方向
    ZDirection: int  # Z 方向
    etherCat_mapNum: int  # EtherCAT 参数
    modbus_rtu_slaveID: int
    modbus_rtu_port: int
    modbus_rtu_baudRate: int
    modbus_rtu_addressType: int
    modbus_rtu_firstAddress: int
    modbus_rtu_addressNum: int
    modbus_rtu_endian: int
    modbus_rtu_checkBit: str
    modbus_rtu_dataBit: int
    modbus_rtu_stopBit: int
    modbus_tcp_IP: str
    modbus_tcp_port: int
    modbus_tcp_addressType: int
    modbus_tcp_firstAddress: int
    modbus_tcp_addressNum: int
    modbus_tcp_endian: int
class TeachType:
    JOG: ClassVar[TeachType]  # 点动
    DRAG: ClassVar[TeachType]  # 拖拽
    NONE: ClassVar[TeachType]  # 无效值
    def __int__(self) -> int: ...
    def __index__(self) -> int: ...
class ToolCoordinateRange:
    max_range_x: float  # X轴最大范围
    min_range_x: float  # X轴最小范围
    max_range_y: float  # Y轴最大范围
    min_range_y: float  # Y轴最小范围
    max_range_z: float  # Z轴最大范围
    min_range_z: float  # Z轴最小范围
    tool_hand_method: int  # 工具握持方式
class ToolParam:
    X: float  # X轴偏移，单位：mm
    Y: float  # Y轴偏移，单位：mm
    Z: float  # Z轴偏移，单位：mm
    A: float  # 绕A轴旋转，单位：度
    B: float  # 绕B轴旋转，单位：度
    C: float  # 绕C轴旋转，单位：度
    payloadMass: float  # 负载质量，单位：kg
    payloadInertia: float  # 负载惯量
    payloadMassCenter_X: float  # 负载质心X，单位：mm
    payloadMassCenter_Y: float  # 负载质心Y，单位：mm
    payloadMassCenter_Z: float  # 负载质心Z，单位：mm
    note: str  # 注释
    maxToolRangeX: float  # 工具干涉区最大X，单位：mm
    minToolRangeX: float  # 工具干涉区最小X，单位：mm
    maxToolRangeY: float  # 工具干涉区最大Y，单位：mm
    minToolRangeY: float  # 工具干涉区最小Y，单位：mm
    maxToolRangeZ: float  # 工具干涉区最大Z，单位：mm
    minToolRangeZ: float  # 工具干涉区最小Z，单位：mm
    toolHandMethod: int  # 工具手方式 0:控制点 1:立方体
class UserCoordParam:
    location_type: int  # 用户坐标类型 0 静态 / 1 联动 / 2 动态
    name: str  # 用户坐标名称
    position: VectorDouble  # 用户坐标参数 [X,Y,Z,A,B,C]
    related_type: int  # 联动对象类型 0 机器人 / 1 外部轴
    related_num: int  # 联动对象编号
    related_coord_type: int  # 联动坐标类型 0 直角 / 1 工具 / 2 用户
    related_coord_num: int  # 联动坐标编号
class VFDRunParam:
    dir: int  # 方向
    vel: int  # 速度
    acceleration: int  # 加速度
    deceleration: int  # 减速度
    independent_axis: bool  # 是否为主轴
class VFDState:
    motor_vel: int  # 电机转速
    motor_current: int  # 电机电流
    spindle_angle: float  # 主轴角度
class VectorDouble:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, l: List[float]) -> None: ...
    def __len__(self) -> int: ...
    def __getitem__(self, i: int) -> float: ...
    def __setitem__(self, i: int, x: float) -> None: ...
    def __iter__(self) -> Iterator[float]: ...
    def append(self, x: float) -> None: ...
    def push_back(self, x: float) -> None: ...
class VectorInt:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, l: List[int]) -> None: ...
    def __len__(self) -> int: ...
    def __getitem__(self, i: int) -> int: ...
    def __setitem__(self, i: int, x: int) -> None: ...
    def __iter__(self) -> Iterator[int]: ...
    def append(self, x: int) -> None: ...
    def push_back(self, x: int) -> None: ...
class VectorString:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, l: List[str]) -> None: ...
    def __len__(self) -> int: ...
    def __getitem__(self, i: int) -> str: ...
    def __setitem__(self, i: int, x: str) -> None: ...
    def __iter__(self) -> Iterator[str]: ...
    def append(self, x: str) -> None: ...
    def push_back(self, x: str) -> None: ...
class VectorVectorString:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, l: List[List[str]]) -> None: ...
    def __len__(self) -> int: ...
    def __getitem__(self, i: int) -> List[str]: ...
    def __setitem__(self, i: int, x: List[str]) -> None: ...
    def __iter__(self) -> Iterator[List[str]]: ...
    def append(self, x: List[str]) -> None: ...
    def push_back(self, x: List[str]) -> None: ...

# 常量/枚举值
BASE = ...  # type: ignore
BX_SCARA_SPECIAL = ...  # type: ignore
CBBARA = ...  # type: ignore
DELTA = ...  # type: ignore
DELTA_2D = ...  # type: ignore
DISCONNECT = ...  # type: ignore
DRAG = ...  # type: ignore
EXCEPTION = ...  # type: ignore
FIVE_AXIS_COLLAB = ...  # type: ignore
FIVE_AXIS_HYBRID = ...  # type: ignore
FIVE_AXIS_SERIAL = ...  # type: ignore
FOUR_AXIS_CARTESIAN_1 = ...  # type: ignore
FOUR_AXIS_PALLETIZING = ...  # type: ignore
FOUR_AXIS_PALLETIZING_LEAD = ...  # type: ignore
FOUR_AXIS_POLAR = ...  # type: ignore
FOUR_AXIS_ROTARY_COL = ...  # type: ignore
FOUR_AXIS_SCARA = ...  # type: ignore
FOUR_AXIS_SCARA_2 = ...  # type: ignore
FOUR_AXIS_SCARA_3 = ...  # type: ignore
FOUR_AXIS_SERIAL = ...  # type: ignore
FOUR_AXIS_YZCC = ...  # type: ignore
GANTRY_WELD = ...  # type: ignore
JOG = ...  # type: ignore
JOINT = ...  # type: ignore
MODE_STOP = ...  # type: ignore
NONE = ...  # type: ignore
OFF = ...  # type: ignore
ON = ...  # type: ignore
OPERATION_NOT_ALLOWED = ...  # type: ignore
PARAM_ERR = ...  # type: ignore
POINT_12 = ...  # type: ignore
POINT_15 = ...  # type: ignore
POINT_2 = ...  # type: ignore
POINT_20 = ...  # type: ignore
POINT_21 = ...  # type: ignore
POINT_6 = ...  # type: ignore
POINT_7 = ...  # type: ignore
POSITION = ...  # type: ignore
PROGRAM_ERROR = ...  # type: ignore
PosType_AP_TYPE = ...  # type: ignore
PosType_E_TYPE = ...  # type: ignore
PosType_GEType = ...  # type: ignore
PosType_GPType = ...  # type: ignore
PosType_PType = ...  # type: ignore
PosType_RP_TYPE = ...  # type: ignore
PosType_data = ...  # type: ignore
RECEIVE_FAILED = ...  # type: ignore
REMOTE = ...  # type: ignore
REMOTE_IO = ...  # type: ignore
RUN = ...  # type: ignore
SCARA_SPECIAL_1 = ...  # type: ignore
SEVEN_AXIS_SERIAL = ...  # type: ignore
SINGLE_AXIS = ...  # type: ignore
SIX_AXIS_COLLABORATIVE = ...  # type: ignore
SIX_AXIS_SERIAL = ...  # type: ignore
SIX_AXIS_SPECIAL_2 = ...  # type: ignore
SIX_AXIS_SPECIAL_3 = ...  # type: ignore
SIX_AXIS_SPRAY = ...  # type: ignore
SIX_AXIS_ZCCABC = ...  # type: ignore
STEWART = ...  # type: ignore
SUCCESS = ...  # type: ignore
TEACH = ...  # type: ignore
THREE_AXIS_CARTESIAN = ...  # type: ignore
THREE_AXIS_SCARA = ...  # type: ignore
THREE_AXIS_SERIAL_1 = ...  # type: ignore
THREE_AXIS_SPECIAL = ...  # type: ignore
TIMEOUT = ...  # type: ignore
TOOL = ...  # type: ignore
TORQUE = ...  # type: ignore
TWO_AXIS_SCARA = ...  # type: ignore
USER = ...  # type: ignore
WINE_TANK = ...  # type: ignore
