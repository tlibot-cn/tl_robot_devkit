/**
 * ex_servo_csv.cpp
 * @brief 周期同步速度模式（CSV，0827 固件）示例
 * @attention
 *   - 确保机械臂供电正常、网络通信正常；需先上电（两步：set_servo_state=READY → 500ms →
 * set_servo_poweron）
 *   - 需要双端口连接: 6001（控制/上电）+ 7000（伺服高频周期同步，CSV 走 7000）
 *   - CSV 为周期同步下发：控制器按 10ms 周期采样；示例以 20ms 展示 3 个周期后归零关闭
 *   - 关节速度向量必须 7 元素（6 轴在第 7 元素补 0；7 轴为真实 J7）——传 6 元素会导致协议解析错乱
 *   - 速度单位 °/s；演示值 10°/s 为慢速微动；运行期间请确保周围无人
 *   - 退出前先下发全零速度再 close，避免关节急停
 * @note 运行步骤
 *       编译: cd build && cmake .. && make
 *       运行: ./ex_servo_csv
 */
#include <iostream>
#include <thread>
#include <chrono>
#include <vector>
#include <string>
#include "tl_api.h"

#ifdef _WIN32
#  include <windows.h>
#endif

void print_result(const std::string& msg, int ret)
{
  if (ret == tl::Result::SUCCESS)
  {
    std::cout << "  [成功] " << msg << std::endl;
  }
  else
  {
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

  tl::ServoState state;
  auto ret = tl::get_servo_state(socket_fd, state);
  if (ret != tl::Result::SUCCESS)
  {
    std::cerr << "[ERROR] 获取伺服状态失败: " << ret << std::endl;
    return;
  }
  std::cout << "  [信息] 当前伺服状态: " << static_cast<int>(state) << std::endl;
  if (state == tl::ServoState::ALARM)
  {
    std::cerr << "[ERROR] 伺服报警，无法上电" << std::endl;
    return;
  }
  if (state != tl::ServoState::READY)
  {
    ret = tl::set_servo_state(socket_fd, tl::ServoState::READY); // 步骤 1：伺服就绪
    if (ret != tl::Result::SUCCESS && ret != tl::Result::OPERATION_NOT_ALLOWED)
    {
      std::cerr << "[ERROR] 设置伺服就绪失败: " << ret << std::endl;
      return;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
  }
  ret = tl::set_servo_poweron(socket_fd); // 步骤 2：上电使能
  if (ret != tl::Result::SUCCESS)
  {
    std::cerr << "[ERROR] 上电失败: " << ret << std::endl;
    return;
  }
  std::this_thread::sleep_for(std::chrono::seconds(2));
  tl::get_servo_state(socket_fd, state);
  if (state != tl::ServoState::RUNNING)
  {
    std::cerr << "[ERROR] 上电后未运行（state=" << static_cast<int>(state) << "）" << std::endl;
  }
  else
  {
    std::cout << "[INFO] 上电成功" << std::endl;
  }
}

void disable_servo(const int socket_fd)
{
  tl::set_servo_poweroff(socket_fd);
}

int main(int argc, char *argv[])
{
  std::string ip = "192.168.1.13";
  for (int i = 1; i + 1 < argc; ++i)
  {
    if (std::string(argv[i]) == "-ip" || std::string(argv[i]) == "--ip")
    {
      ip = argv[i + 1];
      break;
    }
  }
  // 双端口连接：6001（控制/上电）+ 7000（伺服高频周期同步，CSV 使用 7000）
  std::cout << "[INFO] 连接控制器（6001 控制 + 7000 伺服周期同步）..." << std::endl;
  auto socket_fd = tl::connect_robot(ip, "6001");
  if (socket_fd < 0)
  {
    std::cerr << "[ERROR] 连接 6001 端口失败，程序退出!" << std::endl;
    return -1;
  }
  auto socket_servo = tl::connect_robot(ip, "7000");
  if (socket_servo < 0)
  {
    std::cerr << "[ERROR] 连接 7000 端口失败，程序退出!" << std::endl;
    tl::disconnect_robot(socket_fd);
    return -1;
  }
  std::cout << "[INFO] 双端口连接成功 (6001=" << socket_fd << ", 7000=" << socket_servo << ")"
            << std::endl;
  enable_servo(socket_fd);
  std::cout << std::endl;

  // ---- 周期同步速度（CSV）----
  print_separator("周期同步速度模式（open/set/close_servo_csv_mode，走 7000 端口）");
  {
    auto ret = tl::open_servo_csv_mode(socket_servo);
    print_result("open_servo_csv_mode", ret);
    if (ret == tl::Result::SUCCESS)
    {
      // j1以5°/s运动3s
      std::vector<double> vel = {5, 0, 0, 0, 0, 0, 0}; // 7 元素：6 轴尾补 0
      tl::set_servo_csv_velocity(socket_servo, vel);
      std::this_thread::sleep_for(std::chrono::seconds(3));
      // j2以-5°/s运动3s
      vel[0] = 0;
      vel[1] = -5;
      tl::set_servo_csv_velocity(socket_servo, vel);
      std::this_thread::sleep_for(std::chrono::seconds(3));
      // j3以5°/s运动3s
      vel[1] = 0;
      vel[2] = 5;
      tl::set_servo_csv_velocity(socket_servo, vel);
      std::this_thread::sleep_for(std::chrono::seconds(3));
      // j4以-5°/s运动3s
      vel[2] = 0;
      vel[3] = -5;
      tl::set_servo_csv_velocity(socket_servo, vel);
      std::this_thread::sleep_for(std::chrono::seconds(3));
      // j5以5°/s运动3s
      vel[3] = 0;
      vel[4] = 5;
      tl::set_servo_csv_velocity(socket_servo, vel);
      std::this_thread::sleep_for(std::chrono::seconds(3));
      // j6以-5°/s运动3s
      vel[4] = 0;
      vel[5] = -5;
      tl::set_servo_csv_velocity(socket_servo, vel);
      std::this_thread::sleep_for(std::chrono::seconds(3));

      // 归零后关闭（避免急停）
      std::vector<double> zero(7, 0.0);
      tl::set_servo_csv_velocity(socket_servo, zero);
      std::this_thread::sleep_for(std::chrono::milliseconds(20));
      ret = tl::close_servo_csv_mode(socket_servo);
      print_result("close_servo_csv_mode", ret);
    }
  }
  std::cout << std::endl;

  disable_servo(socket_fd);
  tl::disconnect_robot(socket_fd);
  tl::disconnect_robot(socket_servo);
  std::cout << "[INFO] 已断开连接" << std::endl;
  return 0;
}
