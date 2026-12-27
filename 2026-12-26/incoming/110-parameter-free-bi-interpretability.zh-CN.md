# 110　仅由低临界点无界就有参数自由的一阶双解释

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这是对[108](108-the-canonical-arrows-and-their-unbounded-direct-limit.zh-CN.md)、[109](109-all-self-embeddings-lift-uniquely.zh-CN.md) 的加强和简化。现在只要求 d 封闭，且存在封闭 $D>d$ 和一批 $q:V_D\prec V_D$ 固定 d，临界点低于 d 且在 d 中无界。不需要 d 以下的任意跳族。

记

$$
       \Omega_d=\sup_{\beta<d}(d^+)^{L(V_\beta)},\qquad
       \mathcal H_d=V_{\Omega_d}\cap\bigcup_{\beta<d}L(V_\beta).
$$

**定理。** 纯成员结构 $V_d$ 与 $\mathcal H_d$ 有参数自由的一阶双解释。两边的公式都不需要把 d 作为外加参数，也不需要指定哪张 q。尤其[109 式 (1)](109-all-self-embeddings-lift-uniquely.zh-CN.md) 的结论已在本篇假设下成立。

## 一　明确规定一类低码

取 $s\in V_d$。允许两种形式。

* 常值码，数据只有一个对象 x，求值恒为 x。
* 关系码，数据包括起始有限下标 $S_0$、一个指定标签 $x_0$，以及在各有限下标类型上给定的标签集、相等和成员比较表。对长度 t，只取 $S_0\subseteq T\subset t$ 的有限 T。T 的类型由其大小以及 $S_0$ 在 T 中的位置组成。T 处允许的标签集由表给出。若比较两个带标签的表示，则用两边各自在并集中的有限位置及各自标签查询表。

第二种可直接使用[104 第一节](104-a-low-diagram-and-absoluteness-for-relative-constructibility.zh-CN.md) 的转移表，把比较改为先转到并集处再比较即可。只需要可数多个有限类型，每类的全部实际标签和比较表都在低参数里。形式语法可用固定的有序对、自然数和有限序数函数编码。

在长度 t，合法指指定的表示确实存在，相等为等价关系，成员关系与它相容，且商关系良基外延。也可等价地要求存在一个以所有表示为域的函数，按照成员关系满足传递坍缩方程，且恰好把等价的表示送到同一个值。写 $\operatorname{val}_t(s)$ 为指定表示的坍缩值。对给定的 s 和 t，若某个传递 ZF 模型含这两个参数，则集合关系在该模型与外部完全相同。合法时坍缩也相同。若内部断言合法，内部计算出的坍缩在外部仍是证书。因此合法性本身及各个值间的相等和成员判断均绝对。

在长度 d，所有合法低码的值恰好组成 $\mathcal H_d$。覆盖来自 104、[105](105-the-canonical-union-and-its-ordinal-height.zh-CN.md)。反向取 $\beta<d$ 足够大，令 $L(V_\beta)$ 含 s 和各标签集。于其中取上述坍缩。对给定有限下标，可由这些标签获得的所有秩组成一个序型小于 d 的集合，因为标签集的秩严格低于 d。只须给一个有限下标和一个低于 d 的序数就能列出所有实际出现的秩，理由同 108 第二节。于是整个传递坍缩所见的序数秩低于 $(d^+)^{L(V_\beta)}$，指定值属于 $\mathcal H_d$。同一界也保证整个表示域、比较关系和坍缩图均属于 $\mathcal H_d$，必要时再把 $\beta$ 取大一点。

## 二　末端判断等于所有充分大基数处的判断

这是关键。给定有限个码 $s_1,\ldots,s_n$，选择一张 q，临界点超过它们的秩。按[96](96-finite-support-for-all-ordinal-lengths.zh-CN.md) 在 $V_D$ 起算到长度 d，使用 $c_\xi,i_{\xi\eta},N_\xi$ 等记号。全部所选低参数都在每个 $N_\xi$ 中，且被所有阶段间的映射逐点保留。令 $\delta=\sup_{j<\omega}c_j<d$。

对任意外部基数 $\delta<b\le d$，

$$
                              c_b=b .
\tag{1}
$$

证明时先对每个 $\xi<b$ 估计 $c_\xi$。它由空下标表示，标签为 $c_0$。每个严格较小的序数均可用一个 $\xi$ 的有限子集及一个严格低于某个 $c_j$ 的序数作标签表示，其中 j 为该有限子集的大小。故

$$
                 |c_\xi|\le\max(\delta,|\xi|)<b.
$$

用良序取最小代表即可，不需要选择。由临界点序列在极限处的连续性及严格递增，得 (1)。特别地这里不用额外假设 b 正则或封闭。

于是 $i_{b,d}:N_b\prec N_d$ 把 b 送到 d，并固定所有 $s_j$。在 $N_b$ 中把第一节的检验用于 $(s_j,b)$，在 $N_d$ 中用于 $(s_j,d)$。由初等性及第一节的绝对性，实际检验结果相同。这包括任一码是否合法，以及合法码的两个值是否相等或具有成员关系。这里不需要比较在两处重新选出的不同低表。

## 三　双解释

在 $V_d$ 内取所有 s，定义

$$
    \operatorname{Good}(s)\quad\Longleftrightarrow\quad
      \text{对所有充分大的基数 b，s 在长度 b 处合法。}
$$

同样定义 $\operatorname{Eq}(s,t)$ 和 $\operatorname{Mem}(s,t)$，只在合法码上使用。以上都是 $V_d$ 中参数自由的一阶公式。计算只涉及一个集合长度 b 的码域和坍缩，所以可在 $V_d$ 内完成。基数在 d 下无界，并且 $V_d$ 对这些基数的判断正确。第二节表明这三个谓词精确给出 d 处的外部结果。由第一节，

$$
       (\operatorname{Good}/\operatorname{Eq},\operatorname{Mem})
                                \cong(\mathcal H_d,\in).
\tag{2}
$$

反向在 $\mathcal H_d$ 内取最大基数，它由[107 第二节](107-coherent-local-self-embeddings-and-a-sharp-separation-obstruction.zh-CN.md) 恰是 d。以传递闭包及其秩证书定义秩低于它的对象，便得到整个 $V_d$。这也是参数自由解释。

再看两个复合。回到 $V_d$ 时，$x\mapsto$ x 的常值码给出可定义同构。回到 $\mathcal H_d$ 时，直接用 $\operatorname{val}_d(s)$ 给出可定义同构。这里 d 已由最大基数的定义唯一取出。第一节确认所需的实际坍缩图在 $\mathcal H_d$ 中。对其码域、全体有限下标和标签以及坍缩方程的核对都可在现有集合上作有界检验。因此不需在 $\mathcal H_d$ 内假定全分离或全替换。这就完成双解释。

## 四　不同高度间同样成立

若 b、c 都满足本篇各自的低图条件，则存在自然的逐一对应

$$
       \operatorname{Elem}(V_b,V_c)
                   \ \longleftrightarrow\
       \operatorname{Elem}(\mathcal H_b,\mathcal H_c).
$$

对 $r:V_b\prec V_c$，延长公式为

$$
                     r^\uparrow(\operatorname{val}_b(s))
                                        =\operatorname{val}_c(r(s)).
$$

反向只需限制，两个复合同构保证互逆。普通复合及恒等图均保留。不同高度的箭头把最大基数 b 送到 c。

若 $V_d$ 是一条较低 $V_b$ 的初等包含链的并，且所有涉及的高度都满足本篇假设，则 (2) 与初等直接极限相容。每个低码早已出现在某层，两个码的所有判断从一个共同层起就不变。因此 $\mathcal H_d$ 是相应 $\mathcal H_b$ 的初等直接极限。这给出 108 的另一证明。原来的高度假设中，$r:V_d\prec V_d$ 有临界点 b 且 $r(b)=c$，恰使 $V_b\prec V_c$ 为逐点包含。

最后，两个结构均传递，双解释并不表示它们同构。$\mathcal H_d$ 的高度更高，且按 107 已经不满足 $\Sigma_1$ 分离。
