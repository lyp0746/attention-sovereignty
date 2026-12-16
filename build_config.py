# -*- coding: utf-8 -*-
"""attention-sovereignty 的构建配置（引擎见 _series/tools/bookkit/book.py）。"""

ROOT_NAME = 'attention-sovereignty'

FRONT = [
    ('题记', 'front_epigraph.html', 'fepi'),
    ('前言\u3000第一项预算，为什么值得一部史', 'front_preface.html', 'fpref'),
    ('怎么读这本书：四种读者，四条路', 'front_quickstart.html', 'fqs'),
    ('术语与符号', 'front_terms.html', 'fterms'),
    ('路线图：六个部分与三层', 'front_roadmap.html', 'froad'),
]

BACK = [
    ('结语\u3000停在三处空格前', 'back_epilogue.html', 'apxe'),
    ('通俗导读：四种读者，四条路线', 'back_popular_guide.html', 'apxpop'),
    ('后记\u3000这本书是怎么写出来的，以及谢谢谁', 'back_postscript.html', 'apxp'),
    ('本系列', 'back_series.html', 'apxs'),
    ('术语表', 'back_glossary.html', 'apxg'),
    ('参考文献与延伸阅读', 'back_references.html', 'apxr'),
    ('附录 B\u3000数据与复现', 'appendix_b.html', 'apxB'),
    ('附录 C\u3000协议与稳健性', 'appendix_c.html', 'apxC'),
    ('附录 D\u3000可证伪登记簿', 'appendix_d.html', 'apxD'),
    ('附录 E\u3000工具与清单', 'appendix_e.html', 'apxE'),
    ('附录 F\u3000证据与数据缺口', 'appendix_f.html', 'apxF'),
]

# 特性开关：默认全关；打开即改变版式，改前先量页数
MERGE_PARAGRAPHS = False
FORMULA_LAB = False
FLOW_TABLES = False
PART_ART = False
EXTRA_TERMS = False

# 引擎读取的键名（小写）
merge_paragraphs = MERGE_PARAGRAPHS
formula_lab = FORMULA_LAB
flow_tables = FLOW_TABLES
part_art = PART_ART
extra_terms = EXTRA_TERMS
front = FRONT
back = BACK
