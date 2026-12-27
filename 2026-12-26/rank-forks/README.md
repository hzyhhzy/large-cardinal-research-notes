# 秩段嵌入的分歧、预测与提升

[English overview](../README.md) · [中文总览](../README.zh-CN.md)

本目录研究 ZF 加 rank Berkeley 基数的后果，后半部分通常取最小的这类基数 $\delta$。**没有证明矛盾，也没有得到 Reinhardt 的反证。** 下列结果均为研究草稿，尚需独立复核。“任意高”指域高无界。需要固定某一秩段、自图的低限制或附加谓词时，须另列条件。各篇记号局部使用。

## 七项条件结果

1. **同迹首分歧与弱正规测度。** [01](01-od-coding.md) 用 $X=V_{b+1}$ 的 OD 部分满射定义 $\theta$。[02 §§1、3–4](02-separated-pair.md) 在 $\theta$ 中任意高处给出外界正则 $\kappa<L$ 和在 $V_b$ 及 $\kappa$ 以下序数上同迹的两图，$d(\kappa)=\kappa$、$e(\kappa)=L$。共同像恰为 $d[\kappa]$，并有 $\operatorname{cf}^V\theta=\omega$。由 $\kappa$ 作种子所得超滤包含 club、可数完备、集中在正则点上。弱正规这里只给回归函数在大集上有界。
2. **尾模型的平稳性分界。** 沿 [07](07-wellfounded-limit.md)、[08](08-tail-model.md) 的良基极限与尾等价类构造，[09 §§1–3](09-same-height.md) 得到 $S=\mathrm{HOD}_x\subseteq S^+=\mathrm{HOD}_a$。$S$ 在 $\theta$ 的平稳集在 $S^+$ 中仍平稳。对每个在 $S^+$ 中正则的 $\delta<\lambda<\theta$，有一个 $S$ 中的平稳集在 $S^+$ 中失去平稳性。两图可剪到相同域、相同目标，所属模型仍不同。复核时先查极限塌缩和尾类能恢复的参数。
3. **同一输入上的预测、提升与测度冻结。** [27](27-unbounded-upper-fork.md)、[33](33-local-fork-tower.md) 给出局部图对的高度递归，[34 §§2–5](34-uniform-seed-prediction.md) 在固定正则输入 $x$ 得到 $e(F)(x)=Q$，其中 $Q$ 是任给 OD 集合。种子超滤同时包含全部指定下图在 $x$ 上的不动点集。[35](35-simultaneous-promotion.md)、[36](36-one-low-measure.md) 允许固定一个下图的导出正规测度 $U_d$，仍对每个 OD 目标取得相应提升及无界的 $d(c)<\delta$。下图 $d$ 可随目标变化。此项依赖最长，尤其要重审 33–34 中局部递归与外界值的一致范围。
4. **奇异端点的同一低限制。** [45](45-correct-cuts.md)、[46 §§1–4](46-singular-witness-reflection.md) 对最小反复临界点 $c$ 得到 $\operatorname{cf}b=c$ 和一个固定的 $s:V_b\to V_b$，有任意高自图限制到 $s$，并把 $b$ 送到任意高处。可用两次见证反射证明 $V_b\prec_{\Sigma_1}V$。$s$ 本身不初等，其应用 $s^+(s)$ 却有任意高的固定 $b$ 的延伸。这两张图不能混用。
5. **同一临界点上的两张 Laver 函数。** [50 §§1–4](50-two-laver-functions.md) 可独立于图对递归阅读，仅借用有限标记及 [35 §3](35-simultaneous-promotion.md) 的最小性计算。共尾多 $c<\delta$ 各有 OD 表 $f:c\to V$ 和 $g:c\to V_c$，每对 OD 目标 $Z,z$，$z\in V_\delta$，都由同一张任意高的见证图在种子 $c$ 同时精确预测。一般集合 $A$ 只得到 $A\in d(q)(c)$。[51](51-pointwise-fixed-laver-values.md) 另处理早期值逐点固定。
6. **正确切点上的二图像界唯一。** [48 §1](48-program-prefix-reflection.md)、[58 §§1–5](58-common-correct-cuts.md) 在 $C=\{\xi<\delta:V_\xi\prec V_\delta\}$ 中进行检验。固定允许的正则源 $\alpha$、真临界点 $k>\alpha$ 和标签 $Z<\delta$，直接见证被排除，二图见证存在。写 $e:V_{\alpha+1}\to V_{J+1}$、$r:V_J\to V_M$，则所有见证满足 $\sup r[J]=L=\min P_{k,Z}$ 及 $J=\operatorname{cf}L$。固定的是这组输入的真实像界，未固定一张覆盖所有标签的图。复核时注意最大序数处的满足关系编码，见 [54 §2](54-direct-image-with-bounded-domain.md)。
7. **有限近似不能自动联合提升。** [65 §§2–5](65-tree-of-approximations.md) 改用相邻正确切点的规范可数列。在该检验下有共尾初等 $s:V_{u+\omega}\to V_{k+\omega}$，每一有限限制都能以相应高图实现。树的自然像满足 $s^+(T(u,J))=T(k,M)$，原树无实际分支，像树有分支。因此 $s$ 没有到下一幂集层的初等延伸。此处没有用依赖选择把“无实际分支”等同于“有良基秩”。这是不同于下文最后一棵树的结果。

## 已排除的推断及准确缺口

- **不能在一个 HOD 内直接用同目标唯一性。** [09 §§1、4](09-same-height.md) 的另一张图在 $S^+\setminus S$。即使在尾类上补一个 $V_b$ 参数，也不足以恢复所需低迹。旧的域高差已由 09 消除，模型差仍在。
- **固定一个测度尚不给出自包含，反复性也未能完整反射。** [36 §3](36-one-low-measure.md) 没有 $U=d(g)(c)$。[46 §3](46-singular-witness-reflection.md) 只有 $s(E_b)\subseteq E\subseteq E_b$。换成 [47 §§4–5](47-iteration-programs.md) 的模拟程序，逐坐标取极限后未证程序对每个正规测度终止。反过来只测试由图导出的测度时，目标未必看得到同强度的图。
- **跨秩复合有初等性条件。** 仅有 $V_N\subseteq V_J$，不能把一张到 $V_N$ 的初等图直接当成到 $V_J$ 的初等图再接 $r$。自然目标是 $V_{r(N)}$。[58 §§4–6](58-common-correct-cuts.md) 借 $V_N\prec V_J$ 修复无额外谓词时的改靶。加入未经核验的谓词或强制目标共尾后，向上封闭性不再有依据。[65](65-tree-of-approximations.md) 也排除了从逐层相容直接传递无分支的办法。
- **最后的滞后标号树未完成。** 固定高秩 $V_\sigma$、候选自图族 $Q$ 和由各图固定的标号上界 $\Theta$。按临界点 $x$ 递归造树，节点是严格下降的有限序数列。若 $q\in Q$、$\operatorname{crit}q=v<x=q(v)$，可用 $q(R_v)$ 在当前节点的值续写，要求该值有定义、低于 $\Theta$ 且保持严格下降。$R_v$ 是先前整树的普通秩函数。每棵树良基，但根秩只知 $\le\Theta$。若高图 $h$ 固定构造参数，$h|V_\sigma\in Q$，$\operatorname{crit}h=x$，则 $h(R_x)=R_{h(x)}$。若根秩严格低于上界，就能沿该图逐次写入当前真实秩，产生下降列。故对这些真临界点恰被迫根秩等于上界，第一步已经不能写。尚无严格界。改用测度列控制有限前缀时也未排除高秩伪续接。参照 [66 §3](66-simultaneous-root-pullback.md) 的满秩障碍，不能把这一试探列作反证。

## 核查重点与修订

- 01–66 均是草稿。优先复核 02、09、50、58、65。[66 §§1–2](66-simultaneous-root-pullback.md) 是独立的平方根拉回及弱饱和性校验。08 的域高比较用 09 的精化版，56 的一般目标与 [57](57-one-prescribed-ultrafilter.md) 的固定外界测度版不能用 58 的唯一像界无条件替换。47–49 的程序线留作障碍记录，50 有独立证明。上文指出的越级复合、自动提升与无界根秩直接下降均失效，不应作为已证推论引用。

## 逐篇索引

### 01–25

- [01 · 低秩参数给短表编号](01-od-coding.md)
- [02 · 同迹的两张图与首个分歧](02-separated-pair.md)
- [03 · 外界真值表、内模型秩段及任意可定义谓词](03-outer-reflection.md)
- [04 · 每个单参数的 HOD、可在其中读出的限制及目标分离](04-hod-slices.md)
- [05 · 从同迹分歧对提取临界点恰为 $\kappa$ 的比较映射](05-comparison-filter.md)
- [06 · 共尾正则基数列和 $\mathrm{HOD}(V_b)$ 上的相对正规超滤](06-cofinal-indiscernibles.md)
- [07 · 良基直接极限、最终常值和精确等式 $J(\kappa)=\theta$](07-wellfounded-limit.md)
- [08 · 尾等价类里的自足计算和两个不同域高](08-tail-model.md)
- [09 · 相同域和相同目标的精确比较，平稳集保持的界](09-same-height.md)
- [10 · 同一尾部中的候选根必须在一个共同坐标上无界](10-root-neighbourhood.md)
- [11 · 虚拟实现的共同反射，递增加入谓词的临界点代价](11-virtual-filtration.md)
- [12 · 抬高尾参数会恢复首项所缺的分歧点](12-high-tail.md)
- [13 · 低尾模型内的移位与固定点塔](13-internal-shifts.md)
- [14 · 直接极限恰好恢复低尾模型的整段](14-exact-tail-recovery.md)
- [15 · 第二次最终常值与基数大小](15-cardinal-closure.md)
- [16 · 高出一层的固定点塌缩，超滤决断与精确反射](16-second-order-collapse.md)
- [17 · 新增谓词的内在判据与再一次超滤判定](17-predicate-test.md)
- [18 · 临界序列不变，合流所需的平方次数任意大](18-long-coalescence.md)
- [19 · 极限低代码、任意低参数的模型等式与新增谓词的统一表示](19-limit-codes.md)
- [20 · 遗传最终固定、完整的有界表及共尾候选的量词障碍](20-hereditary-stability.md)
- [21 · 低处首个无界坐标与全局首个无界外移点精确同步](21-synchronized-first-points.md)
- [22 · 局部最小临界点与选择见证的代价](22-local-minima.md)
- [23 · 极限模型中的真实高图检验和伪纤维的合流](23-real-high-trials.md)
- [24 · 按试算高度递归，滤掉第一次无界的例外](24-recursive-screen.md)
- [25 · 同一高处的根，在极限内可保留任意长的低秩初段](25-true-roots.md)

### 26–50

- [26 · 局部表的最大值，$\theta$ 步与多层对角交](26-diagonal-blocks.md)
- [27 · 按较小上像递归的域高门槛与任意高的上图](27-unbounded-upper-fork.md)
- [28 · 上图域高的序号、任意集合参数的原像与双重平稳性](28-all-parameters.md)
- [29 · 反复出现的输入与临界点有两种不同的共尾性](29-two-cofinalities.md)
- [30 · 用正则聚点筛选序号后的首次无界点](30-regular-derivatives.md)
- [31 · 局部可定义的闭无界类与上图的取值空隙](31-local-classes.md)
- [32 · 共尾数任意大时的局部检验和前一段正则基数的上确界](32-cofinality-gap.md)
- [33 · 局部计算的分歧见证、最早逃逸序数与高序号的精确端点](33-local-fork-tower.md)
- [34 · 固定输入上的统一预测函数](34-uniform-seed-prediction.md)
- [35 · 同一个下图可把整个低秩图族送到任意高的带参数图族](35-simultaneous-promotion.md)
- [36 · 固定一个正规测度后仍能对所有 OD 目标同时提升](36-one-low-measure.md)
- [37 · 先完成低处递归，再检验种子处的良基性](37-local-wellfoundedness-test.md)
- [38 · 同时不动点滤子的正集无法作长分割](38-fixed-set-relations.md)
- [39 · 种子超滤的序数幂与 $\lambda$ 上的初段](39-ordinal-powers.md)
- [40 · HOD 中的交滤子和带 OD 代表的标签](40-hod-labels.md)
- [41 · 小参数集上的全部同时取值可以良序](41-small-trace-wellorders.md)
- [42 · 用 $V_\delta$ 中任意参数定义的集合上的迹](42-bounded-parameter-traces.md)
- [43 · 低秩滤子的扩张与序数上超滤的同时良序](43-low-filter-extension.md)
- [44 · 低秩参数的公共像及轨道标签](44-orbit-tags.md)
- [45 · 固定一个高度时可反复实现的临界点](45-correct-cuts.md)
- [46 · 奇异端点的正向见证反射与两层临界点](46-singular-witness-reflection.md)
- [47 · 变目标图的有限次迭代检验与程序模拟](47-iteration-programs.md)
- [48 · 程序的初段、带谓词扩张与不能互相初等的无界类](48-program-prefix-reflection.md)
- [49 · 将同高度条件改成共用首项的长初等链](49-common-first-chain.md)
- [50 · 同一临界点上任意高自图的两张 Laver 函数](50-two-laver-functions.md)

### 51–66

- [51 · 要求预测图逐项固定较早的值](51-pointwise-fixed-laver-values.md)
- [52 · 任意指定的高极限基数都可由种子读出，且域高紧贴它](52-prescribed-domain-cut.md)
- [53 · 指定域界的像唯一](53-unique-image-at-the-domain-cut.md)
- [54 · 一次复合迫出的有界源域原像](54-direct-image-with-bounded-domain.md)
- [55 · 第二张图共尾与否，以及正则目标的反射限制](55-cofinal-or-nonmahlo.md)
- [56 · 使第二张图的高度成为无界类，并按高度读出压低颜色](56-unbounded-second-targets.md)
- [57 · 把第二张图的全部末端放在一个事先给定的高测度上](57-one-prescribed-ultrafilter.md)
- [58 · 在最小 rank Berkeley 以下共同使用正确秩切点](58-common-correct-cuts.md)
- [59 · 唯一高度、两种见证的互斥与带谓词的共尾图](59-unique-label-heights.md)
- [60 · 在整个第二临界像以下预测谓词](60-predict-unary-classes.md)
- [61 · 按标签取首次失败，第二图的来源就有唯一标签](61-ordered-targets.md)
- [62 · 最小无界反复高度的有限来源，以及一个正确奇异切点](62-first-repeated-height.md)
- [63 · 冻结正确奇异高度以下的整个嵌入](63-frozen-singular-restriction.md)
- [64 · 按第一张图的域计数](64-counting-source-heights.md)
- [65 · 正确切点之间的有限近似给出不可提升的共尾图](65-tree-of-approximations.md)
- [66 · 同时指定任意着色的平方根拉回](66-simultaneous-root-pullback.md)
