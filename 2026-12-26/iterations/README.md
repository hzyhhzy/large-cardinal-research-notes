# I0、I1 的首次极限与有界种子迭代

[English overview](../README.md) · [中文总览](../README.zh-CN.md)

2026-12-27 研究草稿导读。**没有得到 ZFC + I0 或 ZFC + I1 的矛盾。** 以下各项均是有证明草稿的候选结果，尚未完成整条依赖链的独立复核，不作优先权主张。

外层取 ZFC。除第 2 项注明的范围外，以 proper I0 见证 $J:M=L(X)\to M$ 为起点，$X=V_{\lambda+1}$，$\kappa=\operatorname{crit}J$，$\Theta=\Theta_X^M$。$J_0=J$，$J_{n+1}=J_n\cdot J_n$ 为自应用，$i_n=J_n|V_\lambda$。$I_m:M\to P$ 是从第 $m$ 步进入首次极限的嵌入，$\lambda_*=I_0(\lambda)$，$X_*=V_{\lambda_*+1}^P$，$k=J_\omega$，$G=P[k]$。高图作集合时仅用所需的有界限制或扩展模型中的图。起点依赖见 [主 01](../main/01-escape-and-stationarity.md)、[主 22](../main/22-intersection.md)，尤其要分清 $P,G,M,M[J]$ 的幂集和选择范围。

## 六项主要结果

1. **首次极限的 Prikry 表示和子列模型。** 由 $k$ 的低图作种子，$x_n=I_{n+1}(i_n)$ 构成显式泛型，$M=G[\vec x]$。$M_A=G[\vec x_A]$ 满足 $M_A\cap M_B=M_{A\cap B}$，共同生成 $M_{A\cup B}$，包含等价于下标模有限包含。无限子列有相容的初等映射 $\Pi_A:M\to M_A$，且 $X_A=V_{\lambda+1}^{M_A}\prec X$。参见 [03](03-prikry-presentation.md)、[04](04-intermediate-models.md)、[05](05-sparse-iteration.md)、[07](07-elementary-subsequences.md)、[16](16-quotient-genericity.md)。03 已说明与前人工作的关系。

2. **I1 有界迭代的交模型及选择阈值。** 对低图 $v$ 取 $B(v)=[v^+[X]]_{V_\lambda}$，即允许 $V_\lambda$ 内有界种子求值的闭包。反复取相应有界种子超幂，有限阶段的交 $W$ 满足 ZF 和 DC。稿中得到 $W\models\mathrm{AC}_\theta$ 当且仅当 $\theta<\mathfrak b$，这里 $\mathfrak b$ 是最终支配序的无界数。阈值证明也给出 I2 全宇宙迭代和 I0 稀疏系统的相应版本。参见 [57](57-i1-bounded-ultrapower.md)、[62](62-i1-intersection.md)、[64](64-intersection-cover.md)、[65](65-choice-failure.md)、[68](68-diagonal-support.md)、[69](69-choice-threshold.md)。

3. **另一族底集能区分单个坐标。** 记 $Y=V_{\lambda_*}^P$，$R_\omega=[I_0[X]]_Y$，$\mathcal D_A=L(R_\omega,\vec x_A)$，$K[A]=X_*\cap\mathcal D_A$。则 $K[A]\prec X_*$，它是各有限 $F\subseteq A$ 的 $K[F]$ 之并，交对应下标的真正交，$x_i\in K[A]$ 恰当 $i\in A$。这与第 1 项的模有限模型不同。见 [55](55-bounded-seed-factors.md)、[58](58-exact-bounded-intersection.md)、[89](89-sparse-bounded-bases.md)、[90](90-coordinate-bases.md)、[96](96-sparse-bounded-maps.md)、[97](97-finite-coordinate-maps.md)。

4. **高因子的首个分歧及共同的正则基数表。** 写 $U=b_{i_0}:M\to\mathcal A=L(B(i_0))$，$J=EU$，$B:M\to L(R_\omega)$ 为有界种子首次极限，$d=B^{-1}I_0$ 先只定义在序数上。令 $\beta=\operatorname{crit}E$，$c=|\beta|^M$。稿中得到 $\beta=(c^+)^{\mathcal A}<(c^+)^M=E\beta$。令 $e$ 递增枚举 $M$ 中大于 $\lambda$、被所有 $V_\lambda$ 内小域可数完备超滤子超幂固定的正则，则 $\gamma=\operatorname{crit}d=\sup_{\xi<\kappa}e_\xi$，$e_\kappa=E\beta$，且同一张 $e|\lambda$ 满足 $M=L(B(v),e|\lambda)=L(K[F],e|\lambda)$，对 57 的任意低图 $v$ 和有限 $F$ 成立。见 [102](102-high-factor-prefix.md)、[103](103-high-ordinal-equalizer.md)、[117](117-regular-break-index.md)、[119](119-high-successor-collapse.md)、[120](120-first-high-disagreement.md)、[121](121-fixed-regular-table.md)、[122](122-universal-ordinal-table.md)。

5. **共尾度判据和共同正规迹。** 取 $S=\{\alpha<\Theta:\operatorname{cf}^M\alpha\le\lambda\}$，则 $G=L(X_*,S)$，$M[J]=L(X,d^{-1}[S])$。令 $a=U\gamma$，$\eta=E\beta$，$D_b$ 为 $J$ 在种子 $b$ 处导出的 $\gamma$ 上的超滤子。$D_\beta,D_a,D_\eta$ 在每个 $L(V_\lambda,z)$、$z\in X$ 上给同一正规迹，但对 $S\cap\gamma$ 判定不同，因此 $S\cap\gamma$ 不在其中任一个模型。可再加有界于 $\gamma$ 的序数集参数。见 [127](127-cofinality-test.md)、[134](134-pulled-normal-pair.md)、[135](135-common-normal-trace.md)、[136](136-all-base-common-trace.md)、[137](137-bounded-parameters.md)。135 的唯一性论证要求对外层可数列有非空交。

6. **变更二阶底集的边界。** 若 $T\subseteq X$ 在 $M$ 中，则 $J(T)=U(T)\iff I_0(T)=B(T)\iff |T|\le\lambda$，用到 [142](142-small-base-classification.md) 核引的 Cramer 完美集定理。若 $T\subseteq[\xi]^{\le\lambda}$ 且 $\xi<\gamma$，前两个等式各等价于每个大小至多 $\lambda$ 的 $c\subseteq\xi$ 仅包含至多 $\lambda$ 个 $T$ 的成员，也等价于全部截面 $\{t\cap c:t\in T\}$ 都满足该大小界。见 [143](143-all-small-rank-parameters.md)、[144](144-wellordered-unions.md)、[145](145-small-support-families.md)。

## 四条排除结果与剩余缺口

* **按支撑数直接数根的路线失效。** [21](21-block-powers.md) 把起始见证换成普通幂的适当化，$r$ 元支撑可容纳至少 $\binom{mr}{m}$ 张根。不能由有限支撑推出根只有原来的坐标。
* **把任意低图的有界种子包含推广为普通值域包含失效。** [101](101-bounded-range-counterexample.md) 给出反例。[87](87-successor-comparison.md)、[88](88-low-support-equivalence.md) 的特定同方根条件仍须保留。低图的存在本身也不给高层真提升。
* **通过任意大的 $T\subseteq X$ 把共同迹拼成全模型自映射的路线失效。** [142](142-small-base-classification.md) 收紧了 [104](104-common-constructible-actions.md)、[137](137-bounded-parameters.md) 的适用范围。满足所需等式的底集都能用单个低码枚举。即使每个局部模型都有相同的序数作用，也没有得到全部模型的并对任意参数列封闭。
* **由子列初等性直接推出全阶泛型绝对性仍缺证明。** [08](08-infinitary-levels.md) 在 $\lambda^+$ 端点的部分结论已由 [极限模型 35](../limit-models/35-filter-ranks.md)、[极限模型 36](../limit-models/36-variable-syntax.md) 加强。全高度情形见 [极限模型 39](../limit-models/39-stable-representations.md) 的条件分析。不得将 [39](39-sparse-hypothetical-lift.md) 中假定存在的提升当作已构造。

## 重点复核与材料范围

* 优先复核 68–69 的同时表示和交内选择、117–122 的序数商在不同模型间的一致性、135–137 的外部完备性与非良序底集上的 Łoś 步骤。[107](107-common-small-projection.md) 解释了为何普通序数超滤子上的完整 Łoś 不能默认为真。
* 最后一批 [146](146-first-cover-gap.md)、[147](147-first-gap-fixed.md) 仍需复核。对每个 $f:X\to[\xi]^{\le\lambda}$，能否找到一个大小至多 $\lambda$ 的块包含超过 $\lambda$ 个输入的输出？草稿覆盖 $\xi\le\sup_{\alpha<\lambda}e_\alpha$。若存在最小失败点 $\delta$，则它小于 $\Theta$，被 $I_0$ 固定且 $\omega<\operatorname{cf}^M\delta<\kappa$。仅为这个固定性结论，可先看 147 第 6 节的短证。[148](148-ordered-pair-homogeneity.md)、[149](149-diagonal-pair-forcing.md) 只给充分条件和强迫引理，尚缺把任意预良序的有序点对比较传到泛型扩张的证明。
* [29](29-braid-criterion.md)–[32](32-bounded-counts.md) 单列有限项和辫群计算。[31](31-height-counterexample.md) 的反例仍需独立核验。随文程序只检验有限计算。

## 逐篇索引

### 01–25

- [01 · 首次极限处混合共尾度的精确界限](01-mixed-cofinalities.md)
- [02 · 首次极限强迫的反链谱](02-antichain-spectrum.md)
- [03 · 首次极限扩张的显式 Prikry 表示](03-prikry-presentation.md)
- [04 · 子列中间模型的交与并](04-intermediate-models.md)
- [05 · 稀疏迭代与子列中间模型](05-sparse-iteration.md)
- [06 · 子列之间的可定义闭包](06-definability-and-shifts.md)
- [07 · 子列基底的初等性](07-elementary-subsequences.md)
- [08 · 用旧模型小集覆盖构造层的公式](08-infinitary-levels.md)
- [09 · 首次极限基底的另一个初等扩张](09-first-limit-enlargement.md)
- [10 · 新嵌入也可以有旧临界列](10-first-disagreement.md)
- [11 · 用相邻移位判别子列基底](11-equalizers.md)
- [12 · 首步上界的正规投影](12-first-cap-projection.md)
- [13 · 从最终固定的树反射无穷公式真值](13-stationary-truth-reflection.md)
- [14 · 非反射集在首次极限的两个位置](14-shifted-nonreflection.md)
- [15 · 有限个提升与同一条 Prikry 泛型](15-finite-lifts-and-forcing.md)
- [16 · 补位的商强迫在提升模型上仍然泛型](16-quotient-genericity.md)
- [17 · 活动在首次极限基底上的平方根与序数值域](17-ordinal-root-test.md)
- [18 · 任意提升子列的交与有限交的等价性](18-reducing-intersections.md)
- [19 · 用低秩编码排除可比的不同平方根](19-coding-and-comparable-roots.md)
- [20 · 有限支撑的平方根与 Fubini 幂的自投影](20-rk-root-correspondence.md)
- [21 · 普通复合给出的分块反例](21-block-powers.md)
- [22 · 任意有限删项复合的首次极限](22-finite-deletions.md)
- [23 · 反复应用的根的精确支撑](23-iterated-root-support.md)
- [24 · 任意见证下的三元非坐标投影](24-ternary-projection.md)
- [25 · 以左除给出的奇数元投影](25-odd-left-division.md)

### 26–50

- [26 · 共同应用像把序数一致提升为全低图一致](26-common-application.md)
- [27 · 二元投影在单生成代数闭包内没有新解](27-binary-closure.md)
- [28 · 有限值域的生成与任意平方根的交](28-seed-hulls.md)
- [29 · 有限项的支撑判定和投影生成](29-braid-criterion.md)
- [30 · 有限项删去坐标的充要条件](30-deleting-a-coordinate.md)
- [31 · 五股特殊辫的高度可以到六](31-height-counterexample.md)
- [32 · 有界高度的平方根计数与至少三层的高度差](32-bounded-counts.md)
- [33 · 只固定首次极限的底集就足够排除稀疏提升](33-preserving-the-base.md)
- [34 · 原始见证逐项判别支撑](34-fixed-seeds.md)
- [35 · 首次极限底集和极限见证都相同的呈现](35-presentations.md)
- [36 · 由平稳分割同时读取两层见证和任意稀疏模型](36-stationary-indices.md)
- [37 · 原始见证在首次极限高度最小时不能有有限支撑](37-minimal-height.md)
- [38 · 补位商中保持保留位的有限改动](38-quotient-homogeneity.md)
- [39 · 稀疏生成元的低码若能作用于整个 $H$](39-sparse-hypothetical-lift.md)
- [40 · 低秩稀疏生成元给出的一列不可比较基底](40-incomparable-low-bases.md)
- [41 · 两个交错前缀的左除](41-finite-divisions.md)
- [42 · 周期子列的补位商及序数图的单坐标归属](42-periodic-quotient.md)
- [43 · 一步平移不改变新极限在共同参数上的真值](43-translation-invariance.md)
- [44 · 不可比较基底的逐点极限](44-pointwise-limit.md)
- [45 · 一个不同于原坐标子列的补充底集](45-complement-base.md)
- [46 · 稀疏相对底集与首次极限的精确拉回](46-pullback-bases.md)
- [47 · 无条件的序数逐点稳定与遗漏位的无限复合](47-eventual-ordinal-stability.md)
- [48 · 所有足够长前缀的一致固定](48-uniform-long-prefixes.md)
- [49 · 任意有限应用与普通复合项在趋于恒等的变量上稳定](49-stability-of-terms.md)
- [50 · 稀疏模型的可数完备种子恰好由值域尾部给出](50-complete-seeds.md)

### 51–75

- [51 · 任一无穷补位子列都检出同一批失完备种子](51-all-infinite-subextensions.md)
- [52 · 从保留列内部读出可数完备的全部低种子](52-internal-seed-sets.md)
- [53 · 值域不能互含低图，及极限中被排除的真提升](53-mutual-range-obstruction.md)
- [54 · 极限交中有初等子结构，且其中的低图可有很高的局部提升](54-hull-and-local-roots.md)
- [55 · 有界种子超幂及其高临界点因子](55-bounded-seed-factors.md)
- [56 · 删除单个位置等于加入一个低图](56-single-deletion-models.md)
- [57 · I1 本身给出的内模型与反复收缩](57-i1-bounded-ultrapower.md)
- [58 · 全部坐标的有界参数子结构给出精确交](58-exact-bounded-intersection.md)
- [59 · 无限尾判据等于有界种子集中](59-bounded-tail-criterion.md)
- [60 · 全部有限次幂的可数完备种子及其模型](60-finite-powers.md)
- [61 · 稀疏移位下所有有限与无限交的拉回公式](61-interval-intersections.md)
- [62 · I1 的有界种子迭代、交模型及外在自嵌入](62-i1-intersection.md)
- [63 · I0 下交模型与首次极限的两种低部](63-two-low-parts.md)
- [64 · 交模型上任意旧域函数的覆盖与精确共尾度表](64-intersection-cover.md)
- [65 · I1 有界种子交模型中一个精确的选择失败](65-choice-failure.md)
- [66 · 一个模有限的低秩参数足以恢复整个交模型](66-germ-recovery.md)
- [67 · I2 全宇宙迭代也有同一选择障碍](67-i2-choice-degrees.md)
- [68 · 逐层保留一个元素的有界种子表示](68-diagonal-support.md)
- [69 · 交模型的一般选择公理阈值及可数依赖选择](69-choice-threshold.md)
- [70 · 由极限底模和全部限制图的模有限类恢复交](70-projection-classes.md)
- [71 · 对角限制图是逐层改变测度的树 Prikry 泛型](71-diagonal-prikry.md)
- [72 · 逐坐标可比较的树 Prikry 投影模型的交](72-tree-intersections.md)
- [73 · 单个旧集合子集所需的最小对角高度](73-minimal-height-functions.md)
- [74 · 任意对角子模型族的交与选择阈值](74-arbitrary-intersections.md)
- [75 · 对角子模型交的三类实例](75-choice-examples.md)

### 76–100

- [76 · 树 Prikry 投影纤维上的有限改动](76-fiber-symmetry.md)
- [77 · 用有限多个限制图解释整个模有限类模型中的真值](77-germ-truth.md)
- [78 · 提升高临界点因子到整个有界种子迭代的交](78-lifted-intersection.md)
- [79 · 由有界种子生成的底集检验有限支撑](79-hull-support.md)
- [80 · 有界种子生成的两个子结构不能互含相应低图](80-bounded-mutual-obstruction.md)
- [81 · 同一平方的有界种子底集包含迫使序数逐点支配](81-root-domination.md)
- [82 · 同一平方的 I1 低图由有界种子底集单向确定](82-square-root-rigidity.md)
- [83 · 多个根的普通复合和有界种子支配](83-product-domination.md)
- [84 · 两个低秩底集恢复全部稀疏模型](84-two-base-recovery.md)
- [85 · 有序根列等价于单张祖先图](85-tuples-and-ancestors.md)
- [86 · 恢复稀疏模型的有限根条件及其非泛型性](86-nongeneric-filter.md)
- [87 · 把有界种子比较推进到后继基数及下一次极限](87-successor-comparison.md)
- [88 · 从有界种子支撑到普通值域和精确支撑](88-low-support-equivalence.md)
- [89 · 在原始高度取稀疏映射的有界种子底集](89-sparse-bounded-bases.md)
- [90 · 由任意坐标生成的第二族低秩底集](90-coordinate-bases.md)
- [91 · 稀疏低秩底集在扩张地面上的生成](91-stationary-recovery.md)
- [92 · 有界种子和有限种子积的相交估计](92-bounded-seed-intersection.md)
- [93 · 一个缺位由相应低图和有界种子交识别](93-first-missing-coordinate.md)
- [94 · 两种有界支撑的联合检验](94-paired-bounded-supports.md)
- [95 · 两个不同低秩底集联合生成与单模型的分离](95-coordinate-models.md)
- [96 · 有界种子稀疏映射的复合与共同限制](96-sparse-bounded-maps.md)
- [97 · 有限坐标模型的有界种子映射](97-finite-coordinate-maps.md)
- [98 · 交错位置的有界种子交](98-bounded-crossing.md)
- [99 · I1 上三张低图的有界种子交](99-general-bounded-crossing.md)
- [100 · I1 有界种子底集的非交叉分划及全部可数型](100-bounded-partitions.md)

### 101–125

- [101 · 有界种子底集包含不能普遍推出普通值域包含](101-bounded-range-counterexample.md)
- [102 · 高因子在所有较低层的限制可放进同一有限坐标模型](102-high-factor-prefix.md)
- [103 · 有界种子首次极限枚举固定点，真极限在它的值域内](103-high-ordinal-equalizer.md)
- [104 · 同一个高序数映射在许多相对构造模型上的初等性](104-common-constructible-actions.md)
- [105 · 等化子对有界种子稀疏映射的双向封闭](105-sparse-equalizer-action.md)
- [106 · 高因子的第二条临界点列](106-high-critical-sequence.md)
- [107 · 序数超滤子的统一小投影与 Łoś 判据](107-common-small-projection.md)
- [108 · 任意序数种子的求值类与高因子值域的精确交](108-ordinal-hull-intersection.md)
- [109 · 小超幂中的外部正规测度](109-external-normal-factor.md)
- [110 · 在序数上延拓高因子给出的外测度](110-filter-extension.md)
- [111 · 大共尾度上的 club 商与高因子正规测度的内化](111-internal-high-measures.md)
- [112 · 高临界点在原模型中必奇异，首个越过点也必奇异](112-high-regular-index.md)
- [113 · 两种 club 商及首次极限的共同高共尾度部分](113-common-high-atoms.md)
- [114 · 用一个小超滤子的序数积逐点读出正则表的分歧](114-regular-products.md)
- [115 · 一个正规细小超幂已经出现正则性分歧](115-one-fine-ultrapower.md)
- [116 · 外宇宙里的同一序数积和一个共尾度限制](116-external-cofinalities.md)
- [117 · 正则表的首个分歧下标由临界点决定](117-regular-break-index.md)
- [118 · 在参数 HOD 中过高临界点的二阶初等性](118-high-hod-reflection.md)
- [119 · 高临界点是两边同一基数的不同后继](119-high-successor-collapse.md)
- [120 · 首个不等点就是 $\gamma$，而 $U$ 固定整个后继基数](120-first-high-disagreement.md)
- [121 · 被全部小超幂固定的正则和高低临界列的共轭](121-fixed-regular-table.md)
- [122 · 一张序数可定义表同时恢复所有有界种子外层](122-universal-ordinal-table.md)
- [123 · 在一个正规测度上任意贴近首个低图的根](123-normal-root-reflection.md)
- [124 · 两个极限对小超幂的首个不同输入](124-first-product-disagreement.md)
- [125 · 哪些极限底层超滤子在外层仍可数完备](125-small-domain-trace.md)

### 126–149

- [126 · 序数超幂图在高等化子上的共轭](126-conjugating-small-products.md)
- [127 · 一个共同共尾度集合及其一次逆像生成完整高扩张](127-cofinality-test.md)
- [128 · 高共尾度处的精确连续性和不动点](128-high-continuity.md)
- [129 · 共尾度集合的分层和相对构造模型上的因子](129-cofinality-layers.md)
- [130 · 同一个带选择内模型上的高临界点尾移位](130-high-common-shifts.md)
- [131 · 首个高极限层的两条种子列](131-high-seed-separation.md)
- [132 · 两个种子的求值闭包在高部完全分离](132-high-hull-gap.md)
- [133 · 第二个种子也正规，并可单独内化](133-high-normal-pair.md)
- [134 · 三条高层列在原始高度的三个超滤子](134-pulled-normal-pair.md)
- [135 · 在非良序底集上的临界点正规测度唯一性](135-common-normal-trace.md)
- [136 · 所有可用二阶底集上的同一正规迹](136-all-base-common-trace.md)
- [137 · 允许任意有界关系，并把满射界降为严格界](137-bounded-parameters.md)
- [138 · 三列连同稀疏像在共同二阶域上的全部有限型](138-all-base-joint-types.md)
- [139 · 从有限支撑测度迭代读出高临界点的全体](139-critical-spectrum.md)
- [140 · 每个可用底集上的第四条种子列和共同不可分辨元](140-fourth-column.md)
- [141 · 首次极限中的正规种子恰为一整段不可分辨元](141-seed-spectrum.md)
- [142 · 可用的 $X$ 子集实际上都可用一个低码枚举](142-small-base-classification.md)
- [143 · 首个分歧以下两个首次极限相同的全部参数](143-all-small-rank-parameters.md)
- [144 · 良序族中所有小 $X$ 子集的并，以及任意序数集的窄族](144-wellordered-unions.md)
- [145 · 用小块内的成员数判定更高集合族](145-small-support-families.md)
- [146 · 小块判据的首个可能失败处不能有可数共尾度](146-first-cover-gap.md)
- [147 · 小块判据的失败点在首次极限下不动](147-first-gap-fixed.md)
- [148 · 用有序点对的 Prikry 齐性控制任意多张序数表](148-ordered-pair-homogeneity.md)
- [149 · 有序点对的对角 Prikry 强迫与齐性](149-diagonal-pair-forcing.md)
