/**
 * ex_robot_state_callback.cpp
 * @brief 7000 端口状态订阅：分别订阅关节坐标(ACS)、基坐标(MCS)、关节速度、关节力矩，
 *        并统计 10ms 周期连续推送的实际帧率
 * @attention
 *   - 需连接控制器的 7000 端口（高频状态端口）
 *   - 回调函数在独立线程中触发，不能做耗时操作；示例回调只计数并保存首帧样本
 *   - 7000 端口与 6001 端口相互独立，需分别 connect/disconnect
 *   - interval 仅 mode=1 时有效，范围 [10,60000] ms；10ms 对应理论帧率 100Hz
 *   - 实际帧率受网络、控制器负载与订阅字段数量影响，帧率按首末帧时间戳计算
 * @note 运行步骤
 *       编译: cd build && cmake .. && make
 *       运行: ./ex_robot_state_callback [-ip 192.168.1.13]
 */

#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <mutex>
#include <string>
#include <thread>
#include "tl_api.h"

// 单次订阅的统计量：回调线程写，主线程读
std::atomic<uint64_t> g_frame_count{0};   // 已收到帧数
std::atomic<int64_t> g_first_frame_ns{0}; // 首帧时间戳（steady_clock，纳秒）
std::atomic<int64_t> g_last_frame_ns{0};  // 末帧时间戳（steady_clock，纳秒）
std::mutex g_sample_mutex;                // 保护首帧样本
std::string g_sample_frame;               // 首帧原始状态帧

void reset_statistics()
{
  g_frame_count.store(0);
  g_first_frame_ns.store(0);
  g_last_frame_ns.store(0);
  std::lock_guard<std::mutex> lock(g_sample_mutex);
  g_sample_frame.clear();
}

// 回调函数：收到控制器状态时被调用（独立线程，不能做耗时操作）
void on_robot_state(const char *message)
{
  if (message == nullptr)
  {
    return;
  }
  const int64_t now_ns = std::chrono::duration_cast<std::chrono::nanoseconds>(
                             std::chrono::steady_clock::now().time_since_epoch())
                             .count();
  const uint64_t index = g_frame_count.fetch_add(1);
  if (index == 0)
  {
    g_first_frame_ns.store(now_ns);
  }
  g_last_frame_ns.store(now_ns);

  // 只保留首帧样本，避免 100Hz 打印刷屏
  std::lock_guard<std::mutex> lock(g_sample_mutex);
  if (g_sample_frame.empty())
  {
    g_sample_frame = message;
  }
}

// 单次订阅的字段组合
struct SubscribeCase
{
  const char *name;
  int position;      // 0-关节坐标(ACS) 1-基坐标(MCS) -1-不订阅坐标
  bool joint_speed;  // 关节速度
  bool joint_torque; // 关节力矩
};

// 停止持续推送
void stop_push(tl::SOCKETFD sock_7000)
{
  tl::RobotState param;
  param.channel = 1;
  param.stop = true;
  tl::get_robot_state(sock_7000, param);
}

// 等待推送收尾：连续 200ms 没有新帧即认为已停止（最多等 1 秒），
// 避免上一用例的迟到帧混入下一用例的统计
void wait_push_stopped()
{
  constexpr int kQuietMs = 200; // 判定静默所需的时长
  constexpr int kTimeoutMs = 1000;
  const auto deadline = std::chrono::steady_clock::now() + std::chrono::milliseconds(kTimeoutMs);
  uint64_t last_seen = g_frame_count.load();
  auto last_change = std::chrono::steady_clock::now();

  while (std::chrono::steady_clock::now() < deadline)
  {
    std::this_thread::sleep_for(std::chrono::milliseconds(20));
    const uint64_t current = g_frame_count.load();
    if (current != last_seen)
    {
      last_seen = current;
      last_change = std::chrono::steady_clock::now();
    }
    else if (std::chrono::steady_clock::now() - last_change >= std::chrono::milliseconds(kQuietMs))
    {
      return;
    }
  }
}

// 由首末帧时间戳计算平均帧率（Hz）；样本不足或时间戳异常时返回 0
double compute_fps(const uint64_t count, const int64_t first_ns, const int64_t last_ns)
{
  if (count < 2 || last_ns <= first_ns)
  {
    return 0.0;
  }
  return static_cast<double>(count - 1) * 1e9 / static_cast<double>(last_ns - first_ns);
}

// 以 interval_ms 为周期持续订阅指定字段，打印首帧样本并统计实际帧率
void run_case(tl::SOCKETFD sock_7000, const SubscribeCase& subscribe_case, const int interval_ms,
              const int duration_s)
{
  std::cout << "\n---------- " << subscribe_case.name << "（interval=" << interval_ms
            << "ms）----------" << std::endl;
  reset_statistics();

  tl::RobotState param;
  param.channel = 1;
  param.stop = false;
  param.mode = 1;               // 1-持续回复
  param.interval = interval_ms; // 单位 ms，10ms 对应理论 100Hz
  param.position = subscribe_case.position;
  param.jointSpeed = subscribe_case.joint_speed;
  param.jointTorque = subscribe_case.joint_torque;

  auto ret = tl::get_robot_state(sock_7000, param);
  if (ret != tl::Result::SUCCESS)
  {
    std::cerr << "[ERROR] 订阅失败，错误码: " << ret << std::endl;
    return;
  }

  std::this_thread::sleep_for(std::chrono::seconds(duration_s));
  stop_push(sock_7000);
  wait_push_stopped(); // 等待末帧回调收尾

  {
    std::lock_guard<std::mutex> lock(g_sample_mutex);
    if (!g_sample_frame.empty())
    {
      std::cout << "[样本] 首帧: " << g_sample_frame << std::endl;
    }
  }

  const uint64_t count = g_frame_count.load();
  if (count < 2)
  {
    std::cout << "[WARN] 仅收到 " << count << " 帧，无法统计帧率" << std::endl;
    return;
  }

  // 用首末帧时间戳计算，避免把 stop 下发与回调收尾的延迟算进统计窗口
  const int64_t first_ns = g_first_frame_ns.load();
  const int64_t last_ns = g_last_frame_ns.load();
  const double elapsed_s = static_cast<double>(last_ns - first_ns) / 1e9;
  const double fps = compute_fps(count, first_ns, last_ns);
  if (fps <= 0.0)
  {
    std::cout << "[WARN] 首末帧时间戳异常（跨度 " << elapsed_s << " 秒），无法统计帧率"
              << std::endl;
    return;
  }
  // 理论帧率按传入的 interval 计算
  const double expect_fps = 1000.0 / static_cast<double>(interval_ms);
  const bool reached = std::fabs(fps - expect_fps) <= expect_fps * 0.05;
  const double period_ms = elapsed_s * 1000.0 / static_cast<double>(count - 1);

  std::cout << "[统计] 收到 " << count << " 帧，首末帧跨度 " << elapsed_s << " 秒，平均周期 "
            << period_ms << " ms，实际帧率 " << fps << " Hz（理论 " << expect_fps << " Hz，"
            << (reached ? "达标" : "偏差超过 5%") << "）" << std::endl;
}

int main(int argc, char *argv[])
{
  // 解析命令行参数: ./ex_robot_state_callback [-ip 192.168.1.13]，默认 192.168.1.13
  std::string ip = "192.168.1.13";
  for (int i = 1; i + 1 < argc; ++i)
  {
    if (std::string(argv[i]) == "-ip" || std::string(argv[i]) == "--ip")
    {
      ip = argv[i + 1];
      break;
    }
  }
  std::string port_6001 = "6001";
  std::string port_7000 = "7000";

  std::string version = tl::get_library_version();
  std::cout << "[INFO] SDK 版本: " << version << std::endl;

  // ---- 连接 6001 端口（控制端口）----
  std::cout << "[INFO] 连接 6001 端口..." << std::endl;
  auto sock_6001 = tl::connect_robot(ip, port_6001);
  if (sock_6001 < 0)
  {
    std::cerr << "[ERROR] 连接 6001 失败" << std::endl;
    return -1;
  }
  std::cout << "[INFO] 6001 连接成功 (socket=" << sock_6001 << ")" << std::endl;

  // ---- 连接 7000 端口并注册状态回调 ----
  std::cout << "\n========== 连接 7000 端口 ==========" << std::endl;
  tl::SOCKETFD sock_7000 = tl::connect_robot(ip, port_7000);
  if (sock_7000 < 0)
  {
    std::cerr << "[ERROR] 连接 7000 失败" << std::endl;
    tl::disconnect_robot(sock_6001);
    return -1;
  }
  std::cout << "[INFO] 7000 连接成功 (socket=" << sock_7000 << ")" << std::endl;

  std::cout << "[INFO] 注册状态回调..." << std::endl;
  auto ret = tl::robot_state_callback(sock_7000, on_robot_state);
  if (ret != tl::Result::SUCCESS)
  {
    std::cerr << "[ERROR] 注册回调失败，错误码: " << ret << std::endl;
    tl::disconnect_robot(sock_7000);
    tl::disconnect_robot(sock_6001);
    return -1;
  }
  std::cout << "[INFO] 回调注册成功" << std::endl;

  // ---- 分别订阅 ACS / MCS / 关节速度 / 关节力矩，10ms 周期统计帧率 ----
  constexpr int kIntervalMs = 10; // 10ms 对应理论 100Hz
  constexpr int kDurationS = 3;  // 每个用例的统计时长（秒）
  const SubscribeCase cases[] = {
      {"关节坐标 ACS", 0, false, false},
      {"基坐标 MCS", 1, false, false},
      {"关节速度", -1, true, false},
      {"关节力矩", -1, false, true},
  };
  for (const auto& subscribe_case : cases)
  {
    run_case(sock_7000, subscribe_case, kIntervalMs, kDurationS);
  }

  // ---- 断开 7000 ----
  std::cout << "\n========== 断开 7000 端口 ==========" << std::endl;
  tl::disconnect_robot(sock_7000);
  std::cout << "[INFO] 7000 端口已断开" << std::endl;

  // ---- 断开 6001 ----
  std::cout << "\n========== 断开 6001 端口 ==========" << std::endl;
  tl::disconnect_robot(sock_6001);

  std::cout << "[INFO] 测试完毕" << std::endl;
  return 0;
}
