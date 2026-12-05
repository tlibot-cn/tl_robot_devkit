# TL Robot Arm SDK

通过 **C++** 或 **Python** 远程控制机器人控制器的 SDK。基于 TCP/IP 通信，提供运动控制、IO 控制、作业管理、Modbus 等完整接口。

对外交付为**单一合并库** `libtl_host.so`（Windows: `tl_host.dll`）+ `tl_host.lib` + 自包含头文件（`include/` 下 `tl_api.h` 等）：所有接口位于 `namespace tl`，提供连接/运动/伺服插值/恒力/IO/作业/Modbus/轨迹等常用接口。Python 绑定为 nanobind 自产单模块（`_tl_host`），入口 `tl_interface.py`。

---

## SDK 能做什么

- **关节运动**（MoveJ）和 **直线运动**（MoveL）—— 发送目标位置，非阻塞执行
- **伺服实时跟踪**（servoJ）—— 10ms 周期高频透传，实时控制每个关节角度
- **周期同步模式**（CSV / CST）—— 按固定周期下发关节速度或扭矩，CST 支持由控制器叠加重力补偿（7000 端口）
- **扩展伺服运动**（servo_movej / servo_movel）—— 基于 servoJ 的 250Hz 流式插值：`servo_movej` 仅支持关节角输入，`servo_movel` 仅支持笛卡尔位姿输入（基/工具/用户坐标系）（⚠️ 实验性接口）
- **队列运动** —— 预编排多条轨迹，一次性下发执行
- **IO 控制** —— 读写数字/模拟输入输出
- **作业管理** —— 创建、编辑、运行机器人作业文件
- **Modbus 通信** —— 主站/从站、TCP/RTU，读写外部设备寄存器
- **信息查询** —— 当前位置、伺服状态、运行状态、DH 参数、关节温度、电机电流与关节电压等
- **运动学解算与坐标变换**（`get_forward_kinematics` / `get_inverse_kinematics` / `convert_cartesian_coord`）—— 关节角 ↔ 笛卡尔位姿正逆解，基/工具/用户坐标系间位姿互转（需连接控制器）
- **本地正逆解与本地坐标变换**（`RobotModel<6>` / `RobotModel<7>`、`quat2rpy` 等，`include/tl_robot_model.h` / `include/tl_utility.h`）—— 在 SDK 内完成的**纯本地计算，无需连接控制器**：基坐标系正逆解（工具手变换、`form` 分支选解与枚举、7 轴臂角 ψ 规划）与姿态 / 坐标数学工具
- **六维力传感器** —— 通讯参数设置与数据读取
- **轨迹记录与回放** —— 拖拽示教记录轨迹，回放复现
- **拖动轨迹文件管理** —— 查询控制器中保存的拖动轨迹列表（.json 与 .txt 两种格式），批量导出到本地备份、从本地导入（同名覆盖）、按文件名回放、删除（`drag_trajectory_get_list` / `drag_trajectory_export` / `drag_trajectory_import` / `drag_trajectory_playback` / `drag_trajectory_delete`）
- **状态回调** —— 注册错误/警告/机器人状态回调，异步接收控制器事件
- **夹爪 / 灵巧手控制** —— 通过 Modbus（TCP/RTU）控制末端执行器
- **恒力控制** —— 恒力驻留/扫动（`open_constforce` 等，后台线程恒力闭环，运行中可实时调整目标力与目标位姿）（⚠️ 实验性接口）
- **Python 调用** —— nanobind 自产绑定（`tl_interface.py` + `_tl_host`），函数名与 C++ 一致

---

## 示例程序

- C++ 示例 → [`../04-示例/cpp/README.md`](../04-示例/cpp/README.md)
- Python 示例 → [`../04-示例/py/README.md`](../04-示例/py/README.md)

所有示例覆盖连接控制、运动控制、队列运动、servoJ 实时跟踪、周期同步伺服（CSV/CST）、扩展伺服运动、IO、Modbus、作业管理、坐标变换、错误处理、力传感器、手柄遥操作、轨迹记录回放、拖动轨迹文件管理、状态回调、夹爪控制、恒力控制等功能。

---

## 目录结构

SDK 交付的核心文件：

```
your_project/
├── include/                  # 对外头文件（唯一接口，namespace tl，自包含）
│   ├── tl_api.h              #   汇总入口（一站式包含）
│   ├── tl_interface.h        #   连接/伺服/运动/坐标/传感器
│   ├── tl_types.h            #   常用类型定义
│   └── ...                   #   tl_robot_model / tl_utility / tl_force / tl_servo_ext / tl_admittance / tl_constant_force / tl_io / tl_job_operate / tl_modbus / tl_queue_operate / tl_track 等
├── lib/                      # 平台动态库 + Python 绑定
│   ├── linux/
│   │   ├── x86/              # Linux x86_64
│   │   │   ├── libtl_host.so           # 合并库（全部 C++ API + 扩展伺服）
│   │   │   └── python/                 # nanobind 绑定
│   │   │       ├── tl_interface.py     #   统一入口
│   │   │       └── _tl_host.cpython-310-*.so  # nanobind 扩展模块
│   │   └── arm64/            # Linux ARM64
│   │       ├── libtl_host.so           # 合并库（交叉编译）
│   │       └── python/                 # nanobind 绑定（aarch64 平台标签）
│   │           ├── tl_interface.py     #   统一入口
│   │           └── _tl_host.cpython-310-*.so  # nanobind 扩展模块
│   └── windows/              # Windows x86_64
│       ├── tl_host.dll                 # 动态库（Release）
│       ├── tl_host.lib                 # 导入库（Release）
│       ├── debug/                      # 调试版库（Windows 专有）
│       │   ├── tl_host.dll             #   动态库（Debug）
│       │   ├── tl_host.lib             #   导入库（Debug）
│       │   └── tl_host.pdb             #   调试符号（供调试器定位 SDK 内部调用）
│       └── python/                     # nanobind 绑定（Release）
│           ├── tl_interface.py         # 统一入口
│           └── _tl_host.cp310-win_amd64.pyd  # nanobind 扩展模块
├── docs/                     # 产品文档
└── examples/                 # 示例程序
    ├── cpp/                  # C++ 示例源码 + CMakeLists.txt
    └── py/                   # Python 示例
```

在自有工程中接入与编译（C++ include/链接、CMake Presets、传统编译、Windows 调试版库、Python 绑定路径设置）见 `docs/` 下对应说明文档第 3 章「工程接入与编译」；操作系统、编译器与运行依赖（Linux glibc / libstdc++ 基线、Windows VC++ 运行库、Python 3.10）见两份文档第 2 章「支持的操作系统、软件版本与运行依赖」。

---

## 注意事项

- **默认 IP**：`192.168.1.13`，请确保控制器网络可达
- Python 绑定为 nanobind 自产单模块 `_tl_host`（`tl_interface.py` 为入口），函数名与 C++ 接口一致
- 部分接口仅在特定机器人模式下可用（示教/运行/远程），详见头文件注释
- **周期同步模式（CSV/CST）**：需控制器 24.03 及以上版本；CST 直接向关节下发力矩，属危险操作，请先在仿真验证并接急停
- Linux CMake 构建已嵌入 RPATH 无需额外设置；Windows 需将 `tl_host.dll` 放在可执行文件同目录或 `PATH` 中
- Python 绑定需 Python 3.10 环境加载，示例已内置平台自动检测逻辑
- ARM64 Python 绑定为 nanobind 交叉编译产物（`_tl_host.cpython-310-aarch64-linux-gnu.so`），API 与 x86/Windows 一致

---

## 版本历史

详见 [CHANGELOG.md](CHANGELOG.md)。
