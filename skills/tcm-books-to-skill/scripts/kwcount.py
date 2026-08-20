#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
关键词密度扫描：统计目录内所有 .txt 中给定关键词出现总次数，用于
(1) 验证古籍合集对各临床域的覆盖是否充分；
(2) 决定章节划分；
(3) 抓取某方剂/术语的语料存在性。
用法: python kwcount.py <目录> 词1 词2 词3 ...
未给词时默认一组中医通用词。
"""
import os
import sys
import glob

DEFAULT_KW = ["经", "带", "胎", "产", "崩", "孕", "瘀", "冲任", "天癸", "气血"]


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    kws = sys.argv[2:] if len(sys.argv) > 2 else DEFAULT_KW
    files = sorted(glob.glob(os.path.join(d, "*.txt")))
    if not files:
        print(f"未找到 .txt: {d}")
        return
    res = {k: 0 for k in kws}
    total_chars = 0
    for fp in files:
        try:
            with open(fp, encoding="utf-8", errors="ignore") as f:
                t = f.read()
        except Exception:
            continue
        total_chars += len(t)
        for k in kws:
            res[k] += t.count(k)
    print(f"文件数 {len(files)} | 字符数 {total_chars} | 估算 tokens ~{total_chars // 2}")
    print("-" * 32)
    for k in kws:
        print(f"{k}\t{res[k]}")
    # 若某词为 0，提示改用同义词
    zeros = [k for k in kws if res[k] == 0]
    if zeros:
        print(f"\n注意 0 命中词（建议改用同义表述）: {zeros}")


if __name__ == "__main__":
    main()
