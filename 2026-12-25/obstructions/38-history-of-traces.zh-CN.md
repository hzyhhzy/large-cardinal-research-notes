# 38　相同迹在区间内的位置和移动

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本文修正[第 37 篇](37-second-prediction.zh-CN.md)的端点，给出两种可以在同一区间内重复使用的二阶移动方法。仍假定 ZF 下有最小 rank Berkeley $\delta$，所用历史函数及参数见该篇。局部记号 $\rho>\delta$ 为固定的正则基数，$F_b$ 中每一点有共尾性 $\rho$。

## 1　严格越过自己的位置

沿用 $\beta_i,m(i)$。第 37 篇的公式 (2) 可加强为

$$
\boxed{\ \forall i<\delta\quad m(i)>i.\ }\tag{1}
$$

只需排除 $a=m(i)=i$。令 $e$ 在 $\beta_i$ 合格且 $e(b)=a$。$b$ 是不可数正则基数，故 $a$ 也是。令 $B=\sup_{j<i}\beta_j$。由于 $\operatorname{cf}\beta_i=\rho>\delta$，有 $B<\beta_i$。在 $(\lambda,\beta_i)$ 内，$F_a$ 的序型恰为 $e(i)$。这是把“$F_b$ 在此区间序型为 $i$”沿 $e$ 搬运。且 $e(i)$ 是大于 $i$ 的正则基数。对每个 $j<i$，$e(\beta_j)$ 是第 $e(j)$ 个 $F_a$ 点，又大于 $\beta_j$。故 $F_a$ 在 $(\lambda,B)$ 的序型至多为

$$
\sup_{j<i}(e(j)+1)<e(i).
$$

于是可以取 $\xi\in F_a\cap[B,\beta_i)$。在 $\xi$ 处用最初的预测图 $q_\xi$，它的临界点恰为 $a$。它固定 $b,\lambda,\rho,f\restriction\xi$，因而固定 $(\lambda,\xi)$ 中 $F_b$ 的序型 $i=a$，矛盾。

若 $j<i$ 且 $m(j)=m(i)=a$，第 37 篇第四节的 $k$ 实际必严格大于 $\delta$。否则 $k=\delta$，令 $r=e(t)$ 为该节的图，它在 $a$ 上导出的正规超滤含 $A\cap a$，其中 $A$ 为 $m\restriction\delta$ 的值域。$m[a]\subseteq a$，又由 (1) 和严格递增，$A\cap a=m[a]$。但 $a$ 中 $m\restriction a$ 的极限闭点构成闭无界集，且 $m[a]$ 不可能与它相交。若 $\xi=m(u)$ 属于闭点集，则 $u<\xi$ 却有 $m(u)=\xi$。这和正规超滤的结论冲突。

## 2　完整应用在奇异高度可直接检验

设 $p,q$ 为 $V_\eta$ 上的初等自图，$\eta$ 为无限极限序数。定义

$$
p\cdot q=\bigcup_{\xi<\eta}p(q\restriction V_\xi).
$$

这是初等自图，且 $(p\cdot q)(p(x))=p(q(x))$。各个限制的图都在 $V_\eta$ 中，因为 $q[V_\xi]\subseteq V_{q(\xi)}$。初等性不需假设 $V_\eta$ 具有共尾多的全初等子秩段。对固定公式 $\varphi$ 和任意 $\xi<\eta$，令 $A_{\varphi,\xi}$ 为 $V_\xi$ 内各元组中在 $V_\eta$ 使该公式为真的元组集。它是 $V_\eta$ 内可由 $\xi$ 定义的集合，故 $p(A_{\varphi,\xi})=A_{\varphi,p(\xi)}$。把 $q\restriction V_\xi$ 在 $A_{\varphi,\xi},A_{\varphi,q(\xi)}$ 之间保持真值的断言沿 $p$ 搬运即可。

## 3　两张图同迹时，早期位置的强制固定

固定一个无限极限序数 $Y$，$\delta\le Y<\lambda$，只在本节要求所有涉及的合格图固定 $Y$。可以取 $Y=\rho$。称合格图 $d$ 的迹为 $T=d\restriction V_Y$，按有序对图编码为 $V_Y$ 的子集。对任一 $\beta\in F_b\cap(\lambda,\theta)$，记

$$
p_\beta(T)=\operatorname{otp}\{\xi\in F_b\cap(\lambda,\beta):
        \text{在 }\xi\text{ 有一张合格图，固定 }Y\text{ 且迹为 }T\}.
$$

注意不设“最小第二点”条件。

设 $\beta<\gamma$ 都是区间内的 $F_b$ 点，分别有合格图 $t,e$ 固定 $Y$，迹相同，为 $T$。写

$$
a=t(b)=e(b),\quad s=t\cdot t,\quad r=e(t).
$$

则 $s$ 是 $V_{\beta+\omega}$ 的自图，$r$ 是 $V_{e(\beta)+\omega}$ 的自图。两者临界点均为 $a$，固定 $b,\delta,\rho,\lambda,Y$。$s$ 固定 $\beta,f\restriction\beta$，$r$ 固定 $e(\beta),f\restriction e(\beta)$。两者在 $V_Y$ 上的限制都等于 $T\cdot T$。又都固定 $Y$，所以在 $V_{Y+1}$ 上也相同。事实上对任意 $A\subseteq V_Y$，

$$
s(A)=\bigcup_{\xi<Y}s(A\cap V_\xi)
=\bigcup_{\xi<Y}r(A\cap V_\xi)=r(A),
$$

中间用到各自的序数作用在 $Y$ 中共尾。

于是

$$
s(T)=r(T),\qquad
s(p_\beta(T))=p_\beta(s(T)),\quad
r(p_\beta(T))=p_{r(\beta)}(r(T)).
$$

在 $\beta$ 处 $s\cdot t$ 是合格图并实现 $s(T)$。这是应用的等式及 $s$ 固定 $\beta,b,\delta,f\restriction\beta$ 的直接结果。因此

$$
\boxed{\ s(p_\beta(T))=r(p_\beta(T))\ \Longrightarrow\ r(\beta)=\beta.\ }\tag{2}
$$

否则右侧计数须比左侧至少多出 $\beta$ 这一点。

典型例子是 $p_\beta(T)<\Theta(V_Y)$，且 $\Theta(V_Y)<\lambda$。因为任一这类序数可用 $V_Y$ 的子集上的预良序表示，图编码在 $V_{Y+1}$，故其像相等。更强地，若有一列阈值 $\langle\kappa_i:i<\rho\rangle$ 在两个域内都能从共同固定参数准确定义，且 $Y\ge\rho$，那么 $p_\beta(T)=\kappa_i$ 即足够。此时只需 $s(i)=r(i)$，不用 $r(i)=i$。

若已推出 $r(\beta)=\beta$，则 $r$ 可以看到 $V_{\beta+\omega}$ 的全部合格图。因为 $\beta<e(\beta)$ 都有共尾性 $\rho$，秩空间足够。于是 $m_\beta$ 被 $r$ 固定，故 $m_\beta<a$。同样可以把 $m_\beta$ 换成在 $\beta$ 处由 $r$ 的固定参数给出的非空二点值集合的最小值。

## 4　先前达标色的局部跳跃

以下只用 $s$ 也可检验。令 $\kappa_i$ 为严格递增阈值列，令

$$
L_\beta(i)=\min\bigl(\{T(b):p_\beta(T)\ge\kappa_i\}\cup\{\delta\}\bigr)
$$

（阈值非零）。这用的都是 $\beta$ 以前的图。若 $t$ 在 $\beta$ 合格，迹 $T$，$T(b)=a$，满足

$$
p_\beta(T)=\kappa_i,\qquad L_\beta(i_0)=a,\quad i_0\le i,
$$

则 $s$ 固定整张 $L_\beta$，因此

$$
L_\beta(s(i_0))=s(a)>a,\qquad
p_\beta(s(T))=\kappa_{s(i)}.
$$

从单调性，$s(i_0)>i$。并且 $\beta$ 以前，每个低于 $s(a)$ 的色都没有达到 $\kappa_{s(i_0)}$。

若 $i_0<i$，取 $j\in[s(i_0),s(i))$，$\beta'<\beta$ 为迹 $s(T)$ 的第 $\kappa_j$ 次出现（从零起数），便有

$$
p_{\beta'}(s(T))=\kappa_j,\qquad
L_{\beta'}(s(i_0))=s(a).
$$

这一步严格减小了点的位置。新点用 $s(T)$ 作迹，故应用后的低图从 $T\cdot T$ 变成 $(T\cdot T)\cdot(T\cdot T)$。若要重新要求严格的下标余量，须使 $j>s(i_0)$。直接反复这一步，余量可能先耗尽，并没有得到无限下降。
