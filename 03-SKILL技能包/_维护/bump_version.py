#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""升级版本号（技能 / devkit），可选重新生成分发物料。

只改 4 处固定位置，任何一处匹配不到或匹配到多次就中止（避免批量替换误伤）：
  1. 03-SKILL技能包/tl-robot-dev/SKILL.md        version: x.y.z
  2. 03-SKILL技能包/README.md                   技能 **vx.y.z**
  3. 03-SKILL技能包/安装与取包.md               `tl-robot-dev` vx.y.z
  4. 00-总览/README.md                          技能包：**vx.y.z**
  （可选）00-总览/README.md                     devkit 版本：**vx.y.z**

用法：
  python3 bump_version.py --skill 0.1.5
  python3 bump_version.py --skill 0.1.5 --devkit 0.2.3 --date 2026-12-05 --pack
  python3 bump_version.py --skill 0.1.5 --dry-run

注意：更新日志的章节需要人工写，本脚本只负责版本号与物料。
"""

import argparse
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(PKG)


def find_devkit_root(start):
    d = os.path.abspath(start)
    for _ in range(8):
        if os.path.isdir(os.path.join(d, "01-上位机")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return ROOT


def sub_once(path, pattern, new_version, dry_run, label):
    """在文件里把唯一匹配处替换为新版本号；不唯一则抛错。"""
    if not os.path.exists(path):
        raise SystemExit("[FAIL] 找不到 %s" % path)
    txt = open(path, encoding="utf-8").read()
    ms = list(re.finditer(pattern, txt))
    if len(ms) != 1:
        raise SystemExit("[FAIL] %s：%s 匹配到 %d 处（应为 1）"
                         % (label, os.path.relpath(path, ROOT), len(ms)))
    old = ms[0].group(1)
    if dry_run:
        print("[DRY] %-22s %s -> %s  (%s)" % (label, old, new_version,
                                             os.path.relpath(path, ROOT)))
        return old
    txt = txt[:ms[0].start(1)] + new_version + txt[ms[0].end(1):]
    open(path, "w", encoding="utf-8").write(txt)
    print("[PASS] %-22s %s -> %s  (%s)" % (label, old, new_version,
                                           os.path.relpath(path, ROOT)))
    return old


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("--skill", default=None, help="技能版本，如 0.1.5")
    ap.add_argument("--devkit", default=None, help="devkit 版本，如 0.2.3")
    ap.add_argument("--date", default=None, help="devkit 版本日期，如 2026-12-05")
    ap.add_argument("--pack", action="store_true", help="顺带同步并重生成物料+索引")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    root = os.path.abspath(a.root or find_devkit_root(HERE))
    if not a.skill and not a.devkit:
        print("[FAIL] 至少给 --skill 或 --devkit")
        return 1
    for v in (a.skill, a.devkit):
        if v and not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", v):
            print("[FAIL] 版本号必须是 x.y.z：%s" % v)
            return 1

    if a.skill:
        print("== 技能版本 -> %s ==" % a.skill)
        sub_once(os.path.join(root, "03-SKILL技能包", "tl-robot-dev", "SKILL.md"),
                 r"(?m)^version:\s*([0-9]+\.[0-9]+\.[0-9]+)\s*$",
                 a.skill, a.dry_run, "SKILL.md")
        sub_once(os.path.join(root, "03-SKILL技能包", "README.md"),
                 r"技能 \*\*v([0-9]+\.[0-9]+\.[0-9]+)\*\*",
                 a.skill, a.dry_run, "技能包 README")
        sub_once(os.path.join(root, "03-SKILL技能包", "安装与取包.md"),
                 r"`tl-robot-dev` v([0-9]+\.[0-9]+\.[0-9]+)",
                 a.skill, a.dry_run, "安装与取包")
        sub_once(os.path.join(root, "00-总览", "README.md"),
                 r"技能包：\*\*v([0-9]+\.[0-9]+\.[0-9]+)\*\*",
                 a.skill, a.dry_run, "总览 README(技能)")

    if a.devkit:
        print("\n== devkit 版本 -> %s ==" % a.devkit)
        sub_once(os.path.join(root, "00-总览", "README.md"),
                 r"devkit 版本：\*\*v([0-9]+\.[0-9]+\.[0-9]+)\*\*",
                 a.devkit, a.dry_run, "总览 README(devkit)")
        if a.date:
            p = os.path.join(root, "00-总览", "README.md")
            txt = open(p, encoding="utf-8").read()
            new, n = re.subn(r"(devkit 版本：\*\*v[0-9. ]+\*\*（)[0-9]{4}-[0-9]{2}-[0-9]{2}(）)",
                             r"\g<1>%s\g<2>" % a.date, txt)
            if n != 1:
                print("[WARN] devkit 日期未更新（匹配 %d 处）" % n)
            elif not a.dry_run:
                open(p, "w", encoding="utf-8").write(new)
                print("[PASS] %-22s -> %s" % ("总览 README(日期)", a.date))

    if a.dry_run:
        print("\n[DRY] 未写入任何文件")
        return 0

    if a.pack:
        print("\n== 重新生成物料 ==")
        py = sys.executable
        cmds = [
            [py, os.path.join(root, "03-SKILL技能包", "_维护", "gen_manifest.py"),
             "--sync", "--pack"],
            [py, os.path.join(root, "03-SKILL技能包", "tl-robot-dev", "scripts",
                              "gen_doc_index.py"), "--root", root, "--build"],
        ]
        for c in cmds:
            r = subprocess.run(c, cwd=root)
            if r.returncode != 0:
                print("[FAIL] 命令失败：%s" % " ".join(c))
                return 1
        print("\n[INFO] 记得在 00-总览/更新日志.md 补一节，并提交")

    return 0


if __name__ == "__main__":
    sys.exit(main())
