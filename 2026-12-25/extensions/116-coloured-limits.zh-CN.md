# 116　每个着色自己产生一个内模型，全部保色注入同时提升

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这一篇将[115](115-arbitrary-colours.zh-CN.md)的低处图提升至整个高度 $\Lambda$。代价是不同的着色一般要用不同的传递模型。保图对的假设同前，不要求任何选择原理。

## 1　有颜色的迭代

对 $X:\omega\to\omega$，置

$$
U_n^X=L_{X(0)}\circ\cdots\circ L_{X(n-1)},\qquad
S_n^X=U_n^X\cdot L_{X(n)} .
$$

其中 $L_a=q^a\cdot p$，$U_0^X=\mathrm{id}$。这些图在整个 $V=V_\Lambda$ 上使用。$S_n^X$ 临界点为 $h_n$，$S_n^X\circ U_n^X=U_{n+1}^X$。作直极限

$$
V\xrightarrow{S_0^X}V\xrightarrow{S_1^X}V\xrightarrow{S_2^X}\cdots
\ \longrightarrow\ M_X .
$$

每一步的自图谓词取 $U_n^X\cdot q$，沿着箭头保持这一谓词。所有相关初等性都可以在任意高的共同固定秩段上用集合图来检验。对于普通集合论公式，保留有限多个参数直接沿各图搬运即可。

## 2　良基性证明

先取任意高的 $\Gamma<\Lambda$，为 $q,p$ 共同固定的极限高度，且高于 $\theta$。这种 $\Gamma$ 可用交替增大界并取可数上确界得到。所有 $L_a$、$U_n^X$、$S_n^X$ 都固定 $\Gamma$。先只迭代 $V_\Gamma$，把生成元低处图的序列

$$
A=(L_a\restriction V_\Gamma:a<\omega)
$$

看作 $V$ 中的集合。有限应用由低截段计算，所用全部箭头可由 $A$ 和实数 $X$ 唯一生成。对第 $n$ 个阶段起的尾系统，生成元序列恰是 $U_n^X(A)$，颜色是 $X$ 从第 $n$ 项起的尾串。这个结论直接由

$$
(U_n^X\cdot L_a)\circ U_n^X=U_n^X\circ L_a
$$

以及应用与普通复合相容得到。

若有任一着色的直极限不良基，其序数直极限也不良基，因为集合的秩在各步初等图下搬运。每个直极限序数的等价类都小于某个起始序数的像，这是由于各有限复合在 $\Gamma$ 共尾。于是有最小 $\beta<\Gamma$，使得对某个实数 $X$，初始 $\beta$ 的极限像以下存在没有最小元的非空集合。这里在 $V$ 中对一个序数及以 $A$ 为参的性质作最小化，所有候选实数都包括在内。

取见证 $X$ 和没有最小元的集合，从这集合任取一项。它由某个有限阶段 $n$ 的 $\gamma$ 表示，且

$$
\gamma<U_n^X(\beta).
$$

原无最小元集合在这一项以下仍无最小元。在第 $n$ 阶段起的尾系统中，$\gamma$ 因此也是一个可用的坏起始序数。可是把 $\beta$ 的最小性沿 $U_n^X$ 搬运，$U_n^X(\beta)$ 恰是对于生成元 $U_n^X(A)$、对所有可能实数着色合在一起的最小坏起始序数。矛盾。

这一步只取了无最小元集合中的一个成员，不假定能从任意不良基关系中取出实际的下降列。对照 [Schlutzenberg，Reinhardt cardinals and iterates of V，Lemma 3.3](https://arxiv.org/pdf/2002.01215#page=6)，这里在起点对所有颜色列一同最小化，容许每一步使用不同的生成元。

在整个高度 $\Lambda$ 的直极限中，每个指定元素及其以下全部元素，都可落在某个如此算出的 $V_\Gamma$ 直极限中。因为一旦代表的秩低于共同固定的 $\Gamma$，以后任何更低的代表也保持在这个界以下。故全体良基。直极限外延，取传递塌缩得 $M_X$。每个低段的序数像由 $\omega\times\Gamma$ 的子集部分满射覆盖，故低于 $\Lambda$。又初始箭头在序数上不降。因此 $M_X$ 是 $V_\Lambda$ 的同高传递内模型。

## 3　低处的全部集合保持

记直极限箭头为 $j_n^X:V\to M_X$。因为从第 $n$ 个阶段起箭头均在 $V_{h_n}$ 上逐点恒等，所以 $j_n^X$ 也如此，并且 $j_n^X(h_n)=\theta$。后一个等式源于各后续阶段把 $h_n$ 送至相应的 $h_m$，而其下每个代表从那一阶段起都固定。由此

$$
V_\theta^{M_X}=V_\theta,\qquad j_0^X(h)=\theta,\qquad
M_X\models\text{“$\theta$ 封闭”}.
$$

外部的 $\theta$ 却可数共尾。

在 $M_X$ 中有

$$
j_0^X(q\restriction V_h)=R^X .
$$

这是因为在第 $n$ 个阶段该图已成为 $U_n^X\cdot q$ 在 $V_{h_n}$ 上的限制。更高处，$M_X$ 带有从同一组箭头诱导的整个高度上的自图谓词 $\widehat R^X$，延长 $R^X$。例如固定共同的 $\Gamma$，用 $j_0^X(q\restriction V_\Gamma)$ 定义到 $j_0^X(\Gamma)$ 为止的图，再令 $\Gamma$ 任意大。这些限制相容。由直极限公式得到

$$
j_0^X:(V_\Lambda,\in,q)\longrightarrow(M_X,\in,\widehat R^X)
$$

初等，$\widehat R^X$ 是 $M_X$ 的初等自图。对带谓词搬运的一个细节，可在 $V_\Lambda$ 中取反射到 $V_\Gamma$ 的共同高度，并让 $p,q$ 都固定 $\Gamma$。对每个固定公式，封闭性保证可按确定的反射界取这样的高度。也可在整个高度的直极限上直接用各步图对低谓词截段的搬运来定义谓词，并逐式归纳。

## 4　所有保色箭头

取保色递增注入 $\phi:(\omega,X)\to(\omega,Y)$。给定 $n,m$ 满足 $\phi[n]\subseteq m$，用[115 第三节](115-arbitrary-colours.zh-CN.md)的有限插入公式，把长 $n$ 的前缀按 $\phi$ 插入长 $m$ 的前缀。记在整个 $V$ 上所得复合为 $G_{n,m}$。对第 $n$ 阶段出现的 $a$ 定义

$$
\widehat G_\phi^{X,Y}(j_n^X(a))=j_m^Y(G_{n,m}(a)).
$$

定义与 $m$ 及代表的选择无关。事实上处理一段更长的前缀时，先在源加上后缀再插入，或先插入再在目标加上后缀，都是同一个保色箭头的有限分解，由第 115 篇的交换式严格相等。

这就给出

$$
\widehat G_\phi^{X,Y}:(M_X,\in,\widehat R^X)\longrightarrow
(M_Y,\in,\widehat R^Y)
$$

初等，且 $\widehat G_\phi^{X,Y}\circ j_0^X=j_0^Y$，两箭头的普通复合严格对应注入复合。每张图把 $\theta$ 送至 $\theta$，其在共同 $V_\theta$ 上的限制正是第 115 篇的 $G_\phi^{X,Y}$。

至此已在各自不同的传递模型中得到全高初等图。若忽略模型的区别，把它们全当作同一个 $V_\Lambda$ 的真自图，就会丢失限制的实质。
