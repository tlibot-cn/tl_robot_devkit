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
| ROS2 | V3（**未纳入**，URDF 变更中） |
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
5. 更新 `00-总览/版本对照表.txt` 与 `references/pitfalls.md` 的日期
