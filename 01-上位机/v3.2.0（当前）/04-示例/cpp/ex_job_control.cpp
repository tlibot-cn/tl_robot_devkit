/**
 * ex_job_control.cpp
 * @brief 作业控制相关接口（包括作业文件插入MoveJ、MoveL，打开作业文件，创建作业文件，获取全部作业文件名，运行作业文件）
 * @attention
 *   - 插入作业之前需要先打开一个作业文件
 *   - 确保机械臂供电正常、网络通信正常
 * @note 运行步骤
 *       编译: cd build && cmake .. && make
 *       运行: ./ex_job_control
 */

#include <iostream>
#include <thread>
#include <chrono>
#include "tl_api.h"

#ifdef _WIN32
#include <windows.h>
#endif
void enable_servo(const int socket_fd)
{
  std::cout << "--- 检查伺服状态 ---" << std::endl;

  // 1. 先清除控制器错误和报警，再下电复位确保状态同步
  tl::clear_error(socket_fd);
  std::this_thread::sleep_for(std::chrono::milliseconds(300));
  tl::set_servo_poweroff(socket_fd);
  std::this_thread::sleep_for(std::chrono::milliseconds(300));

  // 2. 检查伺服状态
  tl::ServoState state;
  auto ret = tl::get_servo_state(socket_fd, state);
  if (ret != tl::Result::SUCCESS) {
    std::cerr << "[ERROR] 获取伺服状态失败: " << ret << std::endl;
    return;
  }
  std::cout << "  [信息] 当前伺服状态: " << static_cast<int>(state)
            << " (STOP=停止 READY=就绪 ALARM=报警 RUNNING=运行)" << std::endl;

  if (state == tl::ServoState::ALARM) {
    std::cerr << "[ERROR] 伺服处于报警状态，无法上电，请排查报警原因后重试" << std::endl;
    return;
  }

  if (state == tl::ServoState::RUNNING) {
    std::cout << "[INFO] 机械臂已在使能上电状态" << std::endl;
    return;
  }

  // 3. 上电流程
  if (state == tl::ServoState::STOP) {
    std::cout << "  [信息] 伺服处于停止状态，设置就绪..." << std::endl;
    ret = tl::set_servo_state(socket_fd, tl::ServoState::READY);
    if (ret != tl::Result::SUCCESS && ret != tl::Result::OPERATION_NOT_ALLOWED) {
      std::cerr << "[ERROR] 设置伺服就绪失败: " << ret << std::endl;
      return;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
  }

  std::cout << "  [信息] 上电使能..." << std::endl;
  ret = tl::set_servo_poweron(socket_fd);
  if (ret != tl::Result::SUCCESS) {
    std::cerr << "[ERROR] 上电失败: " << ret << std::endl;
    return;
  }
  std::this_thread::sleep_for(std::chrono::seconds(2));

  // 4. 确认结果
  tl::get_servo_state(socket_fd, state);
  if (state == tl::ServoState::RUNNING) {
    std::cout << "[INFO] 机械臂使能上电成功（servo_state = " << static_cast<int>(state) << "）" << std::endl;
  } else {
    std::cerr << "[ERROR] 机械臂使能上电失败（servo_state = " << static_cast<int>(state) << "）" << std::endl;
  }
}

void disable_servo(const int socket_fd)
{
  tl::ServoState state;
  tl::get_servo_state(socket_fd, state);
  switch (state)
  {
    case tl::ServoState::READY:
        std::cout << "[INFO] 机械臂已使能下电" << std::endl;
        break;
    case tl::ServoState::RUNNING:
        tl::set_servo_poweroff(socket_fd);
        tl::get_servo_state(socket_fd, state);
        std::cout << "[INFO] 机械臂使能下电成功（servo_state = " << static_cast<int>(state) << "）" << std::endl;
        return;
    default:
        break;
  }
  std::cout << "[INFO] 机械臂使能下电失败（servo_state = " << static_cast<int>(state) << "）" << std::endl;
}

/**
 * @brief 轮询等待作业运行结束
 * @note 作业启动后控制器异步进入运行态，只读到停止不足以判定结束；先等待
 *       500 ms，再观测到运行态后等其回到停止。5 秒内始终未见运行态时返回
 *       false（不判定结束），由调用方跳过下电，避免打断尚未启动的作业。
 * @return true 作业已结束；false 无法确认结束（可能仍在运行）
 */
bool wait_job_done(const tl::SOCKETFD socket_fd, const int timeout_seconds)
{
  constexpr auto kStartupWait = std::chrono::milliseconds(500);
  constexpr auto kObserveWindow = std::chrono::seconds(5);
  constexpr auto kPollInterval = std::chrono::milliseconds(100);

  std::this_thread::sleep_for(kStartupWait);
  auto started_at = std::chrono::steady_clock::now();
  bool seen_running = false;
  while (std::chrono::duration_cast<std::chrono::seconds>(std::chrono::steady_clock::now() -
                                                          started_at)
             .count() < timeout_seconds)
  {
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
    if (!seen_running && std::chrono::steady_clock::now() - started_at > kObserveWindow)
    {
      return false; // 未观测到运行态：不能确认作业已结束
    }
    std::this_thread::sleep_for(kPollInterval);
  }
  return false;
}

int main(int argc, char* argv[]) {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8);
#endif
    // 解析命令行参数: ./ex_job_control [-ip 192.168.1.13]，默认 192.168.1.13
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

    // 使能上电
    enable_servo(socket_fd);

    // ----创建作业文件----
    std::string jobName = "TEST_CPP";
    std::cout << "[INFO] **********创建作业文件**********" << std::endl;
    auto ret = tl::job_create(socket_fd, jobName);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 创建作业文件失败，程序退出!" << std::endl;
        return -1;
    }
    std::cout << "[INFO] 创建作业文件成功" << std::endl;
    std::cout << std::endl;

    // ----打开作业文件----
    std::cout << "[INFO] **********打开作业文件**********" << std::endl;
    ret = tl::job_open(socket_fd, jobName);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 打开作业文件失败，程序退出!" << std::endl;
        return -1;
    }
    std::cout << "[INFO] 打开作业文件成功" << std::endl;
    std::cout << std::endl;

    // ----作业文件插入MoveJ----
    std::cout << "[INFO] **********作业文件插入MoveJ**********" << std::endl;
    int line = 1;
    tl::MoveCmd cmd;
    cmd.targetPosType  = tl::PosType::PType;    
    cmd.targetPosName  = "P0001";          
    cmd.coord          = tl::Coord::JOINT;                 
    cmd.velocity       = 40;               
    cmd.acc            = 10;               
    cmd.dec            = 10;              
    cmd.pl             = 0;                 
    cmd.targetPosValue = std::vector<double>{0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0};
    ret = tl::job_insert_moveJ(socket_fd, line, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 作业文件插入MoveJ失败，程序退出!" << std::endl;
        return -1;
    }
    std::cout << "[INFO] 作业文件插入MoveJ成功" << std::endl;
    std::cout << std::endl;

    // ----作业文件插入MoveL----
    std::cout << "[INFO] **********作业文件插入MoveL**********" << std::endl;
    line = 2;
    cmd.targetPosName  = "P0002";
    cmd.coord          = tl::Coord::BASE;  
    cmd.targetPosValue = std::vector<double>{280, 0.0, 380, 3.14, 0.0, 0.0};
    ret = tl::job_insert_moveL(socket_fd, line, cmd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 作业文件插入MoveL失败，程序退出!" << std::endl;
        return -1;
    }
    std::cout << "[INFO] 作业文件插入MoveL成功" << std::endl;
    std::cout << std::endl;

    // ----获取所有作业文件名----
    std::cout << "[INFO] **********获取所有作业文件名**********" << std::endl;
    std::vector<std::vector<std::string>> AllJobNames;
    ret = tl::job_get_all_jobfile_name(socket_fd, AllJobNames);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 获取作业文件名失败，程序退出!" << std::endl;
        return -1;
    }
    int i = 1;
    for (const auto& JobNames : AllJobNames) {
        for (const auto& name : JobNames) {
            std::cout << "[INFO] 作业文件 " << i++ << " 名称: " << name << std::endl;
        }
    }

    // ----运行作业文件----
    std::cout << "[INFO] **********运行作业文件**********" << std::endl;
    ret = tl::job_run(socket_fd, jobName);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 运行作业文件失败，程序退出!" << std::endl;
        return -1;
    }
    std::cout << "[INFO] 运行作业文件成功" << std::endl;
    std::cout << std::endl;

    // ----等待作业运行结束----
    std::cout << "[INFO] **********等待作业运行结束**********" << std::endl;
    const bool job_done = wait_job_done(socket_fd, 60);
    if (job_done)
    {
        std::cout << "[INFO] 作业运行结束" << std::endl;
    }
    else
    {
        std::cerr << "[WARN] 未确认作业结束，跳过下电，请人工确认控制器状态" << std::endl;
    }
    std::cout << std::endl;

    // 使能下电（作业未确认结束时不下电，避免运动中断电）
    if (job_done)
    {
        disable_servo(socket_fd);
    }

    // 断开控制器连接
    std::cout << "[INFO] 断开控制器连接..." << std::endl;
    ret = tl::disconnect_robot(socket_fd);
    if (ret != tl::Result::SUCCESS) {
        std::cerr << "[ERROR] 断开连接失败，程序退出!"<< std::endl;
        return -1;
    }
    std::cout << "[INFO] 断开连接成功" << std::endl;

    return 0;
}
