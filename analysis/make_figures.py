# -*- coding: utf-8 -*-
"""make_figures.py — 《注意力的主权》全部矢量插图（确定性生成）。

输出：assets/svg/fig-*.svg（18 幅）。
风格与系列一致：白底、微软雅黑、标题居中、统一配色；每图一个主张。
图只作定性示意或照录既有读数，数据出处见图注与正文表注。
"""
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "assets", "svg")
os.makedirs(OUT, exist_ok=True)

INK, GRY = "#1a1a1a", "#666666"
BLU, GRN, ORG, RED, GLD, PNK = "#2f6db0", "#2e7d32", "#ef6c00", "#c62828", "#b8862f", "#8e5a9c"
FONT = "Microsoft YaHei, PingFang SC, SimHei, sans-serif"


def head(w, h, title, sub=None):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONT}">',
         f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
         '<defs><marker id="ar" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto">'
         '<path d="M0,0 L7,3 L0,6 Z" fill="#666666"/></marker></defs>',
         f'<text x="{w/2:.0f}" y="36" text-anchor="middle" font-size="20" font-weight="bold" fill="{INK}">{title}</text>']
    if sub:
        s.append(f'<text x="{w/2:.0f}" y="58" text-anchor="middle" font-size="12" fill="{GRY}">{sub}</text>')
    return s


def box(x, y, w, h, fill="#f5f7fa", stroke=BLU, rx=8, sw=1.4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def txt(x, y, t, size=13, fill=INK, anchor="middle", weight="normal"):
    t = str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}">{t}</text>'


def arrow(x1, y1, x2, y2, color=GRY, sw=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"{d} marker-end="url(#ar)"/>'


def save(name, parts):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write("\n".join(parts) + "\n</svg>\n")


def fig01():
    s = head(760, 420, "注意力：三层争一份有限预算", "图 1.1　定性示意（构造，C）")
    cols = [("身体技术层", ["上界", "疲劳", "修复"], BLU), ("宗教编码层", ["命名", "次第", "闭环"], GRN),
            ("政治经济层", ["钟", "价", "账"], ORG)]
    for i, (name, items, col) in enumerate(cols):
        x = 55 + i * 235
        s.append(box(x, 85, 200, 185, "#ffffff", col))
        s.append(txt(x + 100, 114, name, 15, col, weight="bold"))
        for j, it in enumerate(items):
            s.append(box(x + 28, 132 + j * 42, 144, 30, "#f5f7fa", col, 5, 1.0))
            s.append(txt(x + 100, 152 + j * 42, it, 13))
    s.append(box(230, 312, 300, 48, "#fff8e7", GLD, 8, 1.5))
    s.append(txt(380, 342, "同一份有限的注意预算", 15, INK, weight="bold"))
    for x, tx in ((155, 300), (390, 390), (625, 460)):
        s.append(arrow(x, 272, tx, 310, GLD))
    s.append(txt(380, 392, "三层相互殖民，不共享一个本源（第 1 章让出单一本源说）", 12, GRY))
    save("fig-ch01-budget.svg", s)


def fig04():
    s = head(760, 400, "“罗”：同一张网的三种读法", "图 4.1　只有“网”是共用的意象原型（C）")
    cols = [("包罗", "把众天收进一个名", ["《度人经四注》", "《云笈七签》"], BLU),
            ("系缚", "被网住，要挣脱", ["“摩羅”词次 3,353"], RED),
            ("互摄", "珠珠相映，无中心", ["“因陀羅網”词次 403"], PNK)]
    for i, (name, desc, src, col) in enumerate(cols):
        x = 50 + i * 235
        s.append(box(x, 90, 200, 195, "#ffffff", col))
        s.append(txt(x + 100, 125, name, 17, col, weight="bold"))
        s.append(txt(x + 100, 160, desc, 12))
        for j, part in enumerate(src):
            s.append(txt(x + 100, 200 + j * 24, part, 11, GRY))
    s.append(txt(380, 330, "字源同源：不成立　　词面共用：成立（只证词面）　　同源说：让出", 13))
    s.append(txt(380, 360, "共用一个“羅”字 ≠ 来自同一个来源（第 4 章）", 12, GRY))
    save("fig-ch04-net.svg", s)


def fig05():
    s = head(760, 420, "对象、手段、钟：外丹与火候文本三栏", "图 5.1　表 5.2 的图示（定性示意／构造，C）")
    rows = [("《抱朴子》金丹", "身（鍊人身體）", "炉与药", "火之愈久（有刻度）", BLU),
            ("《悟真篇》", "火候与温养", "人须知", "未给刻度", GRN),
            ("《钟吕传道集》", "药材与火候", "人须兼备", "未给刻度", GRN),
            ("《规中指南》", "采药、炼火", "知者少", "未给刻度", ORG)]
    for x, t in ((135, "文本"), (315, "最后被改变的（对象）"), (480, "手段"), (640, "钟")):
        s.append(txt(x, 88, t, 12, GRY))
    for i, (a, b, c, d, col) in enumerate(rows):
        y = 102 + i * 66
        s.append(box(45, y, 670, 50, "#ffffff", col, 6, 1.2))
        for x, t in ((135, a), (315, b), (480, c), (640, d)):
            s.append(txt(x, y + 30, t, 12))
    s.append(txt(380, 400, "对象栏没有换行；换的是手段，缺的是钟（第 5、6 章）", 12, GRY))
    save("fig-ch05-three-cols.svg", s)


def fig06():
    s = head(760, 410, "火候：五条可核描述（本书构造，C）", "图 6.1　不是修行的步骤，是五张可问的单")
    items = [("① 锚点", ["可反复找到的", "身体读数"]), ("② 目标区间", ["还能继续的", "范围"]),
             ("③ 调节动作", ["松紧／进退", "抽添"]), ("④ 波动", ["强度随", "时刻变"]),
             ("⑤ 在场成本", ["疲劳与修复", "（第 1 章）"])]
    for i, (name, ls) in enumerate(items):
        x = 40 + i * 140
        col = ORG if i == 3 else BLU
        s.append(box(x, 105, 124, 140, "#ffffff", col))
        s.append(txt(x + 62, 142, name, 13, INK, weight="bold"))
        for k, ln in enumerate(ls):
            s.append(txt(x + 62, 175 + k * 22, ln, 11, GRY))
        if i < 4:
            s.append(arrow(x + 125, 175, x + 138, 175, GRY))
    s.append(txt(380, 295, "只有第 ③ 条的动作词能在原文按 A 读；其余四条停在 C（无公共读数）", 12))
    s.append(txt(380, 330, "四条空着：锚点一致性、区间定义、时间序列、恢复期记录", 12, GRY))
    s.append(txt(380, 370, "在本层，可核的是“问法”，不是测量结果", 12, GLD))
    save("fig-ch06-five.svg", s)


def fig07():
    s = head(760, 400, "忍耐换控制：一笔两个方向的交易", "图 7.1　构造（C）；作者经验，不可外推")
    s.append(box(55, 95, 220, 200, "#ffffff", GRN))
    s.append(txt(165, 127, "得到", 16, GRN, weight="bold"))
    for i, t in enumerate(["可控（抽筋→自如）", "耐受（对痛）", "（或有）时间"]):
        s.append(txt(165, 170 + i * 34, t, 12))
    s.append(box(485, 95, 220, 200, "#ffffff", RED))
    s.append(txt(595, 127, "付出／让出", 16, RED, weight="bold"))
    for i, t in enumerate(["无痛", "可及性", "修复资源（药、师、时间）", "安全余量（易受伤）"]):
        s.append(txt(595, 166 + i * 31, t, 12))
    s.append(box(300, 150, 160, 80, "#fff8e7", GLD, 8, 1.5))
    s.append(txt(380, 182, "痛不是副产品", 13, weight="bold"))
    s.append(txt(380, 210, "是支付手段", 13, weight="bold"))
    s.append(arrow(300, 190, 280, 190, GLD)); s.append(arrow(460, 190, 480, 190, GLD))
    s.append(txt(380, 325, "「我其实也不会，我只是不怕痛。」（提问 45，C）", 12, GRY))
    s.append(txt(380, 357, "耐受是支付手段，不是技艺的证明（第 7 章反例二）", 12, GRY))
    save("fig-ch07-trade.svg", s)


def fig09():
    s = head(760, 400, "归因闭环：失败如何变成“未到位”", "图 9.1　机制假设（构造，C）；F5 未核读")
    for name, x, w, col in (("一次失败", 45, 130, BLU), ("体系内的归因钩子", 225, 170, BLU),
                            ("“你没到位”", 455, 135, RED)):
        s.append(box(x, 105, w, 58, "#ffffff", col))
        s.append(txt(x + w // 2, 140, name, 12))
    s.append(arrow(176, 134, 222, 134)); s.append(arrow(396, 134, 452, 134))
    s.append(box(235, 215, 260, 92, "#f7f7f7", GLD, 8, 1.2))
    s.append(txt(365, 242, "三枚钩子（原文〔A〕；读法〔C〕）", 12, weight="bold"))
    for i, t in enumerate(["缺一（药材／火候）", "少人知（非祕不傳）", "要点少（还丹金液）"]):
        s.append(txt(365, 266 + i * 18, t, 11, GRY))
    s.append(arrow(365, 214, 365, 166, GLD))
    s.append(box(560, 235, 160, 58, "#ffffff", RED, 6, 1.2))
    s.append(txt(640, 260, "再付费／再学", 12)); s.append(txt(640, 280, "体系不用认错", 10, GRY))
    s.append(arrow(488, 160, 640, 232, RED, dash="4 3"))
    s.append(txt(380, 350, "判据与执行不分离 → 谁判断“到位”？就在同一批人里", 12))
    s.append(txt(380, 378, "破口：可公开复核的次第、考核、外部评议（第 9.5 节，未查）", 11, GRY))
    save("fig-ch09-loop.svg", s)


def fig12():
    s = head(760, 420, "F1／F1a：一条判决线的三个结果", "图 12.1　判决线先落盘、再读材料（第 12 章；C）")
    s.append('<line x1="60" y1="252" x2="690" y2="252" stroke="#666" stroke-width="1.4"/>')
    s.append(arrow(680, 252, 710, 252, GRY))
    for x, lab in ((250, "0.3"), (320, "0.4"), (560, "0.8")):
        s.append(f'<line x1="{x}" y1="243" x2="{x}" y2="261" stroke="#666"/>')
        s.append(txt(x, 280, lab, 11, GRY))
    s.append(box(75, 105, 170, 112, "#eef6ee", GRN))
    s.append(txt(160, 140, "站住", 15, GRN, weight="bold"))
    s.append(txt(160, 168, "g < 0.3 或 CI 跨 0", 11)); s.append(txt(160, 190, "且 g_ref ≥ 0.4", 11))
    s.append(box(265, 105, 290, 112, "#fff8e7", GLD))
    s.append(txt(410, 140, "判不出", 15, GLD, weight="bold"))
    s.append(txt(410, 168, "0.3 ≤ r < 0.8，或 I² > 75%", 11)); s.append(txt(410, 190, "（2023 元分析 I²=92%）", 11))
    s.append(box(580, 105, 140, 112, "#fdeeee", RED))
    s.append(txt(650, 140, "推翻", 15, RED, weight="bold"))
    s.append(txt(650, 168, "r ≥ 0.8 且", 11)); s.append(txt(650, 190, "95% CI 不含 0", 11))
    s.append(txt(380, 330, "r = g / g_ref（渴求／压力）；跨结局不同口径，判读以 F1a 为准", 12))
    s.append(txt(380, 362, "F1／F1a 现行结果：判不出（C）", 12, GRY))
    s.append(txt(380, 392, "判不出是正式结果，不是“支持”的委婉说法", 11, GLD))
    save("fig-ch12-threshold.svg", s)


def fig13():
    s = head(760, 420, "《本笃会规》的一天：七次日课与读经时段", "图 13.1　第 16、47、48 章；1892 年英译本（A）")
    for i, o in enumerate(["晨祷", "第一时", "第三时", "第六时", "第九时", "晚祷", "夜祷"]):
        x = 45 + i * 96
        s.append(box(x, 88, 82, 40, "#ffffff", BLU, 5, 1.2)); s.append(txt(x + 41, 113, o, 11))
    s.append(txt(380, 156, "每日七次日课（第 16 章）；报时由院长（第 47 章）", 12, GRY))
    seasons = [("夏（复活节—十月朔）", "第一至第四时劳动；第四至约第六时读经", 85, GRN),
               ("冬（十月朔—四旬期）", "可读经至第二时", 185, BLU),
               ("四旬期", "破晓至第三时读经", 285, ORG)]
    for name, desc, y, col in seasons:
        s.append(box(55, y + 30, 650, 58, "#ffffff", col, 6, 1.2))
        s.append(txt(180, y + 54, name, 12, col, weight="bold"))
        s.append(txt(180, y + 74, desc, 11, GRY))
        s.append(box(455, y + 44, 225, 28, "#f5f7fa", col, 4, 1.0))
        s.append(txt(567, y + 62, "“时”为原文单位；原文不给分钟", 10, GRY))
    s.append(txt(380, 400, "“约两小时”是后世时段换算〔B〕；每日分钟数本书无读数（未取到）", 11, GLD))
    save("fig-ch13-hours.svg", s)


def fig14():
    s = head(760, 430, "印刷书半世纪产量：1475→1775 约 51 倍", "图 14.1　OWID 序列，样本内各国相加（B；只作趋势与量级）")
    pts = [(1475, 12587000), (1525, 79017000), (1575, 138407000), (1625, 201029000),
           (1675, 331200000), (1725, 356349000), (1775, 641166000)]
    x0, y0, W, H, maxv = 85, 320, 600, 220, 650000000
    for frac in (0.25, 0.5, 0.75, 1.0):
        y = y0 - H * frac
        s.append(f'<line x1="{x0}" y1="{y:.0f}" x2="{x0+W}" y2="{y:.0f}" stroke="#e5e5e5"/>')
        s.append(txt(x0 - 8, y + 4, f"{maxv*frac/1e8:.0f}亿", 10, GRY, "end"))
    coords = []
    for i, (yr, v) in enumerate(pts):
        x = x0 + W * i / (len(pts) - 1)
        y = y0 - H * v / maxv
        coords.append((x, y))
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{BLU}"/>')
        s.append(txt(x, y - 10, f"{v/1e8:.1f}", 9, GRY))
        s.append(txt(x, y0 + 20, str(yr), 10, GRY))
    s.append('<polyline fill="none" stroke="#2f6db0" stroke-width="2" points="' +
             " ".join(f"{x:.1f},{y:.1f}" for x, y in coords) + '"/>')
    s.append(txt(380, 385, "手抄本序列（500→1400）只作示意，样本不一致；读的人多不多、读多久，本书无读数", 11, GLD))
    save("fig-ch14-print.svg", s)


def fig16():
    s = head(760, 420, "三把尺与缺口：毫秒是谁的毫秒", "图 16.1　照 clocks2.csv／response_limits.csv（B）；平台口径未取到")
    rows = [("人的下界", "简单反应时 <190 ms", BLU), ("即时感上限", "0.1 s（100 ms）", GRN),
            ("思路不被打断", "1 s", GRN), ("注意力开始飘走", "10 s", GRN),
            ("平台自己的钟", "毫秒级触发窗口：未取到", RED)]
    for i, (name, val, col) in enumerate(rows):
        y = 85 + i * 54
        s.append(box(60, y, 640, 42, "#ffffff", col, 6, 1.2))
        s.append(txt(180, y + 27, name, 12, col, weight="bold"))
        s.append(txt(500, y + 27, val, 12))
    s.append(txt(380, 378, "0.1 秒阈值不是平台的触发窗口；把人的阈值当机器的频率，是本章要挡的一步", 11, GLD))
    s.append(txt(380, 402, "缺的那一半，照实写在表 16.3 第四行的“谁定这个钟：口径未取到”", 11, GRY))
    save("fig-ch16-scales.svg", s)


def fig17():
    s = head(760, 400, "两本账：Vol_att 与 Cap_att", "图 17.1　单位不同，只能对照，不能相减（构造，C）")
    s.append(box(60, 100, 280, 160, "#ffffff", BLU))
    s.append(txt(200, 132, "Vol_att　付出的关注", 14, BLU, weight="bold"))
    for i, t in enumerate(["承受：累了、错了、要修", "上界〔B〕；疲劳／修复无读数〔C〕", "只有抽象口径"]):
        s.append(txt(200, 170 + i * 27, t, 11, GRY))
    s.append(box(420, 100, 280, 160, "#ffffff", GRN))
    s.append(txt(560, 132, "Cap_att　被计量的关注", 14, GRN, weight="bold"))
    for i, t in enumerate(["次数、条数、时长、版面", "63.5 条／日；57% 被中断〔B〕", "平台内部指标未取到"]):
        s.append(txt(560, 170 + i * 27, t, 11, GRY))
    s.append(box(310, 150, 140, 62, "#fff8e7", GLD, 6, 1.4))
    s.append(txt(380, 178, "Δ_att", 14, GLD, weight="bold"))
    s.append(txt(380, 198, "无读数：配对数据未取到", 10, GRY))
    s.append(arrow(340, 180, 302, 180, BLU, dash="4 3")); s.append(arrow(420, 180, 458, 180, GRN, dash="4 3"))
    s.append(txt(380, 305, "六条摘要读数几乎全落 Cap_att；只有 Mark 2008（压力）摸到 Vol_att", 12))
    s.append(txt(380, 335, "单位不同（承受 vs 次数）：不能相减，只能对照", 12, GRY))
    s.append(txt(380, 365, "让出：不可计量的部分（“没有栏目”，不是“不知道”）", 11, GLD))
    save("fig-ch17-ledgers.svg", s)


def fig18():
    s = head(760, 390, "表象可增发，承受不可增发", "图 18.1　“注意力通胀”只能作条件句（C）")
    s.append(box(70, 95, 280, 145, "#ffffff", ORG))
    s.append(txt(210, 127, "可增发的表象", 14, ORG, weight="bold"))
    for i, t in enumerate(["曝光 · 条数 · 时长 · 内容量", "单位成本趋零（未核）", "账上有栏目"]):
        s.append(txt(210, 164 + i * 25, t, 11, GRY))
    s.append(box(410, 95, 280, 145, "#ffffff", BLU))
    s.append(txt(550, 127, "不可增发的承受", 14, BLU, weight="bold"))
    for i, t in enumerate(["上界 · 疲劳 · 修复", "一天就那么多", "账上没有栏目"]):
        s.append(txt(550, 164 + i * 25, t, 11, GRY))
    s.append(arrow(352, 168, 408, 168, GLD))
    s.append(txt(380, 285, "若表象无限增发而承受不增：表象／承受比值上升（通胀，C）", 12))
    s.append(txt(380, 315, "要算它需要两列配对读数：本轮未取到；F4 挂账、未核读", 11, GLD))
    s.append(txt(380, 345, "别把 238 词／分或 63.5 条／日折成“通胀率”", 11, GRY))
    save("fig-ch18-inflation.svg", s)


def fig21():
    s = head(760, 390, "三种传统：证据不对称", "图 21.1　对照表 21.2 的图示（构造，C）")
    cols = [("内丹", ["多篇原文〔A〕", "阳神／形神俱妙／火候", "词面在，读法 C"], BLU),
            ("正念", ["四条摘要级读数〔B〕", "−0.13／−0.70／0.53／约 0.5", "F1 判不出"], GRN),
            ("瑜伽／哈他", ["本书未核", "一件也未核到", "不填"], RED)]
    for i, (name, ls, col) in enumerate(cols):
        x = 50 + i * 235
        s.append(box(x, 90, 200, 175, "#ffffff", col))
        s.append(txt(x + 100, 125, name, 17, col, weight="bold"))
        for j, ln in enumerate(ls):
            s.append(txt(x + 100, 165 + j * 28, ln, 11, GRY if j else INK))
    s.append(txt(380, 315, "三者可有一句松散共同描述（把注意收到一处，C）；不是同一套功法", 12))
    s.append(txt(380, 345, "不排座次、不宣布疗效、不拿 SMD 当“注意力提高了多少”", 11, GLD))
    save("fig-ch21-asymmetry.svg", s)


def fig22():
    s = head(760, 390, "主权作为制度：三个必须回答的问题", "图 22.1　构造（C）；不作政策建议")
    qs = [("谁来核？", "若核查权在体系内部 → 与第 9 章闭环同形", BLU),
          ("判据是什么？", "只有 Cap_att 有读数；Vol_att 无", GRN),
          ("代价归谁？", "谁改、谁等、谁交出什么", ORG)]
    for i, (q, desc, col) in enumerate(qs):
        y = 88 + i * 88
        s.append(box(90, y, 580, 66, "#ffffff", col, 8, 1.2))
        s.append(txt(200, y + 40, q, 15, col, weight="bold"))
        s.append(txt(460, y + 40, desc, 11, GRY))
    s.append(txt(380, 365, "五项原则（透明／同意／能动／反思／韧性）来自素材转述，未核；本书只问“要成立需要什么”", 10, GLD))
    save("fig-ch22-threeq.svg", s)


def fig23():
    s = head(760, 400, "F3／F4：从预言到指标、数据、推翻", "图 23.1　附录 D 的 F3、F4；本轮未核读（C）")
    steps = [("条件句", "警觉体制到极致内生反向需求／不可印的注意力获稀缺性溢价"),
             ("指标（候选）", "长时段注意力市场的制度性份额／深度注意力训练与身体性技能份额与价格"),
             ("公开数据", "年度报告／教育与健康市场公开数据"),
             ("什么算推翻", "份额连续多年不增且无扩散／份额与价格同时长期下降")]
    for i, (a, b) in enumerate(steps):
        y = 82 + i * 72
        s.append(box(60, y, 640, 58, "#ffffff", BLU if i < 3 else RED, 6, 1.2))
        s.append(txt(130, y + 35, a, 12, INK, weight="bold"))
        s.append(txt(455, y + 35, b, 10, GRY))
    s.append(txt(380, 380, "两个口径都未定；第三条预言未挂账（留待 F6）；表 23.3 的现状刻度不能验证预言", 11, GLD))
    save("fig-ch23-f3f4.svg", s)


def fig24():
    s = head(760, 380, "真：三件可交出的东西", "图 24.1　程序名，不是形容词（第 24 章）")
    cols = [("可查的出处", ["原文回到原文", "读数回到数据表", "data/sources/"], BLU),
            ("公开的等级", ["A 原文／元数据", "B 摘要级", "C 构造／未核"], GRN),
            ("可错的判据", ["每章一条", "“若这条判据错了”", "判决线先落盘"], ORG)]
    for i, (name, ls, col) in enumerate(cols):
        x = 55 + i * 235
        s.append(box(x, 95, 200, 170, "#ffffff", col))
        s.append(txt(x + 100, 130, name, 15, col, weight="bold"))
        for j, ln in enumerate(ls):
            s.append(txt(x + 100, 168 + j * 26, ln, 11, GRY))
    s.append(txt(380, 312, "删掉最好用的引文，比找到十条新证据更能说明真（第 24.3 节）", 12))
    s.append(txt(380, 342, "真→善→美：顺序不可调换（同系列《守墓》第 4—6 章）", 11, GLD))
    save("fig-ch24-truth.svg", s)


def fig25():
    s = head(760, 390, "真→善→美：三把尺与顺序", "图 25.1　各问一句；只作程序，不作裁判（C）")
    items = [("真", "可核与可错", "出处／等级／判据", BLU),
             ("善", "把代价记到账上", "谁付、付什么、不替决定", GRN),
             ("美", "让真能被读下去", "分寸／留白／不装饰空格", ORG)]
    for i, (name, sub, desc, col) in enumerate(items):
        x = 55 + i * 235
        s.append(box(x, 105, 200, 155, "#ffffff", col))
        s.append(txt(x + 100, 150, name, 24, col, weight="bold"))
        s.append(txt(x + 100, 190, sub, 12))
        s.append(txt(x + 100, 225, desc, 10, GRY))
        if i < 2:
            s.append(arrow(x + 204, 180, x + 231, 180, GLD, 2.0))
    s.append(txt(380, 315, "无真之善是安慰；无善之美是修辞；无真之美是装饰", 12))
    s.append(txt(380, 348, "冷峻的验证，温暖的关怀：落在同一页上", 11, GLD))
    save("fig-ch25-order.svg", s)


def fig26():
    s = head(760, 430, "六部分的让出：一张地图", "图 26.1　照表 26.1（不重新加码）")
    rows = [("一 第一项预算", "单一本源说"), ("二 火候", "对象转向／可传性／可及性／传承"),
            ("三 编码", "外部可核性／诊断公共性／风险可及性／全称有效性"),
            ("四 钟", "注意力自主／口传记忆／内容优先／中断权"),
            ("五 开采与计量", "不可计量的部分／表象与承受／计算可替代性／通史自明性"),
            ("六 主权", "统一功法说／私人自律论／单向哀歌／真善美现成尺子／统一理论与疗效判决")]
    for i, (a, b) in enumerate(rows):
        y = 78 + i * 53
        col = [BLU, GRN, ORG, GLD, PNK, RED][i]
        s.append(box(50, y, 660, 42, "#ffffff", col, 6, 1.2))
        s.append(txt(150, y + 26, a, 12, col, weight="bold"))
        s.append(txt(455, y + 26, b, 10, GRY))
    s.append(txt(380, 408, "全书停在三处空格与四个缺读数前（第 26 章）", 11, GLD))
    save("fig-ch26-map.svg", s)


def main():
    for fn in (fig01, fig04, fig05, fig06, fig07, fig09, fig12, fig13, fig14,
               fig16, fig17, fig18, fig21, fig22, fig23, fig24, fig25, fig26):
        fn()
    files = sorted(f for f in os.listdir(OUT) if f.startswith("fig-") and f.endswith(".svg"))
    print("figures:", len(files))


if __name__ == "__main__":
    main()
