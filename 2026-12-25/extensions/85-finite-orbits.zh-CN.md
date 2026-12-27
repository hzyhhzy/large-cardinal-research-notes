# 85　同一临界轨道的任意有限个位置

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

可以把[第 84 篇](84-two-scales.zh-CN.md)的两种尺度同时延长，暂不要求重启或跨图吸收。下面给出两个压低轨道长度和位置的具体构造。它们都保留原有的任意谓词输入。

## 85.1　定义

$\lambda$ 封闭，$1\le n<\omega$。令 $O_n(\lambda)$ 表示，对于任意

$$
P\subseteq V_\lambda,\qquad C\subseteq\lambda\text{ 闭无界},\qquad\theta\ge\lambda+\omega,
$$

有一张初等图 $e:V_\theta\to V_\eta$。写它的前一段临界轨道为

$$
a_0=\operatorname{crit}(e)<a_1<\cdots<a_{n-1}<a_n=\lambda,
\qquad e(a_r)=a_{r+1}\quad(r<n).
$$

要求

$$
a_0\in C,\qquad e(\lambda)>\theta,\qquad e(P\cap V_{a_{n-1}})=P.
\tag{1}
$$

令 $B_n(\lambda)$ 再要求存在无界多个 $i<\lambda$，各自有初等自图 $j_i$ 保持 $P$，使它的前 $n+1$ 个轨道位置依次为

$$
a_0,a_1,\ldots,a_{n-1},i,
$$

并有

$$
\forall X\subseteq V_{a_{n-1}}\quad j_i(X)=e(X)\cap V_i.
\tag{2}
$$

这里无须同时选择所有 $j_i$。$O_1$ 即 [83](83-height-change.zh-CN.md) 的 $N_0$，$B_1$ 即 [84](84-two-scales.zh-CN.md) 的 $N_1$。

当 $n\ge2$，各张图在 $V_{a_{n-2}+1}$ 上与 $e$ 完全相同。对其中任意 $X$，$e(X)$ 是 $V_{a_{n-1}}$ 的子集，故在 (2) 中没有截掉东西。

## 85.2　用较大的图作用在较小的图上，去掉轨道第一项

对 $n\ge2$，有

$$
O_n(\lambda)\Rightarrow O_{n-1}(\lambda),
\qquad
B_n(\lambda)\Rightarrow B_{n-1}(\lambda).
\tag{3}
$$

先把 $C$ 与 $P$ 一并编码成谓词。这样 $a_0\in C$ 推出 $a_1\in C$，因为 $e(C\cap a_{n-1})=C$ 且 $a_0<a_{n-1}$。固定这一输入，在任意高源上可用同一整列 $a_0,\ldots,a_n$ 和同一个 $e\restriction V_{a_{n-1}+1}$。理由与 [83.2](83-height-change.zh-CN.md) 相同，一切候选限制落在一个集合内。先取小图 $d$，再取大图 $e$ 使其源包含 $d$ 及所需秩段和真值核验，且源高超出当前实际所需的 $\theta$。

新外图为 $e(d)$ 限制在 $V_\theta$ 上。它的临界轨道依次是

$$
a_1,\ldots,a_{n-1},\lambda,e(\lambda).
$$

在这一段，$d$ 与 $e$ 对所有涉及的 $a_r$ 有同一作用。它们还满足

$$
d(P\cap V_{a_{n-2}})=e(P\cap V_{a_{n-2}})=P\cap V_{a_{n-1}}.
$$

把左边的等式沿 $e$ 搬运，得

$$
e(d)(P\cap V_{a_{n-1}})=P .
$$

这证明了外图部分。

为处理内图，取一张与 $e$ 匹配的局部图 $s$。对每一个可用的 $i$，把 $j_i$ 应用到 $s$，即

$$
r_i=\bigcup_{\alpha<\lambda}j_i(s\restriction V_\alpha).
$$

这是一张保持 $P$ 的初等自图。具体而言，可以找到任意高的 $\alpha<\lambda$ 同时被两张图固定，并对当前给定的有限公式表在带 $P$ 的结构中反射。只需从给定起点作递增的 $\omega$ 列，每步越过两图的值并达到下一个反射点。反射点由对每个低秩参数的存在性见证取最小可能秩、再取上界得到，不需选择一串见证。正则封闭保证上确界留在 $\lambda$ 内。两图在这个可数共尾的上确界连续。于是 $j_i(s\restriction V_\alpha)$ 就在该反射高度见证当前有限公式表所需的初等性。不同高度给出相容限制，故并图全初等。

$r_i$ 的前几个轨道位置恰为 $a_1,\ldots,a_{n-1},i$。还需验证最容易漏掉的截段吻合。把

$$
f=d\restriction V_{a_{n-2}+1}=s\restriction V_{a_{n-2}+1}
$$

按“$X\in V_{a_{n-2}+1}$ 且 $y\in f(X)$”编码为一个 $V_{a_{n-1}}$ 子集。施加 $j_i$ 得到 $r_i$ 在 $V_{a_{n-1}+1}$ 上的编码，施加 $e$ 得到 $e(d)$ 在同一段上的编码。由 (2) 这两个谓词在 $V_i$ 内完全吻合。输入 $X$ 自身的秩在 $i$ 以下，故

$$
r_i(X)=e(d)(X)\cap V_i\qquad(X\subseteq V_{a_{n-1}}).
$$

这就得到 (3) 的第二个蕴涵。

## 85.3　把整条外移规则降到临界点

**定理。** 若有 $B_n(\lambda)$ 的一份回应，则

$$
V_\lambda\models O_n(a_0).
\tag{4}
$$

这一推论甚至只用该次的内图和它们在 $V_{a_{n-2}+1}$ 上的一致性。$n=1$ 就是 83.4，以下设 $n\ge2$。

给定低处任意 $Q\subseteq V_{a_0}$、闭无界 $D\subseteq a_0$ 和 $a_0+\omega\le\gamma<\lambda$。取一张局部图 $s$。把 $s$ 与自己按普通函数复合 $n-1$ 次，记

$$
g=s^{n-1}.
$$

于是 $g(a_0)=a_{n-1}$。再取一张局部图 $j_m$，使 $m>g(\gamma)$，令

$$
h=j_m\circ g.
$$

$h$ 是 $V_\lambda$ 的初等自图，$h(a_0)=m$，临界点是 $a_0$。因此 $a_0\in h(D)$。在 $V_\lambda$ 内，为 $m$ 处的 $h(Q),h(D),h(\gamma)$ 提供响应的外图就是

$$
j_m\restriction V_{h(\gamma)}.
$$

轨道已经正确，并且 $j_m(m)>j_m(g(\gamma))=h(\gamma)$。

对于谓词，先对 $s(Q)\cap V_{a_0}=Q$ 施加 $s^{n-2}$，得到

$$
g(Q)\cap V_{a_{n-2}}=s^{n-2}(Q).
$$

因此

$$
h(Q)\cap V_{a_{n-1}}
=j_m(s^{n-2}(Q))
=s^{n-1}(Q)=g(Q).
$$

中间一步用了两图在 $V_{a_{n-2}+1}$ 上的一致性。再施加 $j_m$ 即得所需的谓词等式。沿 $h$ 把这份见证的存在性拉回，证明 (4)。

由 (3) 和 [83](83-height-change.zh-CN.md) 得 $\lambda$ extendible，故 (4) 也在外部为真。并且 $B_n(\lambda)$ 蕴涵 $R(\lambda)$，沿 $e$ 将 $R$ 从 $\lambda$ 逐次拉回，知全部 $a_r$ 都满足 $R$。

## 85.4　任意有限长度使用同一批起点

一个简洁的统一候选是 $B_{<\omega}^{*}(\lambda)$。对每个 $P,C$，存在一条严格递增序列 $(a_r:r<\omega)$，$a_0\in C$，使每个正整数 $n$ 和每个 $\theta\ge\lambda+\omega$ 都有上面的回应。这次前 $n$ 个轨道位置为预先那条序列的 $a_0,\ldots,a_{n-1}$，第 $n$ 次移动才到 $\lambda$。不同 $n$ 可以使用不同的图。序列本身不要求在 $\lambda$ 共尾。

由 85.3 立刻得到

$$
V_\lambda\models
\mathrm{ZF}+\text{“无界多个 }\kappa
\text{ 同时满足 }R(\kappa)\text{ 和所有 }O_n(\kappa)\text{”。}
$$

这些 $\kappa$ 在外部平稳且所有相应结论在外部为真。这里使用的是同一个起点满足全部 $O_n$，没有取可数多个平稳集的交。

这不是一张自图将临界点迭代 $\omega$ 次后送到 $\lambda$。后者在正则的 $\lambda$ 处根本办不到。也没有要求低自图固定所有后续目标。事实上 $n\ge 2$ 时，若强求 $j_i(j_m(X))=j_m(X)$ 对全部 $X\subseteq V_{a_{n-1}}$ 成立，单取 $X=a_0$ 就矛盾，因为 $j_m(a_0)=a_1$ 也被 $j_i$ 移动。截段吻合在这里与吸收有实质区别。

本篇没有证明各有限长度的逆向不能推出，也没有建立候选的相容性。
