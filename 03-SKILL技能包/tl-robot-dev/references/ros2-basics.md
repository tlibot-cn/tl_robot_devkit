# ROS2 基础事实（ros2-basics）

> 适用：`02-ROS2/V3.2.0（当前）/`（上游 tag `V3.2.0`）
> 核对日期：2026-12-05｜依据：源码实读 + 上游 README + 真机日志截图
> **本文件只写"是什么/怎么启动/去哪查"，不写排障流程**（排障流程等下一个版本 tag 再补）。
> 标注「未本机复核」的条目，使用前请以现场实测为准。

## 一、版本与覆盖

| 项 | 值 |
|---|---|
| ROS2 版本 | **V3.2.0**（与上位机 SDK V3.2.0 同名，不同仓库） |
| 对应 SDK | V3.2.0 |
| 对应控制器 | 24.10.0-20261112150423 |
| 支持机型 | **14 款**（24 款为开发线，待下个版本发布） |
| 环境 | Ubuntu 22.04 + ROS2 **Humble** |

14 款：`tcb605` `tcb605f` `tcb605l` `tcb605lv` `tcb605v` `tcb610` `tcb610v`
`tcb705` `tcb705f` `tcb705l` `tcb705lv` `tcb705v` `tcb710` `tcb710v`

## 二、Windows 上怎么测

| 部分 | 建议 | 说明 |
|---|---|---|
| 上位机 SDK / 技能脚本 | 原生 Windows | Python 3.10 + 三平台库齐全 |
| ROS2 | **WSL2（Ubuntu 22.04）** | 原生 Windows 上 MoveIt2 / Gazebo **未验证**；上游基线是 Ubuntu |
| 真机联调 | WSL2 可访问控制器网络 | WSL2 默认 NAT，需确认能访问控制器 IP（必要时用 mirrored 网络） |

> `check_build_windows.ps1` 属 SDK 通道，原生 Windows 就能跑；它**不测** ROS2。

## 三、包地图（10 个）

| 包 | 职责 |
|---|---|
| `tl_driver` | 驱动：话题/服务/Action 实现，内部调 TL SDK（6001/7000） |
| `tl_ros2_interface` | `msg` / `srv` / `action` 定义（**接口的唯一权威**） |
| `tl_description` | URDF / mesh / rviz / joint_names |
| `tl_bringup` | 一键启动聚合（14 个机型各一个 launch） |
| `tl_moveit2_config` | 14 套 MoveIt2 配置 |
| `tl_gazebo` | 仿真模型与启动 |
| `tl_hardware` | ros2_control 硬件接口 |
| `tl_example` | 使用示例（C++） |
| `tl_teleop` / `tl_teleop_f710` | VR / 手柄遥操作 |

## 四、启动方式（两种，别混用）

```bash
source /opt/ros/humble/setup.bash
source install/setup.bash

# 1) 只起驱动（可改 IP / 机型）
ros2 launch tl_driver tl_driver.launch.py arm_type:=tcb710 arm_ip:=192.168.1.13

# 2) 起驱动 + 模型（一键，按机型）
ros2 launch tl_bringup tl_tcb710_bringup.launch.py
```

参数事实（源码实读）：

| 参数 | 默认 | 说明 |
|---|---|---|
| `arm_type` | `tcb605` | 必须是 14 款之一，否则启动报 `Unsupported arm_type` |
| `arm_ip` | `192.168.1.13` | **只有 `tl_driver.launch.py` 有** |

> ⚠️ `tl_bringup/tl_<arm_type>_bringup.launch.py` **不声明 `arm_ip`**，它只把 `arm_type` 传给 driver。
> 也就是：**用 bringup 时无法通过命令行换 IP**；要换 IP 就单独起 `tl_driver.launch.py`，或用配置文件。

## 五、⚠️ 启动即上电（安全前置）

`tl_driver` 启动流程（`src/node/driver_node.cpp`）：

```text
连接 6001/7000 → clear_error → 构建本地运动学 → power_off → power_on → 等 2s → 开状态流
```

- **启动驱动就会自动上电**，没有"只连不上电"的启动参数（源码中未发现开关）。
- 因此：**没有现场许可，不要执行 `ros2 launch tl_driver ...`**。
- 真机日志可印证：`[PowerOn]: successfully power on, servo_state = 3`、`上电延时2s...`。

## 六、接口规模与查法

| 类型 | 数量（实测） |
|---|---|
| `msg` | **11** |
| `srv` | **34** |
| `action` | **2**（`Move` / `PlayTrack`） |

**查接口的唯一正确做法**：看 `src/tl_ros2_interface/`，不要去猜名字。

```bash
# 有哪些服务/话题（真机）
ros2 service list | grep tl_driver
ros2 topic list

# 某个服务的类型与字段
ros2 service type /tl_driver/get_dh_param
ros2 interface show <类型名>

# 读一次关节状态（只读）
ros2 topic echo /joint_states --once
```

> 上面命令的**形态**来自上游 README 与真机截图，**未在本机复核**；服务名以 `ros2 service list` 实际输出为准。

## 七、单位（REP 103，与 SDK 不同）

| 接口/话题 | ROS2 单位 | 控制器/SDK 单位 |
|---|---|---|
| `/joint_states` | rad、rad/s、‰ 额定扭矩 | 度、度/s、‰ |
| `/tcp_pose` | m + rad | mm + 度（同步查询）/ mm + rad（MCS 流） |
| `move_linear` 速度 | m/s | mm/s |
| `open_servoj` 的 vmax/amax/jmax | rad/s、rad/s²、rad/s³ | 度制 |
| `set_servo_cst_torque` | ‰ 额定扭矩 | ‰（不换算） |

完整对照：`src/tl_driver/doc/tl_driver单位对照表.md`。

## 八、已知问题（V3.2.0）

| 问题 | 影响 | 状态 |
|---|---|---|
| MoveIt2 SRDF 碰撞对偏少（如 `tcb605` 13 对 vs 开发线 15 对） | 可能误报碰撞 | 开发线已补齐，待下个版本 |
| `tl_example/ex_info_query` 对部分响应按 `success` 处理，而 FK/IK 返回 `int32 status` | 编译该示例可能报错 | 开发线已修，待下个版本 |

## 九、明确不覆盖

- MoveIt2 / Gazebo 的调参与故障排查
- VR / 手柄遥操作的使用与标定
- `tl_hardware`（ros2_control）的实现细节
- ROS2 侧的成体系排障流程（计划在下个版本 tag 后补）

## 十、出处

| 内容 | 位置 |
|---|---|
| 启动参数、自动上电 | `src/tl_driver/launch/tl_driver.launch.py`、`src/node/driver_node.cpp` |
| bringup 组成 | `src/tl_bringup/launch/tl_<arm_type>_bringup.launch.py` |
| 接口定义 | `src/tl_ros2_interface/{msg,srv,action}/` |
| 单位与话题 | `src/tl_driver/doc/tl_driver单位对照表.md`、`src/tl_driver/doc/tl_driver接口说明书.md` |
| 机型覆盖 | `src/tl_bringup/launch/`（14 个文件）、`00-总览/机型总表.md` |
