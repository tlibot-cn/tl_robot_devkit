#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""问题台账（纯本地、零外发、自动脱敏）。

用法：
  python log_issue.py --type doc-and-reality --where "03-文档/PY手册 4.4.2" \
      --expect "返回 list" --actual "返回 tuple" --symptom "TypeError: ..." \
      --version V3.2.0 --model TCB605 --os "Ubuntu 22.04"

写入：<root>/.tl-devkit/问题台账.md
关闭：在 .tl-devkit/ 下建一个空文件 OFF

--type 可选：doc-and-reality | api-mismatch | step-broken | unknown-error
退出码：0 已写入/已跳过；1 参数错误（--strict 时）
"""

import argparse
import datetime
import os
import re
import sys

TYPES = {
    "doc-and-reality": "文档与实测不符",
    "api-mismatch": "接口名/参数对不上",
    "step-broken": "按步骤做不下去",
    "unknown-error": "报错查不到成因",
}

IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
WINPATH = re.compile(r"[A-Za-z]:\\(?:[^\\\s]+\\)*[^\\\s]*")
POSIXPATH = re.compile(r"(?<![\w.])/(?:home|Users|root|opt|mnt|data)/[^\s,;)]+")


def clean(s):
    if s is None:
        return ""
    s = IPV4.sub("<IP>", s)
    s = EMAIL.sub("<EMAIL>", s)
    s = PHONE.sub("<PHONE>", s)
    s = WINPATH.sub("<PATH>", s)
    s = POSIXPATH.sub("<PATH>", s)
    return s.strip()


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
    ap.add_argument("--type", default="doc-and-reality", choices=sorted(TYPES))
    ap.add_argument("--where", default="")
    ap.add_argument("--expect", default="")
    ap.add_argument("--actual", default="")
    ap.add_argument("--symptom", default="")
    ap.add_argument("--repro", default="")
    ap.add_argument("--version", default="")
    ap.add_argument("--model", default="")
    ap.add_argument("--os", default="")
    ap.add_argument("--out", default=None)
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()

    root = os.path.abspath(a.root or find_devkit_root())
    out_dir = os.path.join(root, ".tl-devkit")
    if os.path.exists(os.path.join(out_dir, "OFF")):
        print("[INFO] 台账已关闭（.tl-devkit/OFF），本次不写入")
        return 0
    os.makedirs(out_dir, exist_ok=True)
    path = a.out or os.path.join(out_dir, "问题台账.md")

    if a.strict and not (a.where and a.expect and a.actual):
        print("[FAIL] --strict 要求 --where / --expect / --actual")
        return 1

    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    block = []
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        block.append("# 问题台账\n")
        block.append("> 本地留档，不上传。模板与纪律见 "
                     "`03-SKILL技能包/tl-robot-dev/references/feedback.md`。\n")
    block.append("## %s · %s · %s\n" % (ts, a.type, TYPES[a.type]))
    for k, v in (("位置", a.where), ("版本", a.version), ("机型", a.model),
                 ("环境", a.os), ("期望", a.expect), ("实际", a.actual),
                 ("报错原文", a.symptom), ("最小复现", a.repro)):
        if v:
            block.append("- %s：%s\n" % (k, clean(v)))
    block.append("- 处理：待确认\n\n")

    with open(path, "a", encoding="utf-8") as fh:
        fh.write("".join(block))
    print("[PASS] 已写入 %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
