#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""文档/头文件/绑定 三方一致性检查。

检查项：
  1) include/*.h 里 TL_API 的数量
  2) tl_interface.pyi 里 def 数量与 `-> Tuple` 数量
  3) PY 手册里 4.x / 5.x 小节数与「**方法**」条目数
  4) 与 baseline.json 对比（没有 baseline 时可用 --write-baseline 生成）

用法：
  python check_docs_consistency.py --root <devkit>
  python check_docs_consistency.py --root <devkit> --write-baseline
"""

import argparse
import glob
import json
import os
import re
import sys


def find_version_dir(root):
    vs = sorted(glob.glob(os.path.join(root, "01-上位机", "v*")))
    return vs[-1] if vs else None


def platform_pyi(ver_dir):
    for p in sorted(glob.glob(os.path.join(ver_dir, "02-库文件", "*", "python", "tl_interface.pyi"))):
        return p
    return None


def count_headers(ver_dir):
    inc = os.path.join(ver_dir, "01-头文件", "include")
    files = sorted(glob.glob(os.path.join(inc, "*.h")))
    n_api, per_file = 0, {}
    for f in files:
        with open(f, encoding="utf-8", errors="replace") as fh:
            c = fh.read().count("TL_API")
        per_file[os.path.basename(f)] = c
        n_api += c
    return {"files": len(files), "tl_api": n_api, "per_file": per_file}


def count_pyi(pyi):
    with open(pyi, encoding="utf-8", errors="replace") as fh:
        txt = fh.read()
    return {
        "def": len(re.findall(r"^def\s+\w+", txt, re.M)),
        "tuple": txt.count("-> Tuple"),
    }


def count_docs(ver_dir):
    docs = glob.glob(os.path.join(ver_dir, "03-文档", "*PY版.md"))
    if not docs:
        return None
    with open(docs[0], encoding="utf-8", errors="replace") as fh:
        txt = fh.read()
    return {
        "file": os.path.basename(docs[0]),
        "sec4": len(re.findall(r"^### 4\.", txt, re.M)),
        "sec5": len(re.findall(r"^### 5\.", txt, re.M)),
        "methods": txt.count("**方法**"),
    }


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("--write-baseline", action="store_true")
    args = ap.parse_args()

    root = os.path.abspath(args.root or find_devkit_root())
    ver = find_version_dir(root)
    if not ver:
        print("[FAIL] 找不到 01-上位机/v*/")
        return 2
    pyi = platform_pyi(ver)
    if not pyi:
        print("[FAIL] 找不到 tl_interface.pyi")
        return 2

    cur = {
        "version_dir": os.path.basename(ver),
        "headers": count_headers(ver),
        "pyi": count_pyi(pyi),
        "docs": count_docs(ver),
    }
    cur["headers"].pop("per_file", None)

    print("== 当前统计 ==")
    print(json.dumps(cur, ensure_ascii=False, indent=2))

    bl_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "baseline.json")
    if args.write_baseline:
        with open(bl_path, "w", encoding="utf-8") as fh:
            json.dump(cur, fh, ensure_ascii=False, indent=2)
        print("\n[PASS] 已写入 baseline：%s" % bl_path)
        return 0
    if not os.path.exists(bl_path):
        print("\n[INFO] 无 baseline.json，跳过对比（可先 --write-baseline）")
        return 0

    with open(bl_path, encoding="utf-8") as fh:
        bl = json.load(fh)

    diffs = []
    for k in ("headers", "pyi", "docs"):
        a, b = cur.get(k) or {}, bl.get(k) or {}
        for kk in b:
            if kk in ("file", "version_dir"):
                continue
            if a.get(kk) != b.get(kk):
                diffs.append("%s.%s: 基线 %r -> 当前 %r" % (k, kk, b.get(kk), a.get(kk)))

    print("\n== 与基线对比 ==")
    if diffs:
        for d in diffs:
            print("[DIFF] " + d)
        print("[WARN] 不一致不一定是错误（可能只是发版变更），但必须写进 CHANGELOG 并人工确认")
        return 1
    print("[PASS] 与基线一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
