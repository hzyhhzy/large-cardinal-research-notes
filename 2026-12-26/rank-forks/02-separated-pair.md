# 02　同迹的两张图与首个分歧

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

以下在 ZF 中假设 $\delta$ 是 rank Berkeley。延用[01](01-od-coding.md)的 $b,B,X,\theta,\pi,C$。这里只需要[旧稿 105](../../2026-12-25/main/105-exact-od-cut.zh-CN.md)的首次分歧部分，可以将[旧的像集交法](../../2026-12-25/programs/first-uncoded.zh-CN.md)与[旧稿 106 的上像最小化](../../2026-12-25/Rank-Berkeley-Mahlo.md)直接组合。像集交法原稿的任意集合参数依赖普通 Berkeley，这里只点名有限个序数及 OD 对象。无须先取首个无界外移点 $h$。

## 1　结论

对任意给定的 $\xi<\theta$、域高下界和有限多个 OD 对象，存在足够高的两张秩段初等自嵌入 $d,e$，临界点低于 $\delta$，同时固定给定对象及 $b,\delta,\theta,\pi,C$，满足

$$
\max(b,\xi)<\kappa=d(\kappa)<L=e(\kappa)<\theta,\qquad
 d\restriction B=e\restriction B,\qquad
 d\restriction\kappa=e\restriction\kappa .
$$

其中 $\kappa,L$ 在外界正则。此外

$$
 d[\theta]\cap e[\theta]=d[\kappa]=e[\kappa],\qquad
 U=\{Y\subseteq\kappa:\kappa\in e(Y)\}
$$

是前一等式以及后一超滤的记号。$U$ 延伸 club 滤子、弱正规、可数完备并集中在正则基数上。给定 $\xi$ 时只须点名它，故可令 $\kappa$ 在 $\theta$ 中任意高。

## 2　像集不可能由低限制唯一决定

没有 OD 的 $X$ 上部分函数共尾映入 $\theta$。否则令 $g$ 为一张这样的函数，用 $(x,y)\mapsto\pi_{g(x)}(y)$ 就得到 $\theta$ 的部分满射。这里 $\theta$ 是极限且大于 $b$，因为加一个值可由额外标签实现，$X$ 也可用单点集编码 $b$。同一结论允许有限多个 $X$ 参数，理由见 [01 §1](01-od-coding.md)。尤其 $\theta$ 没有 OD 的可数共尾列。

取足够高的任意固定极限高度 $T$，令 $A$ 为 $V_T$ 的初等自嵌入中固定给定有限序数表及 $\theta,b,\delta,\pi$、临界点低于 $\delta$ 者。所有参数可在 $A$ 的定义中直接作为 OD 对象给定。有限标记保证可以从更高处限制得到成员。每个 $j\in A$ 的 $j[\theta]$ 在 $\theta$ 中无界，且对严格递增的 $\omega$ 列在 $\theta$ 内的极限封闭。取列的原像时各项至多为原项，因而有界，使用 $j$ 在共尾性 $\omega$ 处连续即可。

若 $j\restriction B$ 唯一决定 $j[\theta]$，则全部这些像集由 $X$ 上一张 OD 部分函数枚举，输入就是限制图。设 $D$ 为全部这些像集的交。给定 $\gamma<\theta$，从 $\gamma$ 出发，每次取各像集中严格超过当前值的最小点，再取这些最小点的上确界。每一步严格低于 $\theta$，由上一段的共尾性限制得出。整条 $\omega$ 列 OD，故其上确界也低于 $\theta$，且在每个像集中。这样 $D$ 无界。又 $D$ 是 OD，若序型小于 $\theta$，把相应 $\pi$ 与递增枚举复合就得到禁止的共尾映射。因此 $\operatorname{otp}(D)=\theta$。

取更高自嵌入 $j$ 固定 $T,D$ 和原先标记，其限制属于 $A$。于是 $D\subseteq j[\theta]$ 且 $j(D)=D$，从而 $j[D]=D$。良序集的递增自同构是恒等，且 $j$ 固定 $D$ 的递增枚举，故逐点固定 $\theta$ 以下的序数，矛盾。

所以在这样的同一域高 $T$，总有两图在 $B$ 上相同且某个 $x<\theta$ 的像不同。

## 3　最小化并核验域高

将所有要求固定的 OD 对象化为有限序数表 $p$，包括各自某个定义所在的秩段高度、序数参数及编码所需的标记，另加入 $\delta,b,\theta,\xi$。取比全部这些序数、指定域高下界和 $\theta$ 都大的序数 $H$，将 $H$ 也加入。要求以下各图固定 $p$ 的每项。令

$$
 G(y)=H+\omega^2\cdot(y+1).
$$

在满足

$$
 x\le d(x)=\kappa<e(x)=L<\theta,\qquad
 d\restriction B=e\restriction B,\qquad
 \sigma\ge G(\kappa),\quad\tau\ge G(L)
$$

的候选中取最小 $L$，其中 $\sigma,\tau$ 是两域高度，两临界点都低于 $\delta$。第 2 节取 $T>G(\theta)$ 即给候选。两图也在 $X$ 上同作用，见 [01 §2](01-od-coding.md)。由于它们固定 $\pi_\xi$，在 $\xi$ 以下已经同作用。因此 $x>\max(\xi,b)$。

若 $x<\kappa$，令 $t$ 为固定 $p,x$ 各项的 $V_{G(x)}$ 初等自嵌入，选择临界点 $c<\delta$ 最小者。存在性由有限标记。$G(x)+\omega\cdot3<G(\kappa)$，故两个域都正确计算最小值，包括全部映射及满足性检验。设 $q=d(t),r=e(t)$，则为 $V_{G(\kappa)},V_{G(L)}$ 的初等自嵌入，分别固定 $\kappa,L$，临界点相同，均为 $d(c)=e(c)$。它们在 $B$ 上相同，因为 $t\restriction V_\gamma\in B$ 对 $\gamma<b$ 成立，沿两图取像并取并即可。

若 $r$ 固定 $\kappa$，则在 $V_{G(L)}$ 中它固定 $G(\kappa)$ 处相应的最小临界点，即 $d(c)$，矛盾。这里目标也有秩余量。低域虽原先只要求 $\sigma\ge G(\kappa)$，但因 $x<\kappa$，沿 $d$ 转移 $G(x)+\omega\cdot3$ 的存在，就知它其实也正确计算 $G(\kappa)$ 处的最小值。于是 $\kappa<r(\kappa)<L$，而 $q(\kappa)=\kappa$，两新图给出更小上像，矛盾。

所以 $x=\kappa$。若两图在某个 $i<\kappa$ 分歧，各自的像都低于原来的对应像，余量满足。必要时交换两图，仍得更小上像，矛盾。$\kappa$ 不是后继，否则其前驱已经分歧。若 $\alpha=\operatorname{cf}(\kappa)<\kappa$，则 $d(\alpha)=e(\alpha)=\alpha$，一条 $\alpha$ 长共尾列沿 $e$ 取像后，原列值的逐项像必须共尾于 $L$，但全小于 $\kappa$。故 $\kappa$ 正则，$L$ 也正则。

## 4　共同像的精确形状及弱正规性

若 $d(i)=e(i')$ 且 $i,i'<\theta$，则

$$
 d[i]=\pi_{d(i)}[d[X]]=\pi_{e(i')}[e[X]]=e[i'].
$$

逐点像的序型给出 $i=i'$，再用其递增枚举知两图同作用于此前所有位置，故 $i<\kappa$。这证明第 1 节的共同像等式。也给出 $\operatorname{cf}^V(\theta)=\omega$。否则从 $\kappa$ 起迭代 $\alpha\mapsto\max(d(\alpha),e(\alpha))+1$ 再取可数上确界，就有两图的共同不动点落在 $[\kappa,\theta)$。

若 $D\subseteq\kappa$ 为 club，则 $e[D]\subseteq\kappa$ 共尾，故 $\kappa\in e(D)$。正则点集属于 $U$，因为 $\kappa$ 在目标中正则。可数完备性由 $e$ 逐点固定 $\omega$ 得出。若 $f:\kappa\to\kappa$ 在 $U$ 大集上回归，则 $e(f)(\kappa)<\kappa$，取 $i<\kappa$ 使 $e(f)(\kappa)<e(i)$ 即知 $f<i$ 在 $U$ 大集上成立。这是此处的弱正规性，不蕴含已经得到 $\kappa$ 完备。
