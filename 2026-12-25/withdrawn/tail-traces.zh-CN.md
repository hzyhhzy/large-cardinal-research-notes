# 同一高图的尾项如何读取它自己的种子

> [!CAUTION]
> **Withdrawn.** The use of left distributivity is invalid. [Counterexample and affected notes](README.md).

> **已发现错误，停用本稿。** 第 1 节特殊化把 $(R\cdot A)\cdot R$ 和 $(R\cdot A)\cdot(R\cdot A)$ 混同。因而第 2 节以后读取种子不成立。 令 $R=a\cdot a$、$T=R\cdot a$，左分配只给 $T\cdot T=R\cdot R$。八元 Laver 表取 $a=1$，则 $T\cdot R=3\mathbin{*}2=8$，而 $R\cdot R=2\mathbin{*}2=4$。

这是[同时提升](../programs/simultaneous-lifts.zh-CN.md)以外的一条限制。以下按通常集合图解释应用，$A\cdot B$ 是将 $B$ 的有界截段沿 $A$ 作像再取并。只讨论应用定义所需的充分大共同极限域。可把域取为 $V_\lambda$，其中 $\lambda$ 在每个较低序数之上都还留有 $\omega\cdot 2$ 的余量。为避免集合论片段问题，初始图是整个域的初等自图，应用后的图至少在每个秩段之间初等。所用所有作用只需此后一性质。

## 1. 一个不动点包含式

记 $R_0=R$，$R_{n+1}=R_n\cdot R_n$。若 $B\cdot R=R\cdot R$，则

$$
\operatorname{Fix}(B)\subseteq \operatorname{Fix}(R).
$$

这里不动点只取域内序数。事实上由左分配律，$B\cdot R_n=R_{n+1}$ 对所有 $n$ 成立。若 $B(x)=x$ 且 $R(x)>x$，则 $R_{n+1}(x)=B(R_n(x))>x$ 对每个 $n$ 依次成立。这违反单图应用尾项在任意给定序数上最终不动的结论。该结论也可由[有限标记法](../main/85-unselected-tails.zh-CN.md)得到，允许把任意多次连续应用打包。该包含式由主线给出。

特别地，若 $R=A\cdot A$，则 $B=R\cdot A$ 满足

$$
B\cdot R=(R\cdot A)\cdot(R\cdot A)=R\cdot(A\cdot A)=R\cdot R.
$$

## 2. 读取种子以及相同的低处作用

令 $e$ 为高初等自图，$h$ 为域内极限高度，$e[V_h]\subseteq V_h$，$h<L=e(h)$。要求 $h,L$ 有附件计算所需的秩余量，并令

$$
Q_0=e,\qquad Q_{m+1}=Q_m\cdot Q_m=e\cdot Q_m.
$$

令 $m>0$，假定 $Q_m(h)=h$。对 $\beta<L$ 定义

$$
D_\beta=\{A\subseteq h:\beta\in e(A)\}.
$$

**读取引理。** 如果 $Q_m(\beta)=\beta$，则 $Q_m(D_\beta)=D_\beta$。

令 $S_i=\operatorname{Fix}(Q_i)\cap h$。由于 $e$ 在 $h$ 以下共尾，$e(Q_{m-1}\restriction V_h)=Q_m\restriction V_L$，因而

$$
S_{m-1}\in D_\beta.
$$

第 1 节取 $A=Q_{m-1}$，$R=Q_m$，得到

$$
Q_m(S_{m-1})\subseteq S_m.
$$

从而 $S_m\in Q_m(D_\beta)$。任一 $X\subseteq h$ 与 $Q_m(X)$ 在 $S_m$ 上相同，因此

$$
X\in D_\beta\ \Longleftrightarrow\
 Q_m(X)\in Q_m(D_\beta)\ \Longleftrightarrow\
 X\in Q_m(D_\beta).
$$

若另一高图 $d$ 在 $V_h$ 上与 $e$ 相同，且其同序号尾项 $P_m$ 也固定 $h$，则同一 $D_\beta$ 也被 $P_m$ 固定。事实上 $P_i,Q_i$ 对 $V_h$ 的限制都相同，故上述 $S_i$ 也可用 $P_i$ 计算，证明原样适用。这里完全不需要 $P_m$ 固定 $\beta$。

对 $h$ 上的任何函数族 $\mathcal H\subseteq h^h$，若两张尾项都保持它，且商 $\mathcal H/D_\beta$ 良序，那么 $P_m,Q_m$ 在每个小于等于该商序型的序数上的取值相同。序型本身由同样的参数得到，因而均固定。更小的序数取一份代表函数即可，因为所有从 $h$ 到 $h$ 的函数都是可编码的 $V_h$ 子集。两图在这些子集上的作用相同，由有界截段取像再取并可知。对全体 $h^h$，良序性直接用 $[f]\mapsto e(f)(\beta)$ 证明。若 $h$ 对[第 93 篇的乘积](../main/93-product-rank.zh-CN.md)封闭，也适用于其变宽乘积。

## 3. 轨迹与最小临界点

假定 $\delta<h$ 是两图固定的序数，$\operatorname{crit}(e)=b<\delta$，$h$ 对乘积封闭，$L$ 高于 $\Theta(P_h)$ 及相关计算的秩界。这里 $P_h$ 指第 93 篇的变宽乘积。令

$$
\beta_0=h,\qquad \beta_{i+1}=R_h(D_{\beta_i}).
$$

于是 $Q_m$ 固定全部 $\beta_i,D_{\beta_i}$。由第 2 节从 $\beta_0$ 归纳，每次在该图固定 $h,D_{\beta_i}$ 后，商与商序型也被固定。整个乘积和全部可能商序型可以事先在 $L$ 以下算好。更一般地，初项可用任何被 $Q_m$ 固定的 $\beta_0<L$。

回到 $\beta_0=h$。令 $Z$ 收集所有从 $V_h$ 到 $V_h$、逐段初等、固定 $\delta$、临界点小于 $\delta$ 的图 $t$，另要求

$$
\operatorname{Fix}(t)\cap h\in D_{\beta_i}\quad(i<\omega).
$$

可以附加原图 $e$ 逐个固定的有限个低序数标记。第 2 节证明 $t=Q_{m-1}\restriction V_h$ 属于 $Z$，所以 $c=\min\{\operatorname{crit}(t):t\in Z\}$ 有定义，并满足

$$
\boxed{\quad b\le c\le e^{m-1}(b).\quad}
$$

为证下界，取临界点 $c$ 的 $t\in Z$，则 $v=e(t)$ 是 $V_L$ 上的逐段初等图，固定所有 $\beta_i$，特别固定 $h$。第 93 篇严格移动引理表明 $v$ 固定所有 $D_{\beta_i}$，因为固定其商序型。于是 $v$ 固定整个 $Z$ 及其最小临界点 $c$。但 $\operatorname{crit}(v)=e(c)$，所以若 $c<b$ 就矛盾。这里定义 $Z$ 只用 $h,\delta$ 和超滤列及额外标记，不用 $e$ 本身。

特别地，当 $Q_1(h)=h$ 时有 $c=b$。给任意 $m>0$ 使 $Q_m(h)=h$，若 $Q_{m-1}(h)>h$，还可以用 $Q_{m-1}$ 作为新的起始图，再按它的新种子定义轨迹。此时新最小值恰为 $e^{m-1}(b)$。

## 4. 仍存在的一步

两个共用低图的高度移动 $d,e$ 若满足 $h<k=d(h)<L=e(h)$，要接入[单点反证](../main/94-ordinal-tests.zh-CN.md)，实际需要的是从固定 $k$ 开始，并且在每一步从 $\beta$ 走到

$$
d(R_h(D_\beta)).
$$

第 2 节直接给出 $P_m,Q_m$ 固定 $R_h(D_\beta)$。但沿 $d$ 送往目标后，只能马上得到 $P_{m+1}$ 固定上式。这个序数可以远大于前面两图已知一致的商序号范围。

若选择同一张图的 $d=Q_m$ 且 $d(h)=h$，$Q_{m+1}\circ d=d\circ d$。这时每个满足 $Q_{m+1}(d(X))=d(X)$ 的参数都已有 $d(X)=X$。故仅由这批参数定义一个临界点最小值，不可能将其指定为 $\operatorname{crit}(d)$。第 3 节的等号本身并未给出矛盾。
