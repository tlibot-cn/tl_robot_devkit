#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""本地文档索引与检索（替代外部文档站）。

用法：
  python gen_doc_index.py --root <devkit> --build
  python gen_doc_index.py --root <devkit> --search "servoJ 断连"
  python gen_doc_index.py --root <devkit> --check-stale   # 索引是否落后于源文件
  python gen_doc_index.py --root <devkit> --search "CST" --top 30

索引文件：<root>/.tl-devkit/doc-index.jsonl
只索引文本类文件（.md .txt .h .pyi .cpp .py .json），跳过库/binary/构建产物。
"""

import argparse
import json
import os
import re
import sys

TEXT_EXT = {".md", ".txt", ".h", ".hpp", ".pyi", ".cpp", ".py", ".json",
            ".yaml", ".yml", ".urdf", ".xacro", ".srdf",
            ".msg", ".srv", ".action"}
SKIP_DIRS = {".git", "build", "install", "log", "__pycache__", ".tl-devkit",
             "third_party", ".vscode", "node_modules"}
MAX_BYTES = 4 * 1024 * 1024


def iter_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames
                       if d not in SKIP_DIRS
                       and not d.startswith("tl_sdk-V")
                       and not d.startswith("tl_robot_ros2-V")]
        for fn in filenames:
            ext = os.path.splitext(fn)[1].lower()
            if ext not in TEXT_EXT:
                continue
            p = os.path.join(dirpath, fn)
            try:
                if os.path.getsize(p) > MAX_BYTES:
                    continue
            except OSError:
                continue
            yield p


def build(root):
    out_dir = os.path.join(root, ".tl-devkit")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "doc-index.jsonl")
    n = 0
    with open(out, "w", encoding="utf-8") as fh:
        for p in iter_files(root):
            rel = os.path.relpath(p, root)
            try:
                with open(p, encoding="utf-8", errors="replace") as f:
                    lines = f.read().splitlines()
            except OSError:
                continue
            heads = [{"line": i + 1, "text": ln.strip()}
                     for i, ln in enumerate(lines)
                     if ln.startswith("#")]
            rec = {"path": rel, "lines": len(lines), "headings": heads}
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            n += 1
    print("[PASS] 已索引 %d 个文件 -> %s" % (n, out))
    return 0


def search(root, term, top=40):
    idx = os.path.join(root, ".tl-devkit", "doc-index.jsonl")
    if not os.path.exists(idx):
        print("[FAIL] 没有索引，先跑 --build")
        return 2
    needle = term.lower()
    hits = 0
    with open(idx, encoding="utf-8") as fh:
        for line in fh:
            rec = json.loads(line)
            p = os.path.join(root, rec["path"])
            try:
                with open(p, encoding="utf-8", errors="replace") as f:
                    for i, ln in enumerate(f, 1):
                        if needle in ln.lower():
                            print("%s:%d: %s" % (rec["path"], i, ln.strip()[:200]))
                            hits += 1
                            if hits >= top:
                                print("[INFO] 已到上限 %d 条" % top)
                                return 0
            except OSError:
                continue
    print("[INFO] 命中 %d 条" % hits)
    return 0 if hits else 1


def find_devkit_root():
    """从脚本位置向上找含 01-上位机/ 的目录（兼容零安装位）。"""
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):
        if os.path.isdir(os.path.join(d, "01-上位机")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def check_stale(root):
    """索引文件是否落后于任一源文件。"""
    idx = os.path.join(root, ".tl-devkit", "doc-index.jsonl")
    if not os.path.exists(idx):
        print("[INFO] 无索引，跳过过期检查（可先 --build）")
        return 0
    idx_mtime = os.path.getmtime(idx)
    newest, n = 0.0, 0
    newest_path = ""
    with open(idx, encoding="utf-8") as fh:
        for line in fh:
            rec = json.loads(line)
            p = os.path.join(root, rec["path"])
            n += 1
            try:
                m = os.path.getmtime(p)
            except OSError:
                print("[WARN] 索引里有已删除文件：%s" % rec["path"])
                return 1
            if m > newest:
                newest, newest_path = m, rec["path"]
    if newest > idx_mtime:
        print("[WARN] 索引已过期（最新源文件：%s）" % newest_path)
        print("       重建：python gen_doc_index.py --root %s --build" % root)
        return 1
    print("[PASS] 索引未过期（%d 文件）" % n)
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("--build", action="store_true")
    ap.add_argument("--search", default=None)
    ap.add_argument("--check-stale", action="store_true")
    ap.add_argument("--top", type=int, default=40)
    a = ap.parse_args()
    root = os.path.abspath(a.root or find_devkit_root())
    # 防呆：必须是 devkit 根。否则会在技能目录里生成空索引，
    # 既搜不到真资料，又会让《文件清单》多出一个 .tl-devkit/ 导致校验不过。
    if not os.path.isdir(os.path.join(root, "01-上位机")):
        print("[FAIL] --root 不是 devkit 根：%s（缺少 01-上位机/）" % root)
        print("       请在 devkit 根执行，或显式指定：")
        print("         python <devkit>/03-SKILL技能包/tl-robot-dev/scripts/"
              "gen_doc_index.py --root <devkit> --build")
        return 2
    if a.search:
        return search(root, a.search, a.top)
    if a.check_stale:
        return check_stale(root)
    return build(root)


if __name__ == "__main__":
    sys.exit(main())
