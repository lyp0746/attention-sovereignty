# data/ 目录说明

| 路径 | 内容 | 生成方式 |
|---|---|---|
| `raw/罗字上古本义_快照2026-12-16.md` | 起稿素材原始快照（未改一字） | 导入，不再改 |
| `derived/material-stats.json` | 素材可复算统计（轮次、字数、引源、分层） | `python analysis/source_stats.py` |
| `derived/domains.csv` | 178 条引源的域名分类 | 同上 |
| `derived/author-questions-21-55.md` | 作者原话（第 21—55 轮提问，逐字） | 同上 |
| `sources/raw/wikisource/*.txt` | 古籍原文快照（维基文库 wikitext） | `python analysis/fetch_sources.py` |
| `sources/raw/cbeta/*.json` | CBETA 词检索快照 | 同上 |
| `sources/raw/lit/*.json` | Crossref / OpenAlex / EuropePMC 元数据快照 | 同上 |
| `sources/quotes.csv` | 古籍引文核对表（15 条，全部原文命中） | 同上 |
| `sources/cbeta.csv` | 佛典词次表（3 词 × 前 3 命中） | `python analysis/build_tables.py` |
| `sources/literature.csv` | 注意力史文献书目（6 条） | 同上 |
| `sources/f1_records.csv` | F1 实证记录（4 条，摘要数字照录） | 同上 |

核对结论与仍未核清单：`docs/SOURCES-VERIFIED.md`、`docs/DATA-SOURCES.md`。
| `sources/quotes_daozang.csv` | 道书人物引文（Kanripo：云笈七签、吕帝诗集、白玉蟾、陈抟注、抱朴子） | `python analysis/fetch_sources2.py` |
| `sources/quotes_benedict.csv` | 本笃会规时段读数（每日七次日课、读经时段） | 同上 |
| `sources/clocks.csv` | 平台与中断研究的读数（通知/日、工作域被中断比例等） | 同上 |
| `sources/f1_search_log.csv` | F1 固定检索式与命中数 | 同上 |
| `sources/wiki_notes.csv` | 维基词条核对（帛书周易、杨羲、大罗天、便士报、本笃会规） | 同上 |
| `raw/kanripo/` | Kanripo 漢籍仓库快照（10 种） | 同上 |
| `sources/clocks2.csv` | 阅读速度与简单反应时（238 词/分；<190 ms 等） | `python analysis/fetch_sources3.py` |
| `sources/quotes_neidan_mizong.csv` | 内丹×密宗词面材料（阳神、炼神合道、形神俱妙、即身成佛、三密） | 同上 |
| `sources/quotes_duanzhu.csv` | 段玉裁《说文解字注》“泰”字下引文（汉典＋复旦出土文献中心） | `python analysis/fetch_sources4.py` |
| `sources/response_limits.csv` | 响应时阈值 0.1 s／1 s／10 s（NN/g） | 同上 |
| `sources/print_production.csv` | 印刷书与手抄本产量（OWID，汇总行） | 同上 |
| `raw/websearch/`、`raw/owid/` | 网页与 OWID 原始快照 | 同上 |
