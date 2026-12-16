# -*- coding: utf-8 -*-
"""fetch_sources.py — 拉取一手文本与文献元数据，落到 data/sources/。

来源三类，全部公开可复核：
  1) 中文古籍：中文维基文库 API（字书、经、史、子、道书），抓原始 wikitext 存 raw/wikisource/
  2) 佛典：CBETA 全文检索 API（cbdata.dila.edu.tw），存 raw/cbeta/
  3) 文献元数据：Crossref / OpenAlex / EuropePMC，存 raw/lit/

用法：python analysis/fetch_sources.py
输出：data/sources/raw/**（原始快照）＋ data/sources/quotes.csv（古籍引文核对表）
所有抓取带 UA 与 1.2 秒间隔；重跑只覆盖 raw 与 csv，不改手写文件。
"""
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

for d in ("wikisource", "cbeta", "lit"):
    os.makedirs(os.path.join(RAW, d), exist_ok=True)


def curl(url, extra=None):
    cmd = ["curl", "-sS", "-k", "--tlsv1.2", "--tls-max", "1.2", "-A", UA, url]
    if extra:
        cmd = cmd[:1] + extra + cmd[1:]
    r = subprocess.run(cmd, capture_output=True, timeout=90)
    return r.stdout.decode("utf-8", "replace")


def jget(url):
    for attempt in range(3):
        t = curl(url)
        try:
            return json.loads(t)
        except Exception:
            time.sleep(2.5)
    return {}


# ---------------------------------------------------------------- 维基文库
WS_API = "https://zh.wikisource.org/w/api.php?"

WS_PAGES = {
    # slug: (title, 用途)
    "尔雅": ("爾雅", "《尔雅·释器》鸟罟谓之罗"),
    "周易泰": ("周易/泰", "泰卦卦辞与彖传"),
    "周易离": ("周易/離", "离卦（对照帛书离作羅）"),
    "庄子天下": ("莊子/天下", "主之以太一"),
    "吕氏春秋卷五": ("呂氏春秋/卷五", "大乐篇：万物所出，造于太一"),
    "楚辞九歌": ("九歌", "东皇太一"),
    "史记封禅书": ("史記 (維基文庫點校本)/卷028", "封禅书：太一神祀"),
    "抱朴子卷四": ("抱朴子/卷04", "金丹"),
    "抱朴子卷八": ("抱朴子/卷08", "释滞"),
    "度人经四注2": ("元始無量度人上品妙經四註/2", "大罗天释名：包罗众天"),
    "悟真篇": ("悟真篇", "内丹火候"),
    "钟吕传道集": ("鍾呂傳道集", "内丹火候（钟吕）"),
    "规中指南": ("規中指南", "内丹火候（规中指南）"),
    "山海经大荒西经": ("山海經/大荒西經", "灵山十巫：巫罗"),
}
WS_JUAN = ["說文解字/%02d" % i for i in range(1, 15)]


def ws_content(title):
    u = WS_API + urllib.parse.urlencode({
        "action": "query", "prop": "revisions", "rvprop": "content",
        "rvslots": "main", "titles": title, "format": "json", "formatversion": 2})
    d = jget(u)
    try:
        page = d["query"]["pages"][0]
        if "missing" in page:
            return None
        return page["revisions"][0]["slots"]["main"]["content"]
    except Exception:
        return None


def fetch_wikisource():
    saved = {}
    for slug, (title, _) in WS_PAGES.items():
        t = ws_content(title)
        if t:
            with open(os.path.join(RAW, "wikisource", slug + ".txt"), "w", encoding="utf-8") as f:
                f.write(f"# {title}\n# source: https://zh.wikisource.org/wiki/{urllib.parse.quote(title)}\n# fetched: {TODAY}\n\n" + t)
            saved[slug] = t
        else:
            print("  [ws] 缺失:", title)
        time.sleep(1.2)
    for title in WS_JUAN:
        t = ws_content(title)
        if t:
            with open(os.path.join(RAW, "wikisource", title.replace("/", "_") + ".txt"), "w", encoding="utf-8") as f:
                f.write(f"# {title}\n# fetched: {TODAY}\n\n" + t)
            saved[title] = t
        time.sleep(1.0)
    return saved


# 引文核对表：(id, 章, 主题, 引文正则, 指向的 raw 文件, 出处, 来源URL, 等级)
QUOTES = [
    ("Q01", "2", "罗的本义：捕鸟的网", r"鳥罟謂之羅", "尔雅",
     "《尔雅·释器》", "https://zh.wikisource.org/wiki/爾雅", "A"),
    ("Q02", "2", "《说文》：罗，以丝罟鸟", r"以絲罟鳥也[^\n]{0,40}", "說文解字",
     "《说文解字》网部", "https://zh.wikisource.org/wiki/說文解字", "A"),
    ("Q03", "2", "《说文》：大，象人形", r"天大[，、]地大[，、]人亦大[^\n]{0,40}", "說文解字",
     "《说文解字》大部", "https://zh.wikisource.org/wiki/說文解字", "A"),
    ("Q04", "2", "《说文》：泰，滑也", r"泰：滑也[^\n]{0,30}", "說文解字",
     "《说文解字》水部", "https://zh.wikisource.org/wiki/說文解字", "A"),
    ("Q05", "3", "庄子：主之以太一", r"主之以太一", "庄子天下",
     "《庄子·天下》", "https://zh.wikisource.org/wiki/莊子/天下", "A"),
    ("Q06", "3", "吕氏春秋：万物所出，造于太一", r"萬物所出[，、]造於太一", "吕氏春秋卷五",
     "《吕氏春秋·大乐》", "https://zh.wikisource.org/wiki/呂氏春秋/卷五", "A"),
    ("Q07", "3", "泰卦：天地交而万物通", r"天地交而萬物通", "周易泰",
     "《周易·泰·彖》", "https://zh.wikisource.org/wiki/周易/泰", "A"),
    ("Q08", "3", "东皇太一", r"東皇太一", "楚辞九歌",
     "《楚辞·九歌·东皇太一》", "https://zh.wikisource.org/wiki/九歌", "A"),
    ("Q09", "3", "史记：太一神祀（薄诱忌奏祠太一方）", r"祠太一|太一壇|太一祠|亳人薄誘忌", "史记封禅书",
     "《史记·封禅书》", "https://zh.wikisource.org/wiki/史記_(維基文庫點校本)/卷028", "A"),
    ("Q10", "4", "大罗天释名：包罗众天", r"包羅眾天", "度人经四注2",
     "《元始无量度人上品妙经四注》卷二", "https://zh.wikisource.org/wiki/元始無量度人上品妙經四註/2", "A"),
    ("Q11", "5", "抱朴子·金丹（外丹为大要）", r"[余餘]考覽養性之書[^。]{0,70}。", "抱朴子卷四",
     "《抱朴子内篇·金丹》", "https://zh.wikisource.org/wiki/抱朴子/卷04", "A"),
    ("Q12", "6", "悟真篇：火候", r"火候[^\n]{0,50}", "悟真篇",
     "《悟真篇》", "https://zh.wikisource.org/wiki/悟真篇", "A"),
    ("Q13", "6", "钟吕传道集：火候", r"火候[^\n]{0,60}", "钟吕传道集",
     "《钟吕传道集》", "https://zh.wikisource.org/wiki/鍾呂傳道集", "A"),
    ("Q14", "6", "规中指南：传药不传火", r"聖人傳藥不傳火[^\n]{0,40}", "规中指南",
     "《规中指南》", "https://zh.wikisource.org/wiki/規中指南", "A"),
    ("Q15", "2", "灵山十巫：巫罗", r"巫謝、巫羅十巫，從此升降，百藥爰在。", "山海经大荒西经",
     "《山海经·大荒西经》", "https://zh.wikisource.org/wiki/山海經/大荒西經", "A"),
]


def extract_quotes(saved_ws, saved_juan):
    rows = []
    texts = dict(saved_ws)
    for title, t in saved_juan.items():
        texts[title] = t
    for qid, ch, topic, pat, slug, cite, url, grade in QUOTES:
        hay = texts.get(slug)
        if hay is None:
            if slug == "說文解字":
                hay = "\n".join(saved_juan.get(t, "") for t in saved_juan)
            else:
                hay = ""
        m = re.search(pat, hay or "")
        quote = m.group(0)[:120] if m else ""
        status = "已核（维基文库原文命中）" if m else "未命中"
        # 《说文》命中定位到具体卷
        loc = ""
        if m and slug == "說文解字":
            for title in sorted(saved_juan):
                if re.search(pat, saved_juan[title]):
                    loc = title
                    break
        rows.append([qid, ch, topic, quote, cite, loc or "", url, TODAY, grade, status])
    out = os.path.join(SRC, "quotes.csv")
    with open(out, "w", encoding="utf-8") as f:
        f.write("id,章,主题,引文,出处,定位,来源URL,抓取日,等级,状态\n")
        for r in rows:
            f.write(",".join('"%s"' % str(x).replace('"', '""') for x in r) + "\n")
    print("  [quotes] ->", out, "命中", sum(1 for r in rows if r[-1].startswith("已核")), "/", len(rows))
    return rows


# ---------------------------------------------------------------- CBETA
CBETA = "https://cbdata.dila.edu.tw/stable/search?q="
CBETA_TERMS = {
    "摩羅": ("摩羅", "Māra 音译；魔罗"),
    "因陀羅網": ("因陀羅網", "因陀罗网（华严）"),
    "灌頂": ("灌頂", "灌顶（密教授权）"),
}


def fetch_cbeta():
    res = {}
    for key, (term, note) in CBETA_TERMS.items():
        url = CBETA + urllib.parse.quote(term)
        t = curl(url)
        try:
            d = json.loads(t)
        except Exception:
            d = {}
        with open(os.path.join(RAW, "cbeta", key + ".json"), "w", encoding="utf-8") as f:
            json.dump({"term": term, "note": note, "url": url, "fetched": TODAY, "data": d},
                      f, ensure_ascii=False)
        res[key] = d.get("num_found", 0)
        print("  [cbeta]", term, "hits:", res[key])
        time.sleep(1.2)
    return res


# ---------------------------------------------------------------- 文献元数据
CROSSREF_DOIS = [
    "10.4324/9781003401575-10",   # Boullier: drift in attention regimes (chapter)
    "10.4324/9780429328480-3",    # Jones: Attention (chapter)
]


def fetch_crossref():
    out = {}
    for doi in CROSSREF_DOIS:
        u = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
        d = jget(u)
        msg = d.get("message", {})
        out[doi] = {
            "title": (msg.get("title") or [""])[0],
            "container": (msg.get("container-title") or [""])[0],
            "publisher": msg.get("publisher", ""),
            "year": (msg.get("issued", {}).get("date-parts") or [[None]])[0][0],
            "authors": [" ".join(x for x in (a.get("given"), a.get("family")) if x)
                        for a in msg.get("author", [])],
            "type": msg.get("type", ""),
        }
        print("  [crossref]", doi, out[doi]["title"][:60])
        time.sleep(1.2)
    with open(os.path.join(RAW, "lit", "crossref.json"), "w", encoding="utf-8") as f:
        json.dump({"fetched": TODAY, "records": out}, f, ensure_ascii=False, indent=1)
    return out


def fetch_openalex():
    queries = {
        "attention_merchants": "The Attention Merchants Tim Wu",
        "suspensions_of_perception": "Suspensions of Perception Crary",
        "attention_distraction_duttlinger": "Attention and Distraction in Modern German Literature Duttlinger",
        "scenes_of_attention": "Scenes of Attention Essays on Mind Time and the Senses",
    }
    out = {}
    for key, q in queries.items():
        u = "https://api.openalex.org/works?search=" + urllib.parse.quote(q) + "&per_page=5&mailto=1610369302@qq.com"
        d = jget(u)
        recs = []
        for r in d.get("results", [])[:5]:
            recs.append({"title": r.get("title"), "year": r.get("publication_year"),
                         "doi": r.get("doi"), "type": r.get("type"),
                         "venue": ((r.get("primary_location") or {}).get("source") or {}).get("display_name")
                         if r.get("primary_location") else None})
        out[key] = recs
        print("  [openalex]", key, (recs[0]["title"] if recs else "-")[:70])
        time.sleep(1.2)
    with open(os.path.join(RAW, "lit", "openalex.json"), "w", encoding="utf-8") as f:
        json.dump({"fetched": TODAY, "queries": queries, "records": out}, f, ensure_ascii=False, indent=1)
    return out


EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
EPMC_QUERIES = {
    "f1_mbrp_meta": 'TITLE:"Mindfulness-Based Relapse Prevention for Substance Use Disorders"',
    "f1_craving_meta": 'TITLE:"mindfulness" AND TITLE:"craving" AND TITLE:"meta-analysis"',
    "f1_sud_meta": 'TITLE:"mindfulness" AND TITLE:"substance use" AND TITLE:"meta-analysis"',
    "f1_stress_meta": 'TITLE:"mindfulness" AND TITLE:"stress" AND TITLE:"meta-analysis"',
    "f1_stress_khoury": 'AUTH:"Khoury B" AND TITLE:"mindfulness" AND TITLE:"stress"',
    "f1_bowen_rct": 'TITLE:"mindfulness-based relapse prevention" AND TITLE:"randomized"',
}


def fetch_epmc():
    out = {}
    for key, q in EPMC_QUERIES.items():
        u = EPMC + urllib.parse.urlencode({
            "query": q, "format": "json", "pageSize": 12, "resultType": "core"})
        d = jget(u)
        recs = []
        for r in d.get("resultList", {}).get("result", [])[:10]:
            recs.append({
                "title": r.get("title"),
                "authors": r.get("authorString", "")[:120],
                "journal": (r.get("journalInfo") or {}).get("journal", {}).get("title", ""),
                "year": r.get("pubYear"),
                "doi": r.get("doi", ""),
                "pmid": r.get("pmid", ""),
                "abstract": (r.get("abstractText") or "")[:3200],
            })
        out[key] = {"query": q, "hitCount": d.get("hitCount"), "records": recs}
        print("  [epmc]", key, "hits:", d.get("hitCount"), "saved:", len(recs))
        time.sleep(1.2)
    with open(os.path.join(RAW, "lit", "europepmc.json"), "w", encoding="utf-8") as f:
        json.dump({"fetched": TODAY, "queries": out}, f, ensure_ascii=False, indent=1)
    return out


def main():
    print("== wikisource")
    ws = fetch_wikisource()
    juan = {}
    for title in WS_JUAN:
        p = os.path.join(RAW, "wikisource", title.replace("/", "_") + ".txt")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                juan[title] = f.read()
    extract_quotes(ws, juan)
    print("== cbeta")
    fetch_cbeta()
    print("== crossref")
    fetch_crossref()
    print("== openalex")
    fetch_openalex()
    print("== europepmc")
    fetch_epmc()
    print("done")


if __name__ == "__main__":
    main()
