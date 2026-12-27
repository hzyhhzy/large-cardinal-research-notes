# 一对应用项能闭合整条测试轨迹，恰好差一个临界点

> [!CAUTION]
> **Withdrawn.** The use of left distributivity is invalid. [Counterexample and affected notes](README.md).

> **已发现错误，停用本稿。** 第 2 节对 $\operatorname{Fix}(R\cdot B)$ 的推理依赖错误的应用恒等式。其后得到的精确读出没有得到证明。 令 $R=a\cdot a$、$T=R\cdot a$，左分配只给 $T\cdot T=R\cdot R$。八元 Laver 表取 $a=1$，则 $T\cdot R=3\mathbin{*}2=8$，而 $R\cdot R=2\mathbin{*}2=4$。

在 ZF 中，令 $A:V_\lambda\to V_\lambda$ 为初等自嵌入，$A(\delta)=\delta$，$\kappa_0=\operatorname{crit}(A)<\delta$。在以下各有界截段之外，$\lambda$ 留有充分余量。应用记作 $X\cdot Y$，由各有界截段取像再取并。只要每个所用高度以上留有 $\omega\cdot 2$ 余量，各有限应用项都是逐段初等的。设

$$
Q_0=A,\qquad Q_{i+1}=Q_i\cdot Q_i=A\cdot Q_i,\qquad
\kappa_i=\operatorname{crit}(Q_i)=A^i(\kappa_0).
$$

选一个对[第 93 篇乘积](../main/93-product-rank.zh-CN.md)封闭的极限高度 $h>\delta$，要求

$$
A[h]\subseteq h<A(h).
$$

第一项指 $A$ 在 $h$ 以下的序数像都低于 $h$。例如，[第一处无界外移](../programs/simultaneous-lifts.zh-CN.md)有此性质。所有 $Q_i$ 都把 $V_h$ 映入自身。由 $Q_i\circ Q_i=Q_{i+1}\circ Q_i$ 和 $Q_i[h]$ 在 $h$ 中共尾归纳即可。

## 1. 两个高度和两个临界点

按[尾项最终不动](../main/85-unselected-tails.zh-CN.md)，存在最小 $m\ge1$ 使 $Q_m(h)=h$。写

$$
B=Q_{m-1},\qquad R=Q_m=B\cdot B,\qquad
d=A,\qquad e=R\cdot A,\qquad k=A(h),\qquad L=e(h).
$$

有 $R\circ A=A\circ B$。由 $R(h)=h$，

$$
L=R(k)=A(B(h))>k.
$$

同样，

$$
e\restriction V_{\kappa_{m-1}}=d\restriction V_{\kappa_{m-1}},\qquad
d(\kappa_{m-1})=\kappa_m,\qquad e(\kappa_{m-1})=\kappa_{m+1}.
$$

前一式用 $e\circ R=R\circ A$ 且 $R$ 在 $V_{\kappa_m}$ 上恒等。后两个式子表明，$d,e$ 第一次出现分歧恰在 $\kappa_{m-1}$。

## 2. 读取所有需要的超滤

有

$$
\operatorname{Fix}(R\cdot B)=\operatorname{Fix}(B)\subseteq\operatorname{Fix}(R)
$$

（只谈序数）。确实 $(R\cdot B)\cdot R=R\cdot R$，所以按[读取引理第 1 节](tail-traces.zh-CN.md)，$R\cdot B$ 的每个不动点都被 $R$ 固定。再用 $(R\cdot B)\circ R=R\circ B$ 即得它也被 $B$ 固定。反向是直接的。后面用 $S_B,S_R$ 表示在 $h$ 以内的两个不动点集。

对 $\beta<L$ 取

$$
D_\beta=\{X\subseteq h:\beta\in e(X)\}.
$$

若 $x$ 使 $R(x)=x$ 且 $\beta=A(x)<L$，则

$$
S_B\in D_\beta,\qquad R(D_\beta)=D_\beta.
$$

为证第一项，注意 $R(S_B)=S_B$，因为 $R(h)=h$ 且 $R\cdot B$ 与 $B$ 的不动点集相同。于是

$$
e(S_B)=e(R(S_B))=R(A(S_B))=R(\operatorname{Fix}(R)\cap k).
$$

这里用 $A\cdot B=R$。最后结果是 $\operatorname{Fix}(Q_{m+1})\cap L$，而 $Q_{m+1}(A(x))=A(R(x))=A(x)$。为证第二项，先由 $R(S_B)=S_B\subseteq S_R$ 见 $S_R\in R(D_\beta)$。每个 $X\subseteq h$ 在 $S_R$ 上与 $R(X)$ 一致，从而 $X\in D_\beta\iff R(X)\in R(D_\beta)\iff X\in R(D_\beta)$。

## 3. 无须额外参数就能读出的临界点

令 $r_h(D)=\operatorname{otp}(P_h/D)$，只在商为良序时使用。设

$$
\beta_0=k,\qquad D_i=D_{\beta_i},\qquad
F_i=r_h(D_i),\qquad \beta_{i+1}=A(F_i).
$$

这里 $D_i$ 用自然数下标时简记对应轨迹上的 $D_{\beta_i}$，下文只按此义使用。此轨迹各项都有定义。各商都由 $[g]\mapsto e(g)(\beta_i)$ 嵌入序数，且 $F_i<\theta_h<B(h)$，因 $B(h)>h$ 也对乘积封闭。因此 $A(F_i)<L$。从 $R(h)=h$ 起，第 2 节逐项给出

$$
S_B\in D_i,\qquad R(D_i)=D_i,\qquad R(F_i)=F_i
\qquad(i<\omega).
$$

令 $Z$ 由所有从 $V_h$ 到自身、逐段初等、固定 $\delta$、临界点小于 $\delta$、且 $\operatorname{Fix}(t)\cap h\in D_i$ 对所有 $i$ 成立的 $t$ 组成。则

$$
\boxed{\quad \min\{\operatorname{crit}(t):t\in Z\}=\kappa_{m-1}.\quad}
$$

上界直接由 $B\restriction V_h$ 给出。若最小值为 $c<\kappa_{m-1}$，取一张达到它的 $t$。则 $p=e(t)$ 在 $V_L$ 上逐段初等，临界点是 $e(c)$，并且 $p(\beta_i)=\beta_i$ 对所有 $i$ 成立。特别地 $p(k)=k$，所有 $A(D_i)$ 的乘积秩 $A(F_i)=\beta_{i+1}$ 也被固定。因此按[乘积秩严格移动](../main/93-product-rank.zh-CN.md)，每个 $A(D_i)$ 被 $p$ 固定。$p$ 就固定了从 $k,\delta$ 和这列超滤得到的最小值 $A(c)$。所有这些计算在 $V_L$ 内正确，因 $L$ 对乘积封闭且 $k<L$。然而 $A(c)=e(c)$ 正是 $p$ 的临界点，矛盾。

允许另加 $A$ 固定的有限个低于 $h$ 的序数标记，因为 $B$ 也固定它们。

## 4. 这说明何处仍有缺口

以上不动点轨迹完全符合[第 94 篇](../main/94-ordinal-tests.zh-CN.md)最后环节所需的交替形式。区别是这里仅要求通过实际的 $D_i$，因而把整列超滤而非整列秩写进最小值定义。双图 $d,e$ 本身在这个最小临界点的像不同。若 $m>1$，甚至 $d,e$ 的临界点和最初的若干关键像全部一致，仍然在所需的点上首次分叉。故想用这样的应用词直接取代两张具有相同完整低处限制的图，会恰好停在这个障碍。
