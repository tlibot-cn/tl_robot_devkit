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
