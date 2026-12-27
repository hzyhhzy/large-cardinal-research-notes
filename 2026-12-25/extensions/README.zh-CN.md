# 两端搬运、初等副本覆盖和吸收行的限制

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

**重要更新。** [第 79 篇](79-a-fork.zh-CN.md)给出单个普通 Berkeley 的分叉反证稿。其后果覆盖本目录早期所有推出普通 Berkeley 的候选。此前未发现矛盾的措辞是当时记录，读者应优先看第 79 篇和主线最新的独立核验。

这些是 ZF 中的条件推导。下文的模型下界只表示新条件能构造指定理论的真集合模型，并不证明新条件一致。各篇没有默认选择公理或相依选择。

## 最新主线

* [128](128-first-theta-exact.zh-CN.md)确定外部正模型里第一次缺少序数幂集的预良序上界恰在 Berkeley 本身。[129](129-small-graph-test.zh-CN.md)抽出任意模型内可用的自图限制判准，给出在显式补充假设下的推广。
* [126](126-two-powers-no.zh-CN.md)在每个序数有两次幂集时反证 proto-Berkeley。[127](127-one-closed-height.zh-CN.md)只要求一个合适的变界乘积封闭点，连这个点正则都不用。

* [124](124-small-collection-model.zh-CN.md)核对去掉幂集的 club Berkeley 模型，以单个二元关系上的自图为精确判准。[125](125-one-uplift.zh-CN.md)把原先整层的初等外移削弱成每个谓词仅需一次初等上延，并证明原条件给出无界多个低处新条件的集合模型。

* [120](120-return.zh-CN.md)把普通的两图低层吸收等价地改写成只将迭代模型的一层谓词送回原宇宙。[121](121-ordinal-semigroup.zh-CN.md)令序数加法在低层由复合实现。[122](122-no-coloured-addition.zh-CN.md)排除同时允许两种自然颜色且长度达到 $\omega+1$ 的版本。[123](123-long-reindexing.zh-CN.md)改成同一列上实现每种递增重排，同一位置只有一个低层动作，给较小的同类集合模型和可数长度以上的分划下界。无相容性结论。

* [第 119 篇](119-many-models.zh-CN.md)从一个保图对给出按整个高度的所有子集编号的同高传递 ZF 内模型，任意两个互不包含而且双向保自图谓词初等。原型是[第 115 篇](115-arbitrary-colours.zh-CN.md)的可数着色，可以任意规定应用尾列在无穷多个位置分别移动几次，且每个保色注入给一张相容的图。[116](116-coloured-limits.zh-CN.md)给出相应内模型，[117](117-incomparability.zh-CN.md)证明不同模型可由真实低秩子集区分，[118](118-all-orders.zh-CN.md)在 ZF 内将迭代推广到任意良序长度。[113](113-perfect-roots.zh-CN.md)与[114](114-coloured-injections.zh-CN.md)是较早二色版。这整组都是条件定理。
* [107](107-traces.zh-CN.md)和[108](108-descent-and-image.zh-CN.md)证明可比较超滤的迹在第一次迭代内模型中保留整个函数商的序型和比较关系的正方向。[109](109-fixed-star.zh-CN.md)精确识别星像与移位图的不动点。[110](110-external-extension.zh-CN.md)在有足够高的外移时判定内部完备超滤何时真有外部完备延拓。[111](111-interleaving.zh-CN.md)用保图对给同一超滤高度中共尾出现的两类判定结果，[112](112-descent.zh-CN.md)用一份真实表示把外部失交降到更低高度。[105](105-history-prediction.zh-CN.md)和[106](106-critical-palette.zh-CN.md)是较早的纯序数预测方向，需对照[主线第 86 篇](../main/86-colour-boundary.zh-CN.md)的条件反模型。

* [第 104 篇](104-no-listed-rows.zh-CN.md)反证任何能同时在无界多点给出向外图或相应测试序列的表与一张保表非平凡自图共存。第 97 至 103 篇以及第 81 篇因要求实际给出整行而排除。下文涉及它们的较早说明均以此更新为准。
* [第 93 篇](93-truth-heights.zh-CN.md)与[第 94 篇](94-support-gap.zh-CN.md)研究反射的真实层级以及内外自图作用的差异。[第 95 篇](95-class-clubs.zh-CN.md)与[第 96 篇](96-class-extension.zh-CN.md)在无选择的类背景中加入由一条链同时延伸低处谓词的要求。这些候选采用逐点存在的量词次序，目前要检查是否也能恢复第 104 篇中的表。

* [第 89 篇](89-cross-rank.zh-CN.md)把两图的交叉做成任意序数深度，再固定整张低处限制 $G$ 跨任意高的外移反复使用。[第 90 篇](90-fixed-bounds.zh-CN.md)推出比本层更高的共尾多个真正满足全部深度要求的高度，且在最小高度 $G$ 的像上确界有统一界。[第 91 篇](91-many-images.zh-CN.md)把不再限于最小高度的上确界推到任意高处，产生任意高的 ZF 集合世界及同临界点自图族。但[第 92 篇](92-closed-rigidity.zh-CN.md)证明在这种世界中一个精心选的闭无界集已经排除全部非平凡保谓词自图。
* [第 88 篇](88-crossed-heights.zh-CN.md)在相同临界点、相同第一像和相同低处段上放两张不同向外图，小图的源高过大图对本层以下序数的所有像，小图整体又落在大图第二像以下。于是两张图的版本给出无界多个较小的单图公理模型。当前只建立条件推论。
* [第 83 篇](83-height-change.zh-CN.md)把某一高度的任意高外移和真正的 extendible 接起来。[第 84 篇](84-two-scales.zh-CN.md)在同一临界点上加入本层自图的复现，推出平稳多个同时是 extendible 和 totally Reinhardt 的高度。[第 85 篇](85-finite-orbits.zh-CN.md)推广到任意有限轨道长度，但[第 86 篇](86-orbits-collapse.zh-CN.md)证明这一推广自动成立，并未增强公理。
* [第 80 篇](80-predicate-window.zh-CN.md)与[第 87 篇](87-club-and-predicate.zh-CN.md)核对总 Reinhardt 和闭无界挑战的等价性，并把两图吸收限制在最低的谓词层。[第 81 篇](81-returning-rows.zh-CN.md)对前一次目标集可重新作挑战的吸收行给出全二阶初等性，[第 82 篇](82-weak-projection.zh-CN.md)降出低处可重复的测度一截段，但已不再有完整吸收。若重启族有附加良基性，应先检查主线的淘汰秩反证。

* [第 76 篇](76-small-move.zh-CN.md)去掉单次移动的任意高要求并反证过于稠密的顶点挑战。[第 77 篇](77-normal-ideal.zh-CN.md)和[第 78 篇](78-splitting-without-ultra.zh-CN.md)直接从挑战条件构造正规理想并分裂早期公理的正集。这几篇保留作较弱原型的参考。

* [第 74 篇](74-common-markers.zh-CN.md)把原先 $L\in e(T)$ 的要求改成整份预先给定的多高度标记 $A\subseteq e(T)$。只需多出一项，就能把前面整段要求反射给许多较低的顶点。[第 75 篇](75-stationary-markers.zh-CN.md)研究平稳标记，给出长初等链以及首个位置必须全不反射的限制。[第 73 篇](73-two-quantifiers.zh-CN.md)是所需的两层无界量词正确性。
* [第 71 篇](71-any-high-selfmap.zh-CN.md)把响应上的每一张合格图提升到外部任意高的自图，也可精确地把低顶点送到原顶点。[第 72 篇](72-whole-arena-lifts.zh-CN.md)让整层获得可以任意高同时延拓的守卫。

* [第 69 篇](69-top-in-the-image.zh-CN.md)要求低处图可以同时承担精确跳跃和向外移动，原顶点还要落在新目标集的像中。从这一项可导出此前 $F$ 中的自由延拓反射，且有平稳多个 $F$ 的集合模型。[第 68 篇](68-coherent-stationary.zh-CN.md)给出相容分支和同时平稳反射，[第 70 篇](70-no-single-local-ultra.zh-CN.md)排除用预定的下层超滤表替代反射。

* [第 66 篇](66-exact-and-lift.zh-CN.md)用两种不带时钟的局部要求，推出[多层游戏](65-descending-board.zh-CN.md)的自下标最高秩，而且在许多较低高度中得到了任意高的最高秩模型。[第 67 篇](67-no-inherited-guard.zh-CN.md)指出低处附加谓词必须携带真正的新信息，不能直接删掉。
* [第 63 篇](63-residual-jump.zh-CN.md)和[第 64 篇](64-no-short-seeds.zh-CN.md)说明高跳跃在低处的作用不能全由少于 $\delta$ 个序数种子恢复，给出了超滤表示的具体限制。

* [第 61 篇的高处不连续点](61-discontinuity.zh-CN.md)把低临界点与高处可以越过任意目标的跳跃放在同一张图里，允许指定整个低处谓词的取迹。条件 $J$ 给出带真值下压的 $H$，并给出 $H$ 的集合模型。$H$ 本身同时给出内部和外部的 club Berkeley，始终只用一个 $\delta$。
* [第 62 篇的高处自图](62-free-high-jump.zh-CN.md)进一步令高处任意谓词接受同图跳跃，推出平稳多个正确高度，其中每一个都给出有任意高 $J$ 的模型。这两篇尚未证相容，也没有重新使用已排除的同临界点吸收。

* [可数超滤的新反证](59-after-countable-obstruction.zh-CN.md)排除了 $\mathsf U+\mathsf S$、逐点吸收和含整表的各个候选。下列较早的模型比较只在各自前提下成立。[首像秩的困难](60-stationary-level-gap.zh-CN.md)解释了为什么尚未排除不带整表的两端搬运。
* [两端搬运](52-two-images.zh-CN.md)的规则是双方轮流指定一个谓词，最后用两张初等图检查全部对应关系。它允许有限多轮，并把完全二阶语义下相应层次的真句传到较低高度。[模型比较](53-finite-ladder.zh-CN.md)给出 $\mathsf K_{2n+1}$ 对 $\mathsf K_n$ 的模型下降。若不许第二张图移动首像，两个反向挑战已经矛盾。
* [下降时钟](54-descent-clock.zh-CN.md)直接从反证得到时钟上界。临界点的首像为 $a$ 时，时钟不能超过 $a$。候选取 $a$ 本身。[无穷公式](55-infinitary-transfer.zh-CN.md)说明它能在更低的模型中实现全部较短时钟的一整套结论。没有证明这条必要上界真能达到。
* [多行字典的模型和生成族](56-dictionary-separation.zh-CN.md)把[主线第 61 篇](../main/61-one-bit.zh-CN.md)的整条公理传到低处，同时排除用一张给定表中的有限复合包办全部覆盖。[第 57 篇](57-application-separation.zh-CN.md)更强，保持原表的新图即使允许 Laver 应用和复合任意有限次交替，也不可能由旧表中的作用图生成。
* [第 48 篇](48-coherent-second-image.zh-CN.md)和[第 50 篇](50-one-return.zh-CN.md)是先前的单图规则。前者给出 $\Pi^1_2$ 下传，后者给出 $\Pi^1_4$ 下传。始终只搬低处时，多次要求往回搬会有直接反证。[只要求共同秩界](49-bounded-cover.zh-CN.md)和[一份有界记录](51-bounded-record.zh-CN.md)可以处理混合了集合和类量词的若干具体公理。

## 初等副本

* [逐点稳定子](41-pointwise-stabilisers.zh-CN.md)和[高处坍缩](42-high-collapses.zh-CN.md)研究同一批参数的全部固定图，得到到 $P_2$ 的一条路线。没有为所有参数统一挑图。
* [有向覆盖](43-directed-cover.zh-CN.md)将相同坍缩的初等副本拼成整个奇异秩段。若另有对称性，则[同一临界点的逆像歧义](44-many-preimages.zh-CN.md)必须在整个尾部都有满序型。这个结论使用[主线第 53 篇](../main/53-down-to-p2.zh-CN.md)的可数共尾计算。
* [类的有向极限](45-class-limit.zh-CN.md)说明即使外部高度奇异，仍可在这些副本给出的类上得到完整概括。[局部逼近](46-predecessor-cover.zh-CN.md)给低处过渡图在任意高秩段上的延拓模型。整个副本不能由较小的有向前身覆盖；[分别提前每个元素](47-low-union.zh-CN.md)无需有向性，给出简单的 $R(a,L)$ 条件。
* 对可数共尾本身，见[序数参数版本矛盾](39-rejection.zh-CN.md)及[全部图的轨道截点](40-orbit-cut.zh-CN.md)。前者否定[第 38 篇](38-ordinal-parameters.zh-CN.md)中允许任意可数序数列作参数的增强，未排除仅用通常参数的版本。

## 早先的分离行

* [端点禁令](29-two-rows-no.zh-CN.md)排除一切有第二行在首行端点保其记录的旧候选，含同一测度承接一切输入、两轮共端点游戏、早期全塔。另有[独立核查](../main/47-no-tower.zh-CN.md)。这里一个端点、一个保记录图已经太多。
* [以反射取代相等](31-disjoint-rows.zh-CN.md)要求每行的端点分别平稳，不同的行**自动**避开彼此端点。第一行若有一个端点能同时反射其下各行，就给出较低处整个分离表的集合模型。这里没有证明相容性。
* [任意高表](32-any-height.zh-CN.md)进一步把所有目标高度和所有指定参数都做出来。单行只要有**一个**端点反射自身端点集，原临界点在 $V_L$ 内就满足[固定整段像的 $Y$](../main/32-range.zh-CN.md)。[端点二阶反射](33-second-order-reflection.zh-CN.md)给额外两层类量词的下传。
* [高位超滤](34-fixed-measures.zh-CN.md)给所有端点反射测试找一个共同固定的完备延拓，不假定它正规。[理论一致](35-agreement.zh-CN.md)试探全高目标理论与截段参数的联系。若该条件成立，必有[无孤立点的超滤空间](36-no-isolated-points.zh-CN.md)，其直接导出的源测度在每个邻域中都与多于 $h$ 个核成员相遇。目标见证甚至[无法由低参数单独定义](37-no-low-definition.zh-CN.md)。
* [有向极限](26-full-limit.zh-CN.md)、[全部子族](27-many-limits.zh-CN.md)、[精确相交](28-exact-intersections.zh-CN.md)和[允许自然数次复合](30-natural-powers.zh-CN.md)从单独一行抽取交换初等图，得到同高传递模型族。模型的包含关系精确对应自然数序列的最终支配，模型的两两相交对应逐点最大值。无需在端点保持整行记录。第 26 篇关于 $W$ 的附加推导与主构造分开。
* [随机复合的分布不变](25-composition-law.zh-CN.md)从半群和点对同色刻画针对一个输入的单行。不能再要求所有输入用同一测度支持。

## 历史路线，整组候选已排除

下面各段保留早期推导的原目标以便核查。**凡是蕴涵两轮共端点或同一测度承接任意输入的整组条件，均已由第 29 篇排除。** 单行内部的计算仍可单独使用。

* [两行加一次末行检验](21-crossed-point.zh-CN.md)给出同一源上对任意高目标与输入的读出，也给出更低处的测度分解模型。[截断](22-cut-and-transfer.zh-CN.md)说明最小源的普通记录只有最后一个通过点，强化版与普通版的最小性必须分开使用。[三角图取并](23-triangle-limit.zh-CN.md)能把端点扩充至无界，还能添一行，却不保留首个自检点。
* [任意高目标的长测度链](24-long-chain.zh-CN.md)给出 $\Lambda=\Theta(\mathcal P(h))=\Theta(V_{h+1})$ 正则，且任意高目标可用的测度逐对可由后一项直接还原，链长达 $\Lambda$。这里每份回应只对应一个输入。不可使用[已经反证的统一表](../main/36-UR-no.zh-CN.md)。
* [随机复合的分布不变](25-composition-law.zh-CN.md)从半群和点对同色刻画单行。推导时甚至没有先假定每张图保存所用测度。
* [有向极限](26-full-limit.zh-CN.md)把[第 44 篇](../main/44-local-products.zh-CN.md)的局部复合扩充到完整初等性，其目标是同高传递模型 $M$。在原行的场合，$W\cap M$ 与 $g(W)$ 都在 $M$ 内，但前者严格低于后者。[全部子族的模型](27-many-limits.zh-CN.md)在序数列上的可见性恰好给出按有限差取商的偏序。

### 不靠整张选择表的下界链

[图的规则](12-serial-graphs.zh-CN.md)给带标号的任意有向图找仍然每点有后继的子图，要求子图的所有标号还有同一非空下界。[单链版](14-just-a-chain.zh-CN.md)只给每种着色一份副本链，已经足够产生[公式反射](13-automatic-reflection.zh-CN.md)以及[带全部分裂时钟的游戏](09-boards.zh-CN.md)。[不动点真值](15-fixed-point-truth.zh-CN.md)说明比普通一阶逻辑更多的判断也能保留。

[两图预测](16-double-graph.zh-CN.md)会给出更小的单链模型。[没有预测环](17-no-loop.zh-CN.md)和[小基的障碍](18-no-small-basis.zh-CN.md)区分共同支持与逐个支持。[测度分解](19-factorisation.zh-CN.md)给出预测的模型，[有界检验](20-bounded-test.zh-CN.md)只需一次高处图即可给出完整分解的模型。对读者而言，14、19、20、21 是最短的主线。

### 较早的构造与失败项

[第一篇](01-deleting-vertices.zh-CN.md)以删除有界标号作图的重排。[早期缺口配对](02-gap-matching.zh-CN.md)与[低处全表](07-low-gap-no.zh-CN.md)涉及不可能的统一选择条件，不能作为新候选。[基础改写](02b-bases.zh-CN.md)中的 $D_1$ 也因同样理由应予排除。其余用到裸副本的游戏可改用第 14 篇的单链版。详见[末轮](03-last-common-label.zh-CN.md)、[单一任意序数时钟](04-all-clocks.zh-CN.md)、[分裂时钟](05-split-clocks.zh-CN.md)、[多个坐标](06-many-hands.zh-CN.md)、[两轮](08-two-rounds.zh-CN.md)、[反射棋盘](10-reflecting-sets.zh-CN.md)与[单点上界](11-one-seed.zh-CN.md)。[同一重排作用的限制](../main/42-one-action-no.zh-CN.md)还说明一个有界删点系统不能独自供给两层保记录行。
