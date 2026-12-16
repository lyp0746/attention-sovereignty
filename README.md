# 注意力的主权

**从火候到算法——注意力体制的三层漂移**

*The Sovereignty of Attention: From Fire-Timing to Algorithms — Three Layers of Attention Regimes*

---

## 这是什么

一本**科普专著**（2026-12-16 成稿）。用同一套六个核心（看见、记住、跟上、选择、讲述、临界），读一部注意力史：

- **身体技术层**：内丹的火候与耐受、瑜伽的次第、正念的脱敏——一套以耐受换控制的高风险技术；
- **宗教编码层**：大罗与摩罗、精气神、因陀罗网——一套把身体反馈编码成宇宙论的隐喻语法；
- **政治经济层**：修道院的日课、印刷的线性阅读、注意力商人、平台算法、AI 的注意力通胀。

三层互相殖民；每一章末问一句“它让出了什么”。结论强度不超过证据强度（A／B／C 分级，C 级写成条件句）。

**合集位置：卷九。**（《心灵的分岔》卷八之后，《热点的账单》顺延为卷十。进合集的重排（字数、页数与计数改动）待合集轮一次改齐：`合集/build_collection.py` 的 `VOLUMES` 与总序、`合集/_pages.json`、`_zenodo/registry.json`、`_series/registry/series.json`、`AGENTS.md` §1、`_series/spec/skeleton.md`。）

## 状态（2026-12-16）

| 项 | 值 |
|---|---|
| 阶段 | **全稿成稿（末轮统一已完成）**：六部分 26 章，约 14.0 万字；附录 B—F；后置 6 件齐（结语、通俗导读、后记、系列互引、术语表、参考文献）；18 幅矢量插图（assets/svg/fig-*.svg）；封面已出；待发布轮与合集卷九接入 |
| 章 | 六部分二十六章全部成稿（ch01—ch26）；每章八段、主核与 OUTLINE 一致；等级只用 A／B／C（减号档已归一） |
| 起稿素材 | `data/raw/罗字上古本义_快照2026-12-16.md`（55 轮，63,254 汉字，178 条引源）；统计见 `data/derived/` |
| 登记簿 | 附录 D 起稿五条（F1—F5）＋ D.2—D.4 核读记录＋ D.5 末轮（F1 判决线活化为历史记录、判读以 F1a 为准；追加 F6）；`docs/preregistration/` append-only，lint 哈希基线已重建 |
| 引源状态 | 2026-12-16 四轮核对：古籍引文 15/15、Benedict 3/3、道书 4/5、CBETA 3 词、文献 6 条、平台钟 5 条、阅读/反应时 3 条、响应阈值 3 条、印刷产量 2 序列、F1 检索 9 条（见 `docs/SOURCES-VERIFIED.md` 第 1—8 节） |
| 三处空格 | 记住＝部分补（文本线索，禁令未查，F2 判不出）；临界＝F1/F1a 均判不出（材料不足）；跟上＝部分补（本笃会规、平台读秒、238 词/分、<190 ms、0.1 s／1 s／10 s、印刷产量≈51×；历史阅读时长与帛书离卦仍缺） |

## 目录

```
source/           正文来源（唯一真值）：book.json、front_*.html、ch01—ch26、parts.json（六部分）、
                  appendix_b/c/d/e/f.html、back_epilogue/popular_guide/postscript/series/glossary/references.html
data/raw/         起稿素材原始快照（未改一字）
docs/             OUTLINE.md、METHODOLOGY.md、DATA-SOURCES.md、DATA-GAPS.md、
                  SOURCES-VERIFIED.md（2026-12-16 核对记录）、PREREG.md、preregistration/
data/sources/     核对表：quotes.csv、cbeta.csv、literature.csv、f1_records.csv ＋ raw/ 原始快照
data/derived/     素材统计与作者原话（analysis/source_stats.py 生成）
analysis/         fetch_sources.py 等四轮抓取、build_tables.py（整理）、source_stats.py（统计）、
                  audit.py（结构校对 → 校对清单.md；调用见 scripts/validate.sh）
assets/css/       与系列共用的版式
assets/svg/       cover.svg（浅色封面，build 时内联进成品）
校对清单.md       由 analysis/audit.py 生成
build_config.py   前置/后置清单与开关
build_{book,epub,markdown}.py  三行薄壳（引擎在 _series/tools/bookkit）
```

## 构建

```bash
cd attention-sovereignty
python build_book.py --pdf            # 印刷版
python build_book.py --ereader --pdf  # 电子阅读版
python build_epub.py                  # EPUB（图片位图化）
python build_markdown.py
python ../_series/lint/lint.py        # 校阅账 → _series/lint/REPORT.md
```

## 不做的事

不做统一理论（不主张三层出自同一机制）；不做疗效判决（不评价功法、疗法、修行者的“成就”）；不给修行指南与医疗建议；不给年份与幅度（只给方向、条件与把手）。

## 许可

CC BY 4.0　·　作者：李毅芃　·　1610369302@qq.com
