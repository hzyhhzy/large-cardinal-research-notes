# 43　由相同坍缩的初等副本有向覆盖一个奇异高度

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

换一个问题。把整个 $V_\rho$ 看作许多初等子结构的并，每个子结构作传递坍缩后都是**同一个**较低秩段 $V_\delta$。任何两个子结构可同时放进更大的一个。在子结构之间的包含关系上，自嵌入会自己出现。这里不预设一行自嵌入，不预设各行的比较，也不用先给超滤。

## 43.1　定义

令 $\delta$ 是封闭高度，$\rho>\delta+\omega$ 是极限序数。一份覆盖 $\mathcal A$ 是由 $V_\rho$ 的初等子结构组成的集合，满足：

1. 对每个 $M\in\mathcal A$，有 $\delta\in M$，其传递坍缩为 $V_\delta$，$M\cap V_\delta=V_{d_M}$，其中 $d_M<\delta$ 是封闭高度。另要求 $M\cap\rho$ 在 $\rho$ 中无界。
2. $\bigcup\mathcal A=V_\rho$，且每两个成员都有一个按包含共同扩大的成员。

这是**裸覆盖**。可另加局部对称条件：

3. 对每个 $M\in\mathcal A$，在 $V_\rho$ 上逐点固定 $M$ 的初等自嵌入能把 $d_M$ 送到 $\delta$ 中无界多的地方。

称加上第 3 条的为**对称覆盖**。这里只要求无界就够。没有要求把这些嵌入选成一张表，没有要求每个跳跃是更大副本的临界点，亦未将每个子结构的稳定子交起来。

下述推导均在 ZF 中。设 $e_M:V_\delta\to V_\rho$ 为对应的逆坍缩图。它由 $M$ 唯一确定，其临界点为 $d_M$，且 $e_M(d_M)=\delta$。

## 43.2　两个高度和各个更低临界点

裸覆盖已经给出

$$
\operatorname{cf}\rho=\delta,\qquad V_\delta\prec V_\rho,\qquad
V_{d_M}\prec V_\delta\quad(M\in\mathcal A).
$$

第一式因为 $e_M[\delta]$ 严格递增、在 $\rho$ 中共尾，而 $\delta$ 正则。特别地，$\rho$ 是奇异序数。$V_\rho$ 满足 ZF，因为任何一个 $e_M$ 都是初等图且 $V_\delta$ 满足 ZF。

给定 $x\in V_\delta$，取 $M$ 含 $x$，则 $x\in V_{d_M}$，故 $e_M(x)=x$。用有限元组打包后，任意带 $V_\delta$ 参数的公式在 $V_\delta,V_\rho$ 都同真值。因此这里是按包含的初等子结构关系。再把 $e_M$ 限制到 $V_{d_M}$，用 $e_M(d_M)=\delta$ 即得最后一式。

若 $M\subseteq N$，令

$$
g_{MN}=e_N^{-1}\circ e_M:V_\delta\to V_\delta .
$$

它是初等自图，且 $g_{MP}=g_{NP}g_{MN}$ 对 $M\subseteq N\subseteq P$ 成立。若 $d_M<d_N$，则 $\operatorname{crit}g_{MN}=d_M$ 及 $g_{MN}(d_M)=d_N$。对任意固定的 $M$ 和任给 $p\in V_\rho$，

$$
\{d_N: M\subseteq N\in\mathcal A,\ p\in N\}
$$

在 $\delta$ 中平稳。事实上，把任意闭无界集 $C\subseteq\delta$ 和 $p$ 同时放进延伸副本 $N$。$N$ 认为 $C$ 无界，故 $C\cap d_N$ 在 $d_N$ 中无界。闭性给 $d_N\in C$。

还有一个不能忽略的差别。以上所得 $g_{MN}$ 的临界点与像很丰富，却没有推出它保持 $M$ 中的各个高秩对象。第 3 条是另一个要求。

## 43.3　对称覆盖把任何关于该高度的真命题压到较低的临界点

设 $\mathcal A$ 是对称覆盖，$A\subseteq V_\delta$。给定任意传递集 $T\in V_\rho$ 含 $\delta$，任给闭无界集 $C\subseteq\delta$。取 $M$ 同时含 $A,T,C$，记 $d=d_M$。

由第 3 条，存在 $j:V_\rho\to V_\rho$，临界点 $d$，逐点固定 $M$，且 $d\in C$。最后一点的理由是若 $d\notin C$，则 $C\cap d$ 有界，$C$ 中第一个大于等于 $d$ 的元素会被全部稳定子固定，从而界住 $d$ 的所有像。故 $j|T$ 是 $T$ 的初等自嵌入。此限制是 $V_\rho$ 中一个集合。

同一个 $d$ 还满足

$$
\boxed{
(V_\rho,\in,d,A\cap V_d)\equiv_{V_d}(V_\rho,\in,\delta,A).
}
$$

这里下标表示允许来自 $V_d$ 的任意有限元组作参数。先用 $e_M$ 将右边的真值拉回 $V_\delta$，其中 $A$ 的原像是 $A\cap V_d$，再用按包含的 $V_\delta\prec V_\rho$。这种等价是对一切固定公式的实际真值等价，不假定 $V_\rho$ 中有自己的全真值谓词。

尤其是，只要给定有限多个公式、同时给定来自 $V_\delta$ 的有限多个参数，便可令同一个临界点保持这些公式关于高度的全部判断。额外参数直接放入 $M$ 中即可。这是比只找一个更低临界点强得多的结论。

## 43.4　一次得到整个自下标层级

沿用[原递归 $P_\alpha$](../early/diagonal.zh-CN.md)。有

$$
V_\rho\models P_\delta(\delta),\qquad
V_\delta\models P_{d_M}(d_M)\quad(M\in\mathcal A).
$$

对 $\alpha\le\delta$ 作外部归纳。零层和极限层按定义。若 $\alpha<\delta$ 且 $V_\rho\models P_\alpha(\delta)$，给定任意 $T,C$，按第 3 节取 $M$，还要求 $\alpha\in M$，故 $\alpha<d_M$。真值等价给 $V_\rho\models P_\alpha(d_M)$。这恰为后继层要求。对递归本身，在 ZF 中用给定序数长的递归记录表达即可。最后对 $P_x(x)$ 这一项应用 $e_M$。

于是 $V_\delta$ 是满足 ZF 且有无界多个自下标见证的集合模型。在外面看，这批见证甚至含一个平稳子集。

还能重复整个操作。若 $R(x)$ 是一个固定公式，且 $V_\rho\models R(\delta)$，从 $R$ 出发定义 $R_0=R$，每一后继轮要求上一轮的见证作为临界点，每一极限轮要求全部前轮。相同归纳给 $V_\rho\models R_\delta(\delta)$。例如取 $R(x)=P_x(x)$，立即得到下一次自下标，再重复任意预先给定的有限轮。这是一个统一的反射框架，不能把它误读为存在某个非空的集合 $B\subseteq\delta$，其中每个点都还能向 $B$ 中更低的点取见证。后一要求与 $B$ 中最小元素冲突。

## 43.5　再次提高覆盖的外部高度

若相同 $\delta$ 在两个高度 $\rho_0<\rho_1$ 各有对称覆盖，且 $\rho_0+\omega<\rho_1$，则第一份覆盖及有关判断都属于 $V_{\rho_1}$，且在其中正确。因 $V_\delta\prec V_{\rho_1}$，得到

$$
V_\delta\models\text{“存在一份对称覆盖”}.
$$

反方向的风险也很清楚。若每一份覆盖都自动给出更高的第二份，则取最小能有对称覆盖的 $\delta$ 就会矛盾。本篇没有从单份覆盖推断第二份存在。

## 43.6　为何考虑奇异高度

若有[第 42 篇](42-high-collapses.zh-CN.md)的 $e$，令 $\rho=\sup e[\delta]$，则 $e|V_\delta$ 正是一份单独的副本，且

$$
V_\rho\prec V_{e(\delta)}.
$$

证明如下。对任一公式，若 $V_\delta$ 对来自 $V_r$ 的某些参数有见证，可由收集和取秩在 $\delta$ 内给这些参数的所需见证一个统一高度上界 $s<\delta$。这里取所有可行见证秩的最小值后统一取上界即可。把这一判断沿 $e$ 搬运，得到 $V_{e(\delta)}$ 中对 $V_{e(r)}$ 中**所有**合格参数的见证都有界于 $e(s)$。$e(r)$ 在 $\rho$ 中共尾，故按 Tarski–Vaught 判据即得初等性。

由此 $e[V_\delta]\prec V_\rho$，且逆坍缩的像对 $\rho$ 共尾。若还有第 41 篇的 $\mathsf S(\delta)$，该副本就有逐点稳定子的大轨道。这个来源只给一个副本，**没有证明它能扩充成有向覆盖**。第 1 节的条件是独立候选。
