# _维护 —— 本仓库内部工具（不随技能包分发）

这里的文件只在 devkit 仓库里用，**不会**进入 `tl-robot-dev/`，也不在客户拿到的技能包里。

## gen_manifest.py

生成并核对技能包的分发物料。

```bash
python3 gen_manifest.py --check   # 核对：清单 ↔ 磁盘 ↔ 零安装位
python3 gen_manifest.py --pack    # 重新生成 清单/单文件版/tar.gz，并核对
python3 gen_manifest.py --sync    # 把 tl-robot-dev/ 同步到 .agents/skills/
```

改动技能文件后的标准动作：

```bash
python3 gen_manifest.py --sync --pack
python3 ../tl-robot-dev/scripts/gen_doc_index.py --build   # 索引要最后建，否则会被判过期
```

> `--pack` 会重写单文件版，而单文件版本身也在索引范围内；所以**索引必须最后重建**，
> 否则 `selfcheck` 的"索引过期检查"会失败（这是预期行为，不是 bug）。

## bump_version.py

一条命令升级版本号，避免手改漏改。

```bash
python3 bump_version.py --skill 0.1.5 --devkit 0.2.3 --date 2026-12-05
python3 bump_version.py --skill 0.1.5 --dry-run    # 只看会改哪几处
```

- 只改 5 处固定位置；任一匹配不到或匹配到多次就**中止**（不批量替换）
- 加 `--pack` 会顺带同步零安装位、重生成物料并重建索引
- **更新日志章节仍需人工写**（脚本不生成内容）

## run_evals.py + evals/cases.json

金标准问答集。自动部分只校验"文件存在 + 关键字符串还在"，
用来防止改写或删除时把事实弄丢；**回答质量**由 `manual_points` 人工核对。

```bash
python3 run_evals.py            # 自动校验 + 打印人工核对清单
python3 run_evals.py --list     # 只看题目
python3 run_evals.py --verbose  # 逐条 PASS
```

新增用例时：

1. 在 `evals/cases.json` 加一条，`auto` 里写「文件 + 必须出现的关键词」
2. 关键词要选**不会自然消失**的（接口名、端口号、固定结论），不要选整句
3. 反向题（应当拒绝的提问）加 `"expect_refusal": true`

## 与 selfcheck 的关系

`03-SKILL技能包/tl-robot-dev/scripts/selfcheck.sh` 会自动调用：

- `gen_manifest.py --check`（若存在）
- `run_evals.py`（若存在）
- 以及版本核对、文档一致性、坏链、索引过期检查

CI 里也是跑这个脚本（见 `.github/workflows/selfcheck.yml`）。

## CI 流水线（4 条）

| job | runner | 做什么 | 失败含义 |
| --- | --- | --- | --- |
| `text-checks` | ubuntu-22.04 | 脚本语法 + `selfcheck.sh` + 金标准问答 | 文本/版本/清单/坏链不一致 |
| `build-linux` | ubuntu-22.04 | 三级自检 → 全量编译示例 → 产物 ≥34 + `ldd` 校验 | 示例代码或链接/RPATH 坏了 |
| `build-windows` | windows-2022 | 三级自检（跑 ps1）→ MSVC 全量编译 → `.exe` ≥34 | ps1/codepage/中文路径或 MSVC 编译问题 |
| `build-arm64` | ubuntu-22.04 | 装交叉工具链 → `linux-arm64` preset 全量交叉编译 → `file` 校验 aarch64 | 交叉编译（工具链/架构相关代码）问题 |

不覆盖：控制器上电与运动、ROS2 实车联调、Agent 平台上的技能发现（这三类必须人工）。
可手动触发：仓库 Actions 页面选 `selfcheck` → `Run workflow`。
