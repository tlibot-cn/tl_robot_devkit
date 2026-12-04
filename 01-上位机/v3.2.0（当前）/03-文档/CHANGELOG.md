# Changelog

## [3.2.0] - 2026-11-23

### 依赖版本
- **对应控制器版本**: 24.10.0-20261112150423

### 新增功能

- **CST 重力补偿开关**: 新增 `set_servo_cst_gravity_compensation_enable(socketFd, enable)`（Python 同名）。默认关闭 = 纯扭矩透传；开启后 `set_servo_cst_torque` 下发的是重力之外的附加扭矩，由控制器叠加重力补偿，可在打开 CST 模式前或运行期间设置。
- **本地正逆解（无需连接控制器）**: 新增 `tl_robot_model.h`（C++ 与 Python 同步提供）。求解器为轴数编译期固定的类模板 `tl::RobotModel<6>` / `tl::RobotModel<7>`（Python 侧 `RobotModel6` / `RobotModel7`），提供正解 `fk`、逆解 `ik`，以及 7 轴臂角 ψ 规划与全解枚举能力：
  - **构造与单位**：C++ `tl::make_model(socket_fd, out)` / Python `tl.make_model(socketFd, axes=6)` 读取控制器 1~7 段 DH 与逐轴关节限位构造模型（读参构造属**实验性**接口）；构造前按 `get_robot_type` 核对轴数，DH 出现退化段时返回 `PARAM_ERR`。关节角与限位单位为度，位姿为位移 mm + 姿态角弧度，只处理基坐标系（BASE）；工具系 / 用户系换算仍用 `convert_cartesian_coord`。
  - **逆解入口与分支**：`ik` 提供 `ik(pose, joints, ref_joints)` 与 `ik(pose, joints, ref_joints, const IKOptions& opts)` 两个重载（Python `ik(pose, reference_joints, options=None)`）；`IKOptions` 含 `form`（0 = 自动，1~8 = 分支编号）、`arm_angle_rad`（7 轴臂角硬约束）、`branch_policy`（`NEAREST` / `PREFER_FORM` / `LOCK_FORM`，默认 `PREFER_FORM`）与 `psi_samples`。`ref_joints` 必填（实时场景传上一周期关节角以保持连续）。`form ∈ [1,8]` 为分支编号 `4×肩 + 2×肘 + 腕 + 1`，6 轴标准球腕与控制器 `configuration` 同号，7 轴位序为本库自定、**不可回写 `MoveCmd.configuration`**。默认策略下 `form = 0` 优先沿用参考分支，无同支解时换支并返回 `BRANCH_SWITCHED`；同支解与参考点距离超过 0.25 rad 时改取更近候选（可能同支），换支同样返回 `BRANCH_SWITCHED`；`LOCK_FORM` 只接受参考分支、同支无解即返回失败；`NEAREST` 按参考点距离选最近候选，并允许 7 轴全周网格兜底。标准球腕 6 轴与 S-R-S 7 轴走闭式解 + 数值精修，精修不收敛返回 `NOT_CONVERGED`；非闭式结构不做数值兜底，返回 `NO_SOLUTION`。
  - **状态语义**：`KinematicsStatus` 成功值包括 `OK`、`SINGULAR_WRIST` / `SINGULAR_ELBOW` / `SINGULAR_SHOULDER` / `SINGULAR_ARM_ANGLE`（奇异邻域，解仍有效）与 `BRANCH_SWITCHED`（已换支，解有效）；失败值为 `UNREACHABLE` / `LIMIT_EXCEEDED` / `NO_SOLUTION` / `NOT_CONVERGED` / `PARAM_ERR`。肘/肩/臂角奇异仅在显式传入 opts（`form != 0`、指定有限臂角或非默认 `psi_samples`）时参与判定，仅改 `branch_policy` 不启用。`IKSolution::status` 与 `limit_joint` 分别表达奇异类型与首个越限关节号（-1 = 限位内），可同时出现。C++ 为正逆解出参 + 返回值，Python 返回 `(status, pose)` / `(status, joints)`，失败时结果为空列表。
  - **工具手**：`set_tool` / `tool` 读写工具末端相对法兰的位姿（默认全零 = 无工具手，行为与未设置完全一致）。设置后 `fk` 输出工具末端位姿，`ik` / `ik_all` / `ik_arm_angle_samples` / `arm_angle_ranges` 按工具末端位姿解释；`set_tool` 改写对象内部状态，**非线程安全**，须在并发解算前设置完成。
  - **7 轴臂角 ψ**：`arm_angle_of` 由关节角反查臂角（`ψ = 0` 为上臂在「肩心–腕心连线与基座 z 轴张成平面」内朝 +z；取值域 `[-π, π)`，rad）；`ik(..., arm_angle_rad=ψ)` 以 ψ 为**硬约束**求解，6 轴传 ψ 返回 `PARAM_ERR`；ψ 无定义位形返回 `NO_SOLUTION`。
  - **全解与规划入口**：`ik_all`（C++ 为 `ik_all(pose, out, arm_angle_rad = kArmAngleNone, include_out_of_limit = false)` 出参形式；Python 为 `ik_all(pose, arm_angle_rad=None, include_out_of_limit=False)` 返回列表）枚举该位姿全部 ≤ 8 支（6 轴可不指定 ψ，7 轴须指定），默认只写入限位内候选，`include_out_of_limit = true` 时越限候选也写出（`limit_joint` 给出越限关节号，`status` 仍表达奇异类型）；`arm_angle_ranges(pose)` 给出每个 `form` 的 ψ 可行闭区间及端点原因（关节限位 / 腕奇异 / ±π 绕组）；`ik_arm_angle_samples(pose, lo, hi, step)` 按步长离散采样逐点求支；`psi_samples` 控制 7 轴末级全周网格点数，仅 `branch_policy = NEAREST` 生效。三者出参为变长 `std::vector` / Python `list`。
  - **选解稳定性**：结构判定容差 0.286°（`kStructAngleTol` 5e-3 rad），真机标定 DH 的 α1/α3/α4 存在 0.1°~0.2° 偏差时仍按闭式结构求解；7 轴自由臂角采用连续性优先搜索（参考点 ψ_ref → ±12° 内 1.5° 精搜 → 全周网格兜底）。实测 316 点轨迹的关节跳变 2 处（均在腕奇异邻域，几何上不可避免），路径总行程 9.1 rad；常规逆解耗时不变，仅「参考点附近确实没有近解」的极端调用约 0.42 ms。
  - **性能**：x86_64 Release 单次逆解 6 轴约 3~4 µs、7 轴常规约 8 µs；参考点远离目标或需自运动扫描兜底时约 100~200 µs。
- **本地正逆解示例**: 新增 `ex_local_kinematics`（C++ 与 Python），演示 DH 构造、`fk` / `ik`、6 轴 `form` 分支、7 轴臂角 ψ、`ik_all` / `arm_angle_ranges` / `ik_arm_angle_samples` 与失败语义；纯本地计算，无需连接控制器。
- **OmniPicker 夹爪示例**: 新增 `ex_omnipicker_claw`（C++ 与 Python），经控制器 Modbus 主站（RTU）控制 OmniPicker 夹爪：配置主站参数并打开，按寄存器表下发目标位置/速度/力矩/加减速度并写运动触发位，轮询状态寄存器等待到位，读回错误码/位置/速度/力矩。
- **拖动轨迹文件管理**: 新增 `drag_trajectory_get_list` / `drag_trajectory_export` / `drag_trajectory_import` / `drag_trajectory_playback` / `drag_trajectory_delete`（C++ 与 Python，声明位于 `include/tl_track.h`）——查询控制器中保存的拖动示教轨迹文件名列表（.json 与 .txt 两种格式，含后缀、不含目录；无轨迹时返回空列表）、批量导出到本地目录备份、从本地目录导入（控制器存在同名轨迹时将被覆盖）、按文件名回放（速度范围 1~100）、删除指定轨迹。
- **位置拖动参数**: 新增 `set_position_dragParams`（C++ 与 Python）——写入位置拖动模式下的笛卡尔空间线速度限制、关节空间速度限制与拖拽灵敏度；参数结构体 `DragParam` 的 `drag_change_rate` / `drag_sensor_coeff` 按 X/Y/Z/A/B/C 六项给出，Python 侧这两个字段此前缺失，现已可读写。
- **角度/弧度换算工具**: `tl_utility.h` 新增 `deg2rad` / `rad2deg`，提供标量、定长数组（`std::array<double, N>`）与 `std::vector<double>` 三种重载。标量与数组版为纯算术 `constexpr`，可直接用于常量表达式（各编译器一致，不依赖数学内建）；`std::vector` 版返回新向量、非 `constexpr`。数组/向量版逐元素换算，适用于欧拉角、关节角等纯角度数据；混合单位的位姿（位移 + 姿态）不可整体换算。Python 侧同步提供绑定：标量入参返回 `float`，序列入参可传 list / `VectorDouble`（元素按数值转换），逐元素换算并返回同长度 `VectorDouble`；C++ 的定长数组模板重载在 Python 侧由序列重载覆盖。

### 接口变更

- **`DragMode` 拖拽方式枚举重排**: 移除 `DragMode::MOUSE_3D`（3D 鼠标，控制器无此模式），枚举值改为 `NONE = 0` / `TORQUE = 1` / `POSITION = 2`。Python 侧同步移除 `DragMode.MOUSE_3D` 与模块级 `MOUSE_3D`。
- **移除 7000 端口同步查询接口**: `get_current_joint_angle` / `get_current_cartesian_position` 不再对外提供（C++ 与 Python）。实时关节角与位姿改用 `get_robot_state` 订阅 + `robot_state_callback` 读取原始状态帧（`replyData.realPosACS` / `replyData.realPosMCS`）；此前与流式订阅混用时的抢帧、丢帧与超时问题随之消失。
- **`RobotDHParam` 扩展为 1–7 轴**: `alpha` / `a` / `theta` / `d` 由 6 项定长数组改为 7 项，7 轴机型第 7 段 DH 可直接回读。`set_robot_dh_param` 发送时按控制器实际轴数取用对应项数，6 轴机型多余的第 7 项不生效；`get_robot_dh_param` 失败时不改写出参。Python 侧 `RobotDHParam.alpha` / `a` / `theta` / `d` 现返回 / 接收 7 元素列表（按 6 元素赋值的代码需补第 7 项）。本地运动学 7 轴模型不再使用硬编码占位表，改为取控制器回读值，换机型或重新标定后不再静默失配。
- **`DragParam` 的两个数组字段改为动态向量**: `drag_change_rate` / `drag_sensor_coeff`（变化率比例与拖动灵敏度，均为 `[X,Y,Z,A,B,C]` 六项、范围 0~100）由定长数组 `double[6]` 改为 `std::vector<double>`，默认含 6 项零值。按 `[i]` 下标读写的代码不受影响；按数组尺寸、`sizeof` 或首地址访问的代码需随类型调整。
- **`get_current_motor_current` / `get_joint_voltage` 现可读到电流与电压**: `get_current_motor_current` 输出本体各关节电流（长度 7，单位 mA）、`get_joint_voltage` 输出本体各关节电压（长度 7，单位 V），不再出现读不到有效值的情况。两者均只覆盖本体轴，原外部轴出参已删除，升级后调用处删去第二个出参即可。
- **移除手眼标定计算接口**: `vision_hand_eye_calibration_calculation` 与配套的 `VisionCalculateType` 枚举（眼在手内/眼在手外）不再对外提供（C++ 与 Python）。手眼标定请在本地自行解算（Python 示例 `ex_handeye_calibration` 可直接参考）。
- **5 个状态枚举新增 `NONE` 无效占位值**: `Coord` / `RobotMode` / `ServoState` / `RunState` / `TeachType` 新增 `NONE = -1`，供 `get_current_coord` / `get_current_mode` / `get_servo_state` / `get_robot_running_state` / `get_teach_type` 的调用方在调用前初始化出参——接口失败时不改写出参，据此可区分「未取到值」（SDK 自身不会返回该值）。Python 侧同样提供 `Coord.NONE` / `RobotMode.NONE` / `ServoState.NONE` / `RunState.NONE` / `TeachType.NONE`，可传给 get 接口作为初值或用于判断失败时的原值。
- **`AdmittanceController` 的 `reset` / `get_control_period` 标注 `noexcept`**: 两者只读写对象内部状态（不分配、不阻塞、不访问控制器），现声明为不抛异常，可在 `noexcept` 上下文或禁止异常的用户构建中直接调用；返回值与行为不变。其余接口未做不抛承诺（控制器交互与出参容器写入仍可能抛 `std::bad_alloc` 等），按既有方式处理。
- **本地坐标变换改为按值返回接口**: `quat2rpy` / `rpy2quat` / `rpy2r` / `r2rpy` / `r2tr` / `tr2r` / `pose2tr` / `tr2pose` 由 `tl_interface.h` 迁移到新的 `include/tl_utility.h`，入参与返回值由 `std::vector` + `Result` 出参改为定长 `std::array` 按值返回（如 `std::array<double, 3> quat2rpy(const std::array<double, 4>& quat)`）。**C++ 调用处必须同步修改**：改为按值接收（`auto rpy = quat2rpy(quat);`）并按新头文件重新编译；这 8 个符号不再由库导出，旧调用无法仅靠重新链接兼容。接口无出参、无错误码，不再校验输入有限性（NaN/Inf 按浮点语义传播）；均为纯计算，`r2tr` / `tr2r` 在所有编译器上为 `constexpr`，其余变换接口在 GCC 下为 `constexpr`、Clang/MSVC 退化为 `inline`。Python 侧同样直接返回结果（`rpy = quat2rpy([1.0, 0.0, 0.0, 0.0])`，返回 list），入参可传 list / tuple / `VectorDouble`，元素个数不符抛 `TypeError`（原先返回 `PARAM_ERR(-3)`），示例 `ex_coord_transform`（Python）已同步。控制器端同族接口 `get_quat2rpy` / `get_rpy2quat` / `get_r2tr` / `get_rpy2r` / `get_tr2r` 不变（仍为 `Result` + `std::vector` 进出）；TOOL 参与的 `convert_cartesian_coord` / `get_forward_kinematics` / `get_inverse_kinematics` 仍校验输入有限性，NaN/Inf 返回 `PARAM_ERR(-3)`。

### 改进

- **`get_current_motor_torque` 单位说明修正**: 输出扭矩的刻度为**额定扭矩的 0.1%（‰）**（`1000` = 100% 额定扭矩），此前文档与示例标注为 `%`，按 `%` 解读会把读数放大 10 倍。C++/Python 头文件注释、`.pyi` docstring、两份使用说明书与 `ex_info_query` 示例标签已统一更正；接口签名与返回值未变。
- **示例程序改用伺服上电流程**: 示例不再切换运行模式，统一按「清错 → 下电 → 就绪 → 上电」执行；作业示例运行后轮询等待运动结束再下电，避免运动中失电。删除已被新示例替代的 `ex_drag_trajectory` / `ex_claw` / `ex_dexterous_hands`，拖动轨迹管理并入 `ex_track_queue_drag`。
- **Release 版库开启编译器优化**: 此前发布产物未显式指定构建配置（等价于无优化），现按 Release 配置构建（GCC/Clang `-O3 -DNDEBUG`、MSVC `/O2`），运行性能提升。
- **Windows 分发包提供 Debug 版 C++ 库**: `lib/windows/debug/` 下提供调试版 `tl_host.dll` / `tl_host.lib` 与调试符号 `tl_host.pdb`，便于在 Visual Studio 调试器中单步跟踪 SDK 内部调用。调试版依赖 Visual Studio 的调试运行库（且须与自建程序的调试版配置配套使用），正式发布仍用 `lib/windows/` 下的 Release 版库；Python 绑定只提供 Release 版（`lib/windows/python/`）。Linux 平台只提供 Release 版库。
- **数学常量 `M_PI` / `M_PI_2` 开箱可用**: 两者属 POSIX 扩展常量、并非 C++ 标准，MSVC 默认不定义（`<math.h>` 仅在自定义 `_USE_MATH_DEFINES` 时提供）。现由 SDK 头文件统一提供，包含 `tl_api.h` 后即可直接使用，不再需要自行编写 `_USE_MATH_DEFINES` 与兜底定义；取值与标准一致，已自行定义过的代码不受影响。
- **Python 类型存根补齐结构体成员**: `.pyi` 存根中 `ClampParam` / `ClampStatus` / `DexterousHandsParam` / `ForceThreshold` / `DragParam` / `DragTorqueParam` / `PayloadParamBySensor` / `ServoMovePara` / `ServoPointMovePara` / `UserCoordParam` / `VFDRunParam` / `VFDState` 此前只有类名（写作 `class X: ...`，无成员补全），现补齐全部字段的类型与中文说明；同时修正 `RobotJointParam` / `RobotDHParam` / `ToolParam` / `CartesianParam` / `ModbusTCPParameter` 中与绑定层实际成员不一致的字段名（此前 IDE 对这些字段既报「无此属性」又补全出实际不存在的名字）。生成脚本新增一致性哨兵：绑定层成员与手工成员表不一致时告警，避免再次静默漂移。

### Bug 修复

- **队列的暂停恢复接口调用之后有几率导致第二次启动sdk调用接口返回 -1**: 控制器版本 `24.10.0-20260920103407` 后修复。

## [3.1.0] - 2026-09-12

### 依赖版本
- **对应控制器版本**: 24.10.0-20260828155502

### 新增功能

- **恒力控制运行中调整期望力**: 新增 `set_constforce_desired_wrench`（C++ 与 Python），可在恒力运行期间实时修改目标六维力即期望力（重力补偿 + 目标接触力），无需 `close_constforce` 再重新开启——伺服会话与接触位置保持连续，不产生重新进给的冲击；适用于按压力分级加载/卸载、按工艺阶段切换目标力。`ConstForceStatus` 新增 `desired_wrench` 字段，可随时读取当前期望力（该结构体布局有变，C++ 用户需与新版本库配套重新编译）。
- **7000 端口同步状态查询**: 新增 `get_current_joint_angle` / `get_current_cartesian_position`（C++ 与 Python），以一次性请求-回复方式同步获取实时关节角（ACS）与实时笛卡尔位姿（MCS，`[X,Y,Z,RX,RY,RZ]`，位移 mm、姿态角弧度）；`socketFd` 须为已连接 7000 端口的句柄，返回值为等待窗口内最近一帧实时数据。两者与流式订阅（`robot_state_callback` + `get_robot_state`）可在同一 7000 连接上并存，同步查询的回复帧由内部消费，不会进入用户注册的状态回调；原「6001 端口查询当前关节角」语义请改用 `get_current_position(Coord::JOINT)`；流式持续推送模式用法不变。
- **正逆解语义化接口**: 新增 `get_forward_kinematics` / `get_inverse_kinematics`（C++ 与 Python），在关节角与基坐标/工具/用户坐标系位姿之间直接做正解/逆解，无需再借道通用坐标转换接口传递逆解专用参数；逆解失败（奇异点/不可达）由控制器直接返回 `EXCEPTION`（-5），调用方只需检查返回值。
- **笛卡尔坐标系互转接口**: 新增 `convert_cartesian_coord`（C++ 与 Python），基坐标/工具坐标/用户坐标位姿互转一步完成，不经关节解算。工具坐标系参与时由 SDK 本地经基坐标系枢纽变换，基坐标与用户坐标间由控制器解算。

### 改进

- **示例整合**: `ex_motor_joint_monitor`（C++ 与 Python）合并入 `ex_info_query`，电机转速/扭矩/电流/负载、关节电压/温度等电机与关节监控查询现统一在 `ex_info_query` 中演示，不再单独提供。
- **逆解示例整合**: 移除 `ex_tool_coord_ik` / `ex_user_coord_ik`（C++），多坐标系逆解与正解回验演示统一并入 `ex_coord_transform`（覆盖基坐标/工具坐标/用户坐标三个坐标系，使用 `get_inverse_kinematics` / `get_forward_kinematics`）。
- **AdmittanceParams 默认初值**: 全部字段新增默认初值（M=8/0.5、B=150/2、K=80/3、限幅 0.5mm/5mrad、周期 10ms），默认构造即可直接 `configure`，无需逐项赋值。

### Bug 修复

- **导纳控制器校验失败残留半更新参数**: `AdmittanceController.configure` / `step` 原先边校验边写成员，某轴校验失败时前若干轴的 M/B/K/单步限幅（或速度/位移）已被改写，返回 `PARAM_ERR` 后控制器仍以新旧混合参数继续运行。现改为全部校验通过后一次性提交，失败不改动既有状态。
- **位姿欧拉旋转序统一**: 修复 SDK 本地姿态数学与控制器位姿约定不一致的问题——同组欧拉角构造出的旋转与控制器语义相反，混合姿态下旋转结果错乱（绕单轴旋转不受影响）。涉及本地坐标变换（`quat2rpy` / `rpy2quat` / `rpy2r` / `r2rpy` / `pose2tr` / `tr2pose`）、工具坐标正逆解/位姿矩阵组合、伺服插值（`servo_movel` 姿态插值）及恒力控制的工具系力向量换算。现统一为控制器一致的 `R = Rx·Ry·Rz`（rx/ry/rz 依次绕机体轴 X→Y→Z 旋转），与既有示例（`ex_handeye_calibration`）及控制器端接口同约定。
- **`wait_servo` / 关闭伺服偶发永久阻塞**: 修复后台发送线程与 `wait_servo` / `cancel_servo` / `close_servo_movej` / `close_servo_movel` 之间的通知竞态——空闲/退出标志的写入与唤醒通知之间存在丢失窗口，极端时序下调用方可能永久阻塞。现统一为持锁修改状态后再通知。
- **伺服插值末点精度**: `servo_movej` / `servo_movel` 的运动末点此前由浮点逐点累加得到，存在微小终点残差；现强制末点精确等于目标关节角 / 精确目标位姿。
- **`servo_movej` / `servo_movel` 步长参数规范化**: `servo_movel` 的 `step_size` 传 ≤0 时的回退默认值由 0.72 修正为与接口默认参数一致的 2.0；步长新增有效范围 [0.01, 20] 度/点，超出自动截断（上界避免单点跳变过大，下界避免插值点数计算溢出）。
- **servoJ 插值点 7 元素协议兼容**: 修复 `servo_movej` 传 6 元素目标时插值点按 6 元素下发的问题——伺服协议固定要求 7 元素，长度不足会导致 vector marshaling 错乱并断开 7000 连接。现插值点统一补齐 7 元素（6 元素目标时外部轴保持当前值不动，6 轴机器人行为不变）；`servo_movel` 逆解输出不足 7 位时同样补齐；`set_servoJ_pos` 直传非 7 元素向量不再断连，改为返回 `PARAM_ERR`。

### 接口变更

- **Python 恒力参数/状态六维字段改为 list**: `ConstantForceParams.filter_alpha` / `deadband` / `desired_wrench` 与 `ConstForceStatus.sensor_wrench` / `filtered_wrench` / `desired_wrench` / `target_pose` 由 `VectorDouble` 改为 6 元素 `list`（与 `AdmittanceParams` 的 M/B/K/限幅一致）：读取返回新 list 副本（元素赋值不写回，修改须整体赋值），写入接受任意 6 元素序列（含 tuple），长度不符抛 `TypeError`。
- **导纳控制器接口更名并调整容器类型**: `AdmittanceController` 方法由 PascalCase 统一为 snake_case——`Configure` / `SetDesiredWrench` / `Step` / `Reset` / `GetRelativePose` / `GetControlPeriod` / `CompensatePose` / `ResetMotionState` 改为 `configure` / `set_desired_wrench` / `step` / `reset` / `get_relative_pose` / `get_control_period` / `compensate_pose` / `reset_motion_state`；移除 `GetStiffness`，刚度可经新增的 `get_params` 读取完整参数快照。六维力/力矩与导纳参数（M/B/K/单步限幅）改用定长六元素数组传参（Python 为 6 元素 list），位姿/位姿增量仍为 `std::vector<double>`。Python 侧 `Step` / `GetRelativePose` 由出参改为返回值、`CompensatePose` 改为返回值 + `with_delta` 开关，失败由返回 `Result` 改为抛 `RuntimeError`。既有调用请按新名与新签名调整。
- **恒力控制运行时设定接口的存活判据**: `set_constforce_target_pose` / `set_constforce_desired_wrench` 现仅在后台恒力闭环存活期间接受调用——闭环因传感器断连超时等原因自行停止后返回 `OPERATION_NOT_ALLOWED`（此前可能返回 `SUCCESS`，但设定值已无人接收）。调用方据此可区分「已生效」与「闭环已停止」，需先 `close_constforce` 再重新 `open_constforce`。
- **移除 `recv_message` 通用消息回调接口**: 该接口不再对外暴露。需接收控制器推送状态的用户请改用 `robot_state_callback` + `get_robot_state` 流式订阅；7000 端口同步取值场景可使用 `get_current_joint_angle` / `get_current_cartesian_position`。
- **`servo_movej` / `servo_movel` 流式队列重构**: 后台发送由"整批插补点入队后逐批发送"简化为"逐点流式队列"。新目标即时接管——清空未发送旧点并从最后发送点无缝衔接，高频连续下发不再出现批次间停顿与目标回跳；参数校验通过即接管，其后的位置查询/逆解失败时旧运动已让位。`servo_movel` 逆解逐点边解算边入队，逆解中途失败时已入队部分继续执行到该点为止。`wait_servo` / `cancel_servo` / `servo_busy` 用法不变。
- **`servo_movej` / `servo_movel` 坐标系支持窄化**: `servo_movej` 移除 `coord` 参数，仅支持关节角输入（原先的 BASE 逆解模式移除）；`servo_movel` 不再支持关节角输入（原 FK 模式移除），`coord` 扩展支持 `Coord::TOOL` 工具坐标系与 `Coord::USER` 用户坐标系（默认仍为 `Coord::BASE`；TOOL/USER 于接管时刻一次性换算到基坐标系解算，避免流式下发期间坐标系重锚定漂移）。原经 `servo_movej` 笛卡尔输入的运动请改用 `servo_movel`，原经 `servo_movel` 关节角输入的运动请先自行逆解或改用 `servo_movej` 关节角目标。
- **`servo_movej` / `servo_movel` 移除 `socket_servo` 参数**: 现只需传入 6001 控制端口 socket（用于查询当前位姿/逆解）。7000 伺服 socket 由 `open_servo_movej` / `open_servo_movel` 开启跟踪模式时登记，后台插值线程固定使用该连接发送 servoJ 数据流（servoJ 会话绑定 open 时的连接，中途传入其他 socket 必然下发失败，故接口不再接收）。升级后调用处删去原第二个 socket 实参即可，其余用法不变。
- **`DragParam` 字段与控制器协议对齐**: `drag_damper`（阻尼系数）更名为 `drag_sensor_coeff`（传感器灵敏系数）、移除 `drag_mass`（质量系数）——与控制器拖动示教参数协议字段一致。此前 `drag_damper` 经同偏移映射实际读写的是控制器 `drag_sensor_coeff` 槽位，`drag_mass` 在控制器协议中无对应字段（写入无效，读取为未定义值）。使用这两个字段的代码请改用 `drag_sensor_coeff`。
- **恒力控制接口自洽**: `open_constforce` 不再接收 `AdmittanceController` 实例——导纳参数（`AdmittanceParams`）与期望力 `desired_wrench` 并入 `ConstantForceParams`，SDK 内部构造导纳控制器，无需再单独 `configure` / `set_desired_wrench` / 管理对象生命周期；同时移除 `force_control_axis` 字段（力控轴由导纳 `stiffness=0` 表达），`sv_pct` / `sa_pct` / `sj_pct` 合并为 `servo` 字段（新结构 `ServoLimits`，含 `v` / `a` / `j`）。传感器读取默认内置：`sensor_callback` 可省略，恒力直接经控制连接读取控制器端六维力（去皮分量）；外置数据源仍可传自定义回调——回调类型改为 `std::function`（闭包捕获数据源对象），`sensor_user_data` 透传参数删除。Python 侧同步新增 `ServoLimits` 类、移除 `sensor_user_data` 形参。
- **`open_constforce` 不再检测 servo_movej/movel 异步模式**: 恒力控制与 `servo_movej` / `servo_movel` 异步模式均独占 7000 端口的 servoJ 会话，两者不能同时使用，但 SDK 不再代为检测——异步模式运行中调用 `open_constforce` 不再返回 `OPERATION_NOT_ALLOWED`。互斥改由调用方保证：先 `close_servo_movej` / `close_servo_movel` 再开启恒力；恒力运行中亦不得开启异步伺服（需先 `close_constforce`）。违反将导致 7000 端口上两路 servoJ 数据流互相冲突。

## [3.0.2] - 2026-08-31

### 依赖版本
- **对应控制器版本**: 24.10.0-20260828155502

### 新增功能

- **魔法数字接口全面枚举化**: 新增 `Coord`（坐标系）、`RobotMode`（示教/远程/运行）、`ServoState`（停止/就绪/报警/运行）、`RunState`（停止/暂停/运行）、`TeachType`（点动/拖拽）、`DragMode`（无/3D鼠标/力矩/位置）、`CalibrationType`（2/6/7/12/15/20/21 点标定）、`VisionCalculateType`（眼在手内/外）、`IoResetType`（远程IO复位/切模式停止/程序报错）、`IoLevel`（关/开）、`RobotType`（机器人类型）共 11 个语义枚举。`set_servo_state` / `get_servo_state` / `set_current_mode` / `get_current_mode` / `get_robot_running_state` / `set_teach_type` / `get_teach_type` / `set_darg_mode` / `set_digital_output` / `get_IO_reset_function` / `get_current_position` / `get_current_coord` / `set_current_coord` / `get_target_coord_pos_value` / `get_origin_coord_to_target_coord` / `get_robot_type` / `tool_hand_2_or_20_point_calibrate` 系列 / `vision_hand_eye_calibration_calculation` 新增枚举重载，C++ 与 Python 均可直接传枚举（如 `ServoState::READY`、`Coord::BASE`）；原 int 传参版本保留但标记弃用。
- **接口弃用机制**: 新增 `TL_DEPRECATED` 标注，弃用接口在 C++ 编译时产生警告、Python 类型存根标注 `@deprecated`（IDE 悬浮提示可见）。`queue_motion_stop` 已标记弃用，建议改用 `queue_motion_stop_not_power_off`。
- **日志控制**: 新增 `LogLevel` 枚举与 `set_log_level` 接口（C++ 与 Python），可调整 SDK 日志输出级别。
- **恒力驻留控制（实验性）**: 新增 `open_constforce` / `close_constforce` / `set_constforce_target_pose` / `get_constforce_status`，后台闭环运行恒力伺服控制，支持运行时实时更新目标位姿、查询当前接触力、传感器断连超时自动停止；`ConstantForceParams` 支持显式指定力控轴。
- **伺服插值封装（实验性）**: 新增 `servo_movej` / `servo_movel`（250Hz 插值，`Coord` 枚举传参）及 `open_servo_movej` / `close_servo_movej` / `open_servo_movel` / `close_servo_movel` / `wait_servo` / `cancel_servo` / `servo_busy`，参数结构体 `ServoMovePara` / `ServoPointMovePara`。
- **协议夹爪控制**: 新增 `set_clamp_param` / `get_clamp_param` / `clamp_claim`（夹紧）/ `clamp_claim_release`（松开）/ `clamp_continuous_clamping`（持续夹紧）/ `get_clamp_status`，结构体 `ClampParam` / `ClampStatus`。
- **灵巧手控制**: 新增 `set_dexterous_hands_param` / `get_dexterous_hands_param` / `set_dexterous_hands_force_threshold`（按指设阈），结构体 `DexterousHandsParam` / `ForceThreshold`；新增 `set_gesture_serial_number` / `get_gesture_serial` / `set_action_serial_number` / `get_action_serial` 手势与动作序列控制。
- **拖拽力矩参数**: 新增 `get_drag_param` / `set_drag_param`（10 字段完整结构体 `DragTorqueParam`）。
- **干涉区判断**: 新增 `get_pos_trigger_interfer` / `get_tool_trigger_interfer`。
- **本地坐标变换**: 新增 `quat2rpy` / `rpy2quat` / `rpy2r` / `r2rpy` / `r2tr` / `tr2r` / `pose2tr` / `tr2pose`（C++ 与 Python），纯本地数学计算、无需连接控制器。四元数 4 元素 `[w, x, y, z]`（w 首位且 rpy2quat 保证 w ≥ 0）、欧拉角 3 元素弧度制、旋转序 XYZ 外旋、矩阵行主序，与控制器端接口协议形状一致，便于对照验证。
- **用户坐标参数结构体**: 新增 `UserCoordParam`（`position[6]` 位姿、类型/联动等完整字段），`set_user_coordinate_data` / `get_user_coord_para` 新增该结构体重载，Python 可直接读写；原 `vector<double>` 重载标记弃用。
- **作业扩展**: 新增 `job_insert_moveS`（向作业文件插入 moveS 样条指令）。
- **Python 类型存根**: 自动生成含中文注释的 `.pyi` 存根（取自头文件接口说明），IDE 悬浮提示可显示各接口中文说明。
- **示例程序全面重写**: 全部示例重写为 `ex_*` 系列，C++ 与 Python 示例大多成对提供（少量示例单侧提供），新增协议夹爪（`ex_claw`）、灵巧手（`ex_dexterous_hands`）、恒力驻留（`ex_constant_force`）、周期同步速度/扭矩（`ex_servo_csv` / `ex_servo_cst`）、干涉区判断（`ex_interfer`）、碰撞检测与清错恢复（`ex_collision_detect`）、工具坐标系逆解（`ex_tool_coord_ik`）、用户坐标逆解（`ex_user_coord_ik`）、手眼标定与验证（`ex_handeye_calibration` / `ex_handeye_verify`）、因时电爪（`ex_inspire_claw`）等示例；全部示例支持 `-ip <地址>` 命令行参数指定控制器 IP（默认 `192.168.1.13`），Python 示例支持 Linux ARM64。

### 接口变更

- **C 语言 API 整体移除**: 全部 C 接口头文件不再提供，SDK 仅保留 C++ 与 Python 两种接入方式。
- **工艺与扩展接口移除**: 焊接（`weld_set_enable` / `weld_set_feed_wire` / `weld_set_supply_gas`）、码垛、激光切割、传送带跟踪、视觉工艺、轨迹工艺、双臂、VFD 变频器控制等工艺包接口不再对外提供。
- **远程 IO 功能接口移除**: `get_remote_function` / `set_remote_function` 不再对外提供。
- **信息查询接口收敛**: `get_axis_position` / `get_axis_sum` / `get_current_extra_position` / `get_current_positon_and_extra_position` / `get_independent_axis_param` / `get_robot_configuration` 不再对外提供。
- **`Sensor6DData.torqueConvertData` 移除**: 该字段为控制器端占位数据、无实际含义。
- **`MoveCmd.coord` 类型改为 `Coord` 枚举**: 由 `int` 改为 `Coord::JOINT` / `Coord::BASE` / `Coord::TOOL` / `Coord::USER`（默认 `Coord::JOINT`）；Python 中 int 赋值仍兼容（绑定层自动转换），读回为枚举。
- **`RobotDHParam` 字段重构**: 由 L1~L20 等非标字段改为标准 DH 参数（`alpha` / `a` / `theta` / `d` 双精度数组 + `eulerAngle` / `mountingAngle`），与控制器协议结构体对齐；`get_robot_dh_param` 接口签名不变。C++ 中 `dh.L1` 对应改为 `dh.alpha[0]`，Python 中 `dh.alpha` 返回 `VectorDouble`（可用 `list()` 转列表）。
- **碰撞检测参数接口调整**: 新增 `get_collision` / `set_collision`（`CollisionSafeParam` 参数，逐轴设置碰撞检测系数 `safe_coeff` 与伺服执行响应时间 `servo_execution_delay`）；原 `get_collision_detection_param`（`CollisionPara`）保留。字段对应：`collisionDetection_run` → `safe_coeff`，`position_delay_time_ms_value` → `servo_execution_delay`。
- **`get_library_version` 返回格式**: 改为同时包含 SDK 版本与 Base 版本，格式 `"<SDK版本>(Base:<Base版本>)"`。
- **Python `get_origin_coord_to_target_coord` 返回值统一**: 由 `(ret, convert_state)` 元组改为单值 `Result`，参数统一为 7 元素标准格式；新增不带 `convert_state` 的简化重载，逆解失败统一映射 `PARAM_ERR`。需区分"转换成功但逆解失败"时 C++ 仍可使用带 `convert_state` 出参的重载。
- **实验性接口标注**: 恒力驻留与伺服插值系列接口在头文件与 Python 文档中标注为实验性，接口与行为可能随版本调整，生产环境使用前请充分验证。

### Bug 修复

- **`get_current_position`**: 笛卡尔坐标（基坐标系/工具/用户）返回的姿态角 `[RX, RY, RZ]` 统一为弧度制，与运动指令的弧度契约一致（伺服插值、逆解、手眼标定等上层调用均按弧度消费）；关节坐标保持度制不变。
- **`get_robot_state`**: 修复查询配置（通道/模式/位置等）未正确下发控制器的问题。
- **Modbus 读取接口**: 控制器返回空数据（从站未连接/无响应）时不再抛异常导致程序崩溃，改为返回 `EXCEPTION` 错误码并清空输出数据。
- **`modbus_set_master_parameter`**: 修复传入 TCP/RTU 参数时的内存损坏（双重释放）问题，`type` / `startAddress` 字段可正确传递。
- **`open_servoJ`**: `vmax` / `amax` / `jmax` 长度非 7 时返回 `PARAM_ERR`，不再直接下发导致控制器协议解析错乱、断开 7000 连接。
- **错误/警告回调**: 修复注册 `set_receive_error_or_warnning_message_callback` 回调后 Python 程序退出时崩溃（Fatal Python error）与泄漏误报。
- **Windows Python 逆解**: 修复 Windows 平台逆解功能异常。
- **Linux ARM64 Python 绑定**: 修正扩展模块平台标签，ARM64 设备可直接导入。

### 改进

- **Python 绑定自包含部署**: Python 绑定重构后扩展模块自包含，运行时无需 `libtl_host.so` / `tl_host.dll`，部署只需拷贝 `python/` 目录（Linux）或扩展模块文件（Windows），Windows 无需 `os.add_dll_directory()` 手动添加 DLL 搜索路径。
- **上电时序**: 优化上电时序，示例程序提供更健壮的实现。

---

## V20260629

**SDK 版本**: 2.0.4

### API 新增

#### 通用接口（`tl_interface.h` / `tl_c_interface.h`）

| 函数 | 说明 |
|---|---|
| `set_connect_timeout_seconds` / `_c` | 设置连接超时时间，超时后直接返回错误 |
| `get_full_solution` | 获取运动学完整解 |
| `get_end_tool_state_gi` / `_c` | 获取末端工具状态（通用接口） |
| `set_end_tool_state_gi` / `_c` | 设置末端工具状态（通用接口） |
| `get_independent_axis_pv_and_pp_mode_max_vel` / `_c` | 获取独立轴 PV/PP 模式最大速度 |
| `set_independent_axis_pv_and_pp_mode_max_vel` / `_c` | 设置独立轴 PV/PP 模式最大速度 |

#### 力传感器 — 作业指令（`tl_job_operate.h`）

| 函数 | 说明 |
|---|---|
| `job_insert_force_collision_off` / `_robot` | 插入关闭力碰撞检测指令 |
| `job_insert_force_collision_on` / `_robot` | 插入开启力碰撞检测指令 |
| `job_insert_force_payload_add` / `_robot` | 插入添加力负载指令 |
| `job_insert_force_payload_remove` / `_robot` | 插入移除力负载指令 |
| `job_insert_force_threshold_set` / `_robot` | 插入设置力阈值指令 |
| `job_insert_axis_motion_speed_limit` / `_robot` | 插入轴运动速度限制指令 |

#### 力传感器 — 队列运动（`tl_queue_operate.h`）

| 函数 | 说明 |
|---|---|
| `queue_motion_push_back_force_collision_off` / `_robot` | 队列插入关闭力碰撞检测 |
| `queue_motion_push_back_force_collision_on` / `_robot` | 队列插入开启力碰撞检测 |
| `queue_motion_push_back_force_payload_add` / `_robot` | 队列插入添加力负载 |
| `queue_motion_push_back_force_payload_remove` / `_robot` | 队列插入移除力负载 |
| `queue_motion_push_back_force_threshold_set` / `_robot` | 队列插入设置力阈值 |
| `queue_motion_push_back_axis_motion_speed_limit` / `_robot` | 队列插入轴速度限制 |

#### 队列运动扩展（`tl_queue_operate.h`）

| 函数 | 说明 |
|---|---|
| `queue_motion_push_back_moveC_extra` / `_robot` | 队列插入圆弧辅助点运动 |

### API 参数变更

| 函数 | 变更 |
|---|---|
| `get_origin_coord_to_target_coord` / `_robot` | 新增出参 `bool& convert_state`，指示坐标转换是否成功 |

### 新增结构体

| 结构体 | 头文件 | 说明 |
|---|---|---|
| `AxisSpeedLimit` | `tl_define.h` | 轴运动速度限制参数 |
| `InverseKinParameter` | `tl_interface_parameter.h` | 逆解参数 |

### 平台支持扩展

| 平台 | V20260529 | V20260629 |
|---|---|---|
| Linux x86_64 | ✅ `lib/x86/` | ✅ `lib/linux/x86/`（目录重组） |
| Linux ARM64 | ✅ `lib/arm64/` | ✅ `lib/linux/arm64/`（目录重组） |
| **Windows x86_64** | ❌ 不支持 | ✅ 新增 |

### 目录结构调整

库目录按 `lib/{系统}/{架构}/` 标准化组织：

| 旧路径 | 新路径 |
|---|---|
| `lib/x86/_tl_host.so` | `lib/linux/x86/libtl_host.so` |
| `lib/x86/tl_interface.py` | `lib/linux/x86/python/tl_interface.py` |
| `lib/arm64/*` | `lib/linux/arm64/` + `python/` 子目录 |
| — | `lib/windows/tl_host.dll`（新增） |
| — | `lib/windows/python/tl_host.pyd`（新增） |

### Python 绑定

- Python 绑定文件统一移至 `<platform>/python/` 子目录
- Windows 新增扩展模块
- 明确 Python 3.10 版本要求

### 文档

- `README.md`：目录结构、编译路径、Python 版本要求更新
- `AGENTS.md`：目录结构、编译路径、Python 绑定说明更新
- `CHANGELOG.md`：新增

---

## V20260529

初始版本，SDK v2.0.4。

- Linux x86_64 + ARM64 支持
- C/C++ API（运动控制、IO、作业管理、Modbus、伺服跟踪、队列运动、力传感器数据读取等）
- Python 绑定
