# Ubuntu 验证清单（上位机 SDK V3.2.0）

> 与 Windows 那轮配套。Windows 侧已实测（2026-12-05）：三级自检全 PASS、34 个 C++ 示例 0 error、中文路径可被 MSVC 正常接受。
> **Ubuntu 侧也已实测（2026-12-05）：6 步全 PASS，35 个 C++ 示例 0 error。**
> 本清单只覆盖 **Linux 侧尚未验证的分支**；ARM64 需真机或交叉工具链，单列在文末。
> 脚本用法见 [`tl-robot-dev/scripts/README.md`](tl-robot-dev/scripts/README.md)，包完整性见 [`文件清单与校验值.md`](文件清单与校验值.md)。

## 0. 前置条件

| 项 | 要求 | 检查命令 |
|---|---|---|
| 系统 | Ubuntu 22.04 / 24.04，glibc ≥ 2.35 | `ldd --version \| head -1` |
| Python | **3.10**（绑定只编 `cpython-310`）；3.8+ 可跑文本类检查 | `python3.10 -V` |
| C++ | g++ 11+、cmake 3.16+ | `g++ --version \| head -1`、`cmake --version \| head -1` |
| 目录 | devkit 根（含 `01-上位机/`），命令都在根目录执行 | `ls "01-上位机/v3.2.0（当前）"` |

## 第一轮（约 5 分钟，最能出结论）

| # | 步骤 | 命令 | 通过判据 |
|---|---|---|---|
| 1 | 环境 | `python3.10 -V; ldd --version \| head -1` | 3.10.x；glibc ≥ 2.35 |
| 2 | 技能包自检 | `bash 03-SKILL技能包/tl-robot-dev/scripts/selfcheck.sh --root .` | 6 项全 PASS、exit 0；非 3.10 时会先打一条 `[WARN]`，属正常 |
| 3 | 三级自检 | `bash 03-SKILL技能包/tl-robot-dev/scripts/check_build_linux.sh --root .` | L1/L2/L3 全 PASS；L3 显示 `connect_robot -> -1` |
| 4 | 探针 | `python3.10 03-SKILL技能包/tl-robot-dev/scripts/probe_api.py --root .` | 版本 `V3.2.0-…`、**21 个函数齐全** |
| 5 | C++ 示例（全量） | `cd "01-上位机/v3.2.0（当前）/04-示例/cpp" && cmake --preset linux-native && cmake --build --preset linux-native -j4` | **34 个可执行文件**、0 error（与 Windows 对齐） |
| 6 | Python 示例 | `cd "../py" && python3.10 ex_connect.py` | 打印 SDK 版本后连不上；**不应** `ModuleNotFoundError` |

> 第 5、6 步会生成 `04-示例/cpp/build/`，验完请删掉，否则会污染交付目录。

## 重点怀疑点（Windows 上测不出来）

1. **Python 示例的 Linux 分支**：本轮把 31 个示例的 `sys.path` 从 `lib/linux/x86` 改成了 `02-库文件/linux-x86`（ARM64 同理，且目录名由 `linux/arm64` 改为 `linux-arm64`）。Windows 只验证了 `windows` 分支 —— 第 6 步就是验这个。
2. **CMake 双布局探测的 Linux 分支**：`lib/linux/x86` → `02-库文件/linux-x86` 的候选顺序、以及 RPATH 是否仍指向正确目录。
   验法：`ldd build/linux-native/ex_connect | grep tl_host`。
   **预期是 `$ORIGIN` + 构建时复制**（分发包模式设计如此），不必指向 `02-库文件`；
   要核对的是“复制过来的库与发行库是否同一份”（比 SHA256）。
3. **`selfcheck.sh` 的 Python 探测**：Windows 走 `py -3.10` 分支；Linux 要走 `python3.10`。若机器只有 3.12，应打 `[WARN]` 并继续（**不应**失败）。
4. **文档里新的 Linux 编译命令**：带引号 + 中文路径（`g++ -I"01-头文件/include" "02-库文件/linux-x86/libtl_host.so"`），确认 shell 解析无误。
5. **`set_connect_timeout_seconds` 是否也崩**：Windows 上"设超时 + 连接失败"会原生崩溃（`0xC0000005`，退出码 `-1073741819`）。Linux 未测；若 Linux 正常返回 `-1`，需在 `tl-robot-dev/references/pitfalls.md` 的实测记录里注明"仅 Windows"。

## 结果记录（跑完填这里）

| # | 步骤 | 结果 | 备注 |
|---|---|---|---|
| 1 | 环境 | **PASS** | Python 3.10.12；glibc 2.35；g++ 11.4.0；cmake 3.22.1 |
| 2 | 技能包自检 | **PASS** | 6/6、exit 0。首次跑因**本地索引过期**报 1 项失败，重建索引后全绿（见下方“发现”） |
| 3 | 三级自检 | **PASS** | L1 全示例语法、L2 绑定+C++ 编译链接、L3 `connect_robot -> -1`（0.0s） |
| 4 | 探针 | **PASS** | `V3.2.0-0-g99a5905-20261124(Base:2.0.4-…)`；21 个函数齐全 |
| 5 | C++ 示例 | **PASS** | 0 error；**35** 个可执行文件（比 Windows 多 1，见下方“发现”） |
| 6 | Python 示例 | **PASS** | 打印 SDK 版本后连接失败，exit=255（即 -1）；**无** `ModuleNotFoundError` |

## 发现（Ubuntu 轮）

1. **本地索引过期会让 selfcheck 报 1 项失败**（首次运行即遇到）。
   索引在 `.tl-devkit` 下（不入库、属本机缓存），重建后全绿：`gen_doc_index.py --build`。
   已把该检查在 `selfcheck.sh` 中改为**只告警、不计失败**；直接调 `--check-stale` 仍返回非 0。
2. **C++ 可执行数 35 vs 34**：Linux 装有 SDL2，多编译 `ex_teleop_f710_servoj`；
   Windows 未装 SDL2 时 CMake 会打“SDL2 未找到，跳过遥操作示例”。属依赖差异，非缺陷。
3. **RPATH 实测**：`ldd` 指向 `build/linux-native/libtl_host.so`，这是分发包模式的**设计行为**
   （`BUILD_RPATH "$ORIGIN"` + POST_BUILD 复制）；该副本与 `02-库文件/linux-x86/libtl_host.so`
   的 **SHA256 完全一致**（`814282fe…`），所以移动可执行文件时要带上同目录的 `.so`。
4. **`set_connect_timeout_seconds` + 连接失败**：Ubuntu 正常返回 `-1`（exit 0）；
   Windows 原生崩溃 `0xC0000005`。已记入 `references/pitfalls.md` #25。

## 与 Windows 轮的对照

| 项 | Windows（已实测 2026-12-05） | Ubuntu（已实测 2026-12-05） |
|---|---|---|
| 三级自检 | PASS（L2 含 C++ 编译链接） | **PASS** |
| C++ 示例全量 | 34 个 / 0 error（约 15s） | **35 个 / 0 error**（多 `ex_teleop_f710_servoj`，因 Linux 有 SDL2） |
| 中文/全角括号路径 | MSVC 19.44 正常接受 | **GCC 11.4 正常**（编译/链接/运行均通） |
| 设超时后连接失败 | 原生崩溃 `0xC0000005` | **正常返回 -1**（exit 0），属平台差异 |

## ARM64（需真机或交叉工具链，本轮不做）

```bash
sudo apt install gcc-aarch64-linux-gnu g++-aarch64-linux-gnu
cd "01-上位机/v3.2.0（当前）/04-示例/cpp"
cmake --preset linux-arm64
cmake --build --preset linux-arm64 -j4
```

判据：能编译通过（`sysroot` 齐备时）；运行需在 ARM64 目标机上另测。

## 发现问题怎么记

```bash
python3.10 03-SKILL技能包/tl-robot-dev/scripts/log_issue.py --root . \
  --type doc-and-reality --where "路径/文件" \
  --expect "期望" --actual "实际" --version "V3.2.0" --os "Ubuntu 22.04"
```

写进 `.tl-devkit/问题台账.md`（本地、不外发、自动脱敏）。
