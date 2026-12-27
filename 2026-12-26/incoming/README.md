# 入射图、应用运算与内模型中的界限

[English overview](../README.md) · [中文总览](../README.zh-CN.md)

本目录收录研究草稿。结论按 ZF 条件演绎理解，未形成同行复核后的定理集。这里**没有**证明 [Q](../cross-checks/incoming/02-club-cuts.zh-CN.md)、[07](../stronger-ranks/07-stationary-equations.md) 或更强候选与 ZF 相容，也没有反驳这些候选。编号 07 在下文专指相邻目录的平稳两式规则。首跳指临界点的第一个像。先读[132 阶段自审](132-audit-and-entry-points-for-the-application-results.zh-CN.md)与[138 结果表](138-two-exact-thresholds-in-one-transitive-model.zh-CN.md)。

## 六项条件推论

1. **同一测度取样与入射图。** 从封闭高度上的一次平稳两式族出发，[76](76-one-measure-on-all-responding-families.zh-CN.md) 给出取样整族低图的单一超滤，临界点投影为共同正规测度 U，样本的每张成员图均由 U 支撑。[79](79-the-whole-family-as-an-incoming-seed.zh-CN.md) 与 [80](80-commuting-internal-families-for-the-same-incoming-map.zh-CN.md) 使同一取样测度在无界多个目标复原，并配合低临界点的内部作用。没有把逐张支撑加强为整个首跳集在 U 内。
2. **外部任意长度的有限支持迭代。** d 封闭且有一张非平凡 $V_d$ 自图时，[114](114-the-finite-support-construction-at-all-external-lengths.zh-CN.md) 给出任意外部序数长度的良基性与同长高度一致。再假设这些图的临界点在 d 中无界，[115](115-the-exact-height-for-every-length-and-a-weaker-hypothesis.zh-CN.md) 至 [117](117-common-cardinals-are-simultaneous-indiscernibles.zh-CN.md) 用各 $L(V_\beta)$ 的共同基数计算高度及尾包含。序不可分性逐个低模型成立。
3. **整张图的两个分量及应用的精确界。** 对 $\mathfrak L_d=\bigcup_{\beta<d}L(V_\beta)$ 及其共同基数处截段 $A_\eta^d$，[121](121-exact-product-of-elementary-embedding-spaces.zh-CN.md) 给出低图与序结构图的分解。[124](124-the-first-obstruction-to-an-internal-restriction-graph.zh-CN.md) 至 [127](127-the-maximal-family-closed-under-actual-application.zh-CN.md) 由首个不能内部取得的限制图确定全部可用域和最大应用封闭族。尤其 [125](125-exact-criterion-for-every-internal-graph.zh-CN.md) 只在指定 $L(V_\beta)$ 中对有限序数资料取最小，仍使用该资料下全部低参数。未选择任意序数可定义集合的序数可定义成员。
4. **两种应用在同一模型有不同界。** 外部 $V_\Lambda$ 上一次平稳两式族、共同临界点 d，令 $X=V_{d+1}$，$W_0=(\operatorname{HOD}_X)^{V_\Lambda}$，$K=\Theta^{W_0}(X)$。[133](133-a-transitive-model-for-arbitrary-predicates-one-rank-higher.zh-CN.md) 与 [138](138-two-exact-thresholds-in-one-transitive-model.zh-CN.md) 在 W₀ 得任意高一层谓词的响应。对 $A_\eta^d$ 任意附加谓词，要求真实应用完整时恰为 $\eta<d$，允许[相容补全](129-consistent-completions-versus-the-given-application.zh-CN.md) 或只求单张低图时恰为 $\eta<K$。此处首跳为各阶导数无界。若原集在自己一个首跳处平稳反射，[135](135-restoring-stationarity-from-one-reflection-point.zh-CN.md) 升级到平稳版。
5. **传递结构与纯反例。** 在同一 W₀ 中，[139](139-one-size-dichotomy-for-all-sets-in-the-model.zh-CN.md) 至 [143](143-external-low-indexed-families-and-the-first-missing-sequences.zh-CN.md) 以 X 的部分满射像刻画真外图哪些限制仍在模型内、哪些含 d 的传递结构的每个有限关系扩张都有低临界点图，以及哪些集合对外部低秩索引函数封闭。[142](142-pure-counterexamples-in-the-real-rank-and-its-inner-model.zh-CN.md) 证明纯传递反例的首秩外部为 $d+1$、内部为 $d+2$，即使两边有相同 X、X 上的图及 d 完备超滤。
6. **短外图的另一条上界。** 若 $p:V_{d+1}\prec V_{L+1}$ 临界点为 d，[144](144-a-short-outer-map-repairs-an-arbitrary-family.zh-CN.md) 用[相邻系列 131](../stronger-ranks/131-finite-left-application-stabilizes-the-entire-family.md) 在目标一起稳定所有 $p(t)$，给任意整族低图共同的有限复合 w，使每个 $(w\cdot t)^+$ 在真实 X 上初等。加上原 07(d) 后，[145](145-stationary-high-predicates-with-no-assumption-on-the-jump-measure.zh-CN.md) 在目标的相对 HOD 中取得平稳高一层规则，无需假定 p 测到任何首跳集。这里没有保证全族首跳可压入任一 U 大集。[149](149-one-weakly-normal-ultrafilter-for-all-low-selfmaps.zh-CN.md) 另给所有低图不动点集共同属于的一张可数完备弱正规超滤。

## 反例与仍有的缺口

- [77](77-every-prefix-splits-and-forbids-disintegration.zh-CN.md) 排除按已读有限前缀给下一位作该文所列的测度分解。不能从各个前缀都有延续推得一张同时给出所有局部选择的表。与这里相关的正规细 W 的存在性不由本方向解决。
- [127](127-the-maximal-family-closed-under-actual-application.zh-CN.md)、[128](128-the-sharp-predicate-cutoff-for-the-two-equations.zh-CN.md) 排除借高下标分量保持完整实际应用来加强两式。[130](130-an-incoming-map-gives-two-different-targets.zh-CN.md) 中把入射图的目标换成像中各集合的并也会丢失初等性。对高下标的相容补全没有得到原候选的严格一致性强度提升。
- [137](137-a-stationary-obstruction-exactly-at-theta.zh-CN.md) 在 W₀ 的 K 处用一张谓词排除所有低图。[142](142-pure-counterexamples-in-the-real-rank-and-its-inner-model.zh-CN.md) 与[原稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 排除同一模型在 d 既有短外图又对 X 的任意谓词有低图。纯反例是传递子集，未证明整个 $V_{d+2}^{W_0}$ 缺图。
- [14](14-limit-clock.zh-CN.md) 的极限时钟、早期根反射游戏没有闭合。固定有限长度的计算不能外推至任意长挑战，没有由此推出矛盾。该篇提到的已撤回预印本不作证据。

## 核查重点与修订

- [146](146-a-sharp-bound-for-ordinals-fixed-from-finite-seeds.zh-CN.md) 至 [148](148-dominating-functions-and-bounded-rank-parameters.zh-CN.md) 是另一套草稿，假定短外图和任意低谓词各有单图，不必先给无界首跳族。在允许全部良序商超滤为参数的 $W_*$ 中给出有限种子界、内部正则满射界及外部最终支配。147 末尾的问题在 148 部分处理。单图版本仍须与下一批的整族条件分开。
- **优先独立复核 [150](150-many-lowenheim-skolem-heights-from-one-unbounded-family.zh-CN.md)、[151](151-every-ultrafilter-rank-layer-has-a-low-code.zh-CN.md)、[152 收尾提纲](152-short-outer-ladder-proof-sketch.zh-CN.md)。** 短外图加 d 上一次无界首跳首式族，拟由低处小子结构反射到 $V_L$，再对逐点固定的任一超滤秩层用 [Goldberg 引理 5.15](https://arxiv.org/pdf/2006.01084#page=39) 的局部论证。目标是所有良序函数商超滤的同层低码、$W_*=W_0$，并把[原稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 的精确可数梯子降到短图。150、151 有证明稿，152 为迁移步骤提纲。复核时优先看函数闭包、同层区分、跨种子读取和商作用连续性。未核前不列为定论。
- [132](132-audit-and-entry-points-for-the-application-results.zh-CN.md) 是 114–131 的边界说明。其末段尚未越过 $d^+$ 的说法在特定内模型中由 138 取代，未解决原宇宙的一般版本。较早 [96](96-finite-support-for-all-ordinal-lengths.zh-CN.md) 的长度范围已由 114 扩展。初步游戏及条件性方案不宜与后期证明等权引用。

## 逐篇索引

### 01–25

- [01 · 高处的一张测度可以同时反射所有入射图](01-external-graph-reflection.zh-CN.md)
- [02 · 可数序列的正规性恰好增加一个幂集](02-countable-normality.zh-CN.md)
- [03 · 长列切点消掉了参数的像限制](03-long-cuts.zh-CN.md)
- [04 · 根、局部下降和一个精确的平稳障碍](04-root-and-stationary-barrier.zh-CN.md)
- [05 · 延长局部图时，切点的第几次像仍可逐点固定](05-fixed-cut-game.zh-CN.md)
- [06 · 第一层像里就必须出现无界多被移动的点](06-moving-the-first-image.zh-CN.md)
- [07 · 入射图的回归关系与一个幂集的差别](07-regressive-cover.zh-CN.md)
- [08 · 共同上图与完全相同的低处限制](08-directed-factors.zh-CN.md)
- [09 · 同一坐标的相容提升与任意高的因子](09-coherent-jump.zh-CN.md)
- [10 · 只要求入射图的重合位置在变换后仍重合](10-action-on-whole-graphs.zh-CN.md)
- [11 · 一个固定的低处正集判据为何不能完整反映](11-fixed-profile.zh-CN.md)
- [12 · 高一层的真实测度在前一层处处稀疏](12-split-open-sets.zh-CN.md)
- [13 · 有限元组上的游戏及一次降秩](13-finite-tuples.zh-CN.md)
- [14 · 单个可数时长的控制表，及极限处的缺口](14-limit-clock.zh-CN.md)
- [15 · 有限层公共正性与可数闭包的精确分界](15-sigma-support.zh-CN.md)
- [16 · 只匹配两点的三张入射图，恰好恢复首个幂集上的方程](16-pair-incidence.zh-CN.md)
- [17 · 去掉着色，一张临界点在原像处的测度，或两张有间隙的测度](17-two-samplers.zh-CN.md)
- [18 · 首跳点即使彼此孤立，也能向下反射一棵可不断加长的族树](18-persistent-families.zh-CN.md)
- [19 · 在原高度上反射较低的临界点，及失败秩不能压低的证明](19-same-height-reflection.zh-CN.md)
- [20 · 延伸到任意集合长度，包含每一个中途极限](20-long-challenges.zh-CN.md)
- [21 · 再移动一次临界点，消去全部提问方的共同编码](21-all-predicates.zh-CN.md)
- [22 · 每步可换任意谓词，先前的整族仍可继续延伸](22-moving-failure-ranks.zh-CN.md)
- [23 · 孤立切点上的全高图，以及只追加、不修改旧图的规则](23-full-height-append.zh-CN.md)
- [24 · 孤立切点的直极限覆盖整个地面后继秩](24-full-ground-limit.zh-CN.md)
- [25 · 在有地面测度逐段作证的同时，强制整张超滤为新](25-new-normal-trace.zh-CN.md)

### 26–50

- [26 · 新超滤的超积中可精确计算的良基初段](26-quotient-initial-segments.zh-CN.md)
- [27 · 强制新正规超滤，并使全部地面 $b\to b$ 函数的商序良基](27-full-bounded-order.zh-CN.md)
- [28 · 新超滤实际来自一张完整的泛型向外图](28-new-outer-map.zh-CN.md)
- [29 · 真图在任一标准漏点分歧，保留整座低闭包而像秩共尾](29-true-cofinal-forks.zh-CN.md)
- [30 · 泛型向外图的任何地面小族限制都有共尾高秩的真延伸](30-cofinal-ground-approximations.zh-CN.md)
- [31 · 每一步都能共尾分歧的真图树](31-branching-all-levels.zh-CN.md)
- [32 · 全套有限测试分别在地面，合在一起给出新的向外图](32-new-map-old-tests.zh-CN.md)
- [33 · 任何指定一层都可首先出现新超滤，且有地面真图的无孤点子族](33-ground-perfect-kernel.zh-CN.md)
- [34 · 同一批真图在每一层都能重新分歧，还能保留来自当前图的高参数](34-simultaneous-kernel.zh-CN.md)
- [35 · 首漏点以下的整个秩层可逐点保持，且有真正外图的测度从下方逼近](35-below-the-first-rank.zh-CN.md)
- [36 · 一次共同平移即可让整个共尾族通过任给有限多张超滤](36-normalizing-the-family.zh-CN.md)
- [37 · 只有首个幂集方程也能反复作联合响应](37-repeated-joint-response.zh-CN.md)
- [38 · 一列切点共用整张测度，入射图还可分解为内部自图与外图](38-measured-incoming-cuts.zh-CN.md)
- [39 · 何时一列真实外图的测度可以共同支撑](39-rank-criterion-for-simultaneous-support.zh-CN.md)
- [40 · 种子不必正规，落在整个比较秩上界以内就足够](40-seed-position-and-support.zh-CN.md)
- [41 · 共同平移可以先收进任意给定的地面谓词](41-capturing-prescribed-classes.zh-CN.md)
- [42 · 带测度的真值表与可定义类上的精确外图](42-truth-with-the-measure.zh-CN.md)
- [43 · 固定两个跳点后，真分歧图还带一整族更高的共同支撑](43-cofinal-normalized-forks.zh-CN.md)
- [44 · 共同支撑与逐层分歧可在同一批真图中反复进行](44-normalized-kernel-at-all-steps.zh-CN.md)
- [45 · 计算整个低临界点族在超滤秩上的第一个无界位置](45-first-ordinal-with-unbounded-images.zh-CN.md)
- [46 · 逐层分歧之外，同一低秩限制图还可有共尾高的上层像](46-two-independent-rank-directions.zh-CN.md)
- [47 · 用应用代替普通复合，保留首跳以上的一整段](47-application-retains-the-whole-first-jump.zh-CN.md)
- [48 · 同一张真图的每个有界邻域中都可达到共尾高的像](48-all-bounded-restrictions.zh-CN.md)
- [49 · 每次保留有界段升高以后，仍能在同一族中重复两种分歧](49-persistent-high-forks.zh-CN.md)
- [50 · 保留整张外图的第三种分歧，与前两种在同一族中相容](50-three-persistent-directions.zh-CN.md)

### 51–75

- [51 · 像域包含时，保留一族序数读数的准确界限](51-the-exact-rank-bound-for-range-inclusion.zh-CN.md)
- [52 · 测度命中的真实跳点纤维中，每张图都在任意晚的层次继续分歧](52-real-fibers-over-a-measured-set-of-jumps.zh-CN.md)
- [53 · 同一延伸的第二跳和测度秩可同时降低，连同预给的正集](53-lowering-an-extension-at-two-coordinates.zh-CN.md)
- [54 · 只多检验一个像坐标，最小可用临界点就严格升高](54-one-more-seed-coordinate.zh-CN.md)
- [55 · 一张由真测度任意逼近、却不可能由任何短外图直接导出的正规测度](55-a-nonreal-normal-limit-with-all-local-tests.zh-CN.md)
- [56 · 每层都可在游戏开始前指定一张真测度，同时有统一的秩上界](56-decreasing-real-supports-and-regular-gaps.zh-CN.md)
- [57 · 保留一项更长的种子记录，就能把任意给定极限长度的目标列反射到更低临界点](57-long-traces-force-earlier-many-targets.zh-CN.md)
- [58 · 低处各层的成功见证在每个种子位置都可反复取得全序型](58-exact-game-traces-and-all-prefixes.zh-CN.md)
- [59 · 多固定一个高序数后，原高度的真实图族就能逐层反复分歧](59-fixed-parameter-actual-rank-splitting.zh-CN.md)
- [60 · 新增的参数可以全留在同一座有界秩段内](60-bounded-markers-and-countable-requirements.zh-CN.md)
- [61 · 第一幂集的固定扩张由单张图给出](61-fixed-extensions-without-the-second-map.zh-CN.md)
- [62 · 固定参数的可定义闭包就是种子包，真实记录表自动精确搬运](62-definable-closure-and-exact-realization.zh-CN.md)
- [63 · 逐层遗漏的两种显式见证，整张外图和真值表](63-omitted-graphs-and-truth-predicates.zh-CN.md)
- [64 · 从完整极限秩到一个新增种子，外延性立即失效](64-first-new-seed-breaks-extensionality.zh-CN.md)
- [65 · 以临界列的极限为种子，得到集中在可数共尾点的正规测度](65-a-normal-measure-at-the-critical-limit.zh-CN.md)
- [66 · 删除有限多项不改变的序列测度，及其不可分解性](66-a-deletion-invariant-sequence-measure.zh-CN.md)
- [67 · 任意序数着色都在靠后的删位下逐点稳定](67-ordinal-colors-stabilize-under-late-deletions.zh-CN.md)
- [68 · 实际图上的大集可缩成稳定族，每个充分晚的位置都有正规大集的根](68-stable-large-sets-of-actual-roots.zh-CN.md)
- [69 · 每个固定位置可达到全部根秩，且允许任意第一幂集参数](69-incoming-roots-have-the-full-possible-rank.zh-CN.md)
- [70 · 一张测度上的所有有限分离元组，同时延伸成交换的实际图](70-separated-tuples-of-commuting-extensions.zh-CN.md)
- [71 · 驻集假设下，整族交换自图可同时升高任意序型多次](71-simultaneous-unbounded-families.zh-CN.md)
- [72 · 可数检验列无统一选择，且沿每条实际列都有任意晚的大分叉](72-no-selection-and-wide-splitting.zh-CN.md)
- [73 · 首式加平稳性，向下反射所有单调 $\Pi^1_2$ 算子的最大不动点](73-reflecting-greatest-fixed-points.zh-CN.md)
- [74 · 同一临界点和测度下，任意长的有界前缀都有通过新闭无界检验的整族延续](74-families-with-stationary-continuations.zh-CN.md)
- [75 · 全域有解的闭关系，在任何非空相对开集上都没有连续选择](75-closed-families-without-local-uniformization.zh-CN.md)

### 76–100

- [76 · 一张测度同时取样全部输入的响应和继续检验](76-one-measure-on-all-responding-families.zh-CN.md)
- [77 · 每个有限前缀都真实共尾分叉，且不能按前缀分解下一位的测度](77-every-prefix-splits-and-forbids-disintegration.zh-CN.md)
- [78 · 任给一项低秩标记，同一取样族的各首跳同时实现全部有限积检验](78-every-low-mark-has-a-homogeneous-unbounded-family.zh-CN.md)
- [79 · 用一整个两式族作入射种子，同一低图迹可在无界多个目标复原取样测度](79-the-whole-family-as-an-incoming-seed.zh-CN.md)
- [80 · 同一入射图的整批内部作用，与外层每张图交换](80-commuting-internal-families-for-the-same-incoming-map.zh-CN.md)
- [81 · 同一临界点边际下的双向测度列，逐项最终稳定的极限不能取样](81-a-two-sided-orbit-and-an-unrealizable-limit.zh-CN.md)
- [82 · 从首次移动起，标准测度、标准秩和取样测度全部离开值域](82-the-first-moved-rank-leaves-the-whole-range.zh-CN.md)
- [83 · 全部自然数严格增映射在同一个稳定模型上作用，值域包含精确反映下标包含](83-all-increasing-maps-act-on-the-stable-model.zh-CN.md)
- [84 · 同一首跳集上的完美秩列族，分叉后的全部正则位置互不相交](84-a-perfect-set-of-rank-ladders-with-the-same-jumps.zh-CN.md)
- [85 · 有限依赖位置的精确公式与任意多个值域的交](85-exact-finite-support-and-all-range-intersections.zh-CN.md)
- [86 · 整个序数作用按下标逐点单调](86-monotonicity-of-the-whole-ordinal-action.zh-CN.md)
- [87 · 任给一列界，可以得到一整个完美族最终逐项超过它](87-perfect-eventually-dominating-families-of-tests.zh-CN.md)
- [88 · 在同一个遗传最终稳定模型中，两处可数共尾点同时恢复正则性](88-regularity-and-a-weakly-normal-ultrafilter-in-the-stable-model.zh-CN.md)
- [89 · 高低两张超滤在模型中同时反射到带超滤的样本](89-internal-local-ultrafilters-and-simultaneous-reflection.zh-CN.md)
- [90 · 直接极限和全部有限支持交的初等性](90-the-direct-limit-and-the-finite-intersections.zh-CN.md)
- [91 · 内模型中的新上界严格较高，旧上界正是新的首次分歧点](91-the-previous-rank-ceiling-becomes-the-first-disagreement.zh-CN.md)
- [92 · 哪些正规测度能向外延长，秩有一个精确判据](92-exact-extension-ranks-and-their-gaps.zh-CN.md)
- [93 · 一列同高模型中，同一个 a 的新上界逐段提高而外部大小不变](93-a-long-chain-with-one-external-cardinality.zh-CN.md)
- [94 · 一种不同的比较，在任意极限层给出精确延长判据](94-a-second-comparison-and-exact-traces-through-limits.zh-CN.md)
- [95 · 旧上界以下，每个允许阶段各有共尾多的首次延长秩](95-cofinally-many-ranks-for-each-first-extension-stage.zh-CN.md)
- [96 · 任意序数长度的有限支持表示与所有严格增映射的作用](96-finite-support-for-all-ordinal-lengths.zh-CN.md)
- [97 · 同一座模型内，两处外部 club 滤的限制同时成为超滤](97-two-external-club-filters-inside-one-model.zh-CN.md)
- [98 · 在同一座末模型中，每个中间极限也有两张测度](98-every-internal-limit-also-has-the-two-club-filters.zh-CN.md)
- [99 · 超滤本身进入样本后仍能用一个序数检验移动](99-product-ranks-over-sets-of-measures.zh-CN.md)
- [100 · 任意有限层局部见证同时存在，整列是否出现有精确判据](100-finite-layers-of-local-measures-and-the-exact-countable-threshold.zh-CN.md)

### 101–125

- [101 · 到达 a 层时所有较早正规测度合并，同一个 a 的秩上界骤降](101-the-terminal-collapse-of-all-normal-traces.zh-CN.md)
- [102 · 所有同目标的外出图在末模型的后继秩段上作用完全一致](102-all-outgoing-maps-agree-on-the-terminal-rank.zh-CN.md)
- [103 · 所有低样本空间上的完备超滤都能向外延长，正规性是额外代价](103-surjectivity-for-complete-ultrafilters-on-all-small-sample-spaces.zh-CN.md)
- [104 · 末模型在抬高的 a 以下都可以用低参数构造](104-a-low-diagram-and-absoluteness-for-relative-constructibility.zh-CN.md)
- [105 · 所有末模型的并有与起始图无关的表达式](105-the-canonical-union-and-its-ordinal-height.zh-CN.md)
- [106 · 低参数的绝对计算域、同目标一致性和逐层存在的 club 测度](106-absolute-low-computations-and-measures-at-higher-low-ranks.zh-CN.md)
- [107 · 同一批局部结构上可令临界点恰为 a，整个并上连一阶弱版本也不行](107-coherent-local-self-embeddings-and-a-sharp-separation-obstruction.zh-CN.md)
- [108 · 只由端点决定的整域箭头，无界长的直接极限仍是同一种结构](108-the-canonical-arrows-and-their-unbounded-direct-limit.zh-CN.md)
- [109 · 所有自图都唯一延长，且与较低层的规范图相容](109-all-self-embeddings-lift-uniquely.zh-CN.md)
- [110 · 仅由低临界点无界就有参数自由的一阶双解释](110-parameter-free-bi-interpretability.zh-CN.md)
- [111 · 应用运算也能在整个新结构上内在计算](111-the-application-operation-also-lifts.zh-CN.md)
- [112 · 同一底集上的两种成员关系有完全相同的初等图](112-the-same-underlying-set-and-the-same-elementary-maps.zh-CN.md)
- [113 · 在 d 上用一个无参数良序正好达到新高度](113-a-definable-wellorder-attaining-the-height.zh-CN.md)
- [114 · 有限支持构造可作到任意外部序数，且同一长度的高度与起始图无关](114-the-finite-support-construction-at-all-external-lengths.zh-CN.md)
- [115 · 任意长时的精确高度，原来的外层假设可全部删除](115-the-exact-height-for-every-length-and-a-weaker-hypothesis.zh-CN.md)
- [116 · 从中途重算所有尾段，所得高度是共同封闭点](116-tail-iterations-and-the-next-common-closed-ordinal.zh-CN.md)
- [117 · 所有共同基数同时不可分，并在每个低模型中给出完整反射](117-common-cardinals-are-simultaneous-indiscernibles.zh-CN.md)
- [118 · 每个共同基数到其共同后继都有同一个无参数双解释](118-uniform-bi-interpretation-at-every-common-successor.zh-CN.md)
- [119 · 整个低模型并只需低参数和有限多个共同基数](119-finite-terms-over-the-common-cardinals.zh-CN.md)
- [120 · 在序数间隙中一次插入任意有限多点](120-finite-tuples-in-ordinal-intervals.zh-CN.md)
- [121 · 每一个高度的全体初等图恰分成底层图与序映射](121-exact-product-of-elementary-embedding-spaces.zh-CN.md)
- [122 · 首次不唯一的高度与所有额外临界点](122-first-nonunique-lift-and-the-whole-order-factor.zh-CN.md)
- [123 · 任意两共同基数之间的规范图与整张限制图的边界](123-canonical-maps-on-adjacent-intervals-and-their-local-graphs.zh-CN.md)
- [124 · 任一非平凡自图的限制图首次在何处离开整个低模型并](124-the-first-obstruction-to-an-internal-restriction-graph.zh-CN.md)
- [125 · 哪些集合上能取完整限制图，恰由一条大小条件决定](125-exact-criterion-for-every-internal-graph.zh-CN.md)

### 126–150

- [126 · 任意两张自图的应用究竟在哪些点上有定义](126-the-exact-domain-of-application.zh-CN.md)
- [127 · 能对实际应用封闭的最大族，以及改用别种全运算的障碍](127-the-maximal-family-closed-under-actual-application.zh-CN.md)
- [128 · 对两式候选的直接影响，任意谓词可延长到哪一层](128-the-sharp-predicate-cutoff-for-the-two-equations.zh-CN.md)
- [129 · 只要求相容补全时，全部低处可编号的层仍可使用两式](129-consistent-completions-versus-the-given-application.zh-CN.md)
- [130 · Q 的同一张入射图有两个不同的自然目标](130-an-incoming-map-gives-two-different-targets.zh-CN.md)
- [131 · Q 在每个可编号层给出真图分解及任意谓词的升高](131-all-predicates-below-the-first-external-successor.zh-CN.md)
- [132 · 阶段复核与对候选的使用说明](132-audit-and-entry-points-for-the-application-results.zh-CN.md)
- [133 · 一族平稳两式给出任意高一层谓词的传递模型](133-a-transitive-model-for-arbitrary-predicates-one-rank-higher.zh-CN.md)
- [134 · 高一层的真实应用可同时带动所有由该层编号的序数域](134-arbitrary-ordinal-sorts-through-theta-of-the-successor-rank.zh-CN.md)
- [135 · 只增一个反射点便恢复任意高一层谓词的平稳两式](135-restoring-stationarity-from-one-reflection-point.zh-CN.md)
- [136 · 去掉额外超滤参数后，满射界有精确的支配性质](136-theta-bounds-all-parameter-families-in-the-hod-model.zh-CN.md)
- [137 · 恰在满射界处出现一个排除所有低临界点的谓词](137-a-stationary-obstruction-exactly-at-theta.zh-CN.md)
- [138 · 同一传递模型内的两条精确界线](138-two-exact-thresholds-in-one-transitive-model.zh-CN.md)
- [139 · 同一个大小判据同时决定真外图的全部限制](139-one-size-dichotomy-for-all-sets-in-the-model.zh-CN.md)
- [140 · 传递集的所有有限关系扩张何时都有低临界点自图](140-all-transitive-sets-and-all-finite-expansions.zh-CN.md)
- [141 · 纯传递集上的首次失败恰在秩 d 加二](141-first-pure-transitive-obstruction-at-rank-d-plus-two.zh-CN.md)
- [142 · 外部的首次纯反例比内模型低一秩](142-pure-counterexamples-in-the-real-rank-and-its-inner-model.zh-CN.md)
- [143 · 任意外部低秩索引族及首次缺失的序列](143-external-low-indexed-families-and-the-first-missing-sequences.zh-CN.md)
- [144 · 一张短外图使任意整族低图同时向上一层初等](144-a-short-outer-map-repairs-an-arbitrary-family.zh-CN.md)
- [145 · 无须首跳集被测度接受的平稳高一层规则](145-stationary-high-predicates-with-no-assumption-on-the-jump-measure.zh-CN.md)
- [146 · 只用短外图的有限种子上界](146-a-sharp-bound-for-ordinals-fixed-from-finite-seeds.zh-CN.md)
- [147 · 短外图已给出全体函数商的正则界和一张严格支配函数](147-theta-regularity-and-domination-from-a-short-map.zh-CN.md)
- [148 · 允许全部超滤作低参数时仍有平稳分割和大小二分](148-dominating-functions-and-bounded-rank-parameters.zh-CN.md)
- [149 · 单一弱正规超滤同时包含所有低自图的不动点集](149-one-weakly-normal-ultrafilter-for-all-low-selfmaps.zh-CN.md)
- [150 · 一个无界首跳族已在短外图目标中给出无界多低秩收集高度](150-many-lowenheim-skolem-heights-from-one-unbounded-family.zh-CN.md)

### 151–152

- [151 · 全体良序函数商的每个秩层都有低码](151-every-ultrafilter-rank-layer-has-a-low-code.zh-CN.md)
- [152 · 短外图下的梯子计算，收尾校核稿](152-short-outer-ladder-proof-sketch.zh-CN.md)
