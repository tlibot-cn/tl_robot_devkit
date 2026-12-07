# 天链（TL）技能包 · 单文件版（v0.1.11）

> 由 `_维护/gen_manifest.py` 自动生成，勿手改。
> 规范版本在 `tl-robot-dev/`；本文件仅用于「一次读完」。

## 目录

- `SKILL.md` — 技能主文件：九步流程、排障入口、返回码、硬约束速查（先读这个）
- `assets/cmake_minimal/CMakeLists.txt` — 最小 C++ 工程 CMake 模板
- `assets/cmake_minimal/main.cpp` — 最小 C++ 示例（只读）
- `assets/py_minimal/main.py` — 最小 Python 工程模板
- `references/conventions-units.md` — 单位/坐标系/模式/向量长度/返回值形态
- `references/doc-map.md` — 资料地图：每类资料在哪、权威顺序（随发版更新）
- `references/feedback.md` — 问题台账 SOP（本地留档、脱敏白名单、模板）
- `references/knowledge-routing.md` — 问题 → 去哪查
- `references/pitfalls.md` — A 动作清单 + B 坑位速查（每条带出处）
- `references/ros2-basics.md` — —
- `references/verify-playbook.md` — 三级验证 + 真机两档 + 探针优先
- `references/version-triage.md` — 版本/代际判别与兼容矩阵（开工第一站）
- `scripts/README.md` — 脚本用法
- `scripts/baseline.json` — 一致性检查基线（自动生成，勿手改）
- `scripts/check_build_linux.sh` — 三级自检（Linux）
- `scripts/check_build_windows.ps1` — 三级自检（Windows）
- `scripts/check_docs_consistency.py` — 头文件↔pyi↔手册 一致性 / 基线对比
- `scripts/check_links.py` — Markdown 坏链检查
- `scripts/check_versions.py` — 版本三方核对（含 ROS2）
- `scripts/gen_doc_index.py` — 本地文档索引与检索
- `scripts/log_issue.py` — 本地问题台账（脱敏、不联网）
- `scripts/probe_api.py` — 探针：符号/类型/返回值形态 + 可选只读档
- `scripts/selfcheck.sh` — 一键自检（清单/版本/一致性/坏链）

---


<!-- ===== SKILL.md ===== -->

## 文件：SKILL.md

---
name: tl-robot-dev
description: "做天链（TL）TCB 系列协作机械臂二次开发与联调排障时用（上位机 SDK 为主，含 ROS2 基础事实）。**动手前必须先做 Gate 0 澄清**：信息不全时只输出待确认清单、不直接写代码；随后版本分诊 → 定位资料 → 生成 → 三级验证。连不上/上电失败/servo 无响应走排障入口。"
version: 0.1.11
author: tlibot
platforms: [linux, windows]
tags: [tianlian, tl, tcb, robot, sdk, 二次开发, python, cpp, devkit, agent, skill]
---

# 天链（TL）协作机械臂二次开发 · 流程导航

> - 面向 TCB 系列协作机械臂的**上位机 SDK**（C++ / Python）二次开发。
> - **接到“写程序/改代码”需求的第一个动作：执行 Gate 0（见下）** —— 信息不全先问、不直接给代码。
> - 对应：**SDK V3.2.0**（2026-11-23）· 控制器 **24.10.0-20261112150423** · Python 3.10
> - 本技能自带 `references/`（资料地图 · 版本分诊 · 问题索引 · 避坑清单 · 验证 SOP · 单位与约定 · 问题台账）与 `scripts/`（自检 · 探针 · 文档一致性 · 索引生成 · 版本核对 · 台账），**可整目录拷贝**到任何支持 Agent Skills 的平台。
> - **v0.1 覆盖范围：流程以上位机 SDK 为主。** ROS2 提供**基础事实页**（启动/接口/单位/已知问题/Windows 建议），但尚无成体系排障流程；Web 示教器插件、伺服透传专题未纳入。

## ⛔ Gate 0 · 先澄清再动手（最高优先级，先于第 0 步）

**触发**：用户第一次提出“写程序 / 改代码 / 做集成”的需求，或需求范围发生变化。

**硬规则（违反即视为答错，输出前先自查）**：

1. **首轮回答不得直接给可运行代码**。第一轮只做两件事：列「确认清单」+ 提出待确认项，然后**停下等回答**。
2. 违规判据：回答里出现 `#include` / `import tl_interface` / 完整 `main()` / 完整类定义，
   而确认清单尚未得到用户确认 → 停下，改成先问。
3. **一轮问完**，用表格，不要一次挤一条；也不要问已能从上下文看出的项。
4. 用户明确说“别问，直接给代码”时 → 可以给，但**必须在开头列出全部假设**（机型/轴数/OS/Python 版本/端口），
   并在结尾写“假设错了需要改哪几处”。

**必问 4 项（缺任一项不得写代码）**：

| # | 问什么 | 为什么必须先问 |
|---|---|---|
| 1 | 语言与形态：C++ 还是 Python？控制台 / 界面 / 集成进现有工程 | 决定 API 形态、返回值处理、构建方式 |
| 2 | 运行环境：OS + 架构（Win/Linux、x86_64/ARM64）+ 编译器或 Python 版本 | 决定库目录、ABI、`/utf-8`、C++17 |
| 3 | 机型与轴数：具体 `arm_type`（如 tcb605）、6 轴还是 7 轴 | 决定向量长度、DH、限位 |
| 4 | 控制器与现场：控制器版本、是否有真机与 IP；能否动作、谁在现场 | 决定能否上进阶验证、是否需要安全闸门 |

**可假设 3 项（不问，但必须在回答里标注“假设”）**：
功能范围（默认：连接 → 状态 → 上电 → 点位运动）、交付形态（默认：可编译源码 + 说明）、
速度倍率（默认：低速 10%）。

**提问模板（直接抄）**：

```text
动手前需要确认 4 件事（其余我按默认假设做，会标注出来）：
1. 语言与形态：
2. 运行环境（OS / 架构 / 编译器或 Python 版本）：
3. 机型与轴数（arm_type，6 或 7 轴）：
4. 控制器版本 / 是否有真机与 IP / 现场能否动作：
不确认就写代码，很容易“能编译但对不上现场”。
```

> 用户答完 → 先回一份「已确认 / 未确认（假设）」清单，再进入第 0 步及后续步骤。
> 若用户一次就把信息给全了，则**跳过提问直接开工**（不要为了流程而重复问）。

## 本技能做什么 / 不做什么

**做**：给出从需求到交付的顺序与每步通过条件；说明每类资料在本仓库里的位置；给出验证与安全纪律；给出"必须现查证 / 必须实现测"的清单；提供可直接运行的自检脚本。

**不做**：不替你背答案。接口名、签名、返回码、参数范围、通道数**会随版本变化**，一律以**头文件**与**接口手册**为准，本文件只保留少量"红线级"事实（见《硬约束速查》，每条带核对日期与出处）。

**不覆盖**：ROS2（后续版本）、Web 示教器插件（待确认投放范围）、控制器固件/协议层、工艺选型与售后。

## 第 0 步 · 版本分诊（每次开工先做，不要跳）

天链有两代 SDK 并存，**先判代际再干活**。判错会导致"能编译但行为/单位全错"。

| 你看到的 | 属于 | 怎么办 |
|---|---|---|
| 头文件 `tl_*.h`，`namespace tl`，库 `libtl_host.so` / `tl_host.dll`，Python 模块 `_tl_host` | **新版 TL SDK 3.x**（本技能主线） | 按本文件第 1~9 步 |
| 头文件 `nrc_*.h`，库 `libnrc_host.so` / `nrc_host.dll`，Python 模块 `_nrc_host` | **旧版 NRC SDK 2.x** | 本 devkit **不收录**，转技术支持；**不要**把两代头文件/库混放（识别法见 `references/version-triage.md`） |
| ROS2 功能包、`arm_type=tcb6xx` | ROS2（V3=Web 示教器；V2=老 PC 示教器） | 源码已收录 V3.2.0；技能流程未覆盖 |
| 网页插件、`plugin-sdk/index.js` | Web 示教器插件二次开发 | v0.1 不覆盖，待确认投放范围 |

**版本三方对齐（必做）**：

```python
import tl_interface as tl
print(tl.get_library_version())
# 形如 V3.2.0-0-g99a5905-20261124(Base:2.0.4-20261120-1089a34)
```

- 前半段 = TL SDK 版本（应与 `00-总览/版本对照表.md` 一致）
- `Base:` 段 = 底层协议库版本（**不要**把它当成 SDK 版本）
- 控制器固件版本查接口手册 `get_library_version` 之外的途径，或问现场；SDK 与控制器版本必须成对

**自更新**：本技能 `version:` 字段 + `03-SKILL技能包/文件清单与校验值.md`。拿到新版 devkit 后比对
文件数与校验值，不一致就整目录覆盖（不要只换 `SKILL.md`）。

## 第 1 步 · 排障入口（客户说"有问题/跑不通/不对"时从这里进）

判据：出现「连不上 / 报错 / 没反应 / 不对 / 之前能跑现在不行」→ 走本节；**要新做程序 → 先过 Gate 0，再进第 2 步**。

### 症状 → 最小诊断路径

| 客户的说法 | 按这个顺序查（前一步不过不要跳下一步） | 必须先问清 |
|---|---|---|
| **连不上 / 超时** | ① IP 是否正确（示例默认 `192.168.1.13`）② 端口是否 **6001**（不是 7000；7000 只给伺服）③ 本机与控制器是否同网段、能否 ping ④ 是不是**别的程序还占着**控制器（含上次异常退出的进程）⑤ 用 `connect_robot` 判可达性（**返回 ≥0 不代表已连上**，见硬约束 #24），**不要**用裸 TCP 探端口下结论 | 用什么连（SDK / 自己写的 socket）、报错原文、控制器 IP、是否刚强杀过客户端 |
| **`connect_robot` 返回 -1** | ① 端口/协议是否 6001 ② 控制器是否上电、网络是否通 ③ 是否连到了错误设备 ④ 换一台已知正常的客户端交叉验证 | 同上 + 控制器面板状态 |
| **能连上，一调就失败** | ① 先判**返回码**（见下表）② 句柄是否**跨端口**用了（6001 的句柄传给只认 7000 的接口 → `-2`/`-4`）③ 前置状态（上电了吗？示教模式吗？队列开了吗？） | 哪个接口、返回码、调用顺序 |
| **返回成功，但"没反应"**（最费时间） | ① servoJ：是否先 `open_servoJ` 再 `set_servoJ_pos`（未开就发 → `-4`）② 7 元素向量是否只传了 6 个 ③ 运动指令是否在**示教模式（mode 0）**下发（运行模式不可用）④ 队列是否已 `queue_motion_send_to_controller` ⑤ CST 的重力补偿开关是否与预期相反 | 返回码、序、是否上过电、周期多少 |
| **动了，但数值 / 方向不对** | ① 单位：**关节=度**、笛卡尔位移=**mm**、姿态=**rad** ② 坐标系编号 0/1/2/3 ③ 工具手编号与工具手参数是否设置过 ④ 7 轴第 7 位是否被硬编码为 0 | 期望值 vs 实际值、用的哪个坐标系、几轴机 |
| **上电失败 / 上电后不动** | ① 是否两步上电（`set_servo_state(1)` → 500ms → `set_servo_poweron`）② 是否等够 2s ③ 清错后顺序是否正确（`clear_error` → `set_servo_poweroff` → `set_servo_state(1)` → `set_servo_poweron`）④ 是否处于报错状态（`get_servo_state` = 2 报警） | 完整调用顺序、`get_servo_state` 返回值 |
| **编译 / 导入不过** | ① Debug/Release 是否混用（Windows 会 LNK2038）② 架构是否混用（ARM64 vs x86_64）③ Python 是否 3.10（`cpython-310`）④ Linux 是否 glibc ≥ 2.35 ⑤ 运行时找不到 `.so` → RPATH / `LD_LIBRARY_PATH` | 完整报错、编译器/Python 版本、库目录 |
| **我这好的，到现场就不行** | ① 两边 SDK / 控制器版本 ② 平台与架构 ③ 现场网络与防火墙 ④ 现场是否有人占用控制器 | 两边环境清单 |

### 返回码速查（先判码，再谈业务）

| 值 | 枚举 | 常见原因 | 先查 |
|---|---|---|---|
| `0` | `SUCCESS` | — | 若"没反应"，看上一节"返回成功但没反应" |
| `-1` | `RECEIVE_FAILED` | 控制器没应答 | 链路、端口、控制器状态；**下电后 `disconnect_robot` 返回 -1 属正常** |
| `-2` | `DISCONNECT` | 未连接 / 句柄失效 | 句柄是哪个端口拿的、是否已断开或下电 |
| `-3` | `PARAM_ERR` | 参数错 | 数值越界、坐标系/索引非法、结构体未初始化 |
| `-4` | `OPERATION_NOT_ALLOWED` | 操作不允许 | 未上电、模式不对、伺服会话未 open、队列未开 |
| `-5` | `EXCEPTION` | 内部异常 | 取日志（`log_download_by_quantity`）；**不要反复重试** |
| `-6` | `TIMEOUT` | 超时 | 网络、控制器负载、单次指令量过大 |

> 返回码是 `tl.Result` 枚举，Python 里可直接与 `0` 比较，也可用 `tl.SUCCESS`。

### 什么时候必须停手、转人工

1. **安全类**（上电、急停、碰撞、限位失效、力矩透传失控）→ 以现场与研发口径为准，不要在对话里替客户拍板
2. **硬件 / 固件故障**（需换件；链路正常但控制器无响应）→ 转技术支持
3. **需要研发确认的口径**（文档与实测冲突且影响交付）→ 先记问题台账，再转人工

## 第 2 步 · 先判断属于哪条通道

| 现象 | 走哪 |
|---|---|
| 接口名、签名、返回值、编译链接、库文件、头文件、上电/运动/IO/Modbus/作业、Python 调用、坐标变换、本地运动学 | **本技能第 1~9 步（上位机 SDK）** |
| `servoJ` / CSV / CST / `servo_movej` / `servo_movel` / 恒力 | **仍是上位机 SDK**，但只走第 7000 端口章节（手册 5.x），并先看《硬约束速查》#2/#3 |
| ROS2 话题/服务/Action、MoveIt2、Gazebo、`tl_driver` | **先读 `references/ros2-basics.md`**（启动/接口/单位/已知问题）；可查源码，但**不要套用 SDK 流程** |
| Web 示教器插件、`plugin-sdk`、页面里调接口 | **v0.1 不覆盖**（本 devkit 无此交付物） |
| 工艺参数、选型、示教器操作、通讯配置、保修 | 非二开 → 第 3 步 |

规则：

- **默认走上位机 SDK**；只有明确要求 ROS2 / 插件时才引导到对应通道（且如实说明当前未接入）。
- 通道定了再按**语言**分支：C++ 与 Python 的接入方式、返回值形态不同，**不要互相套用**。

## 第 3 步 · 非二开问题：先本地检索，再走官方渠道

```bash
# 在 devkit 根目录执行；技能单独安装（不在 devkit 内）时，--root 必须指向 devkit 根
DEVKIT="<devkit根>"   # 例：~/tl_robot_devkit
python "$DEVKIT/03-SKILL技能包/tl-robot-dev/scripts/gen_doc_index.py" --root "$DEVKIT" --build
python "$DEVKIT/03-SKILL技能包/tl-robot-dev/scripts/gen_doc_index.py" --root "$DEVKIT" --search "servoJ 断连"
```

顺序：
1. **本地**：`01-上位机/v3.2.0（当前）/03-文档/`（PDF + MD）、示例、CHANGELOG
2. **官方**：官网下载中心 <https://www.tlibot.com/download/1.html>、技术支持 **0816-2120022**、`TLIBOT@163.com`
3. 都没有 → **如实说没有**，转技术支持，**不要编**

⚠️ 三类问题不要用"猜"回答：① 接口是否存在/签名/返回类型 → 查头文件；② 安全相关 → 现场与研发口径；③ 客户特定工艺配方 → 找客户。

## 第 4 步 · 需求澄清（Gate 0 的清单）

清单、必问项与提问模板见文件最前面的 **Gate 0**。本步只保留两点：

- 产出：一份「**已确认 / 未确认（假设）**」清单，随交付物一起交付。
- 两条硬约束：
  - **环境版本是第一约束**：Python 必须 3.10；C++ 库按平台/配置取，取错会失败且报错不指向真因。
  - **连接参数一律配置化**：IP、端口不写死在逻辑里。

## 第 5 步 · 定位资料（不要凭记忆写接口）

按顺序：

1. **先看本仓库路径规则**：`01-上位机/v3.2.0（当前）/{01-头文件,02-库文件,03-文档,04-示例}`
2. **头文件是权威**：`01-头文件/include/tl_api.h` 汇总入口；找不到的接口 = 不可用
3. **接口手册按章节取**：
   - `4.x` = 常规接口（6001 端口）：连接、状态查询、上电、运动、坐标、IO、作业、Modbus、队列、拖拽、本地运动学
   - `5.x` = 需先连 **7000** 端口：servoJ / CSV / CST / 伺服插值 / 恒力
4. **示例对照**：C++ 与 Python 示例同名，可交叉核对参数单位（`04-示例/cpp` 与 `04-示例/py`）
5. **CHANGELOG 判断"这接口哪版来的、改没改"**
6. **三方版本对齐**：SDK ↔ 控制器 ↔ 平台产物（`00-总览/版本对照表.md`）

> 本仓库不依赖外网。不要用"上一次见过的 URL"当依据。

## 第 6 步 · 环境与库文件就位

**Python（推荐先跑通）**

```python
import sys, platform
sys.path.append("<devkit>/01-上位机/v3.2.0（当前）/02-库文件/linux-x86/python")
import tl_interface as tl
```

- 绑定是**自包含单模块**，不需要再加载 `libtl_host.so`；但解释器必须 **3.10**
- 平台目录：`linux-x86` / `linux-arm64` / `windows`

**C++**

```
-I "<devkit>/01-上位机/v3.2.0（当前）/01-头文件/include"
-L "<devkit>/01-上位机/v3.2.0（当前）/02-库文件/linux-x86" -ltl_host
```

- Linux 发行库已带 RPATH；若自己搬动库，用 `LD_LIBRARY_PATH`
- Windows：`tl_host.dll` 放 exe 同目录或加 PATH；Debug 库只配 Debug 程序

**自检**：`bash scripts/check_build_linux.sh --root <devkit>`（Windows 用 `.ps1`）

## 第 7 步 · 生成（与语言无关的架构约定）

- **分层**：配置层 / SDK 封装层 / 业务或界面层。SDK 只在封装层引入，上层不直接依赖。
- **配置化**：IP、端口、轴数、周期、速度倍率进配置或命令行。
- **每个调用都判返回**：不允许"调用了但没看返回码"。最易漏的是 **IO / 夹爪 / 上电类**。
- **Python 返回值按形态处理**（55 个接口返回 `tuple`）：
  ```python
  ret, state = tl.get_robot_running_state(sock, 0)   # 标量/按值出参 → tuple
  pos = tl.VectorDouble()
  ret = tl.get_current_position(sock, 0, pos)        # 容器出参 → Result + 原地回填
  ```
  **不要**按 C++ 签名推断 Python 形态，也不要写死 `list`。
- **7 元素向量动态填充**：6 轴第 7 位补 0，7 轴第 7 位是真实 J7，**不要硬编码 0**。
- **模式**：`robot_movej` / `robot_movel` / `robot_go_home` 必须在**示教模式（0）**；进入
  **运行模式（2）会自动上电**；伺服前切到允许的模式。
- **线程边界**：同一个 socket 的调用串行化（加锁或单工作线程）；界面线程只做绘制与输入。
- **7000 端口互斥**：servoJ / CSV / CST / 伺服插值 / 恒力**同一时刻只能开一组**，切换前必须
  先 `close_*`。不要把"两套一起开"当成能提高性能。
- **非阻塞运动**：`robot_movej`/`robot_movel` 立即返回，必须自己等到位；`get_robot_running_state`
  **调用前延时 0.1s**（官方要求），轮询判断 2=运行、0=停止。
- **实验性/高危接口加闸门**：CST、`servo_movej`/`servo_movel`、恒力默认关闭，需显式授权；
  "跳过确认弹窗"与"授权动作"是两个开关。

## 第 8 步 · 验证（三级 + 真机两档）

- **L1** 语法 / 静态检查通过
- **L2** 编译链接通过（Python：能 import、能实例化 `VectorDouble` / `MoveCmd`）
- **L3** 无真机时运行到「连接失败」即算通过；有真机则做到「只读数据正确」
- **真机两档，不得跳档**：先命令行走通**只读档**（连接、`get_current_position`、`get_servo_state`、
  IO 读），再做**动作档**（上电、运动、写 IO）。**界面程序的联机结果不能替代命令行只读档。**
- **参数未核对前不进动作档**：先 `get_robot_type` / `get_robot_dh_param` 读回并与现场比对，
  再发第一条运动指令。
- **L4 交付前逐项自检**：
  1. 客户要的每个功能 → 标明「在哪实现」+「用哪次输出验证过」
  2. 每个有返回值的调用是否都判了（尤其 IO / 夹爪）
  3. 代码里每个标识符是否都在当前作用域声明
  4. 示教点位/坐标系的角色是否复述并请客户确认
  5. 交付说明是否逐条标注「已实测 / 部分验证 / 推断 / 未验证」

**排查顺序**：先怀疑"返回值形态假设"与"接口时序假设"，再怀疑业务逻辑。
- **ROS2 验证**：先读 `references/ros2-basics.md`；`ros2 launch tl_driver` **会自动上电**，不能当“只读档”用。
脚本：`scripts/check_build_linux.sh` · `scripts/check_build_windows.ps1` · `scripts/probe_api.py`
一键自检：`bash scripts/selfcheck.sh`（清单 / 版本 / 一致性 / 坏链 / 索引过期 / 金标准问答）
完整 SOP：`references/verify-playbook.md`

## 第 9 步 · 交付与问题台账

交付物：主程序、封装层、配置、自检脚本、使用说明、**验证记录（含未验证项）**、接手清单。

交付说明**必须标注**：本次依据的资料位置 + 抓取日期 + SDK 版本。

### 问题台账（本技能唯一"反馈"机制，纯本地、零外发）

出现下面任一情况，往 `.tl-devkit/问题台账.md` 追加一条（模板见 `references/feedback.md`）：

1. 文档与实测不符（返回类型 / 端口 / 通道数 / 命令字…）
2. 接口名 / 参数对不上（文档里有、头文件没有）
3. 按步骤做不下去（缺步骤、缺文件、链接失效）
4. 报错查不到成因

```bash
python scripts/log_issue.py --type doc-and-reality \
  --where "03-文档/PY手册 4.4.2" --expect "返回 list" --actual "返回 tuple" \
  --symptom "TypeError: cannot unpack" --version V3.2.0
```

- 写入前自动脱敏（IP、路径、序列号、客户名）
- **不上传网络**；关闭方式：`.tl-devkit/OFF`
- 维护人定期把高频条目合并进 `references/pitfalls.md`

## 什么时候读哪个附件（按需触发）

| 触发时机 | 先读 |
|---|---|
| 动手前不确定版本/代际 | `references/version-triage.md` |
| 不确定某类资料在哪 | `references/doc-map.md` |
| 出现报错、异常、或"照文档做不通" | `references/pitfalls.md` |
| 不知道去哪查 / 查不到 | `references/knowledge-routing.md` |
| 写代码前（尤其交付前） | `references/verify-playbook.md` |
| 不确定单位、坐标系、向量长度、返回形态 | `references/conventions-units.md` |
| 涉及 ROS2（启动方式 / 接口 / 单位 / Windows） | `references/ros2-basics.md` |
| 想记一条问题 | `references/feedback.md` |

## 硬约束速查（红线级事实 · 核对日期 2026-12-05）

| # | 约束 | 出处 |
|---|---|---|
| 1 | **版本三件套**：SDK V3.2.0 ↔ 控制器 24.10.0-20261112150423 ↔ 平台产物；`get_library_version()` 返回 `V3.2.0-0-g99a5905-20261124(Base:2.0.4-20261120-1089a34)`（Linux）/ `…(Base:2.0.4-20261120-231be86)`（Windows）——**Base 段随构建而异，不是 SDK 版本** | 发行包实测 + CHANGELOG |
| 2 | **端口分工**：6001 = 指令/状态；7000 = 伺服高频与实时状态。常规运动只连 6001；用 servoJ/CSV/CST/插值/恒力才连 7000，两者返回**独立句柄**，不可互换 | PY 手册 4.1 §6 |
| 3 | **7000 五组互斥**：servoJ、CSV、CST、伺服插值、恒力驻留共用同一 servoJ 会话，**任意时刻只能开一组**，切换前先 `close_*` | PY 手册 4.1 §6、5.1.4、5.1.7、5.2、5.3 |
| 4 | **上电两步 + 延时**：`set_servo_state(sock,1)` → 500ms → `set_servo_poweron(sock)`；上电或切模式后建议 **等 2s** 再发运动 | PY 手册 4.1 §7 |
| 5 | **清错恢复顺序**：`clear_error` → `set_servo_poweroff` → `set_servo_state(1)` → `set_servo_poweron` | PY 手册 4.1 §8 |
| 6 | **运动指令需示教模式**：`robot_movej`/`robot_movel` 在示教模式（0）下可用；模式 2（运行）会**自动上电** | PY 手册 4.10.1、4.15.1 |
| 7 | **7 元素向量**：伺服类接口统一 7 元素；6 轴第 7 位补 0，7 轴第 7 位为真实 J7，按实际轴数动态填充 | PY 手册 4.1 §10 |
| 8 | **Python 返回值分两类**：① 标量/按值出参 → **`tuple`**（55 个接口，如 `get_servo_state`）② 容器/结构体出参 → 返回 `Result`，数据**原地回填**（如 `get_current_position` 传 `VectorDouble`） | `tl_interface.pyi` + 实测导入 |
| 9 | **Python 必须 3.10**：扩展模块标签 `cpython-310-x86_64-linux-gnu` / `cpython-310-aarch64-linux-gnu` / `cp310-win_amd64`；绑定自包含，不需要额外 `libtl_host.so` | 发行包实测 |
| 10 | **运动非阻塞**：`robot_movej`/`robot_movel` 立即返回；`get_robot_running_state` 调用前需延时 **0.1s**；轮询 2=运行、1=暂停、0=停止 | PY 手册 4.4.2、4.10.1 |
| 11 | **队列运动终态是 PAUSE**：全部执行完状态为 1（暂停），需 `queue_motion_set_status(false)` 关闭队列模式才回 0（停止）；开启队列模式时控制器侧会**自动上电**，成功后再等 2s | PY 手册 4.1 §9、`tl_interface.pyi` 注解 |
| 12 | **CST 属高危**：直接下发关节力矩、无位置闭环；重力补偿开关 `set_servo_cst_gravity_compensation_enable` **默认关闭**（纯扭矩透传），开启后**不要**在应用层重复叠加重力项 | PY 手册 5.1.7、5.1.10 |
| 13 | **伺服插值为实验性**：`open_servo_movej` / `servo_movej` 等后台 250Hz 插值；未 open 就调 `servo_movej` 返回 `-4`；与恒力互斥 | PY 手册 5.2 |
| 14 | **单位**：关节角=**度**；笛卡尔位置=**mm**、姿态=**rad**；关节限位/DH 角度=度（本地运动学的位姿也是 mm + rad） | PY 手册 4.4.1、4.4.5、4.20.1 |
| 15 | **下电会断网**：`set_servo_poweroff` 后网络自动断开，`disconnect_robot` 返回 `-1` 属正常，无需处理 | PY 手册 4.1 §7 |
| 16 | **平台产物不可混用**：Debug/Release（Windows LNK2038）、ARM64/x86_64、Python 版本标签 | 发行包目录结构 |
| 17 | **C++ 必须 17**：`tl_utility.h` 的 constexpr 函数含局部变量/多语句，C++11/14 编译报 `body of constexpr function ... not a return-statement`；Linux 建议 GCC 11+ | 手册 二.2、官方示例 `CMAKE_CXX_STANDARD 17` |
| 18 | **ROS2 单位是 REP 103**：`/joint_states` = rad、`/tcp_pose` = m + rad、`move_linear` 速度 = m/s。**不要**套用 SDK 的 mm / 度 / 混合制 | `02-ROS2/V3.2.0（当前）/src/tl_driver/doc/tl_driver单位对照表.md` |
| 19 | **ROS2 机型覆盖**：发行版 **14 款**；24 款为开发线，待下个版本发布。`arm_type` 小写无短横（如 `tcb605lv`） | `00-总览/机型总表.md` |
| 20 | **ROS2 的 SDK 入口在 `tl_driver` 内部**（6001/7000）；用户侧只通过话题 / 服务 / Action 交互。**禁止臆造服务名**：先 grep `src/tl_ros2_interface/` | `02-ROS2/V3.2.0（当前）/src/tl_ros2_interface/` |
| 21 | **ROS2 与 SDK 同名不同仓**：ROS2 V3.2.0 ≠ 上位机 SDK V3.2.0；升级须两边成对，并与控制器版本对齐 | `00-总览/版本对照表.md` |
| 22 | **ROS2 启动驱动即自动上电**：`tl_driver` 启动流程含 `clear_error → power_off → power_on → 等 2s`，无“只连不上电”参数。无现场许可不要 launch | `02-ROS2/V3.2.0（当前）/src/tl_driver/src/node/driver_node.cpp` |
| 23 | **`tl_bringup` 不能传 IP**：各机型 bringup 只传 `arm_type`；换 IP 用 `tl_driver.launch.py arm_ip:=...` | `02-ROS2/V3.2.0（当前）/src/tl_bringup/launch/` |
| 24 | **`connect_robot` 返回值 ≥0 不等于已连上**：Windows 实测对不可达 IP 也返回正数 fd（异步连接，随后后台打印 `Service IP = ... Connect break.`）。判可达须再查 `get_connection_status`，或发起一次真实只读调用 | V3.2.0 Windows 实测（2026-12-05） |
| 25 | **`set_connect_timeout_seconds` 陷阱（Windows）**：先设超时再连失败会**原生崩溃**（退出码 `-1073741819` = `0xC0000005`），拿不到 `-1`；无真机探测时不要先设超时 | V3.2.0 Windows 实测（2026-12-05） |
| 26 | **MSVC 必须 `/utf-8`**：SDK 头文件为 UTF-8 且含大量中文注释，zh-CN（cp936）下不加 `/utf-8` 会刷 `C4819`，开 `/WX` 直接失败 | V3.2.0 Windows 实测（2026-12-05） |

## 安全红线

1. 未获现场明确许可，**不得执行上电与任何运动指令**
2. 动作前逐项确认：现场无人、急停在手、速度倍率已下调、模式与坐标系正确
3. 不修改官方头文件与库文件
4. **不把推断写成实测**：交付时逐条区分「已实测 / 部分验证 / 推断 / 未验证」
5. 删除、覆盖、移动、发送类操作，执行前先列明对象与影响，取得确认后再执行

## 维护本技能

- 流程部分基本稳定；**会变的东西集中在** `references/doc-map.md` 与 `references/version-triage.md`
- 官方发布新版后：更新 `doc-map.md` 的路径与版本、`version-triage.md` 的对应关系，
  **不要**往本文件补接口名/参数/版本号（唯一例外是《硬约束速查》，且必须带核对日期与出处）
- 同源两份：`03-SKILL技能包/tl-robot-dev/` 与 `.agents/skills/tl-robot-dev/` —— 改完同步，
  并重新生成 `文件清单与校验值.md` 与单文件版（脚本：`03-SKILL技能包/_维护/gen_manifest.py`）
- 真机实测结论一律写进 `references/pitfalls.md`，标注日期、版本与机型

## 参考文件

- `references/version-triage.md` —— 版本/代际判别与兼容矩阵（开工第一站）
- `references/ros2-basics.md` —— ROS2 基础事实：启动、接口查法、单位、已知问题、Windows 建议
- `references/doc-map.md` —— 资料地图：每类资料在本仓库的位置与权威顺序
- `references/knowledge-routing.md` —— 问题 → 去哪查
- `references/pitfalls.md` —— A 动作清单 + B 坑位速查（每条带出处）
- `references/verify-playbook.md` —— 三级验证 + 真机两档 + 探针优先
- `references/conventions-units.md` —— 单位、坐标系、模式、向量长度、返回值形态
- `references/feedback.md` —— 问题台账 SOP（本地留档、脱敏白名单、模板）
- `scripts/README.md` —— 脚本用法
- `scripts/selfcheck.sh` —— 一键自检（清单 / 版本 / 一致性 / 坏链）
- `assets/` —— 最小 C++ / Python 工程模板


<!-- ===== assets/cmake_minimal/CMakeLists.txt ===== -->

## 文件：assets/cmake_minimal/CMakeLists.txt

# TL SDK 最小 C++ 工程（技能包模板）
#
# 用法：
#   cmake -S . -B build -DTL_SDK_INCLUDE=<devkit>/01-上位机/v3.2.0（当前）/01-头文件/include \
#                      -DTL_SDK_LIB=<devkit>/01-上位机/v3.2.0（当前）/02-库文件/linux-x86
#   cmake --build build
cmake_minimum_required(VERSION 3.16)
project(tl_minimal LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# MSVC /utf-8：SDK 头文件是 UTF-8 且含大量中文注释，
# 缺此选项时 zh-CN(cp936) 下会刷 C4819（开 /WX 则直接失败）
add_compile_options($<$<CXX_COMPILER_ID:MSVC>:/utf-8>)

if(NOT TL_SDK_INCLUDE OR NOT TL_SDK_LIB)
  message(FATAL_ERROR "请传 -DTL_SDK_INCLUDE=<...>/01-头文件/include -DTL_SDK_LIB=<...>/02-库文件/<平台>")
endif()

add_executable(tl_minimal main.cpp)
target_include_directories(tl_minimal PRIVATE "${TL_SDK_INCLUDE}")
target_link_directories(tl_minimal PRIVATE "${TL_SDK_LIB}")
target_link_libraries(tl_minimal PRIVATE tl_host)

# 让可执行文件在构建树里就能找到 libtl_host.so
if(UNIX)
  set_target_properties(tl_minimal PROPERTIES
    BUILD_RPATH "${TL_SDK_LIB}"
    INSTALL_RPATH "${TL_SDK_LIB}")
endif()


<!-- ===== assets/cmake_minimal/main.cpp ===== -->

## 文件：assets/cmake_minimal/main.cpp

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


<!-- ===== assets/py_minimal/main.py ===== -->

## 文件：assets/py_minimal/main.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""最小 Python 示例：自动检测平台 → 读版本 → 尝试连接 → 只读查询 → 断开。

用法：
  python3.10 main.py [ip]
不含任何上电/运动操作，可在无真机时安全运行（会停在"连接失败"）。
"""

import os
import platform
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# 向上找 devkit 根（含 01-上位机），允许脚本被移动
ROOT = HERE
for _ in range(6):
    if os.path.isdir(os.path.join(ROOT, "01-上位机")):
        break
    ROOT = os.path.dirname(ROOT)

if platform.system() == "Windows":
    plat = "windows"
elif platform.machine().lower() in ("aarch64", "arm64"):
    plat = "linux-arm64"
else:
    plat = "linux-x86"

sys.path.insert(0, os.path.join(ROOT, "01-上位机", "v3.2.0（当前）",
                                "02-库文件", plat, "python"))

import tl_interface as tl  # noqa: E402


def main():
    ip = sys.argv[1] if len(sys.argv) > 1 else "192.168.1.13"
    print("[INFO] SDK:", tl.get_library_version())
    try:
        tl.set_connect_timeout_seconds(2)
    except Exception:
        pass

    fd = tl.connect_robot(ip, "6001")
    if fd is None or fd < 0:
        print("[INFO] 连接失败（无真机时这是预期结果）")
        return 0

    try:
        ret, state = tl.get_servo_state(fd, 0)          # 标量出参 → tuple
        print("[INFO] 伺服状态: ret=%r state=%r" % (ret, state))

        pos = tl.VectorDouble()
        ret = tl.get_current_position(fd, 0, pos)       # 容器出参 → Result + 回填
        print("[INFO] 关节角(度): %s" % (list(pos) if ret == 0 else ret))
    finally:
        tl.disconnect_robot(fd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```


<!-- ===== references/conventions-units.md ===== -->

## 文件：references/conventions-units.md

# 单位与约定（conventions-units）

> 基线：SDK V3.2.0 · 核对日期 2026-12-04
> 出处：PY 手册 4.1 / 4.4.1 / 4.4.2 / 4.4.3 / 4.10.1 / 5.1.3 / 5.1.6 / 5.1.9、`tl_types.h`

## 一、单位表（**同一段代码里混着三种单位，这是最常见的错**）

| 数据 | 单位 | 出处 |
|---|---|---|
| 关节角 | **度**（`°`） | 4.4.1、4.10.1 |
| 关节限位 / DH 的 α、θ | **度** | 4.4.5 |
| 笛卡尔位置 X/Y/Z | **mm** | 4.4.1 |
| 笛卡尔姿态 RX/RY/RZ | **rad** | 4.4.1 |
| servoJ 速度约束 `vmax` | **°/s** | 5.1.1 |
| servoJ 加速度 `amax` | **°/s²** | 5.1.1 |
| servoJ 加加速度 `jmax` | **°/s³** | 5.1.1 |
| `set_servoJ_pos` 的 q | **度** | 5.1.3 |
| CSV `set_servo_csv_velocity` | **°/s** | 5.1.6 |
| CST `set_servo_cst_torque` | **额定扭矩的 0.1%**，范围 [-1000, 1000] | 5.1.9 |
| `MoveCmd.velocity` | **%**（0 < v ≤ 100） | 4.10.1 |
| `MoveCmd.acc` / `dec` | **%**（0 < a ≤ 100） | 4.10.1 |
| `MoveCmd.pl` | 平滑参数 [0, 5] | 4.10.1 |

> 记忆口诀：**关节看度，位置看毫米，姿态看弧度，速度看百分比，力矩看千分比。**

## 二、坐标系编号

| 值 | 含义 | 备注 |
|---|---|---|
| 0 | 关节坐标系 | 点位前 n 位为关节角（度），其余补 0 |
| 1 | 直角坐标系（基坐标） | `[X,Y,Z,RX,RY,RZ]` = mm + rad |
| 2 | 工具坐标系 | 与工具手编号、工具手参数相关 |
| 3 | 用户坐标系 | 与用户坐标编号相关 |

出处：PY 手册 4.1 §5、4.4.1

## 三、运行模式（`set_current_mode`）

| 值 | 含义 | 注意 |
|---|---|---|
| 0 | 示教模式 | **`robot_movej` / `robot_movel` / `robot_go_home` 必须在这个模式** |
| 1 | 远程模式 | — |
| 2 | 运行（自动）模式 | **切换后自动进入伺服上电**，无需额外上电 |

出处：PY 手册 4.15.1、4.10.1

## 四、状态值

**伺服状态 `get_servo_state`**

| 值 | 含义 |
|---|---|
| 0 | 停止 |
| 1 | 就绪 |
| 2 | 报警 |
| 3 | 运行 |

**运行状态 `get_robot_running_state`**

| 值 | 含义 |
|---|---|
| 0 | 停止 |
| 1 | 暂停（**队列跑完的终态**） |
| 2 | 运行 |

出处：PY 手册 4.4.3、4.4.2

## 五、`Result` 枚举（C++ / Python 同名）

| 值 | 名称 |
|---|---|
| 0 | `SUCCESS` |
| -1 | `RECEIVE_FAILED` |
| -2 | `DISCONNECT` |
| -3 | `PARAM_ERR` |
| -4 | `OPERATION_NOT_ALLOWED` |
| -5 | `EXCEPTION` |
| -6 | `TIMEOUT` |

出处：`include/tl_types.h`。Python 侧为 `tl.Result` 枚举，可与 `0` 直接比较。

## 六、向量长度：7 元素

所有"按轴"的向量统一 **7 元素**：

| 机型 | q[0..5] | q[6] |
|---|---|---|
| 6 轴 | J1–J6 | 外部轴，**补 0.0** |
| 7 轴 | J1–J6 | **真实 J7**，不能写 0 |

涉及：`open_servoJ` 的 vmax/amax/jmax、`set_servoJ_pos`、`set_servo_csv_velocity`、
`set_servo_cst_torque`、`get_current_position`、队列运动点位等。

**动态填充写法**：

```python
q = tl.VectorDouble([0.0] * 7)
for i, v in enumerate(target_joints[:7]):
    q[i] = v          # 6 轴自动只有 6 个值，第 7 位保持 0
```

> 向量长度 ≠ 7 时，CSV/CST 下发接口返回**参数错误**；servoJ 的异常表现可能是连接被断开。

## 七、Python 返回值形态（两类，逐接口判别）

| 类型 | C++ 形态 | Python 形态 | 例子 |
|---|---|---|---|
| **标量 / 按值出参** | `int&` / `double&` / 枚举 | **`tuple`**：`(结果码, 值)` | `get_servo_state`、`get_robot_running_state`、`get_robot_type`、`get_current_mode` |
| **容器 / 结构体出参** | `vector<T>&` / `T&` | 返回**结果码**，数据**原地回填**到传入对象 | `get_current_position(sock, coord, VectorDouble())` |
| **无出参** | `Result` | 返回 `Result` 枚举 | `set_servo_state`、`set_servo_poweron` |

**怎么确认**：看 `02-库文件/<平台>/python/tl_interface.pyi` 的返回注解（`-> Tuple` 共 55 个接口），
或跑 `scripts/probe_api.py`。

```python
# 正确
ret, state = tl.get_servo_state(sock, 0)

pos = tl.VectorDouble()
ret = tl.get_current_position(sock, 0, pos)
joints = list(pos)
```

## 八、`MoveCmd` 常用字段

| 字段 | 含义 | 取值 |
|---|---|---|
| `targetPosType` | 点位类型 | `PosType_PType` 等 |
| `targetPosName` | 点位名 | 字符串，可直接给 "" |
| `coord` | 坐标系 | 0–3 |
| `velocity` | 速度 | %，(0, 100] |
| `acc` / `dec` | 加/减速度 | %，(0, 100] |
| `pl` | 平滑 | [0, 5] |
| `targetPosValue` | 点位数组 | 7 元素 `VectorDouble`，按轴数赋值、其余补 0 |
| `isSync` | 是否同步 | 布尔 |

出处：PY 手册 4.10.1

## 九、单位换算（本地、无需连接）

SDK 提供本地换算工具（纯算术，可在常量表达式里用）：

- `deg2rad` / `rad2deg`（标量 / 数组 / 向量三种重载）
- `quat2rpy` / `rpy2quat` / `rpy2r` / `r2rpy` / `r2tr` / `tr2r` / `pose2tr` / `tr2pose`

出处：PY 手册 4.16.11 ~ 4.16.20。

## 十、易错对照

| 场景 | 错 | 对 |
|---|---|---|
| 把关节角当弧度传给 `robot_movej` | 1.57 | 90.0 |
| 把姿态角当角度读 `get_current_position(1)` | 1.57 当成 90° | 1.57 rad ≈ 90° |
| CST 力矩按 N·m 传 | 5.0 | 50.0（= 5% 额定，单位 0.1%） |
| 6 轴机传 6 元素给 servoJ | `[0]*6` | `[0]*7`（第 7 位补 0） |
| 队列跑完后等"停止" | 一直等 0 | 先 `queue_motion_set_status(false)` |
| 编译标准用 C++11/14 | `-std=c++11` | `-std=c++17`（constexpr 函数要求） |


<!-- ===== references/doc-map.md ===== -->

## 文件：references/doc-map.md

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


<!-- ===== references/feedback.md ===== -->

## 文件：references/feedback.md

# 问题台账 SOP（feedback）

> 本 devkit 是**天链自有**产品，不存在"向厂商上报"的对象。
> 因此这里**没有网络上报、没有用途统计、没有第三方端点**——只有一个本地台账。

## 一、为什么不做网络上报

- **没有接收端**：本 devkit 由内部维护，不需要给外部统计站发数据。
- **合规**：避免把客户 IP、路径、代码片段带出本机。
- **更有效**：真正要沉淀的是"文档与实测的差异"，落到 `pitfalls.md` 才有复用价值。

如果你将来要把这套技能发给**外部集成商**，再另加一个**默认关闭**的可选上报开关；
在此之前不要引入。

## 二、什么时候记一条

出现下面任一情况，就记：

1. **文档与实测不符**（返回类型、端口、通道数、参数范围…）
2. **接口/参数对不上**（文档里有、头文件里没有；或签名不一致）
3. **按步骤做不下去**（缺步骤、缺文件、路径失效）
4. **报错查不到成因**

不需要记：自己代码写错、环境没装好、看错文档章节。

## 三、怎么记

```bash
python scripts/log_issue.py \
  --type doc-and-reality \
  --where "03-文档/PY手册 4.4.2" \
  --expect "返回 list" --actual "返回 tuple" \
  --symptom "TypeError: cannot unpack non-sequence" \
  --version "V3.2.0" --model "TCB605" --os "Ubuntu 22.04"
```

- 写入位置：`.tl-devkit/问题台账.md`（默认在 devkit 根，可用 `--out` 改）
- **自动脱敏**：IPv4、绝对路径、序列号形态字符串、邮箱、手机号
- **不联网**
- 关闭：在 `.tl-devkit/` 下建一个空文件 `OFF`

没有 Python 时，直接按下面模板追加到 `.tl-devkit/问题台账.md`。

## 四、模板（人工也能用）

```markdown
## 2026-12-04 · doc-and-reality · V3.2.0

- 位置：03-文档/PY手册 4.4.2
- 机型：TCB605 / 控制器 24.10.0-20261112150423
- 期望：get_robot_running_state 返回 list
- 实际：返回 tuple，按 list 解包报 TypeError
- 报错原文：TypeError: cannot unpack non-sequence
- 复现：最小脚本 3 行（见下）
- 影响：示例 ex_xxx 无法直接运行
- 处理：待维护人确认 → 合并进 pitfalls.md #13
```

## 五、脱敏白名单（脚本强制）

**允许保留**：
- SDK 版本号、控制器版本号、机型名（TCB605 等）
- 接口名、枚举名、错误码
- 文档章节号、文件名
- 操作系统与 Python/编译器版本

**必须剔除**：
- IPv4 / IPv6 / 主机名
- 绝对路径（家目录、工程路径）
- 序列号、设备 ID、许可证
- 邮箱、手机号、联系人
- 客户名、项目名、业务数据
- 代码片段（只保留最小复现行，且不含业务逻辑）

## 六、维护人的处理流程

| 频率 | 动作 |
|---|---|
| 每次发版前 | 扫一遍台账，把"已确认"的条目合并进 `references/pitfalls.md`（带日期/版本/机型） |
| 每季度 | 检查台账里长期"待确认"的条目，转成明确的技术任务 |
| 新 SDK 发版 | 用台账里"文档不一致"的条目反向核对 CHANGELOG 是否已修 |

合并后从台账里保留原条目（不删），标注「已并入 pitfalls #N」。

## 七、给 Agent 的检查表

- [ ] 这条属于"文档/接口"问题，还是"我自己代码"问题？
- [ ] 有没有最小复现？没有就先补，再记
- [ ] 有没有写清"期望 vs 实际"？（只写"报错了"没有价值）
- [ ] 版本、机型、OS 是否齐全？
- [ ] 是否已脱敏（尤其是 IP、路径、客户名）？


<!-- ===== references/knowledge-routing.md ===== -->

## 文件：references/knowledge-routing.md

# 问题 → 去哪查（knowledge-routing）

> 一条原则：**能在本地查到，就不要问人；本地没有，就如实说没有。**

| 你想知道 | 去哪 |
|---|---|
| 某接口存不存在、签名、参数类型 | `01-头文件/include/tl_api.h` 及各 `tl_*.h` |
| 某接口怎么用、参数单位、返回什么 | `03-文档/*_CPP版.md` / `*_PY版.md` 对应章节（4.x 常规 / 5.x 需 7000） |
| Python 侧返回 tuple 还是 Result | `02-库文件/<平台>/python/tl_interface.pyi` |
| 这接口哪版加的、改过什么 | `03-文档/CHANGELOG.md` |
| 该配哪个控制器/哪个平台 | `00-总览/版本对照表.md` |
| 机型是 6 轴还是 7 轴、后缀含义 | `00-总览/机型总表.md` |
| 有没有现成示例 | `04-示例/cpp` 与 `04-示例/py`（同名文件对照） |
| 我是在用哪一代 SDK | `references/version-triage.md` |
| 上电顺序、清错顺序、端口分工 | `03-文档/PY 手册 4.1`（通用规则） |
| 7000 端口能开几个模式 | `03-文档/PY 手册 4.1 §6`、5.1.4、5.1.7、5.2、5.3 |
| 队列运动为什么停在"暂停" | `03-文档/PY 手册 4.18.1` + `tl_interface.pyi` 注解 |
| 报错码 -1..-6 什么意思 | `SKILL.md` 返回码速查；枚举定义在 `include/tl_types.h` |
| 控制器报错/日志 | `log_download_by_quantity`（手册 4.3.1）+ `set_receive_error_or_warnning_message_callback`（4.5.14） |
| Modbus 怎么接夹爪 | 手册 4.17 + `ex_inspire_claw` / `ex_omnipicker_claw` |
| ROS2 话题/服务/Action | 先看 `references/ros2-basics.md`；接口以 `02-ROS2/V3.2.0（当前）/src/tl_ros2_interface/` 为准，不猜服务名 |
| 工艺/选型/操作/保修 | 非二开 → 官网技术支持 0816-2120022 |

## 定位不顺利时的三条纪律

1. **不要凭记忆写接口名**：训练记忆里的接口名与当前版本经常对不上；先 grep 头文件。
2. **不要跨语言推断**：C++ 签名里的 `T&` 出参，在 Python 里可能是 tuple，也可能是原地回填
   —— 看 `.pyi` 或实测。
3. **不要用"应该"**：本地没有的资料，回答"当前未收录 + 建议渠道"，比编一个答案安全。


<!-- ===== references/pitfalls.md ===== -->

## 文件：references/pitfalls.md

# 避坑清单（TL SDK 二次开发）

> 版本：v0.1（2026-12-04）｜基线：SDK V3.2.0 · 控制器 24.10.0-20261112150423
> **两种用法**：**A 部分**是开工前过一遍的动作清单；**B 部分**是坑位速查（每条带出处）。
> B 中的结论会随版本变化，一律以头文件与接口手册原文为准。
> **未标注"真机实测"的条目均来自文档/头文件/绑定存根，不是实测结论。**

## A. 动作清单（开工前过一遍）

### A1. 先判代际与版本
- **什么时候会撞上**：拿到一个现成工程、或客户说"我这儿有一套 API"
- **必须做**：看头文件名（`tl_*` vs `nrc_*`）、库名（`libtl_host` vs `libnrc_host`）、
  Python 扩展模块名（`_tl_host` vs `_nrc_host`）；跑一次 `get_library_version()`
- **去哪查**：`references/version-triage.md`

### A2. 返回值形态：先看 `.pyi`，再实测
- **什么时候会撞上**：写 Python 封装层、解包返回值
- **必须做**：确认该接口是 `tuple` 还是"`Result` + 原地回填"；**不要**按 C++ 签名推断，
  也**不要**统一套 `list`
- **去哪查**：`02-库文件/<平台>/python/tl_interface.pyi`（标 `-> Tuple` 的 55 个接口）

### A3. 有状态接口：按手册时序，不凭直觉
- 上电两步 + 500ms + 等 2s；清错四步；运动指令需示教模式
- **去哪查**：PY 手册 4.1 §7/§8、4.10.1、4.15.1

### A4. 7000 端口：一次只开一组
- **什么时候会撞上**：同时想用 servoJ + 恒力 / CSV / CST
- **必须做**：切换前 `close_*`；一个进程内只保留一个 7000 伺服会话
- **去哪查**：PY 手册 4.1 §6、5.1.4、5.1.7、5.2、5.3

### A5. 向量长度：按轴数动态填
- 7 元素；6 轴第 7 位补 0；7 轴第 7 位是真实 J7
- **必须做**：从 `get_robot_type` / 配置取轴数，循环填充；不要写死 `[q0..q5, 0.0]`

### A6. 非阻塞运动：等到位再下一步
- `robot_movej` / `robot_movel` 立即返回；`get_robot_running_state` 调用前延时 0.1s
- **必须做**：轮询 2（运行）→ 0（停止），并设超时；不要用 `sleep` 猜时间

### A7. 线程边界
- 同一 socket 的调用串行化（加锁或单工作线程）；回调线程里不做耗时操作
- **为什么**：`set_receive_error_or_warnning_message_callback` / `robot_state_callback` 在
  独立线程触发（手册 4.5.14 / 4.4.13）

### A8. 真机两档：只读 → 动作，不得跳档
- 先命令行只读档（连接、位置、伺服状态、IO 读），再动作档（上电、运动、写 IO）

### A9. 高危/实验性接口加闸门
- CST（力矩透传）、`servo_movej`/`servo_movel`、恒力：默认关闭，需显式授权
- **为什么**：手册 5.1.7 明确"无位置闭环，可能失控/超程/撞机"；5.2 标注"实验性"

### A10. 交付纪律
- 逐条标注「已实测 / 部分验证 / 推断 / 未验证」；写清哪些没验

## B. 坑位速查（每条带出处）

### 连接与端口

| # | 坑 | 正确做法 | 出处 |
|---|---|---|---|
| 1 | 把 7000 的句柄传给 6001 的接口（或反之） | 两个端口返回**独立句柄**；常规接口用 6001，伺服/实时状态用 7000 | PY 手册 4.1 §6 |
| 2 | 以为 7000 可以"随便连" | 只在需要 servoJ/CSV/CST/插值/恒力时连接；常规运动只需 6001 | PY 手册 4.1 §6 |
| 3 | 端口写错 | 6001 = 指令/状态；7000 = 伺服高频。示例默认 IP `192.168.1.13` | 用户手册「注意事项」、示例 |

### 编译与库

| # | 坑 | 正确做法 | 出处 |
|---|---|---|---|
| 4 | Windows Debug 库配 Release 程序 | Debug 与 Release 库不可混用（MSVC 运行库不同，`LNK2038`） | 用户手册「注意事项」 |
| 5 | ARM64 机器用了 x86_64 库 | `linux-arm64` 与 `linux-x86` 不可互换 | 发行包目录结构 |
| 6 | Python 版本不对 | 绑定只编了 **3.10**（`cpython-310` / `cp310`） | 手册二、发行包实测 |
| 7 | Python 里还去 `add_dll_directory` / 加载 `libtl_host.so` | 新版绑定是**自包含单模块**，不需要额外加载动态库 | PY 手册 二.5 |
| 8 | Linux 运行找不到 `.so` | 发行库已带 RPATH；自行搬动库时设 `LD_LIBRARY_PATH` | 用户手册「注意事项」 |
| 9 | 以为要改 SDK 才能用 | 不改头文件/库；适配改自己的工程配置 | 用户手册 |
| 9b | **按 C++11/14 编译，报 `body of constexpr function ... not a return-statement`** | SDK 要求 **C++17**（GCC 11+）；CMake 里 `set(CMAKE_CXX_STANDARD 17)` | 手册 二.2、官方示例 CMakeLists |
| 9c | **MSVC 未加 `/utf-8`，刷 C4819**（zh-CN 控制台；SDK 头文件是 UTF-8 且含大量中文注释） | 编译选项加 `/utf-8`；开 `/WX` 时必加 | V3.2.0 Windows 实测（2026-12-05） |

### 运行语义（最容易静默出错）

| # | 坑 | 正确做法 | 出处 |
|---|---|---|---|
| 10 | 上电后立刻发运动 | 上电两步后**等 2s**；切模式后同样等 2s | PY 手册 4.1 §7 |
| 11 | 清错后直接上电 | `clear_error` → `set_servo_poweroff` → `set_servo_state(1)` → `set_servo_poweron` | PY 手册 4.1 §8 |
| 12 | 在运行模式（2）下发 `robot_movej` | 必须先切**示教模式（0）**；模式 2 会自动上电 | PY 手册 4.10.1、4.15.1 |
| 13 | `robot_movej` 返回 0 就当"已到位" | 非阻塞；轮询 `get_robot_running_state`（调用前延时 0.1s） | PY 手册 4.4.2、4.10.1 |
| 14 | 7 元素只传了 6 个 | 6 轴补 0、7 轴填真实 J7；按轴数动态填充 | PY 手册 4.1 §10 |
| 15 | 队列跑完一直"暂停" | 队列终态是 1（暂停），需 `queue_motion_set_status(false)` 才回 0 | `tl_interface.pyi` 注解、手册 4.18.1 |
| 16 | 开队列后立刻推点 | 开队列会在控制器侧自动上电，成功后**等 2s**再推 | PY 手册 4.1 §9 |
| 17 | 下电后 `disconnect_robot` 返回 -1 当故障 | 下电会断网，返回 -1 属正常 | PY 手册 4.1 §7 |
| 18 | 未 `open_servoJ` 就 `set_servoJ_pos` | 必须先 `open_servoJ`；未开则失败 | PY 手册 5.1.1、5.1.3 |
| 19 | 未 `open_servo_movej` 就 `servo_movej` | 返回 `-4`（OPERATION_NOT_ALLOWED） | PY 手册 5.2「使用限制」 |
| 20 | CST 开了重力补偿还在应用层加重力项 | 重复补偿；开启后只下发"重力之外的附加扭矩" | PY 手册 5.1.10 |
| 21 | servoJ 与恒力/CSV/CST 同时开 | 互相冲突，破坏运动；必须串行 | PY 手册 4.1 §6、5.2、5.3 |
| 22 | 关节角当成弧度传 | 关节 = **度**；笛卡尔位移 = mm、姿态 = **rad** | PY 手册 4.4.1 |
| 23 | 回调线程里做耗时操作 | 回调在独立线程触发，只做入队/置标志 | PY 手册 4.4.13、4.5.14 |
| 24 | 用“裸 TCP 能连”或“`connect_robot` 返回值 ≥0”判控制器可用 | 裸 TCP 不作结论；`connect_robot` **≥0 只表示拿到句柄**（异步），须再查 `get_connection_status` 或做一次真实只读调用 | V3.2.0 Windows 实测（2026-12-05） |
| 25 | **Windows 上 `set_connect_timeout_seconds` + 连接失败会原生崩溃**（`0xC0000005`，退出码 `-1073741819`）；Linux 正常返回 `-1` | Windows 的连接失败分支不要先设超时；直接用 `connect_robot` 判 `-1`，或把探测放到独立进程；Linux 不受影响 | Windows 实测（2026-12-05）+ Ubuntu 实测（2026-12-05） |

### 真机实测记录

> 本表为空 = 尚无经确认的真机结论。每条必须写：日期 · SDK 版本 · 机型 · 现象 · 结论。
> 现存唯一一条"内部原型经验"：`get_robot_running_state` 若在 `robot_movej` 后立即轮询，
> 可能读到 0（未开始）被误判为完成；原型里用"先等 500ms 再轮询"规避。**官方文档只要求
> 调用前延时 0.1s**，500ms 是否必要**未复核**，标注为「推断」。

| 日期 | SDK | 机型 | 现象 | 结论 |
|---|---|---|---|---|
| 2026-12-05 | V3.2.0（Windows，Base 231be86） | —（无真机） | `connect_robot` 连不可达 IP 返回 `1`，随后后台打印 `Service IP = ... Connect break.` | **≥0 不代表已连上**，必须再查 `get_connection_status` |
| 2026-12-05 | V3.2.0（Windows，Base 231be86） | —（无真机） | 先 `set_connect_timeout_seconds(2)` 再连本机未监听端口 | 进程崩溃 `0xC0000005`（exit `-1073741819`）；**不设超时**则正常返回 `-1` |
| — | — | — | — | 待补 |


<!-- ===== references/ros2-basics.md ===== -->

## 文件：references/ros2-basics.md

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


<!-- ===== references/verify-playbook.md ===== -->

## 文件：references/verify-playbook.md

# 验证 SOP（verify-playbook）

> 目标：**没真机也能验证到"只差控制器"**；有真机时**不跳档**。

## 一、三级验证（无真机也能做）

| 级别 | 判据 | 怎么做 |
|---|---|---|
| **L1 语法/静态** | 能通过解析与类型检查 | Python：`python -m py_compile`；C++：编译到 `.o` |
| **L2 编译链接 / 导入实例化** | C++ 链接通过；Python 能 import 并构造对象 | `cmake --build`；`python -c "import tl_interface as tl; tl.VectorDouble()"` |
| **L3 无硬件运行** | 运行到「连接失败」即算通过 | 跑程序，确认在 `connect_robot` 处失败且错误可读（不是崩溃） |

`scripts/check_build_linux.sh` / `check_build_windows.ps1` 一次跑完 L1→L3。

## 二、真机两档（不得跳档）

### 只读档（先做）

1. `connect_robot(ip, "6001")` → 句柄 > 0
2. `get_library_version()` → 记下版本
3. `get_connection_status()` → `SUCCESS`
4. `get_servo_state()` → 读状态（0 停止 / 1 就绪 / 2 报警 / 3 运行）
5. `get_current_position(sock, 0, VectorDouble())` → 关节角（度）
6. `get_current_position(sock, 1, VectorDouble())` → 笛卡尔（mm + rad）
7. `get_robot_type()` → 轴数
8. `get_robot_dh_param()` → 与现场比对
9. 数字输入读一次（若有 IO）

**只读档通过后**，才允许进动作档。

### 动作档（需现场许可）

1. 现场确认：无人、急停在手、速度倍率下调
2. `clear_error`
3. `set_servo_state(sock, 1)` → 500ms → `set_servo_poweron(sock)` → 等 2s
4. `get_servo_state()` = 3（运行）才继续
5. 切示教模式 `set_current_mode(sock, 0)`
6. 极小目标：`robot_movej` 单轴 ±1°，速度 5%
7. 轮询 `get_robot_running_state` 直到 0；超时则停手
8. 反向回原位
9. `set_servo_poweroff` → `disconnect_robot`（返回 -1 正常）

## 三、写封装层之前：先跑探针

`scripts/probe_api.py` 做三件事（无真机也能跑前两项）：

1. **形态探测**：对每个用到的接口，打印 Python 实际返回类型（`tuple` / `Result` / `None`）
2. **符号探测**：确认 `tl` 模块里存在该函数、`Result` 枚举、`VectorDouble` / `MoveCmd`
3. **连接探测**（可选）：给 IP 就跑只读档 1~4 步

**禁止**按另一种语言的惯例推断返回值形态。

## 四、有效 / 低效的验证手段

| 有效 | 低效或有害 |
|---|---|
| 头文件 grep 确认接口存在 | 凭记忆写接口名 |
| `.pyi` 确认返回类型 | 假设"和 C++ 一样" |
| 只读档读回真实值 | 只用 `print` 看"没报错" |
| 写 IO 后回读 | 只看写接口返回 0 |
| 小角度、低速度先试 | 直接跑到目标点 |
| 记录版本与日期 | "我这儿是好的" |

## 五、排查顺序（出问题时）

1. **返回值形态假设**是否错（tuple / 原地回填）
2. **接口时序假设**是否错（上电两步、2s、模式、队列）
3. **端口/句柄**是否跨用（6001 vs 7000）
4. **单位/坐标系**是否错（度 vs rad、0/1/2/3）
5. 最后才怀疑业务逻辑

> 经验：真机是唯一能暴露"封装假设错误"的地方；文档能证明的只是"接口存在"。


<!-- ===== references/version-triage.md ===== -->

## 文件：references/version-triage.md

# 版本分诊（version-triage）

> 核对日期：2026-12-04
> 用途：**开工第一站**。天链有两代 SDK、两条 ROS2 产品线，先判代际再动手。
> 与 `doc-map.md` 的分工：本文件判"你是谁"，`doc-map.md` 判"资料在哪"。

## 一、代际判别（30 秒）

| 观察点 | 新版 TL SDK 3.x | 旧版 NRC SDK 2.x |
|---|---|---|
| C++ 头文件 | `tl_*.h`，`namespace tl` | `nrc_*.h`，全局命名空间 |
| 汇总头 | `tl_api.h` | `nrc_api.h` / 直接 include 各头 |
| Linux 库 | `libtl_host.so` | `libnrc_host.so` |
| Windows 库 | `tl_host.dll` / `tl_host.lib` | `nrc_host.dll` / `nrc_host.lib` |
| Python 模块 | `_tl_host`（nanobind，自包含） | `_nrc_host`（SWIG，另需 libnrc_host.so） |
| Python 入口 | `tl_interface.py` | `tl_interface.py`（旧）/ `nrc_interface.py` |
| Python 标量出参 | **`tuple`** | `[结果码, 值]`（list） |
| Python 容器出参 | `Result` + 原地回填 | 结果码 + 原地回填 |

**判据优先级**：看头文件名 > 看库文件名 > 看 Python 模块名。
只看到 `tl_interface.py` 时**不能**判定代际——两代都可能用这个名字，必须看底层扩展模块是
`_tl_host` 还是 `_nrc_host`。

## 二、查版本（三条命令）

```python
import tl_interface as tl
print(tl.get_library_version())
# V3.2.0-0-g99a5905-20261124(Base:2.0.4-20261120-1089a34)
# └─ SDK 版本 ─────────────┘└─ 底层协议库 ────────┘
```

```bash
# C++：看库里的版本字符串
strings liblinux-x86/libtl_host.so | grep -E '^\d+\.\d+\.\d+-' | head
# 或用 Python 绑定（同一份实现）
```

```bash
# 判断"我这个 SDK 是不是官方发的那个版本"
cat 01-上位机/v3.2.0（当前）/03-文档/CHANGELOG.md | head -6
```

## 三、平台矩阵（发行包实际内容）

| 平台 | C++ 库 | Python 绑定 | 备注 |
|---|---|---|---|
| Linux x86_64 | `libtl_host.so` | `_tl_host.cpython-310-x86_64-linux-gnu.so` | 需 glibc ≥ 2.35、libstdc++ ≥ 3.4.30 |
| Linux ARM64 | `libtl_host.so` | `_tl_host.cpython-310-aarch64-linux-gnu.so` | 与 x86_64 **不可互换** |
| Windows x64 | `tl_host.dll` + `tl_host.lib` | `_tl_host.cp310-win_amd64.pyd` | 需 VC++ 2015-2022 运行库 |
| Windows x64 Debug | `debug/tl_host.dll` + `.lib` + `.pdb` | 无 | 仅 C++，**不可**与 Release 混链 |

## 四、版本对应关系（当前）

| 项 | 值 |
|---|---|
| devkit 基线 | `SDK V3.2.0`（2026-11-23） |
| 控制器 | `24.10.0-20261112150423` |
| ROS2 | V3.2.0（源码已收录；14 款机型） |
| Python | 3.10 |
| Ubuntu | 22.04 构建 / 22.04+ 运行 |

## 五、最常见的四个混用错误

1. **头文件与库不同代**：`tl_*.h` 配 `libnrc_host.so` → 链接期一堆 undefined symbol。
2. **Python 绑定与入口文件不同代**：`_nrc_host.so` 配新版 `tl_interface.py`（或反之）→
   import 成功但调用报 `AttributeError` / `TypeError`。
3. **Windows Debug 库配 Release 程序** → `LNK2038`（运行库不匹配）。
4. **ARM64 库配 x86_64 程序** → `cannot open shared object file` 或 `Exec format error`。

排查口诀：**先看头文件名，再看库文件名，最后看 Python 扩展模块名**；三者必须同代同平台。

## 六、升级流程（拿到新 SDK 时）

1. 读新 `CHANGELOG.md` 的「接口变更」「Bug 修复」两节，标出与当前项目相关的条目
2. 比对 `get_library_version()` 与 CHANGELOG 的版本是否一致
3. 跑 `scripts/check_docs_consistency.py`（头文件接口数 ↔ `.pyi` ↔ 文档条目）
4. 跑 `scripts/check_build_linux.sh` 的 L1/L2
5. 更新 `00-总览/版本对照表.md` 与 `references/pitfalls.md` 的日期


<!-- ===== scripts/README.md ===== -->

## 文件：scripts/README.md

# scripts/ —— 技能包脚本

> 全部只用标准库（`probe_api.py` 需能 import SDK 绑定）。默认 `--root` 是本技能往上三级
> （即 devkit 根），通常不用传。

| 脚本 | 作用 | 依赖 |
|---|---|---|
| `check_build_linux.sh` | 三级自检：L1 语法 → L2 编译链接/导入 → L3 无硬件运行 | bash、python3.10、cmake/g++（可选） |
| `check_build_windows.ps1` | 同上（Windows） | PowerShell、Python 3.10 |
| `probe_api.py` | 探针：符号/类型/返回值形态；给 `--ip` 时做只读档 | Python 3.10 + SDK |
| `check_docs_consistency.py` | 头文件 `TL_API` 数 ↔ `.pyi` ↔ 手册条目 与基线对比 | Python 3 |
| `gen_doc_index.py` | 生成/检索本地文档索引（替代外部文档站） | Python 3 |
| `check_versions.py` | 技能版 ↔ 对照表 ↔ 发行包 ↔ 绑定 ↔ ROS2 目录/CHANGELOG | Python 3 |
| `check_links.py` | Markdown 相对链接坏链检查（跳过上游手册） | Python 3 |
| `selfcheck.sh` | 一键串起：清单 / 版本 / 一致性 / 坏链（可选索引重建） | bash + Python 3（Windows 需 Git Bash / WSL） |
| `log_issue.py` | 写本地问题台账（自动脱敏、不联网） | Python 3 |
| `baseline.json` | `check_docs_consistency.py` 的基线（自动生成，勿手改） | — |

> **实测状态**：
> - Linux 脚本已实测（Ubuntu 22.04 + Python 3.10）
> - `check_build_windows.ps1` **已在 Windows 10 x64 + PowerShell 5.1 + Python 3.10.11 实测通过**（2026-12-05：L1 语法 / L2 Python 导入 + C++ 编译链接 / L3 无硬件运行）
> - `selfcheck.sh` 是 bash 脚本：Windows 上需 **Git Bash**（如 `D:\Git\bin\bash.exe`）或 WSL；
>   只想验 Windows 运行环境时直接用 `check_build_windows.ps1`，不依赖 bash
> - 两个 `.sh` / `.ps1` 都会**跳过**缺失的可选依赖（无 cmake/编辑器时只 `[INFO]`，不判失败）

## 常用命令

```bash
# 0. 改了任何东西之后（最快的一遍）
bash scripts/selfcheck.sh --root <devkit>

# 0-w. Windows 环境三级自检（不依赖 bash；装了 VS Build Tools 会顺带编 C++）
powershell -ExecutionPolicy Bypass -File scripts/check_build_windows.ps1 -Root <devkit>

# 1. 第一次用：建立文档索引 + 文档基线
python3 scripts/gen_doc_index.py --root <devkit> --build
python3 scripts/check_docs_consistency.py --root <devkit> --write-baseline

# 2. 每次开工：版本核对 + 探针
python3 scripts/check_versions.py --root <devkit>
python3 scripts/probe_api.py --root <devkit>

# 3. 交付前：三级自检（有真机时加 --ip）
bash scripts/check_build_linux.sh --root <devkit> --ip 192.168.1.13

# 4. 查资料
python3 scripts/gen_doc_index.py --root <devkit> --search "queue_motion_set_status"

# 5. 记一条问题
python3 scripts/log_issue.py --root <devkit> --type doc-and-reality \
  --where "03-文档/PY手册 4.4.2" --expect "list" --actual "tuple"
```

## 约定

- 脚本**不接受**硬编码 IP 作为必填默认；不传 `--ip` 就不碰真机。
- 无真机时 L3 的"连接失败"是**通过**，不是错误。
- `log_issue.py` 永不联网；要关闭台账：在 `.tl-devkit/` 下建空文件 `OFF`。
- 脚本失败时先看最后一行 `[FAIL]`，再看上文 `[INFO]`。


<!-- ===== scripts/baseline.json ===== -->

## 文件：scripts/baseline.json

```json
{
  "version_dir": "v3.2.0（当前）",
  "headers": {
    "files": 16,
    "tl_api": 264
  },
  "pyi": {
    "def": 263,
    "tuple": 55
  },
  "docs": {
    "file": "天链机械臂SDK使用说明文档_PY版.md",
    "sec4": 174,
    "sec5": 25,
    "methods": 191
  }
}
```


<!-- ===== scripts/check_build_linux.sh ===== -->

## 文件：scripts/check_build_linux.sh

```bash
#!/usr/bin/env bash
# TL SDK 三级自检（Linux）
#   L1 语法   L2 编译链接/导入   L3 无硬件运行（到"连接失败"即通过）
#
# 用法：
#   bash check_build_linux.sh --root <devkit>
#   bash check_build_linux.sh --root <devkit> --ip 192.168.1.13   # L3 换成真机只读
#
# 退出码：0 全通过；1 有失败；2 环境不满足

set -u

ROOT=""
IP=""
PORT="6001"
while [ $# -gt 0 ]; do
  case "$1" in
    --root) ROOT="$2"; shift 2 ;;
    --ip)   IP="$2"; shift 2 ;;
    --port) PORT="$2"; shift 2 ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) echo "未知参数: $1"; exit 2 ;;
  esac
done
if [ -z "$ROOT" ]; then
  d="$(cd "$(dirname "$0")" && pwd)"
  while [ "$d" != "/" ] && [ ! -d "$d/01-上位机" ]; do d="$(dirname "$d")"; done
  if [ -d "$d/01-上位机" ]; then ROOT="$d"; else ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"; fi
fi
ROOT="$(cd "$ROOT" && pwd)"

echo "== 环境 =="
echo "devkit : $ROOT"

PY=""
for c in python3.10 python3; do
  if command -v "$c" >/dev/null 2>&1; then
    v="$("$c" -c 'import sys;print("%d.%d"%sys.version_info[:2])' 2>/dev/null)"
    if [ "$v" = "3.10" ]; then PY="$c"; break; fi
  fi
done
if [ -z "$PY" ]; then
  echo "[FAIL] 需要 Python 3.10（绑定只提供 cpython-310）"
  echo "       已安装：$(python3 -c 'import sys;print(sys.version)' 2>/dev/null || echo '无 python3')"
  exit 2
fi
echo "python : $(command -v "$PY") ($("$PY" -c 'import sys;print(sys.version.split()[0])'))"

LIBDIR="$ROOT/01-上位机/v3.2.0（当前）/02-库文件/linux-x86"
INCDIR="$ROOT/01-上位机/v3.2.0（当前）/01-头文件/include"
PYLIB="$LIBDIR/python"
if [ ! -d "$PYLIB" ] || [ ! -d "$INCDIR" ]; then
  echo "[FAIL] 找不到 SDK 目录：$LIBDIR / $INCDIR"
  exit 2
fi

FAILS=0
ok()   { echo "[PASS] $*"; }
bad()  { echo "[FAIL] $*"; FAILS=$((FAILS+1)); }
info() { echo "[INFO] $*"; }

ASSETS="$(cd "$(dirname "$0")/../assets" && pwd)"

echo
echo "== L1 语法/静态 =="
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
if "$PY" -m py_compile "$ASSETS/py_minimal/main.py"; then
  ok "assets/py_minimal/main.py 语法通过"
else
  bad "py_minimal 语法失败"
fi
n_fail=0
for f in "$ROOT/01-上位机/v3.2.0（当前）/04-示例/py"/*.py; do
  "$PY" -m py_compile "$f" >/dev/null 2>&1 || { info "语法失败: $(basename "$f")"; n_fail=$((n_fail+1)); }
done
if [ "$n_fail" -eq 0 ]; then ok "全部 Python 示例语法通过"; else bad "$n_fail 个示例语法失败"; fi

echo
echo "== L2 导入 / 编译链接 =="
if "$PY" - "$PYLIB" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import tl_interface as tl
v = tl.get_library_version()
assert "Base:" in v, v
q = tl.VectorDouble([0.0]*7)
assert len(list(q)) == 7
c = tl.MoveCmd()
c.targetPosValue = q
print("[PASS] Python 绑定可用：%s" % v)
PY
then :; else bad "Python 绑定导入/实例化失败"; fi

if command -v cmake >/dev/null 2>&1 && command -v g++ >/dev/null 2>&1; then
  if cmake -S "$ASSETS/cmake_minimal" -B "$TMP/build" \
        -DCMAKE_BUILD_TYPE=Release \
        -DTL_SDK_INCLUDE="$INCDIR" -DTL_SDK_LIB="$LIBDIR" >"$TMP/cmake.log" 2>&1 \
     && cmake --build "$TMP/build" -j2 >>"$TMP/cmake.log" 2>&1; then
    ok "C++ 最小工程编译链接通过"
  else
    bad "C++ 最小工程构建失败（日志见下）"
    tail -20 "$TMP/cmake.log"
  fi
else
  info "未装 cmake/g++，跳过 C++ L2"
fi

echo
echo "== L3 无硬件运行（到连接失败即通过）=="
TARGET_IP="${IP:-127.0.0.1}"
if "$PY" - "$PYLIB" "$TARGET_IP" "$PORT" <<'PY'
import sys, time
sys.path.insert(0, sys.argv[1])
ip, port = sys.argv[2], sys.argv[3]
import tl_interface as tl
try:
    tl.set_connect_timeout_seconds(2)
except Exception:
    pass
t = time.time()
try:
    fd = tl.connect_robot(ip, port)
except Exception as e:
    print("[PASS] connect_robot 以异常方式失败（可读）：%r" % (e,))
    raise SystemExit(0)
if fd is None or fd < 0:
    print("[PASS] connect_robot -> %r（%.1fs），程序未崩溃" % (fd, time.time()-t))
    raise SystemExit(0)
print("[INFO] 竟然连上了 %s:%s（fd=%s），改走只读检查" % (ip, port, fd))
try:
    print("[INFO] get_library_version = %s" % tl.get_library_version())
    print("[INFO] get_servo_state = %r" % (tl.get_servo_state(fd, 0),))
    pos = tl.VectorDouble()
    print("[INFO] get_current_position ret=%r pos=%s" % (tl.get_current_position(fd, 0, pos), list(pos)))
finally:
    try: tl.disconnect_robot(fd)
    except Exception: pass
PY
then ok "L3 通过"; else bad "L3 失败（程序在连接阶段异常退出）"; fi

echo
echo "===== 汇总 ====="
if [ "$FAILS" -eq 0 ]; then echo "[PASS] L1/L2/L3 全部通过"; exit 0; fi
echo "[FAIL] $FAILS 项失败"
exit 1
```


<!-- ===== scripts/check_build_windows.ps1 ===== -->

## 文件：scripts/check_build_windows.ps1

```powershell
﻿# TL SDK 三级自检（Windows PowerShell）
#   L1 语法   L2 编译链接/导入   L3 无硬件运行（到"连接失败"即通过）
#
# 用法：
#   powershell -ExecutionPolicy Bypass -File check_build_windows.ps1 -Root <devkit>
#   powershell -ExecutionPolicy Bypass -File check_build_windows.ps1 -Root <devkit> -Ip 192.168.1.13
#
# 退出码：0 全通过；1 有失败；2 环境不满足
#
# 状态（2026-12-05）：已在 Windows 10 x64 / PS 5.1 / Python 3.10.22 实机跑通 L1/L2/L3。
#   - 本文件必须以 UTF-8 with BOM 保存，否则 PS 5.1 按 GBK 解析会直接报语法错
#   - 无 py 启动器时用 -Python <python.exe> 指定解释器（如 conda/venv）
#   - L2 含 C++：装了 cmake + MSVC（VS Build Tools）就用 assets/cmake_minimal 编译一次，
#     未装 cmake 时自动跳过（不判失败）
#   - Windows 绑定缺陷：先 set_connect_timeout_seconds() 再连失败会原生崩溃(0xC0000005)，
#     故默认不设超时；只有给了 -Ip 才设，让"无真机"走快速失败路径正常返回 -1
# 首次使用时若结果异常，请把差异写进 .tl-devkit/问题台账.md（模板见 references/feedback.md）。

param(
    [string]$Root = "",
    [string]$Ip = "",
    [string]$Port = "6001",
    [string]$Python = ""
)

# 本文件必须保存为 UTF-8 with BOM：Windows PowerShell 5.1 对无 BOM 的 .ps1 按 ANSI(cp936/GBK)
# 解析，含中文的脚本会直接解析失败（双字节字符会吞掉后面的引号/括号）。
# 运行时统一控制台编码，避免 Python 输出与 PS 输出互相乱码。
try {
    # 跟随当前控制台编码（zh-CN 通常是 cp936）：既保证含中文的路径/代码能正确传给 Python
    # （PS 5.1 的 $OutputEncoding 默认是 ASCII，会把中文变成 '?'），
    # 也让 SDK 原生层直接打印的 GBK 中文不乱码。
    $consoleEnc = [Console]::OutputEncoding
    if (-not $consoleEnc) { $consoleEnc = [System.Text.Encoding]::Default }
    $OutputEncoding = $consoleEnc
    $env:PYTHONIOENCODING = $consoleEnc.WebName
    # .pyc 写到临时目录，避免在交付目录生成 __pycache__（会破坏文件清单校验值）
    $env:PYTHONPYCACHEPREFIX = Join-Path $env:TEMP "tl_devkit_pycache"
} catch { }

$ErrorActionPreference = "Continue"
$fail = 0
function Ok($m)  { Write-Host "[PASS] $m" }
function Bad($m) { Write-Host "[FAIL] $m"; $script:fail++ }
function Info($m){ Write-Host "[INFO] $m" }

if (-not $Root) {
    $d = $PSScriptRoot
    for ($i = 0; $i -lt 8; $i++) {
        if (Test-Path (Join-Path $d "01-上位机")) { $Root = $d; break }
        $p = Split-Path $d -Parent
        if ($p -eq $d) { break }
        $d = $p
    }
    if (-not $Root) { $Root = (Resolve-Path "$PSScriptRoot\..\..\..").Path }
}
# 统一转绝对路径：相对路径 + 中文目录 + 管道传参容易翻车
$Root = (Resolve-Path $Root).Path

Write-Host "== 环境 =="
Write-Host "devkit : $Root"

# ---- Python 3.10 ----
# 返回 @{Exe=..; Args=@(..)} 或 $null。无 py 启动器（如 conda/venv）时用 -Python 显式指定。
function Resolve-Py310([string]$spec) {
    $parts = $spec.Split(" ", [System.StringSplitOptions]::RemoveEmptyEntries)
    if (-not $parts) { return $null }
    if (-not (Get-Command $parts[0] -ErrorAction SilentlyContinue)) { return $null }
    $fixed = @()
    if ($parts.Length -gt 1) { $fixed = @($parts[1..($parts.Length - 1)]) }
    $ver = (& $parts[0] @fixed -c "import sys;print('%d.%d'%sys.version_info[:2])" 2>$null |
            Select-Object -Last 1)
    if ("$ver".Trim() -ne "3.10") { return $null }
    return @{ Exe = $parts[0]; Args = $fixed }
}

$pyInfo = $null
$cands = @()
if ($Python) { $cands += $Python }
$cands += @("py -3.10", "python3.10", "python")
foreach ($cand in $cands) {
    $pyInfo = Resolve-Py310 $cand
    if ($pyInfo) { break }
}
if (-not $pyInfo) {
    Write-Host "[FAIL] 需要 Python 3.10（绑定只提供 cp310）。无 py 启动器时用 -Python <python.exe> 指定"
    exit 2
}
$pyExe = $pyInfo.Exe
$pyArgs = @($pyInfo.Args)
$pyFull = (& $pyExe @pyArgs -c "import sys;print(sys.executable)" 2>$null)
Write-Host "python : $pyExe $($pyArgs -join ' ')"
Write-Host "path   : $pyFull"

$verDir = Get-ChildItem (Join-Path $Root "01-上位机") -Directory -Filter "v*" |
          Sort-Object Name -Descending | Select-Object -First 1
if (-not $verDir) { Write-Host "[FAIL] 找不到 01-上位机/v*"; exit 2 }
$inc = Join-Path $verDir.FullName "01-头文件\include"
$lib = Join-Path $verDir.FullName "02-库文件\windows"
$pylib = Join-Path $lib "python"
if (-not (Test-Path $pylib)) { Write-Host "[FAIL] 找不到 $pylib"; exit 2 }
$pylib = (Resolve-Path $pylib).Path
Write-Host "pylib  : $pylib"

Write-Host ""
Write-Host "== L1 语法/静态 =="
$minimal = Join-Path $PSScriptRoot "..\assets\py_minimal\main.py"
& $pyExe @pyArgs -m py_compile "$minimal" 2>$null
if ($LASTEXITCODE -eq 0) { Ok "py_minimal 语法通过" } else { Bad "py_minimal 语法失败" }

$nBad = 0
Get-ChildItem (Join-Path $verDir.FullName "04-示例\py") -Filter *.py | ForEach-Object {
    & $pyExe @pyArgs -m py_compile "$($_.FullName)" 2>$null
    if ($LASTEXITCODE -ne 0) { Info "语法失败: $($_.Name)"; $nBad++ }
}
if ($nBad -eq 0) { Ok "全部 Python 示例语法通过" } else { Bad "$nBad 个示例语法失败" }

Write-Host ""
Write-Host "== L2 导入 =="
# 探针脚本一律写临时 .py 文件、中文路径走 argv：PS 5.1 的管道编码在 UTF-8 / GBK
# 控制台之间不可靠（含中文的代码经 stdin 传给 python 会报 Non-UTF-8 code）
$probeDir = Join-Path $env:TEMP ("tl_probe_" + [guid]::NewGuid().ToString("N").Substring(0, 8))
New-Item -ItemType Directory -Force -Path $probeDir | Out-Null
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
$l2 = Join-Path $probeDir "l2_import.py"
[System.IO.File]::WriteAllText($l2, @'
import sys
sys.path.insert(0, sys.argv[1])
import tl_interface as tl
v = tl.get_library_version()
assert 'Base:' in v, v
q = tl.VectorDouble([0.0] * 7)
assert len(list(q)) == 7
print('[PASS] Python binding OK:', v)
'@, $utf8NoBom)
& $pyExe @pyArgs "$l2" "$pylib"
if ($LASTEXITCODE -eq 0) { Ok "Python 绑定导入/实例化通过" } else { Bad "Python 绑定导入失败（检查 VC++ 运行库 / 架构）" }

# ---- C++ 编译链接（与 check_build_linux.sh 的 L2 对齐）----
# 只编译链接，不运行：避免无真机时触发连接路径
$cmakeExe = (Get-Command cmake -ErrorAction SilentlyContinue).Source
if (-not $cmakeExe) {
    # VS Build Tools 自带的 cmake 不进 PATH，按 vswhere 找
    $vswhere = Join-Path ${env:ProgramFiles(x86)} "Microsoft Visual Studio\Installer\vswhere.exe"
    if (Test-Path $vswhere) {
        $vsRoot = & $vswhere -latest -products * -property installationPath 2>$null
        if ($vsRoot) {
            $cand = Join-Path $vsRoot "Common7\IDE\CommonExtensions\Microsoft\CMake\CMake\bin\cmake.exe"
            if (Test-Path $cand) { $cmakeExe = $cand }
        }
    }
}
if ($cmakeExe) {
    $cppAssets = Join-Path $PSScriptRoot "..\assets\cmake_minimal"
    $buildDir = Join-Path $env:TEMP ("tl_minimal_" + [guid]::NewGuid().ToString("N").Substring(0, 8))
    New-Item -ItemType Directory -Force -Path $buildDir | Out-Null
    $log = Join-Path $buildDir "cmake.log"
    Write-Host "cmake : $cmakeExe $((& $cmakeExe --version | Select-Object -First 1))"
    & $cmakeExe -S "$cppAssets" -B "$buildDir" "-DTL_SDK_INCLUDE=$inc" "-DTL_SDK_LIB=$lib" *> $log
    if ($LASTEXITCODE -eq 0) { & $cmakeExe --build "$buildDir" --config Release *>> $log }
    if ($LASTEXITCODE -eq 0) {
        Ok "C++ 最小工程编译链接通过"
    } else {
        Bad "C++ 最小工程构建失败（日志：$log）"
        Get-Content $log -Tail 20 -ErrorAction SilentlyContinue | ForEach-Object { Write-Host "    $_" }
    }
} else {
    Info "未装 cmake / VS Build Tools，跳过 C++ L2"
}

Write-Host ""
Write-Host "== L3 无硬件运行 =="
# 已知 Windows 绑定缺陷（2026-12-05 实测）：先 set_connect_timeout_seconds() 再连
# "本机未监听端口"，会在原生层崩溃（0xC0000005），拿不到 -1。
# 因此默认（无 -Ip）不设超时，走快速失败路径正常返回 -1；只有给了 -Ip 才设超时。
$target = if ($Ip) { $Ip } else { "127.0.0.1" }
$toSec = if ($Ip) { 2 } else { 0 }
Write-Host "target : $target : $Port (connect timeout = $toSec s)"
$l3 = Join-Path $probeDir "l3_connect.py"
[System.IO.File]::WriteAllText($l3, @'
import sys
sys.path.insert(0, sys.argv[1])
import tl_interface as tl
to = int(sys.argv[2])
if to > 0:
    try: tl.set_connect_timeout_seconds(to)
    except Exception: pass
fd = tl.connect_robot(sys.argv[3], sys.argv[4])
if fd is None or fd < 0:
    print('[PASS] connect_robot ->', fd, '(expected when no controller is reachable)')
    raise SystemExit(0)
try:
    print('[INFO] get_library_version =', tl.get_library_version())
    print('[INFO] get_servo_state =', tl.get_servo_state(fd, 0))
    pos = tl.VectorDouble()
    print('[INFO] get_current_position =', tl.get_current_position(fd, 0, pos), list(pos))
finally:
    try: tl.disconnect_robot(fd)
    except Exception: pass
'@, $utf8NoBom)
& $pyExe @pyArgs "$l3" "$pylib" "$toSec" "$target" "$Port"
if ($LASTEXITCODE -eq 0) { Ok "L3 通过" } else { Bad "L3 失败" }

Write-Host ""
Write-Host "===== 汇总 ====="
Remove-Item -Recurse -Force $probeDir -ErrorAction SilentlyContinue
if ($fail -eq 0) { Write-Host "[PASS] L1/L2/L3 全部通过"; exit 0 }
Write-Host "[FAIL] $fail 项失败"
exit 1
```


<!-- ===== scripts/check_docs_consistency.py ===== -->

## 文件：scripts/check_docs_consistency.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""文档/头文件/绑定 三方一致性检查。

检查项：
  1) include/*.h 里 TL_API 的数量
  2) tl_interface.pyi 里 def 数量与 `-> Tuple` 数量
  3) PY 手册里 4.x / 5.x 小节数与「**方法**」条目数
  4) 与 baseline.json 对比（没有 baseline 时可用 --write-baseline 生成）

用法：
  python check_docs_consistency.py --root <devkit>
  python check_docs_consistency.py --root <devkit> --write-baseline
"""

import argparse
import glob
import json
import os
import re
import sys


def find_version_dir(root):
    vs = sorted(glob.glob(os.path.join(root, "01-上位机", "v*")))
    return vs[-1] if vs else None


def platform_pyi(ver_dir):
    for p in sorted(glob.glob(os.path.join(ver_dir, "02-库文件", "*", "python", "tl_interface.pyi"))):
        return p
    return None


def count_headers(ver_dir):
    inc = os.path.join(ver_dir, "01-头文件", "include")
    files = sorted(glob.glob(os.path.join(inc, "*.h")))
    n_api, per_file = 0, {}
    for f in files:
        with open(f, encoding="utf-8", errors="replace") as fh:
            c = fh.read().count("TL_API")
        per_file[os.path.basename(f)] = c
        n_api += c
    return {"files": len(files), "tl_api": n_api, "per_file": per_file}


def count_pyi(pyi):
    with open(pyi, encoding="utf-8", errors="replace") as fh:
        txt = fh.read()
    return {
        "def": len(re.findall(r"^def\s+\w+", txt, re.M)),
        "tuple": txt.count("-> Tuple"),
    }


def count_docs(ver_dir):
    docs = glob.glob(os.path.join(ver_dir, "03-文档", "*PY版.md"))
    if not docs:
        return None
    with open(docs[0], encoding="utf-8", errors="replace") as fh:
        txt = fh.read()
    return {
        "file": os.path.basename(docs[0]),
        "sec4": len(re.findall(r"^### 4\.", txt, re.M)),
        "sec5": len(re.findall(r"^### 5\.", txt, re.M)),
        "methods": txt.count("**方法**"),
    }


def find_devkit_root():
    """从脚本位置向上找含 01-上位机/ 的目录（兼容零安装位）。"""
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):
        if os.path.isdir(os.path.join(d, "01-上位机")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("--write-baseline", action="store_true")
    args = ap.parse_args()

    root = os.path.abspath(args.root or find_devkit_root())
    ver = find_version_dir(root)
    if not ver:
        print("[FAIL] 找不到 01-上位机/v*/")
        return 2
    pyi = platform_pyi(ver)
    if not pyi:
        print("[FAIL] 找不到 tl_interface.pyi")
        return 2

    cur = {
        "version_dir": os.path.basename(ver),
        "headers": count_headers(ver),
        "pyi": count_pyi(pyi),
        "docs": count_docs(ver),
    }
    cur["headers"].pop("per_file", None)

    print("== 当前统计 ==")
    print(json.dumps(cur, ensure_ascii=False, indent=2))

    bl_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "baseline.json")
    if args.write_baseline:
        with open(bl_path, "w", encoding="utf-8") as fh:
            json.dump(cur, fh, ensure_ascii=False, indent=2)
        print("\n[PASS] 已写入 baseline：%s" % bl_path)
        return 0
    if not os.path.exists(bl_path):
        print("\n[INFO] 无 baseline.json，跳过对比（可先 --write-baseline）")
        return 0

    with open(bl_path, encoding="utf-8") as fh:
        bl = json.load(fh)

    diffs = []
    for k in ("headers", "pyi", "docs"):
        a, b = cur.get(k) or {}, bl.get(k) or {}
        for kk in b:
            if kk in ("file", "version_dir"):
                continue
            if a.get(kk) != b.get(kk):
                diffs.append("%s.%s: 基线 %r -> 当前 %r" % (k, kk, b.get(kk), a.get(kk)))

    print("\n== 与基线对比 ==")
    if diffs:
        for d in diffs:
            print("[DIFF] " + d)
        print("[WARN] 不一致不一定是错误（可能只是发版变更），但必须写进 CHANGELOG 并人工确认")
        return 1
    print("[PASS] 与基线一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```


<!-- ===== scripts/check_links.py ===== -->

## 文件：scripts/check_links.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查仓库内自建 Markdown 的相对链接是否有效。

两类检查：
  1. 标准链接 `[文字](路径)` —— 相对本文件的路径必须存在
  2. 反引号里的仓库内路径 —— 形如 `00-总览/xxx.md`、`01-上位机/.../yyy.h`，
     以顶层目录开头且带扩展名时必须存在（防止文件改名后文末还指旧名，
     这类写法不是标准链接，单靠第 1 类查不出来）

跳过：上游发行包、SDK 官方手册（其链接相对上游根目录，不适用于本仓库布局）、
      以 http/mailto/# 开头的外部或锚点链接、含 <变量> / 通配符的占位路径。

用法：
  python check_links.py [--root <devkit>]
退出码：0 无坏链；1 有坏链；2 找不到 devkit
"""

import argparse
import os
import re
import sys
from urllib.parse import unquote

SKIP_DIRS = {".git", ".tl-devkit", "__pycache__", "node_modules"}
SKIP_PREFIX = ("tl_sdk-V", "tl_robot_ros2-V")
SKIP_REL_PARTS = ("02-ROS2/V3.2.0（当前）/src",)
SKIP_FILES = (
    "天链机械臂SDK使用说明文档_CPP版.md",
    "天链机械臂SDK使用说明文档_PY版.md",
)

LINK = re.compile(r"\]\(([^)\s]+)\)")

# 反引号内的仓库内路径：只认四大顶层目录开头，且必须带扩展名
REF = re.compile(r"`((?:00-总览|01-上位机|02-ROS2|03-SKILL技能包)/[^`\n]+?)`")
REF_EXT = (".md", ".txt", ".h", ".hpp", ".pyi", ".cpp", ".py", ".json",
           ".jsonl", ".sh", ".ps1", ".cmake", ".yaml", ".yml", ".pdf",
           ".so", ".dll", ".lib", ".pyd")

# 围栏代码块：里面是源码/命令，不是文档正文（单文件版会把脚本源码贴进代码块）
FENCE = re.compile(r"```.*?```", re.S)


def find_devkit_root(start):
    d = os.path.abspath(start)
    for _ in range(8):
        if os.path.isdir(os.path.join(d, "01-上位机")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def collect(root):
    out = []
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns
                  if d not in SKIP_DIRS and not d.startswith(SKIP_PREFIX)]
        rel_dir = os.path.relpath(dp, root).replace(os.sep, "/")
        if any(p in rel_dir for p in SKIP_REL_PARTS):
            continue
        for fn in fns:
            if fn.endswith(".md") and fn not in SKIP_FILES:
                out.append(os.path.join(dp, fn))
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    a = ap.parse_args()
    root = os.path.abspath(a.root or find_devkit_root(__file__))
    if not os.path.isdir(os.path.join(root, "01-上位机")):
        print("[FAIL] 找不到 devkit 根（缺 01-上位机/）：%s" % root)
        return 2

    files = collect(root)
    broken = []
    missing_ref = []
    for f in files:
        try:
            txt = open(f, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        txt = FENCE.sub("", txt)
        # 更新日志是历史记录，天然会提到旧文件名：只查标准链接，不查反引号路径
        if "更新日志" not in f:
            for m in REF.finditer(txt):
                t = m.group(1).strip()
                if not t.endswith(REF_EXT):
                    continue
                # 占位符/通配符不查（如 `<devkit>/...`、`03-文档/*_CPP版.md`）
                if any(c in t for c in "<>*{}|") or " " in t:
                    continue
                if not os.path.exists(os.path.join(root, t)):
                    missing_ref.append((os.path.relpath(f, root), t))
        for m in LINK.finditer(txt):
            t = unquote(m.group(1).strip())
            if t.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if "<" in t or ">" in t or t.startswith("{{"):
                continue
            t = t.split("#")[0]
            if not t:
                continue
            p = os.path.normpath(os.path.join(os.path.dirname(f), t))
            if not os.path.exists(p):
                broken.append((os.path.relpath(f, root), m.group(1)))

    print("[INFO] 检查 %d 个 Markdown 文件" % len(files))
    if missing_ref:
        for f, t in missing_ref:
            print("[FAIL] %s 引用了不存在的路径：%s" % (f, t))
        print("[FAIL] 反引号内路径 %d 处不存在" % len(missing_ref))
    if broken:
        for f, t in broken:
            print("[FAIL] %s -> %s" % (f, t))
        print("[FAIL] 坏链 %d 处" % len(broken))
    if broken or missing_ref:
        return 1
    print("[PASS] 无坏链")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```


<!-- ===== scripts/check_versions.py ===== -->

## 文件：scripts/check_versions.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""版本核对：SKILL.md / 版本对照表 / 实际绑定 / ROS2 目录。

用法：
  python check_versions.py --root <devkit>
退出码：0 一致；1 不一致；2 读不到
"""

import argparse
import glob
import os
import re
import sys


def read_skill_version(root):
    p = os.path.join(root, "03-SKILL技能包", "tl-robot-dev", "SKILL.md")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8", errors="replace") as fh:
        head = fh.read(2000)
    m = re.search(r"^version:\s*\"?'?([0-9]+\.[0-9]+\.[0-9]+)", head, re.M)
    return m.group(1) if m else None


def read_table(root):
    p = os.path.join(root, "00-总览", "版本对照表.md")
    if not os.path.exists(p):
        return {}
    txt = open(p, encoding="utf-8", errors="replace").read()
    out = {}
    m = re.search(r"\|\s*上位机 SDK\s*\|\s*\*\*V([0-9.]+)\*\*", txt)
    if m:
        out["sdk"] = m.group(1)
    m = re.search(r"\|\s*SDK 自报版本\s*\|\s*`([^`]+)`", txt)
    if m:
        out["self"] = m.group(1)
    m = re.search(r"\|\s*ROS2\s*\|\s*\*\*V([0-9.]+)\*\*", txt)
    if m:
        out["ros2"] = m.group(1)
    return out


def read_binding(root):
    """从发行包目录名 + 绑定自报版本取信息（不依赖控制器）。"""
    out = {}
    ds = sorted(glob.glob(os.path.join(root, "tl_sdk-V*")))
    if ds:
        m = re.search(r"tl_sdk-V([0-9.]+)", os.path.basename(ds[-1]))
        if m:
            out["release_dir"] = m.group(1)
    # 尝试导入绑定
    import platform
    if platform.system() == "Windows":
        pd = "windows"
    elif platform.machine().lower() in ("aarch64", "arm64"):
        pd = "linux-arm64"
    else:
        pd = "linux-x86"
    for ver in sorted(glob.glob(os.path.join(root, "01-上位机", "v*")), reverse=True):
        lib = os.path.join(ver, "02-库文件", pd, "python")
        if os.path.isdir(lib):
            sys.path.insert(0, lib)
            try:
                import tl_interface as tl
                out["binding"] = tl.get_library_version()
            except Exception as e:
                out["binding_error"] = repr(e)
            break
    return out


def read_ros2(root):
    """取 02-ROS2 下当前版本目录与 CHANGELOG 记录的版本。"""
    out = {}
    ds = sorted(glob.glob(os.path.join(root, "02-ROS2", "V*")))
    if not ds:
        return out
    cur = ds[-1]
    m = re.search(r"V([0-9.]+)", os.path.basename(cur))
    if m:
        out["dir"] = m.group(1)
    ch = os.path.join(cur, "CHANGELOG.md")
    if os.path.exists(ch):
        txt = open(ch, encoding="utf-8", errors="replace").read()
        m = re.search(r"##\s*\[([0-9]+\.[0-9]+\.[0-9]+)\]", txt)
        if m:
            out["changelog"] = m.group(1)
    return out


def find_devkit_root():
    """从脚本位置向上找含 01-上位机/ 的目录（兼容零安装位）。"""
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):
        if os.path.isdir(os.path.join(d, "01-上位机")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    a = ap.parse_args()
    root = os.path.abspath(a.root or find_devkit_root())

    skill = read_skill_version(root)
    table = read_table(root)
    bind = read_binding(root)
    ros2 = read_ros2(root)

    print("== 版本信息 ==")
    print("技能版本        :", skill or "<读不到>")
    print("对照表 SDK      :", table.get("sdk") or "<读不到>")
    print("对照表自报版本  :", table.get("self") or "<读不到>")
    print("对照表 ROS2     :", table.get("ros2") or "<无>")
    print("发行包目录版本  :", bind.get("release_dir") or "<无 tl_sdk-V*>")
    print("绑定自报版本    :", bind.get("binding") or bind.get("binding_error") or "<无>")
    print("ROS2 目录版本   :", ros2.get("dir") or "<无 02-ROS2/V*>")
    print("ROS2 CHANGELOG  :", ros2.get("changelog") or "<无>")

    fails = []
    if not skill:
        skill_md = os.path.join(root, "03-SKILL技能包", "tl-robot-dev", "SKILL.md")
        if not os.path.exists(skill_md):
            fails.append("找不到 %s（--root 不是 devkit 根？）" % skill_md)
        else:
            fails.append("SKILL.md 没有 version 字段")
    if table.get("sdk") and bind.get("release_dir") and \
            table["sdk"] != bind["release_dir"]:
        fails.append("对照表 SDK(%s) != 发行包目录(%s)"
                     % (table["sdk"], bind["release_dir"]))
    b = bind.get("binding") or ""
    if b and table.get("sdk") and not b.lstrip("V").startswith(table["sdk"]):
        fails.append("绑定版本(%s) 与对照表 SDK(%s) 不匹配" % (b, table["sdk"]))
    if table.get("ros2") and ros2.get("dir") and table["ros2"] != ros2["dir"]:
        fails.append("对照表 ROS2(%s) != 02-ROS2 目录(%s)"
                     % (table["ros2"], ros2["dir"]))
    if ros2.get("dir") and ros2.get("changelog") and \
            ros2["dir"] != ros2["changelog"]:
        fails.append("ROS2 目录(%s) != 其 CHANGELOG(%s)"
                     % (ros2["dir"], ros2["changelog"]))

    print("\n== 结论 ==")
    if fails:
        for f in fails:
            print("[FAIL] " + f)
        return 1
    print("[PASS] 版本一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```


<!-- ===== scripts/gen_doc_index.py ===== -->

## 文件：scripts/gen_doc_index.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""本地文档索引与检索（替代外部文档站）。

用法：
  python gen_doc_index.py --root <devkit> --build
  python gen_doc_index.py --root <devkit> --search "servoJ 断连"
  python gen_doc_index.py --root <devkit> --check-stale   # 索引是否落后于源文件
  python gen_doc_index.py --root <devkit> --search "CST" --top 30

索引文件：<root>/.tl-devkit/doc-index.jsonl
只索引文本类文件（.md .txt .h .pyi .cpp .py .json），跳过库/binary/构建产物。
"""

import argparse
import json
import os
import re
import sys

TEXT_EXT = {".md", ".txt", ".h", ".hpp", ".pyi", ".cpp", ".py", ".json",
            ".yaml", ".yml", ".urdf", ".xacro", ".srdf",
            ".msg", ".srv", ".action"}
SKIP_DIRS = {".git", "build", "install", "log", "__pycache__", ".tl-devkit",
             "third_party", ".vscode", "node_modules"}
MAX_BYTES = 4 * 1024 * 1024


def iter_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames
                       if d not in SKIP_DIRS
                       and not d.startswith("tl_sdk-V")
                       and not d.startswith("tl_robot_ros2-V")]
        for fn in filenames:
            ext = os.path.splitext(fn)[1].lower()
            if ext not in TEXT_EXT:
                continue
            p = os.path.join(dirpath, fn)
            try:
                if os.path.getsize(p) > MAX_BYTES:
                    continue
            except OSError:
                continue
            yield p


def build(root):
    out_dir = os.path.join(root, ".tl-devkit")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "doc-index.jsonl")
    n = 0
    with open(out, "w", encoding="utf-8") as fh:
        for p in iter_files(root):
            rel = os.path.relpath(p, root)
            try:
                with open(p, encoding="utf-8", errors="replace") as f:
                    lines = f.read().splitlines()
            except OSError:
                continue
            heads = [{"line": i + 1, "text": ln.strip()}
                     for i, ln in enumerate(lines)
                     if ln.startswith("#")]
            rec = {"path": rel, "lines": len(lines), "headings": heads}
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            n += 1
    print("[PASS] 已索引 %d 个文件 -> %s" % (n, out))
    return 0


def search(root, term, top=40):
    idx = os.path.join(root, ".tl-devkit", "doc-index.jsonl")
    if not os.path.exists(idx):
        print("[FAIL] 没有索引，先跑 --build")
        return 2
    needle = term.lower()
    hits = 0
    with open(idx, encoding="utf-8") as fh:
        for line in fh:
            rec = json.loads(line)
            p = os.path.join(root, rec["path"])
            try:
                with open(p, encoding="utf-8", errors="replace") as f:
                    for i, ln in enumerate(f, 1):
                        if needle in ln.lower():
                            print("%s:%d: %s" % (rec["path"], i, ln.strip()[:200]))
                            hits += 1
                            if hits >= top:
                                print("[INFO] 已到上限 %d 条" % top)
                                return 0
            except OSError:
                continue
    print("[INFO] 命中 %d 条" % hits)
    return 0 if hits else 1


def find_devkit_root():
    """从脚本位置向上找含 01-上位机/ 的目录（兼容零安装位）。"""
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):
        if os.path.isdir(os.path.join(d, "01-上位机")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def check_stale(root):
    """索引文件是否落后于任一源文件。"""
    idx = os.path.join(root, ".tl-devkit", "doc-index.jsonl")
    if not os.path.exists(idx):
        print("[INFO] 无索引，跳过过期检查（可先 --build）")
        return 0
    idx_mtime = os.path.getmtime(idx)
    newest, n = 0.0, 0
    newest_path = ""
    with open(idx, encoding="utf-8") as fh:
        for line in fh:
            rec = json.loads(line)
            p = os.path.join(root, rec["path"])
            n += 1
            try:
                m = os.path.getmtime(p)
            except OSError:
                print("[WARN] 索引里有已删除文件：%s" % rec["path"])
                return 1
            if m > newest:
                newest, newest_path = m, rec["path"]
    if newest > idx_mtime:
        print("[WARN] 索引已过期（最新源文件：%s）" % newest_path)
        print("       重建：python gen_doc_index.py --root %s --build" % root)
        return 1
    print("[PASS] 索引未过期（%d 文件）" % n)
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("--build", action="store_true")
    ap.add_argument("--search", default=None)
    ap.add_argument("--check-stale", action="store_true")
    ap.add_argument("--top", type=int, default=40)
    a = ap.parse_args()
    root = os.path.abspath(a.root or find_devkit_root())
    # 防呆：必须是 devkit 根。否则会在技能目录里生成空索引，
    # 既搜不到真资料，又会让《文件清单》多出一个 .tl-devkit/ 导致校验不过。
    if not os.path.isdir(os.path.join(root, "01-上位机")):
        print("[FAIL] --root 不是 devkit 根：%s（缺少 01-上位机/）" % root)
        print("       请在 devkit 根执行，或显式指定：")
        print("         python <devkit>/03-SKILL技能包/tl-robot-dev/scripts/"
              "gen_doc_index.py --root <devkit> --build")
        return 2
    if a.search:
        return search(root, a.search, a.top)
    if a.check_stale:
        return check_stale(root)
    return build(root)


if __name__ == "__main__":
    sys.exit(main())
```


<!-- ===== scripts/log_issue.py ===== -->

## 文件：scripts/log_issue.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""问题台账（纯本地、零外发、自动脱敏）。

用法：
  python log_issue.py --type doc-and-reality --where "03-文档/PY手册 4.4.2" \
      --expect "返回 list" --actual "返回 tuple" --symptom "TypeError: ..." \
      --version V3.2.0 --model TCB605 --os "Ubuntu 22.04"

写入：<root>/.tl-devkit/问题台账.md
关闭：在 .tl-devkit/ 下建一个空文件 OFF

--type 可选：doc-and-reality | api-mismatch | step-broken | unknown-error
退出码：0 已写入/已跳过；1 参数错误（--strict 时）
"""

import argparse
import datetime
import os
import re
import sys

TYPES = {
    "doc-and-reality": "文档与实测不符",
    "api-mismatch": "接口名/参数对不上",
    "step-broken": "按步骤做不下去",
    "unknown-error": "报错查不到成因",
}

IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
WINPATH = re.compile(r"[A-Za-z]:\\(?:[^\\\s]+\\)*[^\\\s]*")
POSIXPATH = re.compile(r"(?<![\w.])/(?:home|Users|root|opt|mnt|data)/[^\s,;)]+")


def clean(s):
    if s is None:
        return ""
    s = IPV4.sub("<IP>", s)
    s = EMAIL.sub("<EMAIL>", s)
    s = PHONE.sub("<PHONE>", s)
    s = WINPATH.sub("<PATH>", s)
    s = POSIXPATH.sub("<PATH>", s)
    return s.strip()


def find_devkit_root():
    """从脚本位置向上找含 01-上位机/ 的目录（兼容零安装位）。"""
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):
        if os.path.isdir(os.path.join(d, "01-上位机")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("--type", default="doc-and-reality", choices=sorted(TYPES))
    ap.add_argument("--where", default="")
    ap.add_argument("--expect", default="")
    ap.add_argument("--actual", default="")
    ap.add_argument("--symptom", default="")
    ap.add_argument("--repro", default="")
    ap.add_argument("--version", default="")
    ap.add_argument("--model", default="")
    ap.add_argument("--os", default="")
    ap.add_argument("--out", default=None)
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()

    root = os.path.abspath(a.root or find_devkit_root())
    out_dir = os.path.join(root, ".tl-devkit")
    if os.path.exists(os.path.join(out_dir, "OFF")):
        print("[INFO] 台账已关闭（.tl-devkit/OFF），本次不写入")
        return 0
    os.makedirs(out_dir, exist_ok=True)
    path = a.out or os.path.join(out_dir, "问题台账.md")

    if a.strict and not (a.where and a.expect and a.actual):
        print("[FAIL] --strict 要求 --where / --expect / --actual")
        return 1

    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    block = []
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        block.append("# 问题台账\n")
        block.append("> 本地留档，不上传。模板与纪律见 "
                     "`03-SKILL技能包/tl-robot-dev/references/feedback.md`。\n")
    block.append("## %s · %s · %s\n" % (ts, a.type, TYPES[a.type]))
    for k, v in (("位置", a.where), ("版本", a.version), ("机型", a.model),
                 ("环境", a.os), ("期望", a.expect), ("实际", a.actual),
                 ("报错原文", a.symptom), ("最小复现", a.repro)):
        if v:
            block.append("- %s：%s\n" % (k, clean(v)))
    block.append("- 处理：待确认\n\n")

    with open(path, "a", encoding="utf-8") as fh:
        fh.write("".join(block))
    print("[PASS] 已写入 %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```


<!-- ===== scripts/probe_api.py ===== -->

## 文件：scripts/probe_api.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TL SDK 探针 —— 形态 / 符号 / 可选只读连接。

用途：
  1) 不接控制器也能确认：绑定能否导入、接口是否齐全、返回值形态是什么
  2) 给 IP 时再做只读档（不改任何状态）

用法：
  python probe_api.py --root <devkit>
  python probe_api.py --root <devkit> --ip 192.168.1.13
  python probe_api.py --root <devkit> --ip 192.168.1.13 --require-connection

退出码：0 = 全部通过；1 = 有 FAIL；2 = 找不到 SDK
"""

import argparse
import glob
import os
import platform
import sys

EXPECTED_FUNCS = [
    "connect_robot", "disconnect_robot", "get_connection_status",
    "get_library_version", "get_servo_state", "get_robot_running_state",
    "set_servo_state", "set_servo_poweron", "set_servo_poweroff", "clear_error",
    "set_current_mode", "get_current_position", "get_robot_type",
    "get_robot_dh_param", "robot_movej", "robot_movel",
    "open_servoJ", "set_servoJ_pos", "close_servoJ",
    "set_digital_output", "get_digital_input",
]

EXPECTED_TYPES = ["VectorDouble", "VectorInt", "MoveCmd", "RobotDHParam"]
EXPECTED_ENUMS = ["SUCCESS", "RECEIVE_FAILED", "DISCONNECT",
                  "PARAM_ERR", "OPERATION_NOT_ALLOWED", "EXCEPTION", "TIMEOUT"]


def platform_dir():
    if platform.system() == "Windows":
        return "windows"
    if platform.machine().lower() in ("aarch64", "arm64"):
        return "linux-arm64"
    return "linux-x86"


def find_py_lib(root):
    base = os.path.join(root, "01-上位机")
    for ver in sorted(glob.glob(os.path.join(base, "v*"))):
        p = os.path.join(ver, "02-库文件", platform_dir(), "python")
        if os.path.isdir(p):
            return p
    return None


def find_devkit_root():
    """从脚本位置向上找含 01-上位机/ 的目录（兼容零安装位）。"""
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):
        if os.path.isdir(os.path.join(d, "01-上位机")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("--ip", default=None, help="给了就做只读档")
    ap.add_argument("--port", default="6001")
    ap.add_argument("--timeout", type=int, default=2)
    ap.add_argument("--require-connection", action="store_true",
                    help="连不上时判 FAIL（默认只作 INFO）")
    args = ap.parse_args()

    root = os.path.abspath(args.root or find_devkit_root())
    lib = find_py_lib(root)
    if not lib:
        print("[FAIL] 找不到 Python 绑定目录：%s/01-上位机/v*/02-库文件/%s/python"
              % (root, platform_dir()))
        return 2
    print("[INFO] devkit  : %s" % root)
    print("[INFO] 绑定目录: %s" % lib)
    print("[INFO] Python  : %s (%d.%d.%d)"
          % (sys.executable, *sys.version_info[:3]))
    sys.path.insert(0, lib)

    fails = []

    # ---- 1. 导入 ----
    try:
        import tl_interface as tl
    except Exception as e:
        print("[FAIL] import tl_interface 失败：%r" % (e,))
        print("       常见原因：Python 不是 3.10；平台目录不对；缺 VC++ 运行库")
        return 2
    print("[PASS] import tl_interface")

    # ---- 2. 版本 ----
    try:
        ver = tl.get_library_version()
        print("[INFO] get_library_version() = %s" % ver)
        if "Base:" not in str(ver):
            print("[WARN] 版本串里没有 Base: 段，可能不是 3.x 绑定")
    except Exception as e:
        fails.append("get_library_version: %r" % (e,))

    # ---- 3. 符号 ----
    names = set(dir(tl))
    miss = [n for n in EXPECTED_FUNCS if n not in names]
    if miss:
        fails.append("缺函数: %s" % ", ".join(miss))
    else:
        print("[PASS] 关键函数齐全（%d 个）" % len(EXPECTED_FUNCS))

    miss_t = [n for n in EXPECTED_TYPES if n not in names]
    if miss_t:
        fails.append("缺类型: %s" % ", ".join(miss_t))
    else:
        print("[PASS] 关键类型齐全：%s" % ", ".join(EXPECTED_TYPES))

    miss_e = [n for n in EXPECTED_ENUMS if not hasattr(tl, n)]
    if miss_e:
        fails.append("缺 Result 枚举: %s" % ", ".join(miss_e))
    else:
        print("[PASS] Result 枚举齐全：%s = %s" % ("SUCCESS", tl.SUCCESS))

    # ---- 4. 构造类型 ----
    try:
        v = tl.VectorDouble([0.0] * 7)
        if len(list(v)) != 7:
            fails.append("VectorDouble 长度异常")
        else:
            print("[PASS] VectorDouble([0.0]*7) 可用，len=%d" % len(list(v)))
    except Exception as e:
        fails.append("VectorDouble: %r" % (e,))

    try:
        cmd = tl.MoveCmd()
        cmd.coord = 0
        cmd.velocity = 10
        cmd.targetPosValue = tl.VectorDouble([0.0] * 7)
        print("[PASS] MoveCmd 可构造并赋值")
    except Exception as e:
        fails.append("MoveCmd: %r" % (e,))

    # ---- 5. 只读连接（可选）----
    if args.ip:
        print("\n[INFO] 只读档：%s:%s（超时 %ds）" % (args.ip, args.port, args.timeout))
        try:
            tl.set_connect_timeout_seconds(args.timeout)
        except Exception:
            pass
        fd = -1
        try:
            fd = tl.connect_robot(args.ip, args.port)
        except Exception as e:
            print("[INFO] connect_robot 抛异常：%r" % (e,))
        if fd is None or fd < 0:
            msg = "连不上（这是 L3 的正常结果，不是缺陷）"
            if args.require_connection:
                fails.append(msg)
                print("[FAIL] " + msg)
            else:
                print("[INFO] " + msg)
        else:
            print("[PASS] connect_robot -> fd=%s" % fd)
            try:
                st = tl.get_servo_state(fd, 0)
                print("[INFO] get_servo_state -> %r   (期望 tuple)" % (st,))
                if not isinstance(st, tuple):
                    fails.append("get_servo_state 返回 %s，不是 tuple" % type(st).__name__)
                rs = tl.get_robot_running_state(fd, 0)
                print("[INFO] get_robot_running_state -> %r" % (rs,))
                pos = tl.VectorDouble()
                ret = tl.get_current_position(fd, 0, pos)
                print("[INFO] get_current_position(关节) ret=%r 值=%s"
                      % (ret, list(pos)))
                rt = tl.get_robot_type(fd, 0)
                print("[INFO] get_robot_type -> %r" % (rt,))
            except Exception as e:
                fails.append("只读档异常: %r" % (e,))
            finally:
                try:
                    tl.disconnect_robot(fd)
                except Exception:
                    pass

    # ---- 汇总 ----
    print("\n===== 汇总 =====")
    if fails:
        for f in fails:
            print("[FAIL] " + f)
        return 1
    print("[PASS] 探针全部通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```


<!-- ===== scripts/selfcheck.sh ===== -->

## 文件：scripts/selfcheck.sh

```bash
#!/usr/bin/env bash
# 一键自检（本技能 + 本 devkit 的文本类一致性）
#
# 检查项：
#   1. 技能包清单与零安装位一致（gen_manifest.py --check）
#   2. 版本核对（01-上位机 / 02-ROS2 / 版本对照表）
#   3. 头文件 ↔ pyi ↔ 手册 计数与基线一致
#   4. Markdown 相对链接无坏链
#   5. 文档索引是否过期（有索引时；过期只告警，不计失败）
#   6. 金标准问答（若 _维护/run_evals.py 存在）
#   7. 索引重建（默认跳过，--with-index 开启）
#
# 用法：
#   bash selfcheck.sh [--root <devkit>] [--with-index]
# 退出码：0 全通过；1 有失败

set -u

ROOT=""
WITH_INDEX=0
while [ $# -gt 0 ]; do
  case "$1" in
    --root) ROOT="$2"; shift 2 ;;
    --with-index) WITH_INDEX=1; shift ;;
    -h|--help) sed -n '2,16p' "$0"; exit 0 ;;
    *) echo "未知参数: $1"; exit 1 ;;
  esac
done

if [ -z "$ROOT" ]; then
  probe_dir="$(cd "$(dirname "$0")" && pwd)"
  while [ "$probe_dir" != "/" ] && [ ! -d "$probe_dir/01-上位机" ]; do
    probe_dir="$(dirname "$probe_dir")"
  done
  if [ -d "$probe_dir/01-上位机" ]; then
    ROOT="$probe_dir"
  else
    ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
  fi
fi
ROOT="$(cd "$ROOT" && pwd)"

# ---- 防呆：ROOT 必须是 devkit 根 ----
# 技能单独安装（不在 devkit 内）时，向上推三层会落到技能安装目录的上级，
# 接下来的检查会因为读不到 SKILL.md/00-总览 而报出误导性的“字段缺失”。
if [ ! -d "$ROOT/01-上位机" ] || [ ! -d "$ROOT/03-SKILL技能包" ]; then
  echo "[FAIL] --root 不是 devkit 根：$ROOT"
  echo "       缺少：01-上位机/ 或 03-SKILL技能包/"
  echo "       技能单独安装（不在 devkit 内）时请显式指定："
  echo "         bash <技能目录>/scripts/selfcheck.sh --root <devkit根>"
  exit 2
fi

# ---- 找 Python 3.10：优先 python3.10，其次任意 python3，最后 Windows py 启动器 ----
PY_BIN=""
PY_ARGS=""
for cand in python3.10 python3 python; do
  if command -v "$cand" >/dev/null 2>&1; then
    cand_ver="$("$cand" -c 'import sys;print("%d.%d"%sys.version_info[:2])' 2>/dev/null)"
    if [ "$cand_ver" = "3.10" ]; then PY_BIN="$cand"; break; fi
    [ -z "$PY_BIN" ] && PY_BIN="$cand"
  fi
done
if [ -z "$PY_BIN" ] && command -v py >/dev/null 2>&1; then
  if py -3.10 -c 'import sys' >/dev/null 2>&1; then
    PY_BIN="py"
    PY_ARGS="-3.10"
  fi
fi
if [ -z "$PY_BIN" ]; then echo "[FAIL] 找不到 python3 / py"; exit 1; fi

py_run() {
  if [ -n "$PY_ARGS" ]; then
    "$PY_BIN" $PY_ARGS "$@"
  else
    "$PY_BIN" "$@"
  fi
}

if ! py_run -c 'import sys;raise SystemExit(0 if sys.version_info[:2]==(3,10) else 1)' 2>/dev/null; then
  echo "[WARN] 当前 Python 不是 3.10：selfcheck 可继续，但 probe_api.py / 绑定导入需 3.10"
fi

SCRIPTS="$(cd "$(dirname "$0")" && pwd)"
KIT="$ROOT/03-SKILL技能包"
FAILS=0

run() {
  local name="$1"
  shift
  echo
  echo "== $name =="
  if "$@"; then
    :
  else
    echo "[FAIL] $name"
    FAILS=$((FAILS + 1))
  fi
}

if [ -f "$KIT/_维护/gen_manifest.py" ]; then
  run "技能包清单" py_run "$KIT/_维护/gen_manifest.py" --check
else
  echo "[INFO] 未找到 gen_manifest.py（独立使用技能包时跳过清单核对）"
fi

run "版本核对" py_run "$SCRIPTS/check_versions.py" --root "$ROOT"
run "文档一致性" py_run "$SCRIPTS/check_docs_consistency.py" --root "$ROOT"
run "坏链检查" py_run "$SCRIPTS/check_links.py" --root "$ROOT"

if [ -f "$ROOT/.tl-devkit/doc-index.jsonl" ]; then
  echo
  echo "== 索引过期检查 =="
  if ! py_run "$SCRIPTS/gen_doc_index.py" --root "$ROOT" --check-stale; then
    echo "[WARN] 索引过期不影响交付，建议重建（不计入失败）"
  fi
else
  echo
  echo "[INFO] 无文档索引，跳过过期检查（可 gen_doc_index.py --build）"
fi

if [ -f "$KIT/_维护/run_evals.py" ]; then
  run "金标准问答" py_run "$KIT/_维护/run_evals.py" --root "$ROOT"
fi

if [ "$WITH_INDEX" -eq 1 ]; then
  run "文档索引重建" py_run "$SCRIPTS/gen_doc_index.py" --root "$ROOT" --build
fi

echo
echo "===== 汇总 ====="
if [ "$FAILS" -eq 0 ]; then
  echo "[PASS] 自检全部通过"
  exit 0
fi
echo "[FAIL] $FAILS 项失败"
exit 1
```
