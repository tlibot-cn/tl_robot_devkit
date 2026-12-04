/**
 * @file ex_servo_movel.cpp
 * @brief Servo MoveL 单轴直线伺服运动测试
 *
 * 适用场景:
 *   - 通过高层封装函数测试 servo_movel
 *   - 目标点由运动开始时的当前位姿沿基坐标系 X 轴或 Y 轴单轴偏移得到，
 *     其余分量与姿态保持不变，指令轨迹为严格单轴直线，便于直观观察/测量轨迹是否走直
 *   - 验证往返直线运动与 cancel 打断
 *   - 100Hz 高频连续下发小步单轴目标，验证流式队列无缝衔接
 *
 * 构建:
 *   cd <tl_sdk_root>
 *   cmake --preset linux-native
 *   cmake --build --preset linux-native
 *
 * 运行:
 *   ./build/linux-native/examples/cpp/ex_servo_movel [-ip 192.168.1.13]
 *
 * 使用说明:
 *   - 修改 OFFSET_AXIS（'x' 或 'y'）和 OFFSET_MM 以改变测试位移
 *   - 起点为运动开始时的当前位姿，无需预先回到零位
 */

#include <algorithm>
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
// 【用户设定区】—— 修改此处以改变测试位移
// ============================================================

/// 偏移轴: 'x' 或 'y'（沿基坐标系单轴平移，其余分量与姿态保持不变，便于观察直线轨迹）
static const char OFFSET_AXIS = 'x';

/// 偏移距离（mm），可为负（沿轴反向）
static const double OFFSET_MM = 100.0;

/// 到达目标后暂停时间（秒）
static const int PAUSE_SECONDS = 3;

// ============================================================
// 辅助函数：打印位姿 / 计算单轴偏移目标
// ============================================================

static void print_pose(const std::vector<double> &t) {
    std::cout << "[";
    size_t n = std::min(t.size(), size_t(6));   // 只取位姿前 6 维 [x,y,z,rx,ry,rz]
    for (size_t i = 0; i < n; ++i) {
        std::cout << std::fixed << std::setprecision(3) << t[i];
        if (i < n - 1) std::cout << ", ";
    }
    std::cout << "]";
}

/// 由基准位姿沿 OFFSET_AXIS 偏移 mm 毫米，其余分量与姿态保持不变
static std::vector<double> offset_along_axis(const std::vector<double> &base, double mm) {
    std::vector<double> pose = base;
    pose.resize(6, 0.0);
    if (OFFSET_AXIS == 'x') {
        pose[0] += mm;
    } else {
        pose[1] += mm;
    }
    return pose;
}

// ============================================================
// 主函数
// ============================================================

int main(int argc, char* argv[]) {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8);
#endif
    // 解析命令行参数: ./ex_servo_movel [-ip 192.168.1.13]，默认 192.168.1.13
    std::string ip = "192.168.1.13";
    for (int i = 1; i + 1 < argc; ++i) {
        if (std::string(argv[i]) == "-ip" || std::string(argv[i]) == "--ip") {
            ip = argv[i + 1];
            break;
        }
    }
    if (OFFSET_AXIS != 'x' && OFFSET_AXIS != 'y') {
        std::cerr << "OFFSET_AXIS 仅支持 'x' 或 'y', 当前: " << OFFSET_AXIS << "\n";
        return -1;
    }

    std::cout << "=== Servo MoveL 单轴直线伺服运动测试 ===\n\n";
    std::cout << "偏移: 沿基坐标系 " << OFFSET_AXIS << " 轴 "
              << std::showpos << std::fixed << std::setprecision(1) << OFFSET_MM
              << std::noshowpos << " mm\n\n";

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

    // ---- 记录起点位姿，计算单轴偏移目标 ----
    tl::Result ret;
    std::vector<double> start_pose;
    ret = tl::get_current_position(sock_6001, tl::Coord::BASE, start_pose);
    if (ret != tl::Result::SUCCESS || start_pose.size() < 6) {
        std::cerr << "获取当前位姿失败, ret=" << ret << "\n";
        return -1;
    }
    std::vector<double> target = offset_along_axis(start_pose, OFFSET_MM);
    std::vector<double> far_target = offset_along_axis(start_pose, OFFSET_MM * 2.0);

    std::cout << "  起点: "; print_pose(start_pose); std::cout << "\n";
    std::cout << "  目标: "; print_pose(target); std::cout << "\n";

    // ---- 开启 ServoJ（通过 open_servo_movel）----
    std::cout << "\n========== 开启伺服跟踪模式 ==========\n";
    ret = tl::open_servo_movel(sock_7000, 10.0, 80.0, 10.0);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "open_servo_movel 失败\n";
        return -1;
    }
    std::this_thread::sleep_for(std::chrono::seconds(2));

    // ---- MoveL：起点 → 单轴偏移目标 ----
    std::cout << "\n========== MoveL（起点 → 偏移目标，沿 "
              << OFFSET_AXIS << " 轴）==========\n";

    ret = tl::servo_movel(sock_6001, target, tl::Coord::BASE);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "servo_movel 正向运动失败, ret=" << ret << "\n";
    }

    tl::wait_servo();
    std::cout << "\n  到达目标，暂停 " << PAUSE_SECONDS << " 秒...\n";
    std::this_thread::sleep_for(std::chrono::seconds(PAUSE_SECONDS));

    // ---- MoveL：偏移目标 → 起点（同一轴反向，仍为单轴直线）----
    std::cout << "\n========== MoveL（偏移目标 → 起点）==========\n";

    ret = tl::servo_movel(sock_6001, start_pose, tl::Coord::BASE);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "servo_movel 反向运动失败, ret=" << ret << "\n";
    }

    tl::wait_servo();
    std::cout << "\n  回到起点，暂停 " << PAUSE_SECONDS << " 秒...\n";
    std::this_thread::sleep_for(std::chrono::seconds(PAUSE_SECONDS));

    // ---- 高频下发测试（100Hz 流式）----
    {
        constexpr int kStreamHz = 100;          // 下发频率
        constexpr double kStreamSeconds = 1.5;  // 持续时长（峰值行程 = 步进 × 75）
        constexpr double kStepMm = 2.0;         // 每次下发沿轴增量（mm），峰值 150mm

        const int total = static_cast<int>(kStreamSeconds * kStreamHz);
        const auto period = std::chrono::milliseconds(1000 / kStreamHz);

        std::cout << "\n========== 高频下发测试（" << kStreamHz << "Hz 流式）==========\n";
        std::cout << "  以 " << kStreamHz << "Hz 连续下发沿 " << OFFSET_AXIS
                  << " 轴的小步目标（三角波往复，步进 " << kStepMm
                  << " mm），验证流式队列无缝衔接\n";

        auto t0 = std::chrono::steady_clock::now();
        for (int i = 1; i <= total; ++i) {
            // 三角波：前半程正向累加，后半程反向回落，终点回到起点
            double mm = kStepMm * ((i <= total / 2) ? i : total - i);
            std::vector<double> target = offset_along_axis(start_pose, mm);
            ret = tl::servo_movel(sock_6001, target, tl::Coord::BASE);
            if (ret != tl::Result::SUCCESS) {
                std::cerr << "  servo_movel 高频下发失败, ret=" << ret << "\n";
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

    // ---- 打断测试 ----
    {
        std::cout << "\n========== 打断测试（Cancel）==========\n";
        std::cout << "  启动远距离运动（目标: ";
        print_pose(far_target);
        std::cout << "）...\n";

        ret = tl::servo_movel(sock_6001, far_target, tl::Coord::BASE);
        if (ret != tl::Result::SUCCESS) {
            std::cerr << "servo_movel 入队失败, ret=" << ret << "\n";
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
    tl::close_servo_movel(sock_7000);
    tl::set_current_mode(sock_6001, tl::RobotMode::TEACH);

    tl::disconnect_robot(sock_7000);
    tl::disconnect_robot(sock_6001);
    std::cout << "\n=== Servo MoveL 测试完毕 ===\n";
    return 0;
}
