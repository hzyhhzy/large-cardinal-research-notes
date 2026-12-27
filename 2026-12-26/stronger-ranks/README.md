# 共同临界点、两条方程与回返

[English overview](../README.md) · [中文总览](../README.zh-CN.md)

本目录以 ZF 为背景。[07](07-stationary-equations.md) 固定两条方程。[10](10-outer-measure.md) 要求一张外图先给出测度，再让每个输入的响应首跳集都属于它。下面各项都是在所列前提下的条件推导。没有证明 07、10、$R_1$ 或 $R_2$ 相容，也没有得到它们的反证。存在较弱理论的传递模型是本文所说的强度下界。固定参数处分离与理论一致性强度严格分离需分别判读。

## 六条主要结果

1. **一次族内回返。** [12](12-return-of-the-jump-set.md) 定义 $R_1(\Theta)$。每个输入只求无界的两式族 $K$，有一张 $j\in K$ 满足 $S\cap j(d)\in j(D)$，其中 $d,D,S$ 是该族的临界点、共同测度与首跳集。一次响应即给 $10(d)$。对所有输入成立便给 $V_\Theta$ 中无界多个 10 高度。这里未预给 $\Theta$ 上的外测度。
2. **共同作用的传递模型下界。** [130](130-pairseg-reflects-segact-and-follows-from-one-outer-map.md) 从 10 得到一座满足 $\mathsf{PairSeg}(d)$ 却缺少相应内部短外图的传递 ZF 模型，并继续在其中反射 [70](70-iterated-model-lower-bound.md) 的 $\mathsf{SegAct}$。[131](131-finite-left-application-stabilizes-the-entire-family.md) 说明如何稳定一整族的作用。[136](136-three-commuting-levels-and-a-pairseg-array-in-all-generic-worlds.md) 的多模型版本使用更强前提，不应全部归给 10。
3. **同一批图在多座模型上相容。** [108](108-one-row-and-one-extra-level.md) 的一行保留早期族及一张向外图。[139](139-a-single-ambient-map-gives-a-compatible-array-of-rows.md) 从一次回返保留真实环境自图，得到成列相接的行。[142](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md) 和 [143](143-all-actual-predecessors-and-an-interleaved-model-hierarchy.md) 在有限 $m\ge2$ 时给出逐步传递模型下界 $\mathsf{Row}_{m+1}\Rightarrow\mathsf{RowU}_m\Rightarrow\mathsf{Row}_m$。[147](147-common-actions-on-actual-inclusions-row-embeddings-and-power-sets.md) 中同一组低图同时作用于真实模型包含、行间初等图和各层外部幂集。关于任意固定有限批参数的结论取在相应大集上。
4. **可数极限的确切分支门槛。** [155](155-one-label-and-the-existential-predicate-test.md) 把自然延长保持 $\Sigma^1_1$ 化为带一个任意标签的塔对每列给定大集都有共同分支。[158](158-unlabelled-compactness-is-strictly-weaker-for-actual-rows.md) 在最小相关目标处区分无标签版本。[159](159-a-stable-family-of-approximations-by-synchronizing-rank-comparisons.md) 是不依赖本项目其余假设的 ZF 子树引理，证明中同步比较失败秩，避免逐层选分支。
5. **一张全高测度给出高低两行。** [162](162-one-full-height-measure-yields-a-common-map-and-its-square-roots.md) 在满高度坍缩、细性及单值正规性下得到多值正规性和 $q_M\cdot q_M=j$ 几乎处处。[163](163-a-single-law-supporting-both-ambient-rows-and-their-roots.md) 把低处样本条件与固定测度所对应的环境行等同，且根本身也给真实行。一次回返给出此原则的传递模型。基础超滤计算与已有 pre-Reinhardt 结果的关系见 162 和 [164](164-second-power-extensions-and-the-exact-threshold-for-choice.md)，不把已有刻画列作原创。
6. **递归回返与种子记录。** [165](165-iterating-the-measure-test-inside-one-family.md) 令 $S^0=S$，$S^{\alpha+1}=\{i(d):S^\alpha\cap i(d)\in i(D)\}$，极限取交。要求每个输入有 $S^\alpha\ne\varnothing$ 的响应，记 $R_\alpha$。固定 $\alpha$ 时，$R_{\alpha+1}$ 给出 $V_\Theta$ 内无界多共同测度支撑的 $R_\alpha$。[166](166-an-ambient-family-containing-almost-every-application-root.md) 从 $R_2$ 得中间原则 $\mathsf{Root}$，几乎每张应用根本身属于保持原输入的真实无界两式族，并在其中回返。[168](168-each-additional-common-seed-raises-the-least-jump.md) 只用一次 $R_1$ 响应。在其固定标记的检验中，多规定一张共同种子测度就严格升高最小首跳 $y_F<y_{F+1}$。这是首跳的严格不等式。

## 已排除的路线和剩余缺口

* **回返整个成员。** [79](79-no-return-of-an-entire-member.md) 排除 $j\restriction V_c\in(j\cdot k)(H_j)$。[80](80-the-second-jump-must-drop.md) 仅用第一式便强制替代成员的第二跳下降，是此项的较短证明。79 的图码论证仍给额外截段信息。[81](81-descent-for-positive-tests.md) 控制迭代时各层的最小第二跳。未排除只回返首跳，替代成员对整个 $D$ 的像可能改变。
* **给每个首跳挑图，或把联合测度逐纤维拆开。** 10 第二节排除在相应大集上同时选择成员甚至可数测试序列。[144](144-no-fiberwise-probability-even-with-an-actual-joint-ultrafilter.md) 给出有真实联合超滤时仍不能按所列条件逐纤维赋概率的例子。[146](146-commuting-pointwise-but-the-pushforward-loses-both-properties.md) 表明逐图交换也不足以保持整行测度。
* **由有限相容直接作可数合并。** [150](150-arbitrary-finite-approximations-and-an-empty-countable-intersection.md) 至 [154](154-a-canonical-tower-with-no-branch-between-two-compact-towers.md) 给出不同层次的失败。168 的最小首跳处，下一张测度可以随有限检验改变，尚不能固定该项。也不能把任意外给序数代入 168 的长度规则后照搬反射。
* **把可定义性界当成全序列严格增加。** [167](167-a-long-sequence-avoiding-all-low-values-definable-from-its-past.md) 的界只作用于给定过去史及允许参数能定义的值。任意较早下标可能缺失。没有从该界推出不相容。

## 核查重点与修订

* 01–168 均为研究草稿。优先复核 12、79–81、130、142–143、147、155、162–166。167–168 刚成稿，尤其要独立复查 167 在奇异高度的有界表和 168 的有限末段搬运。未作形式化验证。
* 目前没有整篇已确认失效的编号稿。80 缩短 79 的主反证。142–143 降低了 [141](141-one-normal-measure-on-rows-and-simultaneous-extensions.md) 中取得单行测度的前提，141 的环境阵列另有内容。155 的带标签判据不能删标签。各篇列作尝试或障碍的命题不应提升为正面结果。

## 逐篇索引

### 01–25

- [01 · A shared seed for cofinal first jumps](01-common-support.md)
- [02 · A fixed set of lower maps across arbitrarily large domains](02-cofinal-extensions.md)
- [03 · Simultaneous preservation of lower embeddings](03-joint-lifts.md)
- [04 · A common image up to one power set](04-one-power-set.md)
- [05 · Coherent families with a common critical point](05-coherent-family.md)
- [06 · Factorization, the jump gap and a finite-fragment trap](06-factorization.md)
- [07 · A stationary family governed by two equations](07-stationary-equations.md)
- [08 · The direct limit at one power set](08-direct-limit.md)
- [09 · What can and cannot be selected from the stationary family](09-external-coding.md)
- [10 · One outer measure and a compulsory multiplicity theorem](10-outer-measure.md)
- [11 · 以整个平稳族为取样对象的正规超滤](11-normal-measure-on-families.md)
- [12 · 只用一次族内的测度检验](12-return-of-the-jump-set.md)
- [13 · 只用首个幂集上的等式，同时实现任意长的取样切点列](13-unbounded-jumps-to-samples.md)
- [14 · 以一座真类塔同时处理所有低处自图](14-one-class-tower.md)
- [15 · 直极限能判定哪些测度检验](15-supported-sets-and-the-measure.md)
- [16 · 同一早图使类模型严格缩小](16-descending-class-models.md)
- [17 · 最小临界点只容许一个目标高度](17-isolated-targets.md)
- [18 · 首次实现高度的序型与一个固定的函数商](18-first-target-order.md)
- [19 · 把共同支撑测度与外图分开](19-separating-the-support-from-the-outer-map.md)
- [20 · 在 10 的原高度同时得到不能实现的共同测度](20-virtual-support-at-the-first-target.md)
- [21 · 同一个测度空间里的实现与逼近](21-stationary-families-and-closure.md)
- [22 · 逼近测度的平均与直极限看不到的分歧](22-average-and-invisible-disagreement.md)
- [23 · 所有真实测度的共同前驱](23-common-predecessors.md)
- [24 · 高处扩张能同时固定哪些参数](24-finite-ordinal-parameters.md)
- [25 · 允许输入依赖最后选中的测度](25-feedback-and-choice.md)

### 26–50

- [26 · 把反馈从可定义函数扩到内模型的全部函数](26-inner-feedback-model.md)
- [27 · 反馈规则作用于哪些传递集](27-small-transitive-targets.md)
- [28 · 短列首次发生分歧的高度](28-bounded-sequences.md)
- [29 · 平稳多次实现与仅仅无界多次实现](29-stationary-realizations.md)
- [30 · 保留有界图的传递结构](30-hereditary-small-model.md)
- [31 · 有界限制全在内部，整图却没有内部的最终上界](31-two-external-actions.md)
- [32 · 小幂集的统一枚举](32-uniform-coding.md)
- [33 · 两图的分歧会迫使哪些像离开种子生成集](33-omitted-images.md)
- [34 · 内部有一批全初等切点，其每个可定义性质都向下反射](34-elementary-cuts.md)
- [35 · 用 $K\times X$ 编号整个 $H$](35-condensation.md)
- [36 · 种子生成集的原像恰是一个更高的初等段](36-the-seed-cut.md)
- [37 · 同一超滤同时支撑每个外加谓词](37-all-bounded-predicates.md)
- [38 · 初等切点以下的序数长度闭包](38-ordinal-closure.md)
- [39 · 同一种支撑规则可以降到种子生成集内](39-internal-predecessors.md)
- [40 · 支持条件自动保持临界点集](40-critical-point-spectra.md)
- [41 · 一张测度同时包含所有低图的固定点集](41-universal-local-support.md)
- [42 · 较低图的标签唯一性和两张超滤的共同投影](42-low-labels.md)
- [43 · 每个足够大共尾度上的首次无界作用](43-first-unbounded-actions.md)
- [44 · 应用等式在任意小结构上的完整形式](44-application-on-small-structures.md)
- [45 · 任意集合结构上的强迫扩张与保留的限制图](45-generic-families.md)
- [46 · 停用稿中固定点包含式的强反例](46-failure-of-fixed-point-inclusion.md)
- [47 · 高秩正集的同时分割和有限子集编号](47-splitting-the-rank-ideal.md)
- [48 · 哪些集合不能成为高秩理想的稠密族](48-no-small-bases.md)
- [49 · 把移动的测度拉回为低处带谓词的测度列](49-pulling-back-predicates-along-a-measure.md)
- [50 · 支撑测度的内部比较与精确秩](50-an-exact-rank-for-supporting-measures.md)

### 51–75

- [51 · 内模型中的平稳多层有完整的前驱集](51-stationary-complete-levels.md)
- [52 · 任意类参数的平稳反射与低处结构的精确超积](52-stationary-ultraproduct-reflection.md)
- [53 · 首漏点本身能被移动，来自该点的平稳反射](53-moving-the-first-gap.md)
- [54 · 同迹分歧可以准确发生在真实支撑测度的秩上](54-the-fork-at-the-exact-rank.md)
- [55 · 固定目标和已知种子后，下一张真实测度的秩仍共尾](55-cofinal-true-extensions-at-a-fixed-target.md)
- [56 · 完整余量处也有共尾多的真实实现](56-cofinal-realizations-at-the-full-height.md)
- [57 · 单步提升在每个标准区间内恰好共尾](57-exact-finite-step-bounds.md)
- [58 · 同一张低图在两个延伸下有不同的共尾范围](58-two-cofinal-ranges.md)
- [59 · 只用一张短外图和一张低临界点自图](59-short-outer-map-and-all-ultrafilter-ranks.md)
- [60 · 相容超积列的有限条件](60-coherent-products-and-two-actions.md)
- [61 · 每一步都可平稳分枝，并可安排低图失败](61-stationary-branching-and-avoidance.md)
- [62 · 内模型中的真无限枝和它们不能实现的部分](62-internal-infinite-branches.md)
- [63 · 完整 ZF 模型的超积，并在内模型中组成逐层内含的塔](63-full-transitive-model-towers.md)
- [64 · 任意高的目标段和可延长的有限初等图](64-virtual-targets-and-actual-bounded-maps.md)
- [65 · 按高度递归同步低临界点的整张表](65-synchronized-critical-point-tables.md)
- [66 · 同步共尾判断后，同一个临界点可以在闭无界多阶段出现](66-a-club-of-identical-stages.md)
- [67 · 最迟失去资格的颜色给出一个共尾度恰为 $d$ 的障碍](67-the-last-surviving-colors.md)
- [68 · 同一低迹给出 $K$ 个不交平稳集，每个都在平稳多的正则点含有相对闭无界集](68-disjoint-stationary-sets.md)
- [69 · 同一作用所在的模型给出任意高目标的原像](69-condensation-with-a-single-action.md)
- [70 · 一次固定秩段的反射给出长为 $\Theta(X)$ 的逐层模型下界](70-iterated-model-lower-bound.md)
- [71 · 在较小传递集上都有 Berkeley 见证，但 $V_{K+1}$ 已经刚性](71-rigidity-above-the-small-berkeley-property.md)
- [72 · 只用一次移动的递归筛法](72-a-single-movement-screen.md)
- [73 · 同一低图在整塔上的作用，兼容实际包含与初等转移](73-compatible-actions-on-a-tower.md)
- [74 · 一份正规的共同支撑和整列标记](74-one-normal-support-for-many-actions.md)
- [75 · 把良基直极限和完整 ZF 模型放在同一套转移图里](75-one-well-founded-target.md)

### 76–100

- [76 · 平稳多座模型的转移、包含和作用同时相容](76-stationary-diagram-of-normal-actions.md)
- [77 · 从平稳多座作用模型到一个更强的传递模型下界](77-stationary-action-principle.md)
- [78 · 任意高目标都有真初等图，且各原像位于同一套平稳作用中](78-actual-arbitrary-targets.md)
- [79 · 回返整个成员的要求导致严格下降](79-no-return-of-an-entire-member.md)
- [80 · 跳点回返以后，第二次迭代必定严格分离](80-the-second-jump-must-drop.md)
- [81 · 固定早期全部成员时，正集检验使第二跳上界下降](81-descent-for-positive-tests.md)
- [82 · 让一次局部测度检验保持全部大集](82-positive-return-and-well-founded-expressions.md)
- [83 · 正集保持恰等于两种投影相同的一张真取样测度](83-one-measure-with-two-equal-projections.md)
- [84 · 共同支撑下的整族取样，以及两次响应之间的传递](84-measuring-all-tests-and-transferring-responses.md)
- [85 · 同一外图在无界低处目标上同时分解所有真初段](85-factorizations-at-every-proper-cut.md)
- [86 · 从上端提出公理，让每张入射图都送来同一张支撑测度](86-cover-by-maps-with-the-same-image-measure.md)
- [87 · 全部低图在同一系统上作用，并延长到两段 $\omega$ 余量](87-full-actions-on-the-cover.md)
- [88 · 全系统的两种相容性可以一起取得](88-coherent-cover.md)
- [89 · 让转移图在全部高参数面前仍是部分初等图](89-shifting-over-all-high-parameters.md)
- [90 · 同一个后继层上界内的逐级反射](90-successive-reflection-with-one-extra-rank.md)
- [91 · 极限处的固定测度、任意长相同前缀和不可合并性](91-dense-approximations-with-a-fixed-measure.md)
- [92 · 用有限前缀得到超限长的传递模型下界](92-transfinite-model-reflection-by-prefixes.md)
- [93 · 原来 10 的外图本身也能按同一复杂度分级](93-interleaving-outer-maps-and-covers.md)
- [94 · 入射图可选第一层截段，不可选第二层截段](94-one-level-selectable-two-levels-impossible.md)
- [95 · 各个固定测度之上，第二层分歧达到整个比较秩高度](95-full-order-type-at-crossings.md)
- [96 · 由覆盖直接恢复良基的长超积](96-well-founded-extender-from-cover.md)
- [97 · 许多不同的传递模型一起延长到同一个高度](97-many-models-one-well-founded-height.md)
- [98 · 所有延长都把同一个可数共尾序数看成正则](98-one-regular-cardinal-and-a-missing-power-set.md)
- [99 · 同一批 07 自图在各座传递模型上逐图交换](99-one-action-on-all-small-models.md)
- [100 · 整个商的外延性，恰好等价于真实生成集的初等性](100-extensionality-and-elementary-hulls.md)

### 101–125

- [101 · 两条初等转移和它们各自的良基直极限](101-two-elementary-direct-limits.md)
- [102 · 共同目标内部真正实现原测度，并对整批谓词延长到任意高](102-realizing-the-designated-measure-in-the-limit.md)
- [103 · 两张外图拼成一个方块，给出 12 与更长的 10 之间的两步反射](103-two-jumps-and-a-square-of-actual-embeddings.md)
- [104 · 方块给出两种真实的初等直极限和大集上的双重覆盖](104-two-rank-limits-and-double-coverage.md)
- [105 · 同一批 07 图在每个方块内的四条边相容](105-the-same-family-on-all-four-corners.md)
- [106 · 同一临界点的真实图可以通过任意一批低处检验，却必失共同支撑](106-real-measures-with-opposite-support-behavior.md)
- [107 · 一族自图的共同不动谓词，内部还必须有响应](107-fixed-predicates-with-internal-responses.md)
- [108 · 一族图、共同不动谓词的高一层延长，以及一次支撑检验](108-one-row-and-one-extra-level.md)
- [109 · 孤立跳点已经给出大集，同时保持整张第一幂集图的自图](109-positive-jumps-already-at-isolated-targets.md)
- [110 · 计入单个第一幂集图的真值，最小高度出现有限阶与全体的分离](110-single-predicate-reflection-and-fragment-separation.md)
- [111 · 让自图的高度越过首跳，最小处的唯一可能高度](111-height-spectra-and-a-unique-critical-limit.md)
- [112 · 每增加一个可用高度，见证正规测度的最小比较秩严格上升](112-higher-extensions-force-higher-measure-ranks.md)
- [113 · 一批共同作用逐点固定所有候选测度，却不能保持它们的长序列](113-one-family-fixes-all-measures-but-no-long-list.md)
- [114 · 一批共同作用如何保证内模型中的正则性](114-regularity-with-additional-fixed-sequences.md)
- [115 · 在每个首跳区间内得到可返回原作用的测度序列](115-returning-to-the-original-transition-maps.md)
- [116 · 统一控制应用尾项，不用同时选择见证图](116-uniform-control-for-many-disjoint-intervals.md)
- [117 · 同一批图同时作用于幂集偏序上的传递 ZF 模型](117-a-power-set-of-transitive-models-with-common-actions.md)
- [118 · 把 116 的统一化移到一个自聚点以下](118-uniformization-below-a-single-accumulation-point.md)
- [119 · 只有一次 07 响应也能实现全部共尾性开关](119-the-model-pattern-from-one-stationary-family.md)
- [120 · 把共同初段取得任意高，并另用一位切换真实外图](120-common-initial-segments-and-a-switch-for-outer-maps.md)
- [121 · 每一处正则档都有平稳多的正则基数，一条外部可数列同时检验所有内模型闭无界集](121-an-external-countable-test-for-internal-clubs.md)
- [122 · 自由加入后段共尾列，所有遗传小集合仍与空表时完全相同](122-high-cofinal-sequences-add-no-hereditarily-small-sets.md)
- [123 · 让同一对嵌入在所有模型上共用低迹、逐点分歧，并使两张整图都离开正则档](123-a-common-divergent-pair-and-two-missing-full-actions.md)
- [124 · 一个共同的临界点、一张内部超滤，把整个偏序一同压回公共核心](124-one-internal-ultrafilter-reflects-the-whole-model-diagram.md)
- [125 · 这张共同测度在自己的一层缺失，并精确读出下一层的全部低谓词](125-the-common-ultrafilter-is-missing-and-computes-the-next-cut.md)

### 126–150

- [126 · 每个相邻切点之间恰是一次超幂，整批模型沿同一条闭无界链连续迭代](126-the-successor-of-each-club-cut-is-an-exact-ultrapower.md)
- [127 · 同一对作用沿整条超幂链交换，且在直极限中的相等部分恰是一层](127-equalizers-and-actions-on-the-entire-ultrapower-chain.md)
- [128 · 把两张整图放回公共核心，同一批极限模型同时接受自身的所有参数](128-two-internal-actions-on-a-club-of-countable-limits.md)
- [129 · 同一正规支撑下的一整族低图，同时与两张分歧图交换](129-one-normal-support-commuting-with-all-designated-pairs.md)
- [130 · 用一张正规测度把分歧、交换与真正的秩段反射合成一条原则](130-pairseg-reflects-segact-and-follows-from-one-outer-map.md)
- [131 · 不用依赖选择，有限次左应用能让整个图族同时固定序数](131-finite-left-application-stabilizes-the-entire-family.md)
- [132 · 有限次的样本投影都在共同核心里，任意可数完备的整份取样都被排除](132-no-countably-complete-sampling-law-in-any-common-world.md)
- [133 · 用首跳的可数段得到真正的正规测度，并在任意高的共同秩段上方独立改变共尾性](133-normal-measures-and-finitely-many-exceptions-across-all-coordinates.md)
- [134 · 从全体坐标合计有限个例外，证明有限词干的 Prikry 乘积泛型性](134-prikry-product-genericity-without-choice.md)
- [135 · 精确的交、并和第一次分歧的秩，所有未加入的坐标仍有正规测度](135-exact-intersections-joins-and-first-rank-of-disagreement.md)
- [136 · 三层交换的真图贯穿整个 Prikry 乘积，同时作用在下层的 PairSeg 模型阵列上](136-three-commuting-levels-and-a-pairseg-array-in-all-generic-worlds.md)
- [137 · 共同不动谓词对应只再送出一个对象，就得到一条高于 Span 的传递模型链](137-one-extra-type-and-a-transitive-model-hierarchy.md)
- [138 · 只检验有限个公式，就有两座完整作用模型间的真初等图](138-a-true-elementary-map-between-two-full-action-models.md)
- [139 · 把一次支撑检验放到一张环境自图上](139-a-single-ambient-map-gives-a-compatible-array-of-rows.md)
- [140 · 把有限行同时接到同一极限和它的所有有限后继](140-a-common-limit-with-all-finite-successors-and-shift-actions.md)
- [141 · 同一张正规超滤测量整行，任意有限次有序取样都能同时延长到闭秩](141-one-normal-measure-on-rows-and-simultaneous-extensions.md)
- [142 · 只把 Row 提高一层，便在原临界点得到整行的正规取样和高一层选择](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md)
- [143 · 所有真实前行都能同时因子分解，及一条新的传递模型链](143-all-actual-predecessors-and-an-interleaved-model-hierarchy.md)
- [144 · 整行取样有真超滤，按临界点逐纤维却连可数可加概率分布都不能指定](144-no-fiberwise-probability-even-with-an-actual-joint-ultrafilter.md)
- [145 · 整行超滤使全部低图同时延长，而且与几乎每张行图交换](145-all-low-maps-lift-through-the-same-row-ultrafilter.md)
- [146 · 图可以逐项交换，搬动整行却同时失去细性和单值正规性](146-commuting-pointwise-but-the-pushforward-loses-both-properties.md)
- [147 · 同一族图在多座真实传递模型及其完整幂集上的两种相容性](147-common-actions-on-actual-inclusions-row-embeddings-and-power-sets.md)
- [148 · 相同的任意有限联合分布与低秩检验，仍有许多正规细整行超滤](148-many-genuine-row-measures-with-the-same-finite-joint-laws.md)
- [149 · 极限处只多一个后继层，所有有限阶正规测度就有共同真分支](149-a-definable-ultrafilter-and-genuine-branches-through-every-level.md)
- [150 · 所有有限层测度都可数完备，但在极限行上可定义事件的超滤可能有空的可数交](150-arbitrary-finite-approximations-and-an-empty-countable-intersection.md)

### 151–168

- [151 · 同一列有限投影有任意精确的全域完备延长，却没有合格的全域多值正规延长](151-many-complete-lifts-of-identical-projections-but-no-multivalued-normal-one.md)
- [152 · 所有有限投影共同决定高一层的作用，任意完全延长都保留同一批交换图](152-the-limit-action-survives-every-completion-and-a-seed-gap.md)
- [153 · 同一批传递模型，完整幂集逐层上升到首次极限，再上一层时初等性和作用分开](153-simultaneous-actions-at-the-limit-of-the-full-power-sets.md)
- [154 · 同一套有限层测度经一次初等搬运，出现没有任何分支的测度塔](154-a-canonical-tower-with-no-branch-between-two-compact-towers.md)
- [155 · 给塔的每层添一个任意标签，分支检验就等价于一次存在谓词量词的保持](155-one-label-and-the-existential-predicate-test.md)
- [156 · 在每两个相邻的谓词量词层次间插入一档真实的全域正规测度](156-full-measures-between-adjacent-predicate-levels.md)
- [157 · 把所有参数同时保持改为每次只指定一个参数，会在两个相邻层之间再出现无限多步](157-fixed-parameter-reflection-between-two-uniform-levels.md)
- [158 · 原始测度塔的每项共同分支检验都能通过，仍然必须允许任意标签](158-unlabelled-compactness-is-strictly-weaker-for-actual-rows.md)
- [159 · 把无穷多个逼近要求放在同一个稳定的分支族里](159-a-stable-family-of-approximations-by-synchronizing-rank-comparisons.md)
- [160 · 同一个固定族上存在闭的极限行空间，每个前缀都可实现同一批无界的精确失败层次](160-a-closed-space-of-rows-with-dense-exact-failure-levels.md)
- [161 · 从只要求单值正规性的相容测度塔恢复一张全高环境自图](161-reconstructing-a-global-map-from-a-tower-with-single-valued-normality.md)
- [162 · 一个高度上的单值正规测度，同时给出全高自图和它的真实应用平方根](162-one-full-height-measure-yields-a-common-map-and-its-square-roots.md)
- [163 · 一次全高取样内含的平稳族与应用根](163-a-single-law-supporting-both-ambient-rows-and-their-roots.md)
- [164 · 样本的高一层正规性，恰好控制整个第二幂集上的有界初等性](164-second-power-extensions-and-the-exact-threshold-for-choice.md)
- [165 · 按族内测度递归检验回返](165-iterating-the-measure-test-inside-one-family.md)
- [166 · 第二次检验把应用根放回真实的两式族](166-an-ambient-family-containing-almost-every-application-root.md)
- [167 · 一次回返强迫一条长序列，每一步避开全部可由过去定义的低秩值](167-a-long-sequence-avoiding-all-low-values-definable-from-its-past.md)
- [168 · 每多规定一张种子测度，最小首跳严格升高](168-each-additional-common-seed-raises-the-least-jump.md)
