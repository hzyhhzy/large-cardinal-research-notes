# 62　先选高度，再接收该处的任意问题

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

[第 61 篇](61-one-bit.zh-CN.md)为每种颜色各取一个高度。下面让同一个高度承受所有在该处提出的颜色，并要求颜色向上的延长和全部初等作用相容。

## 一　规则

沿用第 61 篇第二节。给定 $Q\subseteq V_L$，说一张表在 $\lambda$ 处**通过 $Q$ 测试**，意思是

* 表满足[第 56 篇](56-many-dictionaries.zh-CN.md)第一节的条件，采用 $\operatorname{Inc}(L)$ 的全作用。每行对带先前各行记录、$Q$ 和 $\mathrm{Tr}^Q$ 的结构初等。
* $\lambda\in D_0$ 且对每个 $\xi<\lambda$ 有 $E^{L,Q}(\lambda,D_\xi\cap\lambda)$。测试允许任意 $X\subseteq V_\lambda$ 作输入，公式在同一个 $(V_L,\in,Q)$ 判断。

**新条件 $B^+(L)$。** $L$ 封闭，且

$$
\forall Q\subseteq V_L\ \exists \lambda<L\
\forall P\subseteq V_\lambda\ \exists \bar P\subseteq V_L\
\exists\mathcal A\qquad
\bar P\cap V_\lambda=P,\quad
\mathcal A\text{ 在 }\lambda\text{ 处通过 }(Q,\bar P)\text{ 测试}.
$$

双谓词按标签打包。各次存在均为普通存在量词，没有对全体输入的选择函数。允许 $\bar P$ 和整张表随 $P$ 改变。这个自由度必要。若先固定第一行，它有作用在 $V_\lambda$ 内移动某个序数。拿单元素谓词点名这个序数，固定的表便无法继续。

## 二　较小高度满足上一整条公理

**定理。** $B^+(L)$ 蕴涵 $B(L)$。而且对每个 $Q$ 所取得的 $\lambda$ 都有

$$
B(\lambda),\qquad V_\lambda\prec V_L,\qquad
V_\lambda\models\mathrm{ZF}+\text{“有无界多个 }s\text{ 满足 }B(s)\text{”}.
$$

把指定的闭无界集写入 $Q$ 可以使 $\lambda$ 落在其中。

**证明。** 取空的 $P$，忘掉新谓词即可得到 $B(L)$ 的等价式。固定 $Q,\lambda$。任意给定 $\lambda$ 上的二色函数 $c$，将其等于 1 的输入对编码为 $P\subseteq V_\lambda$，取对应的 $\bar P$ 及一张表。在 $L$ 以下令 $\bar c(v,X)=1$ 当且仅当输入对属于 $\bar P$，其余填零。对 $v<\lambda$ 这正是 $c$。

如[第 61 篇第三节](61-one-bit.zh-CN.md)把各行截到 $\lambda$，低处得到保持 $c$ 的初等作用。令 $\mathcal D$ 按行号编码 $D_\xi\cap\lambda$，$\xi<\lambda$。原表在 $\lambda$ 处对每个 $\xi$ 的测试特别能检验 $\bar c$ 等于指定一色。于是 $(V_L,\in,Q,\bar P)$ 满足

$$
\forall \xi<\lambda\ \forall X\subseteq V_\lambda\
\exists t\in\mathcal D_\xi\quad
\bar c(\lambda,X)=\bar c(t,X\cap V_t).
$$

给这整句加上每个 $\mathcal D_\xi$ 在 $\lambda$ 平稳的要求，用输入 $\mathcal D$ 向第零行反射，得到 $\mu\in D_0\cap\lambda$ 满足各行的平稳性及

$$
\forall \xi<\mu\ \forall X\subseteq V_\mu\
\exists t\in D_\xi\cap\mu\quad
c(\mu,X)=c(t,X\cap V_t).
$$

现在两处颜色都已在原来给定的低处范围内。故得到 $B(\lambda)$。

第零行给 $V_\lambda\prec V_L$。在 $V_L$ 中，关于 $\lambda$ 的 $B(\lambda)$ 是对集合的正确判断。任给界 $\gamma<\lambda$，在 $V_L$ 中用 $\lambda$ 见证 $\exists s>\gamma\,B(s)$，再传到 $V_\lambda$。最后的闭无界要求同第 61 篇。证毕。

## 三　第一行还给出完整原像

记 $d=r^0_0$。第一行中令 $J$ 把 $d$ 送到 $\lambda$。因它保持 $\bar P$ 和 $Q$，有

$$
J(P\cap V_d)=P,\qquad J(Q\cap V_d)=Q\cap V_\lambda.
$$

若再给任意足够大的 $b\in D_0$，令递增下标映射把 $0$ 送到 $\lambda$，把 $\lambda$ 送到 $b$，则同一张图还满足

$$
J(P)=\bar P\cap V_b .
$$

在 $\lambda$ 以前取 $i\mapsto\lambda+i$，在 $\lambda+\zeta$ 处取 $b+\zeta$ 即可，因 $b>\lambda$ 是初始序数。任意给定的 $p\in V_\lambda$ 可先用另一个标签一同打包进 $P$。此时 $p$ 在 $J$ 的值域中且秩小于 $J(d)$，必已在 $V_d$ 并被固定。

这与[双图返回](../extensions/52-two-images.zh-CN.md)有交叉。这里没有要求任意 $x\in V_L$ 一定落在同一张图的 $J[V_\lambda]$ 中。尚未证明该覆盖要求，也未证明候选本身相容。
