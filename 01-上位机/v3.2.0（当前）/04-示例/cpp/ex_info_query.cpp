/**
 * ex_info_query.cpp
 * @brief 相关信息查询接口（包括获取 SDK 版本、控制器连接/断开、当前坐标、
 *        运行状态、指定关节在基坐标系中的位置、DH 参数、六维力传感器数据、关节软件版本号、
 *        碰撞防护等级、电流环拖动示教灵敏度、工具坐标范围参数
 * @attention 确保机械臂供电正常、网络通信正常，
 * @note 运行步骤
 *       编译: cd build && cmake .. && make
 *       运行: ./ex_info_query
 */

#include <iostream>
#include <iomanip>
#include <thread>
#include <chrono>
#include "tl_api.h"

#ifdef _WIN32
#include <windows.h>
#endif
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

int main(int argc, char* argv[]) {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8);
#endif
    // 解析命令行参数: ./ex_info_query [-ip 192.168.1.13]，默认 192.168.1.13
    std::string ip = "192.168.1.13";
    for (int i = 1; i + 1 < argc; ++i) {
        if (std::string(argv[i]) == "-ip" || std::string(argv[i]) == "--ip") {
            ip = argv[i + 1];
            break;
        }
    }
    // 定义端口
    std::string port = "6001";
    
    // 获取 SDK 版本
    std::string version = tl::get_library_version();
    std::cout << "[INFO] SDK 版本: " << version << std::endl;

    // 连接控制器
    std::cout << "[INFO] 连接控制器..." << std::endl;
    auto socket_fd = tl::connect_robot(ip, port);
    if (socket_fd < 0) {
        std::cerr << "[ERROR] 连接失败，程序退出!"<< std::endl;
        return -1;
    }
    std::cout << "[INFO] 连接成功 (socket=" << socket_fd << ")" << std::endl;

    // 使能上电
    enable_servo(socket_fd);

    std::cout << std::endl;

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
    
    
    // 获取机械臂DH参数
    std::cout << "[INFO] **********获取机械臂DH参数**********" << std::endl;
    tl::RobotDHParam dh_params;
    ret = tl::get_robot_dh_param(socket_fd, dh_params);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取机械臂DH参数失败，程序退出!" << std::endl;
        return -1;
    }
    std::cout << "[INFO] 机械臂DH参数: ";
    std::cout << "alpha=[";
    for (int i = 0; i < 7; ++i) std::cout << (i ? "," : "") << dh_params.alpha[i];
    std::cout << "], a=[";
    for (int i = 0; i < 7; ++i) std::cout << (i ? "," : "") << dh_params.a[i];
    std::cout << "], theta=[";
    for (int i = 0; i < 7; ++i) std::cout << (i ? "," : "") << dh_params.theta[i];
    std::cout << "], d=[";
    for (int i = 0; i < 7; ++i) std::cout << (i ? "," : "") << dh_params.d[i];
    std::cout << "], eulerAngle=" << dh_params.eulerAngle
              << ", mountingAngle=" << dh_params.mountingAngle << std::endl;
    std::cout << std::endl;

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

    // ----查询六维力传感器数据----
    std::cout << "[INFO] **********查询六维力传感器数据**********" << std::endl;
    {
        tl::Sensor6DData sensor_data;
        ret = tl::get_sensor_6d_data(socket_fd, sensor_data);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取六维力传感器数据失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 六维力传感器数据:" << std::endl;
            std::cout << "  传感器连接状态: " << (sensor_data.sensorConnected ? "已连接" : "未连接") << std::endl;
            std::cout << "  原始数据 - Fx=" << sensor_data.fxData << ", Fy=" << sensor_data.fyData
                      << ", Fz=" << sensor_data.fzData << std::endl;
            std::cout << "  原始数据 - Mx=" << sensor_data.mxData << ", My=" << sensor_data.myData
                      << ", Mz=" << sensor_data.mzData << std::endl;
            std::cout << "  去皮数据 - Fx=" << sensor_data.fxDataSubBase << ", Fy=" << sensor_data.fyDataSubBase
                      << ", Fz=" << sensor_data.fzDataSubBase << std::endl;
            std::cout << "  去皮数据 - Mx=" << sensor_data.mxDataSubBase << ", My=" << sensor_data.myDataSubBase
                      << ", Mz=" << sensor_data.mzDataSubBase << std::endl;
        }
    }
    std::cout << std::endl;

    // ----查询指定关节位置----
    std::cout << "[INFO] **********查询指定关节位置（get_joint_position）**********" << std::endl;
    {
        int query_axis = 1;  // 查询 J1 轴在基坐标系中的位置
        std::vector<double> joint_pos;
        ret = tl::get_joint_position(socket_fd, query_axis, joint_pos);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 查询关节" << query_axis << "位置失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 关节" << query_axis << "位置: ";
            for (const auto& val : joint_pos) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
        }
    }
    std::cout << std::endl;

    // ----查询关节软件版本号----
    std::cout << "[INFO] **********查询关节软件版本号**********" << std::endl;
    {
        int query_axis = 1;  // 查询 J1 轴
        std::string joint_version;
        ret = tl::query_joint_software_version(socket_fd, query_axis, joint_version);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 查询关节" << query_axis << "软件版本号失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 关节" << query_axis << "软件版本号: " << joint_version << std::endl;
        }
    }
    std::cout << std::endl;

    // ----查询碰撞防护等级----
    std::cout << "[INFO] **********查询碰撞防护等级**********" << std::endl;
    {
        tl::CollisionPara collision_param;
        ret = tl::get_collision_detection_param(socket_fd, collision_param);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取碰撞防护参数失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 碰撞防护参数:" << std::endl;
            std::cout << "  指令位置响应时间: " << collision_param.position_delay_time_ms_value << " ms" << std::endl;
            std::cout << "  误差允许时间: " << collision_param.error_enable_time_ms_value << " ms" << std::endl;
            std::cout << "  机器人轴数: " << collision_param.axisum << std::endl;
            std::cout << "  碰撞检测阈值（点动）: ";
            for (const auto& val : collision_param.collisionDetection_teach) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
            std::cout << "  碰撞检测阈值（指令）: ";
            for (const auto& val : collision_param.collisionDetection_run) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
        }
    }
    std::cout << std::endl;

    // ----查询电流环拖动示教灵敏度----
    std::cout << "[INFO] **********查询电流环拖动示教灵敏度**********" << std::endl;
    {
        std::vector<double> friction_offsets;
        ret = tl::get_current_teach_sensitivity(socket_fd, friction_offsets);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取电流环拖动示教灵敏度失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 电流环拖动示教灵敏度 (J1~J6): ";
            for (const auto& val : friction_offsets) {
                std::cout << val << " ";
            }
            std::cout << std::endl;
        }
    }
    std::cout << std::endl;

    // ----查询工具坐标范围参数----
    std::cout << "[INFO] **********查询工具坐标范围参数**********" << std::endl;
    {
        int tool_number = 1;
        tl::ToolCoordinateRange range_param;
        ret = tl::get_tool_coordinate_range(socket_fd, tool_number, range_param);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取工具" << tool_number << "坐标范围参数失败，错误码: " << ret << std::endl;
        } else {
            std::cout << std::fixed << std::setprecision(4);
            std::cout << "[INFO] 工具" << tool_number << "坐标范围参数:" << std::endl;
            std::cout << "  X轴范围: [" << range_param.min_range_x
                      << ", " << range_param.max_range_x << "] mm" << std::endl;
            std::cout << "  Y轴范围: [" << range_param.min_range_y
                      << ", " << range_param.max_range_y << "] mm" << std::endl;
            std::cout << "  Z轴范围: [" << range_param.min_range_z
                      << ", " << range_param.max_range_z << "] mm" << std::endl;
            std::cout << "  工具握持方式: " << range_param.tool_hand_method << std::endl;
        }
    }
    std::cout << std::endl;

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

    // ----查询当前速度----
    std::cout << "[INFO] **********查询当前速度**********" << std::endl;
    {
        int current_speed = 0;
        ret = tl::get_speed(socket_fd, current_speed);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取当前速度失败，错误码: " << ret << std::endl;
        } else {
            std::cout << "[INFO] 当前速度: " << current_speed << " (0<speed≤100 百分比)" << std::endl;
        }
    }
    std::cout << std::endl;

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

    // ----查询各关节电机当前电流（天链伺服电流，仅本体轴）----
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

    // ----查询各关节电压（天链伺服电压，仅本体轴）----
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

    // 使能下电
    disable_servo(socket_fd);

    // 断开控制器连接
    std::cout << "[INFO] 断开控制器连接..." << std::endl;
    ret = tl::disconnect_robot(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 断开连接失败，程序退出!"<< std::endl;
        return -1;
    }
    std::cout << "[INFO] 断开连接成功" << std::endl;

    return 0;
}
