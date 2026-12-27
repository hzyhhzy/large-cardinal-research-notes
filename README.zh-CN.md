# 大基数研究笔记

[English](README.md) · [主研究仓库](https://github.com/hzyhhzy/large-cardinal-research)

这里收录大基数、初等嵌入和确定性公理方面的研究笔记，包括证明草稿、反例和各条路线遇到的障碍。建议先看每批的导读，找到同一论证的最新版本。

## 按日期浏览

| 起始日（UTC） | 研究问题 | 收录内容 |
| --- | --- | --- |
| [2026-12-26](2026-12-26/README.zh-CN.md) · [English](2026-12-26/README.md) | 初等嵌入在迭代中保留哪些信息？把单个见证合在一起需要多少选择公理？哪些更强的嵌入原则能避开已知障碍？ | 12 辑笔记和一篇独立的幂集公理比较，共 958 篇，另附一个有限计算核验程序。 |
| [2026-12-25](2026-12-25/README.zh-CN.md) · [English](2026-12-25/README.md) | 如果只要求秩段上存在嵌入，或者削弱背景理论中的幂集公理，会发生什么？ | 410 个 Markdown 文件，含导读、草稿和已撤回的论证，另有 96 个 Python 文件。 |

目录名取每轮研究的 UTC 起始日，单篇笔记可能写于之后。正文保留原来的中文或英文，各辑独立编号。

## 推荐阅读

- **Rank Berkeley**　[任意高的弱 Mahlo 基数](2026-12-25/Rank-Berkeley-Mahlo.md)给出反射论证。[有限近似](2026-12-26/rank-forks/65-tree-of-approximations.md)讨论为何每一有限层都能延伸，却未必能合成一次完整的延伸。
- **I0 与选择公理**　[有限扩张的交](2026-12-26/main/22-intersection.md)和[选择公理的阈值](2026-12-26/iterations/69-choice-threshold.md)研究取交后模型还能保留哪些性质。
- **确定性**　[Solovay 测度](2026-12-26/determinacy/145-rank-without-dc.md)研究实数确定性下一个商的序型，论证不额外假设完整的依赖选择公理。
- **更强的假设**　[按族内测度递归检验回返](2026-12-26/stronger-ranks/165-iterating-the-measure-test-inside-one-family.md)提出一系列关于嵌入族的公理，并在每个后继层给出条件性的强度下界。
- **失败的论证**　[四篇已撤回的草稿](2026-12-25/withdrawn/README.md)都用到了同一个错误代换。导读中附有有限反例。

## 研究状态

这里收录的是研究草稿。I0、I1、Reinhardt 和 rank Berkeley 的问题仍未解决。[普通 Berkeley 的独立证明](https://github.com/hzyhhzy/large-cardinal-research/blob/main/berkeley/No-Berkeley.md)和[相应的 Lean 核验](https://github.com/hzyhhzy/large-cardinal-research/tree/main/berkeley/lean)在主研究仓库，那里也保留了[第一批笔记](https://github.com/hzyhhzy/large-cardinal-research/tree/main/research-notes)。
