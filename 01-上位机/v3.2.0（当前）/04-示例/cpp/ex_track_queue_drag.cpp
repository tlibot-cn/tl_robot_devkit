/**
 * ex_track_queue_drag.cpp
 * @brief 拖拽示教 + 轨迹记录/回放 + 拖动轨迹导出备份示例
 * @attention
 *   - 确保机械臂供电正常、网络通信正常
 *   - 拖拽需在示教模式（RobotMode::TEACH）下进行，回放前需切回点动
 *   - 拖拽期间请注意安全，确保周围无人
 *   - 拖拽方式为力矩模式（DragMode::TORQUE），需在 set_teach_type(TeachType::DRAG) 之前设置
 *   - 回放时机械臂会自动运动，请确认回放路径周围无障碍物
 *   - 轨迹固定保存为 dragPos 目录下的 4.txt；回放后导出到 ./drag_traj，再将该目录中的轨迹
 *     （含此前的 2.txt）导入控制器
 *   - 导入会把本次录制的 4.txt 一并写回控制器，因此示例在导入之后删除 4.txt，
 *     控制器上最终只保留导入进来的其他轨迹文件
 *   - 导入前需等控制器文件服务（5000 端口）释放上一个会话，导出后紧接着导入、导入后紧接着删除
 *     都会被拒绝连接，示例会自动等待并重试；回放结果未确认时不改动控制器文件
 * @note 运行步骤
 *       编译: cmake --preset linux-native && cmake --build --preset linux-native
 *       运行: ./build/linux-native/examples/cpp/ex_track_queue_drag [-ip 192.168.1.13]
 *             [-idir ./drag_traj]
 */

#include <iostream>
#include <thread>
#include <chrono>
#include <string>
#include <vector>
#include "tl_api.h"

void enable_servo(const int socket_fd)
{
  std::cout << "--- 检查伺服状态 ---" << std::endl;

  tl::clear_error(socket_fd);
  std::this_thread::sleep_for(std::chrono::milliseconds(300));
  tl::set_servo_poweroff(socket_fd);
  std::this_thread::sleep_for(std::chrono::milliseconds(300));

  tl::ServoState state = tl::ServoState::NONE;
  auto ret = tl::get_servo_state(socket_fd, state);
  if (ret != tl::Result::SUCCESS)
  {
    std::cerr << "[ERROR] 获取伺服状态失败: " << ret << std::endl;
    return;
  }
  std::cout << "  [信息] 当前伺服状态: " << static_cast<int>(state)
            << " (ServoState::STOP/READY/ALARM/RUNNING)" << std::endl;

  if (state == tl::ServoState::ALARM)
  {
    std::cerr << "[ERROR] 伺服处于报警状态，无法上电，请排查报警原因后重试" << std::endl;
    return;
  }

  if (state == tl::ServoState::RUNNING)
  {
    std::cout << "[INFO] 机械臂已在使能上电状态" << std::endl;
    return;
  }

  if (state == tl::ServoState::STOP)
  {
    std::cout << "  [信息] 伺服处于停止状态，设置就绪..." << std::endl;
    ret = tl::set_servo_state(socket_fd, tl::ServoState::READY);
    if (ret != tl::Result::SUCCESS && ret != tl::Result::OPERATION_NOT_ALLOWED)
    {
      std::cerr << "[ERROR] 设置伺服就绪失败: " << ret << std::endl;
      return;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
  }

  std::cout << "  [信息] 上电使能..." << std::endl;
  ret = tl::set_servo_poweron(socket_fd);
  if (ret != tl::Result::SUCCESS)
  {
    std::cerr << "[ERROR] 上电失败: " << ret << std::endl;
    return;
  }
  std::this_thread::sleep_for(std::chrono::seconds(2));

  tl::get_servo_state(socket_fd, state);
  if (state == tl::ServoState::RUNNING)
  {
    std::cout << "[INFO] 机械臂使能上电成功（servo_state = " << static_cast<int>(state) << "）"
              << std::endl;
  }
  else
  {
    std::cerr << "[ERROR] 机械臂使能上电失败（servo_state = " << static_cast<int>(state) << "）"
              << std::endl;
  }
}

void disable_servo(const int socket_fd)
{
  tl::ServoState state = tl::ServoState::NONE;
  tl::get_servo_state(socket_fd, state);
  switch (state)
  {
    case tl::ServoState::READY:
      std::cout << "[INFO] 机械臂已使能下电" << std::endl;
      break;
    case tl::ServoState::RUNNING:
      tl::set_servo_poweroff(socket_fd);
      tl::get_servo_state(socket_fd, state);
      std::cout << "[INFO] 机械臂使能下电成功（servo_state = " << static_cast<int>(state) << "）"
                << std::endl;
      return;
    default:
      break;
  }
  std::cout << "[INFO] 机械臂使能下电失败（servo_state = " << static_cast<int>(state) << "）"
            << std::endl;
}

/**
 * @brief 轮询等待回放结束
 * @note 回放指令下发后控制器需要短暂时间才进入运行态，只读到"停止"不足以判定结束，
 *       因此先观测到运行态（RunState::RUNNING）再等其回到停止；5 秒内始终未见运行态时
 *       视为轨迹极短已结束。
 * @return true 回放已结束；false 等待超时（机械臂可能仍在运动）
 */
bool wait_playback_done(const int socket_fd, const int timeout_seconds)
{
  auto started_at = std::chrono::steady_clock::now();
  bool seen_running = false;

  while (std::chrono::duration_cast<std::chrono::seconds>(std::chrono::steady_clock::now() -
                                                          started_at)
             .count() < timeout_seconds)
  {
    const auto elapsed_ms = std::chrono::duration_cast<std::chrono::milliseconds>(
                                std::chrono::steady_clock::now() - started_at)
                                .count();
    tl::RunState state = tl::RunState::NONE;
    auto ret = tl::get_robot_running_state(socket_fd, state);
    if (ret == tl::Result::SUCCESS)
    {
      if (state == tl::RunState::RUNNING)
      {
        seen_running = true;
      }
      else if (state == tl::RunState::STOP && seen_running)
      {
        return true;
      }
    }
    if (!seen_running && elapsed_ms > 5000)
    {
      return true; // 轨迹极短已结束，或回放未真正启动
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(200));
  }
  return false;
}

/**
 * @brief 通过控制器文件服务执行一次操作，失败时等待后重试
 * @note 控制器的文件服务（5000 端口）同一时间只处理一个会话：上一次操作刚结束时服务仍占用
 *       连接，紧接着发起导入或删除会被拒绝连接（返回 DISCONNECT，日志为
 *       Connect error: Connection refused）。实测上一次操作结束后约 2 秒服务才恢复监听，
 *       因此每次尝试前先等待再调用。
 * @param[in] action 操作名，仅用于日志
 * @param[in] op 实际调用的文件服务接口
 * @param[in] max_attempts 最多尝试次数
 * @return true 操作成功；false 全部尝试失败
 */
template <typename FileOp>
bool retry_file_service(const char *action, FileOp op, const int max_attempts = 3)
{
  constexpr auto kSettle = std::chrono::seconds(3);

  for (int attempt = 1; attempt <= max_attempts; ++attempt)
  {
    std::cout << "[INFO] 等待 " << kSettle.count() << " 秒让控制器文件服务就绪（" << action
              << "，第 " << attempt << "/" << max_attempts << " 次尝试）..." << std::endl;
    std::this_thread::sleep_for(kSettle);

    auto ret = op();
    if (ret == tl::Result::SUCCESS)
    {
      return true;
    }

    std::cerr << "[WARN] " << action << "失败，错误码: " << ret << "（" << static_cast<int>(ret)
              << "）" << std::endl;
    if (ret != tl::Result::DISCONNECT && ret != tl::Result::RECEIVE_FAILED)
    {
      break; // 参数错误等非连接类失败，重试无意义
    }
  }
  return false;
}

int main(int argc, char *argv[])
{
  // 解析命令行参数: ./ex_track_queue_drag [-ip 192.168.1.13] [-idir ./drag_traj]
  //   -ip   控制器 IP，默认 192.168.1.13
  //   -idir 导入目录，缺省与导出目录（./drag_traj）相同
  std::string ip = "192.168.1.13";
  std::string import_dir;
  for (int i = 1; i + 1 < argc; ++i)
  {
    const std::string arg = argv[i];
    if (arg == "-ip" || arg == "--ip")
    {
      ip = argv[i + 1];
      ++i;
    }
    else if (arg == "-idir" || arg == "--import-dir")
    {
      import_dir = argv[i + 1];
      ++i;
    }
  }
  std::string port = "6001";

  std::string version = tl::get_library_version();
  std::cout << "[INFO] SDK 版本: " << version << std::endl;

  // 连接控制器
  std::cout << "[INFO] 连接控制器..." << std::endl;
  auto socket_fd = tl::connect_robot(ip, port);
  if (socket_fd < 0)
  {
    std::cerr << "[ERROR] 连接失败，程序退出!" << std::endl;
    return -1;
  }
  std::cout << "[INFO] 连接成功 (socket=" << socket_fd << ")" << std::endl;

  // 使能上电
  enable_servo(socket_fd);

  // ====================================================================
  // 第一部分：拖拽示教 + 轨迹记录/回放
  // ====================================================================

  // ----切换为示教模式（拖拽需要在示教模式下执行）----
  std::cout << "[INFO] **********切换为示教模式**********" << std::endl;
  {
    auto ret = tl::set_current_mode(socket_fd, tl::RobotMode::TEACH);
    if (ret != tl::Result::SUCCESS)
    {
      std::cerr << "[ERROR] 切换示教模式失败，错误码: " << ret << std::endl;
    }
    else
    {
      std::cout << "[INFO] 已切换为示教模式" << std::endl;
    }
  }
  std::cout << std::endl;

  // ----设置拖拽方式（力矩模式，需在切拖拽类型前设置）----
  std::cout << "[INFO] **********设置拖拽方式（TORQUE）**********" << std::endl;
  {
    tl::DragMode mode = tl::DragMode::TORQUE; // 力矩模式
    auto ret = tl::set_darg_mode(socket_fd, mode);
    if (ret != tl::Result::SUCCESS)
    {
      std::cerr << "[ERROR] 设置拖拽模式失败，错误码: " << ret << std::endl;
    }
    else
    {
      std::cout << "[INFO] 设置拖拽模式成功（mode = " << static_cast<int>(mode) << "，TORQUE）"
                << std::endl;
    }
  }
  std::cout << std::endl;

  // ----设置示教类型为拖拽（0=点动 1=拖拽）----
  std::cout << "[INFO] **********设置示教类型为拖拽**********" << std::endl;
  {
    auto ret = tl::set_teach_type(socket_fd, tl::TeachType::DRAG);
    if (ret != tl::Result::SUCCESS)
    {
      std::cerr << "[ERROR] 设置示教类型失败，错误码: " << ret << std::endl;
    }
    else
    {
      std::cout << "[INFO] 已切换为拖拽示教类型" << std::endl;
    }
  }
  std::cout << std::endl;


  // ----轨迹记录开始（记录拖拽路径）----
  std::cout << "[INFO] **********轨迹记录开始**********" << std::endl;
  {
    double maxSamplingNum = 10000; // 最大采样点数 [200, 12000]
    double samplingInterval = 1; // 采样间隔，单位秒，范围 [0.03, 1]（取1秒，已验证可正常回放）
    auto ret = tl::track_record_start(socket_fd, maxSamplingNum, samplingInterval);
    if (ret != tl::Result::SUCCESS)
    {
      std::cerr << "[ERROR] 轨迹记录开始失败，错误码: " << ret << std::endl;
    }
    else
    {
      std::cout << "[INFO] 轨迹记录已开始（maxSamplingNum=" << maxSamplingNum
                << ", samplingInterval=" << samplingInterval << "s）" << std::endl;
    }
  }
  std::cout << std::endl;

  // 查询轨迹记录状态（未开启时后续步骤可能失败）
  {
    bool record_status = false;
    auto ret = tl::get_track_record_status(socket_fd, record_status);
    if (ret != tl::Result::SUCCESS)
    {
      std::cerr << "[ERROR] 查询轨迹记录状态失败，错误码: " << ret << std::endl;
    }
    std::cout << "[INFO] 当前轨迹记录状态: " << (record_status ? "开启" : "关闭") << std::endl;
    if (!record_status)
    {
      std::cerr << "[ERROR] 轨迹记录未开启，请检查记录是否成功开启" << std::endl;
    }
  }

  // 等待用户手动拖拽记录轨迹（用户拖拽完成后按回车继续）
  std::cout << "[INFO] 机械臂已进入拖拽状态，请手动拖拽机械臂记录轨迹..." << std::endl;
  std::cout << "[INFO] 拖拽完成后请按 Enter 键继续..." << std::endl;
  std::cin.get();

  // ----轨迹记录关闭----
  std::cout << "[INFO] **********轨迹记录关闭**********" << std::endl;
  {
    auto ret = tl::track_record_stop(socket_fd);
    if (ret != tl::Result::SUCCESS)
    {
      std::cerr << "[ERROR] 轨迹记录关闭失败，错误码: " << ret << std::endl;
    }
    else
    {
      std::cout << "[INFO] 轨迹记录已关闭" << std::endl;
    }
  }
  std::cout << std::endl;

  // ----退出拖拽模式----
  std::cout << "[INFO] **********退出拖拽模式**********" << std::endl;
  {
    auto ret = tl::set_teach_type(socket_fd, tl::TeachType::JOG); // 切回点动模式
    if (ret != tl::Result::SUCCESS)
    {
      std::cerr << "[ERROR] 切回点动模式失败，错误码: " << ret << std::endl;
    }
    else
    {
      std::cout << "[INFO] 已切回点动模式" << std::endl;
    }
  }
  std::cout << std::endl;

  // ----轨迹记录保存（轨迹名固定为 4，保存为控制器 dragPos 目录下的 4.txt）----
  std::cout << "[INFO] 等待1秒后保存..." << std::endl;
  std::this_thread::sleep_for(std::chrono::seconds(1));
  std::cout << "[INFO] **********轨迹记录保存（4.txt）**********" << std::endl;

  const std::string traj_name = "4"; // 固定轨迹名：保存后为 dragPos 目录下的 4.txt
  bool saved = false;
  {
    auto ret = tl::track_record_save(socket_fd, traj_name);
    if (ret != tl::Result::SUCCESS)
    {
      std::cerr << "[ERROR] 轨迹记录保存失败，错误码: " << ret << std::endl;
    }
    else
    {
      saved = true;
      std::cout << "[INFO] 轨迹记录已保存（trajName = " << traj_name << "，即 4.txt）" << std::endl;
    }
  }
  const std::string traj_file = traj_name + ".txt"; // 控制器 dragPos 目录中的文件名
  if (!saved)
  {
    std::cout << "[WARN] 轨迹保存失败，跳过回放与文件管理步骤" << std::endl;
  }
  std::cout << std::endl;

  // ---- 查询控制器中的拖动轨迹列表（drag_trajectory_get_list）----
  if (saved)
  {
    std::cout << "[INFO] **********查询拖动轨迹列表（drag_trajectory_get_list）**********"
              << std::endl;
    std::vector<std::string> traj_files;
    auto list_ret = tl::drag_trajectory_get_list(socket_fd, traj_files);
    if (list_ret != tl::Result::SUCCESS)
    {
      std::cerr << "[ERROR] 查询拖动轨迹列表失败，错误码: " << list_ret << std::endl;
    }
    else if (traj_files.empty())
    {
      std::cout << "[INFO] 控制器中暂无拖动轨迹" << std::endl;
    }
    else
    {
      std::cout << "[INFO] 控制器中共有 " << traj_files.size()
                << " 个拖动轨迹（.json/.txt）:" << std::endl;
      bool found = false;
      for (const auto &name : traj_files)
      {
        std::cout << "  - " << name << std::endl;
        found = found || (name == traj_file);
      }
      std::cout << (found ? "[INFO] 列表中已包含本次保存的 " : "[WARN] 列表中未找到本次保存的 ")
                << traj_file << std::endl;
    }
    std::cout << std::endl;
  }

  bool playback_done = false;
  bool motion_unknown = false;

  // ----轨迹回放（按文件名复现已保存的轨迹）----
  if (saved)
  {
    std::cout << "[INFO] 等待1秒后开始回放..." << std::endl;
    std::this_thread::sleep_for(std::chrono::seconds(1));
    std::cout << "[INFO] **********轨迹回放（drag_trajectory_playback: " << traj_file
              << "）**********" << std::endl;
    std::cout << "[WARN] 机械臂将自动回放记录的轨迹，请确认周围安全，按 Enter 键开始..."
              << std::endl;
    std::cin.get();
    int velocity = 50; // 回放速度 [1, 100]
    auto ret = tl::drag_trajectory_playback(socket_fd, traj_file, velocity);
    if (ret != tl::Result::SUCCESS)
    {
      std::cerr << "[ERROR] 轨迹回放失败，错误码: " << ret << "，跳过拖动轨迹导出/导入与轨迹清除"
                << std::endl;
    }
    else
    {
      std::cout << "[INFO] 轨迹回放开始（" << traj_file << ", velocity = " << velocity
                << "），等待完成..." << std::endl;
      playback_done = wait_playback_done(socket_fd, 120);
      if (playback_done)
      {
        std::cout << "[INFO] 轨迹回放完成" << std::endl;
      }
      else
      {
        motion_unknown = true;
        std::cout << "[WARN] 未确认回放结束，跳过文件管理与下电步骤，请人工确认控制器状态"
                  << std::endl;
      }
    }
    std::cout << std::endl;
  }

  // 导出备份后从本地目录导入轨迹；本次录制的 4.txt 在导入之后再删除
  const std::string export_dir = "./drag_traj";
  const std::string import_dir_path = import_dir.empty() ? export_dir : import_dir;
  if (playback_done)
  {
    // ----导出控制器中的全部拖动轨迹到本地目录（末级目录不存在时自动创建）----
    std::cout << "[INFO] **********导出拖动轨迹（drag_trajectory_export）**********" << std::endl;
    auto export_ret = tl::drag_trajectory_export(socket_fd, export_dir);
    if (export_ret != tl::Result::SUCCESS)
    {
      std::cerr << "[ERROR] 拖动轨迹导出失败，错误码: " << export_ret << std::endl;
    }
    else
    {
      std::cout << "[INFO] 拖动轨迹已导出到 " << export_dir << std::endl;
    }
    std::cout << std::endl;

    // ----从本地目录导入轨迹（目录内全部 .txt，同名覆盖，会连同 4.txt 一起写回控制器）----
    std::cout << "[INFO] **********导入拖动轨迹（drag_trajectory_import: " << import_dir_path
              << "）**********" << std::endl;
    if (retry_file_service("拖动轨迹导入",
                           [&]
                           {
                             return tl::drag_trajectory_import(socket_fd, import_dir_path);
                           }))
    {
      std::cout << "[INFO] 拖动轨迹已从 " << import_dir_path << " 导入控制器" << std::endl;
    }
    else
    {
      std::cerr << "[ERROR] 拖动轨迹导入失败，请确认目录存在且其中轨迹文件名合法（.json/.txt）"
                << std::endl;
    }
    std::cout << std::endl;

    // ----轨迹清除（清除控制器中的轨迹记录缓冲区，不影响已保存的文件）----
    std::cout << "[INFO] **********轨迹清除**********" << std::endl;
    {
      auto ret = tl::track_record_delete(socket_fd);
      if (ret != tl::Result::SUCCESS)
      {
        std::cerr << "[ERROR] 轨迹清除失败，错误码: " << ret << std::endl;
      }
      else
      {
        std::cout << "[INFO] 轨迹记录缓冲区已清除" << std::endl;
      }
    }
  }
  std::cout << std::endl;

  // ----删除本次录制的轨迹文件（drag_trajectory_delete: 4.txt）----
  // 导入会把 4.txt 一并写回控制器，因此删除必须放在导入之后；回放结果未确认时不改动控制器文件，
  // 避免在控制器可能仍在读取轨迹时删除。
  if (saved && !motion_unknown)
  {
    std::cout << "[INFO] **********删除录制的轨迹（drag_trajectory_delete: " << traj_file
              << "）**********" << std::endl;
    if (retry_file_service("拖动轨迹删除",
                           [&]
                           {
                             return tl::drag_trajectory_delete(socket_fd, traj_file);
                           }))
    {
      std::cout << "[INFO] 已删除控制器上的 " << traj_file << std::endl;
    }
    else
    {
      std::cerr << "[ERROR] 删除 " << traj_file << " 失败，请手动清理控制器 dragPos 目录"
                << std::endl;
    }
    std::cout << std::endl;
  }

  // 使能下电（回放结果未确认时不主动下电，避免运动中断电）
  if (motion_unknown)
  {
    std::cout << "[WARN] 机械臂可能仍在运动，跳过下电，请人工确认控制器状态后下电" << std::endl;
  }
  else
  {
    disable_servo(socket_fd);
  }

  // 断开控制器连接
  std::cout << "[INFO] 断开控制器连接..." << std::endl;
  auto ret = tl::disconnect_robot(socket_fd);
  if (ret != tl::Result::SUCCESS)
  {
    std::cerr << "[ERROR] 断开连接失败，程序退出!" << std::endl;
    return -1;
  }
  std::cout << "[INFO] 断开连接成功" << std::endl;

  return 0;
}
