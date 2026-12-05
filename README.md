# 天链机器人开发包（TL Robot DevKit）

四川天链机器人（TL）TCB 系列协作机械臂的**二次开发资源仓库**：上位机 SDK（C++ / Python）、
接口文档、示例程序，以及面向 AI 助手的**技能包（SKILL）**。

| 项目 | 说明 |
|---|---|
| 编程语言 | C++（**C++17**，GCC 11+ / MSVC）· Python（3.10） |
| 操作系统 | Linux x86_64 / Linux ARM64 / Windows x64 |
| SDK 版本 | **V3.2.0**（2026-11-23） |
| 对应控制器版本 | **24.10.0-20261112150423** |
| 接口库 | `libtl_host.so` / `tl_host.dll` + `tl_host.lib` / Python 绑定 `_tl_host` + `tl_interface.py` |
| 接口规模 | 16 个头文件、264 个 `TL_API` 导出接口、Python 侧 237 个函数 |
| 示例程序 | C++ 35 个 · Python 31 个 |
| ROS2 | **V3.2.0 已收录**（14 款机型；技能流程待 v0.2） |

> 本仓库覆盖**上位机 SDK 通道**与 **ROS2 V3.2.0 源码**。
> 不包含 JSON 协议、控制器固件、示教器、主站库、HAL——当前没有可公开的交付物。

## 仓库目录

| 目录 | 内容 | 状态 |
|---|---|---|
| `00-总览/` | 导览、版本对照表、机型总表、更新日志 | ✅ |
| `01-上位机/` | SDK V3.2.0：头文件、三平台库、文档、示例 | ✅ 当前版本 |
| `02-ROS2/` | ROS2 功能包 V3.2.0（10 个包，14 款机型） | ✅ 源码已收录 |
| `03-SKILL技能包/` | 面向 AI 助手的技能包（`tl-robot-dev/`）+ 分发物料 | ✅ |
| `.agents/skills/tl-robot-dev/` | 技能本体「零安装位」（与 `03-SKILL技能包/tl-robot-dev/` **同源同内容**） | ✅ |

版本目录统一为四段式：`01-头文件` → `02-库文件` → `03-文档` → `04-示例`。

## 快速开始

### C++

```bash
cd "01-上位机/v3.2.0（当前）/04-示例/cpp"
cmake --preset linux-native      # Windows: windows-x86
cmake --build --preset linux-native
./build/linux-native/ex_connect <控制器IP>    # 默认 192.168.1.13
```

编译接入只需两步：`-I<...>/01-头文件/include` 与链接 `-L<...>/02-库文件/linux-x86 -ltl_host`。
Linux 构建产物已嵌入 RPATH；Windows 需把 `tl_host.dll` 放在可执行文件同目录或加入 `PATH`。

### Python

```python
import sys
sys.path.append(r"<...>/02-库文件/linux-x86/python")   # 按平台选择 windows / linux-x86 / linux-arm64
import tl_interface as tl

sock = tl.connect_robot("192.168.1.13", "6001")
print(tl.get_library_version())          # V3.2.0-0-g99a5905-20261124(Base:2.0.4-20261120-1089a34)
tl.disconnect_robot(sock)
```

Python 绑定是**自包含单模块**（`_tl_host`），不需要额外加载 `libtl_host.so`；但解释器必须是 **3.10**
（扩展模块标签为 `cpython-310`）。

## 克隆与体积

仓库约 **250 MB**（主要是 ROS2 的 mesh 与三平台 SDK 库）。只想要部分内容时：

```bash
# 只要最新一次提交
git clone --depth 1 <仓库地址> tl_robot_devkit

# 只取上位机 SDK + 技能包（不拉 ROS2 的 mesh）
git clone --depth 1 --filter=blob:none --sparse <仓库地址> tl_robot_devkit
cd tl_robot_devkit
git sparse-checkout set 00-总览 01-上位机 03-SKILL技能包 .agents
```

> 稀疏检出后 `02-ROS2/` 不存在，`selfcheck.sh` 会提示“无 02-ROS2/V*”（属预期，不报错）。
> 只要技能包本身时，可直接用 `03-SKILL技能包/tl-robot-dev.tar.gz` 或单文件版。

## 用 AI 助手开发

- 技能本体：`03-SKILL技能包/tl-robot-dev/`（`SKILL.md` + `references/` + `scripts/` + `assets/`）
- 零安装：clone 后由 Cursor / Kilo Code / OpenHands / CodeBuddy 等自动识别 `.agents/skills/tl-robot-dev/`
- 不支持技能的平台：把 `03-SKILL技能包/AGENTS.md` 复制到自己项目根目录
- 取包与校验：`03-SKILL技能包/安装与取包.md`、`文件清单与校验值.md`

## 注意事项

- **V3.2.0 与旧版 NRC SDK（2.x）不可混用**：两代 API 命名（`tl_*` vs `nrc_*`）、Python 绑定
  （nanobind vs SWIG）、返回值形态都不同。本 devkit **不收录旧版**；识别方法见
  `03-SKILL技能包/tl-robot-dev/references/version-triage.md`。
- **运动指令必须在示教模式（mode 0）下执行**；`robot_movej` / `robot_movel` 是非阻塞的，需自行等到位。
- **上电分两步**（`set_servo_state(1)` → 500ms → `set_servo_poweron`），上电或切模式后建议等 **2s**
  再发运动指令。
- **端口分工**：6001 = 指令/状态；7000 = 伺服高频。7000 上 servoJ / CSV / CST / 伺服插值 / 恒力
  五组**互斥**，同一时刻只能开一组。
- 安全：CST（力矩透传）、`servo_movej`/`servo_movel`（实验性）、恒力控制属高危/实验性接口，
  真机前必须接急停并在仿真验证。

技术支持：0816-2120022 · TLIBOT@163.com · <https://www.tlibot.com>
