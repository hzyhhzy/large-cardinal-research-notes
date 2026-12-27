# 26　有限乘积的有向极限是良基的，但丢掉了哪些集合

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇在 ZF 中把[第 44 篇](../main/44-local-products.zh-CN.md)的极限扩到整个集合结构。所得目标是同高的传递模型，**不是**完整秩段。它漏掉移动下标集的每个无限子集，还会把通过检验的测度送到另一个测度，与原测度的外部限制在一个明确的集合上给出相反答案。

## 26.1　抽象条件

取封闭高度 $\theta$，$I\subseteq\lambda<\theta$。给一族两两交换的初等自图

$$
J_i:V_\theta\longrightarrow V_\theta\qquad(i\in I),
$$

假设它们满足

$$
\operatorname{crit}(J_i)=i,\quad J_i(\lambda)=\lambda,
\quad J_i(j)=j\quad(i\ne j,\ i,j\in I).
$$

再要求每个序数 $a<\theta$ 的移动下标集

$$
\sigma(a)=\{i\in I:J_i(a)\ne a\}
$$

有限。只对序数作这项要求。第 44 篇以 $\theta=b_u$、$I=S\cap\lambda$ 和 $J_i=H_{i,i+1}$ 证明了这些性质。

对有限 $F\subseteq I$ 记 $J_F$ 为按任意次序作的复合。以 $I$ 的所有有限子集为指标，给每个指标一份 $V_\theta$，从 $F$ 到 $G\supseteq F$ 的过渡图为 $J_{G\setminus F}$。

## 26.2　良基性与同高性

用 $(F,x)$ 表示阶段 $F$ 里的 $x$。把两项搬到指标的并处，若在那里相等就视为等价，若在那里有成员关系就按同样方向连边。各过渡图初等且单射，这两项判定与再往后搬无关。任意有限个参数、任一一阶公式在商里的真值，正是把各参数搬到某个共同阶段后的真值。对公式归纳即可处理存在量词。若商中有见证，取它的一份代表并一起搬到更晚阶段。若某阶段有见证，取其等价类即可。没有在一列非空集合中同时选择对象。

给每项 $[F,x]$ 赋一个序数

$$
r([F,x])=J_{\sigma(\alpha)\setminus F}(\alpha),\qquad
\alpha=\operatorname{rank}(x).
$$

这是把 $x$ 搬到所有充分晚阶段后，其秩的固定值。因为多出的下标都固定原来的 $\alpha$，可先作用这些下标。若两项相等，在共同阶段后秩相同，故赋值良定义。若前项是后项的成员，取一个同时稳定两项秩的阶段，得前项赋值严格较小。因此商中的关系真正良基。由外延性作传递坍缩，得到传递集合 $M$ 和初等图

$$
g_F:V_\theta\longrightarrow M,\quad
g_F=g_GJ_{G\setminus F}\quad(F\subseteq G),\qquad
M=\bigcup_F g_F[V_\theta].
$$

外部秩不超过上面的赋值，所以 $M\subseteq V_\theta$。

商中的序数恰由各阶段的序数表示。把它们送到上述最终值，是到 $\theta$ 的保序单射，又是满射，因为 $a$ 在阶段 $F=\sigma(a)$ 以后的像就是它自己。因此

$$
\operatorname{Ord}\cap M=\theta,\qquad
g_F(a)=J_{\sigma(a)\setminus F}(a)\quad(a<\theta).
$$

特别地 $M\models\mathrm{ZF}$。记 $g=g_\varnothing$。它对序数的作用正是第 44 篇的极限，对任意有限元序数关系 $R$ 也有

$$
g(R)=\Phi(R).
$$

验证时把有待检验的有限个序数视为在已包含各自移动下标的阶段中的原样参数，把 $R$ 从空阶段搬过去。

## 26.3　遗漏的序数列

对任意 $i\in I\setminus F$，因为 $\sigma(i)=\{i\}$，有

$$
g_{F\cup\{i\}}(i)=i,\qquad i\notin g_F[V_\theta].
$$

后一项由 $g_F=g_{F\cup\{i\}}J_i$ 和 $i$ 不在 $J_i$ 的值域立刻得到。

于是 $M$ 中任何由它自己判为可数的序数集，与 $I$ 的交都有限。事实上，该集合为 $g_F(x)$，源模型也判定 $x$ 可数。取一条枚举，因 $g_F$ 固定每个自然数，$g_F(x)=g_F[x]$，它与 $I$ 相交只可能在 $F$ 内。因此

$$
\boxed{B\in M,\quad B\subseteq I\quad\Longrightarrow\quad B\text{ 有限}.}
$$

否则 $M$ 可按递增次序取 $B$ 的最早 $\omega$ 项。这里没有要求外部判定的所有可数集都在 $M$ 内仍可数。

甚至有更一般的界。若 $A=g_F(x)$，$x$ 是一个序数集，且 $x$ 为某个 $V_\rho$ 子集的满射像，则

$$
A\cap I\subseteq(\rho+1)\cup F.
$$

给定 $i>\rho$ 不在 $F$ 里，若 $i\in A$，则 $i\in J_i(x)$。但原满射的定义域被 $J_i$ 逐点固定，故 $J_i(x)=J_i[x]$，其中不含 $i$，矛盾。

这些遗漏不只发生在 $\lambda$ 级。若 $I$ 无界且 $\lambda$ 正则不可数，取 $I$ 的最早 $\omega$ 项，其集合秩低于 $\lambda$，已不在 $M$ 里。不能从全部序数都已出现，推出 $V_\lambda\subseteq M$。

## 26.4　内部测度与外部限制的明确差异

现设 $W$ 是 $\lambda$ 上的正规测度，$I\in W$，且所有 $J_i$ 都固定 $W$。在第 44 篇的场合，这就是通过检验的 $W=k_\lambda(U)$。设

$$
W^*=g(W).
$$

每个 $g_F(W)$ 都是这个同一对象。$M$ 认为 $W^*$ 是 $\lambda$ 上的正规测度，因 $g_F(\lambda)=\lambda$。但

$$
\boxed{W^*\ne W\cap M.}
$$

具体取 $X\subseteq\lambda$ 由下式逐点递归，$i\notin I$ 处填零，

$$
i\in X\quad\Longleftrightarrow\quad i\notin J_i(X\cap i)\qquad(i\in I).
$$

由 $\sigma(i)=\{i\}$ 及 $J_i(i)>i$，

$$
i\in g(X)\quad\Longleftrightarrow\quad i\in J_i(X)
\quad\Longleftrightarrow\quad i\in J_i(X\cap i).
$$

所以 $X$ 和 $g(X)$ 在 $I$ 上相反。于是

$$
g(X)\in W^*
\quad\Longleftrightarrow\quad X\in W
\quad\Longleftrightarrow\quad g(X)\notin W .
$$

而 $g(X)=\Phi(X)$ 正是 $M$ 中的集合。此处尚没有用到 $W\cap M$ 是否属于 $M$，它作为对 $M$ 中 $\lambda$ 子集的外部判断已经和 $W^*$ 不同。$I$ 本身不在 $M$，所以 $W$ 也不在 $M$。

## 26.5　在原来的吸收行情形，外部限制也在模型里面

设 $W_i=\{Y\subseteq i:i\in J_i(Y)\}$ 对 $i\in I$，其他下标填空，记整列为 $p$。再加一条

$$
J_i(W_j)=W_j\qquad(i<j,\ i,j\in I).
$$

这在第 44 篇的原情形成立。设 $U_0$ 为原行在公共临界点导出的测度。因 $J_j=H_{j,j+1}$，有 $W_j=k_j(U_0)$。而 $i+1<j$，所以 $J_i k_j=k_j$。计算全部使用有界秩，$p\in V_\theta$。

令 $D=\Sigma_W p$。对每个 $i\in I$，都有 $J_i(D)=D$。因为 $J_i(W)=W$，并且对 $j\in I$、$j>i$，有 $J_i(p)(j)=J_i(p(j))=W_j$，足以保证两列在 $W$ 下的求和相等。

对任意有限 $F\subseteq I$，对每个 $X\subseteq\lambda$ 都有

$$
g_F(X)\in W\quad\Longleftrightarrow\quad X\in D.
$$

这是因为在 $i\in I\setminus F$ 处，

$$
i\in g_F(X)\ \Longleftrightarrow\ i\in J_i(X)\
\Longleftrightarrow\ X\cap i\in W_i .
$$

每个 $M$ 中的 $\lambda$ 子集都可写为某个 $g_F(X)$，并且 $g_F(D)=g(D)$。于是

$$
\boxed{W\cap M=g(D)\in M,\qquad
M\models \big[g(D)=\Sigma_{W^*} g(p)\ne W^*\big].}
$$

在 $W$ 几乎所有位置，$p(i)$ 为当地非主正规测度，故 $D$ 亦为非主正规测度。逐项验证见[第 40 篇](../main/40-measure-chain.zh-CN.md)。因此 $M$ 自己看得见两个不同的正规测度，且原测度的限制严格低于原测度的像。不能因两个对象都在目标里，就抹掉这一步下降。

若 $\lambda$ 是原行首个自检成功的点，且 $W=k_\lambda(U_0)$，则 $I\cap i\notin W_i$ 对所有 $i\in I$ 成立，故 $I\notin D$。等价地，$g(I)\in W^*$ 但 $g(I)\notin W\cap M$。更具体地，$g(I)\cap I=\varnothing$。

## 26.6　极限并未失去所有局部图

对 $i\in I$，定义

$$
\widehat J_i(g_F(x))=g_F(J_i(x)).
$$

由两两交换，该定义与代表无关。把有限个参数放到同一阶段可知这是 $M$ 的初等自图。它在序数上的作用与 $J_i$ 相同。对任一 $a<\theta$ 可取包含 $\sigma(a)\cup\sigma(J_i(a))$ 的阶段验证。它还固定 $W^*$。这些是外部给出的自图，不声称 $M$ 能把它们全部列成一份记录。

综上，序数乘积确实获得了完整初等性的扩充，代价是更换目标。原测度与新测度的差异和目标遗漏的集合都是直接可验证的。用这张图冒充原秩段上固定 $W$ 的自图仍然行不通。
