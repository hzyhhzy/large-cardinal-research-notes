# 单行的共同固定序数、正规投影与任意高的局部判断

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

背景为 ZF，使用[第 49 篇](../main/49-large-gap.zh-CN.md)和[第 50 篇](../main/50-two-lifts.zh-CN.md)的 $D(h,\theta)$ 记录。记 $H=e(h)$，$b_i=k_i(h)$，$S=\{i:b_i=i\}$，$U$ 为 $e$ 在 $h$ 处导出的正规测度，$W$ 是含 $S$ 的 $H$ 上原子测度。$D=U^\natural$ 表示

$$
A\in D\quad\Longleftrightarrow\quad
\{\alpha\in S:A\cap\alpha\in k_\alpha(U)\}\in W.
$$

第 50 篇给出 $W\ne D$。下文说明两者可以有多难区分。所有外部参数与公式涉及的结构都取得足够低，以便在 $V_{e(\theta)}$ 上进行所说的初等性计算。

## 一　共同固定点的精确闭包

设 $\xi<e(\theta)$，且 $F(\xi)=\sup_{i<H}k_i(\xi)<e(\theta)$。则 $F(\xi)$ 是不小于 $\xi$ 的**最小共同固定点**。若 $\xi$ 不是共同固定点，则

$$
\operatorname{cf} F(\xi)=H.
$$

事实上，$s<t$ 时 $J_{s,t}=k_s^+(k_t)$ 的求值等式为 $J_{s,t}k_s=k_t$，故 $k_s(\xi)\le k_t(\xi)$。也可只用限制到共同固定的足够高秩段的集合图。对固定 $s$，所有 $k_t(\xi)$（$t>s$）被 $k_s$ 固定。可在计算时将这些值形成的非降列作为参数。因为 $k_s(H)=H$ 且 $k_s[H]$ 在 $H$ 中共尾，其像列的上确界仍等于 $F(\xi)$。这就证明了共同固定性，最小性由单调性得到。

若某一项已等于 $F(\xi)$，由该图的单射性知 $\xi=F(\xi)$。否则非降列没有最大值，短于 $H$ 的共尾列将给出 $H$ 的短共尾列。这里对每个界取首次超过它的下标即可。

例如设 $\chi$ 的共尾性大于 $h$，$\chi<\theta$，并且 $\gamma=\sup e[\chi]<e(\chi)$。由于 $\operatorname{cf}(e(\chi))=e(\operatorname{cf}\chi)>H$，有

$$
\gamma\le F(\gamma)<e(\chi).
$$

当 $\operatorname{cf}\chi<H$ 时，$\gamma$ 不可能共同固定，因为其共尾性是 $\operatorname{cf}\chi\in[h,H)$，而此区间没有共同固定序数。于是 $F(\gamma)$ 严格位于缺口内，且共尾性是 $H$。故仅从缺口存在共同固定点还无法推出矛盾。更高处如 $o_H(W)$ 也未必等于第一个这种点。

## 二　闭包点在 $h$ 上都给出正规测度

令

$$
G=\{\alpha\in(h,H):\ \alpha\text{ 是极限序数， }
b[\alpha]\subseteq\alpha,\ \forall i<\alpha\ k_i(\alpha)=\alpha\}.
$$

对每个 $\alpha\in G$，取

$$
D_\alpha=\{X\subseteq h:\alpha\in e(X)\}.
$$

则 $D_\alpha$ 为 $h$ 上的正规测度。非主性和 $h$ 完备性显然。若 $f:h\to h$ 在 $D_\alpha$ 几乎处处满足 $f(\nu)<\nu$，则 $e(f)(\alpha)<\alpha$。后一个值被每个 $i<\alpha$ 的 $k_i$ 固定，因为 $k_i$ 固定 $e(f),\alpha$。区间 $[h,\alpha)$ 不含这样的点，因为 $b_i$ 在 $\alpha$ 中共尾。因此 $e(f)(\alpha)<h$，即 $f$ 几乎处处为常数。对 $S$ 中的点特别有 $D_\alpha=U$。

设 $M$ 是 $H$ 上任意被全行固定的正规测度。则 $G\in M$。为使证明自足，先看单张 $k=k_i$。若 $k$ 在 $M$ 几乎处处移动点，在这样的非零极限点 $\alpha$ 令 $p_\alpha=\{A\subseteq\alpha:\alpha\in k(A)\}$。对任意 $B\subseteq H$，因 $k(\alpha)>\alpha$，

$$
\alpha\in k(B)\iff B\cap\alpha\in p_\alpha.
$$

$k(M)=M$ 故 $M=\Sigma_M p$。但递归取 $\alpha\in B\iff B\cap\alpha\notin p_\alpha$ 立即矛盾。于是每一张图的固定点集都在 $M$ 中。作对角交，再交 $b$ 的闭包点即可。

$h$ 上全部正规测度的集合在 $V_H$ 下有界。按每个 $\alpha\in G$ 的 $D_\alpha$ 分块，以首现次序良序化各块。因 $H$ 封闭，块数小于 $H$，故有一个 $M$ 大块，所对应的正规测度正是

$$
M\downarrow e=\{X\subseteq h:e(X)\in M\}.
$$

所以所有共同固定的正规测度都集中在某一种局部型上。$W,D,e(U)$ 虽然各不相同，但三者都集中在 $D_\alpha=U$ 的点上。

## 三　比普通平稳反射点更一般的等价

用集合形式的应用 $J_{\alpha,t}=k_\alpha(k_t\restriction V_\rho)$，其中 $\rho$ 是足够高的共同固定高度，$\alpha\in S$、$t>\alpha$。若需作用于更高的某个给定结构，预留所需秩再取限制。$J_{\alpha,t}$ 临界点为 $\alpha$，固定 $H$，导出测度 $k_\alpha(U)$，且 $J_{\alpha,t}k_\alpha=k_t$。前两个计算只用单行吸收以及 $k_t$ 导出 $U$。

给定 $P\subseteq V_H$。设 $\mathcal B$ 是任意固定的集合结构，带有限多个参数 $z$，并有 $W$ 几乎所有 $\alpha\in S$ 满足某个 $t>\alpha$ 使 $J_{\alpha,t}$ 保持 $\mathcal B,z$。令

$$
T=\{\nu<H:\mathcal B\models\varphi(\nu,P\cap V_\nu,z)\},
$$

约定所需的输入均在该结构内。则

$$
\boxed{T\in D\quad\Longleftrightarrow\quad T\in W.}
$$

在合适的 $\alpha$ 处，置 $J=J_{\alpha,t}$。$J(P)\cap V_\alpha=P\cap V_\alpha$，并且 $\alpha<J(\alpha)$，所以

$$
T\cap\alpha\in k_\alpha(U)
\iff \alpha\in J(T\cap\alpha)
\iff \mathcal B\models\varphi(\alpha,P\cap V_\alpha,z)
\iff \alpha\in T.
$$

再沿 $W$ 判断即得。这里 $\mathcal B$ 可以高于 $V_H$，不要求 $\varphi$ 只在 $V_\nu$ 检验性质。固定参数可以包括 $W,D,e(x)$，也可以包括整个低秩输入上的 $e\restriction V_\zeta$，只要 $\zeta<H$ 且取值在所用共同结构内。最后一项因为取充分大的 $\alpha>\zeta$，图的定义域逐点固定，而每个 $e(x)$ 也固定。

特别地，不存在被上述 $J$ 充分多次保持的地方测度表 $p$，使 $D=\Sigma_W p$。否则将公式取作 $P\cap\nu\in p_\nu$，对任意 $P\subseteq H$ 都得到 $D=\Sigma_Wp=\Sigma_Dp$，与对角线相悖。此结论也排除一张保持不变的候选表在 $W$ 几乎处处精确猜中 $k_\alpha(U)$。第 50 篇所用的原表存在，但不能把它按上面的方式改成不变表。
