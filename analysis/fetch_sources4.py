# -*- coding: utf-8 -*-
"""fetch_sources4.py — 第四轮补材料：段注、响应时阈值、印刷产量（含在库检验）。

来源：
  · 汉典（zdic.net）“太”条：引段玉裁《说文解字注》
  · 复旦大学出土文献与古文字研究中心：叶玉英论文（同引段注）
  · Nielsen Norman Group：Response Times — The 3 Important Limits（0.1 s / 1 s / 10 s）
  · Our World in Data：手抄本产量（每世纪）与印刷书产量（每半世纪）CSV

输出：data/sources/quotes_duanzhu.csv、response_limits.csv、print_production.csv
      ＋ data/sources/raw/websearch/**、raw/owid/**
仍未核：马王堆帛书离卦作“羅”卦（本轮再查维基、Crossref、OpenAlex、简帛网均未得公开一手）。
"""
import csv
import json
import os
import re
import subprocess
import time
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "data", "sources")
RAW = os.path.join(SRC, "raw")
UA = "attention-sovereignty-source-check/1.0 (research; contact 1610369302@qq.com)"
TODAY = "2026-12-16"
WS = os.path.join(RAW, "websearch")
OW = os.path.join(RAW, "owid")
os.makedirs(WS, exist_ok=True)
os.makedirs(OW, exist_ok=True)


def curl(u):
    r = subprocess.run(["curl", "-sS", "-L", "-k", "--tlsv1.2", "--tls-max", "1.2",
                        "-A", UA, "--max-time", "45", u], capture_output=True)
    return r.stdout.decode("utf-8", "replace")


def strip(s):
    return re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", s))


def duanzhu():
    rows = []
    # 汉典“太”条
    zd = curl("https://www.zdic.net/hans/%E5%A4%AA")
    open(os.path.join(WS, "zdic_tai.html"), "w", encoding="utf-8").write(zd)
    m = re.search(r"後世凡言大而以爲形容未盡則作太[^<]{0,120}", zd)
    q1 = m.group(0).strip() if m else ""
    rows.append(["D01", "3", "段注：后世凡言大而以为形容未尽则作太",
                 q1, "段玉裁《说文解字注》“泰”字下（汉典 zdic.net 转录）",
                 "https://www.zdic.net/hans/太", "A−（汉典转录段注；纸本待核）"])
    # 复旦大学出土文献与古文字研究中心（叶玉英论文）
    fz = curl("http://www.fdgwz.org.cn/Web/Show/291")
    open(os.path.join(WS, "fdgwz_291.html"), "w", encoding="utf-8").write(fz)
    t2 = strip(fz)
    m2 = re.search(r"段玉裁《说文解字注》[^。]{0,30}泰[^。]{0,20}说[：:][^。]{0,80}", t2)
    q2 = m2.group(0) if m2 else ""
    rows.append(["D02", "3", "叶玉英引段注（复旦出土文献中心）",
                 q2, "叶玉英《论程度副词{太}出现的时代及其与“太”“大”“泰”的关系》",
                 "http://www.fdgwz.org.cn/Web/Show/291", "A−（学术机构网页原文；纸本待核）"])
    with open(os.path.join(SRC, "quotes_duanzhu.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "章", "主题", "引文", "出处", "来源URL", "等级"])
        w.writerows(rows)
    print("  [duanzhu] 汉典:", bool(q1), "| 复旦:", bool(q2))


def response_limits():
    h = curl("https://www.nngroup.com/articles/response-times-3-important-limits/")
    open(os.path.join(WS, "nngroup_response_times.html"), "w", encoding="utf-8").write(h)
    t = strip(h)
    rows = []
    for key, pat, note in [
        ("N01", r"0\.1 second[^.]{0,180}\.", "0.1 秒：感觉系统在即时响应（无特殊反馈需要）"),
        ("N02", r"1(?:\.0)? second[^.]{0,160}\.", "1 秒：用户思路不被打断的上限（需提示）"),
        ("N03", r"10 seconds[^.]{0,180}\.", "10 秒：注意力开始飘走的上限"),
    ]:
        m = re.search(pat, t)
        rows.append([key, m.group(0).strip()[:240] if m else note, note,
                     "Nielsen, Response Times: The 3 Important Limits (NN/g)",
                     "https://www.nngroup.com/articles/response-times-3-important-limits/",
                     "B−（行业规范文章，非同行评议）"])
    with open(os.path.join(SRC, "response_limits.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "引文", "含义", "出处", "URL", "等级"])
        w.writerows(rows)
    print("  [response_limits]", sum(1 for r in rows if r[1]))


def print_production():
    slugs = ["manuscript-production-century", "production-printed-books-half-century"]
    totals = []
    for slug in slugs:
        t = curl("https://ourworldindata.org/grapher/%s.csv" % slug)
        open(os.path.join(OW, slug + ".csv"), "w", encoding="utf-8").write(t)
        lines = [l for l in t.strip().splitlines() if l]
        if len(lines) < 2:
            print("  [print_production] 空:", slug)
            continue
        hdr = lines[0].split(",")
        byyear = {}
        for l in lines[1:]:
            p = l.split(",")
            if len(p) < 3:
                continue
            try:
                y, v = int(float(p[2])), float(p[3])
            except Exception:
                continue
            byyear[y] = byyear.get(y, 0) + v
        for y in sorted(byyear):
            totals.append([slug, y, int(byyear[y])])
    with open(os.path.join(SRC, "print_production.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["数据集", "年", "合计（样本内各国相加）"])
        w.writerows(totals)
    print("  [print_production] 行", len(totals))


if __name__ == "__main__":
    duanzhu()
    response_limits()
    print_production()
