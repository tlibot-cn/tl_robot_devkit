// 最小 C++ 示例：读版本 → 尝试连接 → 只读查询 → 断开
// 不含任何运动/上电操作，可在无真机时安全运行。
#include <iostream>
#include "tl_api.h"

int main(int argc, char* argv[]) {
    std::string ip = (argc > 1) ? argv[1] : "192.168.1.13";

    std::cout << "[INFO] SDK: " << tl::get_library_version() << std::endl;

    tl::set_connect_timeout_seconds(2);
    auto fd = tl::connect_robot(ip, "6001");
    if (fd < 0) {
        std::cerr << "[INFO] 连接失败（无真机时这是预期结果）" << std::endl;
        return 0;
    }

    tl::ServoState state = tl::ServoState::STOP;
    tl::Result r = tl::get_servo_state(fd, state);
    if (r == tl::Result::SUCCESS)
        std::cout << "[INFO] 伺服状态=" << static_cast<int>(state)
                  << " (0停/1就绪/2报警/3运行)" << std::endl;

    std::vector<double> joints;
    r = tl::get_current_position(fd, tl::Coord::JOINT, joints);
    if (r == tl::Result::SUCCESS) {
        std::cout << "[INFO] 关节角(度):";
        for (double v : joints) std::cout << " " << v;
        std::cout << std::endl;
    }

    tl::disconnect_robot(fd);
    return 0;
}
