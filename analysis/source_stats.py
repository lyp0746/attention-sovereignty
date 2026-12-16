# -*- coding: utf-8 -*-
"""source_stats.py — 对起稿素材做可复算的统计，落 data/derived/。

输入：data/raw/罗字上古本义_快照2026-12-16.md
输出：
  data/derived/material-stats.json   结构、字数、引源、分层
  data/derived/domains.csv           引源域名分类
  data/derived/author-questions-21-55.md  作者原话（第 21—55 轮提问，逐字）
可重跑；不改素材原文件。
"""
import csv
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "data", "raw", "罗字上古本义_快照2026-12-16.md")
OUT = os.path.join(ROOT, "data", "derived")
os.makedirs(OUT, exist_ok=True)
TODAY = "2026-12-16"

CN = re.compile(r"[\u4e00-\u9fff]")

CATEGORY = [
    ("百科/聚合", ["baike.baidu", "baijiahao", "mooc1.chaoxing", "book.qq", "m.zhangyue",
                   "m.163.com", "m.people.cn", "m.thepaper.cn", "appt.chinajiandu", "lius.cc",
                   "china.com", "m.zhangyue"]),
    ("学术/机构", ["academic.oup", "direct.mit", "dlnext.acm", "cambridge", "oup",
                   "springer", "wiley", "tandfonline", "taylorfrancis", "frontiersin",
                   "journals", "kci.go.kr", "jams.or.kr", "khi.phil-fak", "core.ac.uk",
                   "wanfangdata", "coaa.istic", "fh.pku.edu", "ftp.hist.pku", "iwr.cssn",
                   "las.sinica", "m2.mtmt.hu", "journalofyogastudies", "org.tw"]),
    ("宗教/典籍", ["cbetaonline", "daizhige", "dao.crs.cuhk", "daoist.org", "dao.china",
                   "huayen", "indra.huayen", "shidianguji", "fdgwz", "dflt.qdu",
                   "blackwells", "encykorea.aks"]),
    ("官方/数据库", ["clinicaltrials.gov", "zenodo.org", "archive.eurekalert", "blogs.lse"]),
]


def classify(host):
    h = host.lower()
    for name, pats in CATEGORY:
        for p in pats:
            if p in h:
                return name
    return "其他"


def main():
    text = open(RAW, encoding="utf-8").read()
    # 轮次
    turns = re.findall(r"## 🧑 提问 (\d+)\n\n(.*?)\n\n---\n\n## 🤖 回答 \1\n\n(.*?)(?=\n---\n\n## 🧑 提问|\n---\n\n> 📊|\Z)",
                       text, re.S)
    q_cn = sum(len(CN.findall(q)) for _, q, _ in turns)
    a_cn = sum(len(CN.findall(a)) for _, _, a in turns)
    think = re.findall(r"<details>\n<summary>💭 思考过程</summary>\n\n(.*?)\n\n</details>", text, re.S)
    think_cn = sum(len(CN.findall(t)) for t in think)
    urls = re.findall(r"https?://([^/\s)]+)", text)
    dom = Counter(urls)
    hosts_total = len(re.findall(r"https?://", text))
    per_turn = []
    for no, q, a in turns:
        n = int(no)
        per_turn.append({
            "turn": n,
            "q_cn": len(CN.findall(q)),
            "a_cn": len(CN.findall(a)),
            "urls": len(re.findall(r"https?://", a)),
            "has_think": "<details>" in a,
            "block": "二手转述（1—20）" if n <= 20 else "作者还原与框架（21—55）",
        })
    stats = {
        "snapshot": os.path.basename(RAW),
        "snapshot_date": TODAY,
        "turns": len(turns),
        "cn": {"questions": q_cn, "answers": a_cn, "thinking_blocks": think_cn,
               "total_hanzi": len(CN.findall(text))},
        "urls": hosts_total,
        "distinct_hosts": len(dom),
        "thinking_blocks": len(think),
        "blocks": {
            "1-20": {k: sum(x[k] for x in per_turn if x["turn"] <= 20) for k in ("q_cn", "a_cn", "urls")},
            "21-55": {k: sum(x[k] for x in per_turn if x["turn"] > 20) for k in ("q_cn", "a_cn", "urls")},
        },
        "per_turn": per_turn,
    }
    with open(os.path.join(OUT, "material-stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, "domains.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["域名", "次数", "类目"])
        cls = Counter()
        for h, c in dom.most_common():
            k = classify(h)
            cls[k] += c
            w.writerow([h, c, k])
        w.writerow(["【合计】", sum(dom.values()), ""])
        for k, c in cls.most_common():
            w.writerow(["【类目】" + k, c, ""])
    # 作者原话
    lines = ["# 作者原话：第 21—55 轮提问（逐字）", "",
             "> 源：data/raw/罗字上古本义_快照2026-12-16.md　·　只取提问，不改一字；标点照录。",
             "> 这是本书论点的直接来源（C 级构造的原话），不是二手引文。", ""]
    for no, q, a in turns:
        if int(no) > 20:
            lines.append(f"**第 {no} 轮**　{q.strip()}")
            lines.append("")
    with open(os.path.join(OUT, "author-questions-21-55.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("turns", len(turns), "hanzi", stats["cn"]["total_hanzi"], "urls", hosts_total,
          "hosts", len(dom), "blocks", stats["blocks"])


if __name__ == "__main__":
    main()
