#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查仓库内自建 Markdown 的相对链接是否有效。

两类检查：
  1. 标准链接 `[文字](路径)` —— 相对本文件的路径必须存在
  2. 反引号里的仓库内路径 —— 形如 `00-总览/xxx.md`、`01-上位机/.../yyy.h`，
     以顶层目录开头且带扩展名时必须存在（防止文件改名后文末还指旧名，
     这类写法不是标准链接，单靠第 1 类查不出来）

跳过：上游发行包、SDK 官方手册（其链接相对上游根目录，不适用于本仓库布局）、
      以 http/mailto/# 开头的外部或锚点链接、含 <变量> / 通配符的占位路径。

用法：
  python check_links.py [--root <devkit>]
退出码：0 无坏链；1 有坏链；2 找不到 devkit
"""

import argparse
import os
import re
import sys
from urllib.parse import unquote

SKIP_DIRS = {".git", ".tl-devkit", "__pycache__", "node_modules"}
SKIP_PREFIX = ("tl_sdk-V", "tl_robot_ros2-V")
SKIP_REL_PARTS = ("02-ROS2/V3.2.0（当前）/src",)
SKIP_FILES = (
    "天链机械臂SDK使用说明文档_CPP版.md",
    "天链机械臂SDK使用说明文档_PY版.md",
)

LINK = re.compile(r"\]\(([^)\s]+)\)")

# 反引号内的仓库内路径：只认四大顶层目录开头，且必须带扩展名
REF = re.compile(r"`((?:00-总览|01-上位机|02-ROS2|03-SKILL技能包)/[^`\n]+?)`")
REF_EXT = (".md", ".txt", ".h", ".hpp", ".pyi", ".cpp", ".py", ".json",
           ".jsonl", ".sh", ".ps1", ".cmake", ".yaml", ".yml", ".pdf",
           ".so", ".dll", ".lib", ".pyd")

# 围栏代码块：里面是源码/命令，不是文档正文（单文件版会把脚本源码贴进代码块）
FENCE = re.compile(r"```.*?```", re.S)


def find_devkit_root(start):
    d = os.path.abspath(start)
    for _ in range(8):
        if os.path.isdir(os.path.join(d, "01-上位机")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def collect(root):
    out = []
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns
                  if d not in SKIP_DIRS and not d.startswith(SKIP_PREFIX)]
        rel_dir = os.path.relpath(dp, root).replace(os.sep, "/")
        if any(p in rel_dir for p in SKIP_REL_PARTS):
            continue
        for fn in fns:
            if fn.endswith(".md") and fn not in SKIP_FILES:
                out.append(os.path.join(dp, fn))
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    a = ap.parse_args()
    root = os.path.abspath(a.root or find_devkit_root(__file__))
    if not os.path.isdir(os.path.join(root, "01-上位机")):
        print("[FAIL] 找不到 devkit 根（缺 01-上位机/）：%s" % root)
        return 2

    files = collect(root)
    broken = []
    missing_ref = []
    for f in files:
        try:
            txt = open(f, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        txt = FENCE.sub("", txt)
        # 更新日志是历史记录，天然会提到旧文件名：只查标准链接，不查反引号路径
        if "更新日志" not in f:
            for m in REF.finditer(txt):
                t = m.group(1).strip()
                if not t.endswith(REF_EXT):
                    continue
                # 占位符/通配符不查（如 `<devkit>/...`、`03-文档/*_CPP版.md`）
                if any(c in t for c in "<>*{}|") or " " in t:
                    continue
                if not os.path.exists(os.path.join(root, t)):
                    missing_ref.append((os.path.relpath(f, root), t))
        for m in LINK.finditer(txt):
            t = unquote(m.group(1).strip())
            if t.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if "<" in t or ">" in t or t.startswith("{{"):
                continue
            t = t.split("#")[0]
            if not t:
                continue
            p = os.path.normpath(os.path.join(os.path.dirname(f), t))
            if not os.path.exists(p):
                broken.append((os.path.relpath(f, root), m.group(1)))

    print("[INFO] 检查 %d 个 Markdown 文件" % len(files))
    if missing_ref:
        for f, t in missing_ref:
            print("[FAIL] %s 引用了不存在的路径：%s" % (f, t))
        print("[FAIL] 反引号内路径 %d 处不存在" % len(missing_ref))
    if broken:
        for f, t in broken:
            print("[FAIL] %s -> %s" % (f, t))
        print("[FAIL] 坏链 %d 处" % len(broken))
    if broken or missing_ref:
        return 1
    print("[PASS] 无坏链")
    return 0


if __name__ == "__main__":
    sys.exit(main())
