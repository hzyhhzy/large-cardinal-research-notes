# 23　可数矩形上的部分选择也不成立

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这里记录[第 21 篇](21-ordinal-choice.zh-CN.md)的两个加强和一个仍不充分的下降性质。它们不解决单个 Berkeley 的相容性。

设 $\delta$ 为普通 Berkeley 基数，$T$ 为小于 $\delta$ 且有一张外图 $V_{h+\omega}\to V_{L+\omega}$、$h$ 为其临界点而 $L<\delta$ 的 $h$ 全体。取 $A_h\subseteq{}^\omega\delta$ 如第 21 篇。所用的两个事实是 $T$ 无界，各 $A_h$ 非空，且任何充分高的自图 $q$ 固定 $h$ 且临界点小于 $h$ 时，都不逐点固定 $A_h$ 中任何一列。

## 一　即使每个坐标只选一个超滤也不行

不存在无界 $H\subseteq T$ 和超滤表 $(W_{h,n}:h\in H,\ n<\omega)$，每个 $W_{h,n}$ 是 $\delta$ 上的超滤，并且满足

$$
\forall h\in H\quad\forall (X_n:n<\omega)\in\prod_{n<\omega}W_{h,n}
\qquad A_h\cap\prod_{n<\omega}X_n\ne\varnothing.
$$

这里不需要各超滤可数完备，也不要求它们来自同一超滤。

证明。取充分高的自图 $q$ 固定整张表、$H,\delta$。仍如第 21 篇，能保证有固定的 $h\in H$ 高于临界点。于是每个 $W_{h,n}$ 都固定。当序数上的超滤 $W$ 及底集 $\delta$ 都固定时，$F=\{\alpha<\delta:q(\alpha)=\alpha\}\in W$。事实上，若否，递归定义 $A\subseteq\delta$ 满足

$$
\alpha\in A\quad\Longleftrightarrow\quad \alpha\notin q(A\cap\alpha).
$$

在 $\delta\setminus F$ 上，$A$ 与 $q(A)$ 真值正好相反，和 $A\in W\iff q(A)\in W$ 冲突。令每个 $X_n=F$，得到一列被 $q$ 逐点固定的成员，矛盾。

特别地，不能同时给每个 $A_h$ 选一个可数完备超滤。否则取它在坐标投影下的像就满足上式。每个集合单独都有主超滤，这里障碍只在同时选取。

## 二　奇异情形下的反射限制

若 $\mu=\operatorname{cf}(\delta)<\delta$，则不存在位于 $(\mu,\delta)$ 的 rank-reflecting 基数 $\kappa$，前提为 $\kappa$ 不小于最小 rank Berkeley 基数。这里沿用 [Goldberg，Theorem 8.2](https://arxiv.org/pdf/2201.11557#page=12) 的两个术语。rank-reflecting 指对每个 $\xi<\kappa\le\beta$ 和公式 $\varphi(x)$，可取 $\xi<\bar\beta<\kappa$，使 $V_{\bar\beta},V_\beta$ 对 $\varphi(\xi)$ 判断相同。

先在 $T$ 内取一条长 $\mu$ 的非降共尾列，方法是对任一既有的共尾列在每一项上方取 $T$ 中首项。对相应的 $\mu$ 个非空集合 $A_h$，引用上述定理，取 $V_\kappa$ 编号的一个集合，遇到全部这些 $A_h$。将此集合与每个 $A_h$ 相交便给出第 21 篇排除的统一小子族，矛盾。

这里 $\delta$ 下确有 rank Berkeley 基数，而且它们无界。给定 $\nu<\delta$，取充分高的极限 $V_\Gamma$ 上的自图 $j$，固定 $\delta$，临界点 $c>\max(\nu,\mu)$，还固定一条长 $\mu$ 的共尾列。可取

$$
\lambda=\sup_{n<\omega}j^n(c)<\delta
$$

因为这条共尾列逐项固定。它是 $c$ 以上首个固定点。若 $\lambda$ 不是 rank Berkeley，则从 $\lambda$ 定义首对 $\eta<\lambda\le\xi$，使 $V_\xi$ 无临界点在 $(\eta,\lambda)$ 的初等自图。预先将 $\Gamma$ 取得足够高，使所有小于 $\delta$ 的非 rank Berkeley 都已有反例并且反例的满足关系检验正确。严格说，先对每个有反例的候选取最早见证，再用替代公理给出共同高度界。于是 $j$ 固定这首对，故 $\eta<c$，而 $j\restriction V_\xi$ 是反例所禁止的图。这个论证与 [Goldberg，第 6 节](https://arxiv.org/pdf/2201.11557#page=8) 的固定点论证相同。

此处不能用 $V_\delta$ 内部的 rank-reflecting 代替外部定义。相关集合族本身在 $\delta$ 附近无界，若只对 $\beta<\delta$ 有反射结论，则上述应用不成立。

## 三　从 $X\subseteq q(X)$ 得到的逐坐标下降

令 $q$ 为固定 $\delta$ 的高处初等自图。若 $X\subseteq{}^\omega\delta$ 且 $X\subseteq q(X)$，则对每个 $x\in X$，存在 $y\in X$ 满足

$$
y_i\le x_i,\qquad q(x_i)>x_i\ \Longrightarrow\ y_i<x_i
\qquad(i<\omega).
$$

证明。令 $z_i=x_i$ 当 $q(x_i)>x_i$，否则令 $z_i=x_i+1$。则 $q(z)_i>x_i$ 对每个 $i$ 成立。在目标中 $x\in q(X)$ 正是 $\exists y\in q(X)\ \forall i\, y_i<q(z)_i$ 的见证。由初等性拉回即可，无需取一列独立见证。

举一个有关的 $X$。取极限 $\gamma>\delta+\omega$，更高的 $q$ 固定 $\gamma,\delta,h$，写 $r=q\restriction V_\delta$。令 $X$ 是所有由

$$
p:V_\gamma\to V_\gamma,\qquad \operatorname{crit}(p)=h,\quad p(\delta)=\delta,\quad p(r)=r
$$

按[第 20 篇](20-countable-obstruction.zh-CN.md)制成的可数秩列。取 $r$ 在 $V_{\delta+1}$ 上的自然扩张 $r^+(B)=\bigcup_{\xi<\delta}r(B\cap V_\xi)$，因 $q[\delta]$ 共尾，$q(r)=r^+(r)$。因此固定 $r,\delta$ 的 $p$ 也固定 $q(r)$，从而 $X\subseteq q(X)$。这个例子以 $X\ne\varnothing$ 为有用前提，不能预设任意 $h$ 都有这种 $p$。

逐项下降不足以反证非空性。例如令 $\lambda$ 为 $q$ 在临界点上方第一个固定点，假设 $\lambda<\delta$。所有 $\omega\to\lambda$ 的严格递增共尾列组成 $X$。有 $X=q(X)$，而 $X$ 中没有逐项固定的列。逐项下降可以不断把最早出现移动的坐标往后推。
