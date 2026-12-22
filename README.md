# 注意力的主权

**从火候到算法——注意力体制的三层漂移**

*The Sovereignty of Attention: From Fire-Timing to Algorithms — Three Layers of Attention Regimes*

---

## 这是什么

一本**科普专著**（2026-12-16 首版成稿）。用同一套六个核心（看见、记住、跟上、选择、讲述、临界），读一部注意力史：

- **身体技术层**：内丹的火候与耐受、瑜伽的次第、正念的脱敏——一套以耐受换控制的高风险技术；
- **宗教编码层**：大罗与摩罗、精气神、因陀罗网——一套把身体反馈编码成宇宙论的隐喻语法；
- **政治经济层**：修道院的日课、印刷的线性阅读、注意力商人、平台算法、AI 的注意力通胀。

三层互相殖民，彼此争夺同一份有限预算；每一章末问一句“它让出了什么”。结论强度不超过证据强度（A／B／C 分级，C 级写成条件句）。

**规模**：六部分 26 章，正文 138,855 字（lint 计法）；18 幅矢量插图；60 张表；附录 B—F（A 留空：正文不含形式化推导）；后置 6 件（结语、通俗导读、后记、系列互引、术语表、参考文献与延伸阅读）。每章八段：主提问框 → 场景 → 导论 → 机制 → 表／图 → 反例 → 本章小结 → 一句话带走。

**归档**：概念 DOI [10.5281/zenodo.25302892](https://doi.org/10.5281/zenodo.25302892)　·　版本 DOI（2026-12-16 首版）[10.5281/zenodo.25302895](https://doi.org/10.5281/zenodo.25302895)　·　GitHub Release：[2026-12-16](https://github.com/lyp0746/attention-sovereignty/releases/tag/2026-12-16)

**合集位置：卷九。**《心灵的分岔》卷八之后，《热点的账单》顺延为卷十；进合集的卷序与计数已在合集轮改齐（`合集/build_collection.py` 的 `VOLUMES`、`_series/registry/series.json`、`_zenodo/registry.json`）。

## 状态（2026-12-16 首版；2026-12-19 本地修订）

| 项 | 值 |
|---|---|
| 阶段 | **已发布首版**：正文、附录 B—F、后置 6 件、封面、工作台、发布包齐备；Zenodo 首版已发布；GitHub Release `2026-12-16` 已建 |
| 章 | 六部分二十六章全部成稿（ch01—ch26）；每章八段、主核与 OUTLINE 一致；等级只用 A／B／C |
| 起稿素材 | `data/raw/罗字上古本义_快照2026-12-16.md`（55 轮，63,254 汉字，178 条引源）；统计见 `data/derived/` |
| 登记簿 | 附录 D：起稿五条（F1—F5）＋ D.2—D.4 核读记录＋ D.5 末轮（F1 判决线活化为历史记录、判读以 F1a 为准；追加 F6）；`docs/preregistration/` append-only，lint 哈希基线已重建 |
| 引源状态 | 2026-12-16 四轮核对：古籍引文 15/15、Benedict 3/3、道书 4/5、CBETA 3 词、文献 6 条、平台钟 5 条、阅读/反应时 3 条、响应阈值 3 条、印刷产量 2 序列、F1 检索 9 条（见 `docs/SOURCES-VERIFIED.md` 第 1—8 节） |
| 三处空格 | 记住＝部分补（文本线索，禁令未查，F2 判不出）；临界＝F1/F1a 均判不出（材料不足）；跟上＝部分补（本笃会规、平台读秒、238 词/分、<190 ms、0.1 s／1 s／10 s、印刷产量≈51×；历史阅读时长与帛书离卦仍缺） |

## 目录

```
source/           正文来源（唯一真值）：book.json、front_*.html、ch01—ch26、parts.json（六部分）、
                  appendix_b/c/d/e/f.html、back_epilogue/popular_guide/postscript/series/glossary/references.html
data/raw/         起稿素材原始快照（未改一字）
data/sources/     核对表与 raw/ 原始快照：quotes*.csv、cbeta.csv、literature.csv、clocks*.csv、
                  response_limits.csv、print_production.csv、f1_records.csv、f1_search_log.csv
data/derived/     素材统计与作者原话（analysis/source_stats.py 生成）
docs/             OUTLINE.md、METHODOLOGY.md、DATA-SOURCES.md、DATA-GAPS.md、SOURCES-VERIFIED.md、
                  PREREG.md、RELEASE-NOTES.md、OPEN-CONTRIBUTION.md、preregistration/
analysis/         make_figures.py（18 幅插图）、fetch_sources*.py、build_tables.py、source_stats.py、
                  audit.py（结构校对 → 校对清单.md）
assets/css/       与系列共用的版式；assets/svg/（cover.svg ＋ fig-*.svg）
release/          发布包（不随 git 入库）
校对清单.md       由 analysis/audit.py 生成
build_config.py   前置/后置清单与开关
build_{book,epub,markdown}.py  三行薄壳（引擎在 _series/tools/bookkit）
scripts/          build.sh、release.sh、validate.sh
```

## 发布包（release/）

| 文件 | 内容 |
|---|---|
| `attention-sovereignty-print.pdf` | A4 印刷版（305 页） |
| `attention-sovereignty-ereader.pdf` | B5 电子阅读版（390 页） |
| `attention-sovereignty.epub` | EPUB 3（图片位图化为 PNG，19 幅 PNG／0 SVG／0 内联） |
| `attention-sovereignty.html` | 网页版（单文件） |
| `attention-sovereignty.md` | 合并 Markdown |
| `attention-sovereignty-markdown.zip` | 分文件 Markdown（含 assets） |
| `cover.svg` | 封面 |
| `注意力的主权.html` | 工作台（读／图／沙盘／裁决／问；与 `assets/attention-sovereignty-station.html` 同源） |
| `修订说明.md`、`数据缺口清单.md`、`欢迎补充数据.md`、`README.md`、`MANIFEST.txt`、`SHA256SUMS` | 说明、清单与校验和 |

GitHub Release 资产用 ASCII 名（`release-notes.md`、`data-gaps.md`、`contribute.md`、`attention-sovereignty-station.html` 等）；同名资产先删后传。

## 工作台

- 源：`assets/attention-sovereignty-station.html`（三合一：读／图／沙盘／裁决／问；26 章正文、4 张沙盘、F1—F6 六条裁决）。
- 投递：`release/注意力的主权.html`；交付目录 `C:\Users\16103\Downloads\李毅芃作品集\工作台\注意力的主权.html`（三处同源，由 `_series/tools/publish_viz.py` 分发）。
- 生成：`"$PY" _series/tools/make_station.py attention-sovereignty`（在工作区根 `D:/0_Article` 跑；沙盘配置在 `_series/tools/learn_labs.py`）。

## 构建与复现

```bash
PY="D:/0_Code/Iris Series/.venv/Scripts/python.exe"
cd attention-sovereignty
"$PY" analysis/make_figures.py                                        # 18 幅插图 → assets/svg/fig-*.svg
"$PY" build_book.py --pdf                                             # 印刷版 → output/book.pdf
"$PY" build_book.py --ereader --pdf                                   # 电子阅读版 → output/book-ereader.pdf
"$PY" build_epub.py                                                   # EPUB 3（图片位图化为 PNG）
"$PY" build_markdown.py                                               # 合并与分文件 Markdown
"$PY" analysis/audit.py                                               # 结构校对 → 校对清单.md
"$PY" scripts/validate.sh 2>/dev/null || bash scripts/validate.sh     # 结构校验
PYTHON="$PY" bash scripts/release.sh                                  # 重建 release/（含工作台、MANIFEST、SHA256SUMS）
cd .. && "$PY" _series/lint/lint.py                                   # 全库校阅 → _series/lint/REPORT.md
"$PY" _series/tools/epub_audit.py attention-sovereignty               # EPUB 配图体检（0 SVG／0 内联／0 缺引用）
```

数据快照：起稿素材 `data/raw/`（只读，不改一字）；核对表与抓取快照 `data/sources/` 与 `data/sources/raw/`（副本，不入发布包）。核对状态记在 `docs/SOURCES-VERIFIED.md`，缺口记在 `docs/DATA-GAPS.md` 与附录 F。

## 不做的事

不做统一理论（不主张三层出自同一机制）；不做疗效判决（不评价功法、疗法、修行者的“成就”）；不给修行指南与医疗建议；不做政策处方；不评价在世公司或个人；不给年份与幅度（只给方向、条件与把手）。

## 许可

内容 CC BY 4.0；代码 MIT　·　作者：李毅芃　·　1610369302@qq.com
