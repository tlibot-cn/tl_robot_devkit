#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""版本核对：SKILL.md / 版本对照表 / 实际绑定 / ROS2 目录。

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
    p = os.path.join(root, "03-SKILL技能包", "tl-robot-dev", "SKILL.md")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8", errors="replace") as fh:
        head = fh.read(2000)
    m = re.search(r"^version:\s*\"?'?([0-9]+\.[0-9]+\.[0-9]+)", head, re.M)
    return m.group(1) if m else None


def read_table(root):
    p = os.path.join(root, "00-总览", "版本对照表.md")
    if not os.path.exists(p):
        return {}
    txt = open(p, encoding="utf-8", errors="replace").read()
    out = {}
    m = re.search(r"\|\s*上位机 SDK\s*\|\s*\*\*V([0-9.]+)\*\*", txt)
    if m:
        out["sdk"] = m.group(1)
    m = re.search(r"\|\s*SDK 自报版本\s*\|\s*`([^`]+)`", txt)
    if m:
        out["self"] = m.group(1)
    m = re.search(r"\|\s*ROS2\s*\|\s*\*\*V([0-9.]+)\*\*", txt)
    if m:
        out["ros2"] = m.group(1)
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


def read_ros2(root):
    """取 02-ROS2 下当前版本目录与 CHANGELOG 记录的版本。"""
    out = {}
    ds = sorted(glob.glob(os.path.join(root, "02-ROS2", "V*")))
    if not ds:
        return out
    cur = ds[-1]
    m = re.search(r"V([0-9.]+)", os.path.basename(cur))
    if m:
        out["dir"] = m.group(1)
    ch = os.path.join(cur, "CHANGELOG.md")
    if os.path.exists(ch):
        txt = open(ch, encoding="utf-8", errors="replace").read()
        m = re.search(r"##\s*\[([0-9]+\.[0-9]+\.[0-9]+)\]", txt)
        if m:
            out["changelog"] = m.group(1)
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
    ros2 = read_ros2(root)

    print("== 版本信息 ==")
    print("技能版本        :", skill or "<读不到>")
    print("对照表 SDK      :", table.get("sdk") or "<读不到>")
    print("对照表自报版本  :", table.get("self") or "<读不到>")
    print("对照表 ROS2     :", table.get("ros2") or "<无>")
    print("发行包目录版本  :", bind.get("release_dir") or "<无 tl_sdk-V*>")
    print("绑定自报版本    :", bind.get("binding") or bind.get("binding_error") or "<无>")
    print("ROS2 目录版本   :", ros2.get("dir") or "<无 02-ROS2/V*>")
    print("ROS2 CHANGELOG  :", ros2.get("changelog") or "<无>")

    fails = []
    if not skill:
        skill_md = os.path.join(root, "03-SKILL技能包", "tl-robot-dev", "SKILL.md")
        if not os.path.exists(skill_md):
            fails.append("找不到 %s（--root 不是 devkit 根？）" % skill_md)
        else:
            fails.append("SKILL.md 没有 version 字段")
    if table.get("sdk") and bind.get("release_dir") and \
            table["sdk"] != bind["release_dir"]:
        fails.append("对照表 SDK(%s) != 发行包目录(%s)"
                     % (table["sdk"], bind["release_dir"]))
    b = bind.get("binding") or ""
    if b and table.get("sdk") and not b.lstrip("V").startswith(table["sdk"]):
        fails.append("绑定版本(%s) 与对照表 SDK(%s) 不匹配" % (b, table["sdk"]))
    if table.get("ros2") and ros2.get("dir") and table["ros2"] != ros2["dir"]:
        fails.append("对照表 ROS2(%s) != 02-ROS2 目录(%s)"
                     % (table["ros2"], ros2["dir"]))
    if ros2.get("dir") and ros2.get("changelog") and \
            ros2["dir"] != ros2["changelog"]:
        fails.append("ROS2 目录(%s) != 其 CHANGELOG(%s)"
                     % (ros2["dir"], ros2["changelog"]))

    print("\n== 结论 ==")
    if fails:
        for f in fails:
            print("[FAIL] " + f)
        return 1
    print("[PASS] 版本一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
