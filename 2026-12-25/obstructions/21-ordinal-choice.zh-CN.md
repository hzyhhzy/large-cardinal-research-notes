# 21　若有单个 Berkeley 基数，某些可数序数列连无界部分选择都没有

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本文只假设通常的 Berkeley 条件，**没有推出该条件本身矛盾**。这里借助[可数超滤障碍](20-countable-obstruction.zh-CN.md)，把选择失败限制到一个具体的集合。关于通常定义及最小 Berkeley 的其他选择障碍，可对照 [Bagaria、Koellner、Woodin 的原文](https://par.nsf.gov/servlets/purl/10149501#page=14)。

设 $\delta$ 是 Berkeley 基数。即对每个传递集 $M\ni\delta$ 和 $\nu<\delta$，有 $M$ 的初等自图，临界点在 $(\nu,\delta)$ 内。以下等价地使用它对任意高的 $V_\Gamma$ 指定有限个参数。例如把待固定的对象打成一个有序元组 $b\in V_\Gamma$，对传递集

$$
V_\Gamma\cup\{V_\Gamma,\{V_\Gamma,b\}\}
$$

施行原定义。后加的二元集是其中唯一不属于任何其他成员的元素。在它的两个成员中恰有 $b\in V_\Gamma$，从而可分别辨认并固定 $V_\Gamma,b$，限制自图即得。

## 一　每个候选高度都有一份完全由序数组成的障碍

取足够高、超过 $\delta+\omega\cdot 2$ 的秩段。由 Berkeley 性，其自图能有在 $\delta$ 以下无界的临界点，且固定 $\delta$。每个这样的 $h$ 由向外截断得到

$$
e:V_{h+\omega}\to V_{L+\omega},\qquad
\operatorname{crit}(e)=h,\quad e(h)=L<\delta.
$$

$h,L$ 均为封闭高度。确实，$V_h$ 点态固定，若从任一低秩集合有到 $h$ 的共尾函数，该函数只能被送到一个值域仍被 $h$ 截住的函数，矛盾。对 $L$ 用初等性。设 $T$ 为所有拥有这样一张外图的 $h<\delta$，所以 $T$ 无界。

对每个 $h\in T$，令 $A_h$ 为所有符合下述条件的可数序数列 $\vec\beta\in{}^\omega\delta$。有一列 $D_n\in\mathcal W_h$，使得

$$
\beta_n=\rho_h(D_n),\qquad
\text{没有非平凡初等 }t:V_h\to V_h\text{ 满足 }\forall n\ \mathrm{Fix}(t)\in D_n.
$$

$\rho_h$ 取自[第 20 篇第一节](20-countable-obstruction.zh-CN.md)。由同篇，$A_h$ 非空，而且每个 $A_h$ 都可用同一个公式定义。这里不需要统一选择各个外图。

**任何固定 $h$ 且临界点小于 $h$ 的充分高自图 $q$，都不能逐点固定任何一条 $\vec\beta\in A_h$。** 否则由严格移动秩引理，对见证它的每个 $D_n$ 都有 $q(D_n)=D_n$。用第 20 篇末节即得矛盾。因为 $h,L$ 都小于 $\delta$，这里取域为任何充分高的 $V_\Gamma$ 即可，能绝对地计算全部这些集合及其秩函数。

## 二　无界部分选择的失败

若存在无界 $H\subseteq T$ 及函数 $f$，在 $H$ 上对每个 $h$ 选出一条 $f(h)\in A_h$，就用 Berkeley 性取高处 $q$ 固定 $\delta,H,f$。还可以保证 $q$ 在其临界点 $c$ 以上有一个小于 $\delta$ 的固定序数 $\lambda$。

* 若 $\delta$ 正则，取 $\lambda=\sup_n q^n(c)<\delta$。在可数共尾处连续，故 $q(\lambda)=\lambda$。
* 若 $\delta$ 奇异，额外固定一条长度 $\mu=\operatorname{cf}(\delta)$ 的共尾列，要求 $c>\mu$，于是列中各项都固定，在 $c$ 以上取一项。

现在 $h=\min(H\setminus(\lambda+1))$ 固定。于是 $\vec\beta=f(h)$ 固定，且 $q$ 固定每个自然数，所以逐项固定 $\vec\beta$。与第一节矛盾。

更强地，任取 $\xi<\delta$，即使容许每个 $h$ 选出非空子族 $B_h\subseteq A_h$，其大小由 $V_\xi$ 的某个子集满射覆盖，也不允许在无界 $H$ 上作出这样一份统一选择。只需另要求 $c>\xi$。对刚才那个固定的 $h$，每个满射的域都由 $q$ 逐点固定，故 $q[B_h]=q(B_h)=B_h$。因 $q$ 在序数上只向上移动，且在 $B_h$ 上满射，每一项的坐标投影都是一个被保序满射到自己的序数集，必逐点固定。取其中任意一列便矛盾。此处仅对一个 $h$ 使用一份满射。

## 三　改用严格递增的可数子集

如要把取值限制到 $[\delta]^\omega$，可把 $\vec\beta$ 换成

$$
\{\langle n,\beta_n\rangle_{\rm Ord}:n<\omega\},
$$

其中序数配对按最大坐标、再按字典序排序。$\delta$ 是无限初始序数，故每一对的序号都小于 $\delta$。解码唯一。因此即使只要求从一列非空的 $[\delta]^\omega$ 子集里作无界部分选择，也会失败。这里 $[\delta]^\omega$ 指可数无穷子集，不要求自然序的序型恰为 $\omega$。

取任一长度 $\operatorname{cf}(\delta)$ 的递增共尾列，在每一项以上取 $T$ 的首个成员，即可把指标域换成 $\operatorname{cf}(\delta)$。无界指标给无界的 $h$，有重复时取给定 $h$ 的首个已选位置即可。

这一推导没有给出从任意 $\delta$ 自动取得所禁选择函数的办法。特别地，不能假定一列非空的序数序列集有统一的字典序最小点。
