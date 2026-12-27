# 33　变化因子的应用直极限在低处良基

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这是[主线第 84 篇](../main/84-variable-tails.zh-CN.md)的另一种用法。这里不需要选择，也不用先假设对方已给出一条严格下降的无穷列。不特设正则封闭的环境，只显式要求所有必要的图和序列低于环境高度。

## 一　叙述

设 $\Gamma$ 为极限序数，$\lambda>\Gamma+\omega\cdot 3$，$t_0,t_1,\ldots$ 是 $V_\lambda$ 的初等自图，每一张都固定 $\Gamma$。记 $T_n=t_n\restriction V_\Gamma$。写

$$
u_{m,n}=t_m\circ\cdots\circ t_{n-1}\quad(m\le n),\qquad
v_{m,n}=u_{m,n}(T_n),
$$

其中 $u_{n,n}$ 是恒等。每个 $v_{m,n}$ 是 $V_\Gamma$ 的初等自图。

对任意 $R\in V_\Gamma$，令 $R$ 是某集合上的良基关系，且其秩表也属于 $V_\Gamma$。则在

$$
u_{0,0}(R)\ \xrightarrow{\ v_{0,0}\ }\ u_{0,1}(R)\
\xrightarrow{\ v_{0,1}\ }\ u_{0,2}(R)\longrightarrow\cdots
$$

中，各箭头在对应关系的底集上取限制，所得直极限关系良基。等式

$$
v_{m,n}(u_{m,n}(R))=u_{m,n+1}(R)
$$

说明了箭头为何确实是关系嵌入。

## 二　证明

对任何 $m$，从 $R$ 起取第 $m$ 条尾系统，所用对象依次为 $u_{m,n}(R)$，箭头为 $v_{m,n}$，$n\ge m$。令 $B_m$ 为底集上所有这样的点 $x$，即它的第 $m$ 条系统直极限像进入非良基部分。这里的非良基部分指存在不含极小元并包含该点以下某点或该点自身的非空子集。若意见有异，可等价地取不属于由“所有前驱都已入内则纳入该点”的最小闭集的点。特别地，坏点一定有坏前驱。

直极限取不交并的相容等价类，关系由某个共同后段的比较给出。直极限本身、非良基部分和检验它所需的全部子集都低于 $\lambda$。去掉有限个阶段不改变直极限。$t_m$ 把从 $m+1$ 起的整个系统送到从 $m$ 起的系统删去首项所得的系统。序列下标均为自然数。特别地，第 $m$ 系统第 $n$ 站的坏点恰为 $u_{m,n}(B_n)$。

若第 $0$ 系统有坏点，则某一站有坏点，故有某个 $B_m$ 非空。第 $0$ 站不必已有坏点。

对每个 $i\ge m$，由 $B_i$ 的像在第 $i+1$ 站仍为坏点，推出 $B_{i+1}\ne\varnothing$。用原来 $R$ 的良基秩记

$$
\alpha_i=\min\{\operatorname{rk}_R(x):x\in B_i\}.
$$

第 $i$ 系统第 $i+1$ 站的最小坏秩是 $t_i(\alpha_{i+1})$，它不超过 $t_i(\alpha_i)$。故 $\alpha_{i+1}\le\alpha_i$。该列最终恒定，设从 $N$ 起等于 $\alpha$。取 $x\in B_N$ 的秩为 $\alpha$。

第 $N$ 系统的直极限里，$x$ 的像有坏前驱。在某个第 $n$ 站就可比较这个坏前驱与 $x$ 的像。前者的秩至少为 $u_{N,n}(\alpha_n)=u_{N,n}(\alpha)$，后者的秩恰为 $u_{N,n}(\alpha)$，矛盾。

## 三　同一张图的可变下标

设所有 $t_i$ 都来自同一张更高的图 $p$ 的迭代应用。记 $p_0=p,\quad p_{i+1}=p_i\cdot p_i$。此处只在两层固定高度间算应用，例如 $p$ 定义在 $V_{\lambda+\omega}$，固定 $\lambda,\Gamma$，则 $p_i$ 在 $V_\lambda$ 的取值用 $p^i(p\restriction V_\lambda)$ 给出，必要时把所有等式再限制到 $V_\Gamma$ 检查。此记法与正规应用递归一致的核验从

$$
p_i(p^i(x))=p^{i+1}(x)
$$

开始，适用于 $x\in V_\lambda$。若 $\Gamma$ 是共尾多共同不动点的极限，则在 $\Gamma$ 以下可逐段核验 $p_i\cdot p_j=p_{j+1}$，$i\le j$。更直接地在固定 $V_\Gamma$ 上写 $P_j=p^j(p\restriction V_\Gamma)$。则对 $i\le j$，

$$
p_i(P_j)=P_{j+1}.
$$

只须将 $P_j$ 写成 $p^i(P_{j-i})$。

于是若 $i_n$ 严格递增，取 $t_n=p_{i_n-n}$，可知 $v_{0,n}=P_{i_n}$。这是因为 $i_n-n$ 非降，且 $u_{0,n}$ 对 $P_{i_n-n}$ 的每一步作用都把下标增加一。

若还满足 $i_n\le n+k$，并且原始 $R$ 及其秩表在 $V_\Gamma$，则

$$
p^k(R)\xrightarrow{P_{i_0}}p^{k+1}(R)
\xrightarrow{P_{i_1}}p^{k+2}(R)\to\cdots
$$

的直极限良基。因为 $P_i(p^j(R))=p^{j+1}(R)$ 当 $i\le j$，上式正是前述系统作用于 $p^k(R)$ 的情形。
