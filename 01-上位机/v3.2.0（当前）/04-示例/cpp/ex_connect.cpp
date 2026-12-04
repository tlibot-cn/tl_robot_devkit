/**
 * ex_connect.cpp
 * @brief 机械臂连接相关接口（包括连接控制器，断开控制器连接）
 * @attention 确保机械臂供电正常、网络通信正常
 * @note 运行步骤
 *       编译: cd build && cmake .. && make
 *       运行: ./ex_connect
 */

#include <iostream>
#include <thread>
#include <chrono>
#include "tl_api.h"

#ifdef _WIN32
#include <windows.h>
#endif
int main(int argc, char* argv[]) {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8);
#endif
    // 解析命令行参数: ./ex_connect [-ip 192.168.1.13]，默认 192.168.1.13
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

    std::cout << "[INFO] 延时2s" << std::endl;
    std::this_thread::sleep_for(std::chrono::milliseconds(2000));

    // 获取控制器连接状态
    std::cout << "[INFO] 获取控制器连接状态..." << std::endl;
    auto conn_ret = tl::get_connection_status(socket_fd);
    if (conn_ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取连接状态失败，错误码: " << conn_ret << std::endl;
    } else {
        std::cout << "[INFO] 连接状态正常 (status=" << conn_ret << ")" << std::endl;
    }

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

    // 断开控制器连接
    std::cout << "[INFO] 断开控制器连接..." << std::endl;
    auto ret = tl::disconnect_robot(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 断开连接失败，程序退出!"<< std::endl;
        return -1;
    }
    std::cout << "[INFO] 断开连接成功" << std::endl;

    return 0;
}
