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
