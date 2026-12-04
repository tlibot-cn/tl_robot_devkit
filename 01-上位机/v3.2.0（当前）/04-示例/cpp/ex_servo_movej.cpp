/**
 * @file ex_servo_movej.cpp
 * @brief Servo MoveJ 关节空间伺服运动测试
 *
 * 适用场景:
 *   - 通过高层封装函数测试 servo_movej（仅支持关节角输入）
 *   - 观察从零位到目标点再返回零位的运动过程
 *   - 100Hz 高频连续下发小步关节目标，验证流式队列无缝衔接
 *
 * 构建:
 *   cd <tl_sdk_root>
 *   cmake -B build -DBUILD_EXTENSION_EXAMPLES=ON
 *   cmake --build build --target ex_servo_movej
 *
 * 运行:
 *   ./build/examples/extension/cpp/ex_servo_movej
 *
 * 使用说明:
 *   - 修改 TARGET 以切换测试目标（关节角度 [J1..J7]，度）
 *   - 笛卡尔位姿目标请使用 ex_servo_movel
 */

#include <iostream>
#include <iomanip>
#include <thread>
#include <chrono>
#include <string>
#include "tl_api.h"

#ifdef _WIN32
#define NOMINMAX
#include <windows.h>
#undef NOMINMAX
#endif

// ============================================================
// 【用户设定区】—— 修改此处以改变测试目标
// ============================================================

/// 目标位置（关节角度 [J1..J7]（度）；6 轴时第 7 位填 0）
static const std::vector<double> TARGET = {
    20.0,    // J1 (度)
   -15.0,    // J2 (度)
    30.0,    // J3 (度)
   -10.0,    // J4 (度)
    15.0,    // J5 (度)
    -5.0,    // J6 (度)
    45.0     // J7（本例按 7 轴取值；6 轴机械臂填 0）
};

/// 到达目标后暂停时间（秒）
static const int PAUSE_SECONDS = 3;

// ============================================================
// 辅助函数：打印目标
// ============================================================

static void print_target(const std::vector<double> &t) {
    std::cout << "[关节] [";
    size_t n = std::min(t.size(), size_t(7));
    for (size_t i = 0; i < n; ++i) {
        std::cout << std::fixed << std::setprecision(1) << t[i];
        if (i < n - 1) std::cout << ", ";
    }
    std::cout << "]";
}

// ============================================================
// 主函数
// ============================================================

int main(int argc, char* argv[]) {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8);
#endif
    // 解析命令行参数: ./ex_servo_movej [-ip 192.168.1.13]，默认 192.168.1.13
    std::string ip = "192.168.1.13";
    for (int i = 1; i + 1 < argc; ++i) {
        if (std::string(argv[i]) == "-ip" || std::string(argv[i]) == "--ip") {
            ip = argv[i + 1];
            break;
        }
    }
    std::cout << "=== Servo MoveJ 关节空间伺服运动测试 ===\n\n";

    // ---- 打印测试参数 ----
    std::cout << "目标: ";
    print_target(TARGET);
    std::cout << "\n\n";

    // ---- 连接 ----
    tl::SOCKETFD sock_6001 = tl::connect_robot(ip, "6001");
    tl::SOCKETFD sock_7000 = tl::connect_robot(ip, "7000");
    if (sock_6001 < 0 || sock_7000 < 0) {
        std::cerr << "连接失败\n";
        return -1;
    }
    std::cout << "  已连接到机械臂\n";

    // ---- 切换到示教模式 ----
    std::cout << "\n--- 切换到示教模式 ---\n";
    tl::set_current_mode(sock_6001, tl::RobotMode::TEACH);
    std::this_thread::sleep_for(std::chrono::milliseconds(300));

    // ---- 清除错误 ----
    tl::clear_error(sock_6001);
    std::this_thread::sleep_for(std::chrono::milliseconds(300));
    tl::set_servo_poweroff(sock_6001);

    // ---- 伺服上电 ----
    std::cout << "\n--- 伺服上电 ---\n";
    tl::set_servo_state(sock_6001, tl::ServoState::READY);
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
    tl::set_servo_poweron(sock_6001);
    std::this_thread::sleep_for(std::chrono::seconds(2));

    // ---- 开启 ServoJ（通过 open_servo_movej）----
    std::cout << "\n========== 开启伺服跟踪模式 ==========\n";
    tl::Result ret = tl::open_servo_movej(sock_7000, 20.0, 80.0, 10.0);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "open_servo_movej 失败\n";
        return -1;
    }
    std::this_thread::sleep_for(std::chrono::seconds(2));

    // ---- 构造零位（7 个关节）----
    std::vector<double> zero(7, 0.0);

    // ---- MoveJ：零位 → 目标 ----
    std::cout << "\n========== MoveJ（零位 → 目标）==========\n";
    std::cout << "  目标: ";
    print_target(TARGET);
    std::cout << "\n";

    ret = tl::servo_movej(sock_6001, TARGET);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "servo_movej 正向运动失败, ret=" << ret << "\n";
    }

    tl::wait_servo();
    std::cout << "\n  到达目标，暂停 " << PAUSE_SECONDS << " 秒...\n";
    std::this_thread::sleep_for(std::chrono::seconds(PAUSE_SECONDS));

    // ---- MoveJ：目标 → 零位 ----
    std::cout << "\n========== MoveJ（目标 → 零位）==========\n";
    std::cout << "  目标: ";
    print_target(zero);
    std::cout << "\n";

    ret = tl::servo_movej(sock_6001, zero);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "servo_movej 反向运动失败, ret=" << ret << "\n";
    }

    tl::wait_servo();
    std::cout << "\n  回到零位，暂停 " << PAUSE_SECONDS << " 秒...\n";
    std::this_thread::sleep_for(std::chrono::seconds(PAUSE_SECONDS));

    // ---- 高频下发测试（100Hz 流式）----
    {
        constexpr int kStreamHz = 100;          // 下发频率
        constexpr double kStreamSeconds = 1.5;  // 持续时长（峰值行程 = 步进 × 75）
        constexpr double kStepDeg = 2;        // 每次下发 J1 增量（度），峰值 150 度

        const int total = static_cast<int>(kStreamSeconds * kStreamHz);
        const auto period = std::chrono::milliseconds(1000 / kStreamHz);

        std::cout << "\n========== 高频下发测试（" << kStreamHz << "Hz 流式）==========\n";
        std::cout << "  以 " << kStreamHz << "Hz 连续下发 J1 小步目标（三角波往复，"
                  << "步进 " << kStepDeg << " 度），验证流式队列无缝衔接\n";

        // 基准取当前关节角（回零后≈零位），J1 三角波往复，终点回到基准
        std::vector<double> base;
        if (tl::get_current_position(sock_6001, tl::Coord::JOINT, base) != tl::Result::SUCCESS
            || base.size() < 6) {
            std::cerr << "  获取当前关节角失败，跳过高频下发测试\n";
        } else {
            base.resize(7, 0.0);
            auto t0 = std::chrono::steady_clock::now();
            for (int i = 1; i <= total; ++i) {
                double step = kStepDeg * ((i <= total / 2) ? i : total - i);
                std::vector<double> target = base;
                target[0] += step;
                ret = tl::servo_movej(sock_6001, target);
                if (ret != tl::Result::SUCCESS) {
                    std::cerr << "  servo_movej 高频下发失败, ret=" << ret << "\n";
                    break;
                }
                std::this_thread::sleep_for(period);
            }
            const double elapsed = std::chrono::duration<double>(
                std::chrono::steady_clock::now() - t0).count();
            tl::wait_servo();
            std::cout << "  高频下发结束: " << total << " 次耗时 "
                      << std::fixed << std::setprecision(2) << elapsed << " s（实际 "
                      << std::setprecision(1) << (elapsed > 0 ? total / elapsed : 0.0)
                      << " Hz）\n";
        }
    }

    // ---- 打断测试 ----
    {
        std::cout << "\n========== 打断测试（Cancel）==========\n";
        std::vector<double> far_target = {30.0, -25.0, 45.0, -15.0, 20.0, -10.0, 90.0};
        std::cout << "  启动远距离运动（目标: ";
        print_target(far_target);
        std::cout << "）...\n";

        ret = tl::servo_movej(sock_6001, far_target);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "servo_movej 入队失败, ret=" << ret << "\n";
        }

        std::this_thread::sleep_for(std::chrono::milliseconds(200));
        std::cout << "  调用 tl::cancel_servo() 打断运动\n";
        tl::cancel_servo();
        std::this_thread::sleep_for(std::chrono::milliseconds(200));

        bool busy = tl::servo_busy();
        std::cout << "  tl::servo_busy() = " << (busy ? "true（运动中）" : "false（空闲）")
                  << "  → " << (busy ? "⚠ 运动可能已完成" : "✓ 打断成功") << "\n";
    }

    // ---- 关闭 ----
    tl::wait_servo();
    tl::close_servo_movej(sock_7000);
    tl::set_current_mode(sock_6001, tl::RobotMode::TEACH);

    tl::disconnect_robot(sock_7000);
    tl::disconnect_robot(sock_6001);
    std::cout << "\n=== Servo MoveJ 测试完毕 ===\n";
    return 0;
}
