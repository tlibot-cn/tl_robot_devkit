#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""金标准问答集：自动校验技能是否仍覆盖关键事实，并输出人工核对清单。

自动部分只做两件事：
  1) 指定文件是否存在
  2) 文件里是否仍包含关键字符串（防止改写/删除时把事实弄丢）

回答质量（是否真的答对、是否拒绝越界问题）由 manual_points 人工核对，
将来可接 LLM 评分。

用法：
  python3 run_evals.py [--root <devkit>] [--list] [--verbose]
退出码：0 全部通过；1 有失败；2 用例文件读不到
"""

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "evals", "cases.json")


def find_devkit_root(start):
    d = os.path.abspath(start)
    for _ in range(8):
        if os.path.isdir(os.path.join(d, "01-上位机")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return os.path.abspath(os.path.join(HERE, "..", ".."))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()

    if not os.path.exists(CASES):
        print("[FAIL] 找不到用例文件：%s" % CASES)
        return 2
    with open(CASES, encoding="utf-8") as fh:
        data = json.load(fh)
    cases = data.get("cases", [])

    if a.list:
        for c in cases:
            flag = " [反向题]" if c.get("expect_refusal") else ""
            print("- %s%s: %s" % (c["id"], flag, c["question"]))
        return 0

    root = os.path.abspath(a.root or find_devkit_root(__file__))
    fails = 0
    for c in cases:
        bad = []
        for chk in c.get("auto", []):
            p = os.path.join(root, chk["file"])
            if not os.path.exists(p):
                bad.append("缺文件 %s" % chk["file"])
                continue
            try:
                txt = open(p, encoding="utf-8", errors="replace").read()
            except OSError as e:
                bad.append("%s 读取失败: %r" % (chk["file"], e))
                continue
            if chk["contains"] not in txt:
                bad.append("%s 缺关键词「%s」" % (chk["file"], chk["contains"]))
        if bad:
            fails += 1
            print("[FAIL] %s" % c["id"])
            for b in bad:
                print("       - " + b)
        elif a.verbose:
            print("[PASS] %s" % c["id"])

    print("\n== 自动校验 ==")
    print("%d/%d 用例通过" % (len(cases) - fails, len(cases)))

    print("\n== 人工核对清单（回答质量） ==")
    for c in cases:
        tag = " [反向题：应拒绝]" if c.get("expect_refusal") else ""
        print("- %s%s" % (c["id"], tag))
        print("  Q: %s" % c["question"])
        for pt in c.get("manual_points", []):
            print("  · %s" % pt)

    if fails:
        print("\n[FAIL] %d 个用例失败" % fails)
        return 1
    print("\n[PASS] 金标准问答自动部分全部通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
