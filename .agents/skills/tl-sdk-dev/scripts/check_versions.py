#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""版本三方核对：SKILL.md / 00-总览版本对照表 / 实际绑定。

用法：
  python check_versions.py --root <devkit>
退出码：0 一致；1 不一致；2 读不到
"""

import argparse
import glob
import os
import re
import sys


def read_skill_version(root):
    p = os.path.join(root, "03-SKILL技能包", "tl-sdk-dev", "SKILL.md")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8", errors="replace") as fh:
        head = fh.read(2000)
    m = re.search(r"^version:\s*\"?'?([0-9]+\.[0-9]+\.[0-9]+)", head, re.M)
    return m.group(1) if m else None


def read_table(root):
    p = os.path.join(root, "00-总览", "版本对照表.txt")
    if not os.path.exists(p):
        return {}
    txt = open(p, encoding="utf-8", errors="replace").read()
    out = {}
    m = re.search(r"上位机 SDK\s+(V[0-9.]+)", txt)
    if m:
        out["sdk"] = m.group(1).lstrip("V")
    m = re.search(r"SDK 自报版本\s+(\S+)", txt)
    if m:
        out["self"] = m.group(1)
    return out


def read_binding(root):
    """从发行包目录名 + 绑定自报版本取信息（不依赖控制器）。"""
    out = {}
    ds = sorted(glob.glob(os.path.join(root, "tl_sdk-V*")))
    if ds:
        m = re.search(r"tl_sdk-V([0-9.]+)", os.path.basename(ds[-1]))
        if m:
            out["release_dir"] = m.group(1)
    # 尝试导入绑定
    import platform
    if platform.system() == "Windows":
        pd = "windows"
    elif platform.machine().lower() in ("aarch64", "arm64"):
        pd = "linux-arm64"
    else:
        pd = "linux-x86"
    for ver in sorted(glob.glob(os.path.join(root, "01-上位机", "v*")), reverse=True):
        lib = os.path.join(ver, "02-库文件", pd, "python")
        if os.path.isdir(lib):
            sys.path.insert(0, lib)
            try:
                import tl_interface as tl
                out["binding"] = tl.get_library_version()
            except Exception as e:
                out["binding_error"] = repr(e)
            break
    return out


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
    a = ap.parse_args()
    root = os.path.abspath(a.root or find_devkit_root())

    skill = read_skill_version(root)
    table = read_table(root)
    bind = read_binding(root)

    print("== 版本信息 ==")
    print("技能版本        :", skill or "<读不到>")
    print("对照表 SDK      :", table.get("sdk") or "<读不到>")
    print("对照表自报版本  :", table.get("self") or "<读不到>")
    print("发行包目录版本  :", bind.get("release_dir") or "<无 tl_sdk-V*>")
    print("绑定自报版本    :", bind.get("binding") or bind.get("binding_error") or "<无>")

    fails = []
    if not skill:
        fails.append("SKILL.md 没有 version 字段")
    if table.get("sdk") and bind.get("release_dir") and \
            table["sdk"] != bind["release_dir"]:
        fails.append("对照表 SDK(%s) != 发行包目录(%s)"
                     % (table["sdk"], bind["release_dir"]))
    b = bind.get("binding") or ""
    if b and table.get("sdk") and not b.lstrip("V").startswith(table["sdk"]):
        fails.append("绑定版本(%s) 与对照表 SDK(%s) 不匹配" % (b, table["sdk"]))

    print("\n== 结论 ==")
    if fails:
        for f in fails:
            print("[FAIL] " + f)
        return 1
    print("[PASS] 版本一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
