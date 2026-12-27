# 36　固定一个正规测度后仍能对所有 OD 目标同时提升

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [35](35-simultaneous-promotion.md) 的参数与固定 $x,c,\delta,\mathcal H_x$。下文用 $d$ 表示临界点恰为 $c$ 的 $d\in\mathcal H_x$。对这样的 $d$ 有 $c<d(c)<\delta$。

## 1　提升的临界点可有大像

对任一 OD 参数 $Q$ 及 $\mu<\delta$，存在 $d$ 使 $C=d(c)>\mu$，且对任意高的域，能找到临界点为这**同一个** $C$，固定 $Q,x,G(x)$ 和 $p$，并把 $C$ 送到 $\delta$ 内任意高处的真图。可以先给两个下界，即域高下界和 $C$ 的像的下界。

证明用 [35 §1](35-simultaneous-promotion.md) 的任意高延拓形式，令目标参数包括 $Q,\mu$。对每个 $h\in\mathcal H_x$，所获高图的低限制为 $(d\restriction V_b)\cdot(h\restriction V_b)$。对临界点为 $c$ 的 $h$，其临界点和临界点的像分别为

$$
                   d(c)=C,\qquad d(h(c)).
$$

$h(c)$ 在 $\delta$ 中无界，由 [35 §3](35-simultaneous-promotion.md)。其中 $h=d$ 的情形和固定 $\mu$ 保证 $C>\mu$。这里所有高图可要求同一域高。具体地，先把任意高界 $\rho$ 纳入目标参数，或者使用下节定义的联合性质，令整张实现表在同一高度出现。定下 $d$ 后不保证每个指定的精确域高都适用。

## 2　同时固定低秩标签

记 $P(d,Q)$ 为如下要求。任意高处均有一个共同的高度，使每个 $h\in\mathcal H_x$ 的低图 $(d\restriction V_b)\cdot(h\restriction V_b)$ 都能延拓成这个高度的真图，固定 $Q,x,G(x)$。不要求所有高度的实现彼此相容。给定 $Q,\mu$，存在 $d$ 使 $P(d,Q)$ 且 $d(c)>\mu$。这是 [35 §1](35-simultaneous-promotion.md) 的同域高版本。若逐个候选 $d$ 都失败，取每个失败的最小高度界再取共同上界，直接违反该节的任意指定高秩版本。这也补充说明了第 1 节的同域高要求。

固定任意 $\zeta<\delta$，及一个 OD 指派 $d\mapsto z_d\in V_\zeta$。则有单个 $z\in V_\zeta$ 满足

$$
     \forall Q\in\mathrm{OD}\quad\forall\mu<\delta\quad
       \exists d\quad
       \big[z_d=z,\ d(c)>\mu,\ P(d,Q)\big].                     \tag{1}
$$

证明中不预设对 $V_\zeta$ 的良序。假设结论不成立。对每个 $z\in V_\zeta$，用最小的序数代码选取一个坏的 OD 参数 $Q_z$ 和对应的最小坏界 $\mu_z$。可用 [34 §3](34-uniform-seed-prediction.md) 的序数解码。整个表 $T:z\mapsto(Q_z,\mu_z)$ 是 OD 的。

先说明 $\sup_z\mu_z<\delta$。取高处固定 $T,\delta$、临界点在 $(\zeta,\delta)$ 中的真图。用有限序数标记引理，同时固定 $T$ 的定义及所需秩段。它逐点固定 $V_\zeta$，因而固定每个 $\mu_z$。由 [35 §3](35-simultaneous-promotion.md) 的固定点计算，这些序数都小于它的临界点。

对目标参数 $T$ 取满足 $P(d,T)$ 且 $d(c)>\max(\zeta,\sup_z\mu_z)$ 的 $d$。对任意 $h\in\mathcal H_x$，相应高图的临界点 $d(\operatorname{crit}h)\ge d(c)>\zeta$，所以固定 $T$ 时也固定每个 $Q_z$。特别 $P(d,Q_{z_d})$ 成立，且 $d(c)>\mu_{z_d}$，矛盾。

## 3　一个固定的正规测度

令

$$
                    U_d=\{A\subseteq c:c\in d(A)\}.
$$

这是 $c$ 上的非主正规测度，由临界点的标准种子计算即得。该指派是 OD 的，且值在 $V_{c+3}$ 内。用 (1) 得到一个单个的 $U$。即使同时要求 $U_d=U$，第 1 节的结论仍然对所有 OD 目标和所有 $\mu<\delta$ 成立。

还能使每个高图在其临界点 $C$ 上导出的正规测度都是 $d(U)$。只把第 1 节中的 $h$ 限制到 $U_h=U$ 的那批即可。由 (1) 它们的 $h(c)$ 仍然在 $\delta$ 中无界。其应用低图在 $C$ 上导出的测度恰为 $d(U_h)$，这只查 $V_b$ 中给定的图、幂集和种子。

固定 $U$ 不给出固定 $d$，也没有把 $d(U)$ 固定为与 $Q,\mu$ 无关的同一对象。这里没有把 $U$ 写成某个 $d(g)(c)$，所以没有得到测度的自包含。
