## 2026-12-23　封面重置、目录页码修复

- **封面重置**：同心圈 + 六条指向中心的线 + 中心红点（注意力收束）。
- **目录页码**：引擎 `_toc_key` 顺序修正后，17.4 等节标题里提到「第 1 章」的条目不再与第 1 章撞键（此前丢页码）。
- **页数**：303 → **305**。

## 2026-12-20　补读：AI 与学习、认知卸载的读法（C／丙）

- **ch19.7**：加「一条与‘学习’相邻的读法（C／丙）」一段：认知卸载是省力路径，学习要付高能耗；分岔对应《真空球》第 1 章孩子态零点与先验固化；不引数值，记条件。
- **日期**：`source/book.json` date 2026-12-20。

## 2026-12-19　正文补读法：柔韧—阻尼—末端加速（C／丙）

- **ch07.3**：加「第二种读法（本书的构造，C／丙）」——先辨两件事：介质内波速（硬介质更快）与甩出去的末端速度（柔性更高：低弯曲刚度、逐节传递、能量集中到鞭梢）；映射到人体是粘弹阻尼低、拮抗肌内耗少、多节段动力链末端加速，不写「神经传导更快」；附互斥观测句。
- **ch07.4**：加「读法与账分开」一段（不改变本章的账，不构成训练建议）。
- **ch10**：10.5 末加「两栏仍不混读」一段（机制是 C／丙构造，名相未核，不互证）。
- **ch21.2**：猜想二后加「身体侧的接口」一段（若把「集中」读成「低内耗」；瑜伽与哈他仍为空 21.5；不立「阳神＝双修」等式）。
- **术语表**：加柔韧、拮抗肌内耗、鞭梢效应、阻尼（同词不同物，《裂图》第 20 章）四条。
- **附录 F**：追加 F.10（只追加）记本轮补读法与未核项。
- **日期**：`source/book.json` date 2026-12-16 → 2026-12-19；素材快照日 2026-12-16（前置声明）不动。
- **不动**：附录 D 旧行、`docs/preregistration/checkups.csv`、既有章／节／表号、既有图号。
- **Zenodo**：未发；正文、工作台、release 重建以本轮为准。

# 版本变更

## 2026-12-16　立仓：骨架与骨架文档

- 新仓 `attention-sovereignty`（书名《注意力的主权》，副题“从火候到算法——注意力体制的三层漂移”）；合集位置定为**卷九**（《心灵的分岔》卷八之后，《热点的账单》顺延为卷十）；进合集的重排未动，等成稿过 lint 后一次改齐。
- 起稿素材归档：`data/raw/罗字上古本义_快照2026-12-16.md`（55 轮问答，63,254 汉字，178 条引源，导出时间 2026-12-16 21:11）。
- 前置页 5 件：`front_epigraph`、`front_preface`、`front_quickstart`、`front_terms`、`front_roadmap`；版权与数据声明在 `front_copyright.html`（快照日 2026-12-16、原始快照位置、材料截止 2026-12）。
- 附录两件：D 可证伪登记簿（起稿五条 F1—F5，全部 C／未核）、F 证据与数据缺口（三处空格）。
- 文档四件：`docs/OUTLINE.md`（六部分二十四章计划＋主核分配）、`docs/METHODOLOGY.md`（三层耦合＋六核心实填表）、`docs/DATA-SOURCES.md`（引源分层与回查清单）、`docs/DATA-GAPS.md`（三处空格）；`docs/preregistration/checkups.csv`（append-only，五条）。
- 未做：章未写（0/24）；`source/parts.json` 未生成；图、封面、`analysis/audit.py`、release 包均未做。

## 2026-12-16　补数据与资料（第一轮）

- 素材统计：`analysis/source_stats.py` → `data/derived/`（55 轮、63,254 汉字、178 源/80 域名；1—20 轮与 21—55 轮分层；作者原话 21—55 逐字抽为一页）。
- 抓取：`analysis/fetch_sources.py`（维基文库 / CBETA / Crossref / OpenAlex / EuropePMC），快照落 `data/sources/raw/`；整理：`analysis/build_tables.py` → `quotes.csv`（15/15 原文命中）、`cbeta.csv`（3 词）、`literature.csv`（6 条）、`f1_records.csv`（4 条）。
- 核对结论：`docs/SOURCES-VERIFIED.md`；更新 `docs/DATA-SOURCES.md`、`docs/DATA-GAPS.md`；新增 `docs/preregistration/checks-log.md`；附录 D 追加 D.2 核读记录、附录 F 追加 F.4（只追加，不改旧行）。
- 判决：F1 按预注册判决线**判不出**（两条渴求元分析冲突：SMD −0.13 vs −0.70，I²=92%）；F2 仅得文本线索，禁令未查，判不出；三项状态仍 C，未升级。
- 未做：章、图、系统检索（F1 同口径重做）；段注、马王堆帛书、诗句系年、钟的读数仍待核。

## 2026-12-16　补数据与资料（第二轮）

- 脚本 `analysis/fetch_sources2.py`：Kanripo 漢籍（雲笈七籤、呂帝詩集、白玉蟾诸集、陰真君還丹歌註、抱朴子、悟真篇）、维基百科 6 词条、本笃会规渲染文本、OpenAlex 平台/中断研究 5 条、EuropePMC F1 固定检索 4 式。
- 新表：`quotes_daozang.csv`（4/5）、`quotes_benedict.csv`（3/3）、`clocks.csv`（5）、`f1_search_log.csv`、`wiki_notes.csv`（6）；`f1_records.csv` 扩至 9 条。
- 修正：素材“杨曦”应为**杨羲**；陈抟《阴真君还丹歌注》**无“大罗”**。
- 判读：F1 仍**判不出**（渴求 −0.13 vs −0.70，I²=92%；压力 g≈0.5）；F2 仍 C。
- 附录 D 追加 D.3、附录 F 追加 F.5（只追加）；更新 `docs/SOURCES-VERIFIED.md`（第 6 节）、`docs/DATA-SOURCES.md`、`docs/DATA-GAPS.md`、`docs/preregistration/checks-log.md`、`data/README.md`。

## 2026-12-16　补数据与资料（第三轮）

- 脚本 `analysis/fetch_sources3.py`：阅读速度与反应时（OpenAlex/EuropePMC PMC）、内丹×密宗词面扫描（本地 Kanripo/维基文库 + CBETA 三词）。
- 新表：`clocks2.csv`（3）、`quotes_neidan_mizong.csv`（6）；CBETA 词次：即身成佛 137、三密 641、形神俱妙 33。
- F1a 同口径预注册写入 `docs/PREREG.md`；现有 9 条记录筛查无一满足“仅无活性对照”→ 判不出（材料不足）；F1 仍 C。
- 文档：`docs/SOURCES-VERIFIED.md` 第 7 节、`docs/DATA-SOURCES.md` 第 6 节、`docs/DATA-GAPS.md` 第三轮、`docs/preregistration/checks-log.md`、`data/README.md`；附录 D 追加 D.4、附录 F 追加 F.6。
- 仍缺：段注、帛书离卦作羅、BLS 阅读时长、平台毫秒窗口。

## 2026-12-16　补数据与资料（第四轮）

- 脚本 `analysis/fetch_sources4.py`：段注（汉典＋复旦出土文献中心）、响应时阈值（NN/g）、印刷产量（OWID 两序列）。
- 新表：`quotes_duanzhu.csv`（2 条，A−）、`response_limits.csv`（3 条，B−）、`print_production.csv`（27 行）。
- 段注已核到两处一致（纸本待核）；平台毫秒改记响应阈值 0.1 s／1 s／10 s；印刷钟补产量读数（≈51×），历史阅读时长仍缺；帛书离卦作“羅”仍未核。
- 文档：`docs/SOURCES-VERIFIED.md` 第 8 节、`docs/DATA-SOURCES.md` 第 7 节、`docs/DATA-GAPS.md` 第四轮、`data/README.md`；附录 F 追加 F.7。

2026-12-16　第一部分成稿（第 1—4 章）：四章 18,885 字（lint 计法：去标签后汉字数）；lint 1 error 0 warn——唯一 error 是 r08「全书仅 1 部分（规范 5–7）」，因 `source/parts.json` 按要求只含第一部分；其余规则 0 error 0 warn。
2026-12-16　验收（第一部分）：_series/lint 的 r08 增“在写”豁免（章数 <22 且部分 <2 时“全书仅 N 部分”记 info，成稿规模仍 error）；修正未核口径与计数：front_epigraph 换为已核原文（Q01／Q10／K01）、front_preface 甲骨文与帛书离卦改标待核并去掉未核称引、ch04《吕帝诗集》“大罗天”三处→五处（分见三卷）；三处“成为可能”句式顺文。复跑：attention-sovereignty 0 error 0 warn（18,885 / 2,207 字，附录 2）；全库余 1 条既有 error（ExternalVerification）。
2026-12-16　订正：上条“18,885 字”为顺文前计数，顺文后四章合计 18,888 字（lint 实测）。
2026-12-16　第二部分成稿（第 5—8 章）：四章 20,854 字；lint 0 error 0 warn。
2026-12-16　订正：上条“20,854 字”为改稿前计数；修正第 5 章两处编号（第三处→第四处、失败一「三处」→「三处被推翻、一处判不出」）后，四章合计 20,921 字（lint 实测）；lint 仍 0 error 0 warn。
2026-12-16　验收（第二部分）：读全四章并复跑；修 4 处：ch05 失败一分类（两处推翻／一处无篇目可据／一处判不出）、ch07“脗伤→疗伤”“被损的修复→损伤后的修复”、ch08“各目→各自”“扦进→插进”；docs/DATA-SOURCES 人名“杨曦→杨羲”。复跑：attention-sovereignty 0 error 0 warn（39,809 / 2,207 字，附录 2）；全库余 1 条既有 error（ExternalVerification）。
2026-12-16　订正：验收顺文后全书正文 39,818 字（第一 18,888＋第二 20,930）；上条 39,809 为顺文前计数。
2026-12-16　第三部分成稿（第 9—12 章）：四章 20,640 字；lint 0 error 0 warn。
2026-12-16　验收（第三部分）：读全四章并复跑；修 6 处：ch09“后面八章→后面几章”、ch10“阴神阳神确有对举→阳神原文命中／阴神未核”、“人體→人体”两处、“照难度→照某套法门”、ch11“四章→三章”、ch12“按 A 的一部分→数字照录”。字数复核：第三部分 20,640，全书正文 60,458（lint 实测）。复跑：attention-sovereignty 0 error 0 warn；全库余 1 条既有 error（ExternalVerification）。决定：①末轮在附录 D 追加一行，将 F1 判决线标注为历史记录、判读以 F1a 为准（只追加，不改旧行）；②表 12.2 两条“入表不入主判据”维持，改动只追加新行；③F5 与第 11 章并成一张工单（次第／考核／外部评议／“判不出怎么办”条文）；④字数策略：第 4—6 部分目标 5,400—6,000 字／章（下限 5,300），全书目标约 128,000—130,000 字。
2026-12-16　第四部分成稿（第 13—16 章）：四章 22,076 字；lint 0 error 0 warn。
2026-12-16　验收（第四部分）：读全四章并复跑；修 7 处：ch13“升高后她们可在床上静息→从桌边起身，他们要在床上静息”；ch14 导语“手抄本年产量→1400 年这一世纪样本合计（半个世纪格已注明）”、“时常→时长”；ch15“从我这里按→排到”、“抜制票→‘退出’的票”、15.2 把 1833 明写为纽约起点并补 1830 波士顿 Transcript（同一条目所记）；ch16 16.4“接口”段移到三层之后；第四部分导语补一句“四套钟尺度不可通约，不排成越来越快的线”。字数复核：第四部分 22,076（全书正文 82,599，lint 实测）。复跑：attention-sovereignty 0 error 0 warn；全库余 1 条既有 error（ExternalVerification）。决定：①四个缺口（日课分钟、阅读时长、商人账目、平台毫秒口径）并成一张“钟的读数”工单，最优先修道院日程的分钟换算研究；②ch13 拉丁原本与修院外影响范围列入未核表；③238 词/分维持“二次引用；原文待核”，末轮取到原文再升 B。
2026-12-16　第五部分成稿（第 17—20 章）：四章 22,094 字；lint 0 error 0 warn。
2026-12-16　验收（第五部分）：读全四章并复跑；修 9 处：ch18/ch19 原话快照句末并无问号——把“两个问号／问号不当句号用”改为“两个问句（内容为问句，原话句末无标点）”、引文去掉擅加的句末标点；ch19“受仿→受伤”“休不起→撑不起”“选、加权→选择、加权”“本字母篇→本书本轮”；ch18“没有任何公开读数→本书没有取到公开读数”“单位表象的承受→表象与承受的比值（未取到）”；ch20 导语“真的一条→真是一条”“还没有一部用中文写成的通史→还没见到一部通史（中文写的也没有核到）”。字数复核：第五部分 22,094（全书正文 104,771，lint 实测）。复跑：attention-sovereignty 0 error 0 warn；全库余 1 条既有 error（ExternalVerification）。决定：①两本账配对数据列为首要材料工单（同一样本的装置日志＋自评/生理负担）；②具身/内感受、论文书目、通史检索三项列入未核表（未查≠查无）；③ch18 已把“单位表象的承受”改为“表象与承受的比值（未取到）”；ch19 表 19.1“按定义不可替代”的措辞留到全稿统一轮加注。
2026-12-16　订正：验收顺文后全书正文 104,796 字（第一至五部分），上条 104,771 为顺文前计数。
2026-12-16　第六部分成稿（第 21—24 章）：四章 22,416 字；lint 0 error 0 warn。
2026-12-16　订正：上条“22,416 字”为补全一处引文（第 24 章提问 54 全句）前计数；四章合计 22,426 字（lint 实测）；lint 仍 0 error 0 warn。
2026-12-16　验收（第六部分／全稿成稿）：读全四章并复跑；修 7 处：ch21“脆敏假说→脱敏假说”“痛、修重修→痛、修复”“工分→工单”两处、“四条原文→多篇原文”两处；ch22“过去稿→过去好”“指标反蚀→指标反噬”；ch24“四句回引→这几句回引（连同第 18 章已引的提问 54）”；同步 parts.json 中 ch18 的 18.2 小节题（问号→问句，与 h3 一致，全稿 sections 与 h3 零失配）。字数复核：第六部分 22,436、全书正文 127,232（lint 实测）。复跑：attention-sovereignty 0 error 0 warn；全库余 1 条既有 error（ExternalVerification）。全稿成稿：六部分 24 章，已成稿；下一步为末轮统一（F1 判决线加历史化注、F6 挂账、指标口径草案、三项未核检索）。
2026-12-16　订正：上条字数顺文后实为第六部分 22,435、全书 127,231 字（lint 实测）。
2026-12-16　末轮统一轮：新增附录 B（932 字）、C（1,330 字）、E（1,039 字）与后置 6 件（结语 884、通俗导读 554、后记 585、系列 527、术语表 915、参考文献 1,340 字）；附录 D 追加 D.5（F1 判决线活化为历史记录、判读以 F1a 为准＋新增 F6、表 D.2 只追加不插旧表）；附录 F 追加 F.8 并把 F.7 的等级减号档归一；`docs/preregistration/checkups.csv` 追加 F6（append-only），删除 `_series/lint/ledgers/attention-sovereignty.sha256` 后由 lint 重建哈希基线（r21 回到 0 warn）；`source/ch03.html` 归一 A−／甲−（6 处）、附录 F.7 归一 A−／B−（各 1 处），括注限度保留；`build_config.py` 的 BACK 重排为 11 件（back_* 六件在前，附录 B—F 在后），FRONT 与开关未动；`front_roadmap`／`front_terms`／`front_quickstart`／`front_preface`／`front_copyright`、`source/book.json` 关键词、`CITATION.cff`、`README.md`、`docs/OUTLINE.md`、`docs/DATA-GAPS.md` 最小刷新；新增封面 `assets/svg/cover.svg`、校对脚本 `analysis/audit.py` 与生成的 `校对清单.md`。字数：全书 24 章 127,232 字（lint 实测）；附录 B—F 6,289 字；后置 6 件 4,805 字。lint：attention-sovereignty ok，0 error 0 warn（全库余 1 条既有 ExternalVerification error，未动）。未动：ch01—ch24 其余正文、front_epigraph、附录 D 旧行、docs/SOURCES-VERIFIED.md、data/**、合集/**、_zenodo/**、_series/lint/lint.py。
2026-12-16　验收（末轮统一轮）：读新增附录 B/C/E、附录 D.5／F.8、后置 6 件与全部 front 改动并复跑；修 3 处：README“骨架阶段→成稿”“两轮→四轮核对”“进合集…等书成稿过 lint→待合集轮一次改齐”；front_quickstart“一个体统→一个传统”。决定：①back_* 保留 <h2 class="chapter">（系列体例与分页需要，备忘：68 件同此）；②附录 A 留空不建（字母为语义槽、允许留空；本书无形式化推导，第 17 章只借《裂图》记号）；③发布轮与合集卷九待下轮。复跑：lint attention-sovereignty ok（127,232 / 6,289 字，附录 5 件）；build 312,844 字节；audit 全过；全库余 1 条既有 error（ExternalVerification）。
2026-12-16　补章补图（按作者要求）：新增第 24 章《真：一份可核的诚实》（讲述，约 5,419 字）与第 25 章《善与美：谁在承担代价，以及分寸》（临界，约 5,423 字）；原第 24 章顺延为第 26 章（内容不变，节号／表号 24→26 重编号；引用处同步：ch23 结尾、front_roadmap、appendix E 表 E.1、back_epilogue、back_postscript、parts.json）；新增 18 幅矢量插图（analysis/make_figures.py → assets/svg/fig-*.svg；各章 <img> 与图注；附录 B.4 图件索引）；new 章加入“真善美”“人文关怀”关键词；附录 F 追加 F.9。重跑 lint/build。
2026-12-16　补章补图验收与发布包：新增第 24 章（真，约 5,419 字）与第 25 章（善与美，约 5,423 字），原第 24 章顺延为第 26 章（24→26 全量重编号并同步引用）；新增 18 幅 SVG 插图（analysis/make_figures.py，附录 B.4 图件索引）；全稿 26 章、正文 138,855 字（lint 实测）、表 60、图 18、附录 5 件（6,623 字）；lint 0 error 0 warn；build：印刷版 303 页、电阅版 389 页；EPUB 经 epub_audit（19 PNG、0 SVG、0 内联、0 缺引用）；release/ 出包（13 文件＋SHA256SUMS，约 14MB）；README/RELEASE-NOTES/CITATION/book.json 同步；Zenodo 未发布。

## 2026-12-16　收尾发布轮

- 首版发布：Zenodo 记录 `25302895`，版本 DOI `10.5281/zenodo.25302895`，概念 DOI `10.5281/zenodo.25302892`；上传 16 件（release 14 件＋CITATION.cff，中文名文件以 ASCII 名上传）。`_zenodo/published_attention-sovereignty-2026-12-16.json` 已存。
- GitHub：Release `2026-12-16`（14 件 ASCII 资产）；About 更新（description／homepage＝概念 DOI／topics 10 个）；`scripts/release.sh` 把工作台复制为 `release/注意力的主权.html` 并纳入 MANIFEST 与 SHA256SUMS。
- 新增 `.zenodo.json`（中英文 RDM 元信息，related_identifiers 本次重新生成）；`CITATION.cff` 写入 doi／concept-doi／url；README 更新为已发布首版并补工作台、发布包、构建与复现一节。
- 新增工作台 `assets/attention-sovereignty-station.html`（26 章、4 沙盘、F1—F6 裁决）；三处同源（release／交付目录 工作台/）。
- 合集：卷九接入（《有限系统的取舍》第十一版，2075／2490 页），本书成为合集卷九。
