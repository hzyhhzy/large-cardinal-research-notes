# Reinhardt 嵌入与带谓词的 ZF

[English overview](../README.md) · [中文总览](../README.zh-CN.md)

**研究草稿，尚未得到 ZFR 的矛盾。** 本目录考察的是带有函数符号 $j$ 的 ZF，允许在分离和收集模式中使用 $j$，并假设非平凡的 $j:V\to V$ 对纯成员语言初等。不假设 DC，也不假设 $j$ 保持自己的图。这里的条件性推论不自动适用于外部嵌入或更弱的公理模式。记号与文献入口见 [01](01-iterated-cut.md)。文中各项推导均未独立定稿，无优先权主张。

## 六项条件结果

1. **迭代下的共同截点。** 取 $j$ 的极限不动点 $\nu\ge\lambda=\kappa_\omega(j)$，令 $X=V_{\nu+1}$，$\mu=\Theta_j(X)$ 为首个没有 $\mathrm{OD}_j$ 部分满射 $X\rightharpoonup\mu$ 的序数。对每个外部迭代谓词 $P_\alpha$，在同一 $V$ 中以同一 $X$ 计算得 $\Theta_{P_\alpha}^V(X)=\mu$。加入 $s=j|V_\nu$ 后，$\mathrm{HOD}_{P_\alpha,s}^{V}$ 和 $\mathrm{HOD}_j$ 的 $V_\mu$ 相同，且 $\mu$ 在后者中强不可达。内部移动底集上的截点应另算。见 [01](01-iterated-cut.md)、[14](14-all-iterates-and-inaccessibility.md)。
2. **带像参数的不可支配性。** 写 $A=j,\ q=A\cdot A$，取任意集合 $C$。若 $\delta>\operatorname{crit}A$ 为不动点且在 $\mathrm{HOD}_{A,C}$ 中正则不可数，而 $\mathrm{OD}_{q,A(C)}$ 集合 $Z$ 无同类可定义的部分共尾映射到 $\delta$，则任意 $z\in Z$ 下，$\mathrm{OD}_{q,A(C),z}$ 函数不能最终支配 $A|\delta$。含该图的相应可定义函数族在无界多个坐标上取值无界。导出超滤的纤维版本另用环境正则性。见 [03](03-one-step-obstruction.md)、[13](13-ordinal-parameters-and-fibres.md)。
3. **平方根颜色的前缀。** 在 [11](11-preserved-local-colors.md) 的高度余量及参数条件下，真移位和临界对手都保持整张 $\Gamma|\eta$。两图从首裂点 $c\le\Gamma(\eta)$ 起在 $\mu$ 内处处不同，故用这些共同输入在规定秩段唯一确定的 $\mu$ 以下序数都低于 $c$。在正则 $\tau>\mu$ 上，最小无界复现颜色的充分晚出现点在 $\mathrm{HOD}_j$ 中共尾性为 $\mu$，在 $V$ 中为 $\omega$。这里没有推出保持端点色 $\Gamma(\eta)$。
4. **固定上值的预测。** 在弱分叉的局部高度计算成立时，可固定输入 $x$ 和一个反复出现的上值 $y$，用 $t_x(u)=\operatorname{otp}E(u,x)$ 使 $e(t_x)(x)$ 取遍充分大的序数。编码后可指定一个可定义对象，并使 $e(c)$ 超过预定的 $\lambda$ 以下界。见 [45 §§1–3](45-ambient-row-at-the-escape.md)、[46](46-weak-forks-and-colours.md)、[47 §§1–2](47-filtered-histories-and-multiplicity.md)、[49 §1](49-paired-seeds-and-true-tables.md)。该链需连同 [局部分叉塔](../rank-forks/33-local-fork-tower.md) 和 [种子预测](../rank-forks/34-uniform-seed-prediction.md) 复核，尤其要区分见证秩内的历史与外部定义。
5. **双种子辨认真表。** 取同一个高见证 $e$，把所有允许测试压成 $\eta<\lambda$ 个标签。由 $H_e(a)=H_e(a')$ 且 $a=H_e|V_\rho$ 可推出 $a'$ 也是真限制。最短覆盖表在自己的域内已有同标签的严格短表。单独读取每一位即可检验真假，不能据此断言短表覆盖了全部值域。见 [49 §§2–4](49-paired-seeds-and-true-tables.md)、[58](58-orders-of-readings.md)。
6. **首零的临界像约束。** 在上述真见证和预测条件下，[61 §3](61-first-zero-and-critical-image.md) 的递归有含尾段的行。取最低秩的这种行 $t$，令 $a$ 是其首个尾段起点。对每个 $z\ge a$ 且 $z<\lambda$，相应见证满足 $\kappa\le\beta<a=h(\kappa)=e(\kappa)$ 及 $h(\beta)=z$，其中 $h=e(d),\ \kappa=e(c)$，$\beta$ 为该行从 $\kappa$ 起的第一个零位。这给出 $a$ 上按间距划分的两两不交平稳集。分行版 §4 迫使 $e[\lambda]$ 避开一段区间。尚未排除这样的跳跃，最新草稿尤需复核。

## 四条未闭合或失效的论证

- **图的秩。** [09 §4](09-registered-roots.md) 的反证无效，不能只由定义域界控制图的秩。[30](30-moving-rank-truncations.md) 的有界值域、可缩短定义域版本取代该步，仅得到较短匹配。[04](04-pruning.md) 末段另指出未固定下一测试参数的错误。
- **增添整个序数行动。** [55](55-augmenting-the-seed.md) 说明要求所有参与映射逐点固定原标签下标会使标签分裂。沿用旧标签等价关系的对角证明因此失效。
- **把逐层见证合成一个。** [51](51-independent-descriptions.md) 和 [52](52-nested-height-tests.md) 给出高度及轨道障碍，但固定低描述时实现它的映射仍能随阶段改变。不能把终点的值直接换成前面各值的交。[56 §4](56-every-later-marker.md) 的较早高度集合只知共尾，尚不能用平稳集上的压低引理。
- **用可读性代替落在像中。** [59 §§4–5](59-saturation-at-the-image-critical-point.md) 的关键局部阶段可以从种子读出，未必是限制嵌入所需的像序数。[60](60-finite-rank-projections.md) 的任意有限前缀相容也未给出一张同时合格的全表。[61 §4](61-first-zero-and-critical-image.md) 同样只给外部界，未给落在所需区间的可读界。

## 版本说明

01–61 为按研究次序保存的笔记，序号不表示证明依赖或审核等级。建议从 01、03、11、13、14 阅读，再按上列依赖检查 45–61。45 明标为待审工作稿，后段采用 [51 §1](51-independent-descriptions.md) 所述纯语言版本。不要把各变体中的额外参数或不同递归的结论合并为一个无条件定理。

## 逐篇索引

### 01–25

- [01 · A fixed ordinal along the Reinhardt iteration](01-iterated-cut.md)
- [02 · Roots in the first limit model and one-sided comparison](02-square-root-comparison.md)
- [03 · It suffices to recover a single square root](03-one-step-obstruction.md)
- [04 · Iterated pruning and its exact failure at a critical point](04-pruning.md)
- [05 · Critical colors of arbitrarily long histories](05-fixed-histories.md)
- [06 · Escape of histories and the exceptional critical color](06-critical-plateau.md)
- [07 · Eventual stationarity and exact recovery of fixed points](07-eventual-stationarity.md)
- [08 · The two descriptions of the limit HOD](08-limit-hod.md)
- [09 · Square roots with prescribed agreement in ZFR](09-registered-roots.md)
- [10 · Exact demands on roots](10-root-prediction.md)
- [11 · Local disagreements preserved by every square root](11-preserved-local-colors.md)
- [12 · Local colors at arbitrary Mahlo ranks](12-mahlo-disagreement.md)
- [13 · Images of arbitrary parameters and a restriction on the size of each family of roots](13-ordinal-parameters-and-fibres.md)
- [14 · The same surjection cut at every external iterate and agreement up to the cut](14-all-iterates-and-inaccessibility.md)
- [15 · A common structure at all iterates and a Coding Lemma there](15-common-small-sets-and-coding.md)
- [16 · Finite data for roots and the ranks of smaller trees](16-trees-of-finite-root-data.md)
- [17 · Stationary tests, finite products and a minimum at the first allowed cofinality](17-stationary-tests-and-finite-products.md)
- [18 · The supremum of source heights at smaller critical points](18-bounds-on-the-smaller-critical-points.md)
- [19 · Coherent clubs from square roots and stationary fibres of the ordinal action](19-coherent-clubs-of-roots.md)
- [20 · Deleting roots as class predicates in ZFR](20-deleting-roots-as-predicates.md)
- [21 · Sparse limits in ZFR](21-sparse-models.md)
- [22 · Exact intersections of sparse models](22-intersections.md)
- [23 · Every ideal gives an inner model](23-ideals.md)
- [24 · Sparse maps on ideal models](24-transport-of-ideals.md)
- [25 · Stationary copies of the endpoint of a minimal fork](25-stationary-copies-of-the-endpoint.md)

### 26–50

- [26 · Low-tag profiles at the first fork](26-low-tag-profiles.md)
- [27 · A common height for all finite truncations](27-simultaneous-truncations.md)
- [28 · Strictly increasing second critical images below the full comparison](28-critical-labels-at-successive-truncations.md)
- [29 · A single bounded comparison problem supports many second images](29-normal-measures-on-the-second-images.md)
- [30 · Strict increase through the moving rank markers](30-moving-rank-truncations.md)
- [31 · Moving the colour at a point closed under all bounded parameters](31-reindexing-the-colour-by-closed-points.md)
- [32 · End extensions and the least disagreement in a family of pairs](32-end-extension-and-disagreement-thresholds.md)
- [33 · Exact transport of a prescribed positive theory of the roots](33-registering-positive-theories.md)
- [34 · A tree of inversions of the disagreement outputs](34-inversions-of-root-disagreements.md)
- [35 · Limit gaps for positive tests on the split outputs](35-closure-of-split-tests.md)
- [36 · A locally checked tree in which the first lower choice dies](36-locally-checked-prefix-tree.md)
- [37 · Pruning the local tree and the obstruction at simultaneous closure points](37-pruning-and-simultaneous-reflection.md)
- [38 · Absolute derivative stages and forced jumps at the cut](38-absolute-derivatives-and-jumps.md)
- [39 · An orbit-dependent derivative threshold and an exact terminal rank](39-terminal-rank-at-the-orbit.md)
- [40 · Exact transport of sets of ordinal definitions and stationary pruning](40-transporting-the-hod-codes.md)
- [41 · Games on finite strings of root actions](41-games-on-compositions.md)
- [42 · Simultaneous stationary reflection above fixed cofinalities](42-simultaneous-reflection-above-fixed-cofinalities.md)
- [43 · Obtaining the same colour at two reflecting cofinalities](43-reflecting-a-single-colour.md)
- [44 · The algebra of ordinal definitions and small families of target conditions](44-vopenka-boolean-algebras.md)
- [45 · Ambient rows at the first escaping cut](45-ambient-row-at-the-escape.md)
- [46 · Weak forks and the unachieved row minimum](46-weak-forks-and-colours.md)
- [47 · Filtered histories and the last occurrence in a column](47-filtered-histories-and-multiplicity.md)
- [48 · Small traces on ordinal-definable tests](48-small-ordinal-traces.md)
- [49 · Paired seeds and tests for genuine tables](49-paired-seeds-and-true-tables.md)
- [50 · A plateau argument for tables and a moving index](50-first-plateau-and-missing-column.md)

### 51–61

- [51 · Independent base descriptions and the first readable bound](51-independent-descriptions.md)
- [52 · Nested height tests and their local equations](52-nested-height-tests.md)
- [53 · The first occurrence of the critical point at a repeated minimum](53-critical-minimum.md)
- [54 · The observable gap at a repeated minimum](54-cofinal-jumps.md)
- [55 · Adding the ordinal action to the paired seed](55-augmenting-the-seed.md)
- [56 · Simultaneous stabilization at every later marker](56-every-later-marker.md)
- [57 · The least second height has countable cofinality](57-first-height-fixed-sets.md)
- [58 · The ordinal order coded by a single trace](58-orders-of-readings.md)
- [59 · Maps between different heights and the last local stage](59-saturation-at-the-image-critical-point.md)
- [60 · Predictions along the finite ranks above a covering table](60-finite-rank-projections.md)
- [61 · The first zero and a common critical image](61-first-zero-and-critical-image.md)
