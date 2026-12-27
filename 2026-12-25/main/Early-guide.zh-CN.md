# 吸收嵌入及其加强的研究笔记

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

这是研究笔记。结论分成两类。一类是在 ZF 中反证某个方案，另一类是在新公理成立的条件下构造旧理论的集合模型。**后者不证明新公理相容。** 不能据此宣布得到了已知相容的最强体系。

## 截至第 64 篇的进度

**第 63 篇把矛盾追溯到最早的两轮 $P_2$、交叉版本和任意两张同临界点的单向吸收图。** 这次已不需要第二行，无需端点平稳，不要求同时选取所有响应。更强的推论是 ZF 中至多一个 Berkeley 基数。这份索引止于第 64 篇。后来的[单个 proto-Berkeley 反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)已推进到更弱的假设。

* [核心论证](63-countable-test.zh-CN.md)给出一列可数多个超滤，检测临界点以下的所有初等自图。只需一张定义在 $V_{h+1}$ 上的向外图。
* [另一份完整证明](../obstructions/20-countable-obstruction.zh-CN.md)使用较高的起始秩段和另一种局部超滤定义。
* [推论和精确前提](64-two-berkeley.zh-CN.md)检查了两个 Berkeley、extendible、早期各原则以及最近的字典构造。

以下按发现时序记录。依赖上述已排除前提的下界都只留作诊断，包括第 54–62 篇。

## 更早的反证

**第 47 篇已将反证推进到早期吸收塔的第一步。** 一行吸收嵌入与一张保持该行、临界点命中该行端点的图不能共存。见[直接反证与不依赖外部定理的核查](47-no-tower.zh-CN.md)。因此原来的自下标吸收塔、全塔对称、全参数平稳对称塔、平稳回应塔、共同测度版本都已排除。另见[一行的端点不能被真实外图测到](../obstructions/15-one-row-projection-no.zh-CN.md)。

第 47 篇当时未排除单行。后续见第 63–64 篇。

**最重要的修正。原始统一回应基数本身在 ZF 中矛盾。** 见[第 36 篇的独立反证](36-UR-no.zh-CN.md)。把选择表作为单个参数取相对 HOD，在该内模型作平稳分割。选择表给出的序数作用也在该内模型，故必须固定一个具有临界点颜色的点，矛盾。连对每个输入统一估计一张图的尾段上界都不行。下面的记录按研究先后顺序保存，凡以完整统一表为假设的推导现在均只作为诊断。

## 第八轮　低处与高处传递的几种尝试

* [平稳块](57-stationary-blocks.zh-CN.md)、[截段](58-cuts.zh-CN.md)、[二阶测试](59-second-order-dictionaries.zh-CN.md)、[共同的大宇宙](60-ambient-truth.zh-CN.md)、[二色测试](61-one-bit.zh-CN.md)、[先选高度再给谓词](62-predicate-extension.zh-CN.md)。各自的完整公理都含有第 64 篇所禁止的吸收对。
* [双图交换谓词](../extensions/52-two-images.zh-CN.md)、[超限次要求](../extensions/54-descent-clock.zh-CN.md)须另行核查，定义没有直接写入吸收对。

## 第七轮　保留多行，去掉端点相撞

* [一张字典](54-single-dictionary.zh-CN.md)用一个下标改写规则和一个反射点，在一个集合模型中给出任意高的目标和全部递增改写。
* [低参数真值与自下标下界](55-diagram.zh-CN.md)从没有平稳要求的弱单行原则推出最早的自下标原则，并给出它的传递秩模型。
* [多部字典](56-many-dictionaries.zh-CN.md)使所有行共同逐点固定同一外图的像，给出任意高的分离表。最终恒等和允许共尾改写分别论证。
* [分离表](../extensions/31-disjoint-rows.zh-CN.md)、[高目标](../extensions/32-any-height.zh-CN.md)、[稳定子](../extensions/41-pointwise-stabilisers.zh-CN.md)、[高秩坍缩](../extensions/42-high-collapses.zh-CN.md)是相邻的两条独立路线。

## 第六轮　必要条件追到最早的两轮

* [原子测度](48-normal-but-not-derived.zh-CN.md)、[序型缺口](49-large-gap.zh-CN.md)、[两种提升](50-two-lifts.zh-CN.md)说明只保留一条平稳行仍有很强后果。尤其要区分真正由外图导出的测度和一般正规测度。
* [低码排除](51-low-code-exclusion.zh-CN.md)、[可数共尾断点](52-countable-cofinality.zh-CN.md)、[两轮已经够用](53-down-to-p2.zh-CN.md)给出早期版本的必要条件。若在这些前提下能另证断点不可数共尾，就排除了这些版本。尚未得到这一步。
* 双交叉、可数交叉和两张同临界点图的单向吸收也受到上述限制。**没有从这些条件推出矛盾，也没有证明它们相容。**

## 第五轮　共同测度和交叉点的排除

* [额外点检验](38-tower-point.zh-CN.md)由[最早共同端点](../obstructions/09-tower-point-no.zh-CN.md)排除。[较早层支持的禁令](39-no-early-support.zh-CN.md)和[正规测度的直接求和](40-measure-chain.zh-CN.md)说明原推导在何处遇到问题。
* [目标侧整塔](41-target-tower.zh-CN.md)、第 34 篇的自身测度、[第 33 篇的共同测度](33-readout.zh-CN.md)，都已由第 47 篇排除。仅取消选择表还不够。
* [有限乘积](44-local-products.zh-CN.md)及[同高极限模型](../extensions/26-full-limit.zh-CN.md)中不使用共同测度的部分可以分开研究。
* [第二临界点](45-second-critical.zh-CN.md)、[正规测度的薄层](46-thin-slices.zh-CN.md)和[自动读出](../obstructions/13-universal-readout.zh-CN.md)记录了发现矛盾的过程。第 46 篇构造出的长列恰被 Goldberg 定理 5.1 排除。这些推论在假设已被反证后不再作为新理论的正向强度证据。

## 第四轮　去掉选择表

* [局部上界](30-bounds-no.zh-CN.md)和[升一层](31-plus-one.zh-CN.md)把三角等式用于任意吸收行。前者在局部捕获下限制偶尔正确的跳跃值上界，后者向高一层传递所有单独挑战。
* [固定整段像](32-range.zh-CN.md)用一张向外图和目标内部的自图联动。[读出任意参数](33-readout.zh-CN.md)说明单一共同端点测度已经在较小高度体现这种联动。[自身测度条件](34-self-measure.zh-CN.md)可以把它与任意高处的单独参数联系起来。
* [第 35 篇](35-external-seed.zh-CN.md)试图为统一表加一张图，[第 36 篇](36-UR-no.zh-CN.md)表明没有必要。新的候选如要使用共同见证，必须区分对一个参数给出存在性与对所有参数指定一个选择函数。

## 早期反证的历史记录

**原先的长链从 $E_2$ 起均已被反证。** 最短的证明见[吸收行的三角等式与第二层末图的反证](../obstructions/06-absorption-no.zh-CN.md)。若 $\mathrm{UR}(h)$ 成立，按表的端点测度，几乎所有较小高度都支持局部捕获，因而不能再支持统一回应。哪怕只为同一表中的一行加一张第二层末图，就会让测度一的较小高度同时满足统一回应。

更早的反证还有[重排与测度秩的冲突](../obstructions/05-reindex-collapse.zh-CN.md)、[共同不动点](../obstructions/04-common-fixed-no.zh-CN.md)、[两轮棋盘](28-game-no.zh-CN.md)和[更弱的搭配](29-bounded-no.zh-CN.md)。这些反证对未要求整张表的变体仍有独立参考价值。

* 已排除 $G,K,K^\dagger,W,Q,B,N,\Omega$，以及原版和有界修订版的 $\mathsf{ML},A,A^{\rm app},A^\uparrow$。缺口配对若推出其中任一项，同样失败。下面的长链仅作研究历史，用于定位哪项假设导致矛盾。
* 第 10 篇只保留裸的两图读出问题。
* 暂将探索和反证材料并列保存。凡单篇末尾写着「尚未排除」，若与此处总表冲突，以后续反证为准。

## 第一轮的历史推导

* 最短的一步见[末图原则](01-terminal.zh-CN.md)。$E_2(h)$ 给出 $V_h\models\mathrm{ZF}+\exists r\,\mathrm{UR}(r)$。
* 清楚的矛盾分界见[第一层提升](03-one-lift.zh-CN.md)和[第二层反证](04-collapse.zh-CN.md)。统一回应的输入从 $V_{h+1}$ 扩到 $V_{h+2}$，同时要求自图覆盖新高度，结果直接矛盾。
* [两色原则](12-colour.zh-CN.md)的正文不提嵌入。最早只排除了表元数有界的版本，后来整个加强也被排除。

下表中向右的箭头均表示左侧给出右侧理论的集合模型。每种理论都加上 ZF，未用选择公理。若要判断真正的严格性，请先看[比较尺度](00-baseline.zh-CN.md)。

$$
\Omega\ \longrightarrow\ N\ \longrightarrow\ B\ \longrightarrow\
Q\ \longrightarrow\ W\ \longrightarrow\ K^\dagger\
\longrightarrow\ K\ \longrightarrow\ G\ \longrightarrow\
E_\omega\ \longrightarrow\ E_2\ \longrightarrow\ \mathrm{UR}.
$$

| 候选 | 用什么产生下一步的模型 |
|---|---|
| [两色原则 $\Omega$](12-colour.zh-CN.md) | 改写下标保留元组颜色，由公式染色恢复初等性。 |
| [单图 $N$](11-one-map.zh-CN.md) | 在临界点处求值，读出一张原来没有假设的图。 |
| [双向作用 $B$](09-two-directions.zh-CN.md) | 向外的图产生一个针对目标的判断规则，内部重排保证它支持博弈。 |
| [预测 $Q$](08-prediction.zh-CN.md) | 给一整个棋盘族的成员关系染色，在较小位置恢复旧博弈。 |
| [博弈 $W$](07-game.zh-CN.md) | 把局部坏见证拼成一个全局挑战。 |
| [外部挑战 $K^\dagger$ 与标记重排 $K$](06-marked-reindex.zh-CN.md) | 前者产生平稳多个标记，可截断旧图。后者搬运首个失败目标。 |
| [任意目标 $G$](05-moving-heights.zh-CN.md) | 以小源秩捕获任意高目标。 |
| [末图 $E_n$](01-terminal.zh-CN.md) | 明确旧算子所需的编码层数，沿末图把它反射回去。 |
| [统一回应 $\mathrm{UR}$](00-baseline.zh-CN.md) | 本轮原始比较基点。 |

独立支路[两张图的读出](10-pair.zh-CN.md)使用短等式。若不加轨道条件，它与主链的完整比较仍未知。已排除的[全高阶重排](02-reindex.zh-CN.md)不能作为相容性下界的依据。

## 第二轮的历史推导

**已修订。** [全域移位反证](23-shift-no.zh-CN.md)排除了固定测度加所有高处改动的版本。下式中高处的 $A,\mathsf{ML}$ 系列均使用只改动有界下标的修订版。低处作用没有这个限制。

把第一轮的链向前延长。$\to$ 表示有集合模型，$\Rightarrow$ 仅表示直接蕴涵。

$$
A^\uparrow \ \to\ A^{\rm app}\ \to\ A\
\Rightarrow\ \mathsf{ML}\ \to\ \Omega .
$$

* [统一极限的失败](13-limits-no.zh-CN.md)和[共享尾串的反证](14-diagonal-table.zh-CN.md)排除了一类试图用全部小函数生成整个宇宙的方案。[有界支持](15-bounded-support.zh-CN.md)说明哪些作用可以压成低处编码。
* [移动常值的极限](16-moving-limits.zh-CN.md)让每个重排有自己的极限规则。[四次染色](17-ml-to-colour.zh-CN.md)给出两色原则的集合模型。[等价类不能编码](18-no-codes.zh-CN.md)量化了这个原则所需的选择失效。
* [任意关系与向外嵌入](19-open-rank.zh-CN.md)中 $A$ 允许任意高处的关系作挑战，$A^\uparrow$ 把同一测度和向外的图绑定。[两种下降](20-split-measures.zh-CN.md)说明若能在同一较小测度上继承两项能力就有矛盾。[同时近似](21-dense-outward.zh-CN.md)证明一个新测度能通过整批给定的测试，且在两个原候选之间得到集合模型下界。

## 第三轮的工具与反证过程

* [可变测度](22-variable-measure.zh-CN.md)解释为什么修订版仍能在较小高度上给出所有改动。由 $A(H)$ 甚至在原宇宙得到测度一的 $d<H$ 满足 $A_{\rm var}^{\rm wf}(d)$，良基性补充在第 26 篇。
* [可用测度的数量](24-many-measures.zh-CN.md)和[低处测试的限制](27-no-separator.zh-CN.md)给出严格的选择失效结论。不能为每对可用测度同时挑出一个它们判断不同的集合。
* [尾段固定](25-tail-fixed.zh-CN.md)说明所有足够晚的有界改动都固定某个给定超滤。[较高处的极限图](26-higher-motion.zh-CN.md)则从无界改动抽出移动更高序数的初等作用。此作用可保持预先指定的任意序数关系，不能自动扩展到整个幂集。
* [缺口配对两次染色](../extensions/02-gap-matching.zh-CN.md)直接在图的副本上操作，但由于能给出 $A^\uparrow$ 的集合模型，原条件也已过强。

## 使用范围

大多数篇目可通过本目录链接相互核对。原来统一回应基数的定义和两个旧引理还链接到上一级的旧笔记。后续研究优先寻找可以替换整段机制的新原则，并保留反例和修订。
