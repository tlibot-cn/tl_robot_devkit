/**
 * ex_coord_transform.cpp
 * @brief 坐标变换算法示例程序 —— 展示常用的坐标系转换接口，
 *        包括四元数/欧拉角/旋转矩阵互转、坐标系转换、
 *        基坐标/工具坐标/用户坐标三个坐标系的位姿互转（convert_cartesian_coord）
 *        以及三个坐标系的逆解与正解回验
 * @attention
 *   - 需要控制器连接正常、已上电
 *   - 可用命令行参数 -ip 指定控制器 IP（默认 192.168.1.13）
 * @note 运行步骤
 *       编译: cd examples/cpp && cmake --preset linux-native && cmake --build --preset linux-native
 *       运行: ./build/linux-native/ex_coord_transform
 */

#include "tl_api.h"
#include <iostream>
#include <iomanip>
#include <vector>
#include <string>
#include <cmath>
#include <thread>
#include <chrono>

#ifdef _WIN32
#include <windows.h>
#endif

// ============================================================
// 工具函数
// ============================================================

void print_result(const std::string& msg, int ret)
{
    if (ret == tl::Result::SUCCESS) {
        std::cout << "  [成功] " << msg << std::endl;
    } else {
        std::cout << "  [失败] " << msg << "，错误码: " << ret << std::endl;
    }
}

void print_separator(const std::string& title)
{
    std::cout << "\n========== " << title << " ==========" << std::endl;
}

/// @brief 打印 double 向量
void print_vector(const std::string& name, const std::vector<double>& v, int width = 6)
{
    std::cout << "  " << name << " [" << v.size() << "] = {";
    for (size_t i = 0; i < v.size(); ++i) {
        std::cout << std::fixed << std::setprecision(4) << v[i];
        if (i < v.size() - 1) std::cout << ", ";
    }
    std::cout << "}" << std::endl;
}

/// @brief 打印矩阵（行主序）
void print_matrix(const std::string& name, const std::vector<double>& m, int rows, int cols)
{
    std::cout << "  " << name << " [" << m.size() << "]:" << std::endl;
    for (int r = 0; r < rows; ++r) {
        std::cout << "    ";
        for (int c = 0; c < cols; ++c) {
            int idx = r * cols + c;
            if (idx < (int)m.size()) {
                std::cout << std::fixed << std::setprecision(4) << std::setw(10) << m[idx] << " ";
            }
        }
        std::cout << std::endl;
    }
}

/// @brief 计算并打印位姿误差（位置 mm + 姿态最小角差 rad，姿态角 2π 等价）
void print_pose_error(const std::vector<double>& a, const std::vector<double>& b)
{
    if (a.size() < 6 || b.size() < 6) {
        std::cout << "  位姿长度不足，跳过误差对比" << std::endl;
        return;
    }
    double pos_err = 0.0, att_err = 0.0;
    for (int i = 0; i < 3; ++i) {
        pos_err += fabs(a[i] - b[i]);
    }
    for (int i = 3; i < 6; ++i) {
        double d = fabs(a[i] - b[i]);
        d = fmod(d, 2.0 * M_PI);
        if (d > M_PI) d = 2.0 * M_PI - d;
        att_err += d;
    }
    std::cout << "  位置误差 [mm]: " << pos_err
              << "，姿态误差 [rad]: " << att_err << "（均应接近 0）" << std::endl;
}

// ============================================================
// 主函数
// ============================================================

int main(int argc, char* argv[])
{
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8);
#endif
    // 解析命令行参数: ./ex_coord_transform [-ip 192.168.1.13]，默认 192.168.1.13
    std::string ip = "192.168.1.13";
    for (int i = 1; i + 1 < argc; ++i) {
        if (std::string(argv[i]) == "-ip" || std::string(argv[i]) == "--ip") {
            ip = argv[i + 1];
            break;
        }
    }
    // ---- 获取 SDK 版本 ----
    {
        std::string version = tl::get_library_version();
        std::cout << "[信息] SDK 版本: " << version << std::endl;
    }

    // ---- 双端口连接 ----
    print_separator("连接控制器");
    tl::SOCKETFD sock = tl::connect_robot(ip, "6001");
    if (sock < 0) {
        std::cerr << "[ERROR] 连接 6001 端口失败" << std::endl;
        return -1;
    }
    tl::SOCKETFD sock_servo = tl::connect_robot(ip, "7000");
    if (sock_servo < 0) {
        std::cerr << "[ERROR] 连接 7000 端口失败" << std::endl;
        tl::disconnect_robot(sock);
        return -1;
    }
    std::cout << "[信息] 双端口连接成功 (6001=" << sock << ", 7000=" << sock_servo << ")" << std::endl;

    tl::Result ret;

    // ---- 上电（servoJ 需要上电状态）----
    {
        print_separator("清错与上电");
        tl::set_current_mode(sock, tl::RobotMode::TEACH);
        std::this_thread::sleep_for(std::chrono::milliseconds(300));
        tl::clear_error(sock);
        std::this_thread::sleep_for(std::chrono::milliseconds(300));
        tl::set_servo_poweroff(sock);
        std::this_thread::sleep_for(std::chrono::milliseconds(300));

        tl::ServoState servo_state;
        ret = tl::get_servo_state(sock, servo_state);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "[ERROR] 获取伺服状态失败: " << ret << std::endl;
            tl::disconnect_robot(sock);
            tl::disconnect_robot(sock_servo);
            return -1;
        }
        std::cout << "  [信息] 当前伺服状态: " << static_cast<int>(servo_state)
                  << " (STOP=停止 READY=就绪 ALARM=报警 RUNNING=运行)" << std::endl;

        if (servo_state == tl::ServoState::ALARM) {
            std::cerr << "[ERROR] 伺服处于报警状态，无法上电" << std::endl;
            tl::disconnect_robot(sock);
            tl::disconnect_robot(sock_servo);
            return -1;
        }

        if (servo_state != tl::ServoState::RUNNING) {
            std::cout << "  [信息] 伺服未运行，执行上电流程..." << std::endl;
            ret = tl::set_servo_state(sock, tl::ServoState::READY);
            if (ret != tl::Result::SUCCESS && ret != tl::Result::OPERATION_NOT_ALLOWED) {
                std::cerr << "[ERROR] 设置伺服就绪失败: " << ret << std::endl;
                tl::disconnect_robot(sock);
                tl::disconnect_robot(sock_servo);
                return -1;
            }
            std::this_thread::sleep_for(std::chrono::milliseconds(500));

            ret = tl::set_servo_poweron(sock);
            if (ret != tl::Result::SUCCESS) {
                std::cerr << "[ERROR] 上电失败: " << ret << std::endl;
                tl::disconnect_robot(sock);
                tl::disconnect_robot(sock_servo);
                return -1;
            }
            std::this_thread::sleep_for(std::chrono::seconds(2));
            std::cout << "  [信息] 上电成功" << std::endl;
        } else {
            std::cout << "  [信息] 伺服已运行 (servo_state=RUNNING)" << std::endl;
        }
    }

    // ============================================================
    // 1. 四元数 ↔ 欧拉角 (RPY) — 正反验证
    // ============================================================
    // 单位说明:
    //   四元数 [x, y, z, w]      — 无量纲（归一化）
    //   欧拉角 [roll, pitch, yaw] — 弧度 rad
    //   旋转矩阵 (3×3 行主序)     — 无量纲
    print_separator("四元数 ↔ 欧拉角");

    // 1a. 欧拉角 → 四元数 → 欧拉角（正反验证）
    {
        std::cout << "--- 1a. RPY ↔ 四元数 正反验证 ---" << std::endl;
        std::vector<double> rpy_in = {0.2, 0.3, 0.5}; // rad
        std::vector<double> quat, rpy_out;

        ret = tl::get_rpy2quat(sock, rpy_in, quat);
        print_result("tl::get_rpy2quat(RPY→四元数)", ret);
        if (ret != tl::Result::SUCCESS) return -1;
        print_vector("  输入欧拉角 [rad]", rpy_in);
        print_vector("  中间四元数 [x, y, z, w]", quat);

        ret = tl::get_quat2rpy(sock, quat, rpy_out);
        print_result("tl::get_quat2rpy(四元数→RPY)", ret);
        if (ret != tl::Result::SUCCESS) return -1;
        print_vector("  还原欧拉角 [rad]", rpy_out);

        if (rpy_out.size() >= 3 && rpy_in.size() >= 3) {
            double err = fabs(rpy_out[0] - rpy_in[0])
                       + fabs(rpy_out[1] - rpy_in[1])
                       + fabs(rpy_out[2] - rpy_in[2]);
            std::cout << "  正反变换误差 (应接近0): " << err << std::endl;
        }
    }

    // 1b. 欧拉角 → 旋转矩阵
    {
        std::cout << "\n--- 1b. get_rpy2r: 欧拉角转旋转矩阵 ---" << std::endl;
        std::vector<double> rpy = {0.0, 0.0, M_PI_2}; // rad
        std::vector<double> rot_mat;

        ret = tl::get_rpy2r(sock, rpy, rot_mat);
        print_result("get_rpy2r", ret);
        print_vector("输入欧拉角 [rad]", rpy);
        if (ret == tl::Result::SUCCESS) {
            print_matrix("输出旋转矩阵 (3x3, 行主序, 无量纲)", rot_mat, 3, 3);
        }
    }

    // ============================================================
    // 2. 位姿矩阵 ↔ 旋转矩阵 — 正反验证
    // ============================================================
    // 单位说明:
    //   旋转矩阵 R (3×3)     — 无量纲
    //   平移向量 T [Tx,Ty,Tz] — 毫米 mm
    //   位姿矩阵 TR (4×4)  — R 部分无量纲，T 部分单位 mm
    // 位姿矩阵 (行主序 16 元素):
    //   [Rxx Rxy Rxz Tx]  第 0 行
    //   [Ryx Ryy Ryz Ty]  第 1 行
    //   [Rzx Rzy Rzz Tz]  第 2 行
    //   [  0   0   0  1]  第 3 行
    print_separator("位姿矩阵 ↔ 旋转矩阵");

    // 2a. TR → R → TR（正反验证）
    {
        std::cout << "--- 2a. TR ↔ R 正反验证 ---" << std::endl;
        // 构造一个绕 Z 转 90°、平移 (100, 200, 300) mm 的位姿矩阵
        double cos90 = cos(M_PI_2), sin90 = sin(M_PI_2);
        std::vector<double> tr_in = {
            cos90, -sin90, 0.0, 100.0,
            sin90,  cos90, 0.0, 200.0,
            0.0,    0.0,   1.0, 300.0,
            0.0,    0.0,   0.0, 1.0
        };
        std::vector<double> R, tr_out;

        ret = tl::get_tr2r(sock, tr_in, R);
        print_result("tl::get_tr2r(TR→R)", ret);
        if (ret != tl::Result::SUCCESS) return -1;
        print_matrix("输入位姿矩阵 (4x4, R无量纲, T:mm)", tr_in, 4, 4);
        print_matrix("中间旋转矩阵 (3x3, 无量纲)", R, 3, 3);

        ret = tl::get_r2tr(sock, R, tr_out);
        print_result("tl::get_r2tr(R→TR)", ret);
        if (ret != tl::Result::SUCCESS) return -1;
        print_matrix("还原位姿矩阵 (4x4, R无量纲, T:mm)", tr_out, 4, 4);

        // 说明: get_tr2r 只提取旋转矩阵，平移 T 在此丢弃；
        // get_r2tr 的输入不含平移，还原出的 TR 平移部分恒为 0。
        // SDK 无 "R+T 构造 TR" 接口，完整位姿矩阵需由调用方自行拼装 T。
        std::cout << "  注: get_tr2r 仅输出旋转矩阵，平移 T 不参与往返；" << std::endl;
        std::cout << "      还原位姿矩阵的平移部分为 0，需调用方另行拼装。" << std::endl;

        // 对比旋转部分（TR→R→TR 链路仅保证旋转信息无损）
        // 注意: 行主序 4x4 中旋转块位于 0,1,2, 4,5,6, 8,9,10，
        //       位置 3/7/11 是平移列，不能按连续 0..8 遍历。
        if (tr_out.size() >= 16 && tr_in.size() >= 16) {
            const int rot_idx[9] = {0, 1, 2, 4, 5, 6, 8, 9, 10};
            double r_err = 0.0;
            for (int k = 0; k < 9; ++k) {
                r_err += fabs(tr_out[rot_idx[k]] - tr_in[rot_idx[k]]);
            }
            std::cout << "  旋转矩阵误差 (应接近0): " << r_err << std::endl;
        }
    }

    // ============================================================
    // 3. 正逆解相互验证（基坐标 / 工具坐标 / 用户坐标）
    // ============================================================
    // 对每个坐标系执行完整闭环: 当前关节角 --正解--> 该坐标系位姿 --逆解--> 关节角
    // 再用逆解关节角正解回验位姿一致性。以位姿回验为准（逆解可能返回不同形态的等价解）。
    // 单位约定: 关节角 [°]；位姿 [X,Y,Z,RX,RY,RZ]（mm + rad）。
    // 正/逆解由控制器解算，同一时刻内闭环自洽。
    // 纯数学解算，不驱动机械臂运动。
    print_separator("正逆解相互验证（基坐标 / 工具坐标 / 用户坐标）");
    {
        std::vector<double> cur_joints;
        ret = tl::get_current_position(sock, tl::Coord::JOINT, cur_joints);
        print_result("get_current_position(关节)", ret);
        if (ret != tl::Result::SUCCESS || cur_joints.size() < 6) {
            std::cerr << "[ERROR] 获取当前关节角失败，跳过正逆解相互验证" << std::endl;
        } else {
            print_vector("当前关节角 [°]", cur_joints);
            const tl::Coord frames[] = {tl::Coord::BASE, tl::Coord::TOOL, tl::Coord::USER};
            const char* names[] = {"基坐标", "工具坐标", "用户坐标"};
            for (int f = 0; f < 3; ++f) {
                std::cout << "\n--- 3." << (f + 1) << " " << names[f] << " ---" << std::endl;

                // 正解: 当前关节角 → 该坐标系下的 TCP 位姿
                std::vector<double> pose;
                ret = tl::get_forward_kinematics(sock, frames[f], cur_joints, pose);
                print_result("get_forward_kinematics(关节→" + std::string(names[f]) + ") 正解", ret);
                if (ret != tl::Result::SUCCESS) {
                    continue;
                }
                print_vector("正解位姿 [mm, rad]", pose);

                // 逆解: 该坐标系位姿 → 关节角（reference 传当前关节角，优先选择最近形态）
                std::vector<double> joints_back;
                ret = tl::get_inverse_kinematics(sock, frames[f], pose, joints_back, 0, cur_joints);
                print_result("get_inverse_kinematics(" + std::string(names[f]) + "→关节) 逆解", ret);
                if (ret != tl::Result::SUCCESS) {
                    std::cout << "  [信息] 逆解失败，跳过该坐标系" << std::endl;
                    continue;
                }
                print_vector("逆解关节角 [°]", joints_back);

                // 回验 1: 关节角对比。逆解可能返回不同形态的等价解，以位姿回验为准
                double joint_err = 0.0;
                for (size_t i = 0; i < cur_joints.size() && i < joints_back.size(); ++i) {
                    joint_err += fabs(cur_joints[i] - joints_back[i]);
                }
                std::cout << "  关节角误差 [°]: " << joint_err << std::endl;

                // 回验 2: 正解回验（逆解关节角正解回该坐标系，与原位姿对比）
                std::vector<double> pose_back;
                ret = tl::get_forward_kinematics(sock, frames[f], joints_back, pose_back);
                print_result("get_forward_kinematics(关节→" + std::string(names[f]) + ") 回验", ret);
                if (ret == tl::Result::SUCCESS) {
                    print_vector("回验位姿 [mm, rad]", pose_back);
                    print_pose_error(pose, pose_back);
                }
            }
        }
    }

    // ============================================================
    // 4. 基坐标 / 工具坐标 / 用户坐标 位姿互转（convert_cartesian_coord）
    // ============================================================
    // 演示三个笛卡尔坐标系之间的位姿互转，每个方向均做往返回验:
    //   基坐标 ↔ 工具坐标、基坐标 ↔ 用户坐标、工具坐标 ↔ 用户坐标
    // 位姿 [X,Y,Z,RX,RY,RZ]（mm + rad）。纯坐标换算，不驱动机械臂运动。
    // 注意: 工具坐标系参与的转换锚定调用时刻的当前 TCP 位姿，
    //       回验期间机械臂保持静止，否则往返结果会随 TCP 漂移。
    print_separator("基坐标/工具坐标/用户坐标 位姿互转");
    {
        std::vector<double> base_pose;
        ret = tl::get_current_position(sock, tl::Coord::BASE, base_pose);
        print_result("get_current_position(基坐标)", ret);
        if (ret != tl::Result::SUCCESS || base_pose.size() < 6) {
            std::cerr << "[ERROR] 获取当前基坐标位姿失败，跳过坐标系互转演示" << std::endl;
        } else {
            print_vector("当前 TCP 位姿（基坐标）[mm, rad]", base_pose);
            int sub = 0;

            // 4.1/4.2. 基坐标 → 工具/用户 → 基坐标（往返回验）
            const tl::Coord other_frames[] = {tl::Coord::TOOL, tl::Coord::USER};
            const char* other_names[] = {"工具坐标", "用户坐标"};
            for (int f = 0; f < 2; ++f) {
                std::cout << "\n--- 4." << (++sub) << " 基坐标 ↔ "
                          << other_names[f] << " ---" << std::endl;

                std::vector<double> pose_f, base_back;
                ret = tl::convert_cartesian_coord(sock, tl::Coord::BASE, base_pose,
                                                  other_frames[f], pose_f);
                print_result(std::string("convert_cartesian_coord(基坐标→") + other_names[f] + ")", ret);
                if (ret != tl::Result::SUCCESS) continue;
                print_vector("转换后位姿 [mm, rad]", pose_f);

                ret = tl::convert_cartesian_coord(sock, other_frames[f], pose_f,
                                                  tl::Coord::BASE, base_back);
                print_result(std::string("convert_cartesian_coord(") + other_names[f] + "→基坐标) 回验", ret);
                if (ret == tl::Result::SUCCESS) {
                    print_vector("回验位姿 [mm, rad]", base_back);
                    print_pose_error(base_pose, base_back);
                }
            }

            // 4.3. 工具坐标 → 用户坐标 → 工具坐标（往返回验）
            //     工具坐标位姿由基坐标位姿转换而来（TCP 在自身工具系下为原点位姿）
            {
                std::cout << "\n--- 4." << (++sub) << " 工具坐标 ↔ 用户坐标 ---" << std::endl;

                std::vector<double> tool_pose, user_pose, tool_back;
                ret = tl::convert_cartesian_coord(sock, tl::Coord::BASE, base_pose,
                                                  tl::Coord::TOOL, tool_pose);
                print_result("convert_cartesian_coord(基坐标→工具坐标)", ret);
                if (ret != tl::Result::SUCCESS) {
                    std::cout << "  [信息] 基坐标→工具坐标转换失败，跳过该组演示" << std::endl;
                } else {
                    ret = tl::convert_cartesian_coord(sock, tl::Coord::TOOL, tool_pose,
                                                      tl::Coord::USER, user_pose);
                    print_result("convert_cartesian_coord(工具坐标→用户坐标)", ret);
                    if (ret != tl::Result::SUCCESS) {
                        std::cout << "  [信息] 工具坐标→用户坐标转换失败，跳过该组演示" << std::endl;
                    } else {
                        print_vector("工具坐标位姿 [mm, rad]", tool_pose);
                        print_vector("用户坐标位姿 [mm, rad]", user_pose);

                        ret = tl::convert_cartesian_coord(sock, tl::Coord::USER, user_pose,
                                                          tl::Coord::TOOL, tool_back);
                        print_result("convert_cartesian_coord(用户坐标→工具坐标) 回验", ret);
                        if (ret == tl::Result::SUCCESS) {
                            print_pose_error(tool_pose, tool_back);
                        }
                    }
                }
            }
        }
    }

    // ============================================================
    // 5. 工具坐标逆解 → servoJ 下发运动
    // ============================================================
    // 演示流程: 给定工具坐标位姿 → 逆解到关节角 → 通过 servoJ 发送到控制器
    // 注意: TOOL 逆解由控制器按当前工具坐标系解算（工具系随机械臂运动），
    //       因此目标是相对"当前"工具系的偏移位姿。
    print_separator("工具坐标逆解 + servoJ 运动");

    // 给定一个工具坐标目标位姿（相对当前工具系: 沿工具 Z 平移 30mm，姿态不变）
    std::vector<double> target_pose = {0, 0, 30, 0, 0, 0}; // [mm, rad]
    std::vector<double> target_joints(7, 0);
    ret = tl::get_inverse_kinematics(sock, tl::Coord::TOOL, target_pose, target_joints);
    print_result("get_inverse_kinematics: 工具坐标→关节 逆解", ret);
    if (ret == tl::Result::SUCCESS) {
        print_vector("目标工具坐标位姿 [mm, rad]", target_pose);
        print_vector("逆解关节角度 [°]", target_joints);

        // 通过 servoJ 发送关节角度到控制器
        // servoJ 需要连接 7000 端口，已在开头连接
        std::cout << "\n  --- 通过 servoJ 下发逆解结果 ---" << std::endl;

        // servoJ 约束参数（7 元素: 6 本体轴 + 1 外部轴）
        // 注意: SDK 底层协议要求 servoJ 相关向量固定为 7 元素
        std::vector<double> vmax = {30.0, 30.0, 30.0, 30.0, 30.0, 30.0, 30.0};
        std::vector<double> amax = {60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0};
        std::vector<double> jmax = {100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0};

        ret = tl::open_servoJ(sock_servo, vmax, amax, jmax);
        print_result("open_servoJ", ret);
        if (ret == tl::Result::SUCCESS) {
            // 演示简化: 一次下发目标关节角，由伺服跟踪过渡到目标点；
            // 真实场景建议按周期分步插值下发（参考 ex_servoj），避免大阶跃指令
            tl::set_servoJ_pos(sock_servo, target_joints);
            std::cout << "  [信息] 等待 servoJ 运动到位..." << std::endl;
            std::this_thread::sleep_for(std::chrono::seconds(5));

            ret = tl::close_servoJ(sock_servo);
            std::this_thread::sleep_for(std::chrono::milliseconds(500));
            print_result("close_servoJ", ret);
        }
    }

    // ---- 断开连接 ----
    print_separator("断开连接");
    tl::set_current_mode(sock, tl::RobotMode::TEACH);
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
    tl::disconnect_robot(sock);
    tl::disconnect_robot(sock_servo);
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
    std::cout << "[信息] 已断开连接，机械臂切换到示教模式" << std::endl;

    std::cout << "\n[信息] 坐标变换示例程序运行完毕" << std::endl;
    return 0;
}
