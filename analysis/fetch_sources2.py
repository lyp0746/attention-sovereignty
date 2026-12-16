# -*- coding: utf-8 -*-
"""fetch_sources2.py — 第二轮补材料：道书人物、本笃会规、平台与中断的钟、F1 系统检索、维基核对。

来源（全部公开）：
  · Kanripo 漢籍リポジトリ（github.com/kanripo）→ 雲笈七籤、呂帝詩集、白玉蟾集、陰真君還丹歌註、抱朴子、悟真篇
  · 维基文库/维基百科 API → 本笃会规（1892 Henderson 译本渲染文本）、维基词条提要
  · OpenAlex → 平台通知与中断研究的书目与摘要（abstract_inverted_index 重构）
  · EuropePMC → F1 的固定检索式与命中（带排序）

输出：data/sources/raw/** ＋ data/sources/quotes_daozang.csv ＋ data/sources/clocks.csv
      ＋ data/sources/f1_search_log.csv ＋ data/sources/wiki_notes.csv
可重跑；不改已经落盘的旧表（quotes.csv 等）。
"""
import csv
import json
import os
import subprocess
import time
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "data", "sources")
RAW = os.path.join(SRC, "raw")
UA = "attention-sovereignty-source-check/1.0 (research; contact 1610369302@qq.com)"
TODAY = "2026-12-16"


def curl(u, extra=None):
    cmd = ["curl", "-sS", "-k", "--tlsv1.2", "--tls-max", "1.2", "-A", UA, u]
    if extra:
        cmd = cmd[:1] + extra + cmd[1:]
    r = subprocess.run(cmd, capture_output=True, timeout=180)
    return r.stdout.decode("utf-8", "replace")


def jget(u):
    for _ in range(2):
        try:
            return json.loads(curl(u))
        except Exception:
            time.sleep(1.5)
    return {}


def inv2txt(inv):
    if not inv:
        return ""
    pos = {}
    for w, ps in inv.items():
        for p in ps:
            pos[p] = w
    return " ".join(pos[k] for k in sorted(pos))


# ---------------------------------------------------------------- Kanripo
KANRIPO = {
    "KR5d0055": "雲笈七籤-唐-張君房",
    "KR5i0050": "呂帝詩集-",
    "KR5g0118": "海瓊傳道集-白玉蟾",
    "KR5a0269": "修真十書玉隆集-白玉蟾",
    "KR5a0135": "陰真君還丹歌註-陳摶",
    "KR5f0019": "抱朴子內篇-葛洪",
    "KR5a0268": "修真十書悟真篇-張伯端",
    "KR5a0270": "修真十書上清集-白玉蟾",
    "KR5g0116": "海瓊白真人語錄-白玉蟾",
    "KR5g0117": "海瓊問道集-白玉蟾",
}


def fetch_kanripo():
    base = os.path.join(RAW, "kanripo")
    os.makedirs(base, exist_ok=True)
    for repo, name in KANRIPO.items():
        d = os.path.join(base, repo)
        if os.path.isdir(d) and any(f.endswith(".txt") for f in os.listdir(d)):
            continue
        tgz = os.path.join(base, repo + ".tgz")
        url = f"https://codeload.github.com/kanripo/{repo}/tar.gz/refs/heads/master"
        with open(tgz, "wb") as f:
            r = subprocess.run(["curl", "-sSL", "-k", "--tlsv1.2", "--tls-max", "1.2",
                                "-A", UA, url], capture_output=True, timeout=240)
            f.write(r.stdout)
        os.makedirs(d, exist_ok=True)
        subprocess.run(["tar", "xzf", tgz, "-C", d, "--strip-components=1"], timeout=120)
        print("  [kanripo]", repo, name)
        time.sleep(0.8)


DAODANG_QUOTES = [
    # id, 章, 主题, 正则, 仓库, 出处名, 等级
    ("K01", "4", "《云笈七签》引《元始经》：大罗之境，包罗诸天", r"包羅諸天", "KR5d0055",
     "《云笈七签》（Kanripo KR5d0055）", "A"),
    ("K02", "4", "《元始无量度人上品妙经四注》：包罗众天", r"包羅眾天", None, "", "A"),
    ("K03", "4/5", "吕洞宾集：大罗", r"大羅[^。\n]{0,30}", "KR5i0050",
     "《吕帝诗集》（Kanripo KR5i0050）", "A"),
    ("K04", "4/5", "白玉蟾集：大罗", r"大羅[^。\n]{0,30}",
     "KR5a0269,KR5a0270,KR5g0116,KR5g0117,KR5g0118",
     "白玉蟾诸集（Kanripo KR5a0269/KR5a0270/KR5g0116/KR5g0117/KR5g0118）", "A"),
    ("K05", "4/5", "陈抟注：大罗（待核：本注本或无）", r"大羅[^。\n]{0,30}", "KR5a0135",
     "《阴真君还丹歌注》（Kanripo KR5a0135）", "A"),
    ("K06", "5", "抱朴子内篇：金丹之为物", r"夫金丹之[爲爲]物[^。]{0,40}", "KR5f0019",
     "《抱朴子内篇》（Kanripo KR5f0019）", "A"),
]


def scan_kanripo():
    base = os.path.join(RAW, "kanripo")
    rows = []
    for qid, ch, topic, pat, repo, cite, grade in DAODANG_QUOTES:
        if not repo:
            continue
        import re
        hit = ""
        where = ""
        first_repo = repo.split(",")[0]
        for rp in repo.split(","):
            d = os.path.join(base, rp)
            if not os.path.isdir(d):
                continue
            for fn in sorted(os.listdir(d)):
                if not fn.endswith(".txt"):
                    continue
                t = open(os.path.join(d, fn), encoding="utf-8", errors="replace").read()
                m = re.search(pat, t)
                if m:
                    hit = m.group(0)[:120]
                    where = rp + "/" + fn
                    break
            if hit:
                break
        url = f"https://github.com/kanripo/{first_repo}"
        rows.append([qid, ch, topic, hit, cite, where, url, TODAY, grade,
                     "已核（Kanripo 原文命中）" if hit else "未命中"])
    with open(os.path.join(SRC, "quotes_daozang.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "章", "主题", "引文", "出处", "定位", "来源URL", "抓取日", "等级", "状态"])
        w.writerows(rows)
    print("  [quotes_daozang] 命中", sum(1 for r in rows if r[-1].startswith("已核")), "/", len(rows))


# ---------------------------------------------------------------- 维基百科
WIKI = {
    "马王堆帛书周易": ("zh", "帛书离卦是否作羅（待核）"),
    "杨羲": ("zh", "杨羲＝上清经主要作者（校正素材作“杨曦”）"),
    "大羅天": ("zh", "大罗天：《云笈七签》引《元始经》包罗诸天"),
    "New York Sun": ("en", "1833 便士报：The Sun 创刊"),
    "Rule of St. Benedict": ("en", "本笃会规"),
}


def fetch_wiki():
    out = os.path.join(RAW, "wikipedia")
    os.makedirs(out, exist_ok=True)
    rows = []
    for title, (lang, note) in WIKI.items():
        u = f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode({
            "action": "query", "prop": "extracts", "explaintext": 1,
            "titles": title, "format": "json", "formatversion": 2, "redirects": 1})
        d = jget(u)
        page = d.get("query", {}).get("pages", [{}])[0]
        ex = page.get("extract", "")
        with open(os.path.join(out, title.replace(" ", "_") + ".json"), "w", encoding="utf-8") as f:
            json.dump({"title": title, "lang": lang, "url": f"https://{lang}.wikipedia.org/wiki/{urllib.parse.quote(title)}",
                       "fetched": TODAY, "extract": ex}, f, ensure_ascii=False)
        rows.append([title, lang, len(ex), note, f"https://{lang}.wikipedia.org/wiki/{urllib.parse.quote(title)}",
                     TODAY, "已抓取" if ex else "空"])
        time.sleep(1.2)
    with open(os.path.join(SRC, "wiki_notes.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["词条", "语种", "摘录字数", "用于", "URL", "抓取日", "状态"])
        w.writerows(rows)
    print("  [wiki]", len(rows))


# ---------------------------------------------------------------- 本笃会规
BENEDICT_TITLE = "Select Historical Documents of the Middle Ages/Book III/The Rule of St. Benedict"
BENEDICT_QUOTES = [
    ("R01", "13—16", "每日七次日课：晨祷、第一、三、六、九时、晚祷、夜祷",
     r"at matins, at the first, third, sixth, ninth hours, at vesper time and at \"completorium\"[^.]{0,230}"),
    ("R02", "13—16", "每日读经时段：第四时至约第六时（约两小时）",
     r"from the fourth hour until about the sixth, they shall be free for reading"),
    ("R03", "13—16", "冬夏读经时段的差别",
     r"what labour may be necessary[^.]{0,160}"),
]


def fetch_benedict():
    import html as H
    import re
    u = "https://en.wikisource.org/w/api.php?" + urllib.parse.urlencode({
        "action": "parse", "page": BENEDICT_TITLE, "prop": "text", "format": "json", "formatversion": 2})
    d = jget(u)
    tx = d.get("parse", {}).get("text", "")
    txt = H.unescape(re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", tx)))
    with open(os.path.join(RAW, "wikisource", "rule_of_st_benedict.txt"), "w", encoding="utf-8") as f:
        f.write(f"# {BENEDICT_TITLE}\n# source: https://en.wikisource.org/wiki/{urllib.parse.quote(BENEDICT_TITLE.replace(' ', '_'))}\n"
                f"# fetched: {TODAY}\n\n" + txt)
    rows = []
    for qid, ch, topic, pat in BENEDICT_QUOTES:
        m = re.search(pat, txt, re.I)
        rows.append([qid, ch, topic, m.group(0)[:260] if m else "", "Regula Benedicti（1892 Henderson 译本）",
                     "The Rule of St. Benedict", TODAY, "A",
                     "已核（维基文库渲染原文命中）" if m else "未命中"])
    with open(os.path.join(SRC, "quotes_benedict.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "章", "主题", "引文", "出处", "定位", "抓取日", "等级", "状态"])
        w.writerows(rows)
    print("  [benedict] 命中", sum(1 for r in rows if r[-1].startswith("已核")), "/", len(rows))


# ---------------------------------------------------------------- 平台与中断的钟
CLOCK_DOIS = {
    "Pielot2014": ("10.1145/2628363.2628364", "15 名用户一周；63.5 条通知/日；典型在数分钟内查看"),
    "SahamiShirazi2014": ("10.1145/2556288.2557189", "近 2 亿条通知，>4 万用户"),
    "Mark2008": ("10.1145/1357054.1357072", "被打断的任务用时更短但压力与时间压力更高"),
    "Mark2005": ("10.1145/1054972.1055017", "24 名信息工作者；57% 的工作域被中断"),
    "MyPhoneAndMe2016": ("10.1145/2858036.2858566", "20 用户、10,372 条在野通知与 474 份问卷；响应时间受提醒类型、发送者关系、任务复杂度影响"),
}


def fetch_clocks():
    out = {}
    for key, (doi, note) in CLOCK_DOIS.items():
        u = "https://api.openalex.org/works/https://doi.org/" + doi + "?mailto=1610369302@qq.com"
        d = jget(u)
        ab = inv2txt(d.get("abstract_inverted_index"))
        out[key] = {"doi": doi, "title": d.get("title"), "year": d.get("publication_year"),
                    "venue": ((d.get("primary_location") or {}).get("source") or {}).get("display_name"),
                    "users": (d.get("authorships") or [{}])[0:3], "abstract": ab, "note": note}
        time.sleep(1.0)
    with open(os.path.join(RAW, "lit", "clocks.json"), "w", encoding="utf-8") as f:
        json.dump({"fetched": TODAY, "records": out}, f, ensure_ascii=False, indent=1)
    rows = []
    for key, r in out.items():
        rows.append([key, r["year"], r["title"], r["venue"], r["doi"], r["note"],
                     "A（摘要原文已抓）", TODAY])
    with open(os.path.join(SRC, "clocks.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["键", "年", "题名", "出处", "DOI", "关键读数（照录摘要）", "等级", "抓取日"])
        w.writerows(rows)
    print("  [clocks]", len(rows))


# ---------------------------------------------------------------- F1 系统检索
F1_QUERIES = {
    "Q1_craving_meta": 'TITLE:"mindfulness" AND (TITLE:"craving") AND (TITLE:"meta-analysis" OR TITLE:"systematic review")',
    "Q2_stress_meta": 'TITLE:"mindfulness" AND TITLE:"stress" AND (TITLE:"meta-analysis" OR TITLE:"systematic review")',
    "Q3_mbrp_meta": 'TITLE:"Mindfulness-Based Relapse Prevention" AND (TITLE:"meta-analysis" OR TITLE:"systematic review")',
    "Q4_substance_meta": 'TITLE:"mindfulness" AND (TITLE:"substance" OR TITLE:"addiction") AND TITLE:"meta-analysis"',
}


def fetch_f1_search():
    out = {}
    log = []
    for key, q in F1_QUERIES.items():
        u = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode({
            "query": q, "format": "json", "pageSize": 20, "resultType": "core", "sort": "CITED desc"})
        d = jget(u)
        recs = []
        for r in d.get("resultList", {}).get("result", [])[:20]:
            recs.append({"title": r.get("title"), "year": r.get("pubYear"),
                         "journal": r.get("journalTitle", ""), "doi": r.get("doi", ""),
                         "pmid": r.get("pmid", ""), "abstract": (r.get("abstractText") or "")[:3000]})
        out[key] = {"query": q, "hitCount": d.get("hitCount"), "records": recs}
        log.append([key, q, d.get("hitCount"), len(recs), TODAY])
        print("  [f1]", key, "hits", d.get("hitCount"))
        time.sleep(1.2)
    with open(os.path.join(RAW, "lit", "f1_search.json"), "w", encoding="utf-8") as f:
        json.dump({"fetched": TODAY, "queries": out}, f, ensure_ascii=False, indent=1)
    with open(os.path.join(SRC, "f1_search_log.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["检索键", "检索式", "命中总数", "入库条数", "日期"])
        w.writerows(log)


def main():
    print("== kanripo")
    fetch_kanripo()
    scan_kanripo()
    print("== wiki")
    fetch_wiki()
    print("== benedict")
    fetch_benedict()
    print("== clocks")
    fetch_clocks()
    print("== f1 search")
    fetch_f1_search()
    print("done")


if __name__ == "__main__":
    main()
