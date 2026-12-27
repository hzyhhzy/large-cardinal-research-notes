# 首次极限、泛型扩张与固定点

[English overview](../README.md) · [中文总览](../README.zh-CN.md)

本目录为研究草稿，编号 01–130，详目见下方索引。下列结论指各稿有证明的主张，尚未经独立完整审定。没有推得 I₀ 或相关确定性体系矛盾，也没有由这些模型的内部性质直接得到严格的一致性强度分离。

## 六项主要结果

1. **从小覆盖升到后继基数。** 对 [主稿 10](../main/10-canonical-transfer.md)、[12](../main/12-determinacy-with-i0.md) 的指定模型，在其转移前提下，[04](04-small-copies.md)、[05](05-normal-filter.md)、[08](08-successor-measure.md) 给出小副本覆盖、$B$ 上的正规细滤子、$\tau=\lambda^+$ 正确性及 $S^\tau_\omega$ 的非平稳理想模原子分割。由此有对 $W$ 指标交封闭的 $\tau$ 上正规非主测度。若已有 $[W]^{\le\omega}$ 上的正规细可数完备超滤子，则可升到 $[W\times\tau]^{\le\omega}$。[10](10-top-coloring.md) 在该稿列明的模型及同一前提下刻画非空 $Y$ 上**不要求正规**的版本，其充要条件为 $B\twoheadrightarrow Y$。
2. **首次极限的测度传递。** 在原始 $M=L(X), X=V_{\lambda+1}$ 及 $P=L(X_*), G=P[k]\subseteq M$ 的表示下，[12](12-limit-cover.md)–[15](15-sparse-ultrafilters.md) 证明旧测度在新模型保可数完备延拓当且仅当它在 $G$ 中同种子测度 $Q$ 作 [Fubini 交换](14-prikry-commutation.md)，延拓唯一。[20](20-regularity-recovery.md) 由正则基数表与 $X_*$ 重建 $G$。[54](54-small-complete-seeds.md) 在其稀疏模型中将指定单种子的跨模型可数完备性刻画为小集集中。
3. **生成关系及有限分解。** [30](30-stationary-generation.md)、[127](127-global-stationary-spectrum.md) 用 $\mathrm{HOD}^M$ 的统一平稳分割证明 $M[U]\subseteq M[J]$ 当且仅当 $\operatorname{Fix}J\subseteq\operatorname{Fix}U$，可在全部序数比较。这里 $J,U$ 为同一原底的 proper 见证。对 $U\in M[J]$ 若还保持 $X_*,k$，[24](24-finite-factorization.md) 将充分长的有限迭代分解为 $D\widehat U$。[129](129-unbounded-sparse-support.md) 补足 [迭代 36](../iterations/36-stationary-indices.md) 的任意高处分割计算。
4. **正规测度列的中间模型。** 在 [78](78-normal-intermediate.md) 的树 Prikry 框架下，[80](80-ideal-intersections.md)、[81](81-ideal-choice.md) 用保留子列的下标理想构造 ZF 中间模型并求选择阈值。[85](85-intermediate-classification.md) 对高度重复次数有共同有限界的情形给出分类。[87](87-unlabelled-choice.md) 用 $\mathrm{AC}_{2^\omega}$ 刻画由单条子列生成的情形。
5. **变高度泛型扩张。** [103](103-coherent-projections.md)–[107](107-lift-from-generics.md) 与 [114](114-converse-by-seeds.md) 对非降无界高度列，把可取得相同扩张刻画为删去有限开头后存在保持第二轮极限参数的真见证或恒等，按次序将两列的保留种子对应起来。[116](116-finite-right-padding.md) 把更强的整尾平移刻画为在测度右侧补有限多个因子后的 RK 等价。
6. **全长迭代和固定点谱。** [118](118-veblen-iteration.md) 起把 [确定性 138](../determinacy/138-veblen.md) 的思路用于标准种子。记 $D_\rho$ 为内部迭代的序数作用，[119](119-all-veblen-levels.md)、[122](122-absorbing-lengths.md) 得 $D_\rho D_\tau=D_{\rho+D_\rho(\tau)}$，并求出各 Veblen 层和每步固定点集。[123](123-same-iteration-fixed-sets.md)、[127](127-global-stationary-spectrum.md) 表明同一扩张决定所有长度的固定点集。[130](130-changing-generators.md) 的良基树论证允许每一步任换当前扩张的生成见证，首次 $\omega$ 极限的序数图仍相同。

## 已排除路线及缺口

* [01](01-continuous-projections.md)、[03](03-no-small-fibers.md)、[06](06-thin-lists.md) 排除若干从 $W$ 直接推到 $B$ 的方案。[05](05-normal-filter.md) 的滤子没有证明为超滤子。对原 $K_0=L(B)$ 的 $\mu_B$ 障碍见 [确定性 14](../determinacy/14-measure-sharp.md)，不可据此直接否定更大模型里的 $\mu_B$。08 中原 $K_0$ 的 $\mu_W$ 仍是前提，须区分 [确定性 13](../determinacy/13-bounded-memory.md) 的 $W^*$。
* “保极限参数、同一扩张即有相同或可比较的极限底”失效。[26](26-different-grounds.md)、[27](27-incomparable-grounds.md) 给出 $p=(J_1\cdot J)\circ J$ 的反例，[28](28-subbase-antichain.md) 给出连续统多底集。故 [21](21-second-ground.md) 的包含前提不可省。
* 任意重复次数下“同一子列理想决定全部中间模型”失效，[86](86-unlabelled-counterexample.md)、[88](88-common-choice-threshold.md) 给出反例。至于 114 的对应是否强迫下标差最终恒定，[108](108-support-at-shared-roots.md)、[109](109-earlier-inputs.md)、[117](117-ordered-rows.md) 只有限制条件。
* [39](39-stable-representations.md) 的统一稳定表示是假设，未核实引用的存在性证明。由 [35](35-filter-ranks.md)–[38](38-longer-levels.md)、[45](45-section-transport.md)–[53](53-iterated-recursion.md) 到整个 $L(X_A)\to L(X)$ 的初等性仍缺任意构造层的统一表示，不可直接引用 [40](40-lifting-from-absoluteness.md) 为已获全阶提升。

## 稿件状态和依赖

* **手稿依赖。** 典范模型手稿用于主稿 10、12 的确定性模型转移。04 直接用 Theorem 3.7，05 直接用 Theorem 2.8。01–11 中针对这些指定底模的应用、12–17 中换成确定性底模的版本、[32](32-internal-model-family.md) 和 [33](33-continuous-family.md) 的内部模型转移均须保留相应前提。08 不需该手稿的 Proposition 3.13。原始 $L(V_{\lambda+1})$ 上的迭代、生成关系和序数比较使用外层 ZFC、I₀ 及各稿另列输入，不以这份手稿为公理。
* **取代范围。** 127 加强 30、123 的 $\Theta$ 截段，129 延伸 iterate 36。原稿作为证明依赖保留。对同一扩张，[125](125-limit-stage-comparison.md) 的全极限阶段初等比较仍要求保持两个参数。[128](128-base-only-theory.md) 只保持 $X_*$ 时给出首次极限的共同序数参数理论，未得任意阶段的初等比较。130 对变见证的结果只比较首个 $\omega$ 段的序数图。118–130 为最后一批草稿，尤其需独立复核内部迭代的搬运、任意高处平稳分割及类定义的一致性。

## 逐篇索引

### 01–25

- [01 · 可数乘积上的积分经任意连续满射仍失正规性](01-continuous-projections.md)
- [02 · 大小两层样本与正规性](02-small-boards.md)
- [03 · 不连续投影的支撑障碍](03-no-small-fibers.md)
- [04 · 在 $B$ 上同时反射所有有界结构](04-small-copies.md)
- [05 · 不预设 $W$ 上的测度也有正规的两层滤子](05-normal-filter.md)
- [06 · 不能直接把 $W$ 的可数样本变成 $B$ 的可数样本](06-thin-lists.md)
- [07 · 在 $M$ 中把所有 $\lambda$ 大小的外部投影都纳入检验](07-external-projections.md)
- [08 · 后继基数上的原子分解和 $W\times\lambda^+$ 上的测度](08-successor-measure.md)
- [09 · 序数多个小集合不能穷尽 $B$](09-narrow-unions.md)
- [10 · 在 $\Theta_B$ 处排除细可数完备超滤子](10-top-coloring.md)
- [11 · $\lambda$ 与 $\Theta_B$ 之间的 club 迹](11-intermediate-ordinals.md)
- [12 · 首次极限扩张的统一覆盖及非平稳商](12-limit-cover.md)
- [13 · 对极限扩张的迹决定全部可数完备超滤子](13-trace-extensions.md)
- [14 · 种子测度的 Fubini 交换与可数完备超滤子的精确下降](14-prikry-commutation.md)
- [15 · 稀疏子列对序数超滤子的限制保持双射](15-sparse-ultrafilters.md)
- [16 · 哪些旧集合完全没有新子集](16-unchanged-powersets.md)
- [17 · 交换、矩形与旧的大集](17-cartesian-products.md)
- [18 · 逐项投影总给树 Prikry 泛型](18-projected-generics.md)
- [19 · 从单独临界列到完整根列的中间模型](19-collapse-tower.md)
- [20 · 共尾度的精确变化及从正则性重建扩张](20-regularity-recovery.md)
- [21 · 两个首次极限基底若可比较](21-second-ground.md)
- [22 · 余无限遗漏与双向初段读取](22-omitted-prefixes.md)
- [23 · 保留子列模型不能落入稀疏的像](23-retained-submodel.md)
- [24 · 保持首次极限参数的见证给出有限分解](24-finite-factorization.md)
- [25 · 两个首次极限的直接比较与共同低秩](25-iterated-comparison.md)

### 26–50

- [26 · 保持两个首次极限参数并不保证包含旧基底](26-different-grounds.md)
- [27 · 相同序数表、初等底集包含与不可比较的首次极限基底](27-incomparable-grounds.md)
- [28 · 由所有无限子列给出的不可比较初等底集](28-subbase-antichain.md)
- [29 · 第二套泛型的每个种子究竟漏掉什么](29-exact-seed-ranges.md)
- [30 · 一个固定的平稳分割判定所有见证的生成关系](30-stationary-generation.md)
- [31 · 不动序数比较与所有可良序编码的迹](31-ordinal-comparisons.md)
- [32 · 同一个确定性宇宙内的不可比较 I0 模型族](32-internal-model-family.md)
- [33 · 从无限子列连续补全到 Cantor 集](33-continuous-family.md)
- [34 · 不同首次极限底集的相对比较与平稳块](34-relative-stationary-factor.md)
- [35 · 否定步骤可用全部秩函数的商](35-filter-ranks.md)
- [36 · 语法树作输入及 $\lambda^+$ 层的完整初等性](36-variable-syntax.md)
- [37 · 底集谓词的递归构造仍可沿稀疏模型比较](37-oracle-recursion.md)
- [38 · 反复取可编码良序上的递归与构造层的延长](38-longer-levels.md)
- [39 · 稳定表示如何给出全阶稀疏比较](39-stable-representations.md)
- [40 · 从稀疏绝对性到原底集真提升](40-lifting-from-absoluteness.md)
- [41 · 所有稳定标签能同时搬入旧底模型](41-ground-trees.md)
- [42 · 第二套种子的一次投影同时在两个基底上泛型](42-common-projection.md)
- [43 · 由下一次稀疏迭代给出任意子列模型的逐点逼近](43-sparse-approximation.md)
- [44 · 稀疏生成元的种子超滤子在大模型中必失可数完备性](44-sparse-seed-incompleteness.md)
- [45 · 截面参数变化后的秩标签](45-section-transport.md)
- [46 · 用下降历史给任意基底良基关系排递归位置](46-ranked-histories.md)
- [47 · 对基底上任意已表示的良基关系取递归](47-wellfounded-games.md)
- [48 · 稀疏基底上预良序的秩不可能发生偏移](48-rank-rigidity.md)
- [49 · 每个已表示预良序长度上的全层比较](49-represented-levels.md)
- [50 · 有限次良基游戏表达式的统一高度](50-first-uniform-height.md)

### 51–75

- [51 · 基底关系递归可嵌套的准备](51-local-operators.md)
- [52 · 对更早的整段递归传入一个谓词](52-recursion-states.md)
- [53 · 沿任意已表示的良基关系递归，允许嵌套](53-iterated-recursion.md)
- [54 · 稀疏见证保持可数完备的底集种子恰是小支撑种子](54-small-complete-seeds.md)
- [55 · 同一有界种子超幂在稀疏内外的逐项一致](55-common-bounded-ultrapower.md)
- [56 · 一个遗漏位极限的序数图已经生成全部扩张](56-tail-generates-all.md)
- [57 · 一处相邻相等和一个根的值域决定整条尾部](57-one-coordinate-test.md)
- [58 · 有界种子模型由两组下标决定](58-relative-hull-lattice.md)
- [59 · 全部高参数的单点检验等价于排除一种交换投影](59-commuting-quotients.md)
- [60 · 相邻移位与根值域的两套有限支撑](60-paired-supports.md)
- [61 · 任意序数的稀疏像按何种字典序排列](61-orbit-order.md)
- [62 · 两种支撑和优先次序能在多低的序数实现](62-least-height.md)
- [63 · 有限复合的值域整除及两组生成元的最小公倍元](63-finite-range-division.md)
- [64 · 不连续点排斥与交错的值域](64-crossing-ranges.md)
- [65 · 各高度值域的非交叉分划](65-noncrossing-partitions.md)
- [66 · 给定完整分划后，优先次序仅由块最大元的排列决定](66-block-priorities.md)
- [67 · 完整分划的最小序数层级与一次删项的账目](67-height-reductions.md)
- [68 · 最小层级的下界与等号处的共尾性](68-height-lower-bound.md)
- [69 · 逐层实现所有允许的非交叉分划与次序](69-height-constructions.md)
- [70 · 原始底集上哪些有限型和无限型可实现](70-base-patterns.md)
- [71 · 有序块投影精确给出移位测度](71-shifted-measures.md)
- [72 · 不同长度的有序块给出新的纯底模嵌入](72-block-embeddings.md)
- [73 · 全扩张上的块映射与变高度的直极限](73-expanded-block-limit.md)
- [74 · 变长块插入第二极限的标准种子，分解原来的首次极限](74-intercalated-limit.md)
- [75 · 一组投影共用前面的坐标](75-shared-coordinates.md)

### 76–100

- [76 · 哪些输出列能从另一列恢复](76-block-model-order.md)
- [77 · 只加入临界点列时的精确包含关系](77-critical-model-order.md)
- [78 · 正规测度列的 Prikry 扩张中，旧集合的新子集由子列精确生成](78-normal-intermediate.md)
- [79 · 一个模型只取临界点列时的全部两两交](79-critical-intersections.md)
- [80 · 正规 Prikry 子列的模有限类与任意交](80-ideal-intersections.md)
- [81 · 理想模型的第一处选择失败](81-ideal-choice.md)
- [82 · 扩张里全部正规泛型列的识别](82-normal-generic-points.md)
- [83 · 不同剩余名字可以用同一个尾子列参数区分](83-uniform-tail-witnesses.md)
- [84 · 用同一个子列变量作任意多个成员检验的可能结果](84-small-profile-families.md)
- [85 · 有标模有限表与 ZF 中间模型的分类](85-intermediate-classification.md)
- [86 · 相同的全部保留子列可以给出连续统多个不同的 ZF 模型](86-unlabelled-counterexample.md)
- [87 · 只有保留理想而没有标号时的选择上界](87-unlabelled-choice.md)
- [88 · 同一理想反例中的选择恰在 $\mathfrak b$ 失败](88-common-choice-threshold.md)
- [89 · 逐点逼近稀疏首次极限，保持同一目标](89-approximating-the-limit.md)
- [90 · 任何正高度分组模型与任意稀疏扩大底集只有旧的共同部分](90-crossing-at-the-limit.md)
- [91 · 无界高度分组扩张还排斥有界种子](91-bounded-crossing-at-the-limit.md)
- [92 · 有限的分组投影与删项投影共有多少信息](92-finite-common-outputs.md)
- [93 · 分组模型与原坐标子列模型的共同序数集](93-block-subsequence-intersection.md)
- [94 · 单个公共因子检验与交换投影完全等价](94-one-factor-equivalence.md)
- [95 · 与种子测度交换的超滤子属于纯模型](95-commuting-filters-descend.md)
- [96 · 交换超滤子的弱编码与小基](96-weak-coding.md)
- [97 · 交换推前等价于有限根图上的不变量](97-ternary-invariant.md)
- [98 · 单生成应用代数内的有限路径障碍](98-finite-terms-obstruction.md)
- [99 · 每个交换投影的典型纤维都支持无小集的种子测度](99-large-fibres.md)
- [100 · 移位种子有序积的相邻换位与任意排列](100-permuting-products.md)

### 101–125

- [101 · 任意无限排列仍传递树 Prikry 泛型性](101-infinite-permutations.md)
- [102 · 任意高度列的非降表示及有限下极限分类](102-height-normal-form.md)
- [103 · 树泛型之间的有限积投影](103-coherent-projections.md)
- [104 · 非降无界高度列的初等比较和计数界](104-sparse-comparison.md)
- [105 · 扩张相等时比较图只差有限多个生成元](105-finite-extra-seeds.md)
- [106 · 有限项代换保留整条序列的泛型性](106-finite-term-transfer.md)
- [107 · 两列泛型之间的包含给出全模型上的初等映射](107-lift-from-generics.md)
- [108 · 共同根以前的支撑和临界点计数](108-support-at-shared-roots.md)
- [109 · 一个独立的较早输入迫使全部更早输入落入值域](109-earlier-inputs.md)
- [110 · 双向有限读名使整个目标前缀的推前最终按积延长](110-full-prefix-law.md)
- [111 · 早期有限推前对所有秩段的精确公式](111-ordinal-law.md)
- [112 · 只用有限分布判定两类树强迫能否给出同一个扩张](112-prefix-criterion.md)
- [113 · 有限前缀分布在何时自动传给逐结点检验](113-prefix-selection.md)
- [114 · 真见证把一条保留根子列送到另一条就足够](114-converse-by-seeds.md)
- [115 · 等扩张的早期分布恰给出真见证的全种子](115-prefix-measure-recovered.md)
- [116 · 最终平移等价于在测度右侧补有限个原始因子](116-finite-right-padding.md)
- [117 · 两种稀疏有序积前后相接的精确正规形](117-ordered-rows.md)
- [118 · I₀ 迭代的 Veblen 公式](118-veblen-iteration.md)
- [119 · 任意 Veblen 层都是一次迭代，以及迭代长度的递归](119-all-veblen-levels.md)
- [120 · 临界点处的首个例外和共同不动点集](120-first-index-boundary.md)
- [121 · 任意两段迭代的不动点集何时相同](121-fixity-intervals.md)
- [122 · 共同不动点的迭代长度恰好枚举全部 $T$ 点](122-absorbing-lengths.md)
- [123 · 同一扩张决定全部迭代长度下的不动点](123-same-iteration-fixed-sets.md)
- [124 · 有限测度投影控制所有非零极限步的序数作用](124-finite-projection-iteration.md)
- [125 · 同一起点扩张、保极限参数时，所有极限步有相同序数图](125-limit-stage-comparison.md)

### 126–130

- [126 · 每一个有限块都含原始投影时，极限长度的序数作用完全相同](126-absorbing-products.md)
- [127 · 任意高处的平稳分割和全序数固定点谱](127-global-stationary-spectrum.md)
- [128 · 只保持首次极限底集时的共同理论与逐点恢复](128-base-only-theory.md)
- [129 · 任意高处读取稀疏支撑与有限生成模型](129-unbounded-sparse-support.md)
- [130 · 逐步更换生成见证的首次极限](130-changing-generators.md)
