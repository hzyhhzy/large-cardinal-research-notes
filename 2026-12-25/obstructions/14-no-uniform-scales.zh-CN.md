# 统一满射列的短反证

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 46 篇](../main/46-thin-slices.zh-CN.md)的最后一段给出一列统一的部分满射。下面说明这与同篇第一项的高处嵌入矛盾。因此 $Y^\circ(h)$ 已被排除。这里受 Goldberg 的 [Choiceless cardinals and the continuum problem，预印本 Proposition 5.2](https://arxiv.org/pdf/2201.11557#page=7) 启发，用本题现成的高处嵌入，使可数闭无界集的交直接完成反证。以下完整证明不引用该文的其他定理。

## 一　结论

在 ZF 中，$h$ 为任意无穷极限序数，

$$
X=V_{h+1}=\mathcal P(V_h),\qquad \Lambda=\Theta(X).
$$

假设有一列部分满射

$$
\vec\phi=(\phi_\eta:X\rightharpoonup\eta)_{\eta<\Lambda}.
$$

则没有一张临界点小于 $h$、固定 $h$ 的初等自嵌入

$$
j:V_\gamma\to V_\gamma,\qquad \gamma>\Lambda+\omega .
$$

不要求 $j$ 固定满射列。

若原列用的是 $\mathcal P(h)$ 而非 $X$，将定义域视作 $X$ 的子集即可。序数 $0$ 使用空函数。

## 二　统一列保证交集无界

从 $X$ 的任何子集出发到 $\Lambda$ 的函数都有界。否则设 $a$ 共尾，则 $(x,y)\mapsto\phi_{a(x)}(y)$ 在合适定义域上满射到 $\Lambda$，而 $X$ 可编码 $X\times X$，矛盾。由 $\Theta$ 的定义，$\Lambda$ 是不可数正则基数。

称 $C\subseteq\Lambda$ 是 $\omega$ 闭无界的，若它无界且对严格递增的可数无穷序列取上确界封闭。若 $\langle C_z:z\in Z\rangle$ 是这一类集合的任一族，且 $Z\subseteq X$，则

$$
\bigcap_{z\in Z} C_z
$$

仍是 $\omega$ 闭无界集。空族时取 $\Lambda$。若非空，在任意给定起点 $\alpha_0<\Lambda$ 后递归取

$$
\alpha_{n+1}=
\sup_{z\in Z}\min(C_z\setminus(\alpha_n+1)).
$$

由刚才的有界性，每个 $\alpha_{n+1}<\Lambda$。极限 $\sup_n\alpha_n$ 也小于 $\Lambda$。对每个固定的 $z$，相应的最小点构成严格递增的可数列，极限正是该上确界，故它属于每个 $C_z$。未同时选择任何非规范见证。

## 三　用小参数恢复序数像

对 $z\in X$，尝试把它读成一张 $V_h\to V_h$ 的图。若合法，定义

$$
z^+(x)=\bigcup_{\rho<h} z(x\cap V_\rho)\qquad(x\in X).
$$

这里只使用 $z^+$ 的值均属于 $X$ 的那些编码。

给定一列统一部分满射 $\vec\psi$，考虑满足下式的 $\omega$ 闭无界集 $C\subseteq\Lambda$。

$$
\forall\eta\in C\quad C\cap\eta=\psi_\eta[z^+[X]] .
$$

部分函数取像时只用其定义域中的项。固定 $z,\vec\psi$ 时，这样的 $C$ 至多一个。因为任何两个 $\omega$ 闭无界集的交无界，而在每个共同点以下它们有完全相同的截断。

令 $T(\vec\psi)$ 为所有成功编码得到的 $C$ 的交。上节说明它是 $\omega$ 闭无界集，特别地它的序型是 $\Lambda$。这一运算由 $h,\vec\psi$ 唯一定义，且在 $V_\gamma$ 中绝对。

现在若有题中的 $j$，则 $j(\Lambda)=\Lambda$，且 $j\restriction V_h$ 的图可编码为 $z\in X$。因 $j[h]$ 在 $h$ 中共尾，

$$
z^+(x)=\bigcup_{\rho<h}j(x\cap V_\rho)
=\bigcup_{\rho<h}(j(x)\cap V_{j(\rho)})=j(x).
$$

取 $\vec\psi=j(\vec\phi)$。由于 $j$ 保留可数序列的上确界，$C=j[\Lambda]$ 是 $\omega$ 闭无界集。若 $\eta=j(\xi)$，则

$$
\psi_\eta[z^+[X]]=j[\phi_\xi[X]]=j[\xi]=C\cap\eta.
$$

这里中间一项取的是逐点像。它的成立来自对每个 $x\in X$ 同时检验函数的定义域和求值。因此 $C$ 是成功编码之一，得到

$$
j(T(\vec\phi))=T(j(\vec\phi))\subseteq j[\Lambda].
$$

## 四　最后的矛盾

写 $A=T(\vec\phi)$。从 $j(A)\subseteq j[\Lambda]$ 得

$$
j(A)=j[A].
$$

因为若 $j(\xi)\in j(A)$，初等性就给出 $\xi\in A$。令 $q:\Lambda\to A$ 为递增枚举。则 $j(q):\Lambda\to j(A)$ 是双射，而

$$
j(q)[j[\Lambda]]=j[q[\Lambda]]=j[A]=j(A).
$$

由单射性必有 $j[\Lambda]=\Lambda$，与临界点小于 $h$ 矛盾。证毕。

若高处自图事先固定 $\vec\phi$，则还可直接说 $j$ 把 $A$ 逐点映成自身，故在 $A$ 上是恒等。其递增枚举给出同一矛盾。
