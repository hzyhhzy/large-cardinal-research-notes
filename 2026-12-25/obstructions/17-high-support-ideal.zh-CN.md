# 17　高秩正规测度的公共滤子与固定点的分裂

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

以下只用[主稿第 53 篇](../main/53-down-to-p2.zh-CN.md)的两项局部假设，保留该篇的 $h,X,\Omega,\sigma,B,U$ 及统一部分满射 $\phi_\eta:X\rightharpoonup\eta$。本文不假定选择或可数选择。结论为必要条件。

## 一　一个正规理想

对 $A\subseteq h$，令

$$
r(A)=\sup\{o(D):D\in\mathcal M_h,\ A\in D\},\qquad
I=\{A\subseteq h:r(A)<\Omega\},\qquad
F=\{A\subseteq h:h\setminus A\in I\}.
$$

由 $A\in X$ 和 $h$ 可定义 $r(A)$，故若 $r(A)<\Omega$，实际有 $r(A)<\sigma$。甚至存在与 $A$ 无关的 $d<\sigma$，使

$$
\forall A\in I\qquad r(A)<d .
$$

具体取 $\sup\{r(A)+1:A\in I\}$。第 52 篇的有界性给出这个上确界低于 $\Omega$，又因可定义而低于 $\sigma$。由 $o(D)$ 没有最大值知各个 $r(A)+1$ 都严格低于 $\Omega$。

于是 $o(D)\ge d$ 的每张正规测度都扩张 $F$。反之若 $A\notin I$，则 $A$ 在秩任意高的某个正规测度内。因此

$$
F=\bigcap\{D\in\mathcal M_h:o(D)\ge d\}
  =\bigcap\{D\in\mathcal M_h:o(D)\ge\sigma\}.
$$

特别地 $F\subseteq U$。这个公式也证明 $F$ 是正规的非主 $h$ 完备滤子，因为它是非空一族这类滤子的交。于是 $I$ 是包含所有非平稳集的正规理想。

$\mathcal P(h)/I$ 没有原子。给定 $A\notin I$，可取两张不同的高秩正规测度都含 $A$，以二者意见相反的集合将 $A$ 分为两块。每块都有含它且扩张 $F$ 的测度，因此都不属于 $I$。

还有一项对低秩部分的限制。对每个 $A\notin I$ 定义

$$
m(A)=\min\{o(D):F\subseteq D\in\mathcal M_h,\ A\in D\}.
$$

同一有界性给出 $c<\sigma$，使所有 $m(A)<c$。因此对任何 $D\supseteq F$ 和任何 $A\in D$，都有一个秩小于 $c$ 的正规 $F$ 扩张含 $A$。这是 Stone 拓扑中的稠密性。

## 二　一张高图不能固定由低参数给出的共尾锚点

令 $p$ 为第 53 篇所给高度的初等自图，固定 $h$，临界点低于 $h$。记 $S=\{\alpha<h:p(\alpha)=\alpha\}$。第 46 篇移动引理的第一步给

$$
S\in p(D)\quad\Longrightarrow\quad p(D)=D
\qquad(D\in\mathcal M_h).
$$

确实，$p(Y)\cap S=Y\cap S$ 对任意 $Y\subseteq h$ 成立。这里不能把前件换成 $S\in D$。

**定理。** 对每个 $A\notin I$，都有 $p(A)\setminus S\notin I$。

反设 $A\notin I$ 但 $p(A)\setminus S\in I$。若 $A\in D$ 且 $o(D)\ge d$，则 $p(A)\in p(D)$，并且 $o(pD)=p(o(D))\ge o(D)\ge d$，故 $F\subseteq p(D)$。于是 $S\in p(D)$，从而 $p(D)=D$。因此 $p$ 逐点固定下列共尾子集

$$
Z_A=\{o(D):o(D)\ge d,\ A\in D\in\mathcal M_h\}\subseteq\Omega.
$$

要从这一点得到矛盾，还须消去 $A$，因为 $p$ 未必固定 $A$。对每个 $\beta<\Omega$ 取

$$
g(\beta)=\sup_{A'\notin I}\min\{t\in Z_{A'}:t>\beta\}.
$$

这是由 $h$ 定义的严格高于 $\beta$ 的序数，并由第 52 篇的有界性得 $g(\beta)<\Omega$。因为 $p$ 逐点固定 $Z_A$，所以 $p(\beta)<g(\beta)$。从任意 $\beta$ 开始可数次迭代 $g$，其上确界仍小于 $\Omega$，因为整个迭代序列由 $h,\beta$ 定义。故

$$
C=\{\lambda<\Omega:\operatorname{cf}(\lambda)=\omega,\
\forall\beta<\lambda\ g(\beta)<\lambda\}
$$

无界。这里用到 $g$ 非降，这由首个严格超过给定值的点的定义保证。$C$ 仅由 $h$ 定义，故 $p(C)=C$。由可数共尾处连续，$p$ 逐点固定 $C$。若 $C$ 的序型小于 $\Omega$，其递增枚举将是一条由 $h$ 定义的短共尾序列，违背有界性。故 $C$ 的序型是 $\Omega$，沿其枚举可知 $p$ 逐点固定 $\Omega$ 以下的全部序数，矛盾。

同理，不能存在由 $h$ 和单个 $X$ 参数按给定公式定义、由 $p$ 逐点固定的共尾锚点。这里要求该公式所在秩段的定义也由 $p$ 保持，且共尾锚点计算可在 $V_L$ 正确进行。

## 三　固定点之外的副本

对每个 $A\subseteq S$，有 $p(A)\cap S=A$。因为 $p(I)=I$，故

$$
[A]_I\longmapsto [p(A)\setminus S]_I
$$

是从 $\mathcal P(S)/(I\restriction S)$ 到以 $p(S)\setminus S$ 为顶元的对应布尔代数的单射同态。这里只断言有限布尔运算。

最后，令 $p_0$ 是 $p$ 在 $V_{\Omega+\omega}$ 上的限制，令 $p_{n+1}=p(p_n)$。这些图保持同一高度和 $h$，并且保持上面用到的 $I,F,g,C$。令 $S_n=\{\alpha<h:p_n(\alpha)=\alpha\}$。有 $p(S_n)=S_{n+1}$，且

$$
S_n\subseteq S_{n+1},\qquad \bigcup_{n<\omega} S_n=h.
$$

第一个关系从 $S_0\subseteq p(S_0)$ 经 $p$ 反复搬运。第二个关系也可直接证明，若有全列都移动的点，取最小的 $\alpha$，则 $p(\alpha)$ 是尾列全移动点中的最小者，不超过 $\alpha$，矛盾。由于 $I$ 可数完备，某个 $S_n$ 为正。对每个这样的 $n$，把第二节定理用于 $p_n$ 和 $A=S_n$ 即得

$$
p_n(S_n)\setminus S_n\notin I .
$$

这里 $p_n(S_n)=S_{n+1}$，因为 $p_0(S_0)=S_1$，再把这个等式沿 $p$ 搬运 $n$ 次。第 46 篇所需的秩余量和本篇的函数、集合定义均在 $V_{\Omega+\omega}$ 内足够。

因此从某一项起，每个相邻差 $S_{n+1}\setminus S_n$ 都支持秩共尾于 $\Omega$ 的正规测度。单靠低图的固定点集覆盖全域，不能把其中一项升级为覆盖所有高秩测度。
