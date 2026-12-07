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
