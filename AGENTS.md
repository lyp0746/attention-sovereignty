# attention-sovereignty — 仓内约定

- 上级规范：`../AGENTS.md`（协作与流程）、`../_series/spec/skeleton.md`（结构）、`../_series/spec/voice.md`（文风）。冲突时以规范为准。
- 正文唯一来源：`source/`。`output/`、`release/` 是派生产物，永不手改。
- 起稿素材用 `data/raw/`（唯一快照），不另存副本；不修改原文件。
- 引源只认一手：素材里的 178 条链接不进脚注；核对完的写进 `docs/DATA-SOURCES.md`，未核的标“未核”并降 C。
- 可证伪登记簿 append-only：`source/appendix_d.html` 与 `docs/preregistration/checkups.csv` 只追加，改一行都不行（lint 比对哈希）。
- 每章八段：主提问框 → 场景 → 导论 → 机制 → 图/表 → 反例 → 本章小结 → 一句话带走；每章末问“它让出了什么”。
- 六核心不是裁判：每章只用一个作主提问，结论强度 ≤ 证据强度。
- 大改后跑 `../_series/lint/lint.py`，0 error 才提交。
- 合集位置记在 `README.md`（卷九）；进合集的重排要一次改齐，不先动 `合集/` 与 `_zenodo/`。
