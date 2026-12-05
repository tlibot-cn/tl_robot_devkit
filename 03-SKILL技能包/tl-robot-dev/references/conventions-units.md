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
