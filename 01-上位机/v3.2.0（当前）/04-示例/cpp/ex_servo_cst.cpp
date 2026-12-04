/**
 * ex_servo_cst.cpp
 * @brief 周期同步扭矩模式（CST，0827 固件）示例
 * @attention
 *   - 确保机械臂供电正常、网络通信正常；需先上电（两步：set_servo_state=READY → 500ms → set_servo_poweron）
 *   - 需要双端口连接: 6001（控制/上电）+ 7000（伺服高频周期同步，CST 走 7000）
 *   - CST 为周期同步下发：控制器按 10ms 周期采样；示例以 30（额定扭矩的 3%）保持 2 秒后归零关闭
 *   - 目标扭矩单位：额定扭矩的 0.1%，范围 [-1000, 1000]；演示值 30 = 额定扭矩的 3%
 *   - 扭矩模式会让关节主动发力（非位置跟踪）——演示前请确保周围无人、末端无负载；演示值保持小扭矩
 *   - 关节扭矩向量必须 7 元素（6 轴在第 7 元素补 0；7 轴为真实 J7）
 *   - 退出前先下发全零扭矩再 close，最后关闭重力补偿，避免关节持续受力或瞬间失衡
 * @warning 【危险操作】力矩模式直接向关节下发力矩，控制器不做位置闭环，也不再替你
 *   保证轨迹安全。关节的实际运动由重力、惯量、摩擦（含启动扭矩 / 静摩擦死区）等动力学
 *   共同决定：本示例开启控制器重力补偿，下发的是重力之外的附加扭矩；补偿不覆盖
 *   惯量、摩擦与外部负载变化，附加扭矩过大或时序不当仍可能造成关节失控、超程或撞机。
 *   - 确需使用力矩控制时，请先在仿真或离线动力学模型中完成算法验证，确认力矩幅值、
 *     持续时间与安全边界后，再用于真机；
 *   - 上真机时必须接急停按钮，确保关节行程内无人、无遮挡，从小力矩、短时间开始；
 *   - 全程监控关节状态，出现异常立即拍下硬件急停（软件侧的"停零 → close"不能替代急停）。
 * @note 运行步骤
 *       编译: cd build && cmake .. && make
 *       运行: ./ex_servo_cst
 */
#include <iostream>
#include <thread>
#include <chrono>
#include <vector>
#include <string>
#include "tl_api.h"

#ifdef _WIN32
#include <windows.h>
#endif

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

void enable_servo(const int socket_fd)
{
    std::cout << "--- 检查伺服状态 ---" << std::endl;
    tl::clear_error(socket_fd);
    std::this_thread::sleep_for(std::chrono::milliseconds(300));
    tl::set_servo_poweroff(socket_fd);
    std::this_thread::sleep_for(std::chrono::milliseconds(300));

    int state = -1;
    auto ret = tl::get_servo_state(socket_fd, state);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取伺服状态失败: " << ret << std::endl;
        return;
    }
    std::cout << "  [信息] 当前伺服状态: " << static_cast<int>(state) << std::endl;
    if (state == 2) {
        std::cerr << "[ERROR] 伺服报警，无法上电" << std::endl;
        return;
    }
    if (state != 1) {
        ret = tl::set_servo_state(socket_fd, 1);   // 步骤 1：伺服就绪
        if (ret != tl::Result::SUCCESS && ret != tl::Result::OPERATION_NOT_ALLOWED) {
            std::cerr << "[ERROR] 设置伺服就绪失败: " << ret << std::endl;
            return;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(500));
    }
    ret = tl::set_servo_poweron(socket_fd);                             // 步骤 2：上电使能
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 上电失败: " << ret << std::endl;
        return;
    }
    std::this_thread::sleep_for(std::chrono::seconds(2));
    tl::get_servo_state(socket_fd, state);
    if (state != 3) {
        std::cerr << "[ERROR] 上电后未运行（state=" << static_cast<int>(state) << "）" << std::endl;
    } else {
        std::cout << "[INFO] 上电成功" << std::endl;
    }
}

void disable_servo(const int socket_fd)
{
    tl::set_servo_poweroff(socket_fd);
}

int main(int argc, char* argv[])
{
    std::string ip = "192.168.1.13";
    for (int i = 1; i + 1 < argc; ++i) {
        if (std::string(argv[i]) == "-ip" || std::string(argv[i]) == "--ip") {
            ip = argv[i + 1];
            break;
        }
    }
    // 双端口连接：6001（控制/上电）+ 7000（伺服高频周期同步，CST 使用 7000）
    std::cout << "[INFO] 连接控制器（6001 控制 + 7000 伺服周期同步）..." << std::endl;
    auto socket_fd = tl::connect_robot(ip, "6001");
    if (socket_fd < 0) {
        std::cerr << "[ERROR] 连接 6001 端口失败，程序退出!" << std::endl;
        return -1;
    }
    auto socket_servo = tl::connect_robot(ip, "7000");
    if (socket_servo < 0) {
        std::cerr << "[ERROR] 连接 7000 端口失败，程序退出!" << std::endl;
        tl::disconnect_robot(socket_fd);
        return -1;
    }
    std::cout << "[INFO] 双端口连接成功 (6001=" << socket_fd << ", 7000=" << socket_servo << ")" << std::endl;
    enable_servo(socket_fd);
    std::cout << std::endl;

    // ---- 周期同步扭矩（CST）----
    print_separator("周期同步扭矩模式（open/set/close_servo_cst_mode，走 7000 端口）");
    {
        // 开启控制器重力补偿：此后 set_servo_cst_torque 下发的是重力之外的附加扭矩；
        // 归零扭矩并退出 CST 模式后再恢复默认，避免机械臂瞬间失去平衡力矩
        auto ret = tl::set_servo_cst_gravity_compensation_enable(socket_servo, true);
        print_result("set_servo_cst_gravity_compensation_enable(true)", ret);
        ret = tl::open_servo_cst_mode(socket_servo);
        print_result("open_servo_cst_mode", ret);
        if (ret == tl::Result::SUCCESS) {
            std::vector<double> torque = {32, 0, 0, 0, 0, 0, 0};   // 7 元素：6 轴尾补 0
            tl::set_servo_cst_torque(socket_servo, torque);
            std::this_thread::sleep_for(std::chrono::seconds(2));
            // 归零后关闭（避免关节持续受力）
            std::vector<double> zero(7, 0.0);
            tl::set_servo_cst_torque(socket_servo, zero);
            std::this_thread::sleep_for(std::chrono::milliseconds(20));
            ret = tl::close_servo_cst_mode(socket_servo);
            print_result("close_servo_cst_mode", ret);
            // 恢复默认：关闭重力补偿（CST 已退出，补偿不再作用于关节）
            print_result("set_servo_cst_gravity_compensation_enable(false)",
                         tl::set_servo_cst_gravity_compensation_enable(socket_servo, false));
        }
    }
    std::cout << std::endl;

    disable_servo(socket_fd);
    tl::disconnect_robot(socket_fd);
    tl::disconnect_robot(socket_servo);
    std::cout << "[INFO] 已断开连接" << std::endl;
    return 0;
}
