# -*- coding: utf-8 -*-
"""build_tables.py — 把 raw/ 下的快照整理成三张核对表。

输出：
  data/sources/cbeta.csv       佛典检索命中（前三）
  data/sources/literature.csv  注意力史文献元数据（书目级）
  data/sources/f1_records.csv  F1 相关实证记录（含摘要要点与数字）
可重跑：只读 raw/*.json，不联网。
"""
import csv
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "data", "sources")
RAW = os.path.join(SRC, "raw")
TODAY = "2026-12-16"


def build_cbeta():
    rows = []
    for f in sorted(os.listdir(os.path.join(RAW, "cbeta"))):
        d = json.load(open(os.path.join(RAW, "cbeta", f), encoding="utf-8"))
        data = d.get("data", {})
        for rank, r in enumerate(data.get("results", [])[:3], 1):
            rows.append([d["term"], data.get("num_found", ""), rank, r.get("title", ""),
                         r.get("canon", ""), r.get("file", ""), r.get("juan", ""),
                         r.get("term_hits", ""),
                         "https://cbetaonline.dila.edu.tw/zh/%s" % r.get("file", ""),
                         d.get("url", ""), TODAY])
    with open(os.path.join(SRC, "cbeta.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["词", "命中总数", "序", "典籍", "藏经代号", "文件", "卷", "词频", "CBETA页", "检索URL", "抓取日"])
        w.writerows(rows)
    print("  [cbeta.csv]", len(rows))


def build_literature():
    cr = json.load(open(os.path.join(RAW, "lit", "crossref.json"), encoding="utf-8"))["records"]
    oa = json.load(open(os.path.join(RAW, "lit", "openalex.json"), encoding="utf-8"))["records"]
    rows = []
    # 章（Crossref 已核）
    b = cr.get("10.4324/9781003401575-10", {})
    rows.append(["Boullier2024", "章", "Dominique Boullier", b.get("year", 2024),
                 b.get("title", ""), b.get("container", ""), "Routledge", b and "10.4324/9781003401575-10",
                 "15、16", "A（元数据已核；正文待读）", "Crossref"])
    j = cr.get("10.4324/9780429328480-3", {})
    rows.append(["Jones2025", "章", "Rodney H. Jones", j.get("year", 2025),
                 j.get("title", ""), j.get("container", ""), "Routledge", "10.4324/9780429328480-3",
                 "16", "A（元数据已核；正文待读）", "Crossref"])
    # 书（OpenAlex 或书评记录已核）
    rows.append(["Crary1999", "书", "Jonathan Crary", 1999,
                 "Suspensions of Perception: Attention, Spectacle, and Modern Culture",
                 "MIT Press", "MIT Press", "10.7551/mitpress/6569.001.0001",
                 "13、14", "A（元数据已核）", "OpenAlex type:book"])
    rows.append(["Duttlinger2022", "书", "Carolin Duttlinger", 2022,
                 "Attention and Distraction in Modern German Literature, Thought, and Culture",
                 "Oxford University Press", "OUP", "10.1093/oso/9780192856302.001.0001",
                 "13、14", "A（元数据已核）", "OpenAlex type:book"])
    rows.append(["ScenesOfAttention2023", "书（编）", "D. Graham Burnett 等（编）", 2023,
                 "Scenes of Attention: Essays on Mind, Time, and the Senses",
                 "Columbia University Press", "Columbia UP", "10.7312/burn21118",
                 "13—16", "A（元数据已核）", "OpenAlex type:book"])
    rows.append(["Wu2016", "书", "Tim Wu", 2016,
                 "The Attention Merchants: The Epic Scramble to Get Inside Our Heads",
                 "Alfred A. Knopf（纽约，2016）", "Knopf",
                 "（书评 DOI 10.3917/futur.421.0111c）",
                 "15", "B（有 2017 书评记录；标为 Knopf 2016，待社页复核）", "OpenAlex 书评"])
    with open(os.path.join(SRC, "literature.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["键", "类型", "著者", "年", "题名", "出处/丛书", "出版", "DOI", "用于章", "等级", "核源"])
        w.writerows(rows)
    print("  [literature.csv]", len(rows))


F1_KEYS = {
    "28727663": ("F1-craving-2017", "MBRP 元分析（9 RCT，n=901）：withdrawal/craving SMD −0.13（95% CI −0.19, −0.08），I²=0%；其余结局未检出差异；QoE low"),
    "37853315": ("F1-craving-2023", "MBI 对 SUD 与行为成瘾的渴求：17 RCT，n=1228；总效应 SMD −0.70（95% CI −1.15, −0.26），I²=92%，GRADE low；作者自称不能下中—大效应结论"),
    "25818837": ("F1-stress-2015", "MBSR 健康人：29 研究，n=2668；组间 Hedge g=0.53（95% CI 0.41, 0.64），异质性高（对照量 g_ref 候选）"),
    "42470164": ("F1-stress-2026", "正念—知觉压力相关元分析：56 样本，n=24,494；加权 r=−0.40（相关，不是干预效应）"),
    "25113434": ("F1-trait-2014", "特质正念与物质使用行为关系的元分析（背景，非干预效应）"),
    "34677226": ("F1-mbrp-review-2021", "叙述性系统综述（13 研究；多数至少一项成瘾结局阳性；无合并效应量）"),
    "28153483": ("F1-substance-2017", "42 项研究；RCT 元分析报 small-to-large 效应（频率/严重度、渴求强度、压力严重度），摘要未给数字"),
    "15256293": ("F1-stress-2004", "MBSR 元分析（20/64 研究入选）：控制与非控制研究效应量约 0.5"),
    "19432513": ("F1-stress-2009", "MBSR 健康人综述（10 项低质量研究）：与无活性对照比为非特异效应；与结构等价干预比可能有特异效应"),
}


def build_f1():
    rows, seen = [], set()
    srcs = [("europepmc.json", "queries"), ("f1_search.json", "queries")]
    for fname, _ in srcs:
        p = os.path.join(RAW, "lit", fname)
        if not os.path.exists(p):
            continue
        d = json.load(open(p, encoding="utf-8"))
        for qk, v in d.get("queries", {}).items():
            for r in v.get("records", []) if isinstance(v, dict) else []:
                pmid = r.get("pmid", "")
                if pmid not in F1_KEYS or pmid in seen:
                    continue
                seen.add(pmid)
                key, note = F1_KEYS[pmid]
                year = r.get("year", r.get("pubYear", ""))
                rows.append([key, pmid, year, r.get("journal", ""),
                             r.get("title", ""), r.get("doi", ""), note, fname + ":" + qk, TODAY])
    with open(os.path.join(SRC, "f1_records.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["键", "PMID", "年", "期刊", "题名", "DOI", "摘要要点（数字照录）", "检索来源", "抓取日"])
        w.writerows(rows)
    print("  [f1_records.csv]", len(rows))


if __name__ == "__main__":
    build_cbeta()
    build_literature()
    build_f1()
