#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""维护脚本：生成《文件清单与校验值》与《单文件版》，核对零安装位，可选打包。

用法：
  python3 gen_manifest.py --check     # 只核对（清单/零安装位）
  python3 gen_manifest.py --pack      # 重新生成清单+单文件+tar.gz 并核对
  python3 gen_manifest.py --sync      # 把规范目录同步到零安装位

约定：
- 规范路径：03-SKILL技能包/tl-robot-dev/
- 零安装位：.agents/skills/tl-robot-dev/（必须与规范路径逐文件一致）
"""

import argparse
import hashlib
import io
import os
import re
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)                    # 03-SKILL技能包
ROOT = os.path.dirname(PKG)                    # devkit 根
SKILL = os.path.join(PKG, "tl-robot-dev")
ZERO = os.path.join(ROOT, ".agents", "skills", "tl-robot-dev")
MANIFEST = os.path.join(PKG, "文件清单与校验值.md")
SINGLE = os.path.join(PKG, "tl-robot-dev-单文件版.md")
TARBALL = os.path.join(PKG, "tl-robot-dev.tar.gz")

PURPOSE = {
    "SKILL.md": "技能主文件：九步流程、排障入口、返回码、硬约束速查（先读这个）",
    "references/version-triage.md": "版本/代际判别与兼容矩阵（开工第一站）",
    "references/doc-map.md": "资料地图：每类资料在哪、权威顺序（随发版更新）",
    "references/knowledge-routing.md": "问题 → 去哪查",
    "references/pitfalls.md": "A 动作清单 + B 坑位速查（每条带出处）",
    "references/verify-playbook.md": "三级验证 + 真机两档 + 探针优先",
    "references/conventions-units.md": "单位/坐标系/模式/向量长度/返回值形态",
    "references/feedback.md": "问题台账 SOP（本地留档、脱敏白名单、模板）",
    "scripts/README.md": "脚本用法",
    "scripts/check_build_linux.sh": "三级自检（Linux）",
    "scripts/check_build_windows.ps1": "三级自检（Windows）",
    "scripts/probe_api.py": "探针：符号/类型/返回值形态 + 可选只读档",
    "scripts/check_docs_consistency.py": "头文件↔pyi↔手册 一致性 / 基线对比",
    "scripts/gen_doc_index.py": "本地文档索引与检索",
    "scripts/check_versions.py": "版本三方核对（含 ROS2）",
    "scripts/check_links.py": "Markdown 坏链检查",
    "scripts/selfcheck.sh": "一键自检（清单/版本/一致性/坏链）",
    "scripts/log_issue.py": "本地问题台账（脱敏、不联网）",
    "scripts/baseline.json": "一致性检查基线（自动生成，勿手改）",
    "assets/py_minimal/main.py": "最小 Python 工程模板",
    "assets/cmake_minimal/CMakeLists.txt": "最小 C++ 工程 CMake 模板",
    "assets/cmake_minimal/main.cpp": "最小 C++ 示例（只读）",
}


def list_files(base):
    out = []
    for dp, dns, fns in os.walk(base):
        # 跳过 __pycache__ 与隐藏目录（.tl-devkit/.git 等运行期产物），
        # 否则在技能目录里跑过 gen_doc_index.py 会让清单"文件数不一致"
        dns[:] = sorted(d for d in dns
                        if d != "__pycache__" and not d.startswith("."))
        for f in sorted(fns):
            if f.endswith((".pyc", ".pyo")):
                continue
            # 统一用正斜杠：Windows 下 os.sep 是反斜杠，会让 PURPOSE 查不到、清单路径也难看
            out.append(os.path.relpath(os.path.join(dp, f), base).replace(os.sep, "/"))
    return sorted(out)


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:12], os.path.getsize(path)


def skill_version():
    p = os.path.join(SKILL, "SKILL.md")
    with open(p, encoding="utf-8") as fh:
        head = fh.read(3000)
    m = re.search(r"^version:\s*\"?'?([0-9]+\.[0-9]+\.[0-9]+)", head, re.M)
    return m.group(1) if m else "?"


def gen_manifest():
    files = list_files(SKILL)
    ver = skill_version()
    rows, total = [], 0
    for rel in files:
        d, n = digest(os.path.join(SKILL, rel))
        total += n
        rows.append((rel, n, d, PURPOSE.get(rel, "—")))

    lines = []
    lines.append("# 天链（TL）技能包（tl-robot-dev）文件清单与校验值")
    lines.append("")
    lines.append("- 技能版本：**v%s**（取自 `SKILL.md` 的 `version:` 字段）" % ver)
    lines.append("- 规范路径：`03-SKILL技能包/tl-robot-dev/`")
    lines.append("- 零安装位：`.agents/skills/tl-robot-dev/`（同源同内容，校验值对两份都成立）")
    lines.append("- 生成脚本：`03-SKILL技能包/_维护/gen_manifest.py`（自动生成，勿手改）")
    lines.append("")
    lines.append("| 文件 | 字节数 | SHA256前12 | 用途 |")
    lines.append("|---|---:|---|---|")
    for rel, n, d, use in rows:
        lines.append("| `%s` | %d | `%s` | %s |" % (rel, n, d, use))
    lines.append("")
    lines.append("**文件总数：%d ｜ 总字节：%d**" % (len(rows), total))
    lines.append("")
    lines.append("取全判据：文件数 + 每个文件的字节数与校验值三项都对上。")
    lines.append("")
    lines.append("## 打包件与合并版")
    lines.append("")
    if os.path.exists(TARBALL):
        d, n = digest(TARBALL)
        lines.append("- `tl-robot-dev.tar.gz`：%d 字节，SHA256前12=`%s`（解包即得 `tl-robot-dev/`）" % (n, d))
    lines.append("- `tl-robot-dev-单文件版.md`：全部内容合并（只想读不想装时用）")
    # 显式 newline="\n"：Windows 下文本模式会写 CRLF，与 Linux/CI 生成物不一致
    with open(MANIFEST, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print("[PASS] 清单 -> %s（%d 文件）" % (MANIFEST, len(rows)))
    return rows


def gen_single(rows):
    ver = skill_version()
    out = io.StringIO()
    out.write("# 天链（TL）技能包 · 单文件版（v%s）\n\n" % ver)
    out.write("> 由 `_维护/gen_manifest.py` 自动生成，勿手改。\n")
    out.write("> 规范版本在 `tl-robot-dev/`；本文件仅用于「一次读完」。\n\n")
    out.write("## 目录\n\n")
    for rel, _, _, use in rows:
        out.write("- `%s` — %s\n" % (rel, use))
    out.write("\n---\n")
    for rel, _, _, use in rows:
        p = os.path.join(SKILL, rel)
        with open(p, encoding="utf-8", errors="replace") as fh:
            body = fh.read()
        out.write("\n\n<!-- ===== %s ===== -->\n\n" % rel)
        out.write("## 文件：%s\n\n" % rel)
        if rel.endswith((".py", ".sh", ".ps1", ".json")):
            lang = {"py": "python", "sh": "bash", "ps1": "powershell", "json": "json"}[rel.rsplit(".", 1)[1]]
            out.write("```%s\n%s\n```\n" % (lang, body.rstrip()))
        else:
            out.write(body)
    with open(SINGLE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out.getvalue())
    print("[PASS] 单文件版 -> %s" % SINGLE)


def pack():
    with tarfile.open(TARBALL, "w:gz") as tf:
        tf.add(SKILL, arcname="tl-robot-dev",
               filter=lambda ti: None if "__pycache__" in ti.name else ti)
    d, n = digest(TARBALL)
    print("[PASS] 打包 -> %s（%d 字节，%s）" % (TARBALL, n, d))


def sync_zero():
    """把规范目录整体同步到零安装位（先删后拷，忽略缓存）。"""
    import shutil
    if os.path.isdir(ZERO):
        shutil.rmtree(ZERO)
    os.makedirs(os.path.dirname(ZERO), exist_ok=True)
    shutil.copytree(SKILL, ZERO,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    print("[PASS] 已同步到零安装位：%s" % ZERO)


def check_zero():
    if not os.path.isdir(ZERO):
        print("[WARN] 零安装位不存在：%s" % ZERO)
        return 1
    a, b = list_files(SKILL), list_files(ZERO)
    if a != b:
        print("[FAIL] 零安装位文件列表不一致")
        print("  仅规范路径有：", sorted(set(a) - set(b)))
        print("  仅零安装位有：", sorted(set(b) - set(a)))
        return 1
    bad = []
    for rel in a:
        d1, n1 = digest(os.path.join(SKILL, rel))
        d2, n2 = digest(os.path.join(ZERO, rel))
        if (d1, n1) != (d2, n2):
            bad.append(rel)
    if bad:
        print("[FAIL] 以下文件内容不一致：%s" % ", ".join(bad))
        return 1
    print("[PASS] 零安装位与规范路径一致（%d 文件）" % len(a))
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--pack", action="store_true")
    ap.add_argument("--sync", action="store_true",
                    help="把规范目录同步到零安装位")
    a = ap.parse_args()
    if a.sync:
        sync_zero()
    if a.pack:
        pack()
        rows = gen_manifest()
        gen_single(rows)
    rc = 0
    if not os.path.exists(MANIFEST):
        print("[FAIL] 缺清单，先跑 --pack")
        return 1
    rc |= check_zero()

    # 清单与磁盘的一致性
    text = open(MANIFEST, encoding="utf-8").read()
    for rel in list_files(SKILL):
        d, n = digest(os.path.join(SKILL, rel))
        if ("| `%s` | %d | `%s` |" % (rel, n, d)) not in text:
            print("[FAIL] 清单过期：%s" % rel)
            rc = 1
    if rc == 0:
        print("[PASS] 清单与磁盘一致")
    return rc


if __name__ == "__main__":
    sys.exit(main())
