# 初等嵌入与确定性

[English](README.md) · [仓库首页](../README.zh-CN.md) · [前一批研究笔记](../2026-12-25/README.zh-CN.md) · [普通 Berkeley 的独立证明](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)

这里收录 **958 篇研究稿** 和一个有限计算核验程序。三条主线分别讨论嵌入在迭代中保留多少信息、无选择公理时能同时选取哪些对象，以及如何加强现有的嵌入原则。各辑沿用自己的篇号，文中“主稿”指[主线笔记](main/README.md)。

**本批没有得到 I0、I1、Reinhardt 或 rank Berkeley 的矛盾。** 对新公理的主要成果是条件性的强度下界。下面列出的是各稿给出推导的命题，其中包括已有结果的重证和仍需复核的候选证明。本目录没有 Lean 形式化，原仓库中普通 Berkeley 的验证范围见[独立说明](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/README.md)。

## 最值得先看的结果

| 问题 | 草稿中的结论 | 入口 |
| --- | --- | --- |
| I0 的有限次扩张保留了什么？ | 扩张模型严格递减，交恰为原模型。只要函数的值逐个属于原模型，扩张没有增加这类以原底集为定义域的函数。 | [主稿 22](main/22-intersection.md) |
| 能从不动点看出哪个扩张更大吗？ | 同一底集上的两个 proper 见证，扩张模型的包含恰好对应序数不动点类的反向包含。 | [极限模型 127](limit-models/127-global-stationary-spectrum.md) |
| 哪些选择公理能在交模型中保留？ | 在指定的三类迭代中，交模型满足 ZF 和 DC。长度为 $\theta$ 的选择公理恰在 $\theta<\mathfrak b$ 时成立。 | [迭代 69](iterations/69-choice-threshold.md) |
| 实数确定性下，Solovay 测度的第一个商有多长？ | 不另加全 DC，全部 $\omega_1$ 值函数的商序型为 $\Theta$。逐个选代表和统一给出代表有精确区别。 | [确定性 145](determinacy/145-rank-without-dc.md) |
| 每个有限限制都有延伸，能否一次全部延伸？ | 在最小 rank Berkeley 的指定构造中，一张共尾初等图的每个有限限制都有高处实现，但整张图不能初等延伸到下一幂集层。 | [秩段分歧 65](rank-forks/65-tree-of-approximations.md) |
| 一条更强的回返规则能给出什么？ | 每增加一层，所给的秩段模型中有无界多个高度满足前一层的加强版。 | [回返 165](stronger-ranks/165-iterating-the-measure-test-inside-one-family.md) |

## 1. I0 和 I1 的迭代

**交模型、平稳集和不动点。** 在外部 ZFC 中取 proper I0 见证 $J:M\to M$，其中 $X=V_{\lambda+1}$，$M=L(X)$。令 $J_0=J$，$J_{n+1}=J_n\cdot J_n$，点号表示嵌入的应用，$N_n=M[J_n]$。[主稿 20](main/20-single-nonreflection.md)–[23](main/23-stationary-spectrum.md) 给出

$$
N_{n+1}\subsetneq N_n,\qquad \bigcap_{n<\omega}N_n=M .
$$

更具体地，若 $f\in N_0$、定义域为 $X$ 且每个 $f(x)\in M$，则 $f\in M$。在 $\Theta^M$ 处仍可分辨这些扩张。固定一个允许的正则共尾度后，稿中构造出一族平稳性测试，在 $N_n$ 中由唯一平稳的那一项读出 $J_n$ 的序数作用。另有同一个平稳集，在指定模型内每个不可数共尾度的较低点都不反射。

[极限模型 127](limit-models/127-global-stationary-spectrum.md) 对同一原底上的 proper 见证 $J,U$ 给出

$$
 M[U]\subseteq M[J]\quad\Longleftrightarrow\quad
 \operatorname{Fix}(J)\subseteq\operatorname{Fix}(U).
$$

这里比较全部序数上的不动点。[第 130 篇](limit-models/130-changing-generators.md) 进一步考察每一步都更换生成当前扩张的见证时，第一个 $\omega$ 极限的序数作用为何仍然相同。

**子列能分辨到什么程度。** 在[首次极限的 Prikry 表示](iterations/03-prikry-presentation.md)中，$M=G[\vec x]$。若 $M_A=G[\vec x_A]$，则 $M_A\cap M_B=M_{A\cap B}$，包含关系对应下标集模有限的包含。换成保留有界种子的底集 $K[A]$ 后，单个坐标也能分辨，$x_i\in K[A]$ 当且仅当 $i\in A$。见[迭代 04](iterations/04-intermediate-models.md)、[58](iterations/58-exact-bounded-intersection.md)、[90](iterations/90-coordinate-bases.md)。

[主稿 31](main/31-many-factors.md)–[32](main/32-linear-support.md) 用 $r$ 个坐标的每个奇数大小子集 $S$ 构造一张应用根 $w_S$，共 $2^{r-1}$ 张不同的根。在该文的全底集模型中，$w_S\in D_A$ 恰当 $S\subseteq A$。[迭代 21](iterations/21-block-powers.md) 说明其他生成方式能提供更多根。[有限高度计算](iterations/32-bounded-counts.md)附有[核验程序](iterations/32-check-roots.cjs)，只涉及有限应用项。

**选择公理的阈值。** [迭代 68](iterations/68-diagonal-support.md)–[69](iterations/69-choice-threshold.md) 的 $W$ 是 I2 全宇宙迭代、I1 有界种子迭代或指定 I0 稀疏系统的有界种子迭代中各有限阶段的交。$\mathfrak b$ 是 $\omega^\omega$ 在最终支配关系下的最小无界族大小。稿中给出 $W\models\mathrm{AC}_\theta$ 当且仅当 $\theta<\mathfrak b$，其中 $\mathrm{AC}_\theta$ 要求任意 $\theta$ 长的非空集合列有选择函数。这里的 $W$ 和前面的 $\bigcap_n N_n$ 属于不同构造。

## 2. 实数确定性、测度与同时选取

本节 $\Theta$ 是首个不存在从实数集到它的满射的序数。令 $m$ 为实数的至多可数子集上的 Solovay 测度，$T_U(\xi)$ 为 $\xi$ 值函数模超滤 $U$ 的商线序，良基时用 $J_U(\xi)$ 表示序型。

- **单次取商。** [确定性 141](determinacy/141-real-rank-game.md) 和[145](determinacy/145-rank-without-dc.md) 在 $\mathrm{ZF}+\mathrm{AD}_{\mathbb R}$ 下用一个秩游戏给出 $J_m(\omega_1)=\Theta$。每个 $\Theta$ 以下的点都有代表。若要求对每个 $g:\mathbb R\to\Theta$ 用同一张表逐点给出代表，则充要条件是 $\Theta$ 正则。
- **连续取商。** 二重积到 $T_m(\Theta)$ 的自然截面映射，其像恰为有界代表给出的初段之并。无全 DC 时，满射恰对应 $\operatorname{cf}\Theta=\omega$ 或 $\Theta$ 正则。加上 DC 后只剩正则情形。无选择时，线序之间的满射与两个商都良基要分别证明。见[142](determinacy/142-regular-fubini.md)、[145 §4–5](determinacy/145-rank-without-dc.md)。
- **有序积与投影。** [139](determinacy/139-first-high-fixed.md)、[150](determinacy/150-arbitrary-countable-support.md)、[151](determinacy/151-closed-projections.md) 研究有序积的序型、投影的位置和最小有限支撑。Solovay、Kunen 等人的经典分类及参考文献列在[确定性分辑](determinacy/README.md)。[148](determinacy/148-long-table-criterion.md)–[149](determinacy/149-simultaneous-projections.md) 在 $\mathrm{ZF}+\mathrm{AD}^+$ 下研究一个等价刻画，即没有从 $\Theta$ 到 $\mathcal P(\mathbb R)$ 的单射。
- **跨模型迁移。** [主稿 10](main/10-canonical-transfer.md)、[12](main/12-determinacy-with-i0.md) 使用 *A canonical model of set theory* 的指定结论，尝试从外部 I0 构造内部满足实数确定性和 I0 并有 $V_{\lambda+2}$ 自嵌入的模型。这里的秩段在该模型内计算。[交叉核查](cross-checks/i0/01-audit.md)只检查迁移环节，未验证整篇外部手稿。[确定性 13](determinacy/13-bounded-memory.md) 换过底集，[14](determinacy/14-measure-sharp.md) 说明继续把测度推到更大的底集会额外要求什么。

## 3. Rank Berkeley 和 Reinhardt

**两个不同的问题。** Rank Berkeley 只要求在相应秩段取得嵌入。早先[普通 Berkeley 的证明](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)还用到了其他传递集。Reinhardt 分辑使用 ZFR，在分离和收集模式中允许函数符号 $j$，只要求 $j:V\to V$ 对纯成员语言初等。

- **两张预测函数。** 若 $\delta$ 是最小 rank Berkeley 基数，则对共尾多的 $c<\delta$，[秩段分歧 50](rank-forks/50-two-laver-functions.md) 给出两个序数可定义函数 $f,g$。对每一对序数可定义目标 $Z,z$，其中 $z\in V_\delta$，有任意高的同一张见证图 $d$ 满足 $\operatorname{crit}(d)=c$、$d(f)(c)=Z$、$d(g)(c)=z$。允许见证随目标变化。
- **局部和整体的差别。** [第 65 篇](rank-forks/65-tree-of-approximations.md) 在有限限制都可实现的情况下找到一棵树，原树无分支而自然像有分支，因而无法提升整张图。另一种下降树在根秩等于上界时连第一步都不能写。见[66](rank-forks/66-simultaneous-root-pullback.md)和[该辑缺口说明](rank-forks/README.md)。
- **Reinhardt 嵌入的共同截点。** [Reinhardt 14](reinhardt/14-all-iterates-and-inaccessibility.md) 在固定外部底集上比较不同迭代谓词能定义的部分满射。首个取不到的序数相同，并在所述 $\mathrm{HOD}_j$ 中强不可达。[49](reinhardt/49-paired-seeds-and-true-tables.md) 把测试压缩为标签后得到一张通过所有可用测试的严格短表。[主稿 47](main/47-table-check.md) 说明短表仍可能丢失值域。[61](reinhardt/61-first-zero-and-critical-image.md)、[主稿 50](main/50-first-zero-records.md) 给出了首个零位与临界点的限制，尚未排除所有可能的像区间跳跃。

## 4. 更强的候选公理能推出什么

[两式规则](stronger-ranks/07-stationary-equations.md)考察保留指定谓词的一族 $V_\Theta$ 自嵌入。它们有共同临界点 $d$，按首个像 $i(d)$ 排序，首像集记为 $S$。原规则要求 $S$ 平稳，并要求

$$
\begin{aligned}
i<j&\ \Longrightarrow\ (i\circ j)\restriction V_{d+1}=j\restriction V_{d+1},\\
i<j<k&\ \Longrightarrow\ (j\cdot k)\cdot i=i .
\end{aligned}
$$

第一式使用普通复合，第二式使用嵌入的应用。[回返 165](stronger-ranks/165-iterating-the-measure-test-inside-one-family.md) 改从无界首像集出发，用共同测度 $D$ 递归检验 $S$。从 $S^0=S$ 开始，在后继步保留满足 $S^\alpha\cap i(d)\in i(D)$ 的首像，极限取交。若每个指定谓词都能找到使 $S^\alpha$ 非空的族，记为 $R_\alpha(\Theta)$。固定 $\alpha$ 后，稿中得到

$$
 R_{\alpha+1}(\Theta)\quad\Longrightarrow\quad
 V_\Theta\models\mathrm{ZF}+\text{“有无界多个 }d\text{ 满足 }R_\alpha(d)\text{”}.
$$

这给出了传递模型下界。[79](stronger-ranks/79-no-return-of-an-entire-member.md)–[80](stronger-ranks/80-the-second-jump-must-drop.md) 排除了把完整成员图一并要求回返的做法。[155](stronger-ranks/155-one-label-and-the-existential-predicate-test.md) 与[158](stronger-ranks/158-unlabelled-compactness-is-strictly-weaker-for-actual-rows.md) 解释为何可数合并时需要额外标签。还没有新公理的相对一致性证明。

[入射图 142](incoming/142-pure-counterexamples-in-the-real-rank-and-its-inner-model.zh-CN.md) 给出同一族的另一项模型比较。记 $r(N,d)$ 为模型 $N$ 中最早出现传递集 $M\ni d$ 且不存在临界点低于 $d$ 的初等自嵌入的秩。在该文的外部 $V_\Lambda$ 与相对内模型 $W_0$ 中，分别得到 $d+1$ 和 $d+2$。反例是某个传递集，结论并未排除整个相应秩段上的自嵌入。

## 5. 弱化幂集公理

[单独的比较稿](weaker-power-set.zh-CN.md)讨论两个方向。一是从去掉幂集、保留分离与替代并加入强收集的理论加 Berkeley，尝试构造满足 ZFC 加可测基数的传递集合模型。此处对 Dodd–Jensen 核心模型的使用尚待复核。二是检验由 I0 得到的一种特定模型，它连 proto-Berkeley 都没有。后一点只排除了这个具体的模型构造。与[只要求 $L$ 中有幂集的理论](../2026-12-25/Power-Set.md)的比较需保留各自的公理前提。

## 全部材料

| 方向 | 逐篇索引 |
| --- | --- |
| 迭代和交模型 | [主线 50 篇](main/README.md) · [迭代 149 篇](iterations/README.md) · [极限模型 130 篇](limit-models/README.md) |
| 局部嵌入和反证路线 | [Rank Berkeley 早期 7 篇](rank-berkeley/README.md) · [秩段分歧 66 篇](rank-forks/README.md) · [秩间嵌入游戏 5 篇](rank-into-rank/README.md) · [Reinhardt 61 篇](reinhardt/README.md) |
| 确定性和加强方案 | [确定性 151 篇](determinacy/README.md) · [取样与延伸 8 篇](principles/README.md) · [共同临界点与回返 168 篇](stronger-ranks/README.md) · [入射图 152 篇](incoming/README.md) |
| 补充 | [交叉核查与变体 10 篇](cross-checks/README.md) · [弱化幂集 1 篇](weaker-power-set.zh-CN.md) |

有些早稿中写的“未解决”只反映当时进度。各辑导读标出修订、反例和仍欠的步骤。例如，[有界游戏](rank-into-rank/02-bounded-tail-game.md)仍缺第一步的统一界，[短外图的最后一稿](incoming/152-short-outer-ladder-proof-sketch.zh-CN.md)仅为迁移提纲。外部论文仅作引用，未随目录分发。
