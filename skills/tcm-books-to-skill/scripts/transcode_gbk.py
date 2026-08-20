#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量将目录下 .txt 由 GBK/GB18030 无损转码为 UTF-8。
book-to-skill 的 extract.py 仅支持 UTF-8/CP1252/Latin-1，中文古籍几乎都是
GBK/GB18030，必须先转码否则乱码。已为 UTF-8 的文件自动跳过（不重写）。
用法: python transcode_gbk.py <目录>  (默认当前目录)
"""
import os
import sys
import glob

ENCS = ("gb18030", "gbk", "cp1252")


def to_utf8(path: str) -> str:
    with open(path, "rb") as f:
        data = f.read()
    # 已是 UTF-8 的跳过
    try:
        data.decode("utf-8")
        return "skip(utf-8)"
    except UnicodeDecodeError:
        pass
    for enc in ENCS:
        try:
            text = data.decode(enc)
        except UnicodeDecodeError:
            continue
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return f"->utf-8 via {enc}"
    return "FAILED(no-decode)"


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    files = sorted(glob.glob(os.path.join(d, "*.txt")))
    if not files:
        print(f"未找到 .txt: {d}")
        return
    ok = fail = skip = 0
    for fp in files:
        r = to_utf8(fp)
        mark = {"skip": "·", "fail": "✗"}.get(
            "skip" if r.startswith("skip") else ("fail" if r.startswith("FAILED") else "ok"),
            "✓",
        )
        if r.startswith("skip"):
            skip += 1
        elif r.startswith("FAILED"):
            fail += 1
        else:
            ok += 1
        print(f"{mark} {os.path.basename(fp)}: {r}")
    print(f"\n总计 {len(files)} | 转码 {ok} | 已utf8跳过 {skip} | 失败 {fail}")


if __name__ == "__main__":
    main()
