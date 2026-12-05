# 资料地图（doc-map）

> 核对日期：2026-12-04
> 本文件是**唯一需要随 SDK 发版而改动**的资料；流程与纪律在 `SKILL.md`。

## 一、本地路径规则（不依赖外网）

```
<devkit>/
├── 00-总览/                          版本对照表 · 机型总表 · 导览
├── 01-上位机/
│   └── v3.2.0（当前）/
│       ├── 01-头文件/include/         16 个 tl_*.h（权威源）
│       ├── 02-库文件/                 linux-x86 / linux-arm64 / windows(+debug)
│       ├── 03-文档/                   CPP/PY 手册（PDF+MD）· 用户手册 · CHANGELOG
│       └── 04-示例/                   cpp/（35）· py/（31）
├── 02-ROS2/                           ROS2 V3.2.0 源码（14 款机型）
├── 03-SKILL技能包/                    技能本体 + 分发物料
└── .agents/skills/tl-robot-dev/         零安装位（与技能本体同源）
```

## 二、权威顺序（冲突时照这个判）

```
头文件 include/*.h
  > 导出符号（.pyi / nm -D / dumpbin）
  > 接口手册（03-文档/*.pdf|*.md）
  > 用户手册（README-用户手册.md）
  > 示例代码
```

**文档里有、头文件里没有的接口 = 不可用**。遇到这种，改用等价接口并记问题台账。

## 三、接口手册怎么定位

文档两大块，**先判端口再翻章节**：

| 章节 | 内容 | 前提 |
|---|---|---|
| `4.1` | 通用规则（端口、上电、清错、7 元素、返回值） | 必读 |
| `4.2 ~ 4.3` | 连接管理、日志 | 6001 |
| `4.4` | 基础状态查询（位置/运行状态/伺服状态/模式/DH/关节参数/轴数） | 6001 |
| `4.5` | 伺服状态与系统参数（上电/下电/清错/速度/零位/回调） | 6001 |
| `4.6 ~ 4.8` | 六维力、碰撞检测、电机与关节监控 | 6001 |
| `4.9 ~ 4.10` | 作业运动（job_*）、实时运动（robot_movej/movel/go_home） | 6001 |
| `4.11 ~ 4.14` | 坐标系、工具手、点动、全局路点 | 6001 |
| `4.15` | 模式切换、数字/模拟 IO | 6001 |
| `4.16` | 坐标变换数学、正逆解（需连接） | 6001 |
| `4.17` | Modbus（主站/RTU/TCP） | 6001 |
| `4.18` | 队列运动 | 6001 |
| `4.19` | 拖拽示教、轨迹记录回放 | 6001 |
| `4.20` | **本地**运动学（RobotModel6/7，纯本地计算） | 无需连接 |
| `5.1` | servoJ / CSV / CST | **7000**，五组互斥 |
| `5.2` | 伺服插值 servo_movej/servo_movel（实验性） | **7000** |
| `5.3` | 恒力驻留（实验性） | **7000** |

## 四、示例对照（先跑哪个）

| 目的 | C++ | Python |
|---|---|---|
| 只验证连通 | `ex_connect.cpp` | `ex_connect.py` |
| 只读信息 | `ex_info_query.cpp` | `ex_info_query.py` |
| 上电/下电状态机 | `ex_servo.cpp` | `ex_servo.py` |
| MoveJ / MoveL | `ex_move_control.cpp` | `ex_move_control.py` |
| servoJ（7000，10ms） | `ex_servoj.cpp` | `ex_servoj.py` |
| CSV / CST（7000） | `ex_servo_csv.cpp` / `ex_servo_cst.cpp` | 同名 `.py` |
| 伺服插值（250Hz） | `ex_servo_movej.cpp` / `ex_servo_movel.cpp` | 同名 `.py` |
| 队列运动 | `ex_queue_motion.cpp` | `ex_queue_motion.py` |
| IO / Modbus | `ex_digital_io` / `ex_inspire_claw` / `ex_omnipicker_claw` | 同名 |
| 本地运动学 | `ex_local_kinematics.cpp` | `ex_local_kinematics.py` |
| 坐标/工具手 | `ex_coord_tool` / `ex_coord_transform` | 同名 |
| 错误回调 | `ex_error_callback.cpp` | `ex_error_callback.py` |
| 状态订阅（7000） | `ex_robot_state_callback.cpp` | `ex_robot_state_callback.py` |

> C++ 与 Python 示例一一对应，**同一功能的两份实现是核对单位与返回值形态的最好材料**。

## 五、外部入口（本地查不到时才用）

| 入口 | 地址 | 用途 |
|---|---|---|
| 官网下载中心 | <https://www.tlibot.com/download/1.html> | 发行包、产品资料 |
| 官网技术支持 | <https://www.tlibot.com/arm/2.html> | 资料检索入口 |
| 技术支持电话 | 0816-2120022 | 文档查不到、现场故障 |
| 技术支持邮箱 | TLIBOT@163.com | 书面问题、版本索取 |

⚠️ 天链**没有**公开的开发者文档站、`llms.txt` 或知识库问答接口。不要假设这些存在，
也不要把外部论坛/第三方博客当权威源。

## 六、异常情况处理

| 情况 | 处理 |
|---|---|
| `01-头文件` 与 `03-文档` 的接口对不上 | 以头文件为准；记问题台账；标注文档版本 |
| 手册 PDF 与 MD 不一致 | 以 PDF 为准（官方发布形态），MD 仅用于检索 |
| 示例编不过 | 先查 ABI（Debug/Release、架构、Python 版本），再查 include 路径 |
| 目录缺失 / 说明写"暂无" | 如实告知"当前未收录"，**不要**用旧版或猜测替代 |
| 需要旧版 NRC SDK | 走技术支持索取，不要从现场拷贝未知版本 |

## 七、与技能分发的关系

- 技能本体：`03-SKILL技能包/tl-robot-dev/`（规范路径）
- 零安装位：`.agents/skills/tl-robot-dev/`（**同源、内容一致**）
- 取全判据：`03-SKILL技能包/文件清单与校验值.md` 的**文件数 + 字节数 + 校验值**三项
- 只想读不想装：`03-SKILL技能包/tl-robot-dev-单文件版.md`
