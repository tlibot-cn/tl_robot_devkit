/**
 * ex_interfer.cpp
 * @brief 干涉区判断示例（0827 固件接口）
 * @attention
 *   - 确保机械臂供电正常、网络通信正常
 *   - 干涉区需先在控制器/示教器上配置（世界坐标系下的干涉区立方体）
 *   - 本示例为纯查询，不会引起机械臂动作
 * @note 运行步骤
 *       编译: cd build && cmake .. && make
 *       运行: ./ex_interfer
 */
#include <iostream>
#include <string>
#include <vector>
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

int main(int argc, char* argv[])
{
    std::string ip = "192.168.1.13";
    for (int i = 1; i + 1 < argc; ++i) {
        if (std::string(argv[i]) == "-ip" || std::string(argv[i]) == "--ip") {
            ip = argv[i + 1];
            break;
        }
    }
    std::string port = "6001";
    std::cout << "[INFO] 连接控制器..." << std::endl;
    auto socket_fd = tl::connect_robot(ip, port);
    if (socket_fd < 0) {
        std::cerr << "[ERROR] 连接失败，程序退出!" << std::endl;
        return -1;
    }
    std::cout << std::endl;

    // ---- 世界坐标点是否触发干涉区 ----
    print_separator("get_pos_trigger_interfer（世界坐标点）");
    {
        // 工作空间内一点（世界坐标 [x, y, z]，按实际干涉区配置调整）
        std::vector<double> pos = {300, 0, 300};
        bool trigger = false;
        auto ret = tl::get_pos_trigger_interfer(socket_fd, pos, trigger);
        print_result("get_pos_trigger_interfer", ret);
        if (ret == tl::Result::SUCCESS) {
            std::cout << "  点 [" << pos[0] << ", " << pos[1] << ", " << pos[2] << "] "
                      << (trigger ? "触发干涉区" : "未触发干涉区") << std::endl;
        }
    }
    std::cout << std::endl;

    // ---- 带工具手位姿是否触发干涉区 ----
    print_separator("get_tool_trigger_interfer（带工具手位姿）");
    {
        // 工具手在世界坐标系下的位姿 [x, y, z, a, b, c]（a/b/c 为角度制）
        std::vector<double> pose = {300, 0, 300, 0, 0, 0};
        bool trigger = false;
        auto ret = tl::get_tool_trigger_interfer(socket_fd, pose, trigger);
        print_result("get_tool_trigger_interfer", ret);
        if (ret == tl::Result::SUCCESS) {
            std::cout << "  位姿 [300, 0, 300, 0, 0, 0] "
                      << (trigger ? "触发干涉区" : "未触发干涉区") << std::endl;
        }
    }
    std::cout << std::endl;

    tl::disconnect_robot(socket_fd);
    std::cout << "[INFO] 已断开连接" << std::endl;
    return 0;
}