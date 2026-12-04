/**
 * ex_constant_force.cpp
 * @brief 恒力控制示例（给定目标位置并输出恒定接触力）
 *
 * 读取当前位姿，把目标位置（当前位姿 + 目标偏移，默认 Z 轴向下 100mm）
 * 直接作为恒力闭环的基准位姿开启恒力——未接触时末端向目标位置运动，
 * 接触后导纳控制器依据力误差自动调节实际位置，接触力稳定在
 * F_desired（重力补偿 + 目标力）。
 *
 * 流程：
 *   连接 → 清错 → 上电 → 回零 → 配置传感器/导纳
 *   → 测量偏置（重力补偿）→ 开启恒力（目标位置一步到位）→ 恒力输出
 *   保持（后半程运行中下调目标力）→ 关闭
 *
 * @attention 需要六维力传感器正常连接
 * @note 运行步骤
 *       编译: cd examples/cpp && cmake --preset linux-native && cmake --build
 *       运行: ./build/linux-native/ex_constant_force
 */

#include "tl_api.h"
#include "tl_constant_force.h"
#include <algorithm>
#include <array>
#include <chrono>
#include <iomanip>
#include <iostream>
#include <string>
#include <thread>
#include <vector>

#ifdef _WIN32
#include <windows.h>
#endif

// ---- 用户设定区 ----

/// 控制器 IP 地址（可用命令行参数 -ip 覆盖，默认 192.168.1.13）
static std::string ROBOT_IP = "192.168.1.13";

/// 目标位置（相对当前位姿的偏移 [X, Y, Z, RX, RY, RZ]，mm / rad）：
/// 开启恒力后沿该偏移方向从当前位置运动到目标位置。
/// 默认 Z 轴向下 100mm: {0, 0, -100, 0, 0, 0}
/// @attention 偏移方向与按压方向应一致：目标力沿力控轴负方向时，
///            偏移应指向该轴负方向（如本例 F_desired 为负、Z 偏移为负）
static const std::array<double, 6> TARGET_OFFSET_MM = {
    0.0, 0.0, -100.0, 0.0, 0.0, 0.0};

/// 恒力控制方向 (0=X, 1=Y, 2=Z)
static constexpr int DESIRED_FORCE_AXIS = 2;

/// 目标按压力 (N)：负值沿该轴负方向按压。导纳控制器将调节位置使接触力
/// 稳定在此值附近；力控轴 K=0，稳态误差趋近 0。建议从 5~10N 开始调
static constexpr double DESIRED_FORCE = -10.0;

/// 恒力输出保持时长 (s)
static constexpr double HOLD_DURATION = 20.0;

/// 后半程目标力保持比例 (0,1]：保持时长过半后用
/// set_constforce_desired_wrench 把目标力降为原值的该比例（运行中改力演示，
/// 恒力闭环与接触位置保持连续）；设为 1.0 则不降力
static constexpr double FORCE_HOLD_RATIO = 0.5;
// >1 会放大接触力（加压，安全相关），<=0 会得到反号目标力：编译期拦截
static_assert(FORCE_HOLD_RATIO > 0.0 && FORCE_HOLD_RATIO <= 1.0,
              "FORCE_HOLD_RATIO 需在 (0,1] 范围");

/// 偏置测量采样次数（10ms 间隔，共约 0.5s）
static constexpr int BIAS_SAMPLES = 50;

/// 伺服参数（百分比）
static constexpr double SERVO_SPEED = 10.0;
static constexpr double SERVO_ACCEL = 30.0;
static constexpr double SERVO_JERK = 10.0;

// ---- RAII 清理守卫：确保所有路径上都下电断开 ----

struct SocketGuard {
    tl::SOCKETFD sock_6001{-1};
    tl::SOCKETFD sock_7000{-1};

    ~SocketGuard() {
        if (sock_7000 > 0) { tl::disconnect_robot(sock_7000); }
        if (sock_6001 > 0) {
            tl::set_servo_poweroff(sock_6001);
            tl::disconnect_robot(sock_6001);
        }
    }
};

// ---- 工具函数 ----

static void print_result(const std::string& msg, int ret)
{
    if (ret == tl::Result::SUCCESS) {
        std::cout << "  [成功] " << msg << '\n';
    } else {
        std::cout << "  [失败] " << msg << "，错误码: " << ret << '\n';
    }
}

static void print_separator(const std::string& title)
{
    std::cout << "\n========== " << title << " ==========\n";
}

/// @brief 读取一个六维力样本（去皮分量 [Fx,Fy,Fz,Mx,My,Mz]，N / N·m）
/// @return true 读取成功且传感器已连接
static bool read_wrench(tl::SOCKETFD sock, std::array<double, 6>& w)
{
    tl::Sensor6DData d;
    if (tl::get_sensor_6d_data(sock, d) != tl::Result::SUCCESS || !d.sensorConnected) {
        return false;
    }
    w = {d.fxDataSubBase, d.fyDataSubBase, d.fzDataSubBase,
         d.mxDataSubBase, d.myDataSubBase, d.mzDataSubBase};
    return true;
}

/// @brief 打印六维力/力矩
static void print_wrench(const std::array<double, 6>& w, const char* label)
{
    std::cout << "  [信息] " << label << ": Fx=" << w[0] << "  Fy=" << w[1]
              << "  Fz=" << w[2] << " N   Mx=" << w[3] << "  My=" << w[4]
              << "  Mz=" << w[5] << " Nm\n";
}

/// @brief 打印恒力运行状态（原始/滤波接触力、当前期望力、目标位姿）
static void print_constforce_status(const tl::ConstForceStatus& s)
{
    std::cout << "  [状态] F_raw=" << std::setprecision(2)
              << s.sensor_wrench[0] << ',' << s.sensor_wrench[1] << ','
              << s.sensor_wrench[2] << "N  F_ftr="
              << s.filtered_wrench[0] << ',' << s.filtered_wrench[1] << ','
              << s.filtered_wrench[2] << "N  F_set(bias+target)="
              << s.desired_wrench[DESIRED_FORCE_AXIS] << "N  target=("
              << std::setprecision(3) << s.target_pose[0] << ','
              << s.target_pose[1] << ',' << s.target_pose[2] << ")mm\n";
}

/// @brief 轮询等待运动完成，替代固定延时
/// @return true 运动完成 / false 超时
static bool wait_motion_done(tl::SOCKETFD sock, int timeout_sec = 30)
{
    // 初始延时：等控制器接收指令并置 running_state=RUNNING 后再轮询
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
    const auto deadline = std::chrono::steady_clock::now() + std::chrono::seconds(timeout_sec);
    while (std::chrono::steady_clock::now() < deadline) {
        tl::RunState state;
        if (tl::get_robot_running_state(sock, state) == tl::Result::SUCCESS
            && state == tl::RunState::STOP) {
            std::cout << "  [信息] 运动完成\n";
            return true;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(200));
    }
    std::cerr << "  [WARN] 等待运动超时 (" << timeout_sec << "s)\n";
    return false;
}

// ---- 主函数 ----

int main(int argc, char* argv[]) {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8);
#endif

    // 解析命令行参数: ./ex_constant_force [-ip 192.168.1.13]
    for (int i = 1; i + 1 < argc; ++i) {
        if (std::string(argv[i]) == "-ip" || std::string(argv[i]) == "--ip") {
            ROBOT_IP = argv[i + 1];
            break;
        }
    }

    std::cout << std::fixed << std::setprecision(3);
    tl::set_log_level(tl::INFO);
    std::cout << "=== 恒力控制示例 ===\n"
              << "[信息] SDK 版本: " << tl::get_library_version() << '\n';

    // ---- 1. 双端口连接（SocketGuard 析构时自动下电断开）----
    print_separator("双端口连接");
    SocketGuard guard;
    guard.sock_6001 = tl::connect_robot(ROBOT_IP, "6001");
    guard.sock_7000 = tl::connect_robot(ROBOT_IP, "7000");
    if (guard.sock_6001 <= 0 || guard.sock_7000 <= 0) {
        std::cerr << "[ERROR] 双端口连接失败 (6001=" << guard.sock_6001
                  << ", 7000=" << guard.sock_7000 << ")\n";
        return -1;
    }
    const tl::SOCKETFD sock_6001 = guard.sock_6001;
    const tl::SOCKETFD sock_7000 = guard.sock_7000;
    tl::Result ret;
    std::cout << "[信息] 双端口连接成功 (6001=" << sock_6001
              << ", 7000=" << sock_7000 << ")\n";

    // ---- 2. 清错 → 下电复位 → 两步上电 ----
    print_separator("清错与伺服上电");
    print_result("clear_error 清错", tl::clear_error(sock_6001));
    std::this_thread::sleep_for(std::chrono::milliseconds(300));

    ret = tl::set_servo_poweroff(sock_6001);
    if (ret != tl::Result::SUCCESS && ret != tl::Result::OPERATION_NOT_ALLOWED) {
        std::cerr << "[WARN] 下电时状态异常: " << ret << "（非严重错误，继续流程）\n";
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(300));

    // 上电必须两步：先置伺服就绪，再上电使能
    print_result("set_servo_state(READY) 伺服就绪",
                 tl::set_servo_state(sock_6001, tl::ServoState::READY));
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
    print_result("set_servo_poweron 上电使能", tl::set_servo_poweron(sock_6001));
    std::this_thread::sleep_for(std::chrono::milliseconds(2000));

    // ---- 3. 回零 ----
    print_separator("关节回零");
    ret = tl::robot_go_home(sock_6001);
    print_result("robot_go_home 回到零点", ret);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 回零失败\n";
        return -1;  // SocketGuard 自动清理
    }
    if (!wait_motion_done(sock_6001, 30)) {
        std::cerr << "  [WARN] 回零超时，继续后续流程\n";
    }

    // ---- 5. 配置六维力传感器通讯参数 ----
    print_separator("六维力传感器配置");
    {
        tl::SixDimensionalForceCommunicationParams comm;
        comm.sensorCommunicationType = 0;
        comm.startupAutoConnectSensor = true;
        comm.sensorDragEnable = true;
        comm.etherCat_mapNum = 1;
        comm.YDirection = -1;  // 与末端坐标系对齐
        comm.ZDirection = -1;
        ret = tl::set_six_dimensional_force_communication_params(sock_6001, comm);
        print_result("set_six_dimensional_force_communication_params", ret);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "  [WARN] 请确认传感器配置是否正确\n";
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(500));
    }

    // ---- 6. 恒力参数：导纳 M/B/K + 期望力 ----
    print_separator("恒力参数配置（导纳）");
    tl::ConstantForceParams cf_params;
    // 线轴 SI 单位 N/m、N/(m/s)；角轴 N·m/rad、N·m/(rad/s)。
    // K=50 N/m 过软：压入 5mm 只需 0.25N，导纳完全退让、接触力≈0；
    // 取 50000 N/m（50 N/mm）时压入 5mm 产生 ~25~125N（视表面硬度）。
    // 力控轴 Z 的 K 设 0：导纳呈阻尼器特性，稳态速度 = 力误差/B，消除稳态误差。
    // B 越大恢复越慢、接触越稳；离散稳定性要求 B·dt/M < 2（此处 0.25）。
    cf_params.admittance.mass      = {80.0, 80.0, 80.0, 20.0, 20.0, 20.0};
    cf_params.admittance.damping   = {1200.0, 1200.0, 1000.0, 20.0, 20.0, 20.0};
    cf_params.admittance.stiffness = {50000.0, 50000.0, 0.0, 10.0, 10.0, 10.0};
    cf_params.admittance.max_delta = {0.001, 0.001, 0.0005, 0.005, 0.005, 0.005};
    cf_params.admittance.control_period = 0.01;  // 100 Hz
    std::cout << "  [成功] 恒力参数配置完成（导纳校验在 open_constforce 时进行）\n";

    // ---- 7. 测量传感器静态偏置（重力补偿）并设置 F_desired ----
    print_separator("传感器偏置测量（重力补偿）");
    // F_desired = bias + DESIRED_FORCE；偏置是否测得决定运行中降力演示是否可用
    std::array<double, 6> bias{};
    int valid_samples = 0;
    for (int i = 0; i < BIAS_SAMPLES; ++i) {
        std::array<double, 6> w{};
        if (read_wrench(sock_6001, w)) {
            for (int k = 0; k < 6; ++k) { bias[k] += w[k]; }
            ++valid_samples;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    const bool bias_measured = valid_samples > 0;
    if (bias_measured) {
        for (int k = 0; k < 6; ++k) { bias[k] /= valid_samples; }
        cf_params.desired_wrench = bias;
        cf_params.desired_wrench[DESIRED_FORCE_AXIS] += DESIRED_FORCE;  // 叠加目标按压力
        std::cout << "  [成功] 重力补偿 + 恒力设置完成（" << valid_samples << " 次采样平均）\n";
        print_wrench(bias, "原始偏置");
        print_wrench(cf_params.desired_wrench, "F_desired = bias + target_force");
        std::cout << "  [信息] 恒力控制：目标 " << DESIRED_FORCE
                  << "N，进给到位后导纳自动调节位置\n";
    } else {
        std::cerr << "  [WARN] 传感器偏置测量失败，未启用重力补偿\n";
    }

    // ---- 8. 恒力控制：目标位置一步到位，输出目标接触力 ----
    print_separator("恒力控制");
    std::cout << "  [信息] 开始恒力控制（目标位置一步到位）\n"
              << "  [信息] 力控轴: " << DESIRED_FORCE_AXIS
              << "  目标力: " << DESIRED_FORCE << "N\n"
              << "  [信息] 目标偏移(mm): " << TARGET_OFFSET_MM[0] << ','
              << TARGET_OFFSET_MM[1] << ',' << TARGET_OFFSET_MM[2]
              << "  恒力输出保持: " << HOLD_DURATION << "s\n";

    // 目标位置 = 当前位姿 + 目标偏移（默认 Z 轴向下 100mm）
    std::vector<double> base_pose(7, 0.0);
    ret = tl::get_current_position(sock_6001, tl::Coord::BASE, base_pose);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取当前位姿失败\n";
        return -1;
    }
    std::cout << "  [信息] 当前位姿: X=" << base_pose[0] << "mm  Y=" << base_pose[1]
              << "mm  Z=" << base_pose[2] << "mm\n";
    if (std::all_of(TARGET_OFFSET_MM.begin(), TARGET_OFFSET_MM.end(),
                    [](double v) { return v == 0.0; })) {
        std::cerr << "[ERROR] TARGET_OFFSET_MM 全为零，未设置目标位置\n";
        return -1;
    }
    std::vector<double> target_pose(base_pose.begin(), base_pose.begin() + 6);
    for (int i = 0; i < 6; ++i) { target_pose[i] += TARGET_OFFSET_MM[i]; }
    std::cout << "  [信息] 目标位置: X=" << target_pose[0] << "mm  Y=" << target_pose[1]
              << "mm  Z=" << target_pose[2] << "mm\n";

    // 伺服限幅百分比；不传传感器回调 → SDK 内置读取控制器端六维力（去皮分量）。
    // 目标位置直接作为闭环基准位姿开启恒力（不分步进给）：未接触时闭环按伺服
    // 限幅向目标位置运动，接触后导纳依力误差自动退让稳定接触力——大跨度目标
    // 直接反映到关节指令，过渡是否平滑取决于控制器端对 servoj 阶跃的处理
    cf_params.servo = {SERVO_SPEED, SERVO_ACCEL, SERVO_JERK};
    ret = tl::open_constforce(sock_6001, sock_7000, target_pose, cf_params);
    print_result("open_constforce 开启恒力控制（目标位置一步到位）", ret);
    if (ret != tl::Result::SUCCESS) {
        return -1;  // SocketGuard 自动清理
    }

    // ---- 恒力输出保持：闭环持续输出目标接触力 ----
    // 主线程轮询状态：实时读取接触力（原始/滤波）、当前期望力与目标位姿；
    // 保持时长过半时用 set_constforce_desired_wrench 运行中下调目标力
    const auto hold_start = std::chrono::steady_clock::now();
    const auto status_deadline = hold_start
        + std::chrono::milliseconds(static_cast<int>(HOLD_DURATION * 1000.0));
    const auto reduce_at = hold_start
        + std::chrono::milliseconds(static_cast<int>(HOLD_DURATION * 500.0));
    int status_count = 0;
    bool force_reduced = false;
    while (std::chrono::steady_clock::now() < status_deadline) {
        tl::ConstForceStatus cf_status;
        ret = tl::get_constforce_status(cf_status);
        if (ret == tl::Result::SUCCESS && !cf_status.running) {
            // 后台闭环已提前退出（如传感器断连自动停止）
            std::cerr << "  [WARN] 恒力后台闭环已停止，原因: " << cf_status.last_result << "\n";
            break;
        }

        // 运行中改力：保留重力补偿偏置，只把目标按压力降到原值的
        // FORCE_HOLD_RATIO（闭环与接触位置不中断，仅力误差项改变）。
        // 偏置测量失败时 F_desired 不是 bias + 目标力，无从反推偏置，跳过降力
        if (bias_measured && !force_reduced
            && std::chrono::steady_clock::now() >= reduce_at) {
            force_reduced = true;
            std::array<double, 6> reduced = cf_params.desired_wrench;
            const double bias_axis = cf_params.desired_wrench[DESIRED_FORCE_AXIS] - DESIRED_FORCE;
            reduced[DESIRED_FORCE_AXIS] = bias_axis + DESIRED_FORCE * FORCE_HOLD_RATIO;
            ret = tl::set_constforce_desired_wrench(reduced);
            print_result("set_constforce_desired_wrench 运行中下调目标力", ret);
            if (ret == tl::Result::SUCCESS) {
                std::cout << "  [信息] 目标力 " << DESIRED_FORCE << "N → "
                          << DESIRED_FORCE * FORCE_HOLD_RATIO << "N（恒力闭环未中断）\n";
            }
        }

        if (ret == tl::Result::SUCCESS && cf_status.running && status_count % 10 == 0) {
            print_constforce_status(cf_status);
        }
        ++status_count;
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }

    ret = tl::close_constforce();
    print_result(ret == tl::Result::SUCCESS ? "close_constforce 正常关闭"
                                            : "close_constforce 异常结束", ret);
    if (ret == tl::Result::EXCEPTION) {
        std::cerr << "  [WARN] 恒力控制因传感器断连自动停止\n";
    }

    // ---- 9. 关闭与断开（SocketGuard 析构自动下电断开）----
    print_separator("关闭与断开");
    print_result("set_current_mode(TEACH) 切回示教模式（自动下电）",
                 tl::set_current_mode(sock_6001, tl::RobotMode::TEACH));
    std::this_thread::sleep_for(std::chrono::milliseconds(500));

    std::cout << "[信息] 已断开连接\n\n[信息] 恒力控制示例运行完毕\n"
              << "  [提示] ↑|DESIRED_FORCE| = 力更大  |  ↓|DESIRED_FORCE| = 力更小\n"
              << "  [提示] 修改 TARGET_OFFSET_MM 设定目标位置（如 Z=-100 即下压 100mm）\n"
              << "  [提示] 修改 DESIRED_FORCE_AXIS 调整力控方向\n";
    return 0;
}
