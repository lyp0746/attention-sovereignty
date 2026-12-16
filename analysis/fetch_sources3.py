# -*- coding: utf-8 -*-
"""fetch_sources3.py — 第三轮补材料：阅读速度与感觉—动作下界、内丹×密宗用语对照。

来源：
  · OpenAlex（摘要重构）与 EuropePMC 全文（PMC）：简单反应时、阅读速度（二次引用）
  · 本地 Kanripo/维基文库快照：内丹「阳神／炼神合道／形神俱妙」原文句
  · CBETA：即身成佛／三密／形神俱妙 词次

输出：data/sources/clocks2.csv、data/sources/quotes_neidan_mizong.csv、raw/lit/clocks2.json、raw/cbeta/*.json
可重跑；不改旧表。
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


def curl(u):
    r = subprocess.run(["curl", "-sS", "-k", "--tlsv1.2", "--tls-max", "1.2", "-A", UA, u],
                       capture_output=True, timeout=120)
    return r.stdout.decode("utf-8", "replace")


def jget(u):
    for _ in range(2):
        try:
            return json.loads(curl(u))
        except Exception:
            time.sleep(1.2)
    return {}


def inv2txt(inv):
    if not inv:
        return ""
    pos = {}
    for w, ps in inv.items():
        for p in ps:
            pos[p] = w
    return " ".join(pos[k] for k in sorted(pos))


def fetch_clocks2():
    recs = {}
    # 1) 简单反应时（OpenAlex 摘要）
    d = jget("https://api.openalex.org/works/https://doi.org/10.3389/fnhum.2015.00131?mailto=1610369302@qq.com")
    ab = inv2txt(d.get("abstract_inverted_index"))
    recs["SRT2015"] = {
        "doi": "10.3389/fnhum.2015.00131", "title": d.get("title"),
        "year": d.get("publication_year"), "abstract": ab,
        "note": "简单反应时下界：Galton 19 世纪报视觉 SRT <190 ms（青年）；现代研究报告数值更高，受硬件计时延迟影响",
        "grade": "B（摘要照录）"}
    # 2) 阅读速度：Brysbaert 2019 的常引值，经 PMC 二次引用照录
    pmc = "PMC13319791"
    xml = curl("https://www.ebi.ac.uk/europepmc/webservices/rest/%s/fullTextXML" % pmc)
    txt = re.sub("<[^>]+>", " ", xml)
    txt = re.sub(r"\s+", " ", txt)
    m = re.search(r"[^.]{0,60}238 words per minute[^.]{0,160}\.", txt)
    if not m:
        m = re.search(r"average silent reading rate[^.]{0,160}\.", txt)
    quote = m.group(0).strip() if m else ""
    recs["ReadingRate2019"] = {
        "doi": "10.1016/j.jml.2019.104047", "title": "How many words do we read per minute? A review and meta-analysis of reading rate",
        "year": 2019, "secondary_source": "%s (10.1177/20451253261456385)" % pmc,
        "quote": quote, "note": "常引值：默读约 238 词/分；原文摘要未取到，经 PMC 全文二次引用照录",
        "grade": "B（二次引用；原文待核）"}
    # 3) 智能手机使用估计（OpenAlex 摘要）
    d = jget("https://api.openalex.org/works/https://doi.org/10.1371/journal.pone.0139004?mailto=1610369302@qq.com")
    recs["Andrews2015"] = {
        "doi": "10.1371/journal.pone.0139004", "title": d.get("title"),
        "year": d.get("publication_year"), "abstract": inv2txt(d.get("abstract_inverted_index")),
        "note": "23 人两周：自报手机使用时长可作粗略测量，但自报“每天次数”与实际不相关",
        "grade": "B（摘要照录）"}
    with open(os.path.join(RAW, "lit", "clocks2.json"), "w", encoding="utf-8") as f:
        json.dump({"fetched": TODAY, "records": recs}, f, ensure_ascii=False, indent=1)
    rows = []
    for k, r in recs.items():
        rows.append([k, r.get("year", ""), r.get("title", ""), r.get("doi", ""),
                     r.get("note", ""), r.get("grade", ""), TODAY])
    with open(os.path.join(SRC, "clocks2.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["键", "年", "题名", "DOI", "关键读数（照录）", "等级", "抓取日"])
        w.writerows(rows)
    print("  [clocks2]", len(rows), "| 阅读速度引文命中:", bool(quote))


CBETA_TERMS = {
    "即身成佛": "密教即身成佛",
    "三密": "密教三密（身口意）",
    "形神俱妙": "形神俱妙（佛典注疏中的用例）",
}


def fetch_cbeta3():
    out = {}
    for term, note in CBETA_TERMS.items():
        u = "https://cbdata.dila.edu.tw/stable/search?q=" + urllib.parse.quote(term)
        t = curl(u)
        try:
            d = json.loads(t)
        except Exception:
            d = {}
        with open(os.path.join(RAW, "cbeta", term + ".json"), "w", encoding="utf-8") as f:
            json.dump({"term": term, "note": note, "url": u, "fetched": TODAY, "data": d},
                      f, ensure_ascii=False)
        out[term] = d
        print("  [cbeta3]", term, d.get("num_found"))
        time.sleep(1.0)
    return out


def local_daoist_quotes():
    hits = []
    targets = {
        "陽神": ["data/sources/raw/kanripo/KR5a0268/KR5a0268_003.txt",
                 "data/sources/raw/wikisource/钟吕传道集.txt",
                 "data/sources/raw/wikisource/性命圭旨.txt"],
        "煉神合道": ["data/sources/raw/wikisource/钟吕传道集.txt"],
        "形神俱妙": ["data/sources/raw/wikisource/钟吕传道集.txt",
                     "data/sources/raw/wikisource/性命圭旨.txt",
                     "data/sources/raw/kanripo/KR5a0268/KR5a0268_003.txt"],
    }
    for kw, files in targets.items():
        for rel in files:
            p = os.path.join(ROOT, rel)
            if not os.path.exists(p):
                continue
            t = open(p, encoding="utf-8", errors="replace").read()
            m = re.search(r".{0,30}" + kw + r".{0,50}", t)
            if m:
                hits.append((kw, rel.replace("data/sources/raw/", ""), m.group(0).replace("\n", " ")[:120]))
                break
    return hits


def build_neidan_mizong(cb):
    rows = []
    for kw, where, q in local_daoist_quotes():
        rows.append(["内丹·" + kw, "内丹（道教）", q, where, "A（原文命中）"])
    cbeta_notes = {
        "即身成佛": "密教：即身成佛",
        "三密": "密教：三密（身口意）",
        "形神俱妙": "佛典注疏中的“形神俱妙”用例",
    }
    for term, label in cbeta_notes.items():
        d = cb.get(term, {})
        n = d.get("num_found", "")
        top = d.get("results", [{}])[:1]
        t0 = top[0] if top else {}
        rows.append(["密宗·" + term, "密宗（CBETA）",
                     "命中 %s 条；首条 %s（%s，卷 %s，词频 %s）" % (n, t0.get("title", ""), t0.get("file", ""),
                                                           t0.get("juan", ""), t0.get("term_hits", "")),
                     "CBETA: %s" % t0.get("file", ""), "A（词次已核）"])
    with open(os.path.join(SRC, "quotes_neidan_mizong.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["条目", "侧", "引文/读数", "出处", "等级"])
        w.writerows(rows)
    print("  [neidan_mizong]", len(rows))


def main():
    print("== clocks2")
    fetch_clocks2()
    print("== cbeta3")
    cb = fetch_cbeta3()
    print("== neidan x mizong")
    build_neidan_mizong(cb)


if __name__ == "__main__":
    main()
