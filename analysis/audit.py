# -*- coding: utf-8 -*-
"""audit.py — 《注意力的主权》结构与引用校对。

输出：校对清单.md 与 analysis/results/audit.json

检查项（沿用系列体例）：
  A1 标题层级与编号（h1/h2/h3/h4 数量、h3 id 的章号是否与所在章一致、h4 是否挂在所属节、重复 id）
  A2 图：img.fig 引用是否存在；封面 assets/svg/cover.svg 是否存在且为合法 XML
  A3 表：table.nat 与 caption.cap 的数量；有表无题
  A4 等级标注：〔A／甲〕〔B／乙〕〔C／丙〕计数；检查是否残留减号档 A−／B−／甲−／乙−
  A5 交叉引用：第 N 章是否越界（1—24）；第 x.y 节是否存在；附录 B—F 与登记簿 F1—F6
  A6 文本卫生：未转义的 &、字面 \\n、空段落、引文之外的繁体残留、禁词
"""
import glob
import html
import json
import os
import re
from collections import Counter

BOOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(BOOK, "source")
OUT = os.path.join(BOOK, "analysis", "results")
os.makedirs(OUT, exist_ok=True)

FILES = sorted(glob.glob(os.path.join(SOURCE, "*.html")))
CHAPTERS = [p for p in FILES if re.search(r"ch\d{2}\.html$", p)]
N_CH = len(CHAPTERS)

# 繁体残留检查表（只在引文之外扫；引文里的古籍原字不算）
TRAD = ["症狀", "治療", "科學", "歷史", "隨時", "哪種", "為什麼",
        "這個", "發現", "應該", "選擇", "關係", "問題", "實現", "數據",
        "網絡", "機構", "語言", "意義", "意識", "記憶", "遺忘", "錯誤",
        "認為", "他們", "後來", "裡面", "變化", "還是", "系統", "專業",
        "服務", "人員", "什麼", "怎麼", "已經", "經驗", "證據", "無法"]

BAN = ["必然", "注定", "不可避免", "无法消除", "死路", "无可挽回",
       "必然失败", "必然崩溃", "注定失败", "注定崩溃"]


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def text(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h))


R = {}
report = []

# ---------------------------------------------------------------- A1 标题
h1 = h2 = h3 = h4 = 0
ids = []
head_err = []
for p in FILES:
    s = read(p)
    h1 += len(re.findall(r"<h1\b", s))
    h2 += len(re.findall(r"<h2\b", s))
    h3 += len(re.findall(r"<h3\b", s))
    h4 += len(re.findall(r"<h4\b", s))
    ids += re.findall(r'id="([^"]+)"', s)

    if re.search(r"ch\d{2}\.html$", p):
        n = int(re.search(r"ch(\d{2})", p).group(1))
        cur = None
        for m in re.finditer(r'<h3 id="sec(\d+)-(\d+)">|<h4>(\d+)\.(\d+)\.(\d+)　', s):
            if m.group(1):
                cur = (int(m.group(1)), int(m.group(2)))
                if cur[0] != n:
                    head_err.append((os.path.basename(p), "h3 章号不符", cur))
            else:
                x, y, z = int(m.group(3)), int(m.group(4)), int(m.group(5))
                if cur != (x, y):
                    head_err.append((os.path.basename(p), "h4 不在所属节", (x, y, z), cur))

dup_ids = [k for k, v in Counter(ids).items() if v > 1]
R["A1_headings"] = {"h1": h1, "h2": h2, "h3": h3, "h4": h4,
                    "ids": len(ids), "dup_ids": dup_ids, "errors": head_err}
report.append(("A1 标题与编号",
               f"h1={h1}，h2={h2}，h3={h3}，h4={h4}；重复 id={dup_ids or '无'}；编号错误={head_err or '无'}"))

# ---------------------------------------------------------------- A2 图
fig_refs, fig_missing = [], []
for p in FILES:
    s = read(p)
    for m in re.finditer(r'<img class="fig" src="([^"]+)"', s):
        src = m.group(1)
        fig_refs.append((os.path.basename(p), src))
        if not os.path.exists(os.path.join(BOOK, src)):
            fig_missing.append(src)
cover = os.path.join(BOOK, "assets", "svg", "cover.svg")
cover_ok = False
cover_msg = "缺 cover.svg"
if os.path.exists(cover):
    try:
        import xml.etree.ElementTree as ET
        ET.parse(cover)
        cover_ok = True
        cover_msg = f"cover.svg 存在，XML 合法（{os.path.getsize(cover)} 字节）"
    except Exception as e:  # noqa: BLE001
        cover_msg = f"cover.svg XML 错误：{e}"
R["A2_figures"] = {"img_figs": len(fig_refs), "missing": fig_missing,
                   "cover_ok": cover_ok, "cover": cover_msg}
report.append(("A2 图",
               f"正文 img.fig={len(fig_refs)} 幅；缺失={fig_missing or '无'}；封面：{cover_msg}"))

# ---------------------------------------------------------------- A3 表
tab_nums, tab_nocap = [], []
for p in FILES:
    s = read(p)
    tables = re.findall(r'<table class="nat">', s)
    caps = re.findall(r'<caption class="cap"><b>表\s*([0-9A-Z.]+)', s)
    tab_nums += caps
    if len(tables) > len(caps):
        tab_nocap.append((os.path.basename(p), len(tables), len(caps)))
R["A3_tables"] = {"captions": len(tab_nums), "missing_caption": tab_nocap}
report.append(("A3 表", f"表题 {len(tab_nums)} 个；无表题={tab_nocap or '无'}"))

# ---------------------------------------------------------------- A4 等级
grade = Counter()
minus = []
for p in FILES:
    s = text(read(p))
    name = os.path.basename(p)
    grade["A"] += len(re.findall(r"〔A[／/]甲", s))
    grade["B"] += len(re.findall(r"〔B[／/]乙", s))
    grade["C"] += len(re.findall(r"〔C[／/]丙", s))
    for mark in ("A−", "B−", "甲−", "乙−"):
        n = 0
        for m in re.finditer(re.escape(mark), s):
            ctx = s[max(0, m.start() - 24):m.start()]
            if "原 " in ctx or "归一" in ctx or "记作" in ctx:
                continue        # 说明旧档的文字，不算残留
            n += 1
        if n:
            minus.append((name, mark, n))
R["A4_grades"] = dict(grade)
R["A4_minus_marks"] = minus
report.append(("A4 等级标注",
               f"〔A／甲〕={grade['A']}，〔B／乙〕={grade['B']}，〔C／丙〕={grade['C']}；减号档残留={minus or '无'}"))

# ---------------------------------------------------------------- A5 交叉引用
bad_ref = []
secs = set()
for p in CHAPTERS:
    s = read(p)
    for m in re.finditer(r'<h3[^>]*>\s*(\d+)\.(\d+)', s):
        secs.add((int(m.group(1)), int(m.group(2))))

for p in FILES:
    s = text(read(p))
    name = os.path.basename(p)
    for m in re.finditer(r"第\s*(\d+)\s*章", s):
        n = int(m.group(1))
        if n < 1 or n > N_CH:
            # 《本笃会规》的章号（第 16／47／48 章）出现在读会规的章里，不属本书章号
            if ("会规" in s) or ("本笃" in s) or ("Regula" in s):
                continue
            bad_ref.append((name, m.group(0), "章号越界"))
    for m in re.finditer(r"第\s*(\d+)\.(\d+)\s*节", s):
        a, b = int(m.group(1)), int(m.group(2))
        if (a, b) not in secs:
            bad_ref.append((name, m.group(0), "节号不存在"))

# 附录字母与登记簿编号
appx = sorted(os.path.basename(p) for p in FILES if os.path.basename(p).startswith("appendix_"))
F_nums = set()
for p in FILES:
    if os.path.basename(p).startswith("appendix_"):
        s = read(p)
        F_nums |= set(re.findall(r'>\s*(F\d[a-z]?)\s*<', s))
R["A5_refs"] = {"bad": bad_ref, "appendix_files": appx,
                "F_ids": sorted(F_nums)}
report.append(("A5 交叉引用",
               f"越界/不存在={bad_ref or '无'}；附录文件={appx}；登记簿编号={sorted(F_nums)}"))

# ---------------------------------------------------------------- A6 文本卫生
hyg = []
QUOTE = re.compile(r"“[^”]*”")
for p in FILES:
    s = read(p)
    name = os.path.basename(p)
    if "\\n" in s:
        hyg.append((name, "字面 \\n"))
    if re.search(r"&(?!amp;|lt;|gt;|quot;|#)", s):
        hyg.append((name, "未转义 &"))
    if "<p></p>" in s:
        hyg.append((name, "空段落"))
    plain = QUOTE.sub("", s)          # 引文（古籍原字）不查繁体
    for w in TRAD:
        if w in plain:
            hyg.append((name, "繁体残留 " + w))
    t = text(plain)
    for w in BAN:
        for m in re.finditer(re.escape(w), t):
            if "禁词" in t[max(0, m.start() - 60):m.start()]:
                continue
            hyg.append((name, "禁词 " + w))
            break
R["A6_hygiene"] = hyg
report.append(("A6 文本卫生", f"问题={hyg or '无'}"))

# ---------------------------------------------------------------- 写出
with open(os.path.join(OUT, "audit.json"), "w", encoding="utf-8") as f:
    json.dump(R, f, ensure_ascii=False, indent=2)

lines = ["# 校对清单", "",
         f"扫描文件：{len(FILES)} 个（章 {len(CHAPTERS)} 个）", ""]
for name, msg in report:
    lines.append(f"- **{name}**：{msg}")
lines.append("")
lines.append("> 本清单由 `analysis/audit.py` 生成；A4 为近似计数，只用于看比例，不作为精确统计。"
             "A6 的繁体检查只在引号外扫（引文里的古籍原字按原样保留）。")
with open(os.path.join(BOOK, "校对清单.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines))
