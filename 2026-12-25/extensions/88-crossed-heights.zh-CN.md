# 88　两张向外图在不同高度接力

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

前一条[有限轨道方案](86-orbits-collapse.zh-CN.md)能由已有图的应用和复合产生。这里的改动发生在它们不能自动控制的位置。第二张图的整个秩段要落在第一张图的目标内，但其源又高过第一张图对全部较小序数的像。这让原来只对一个谓词取得的回答，可以在较小的高度应对每个新输入。

以下仍是候选公理与条件定理，未证明相容。文中的“保持”可按[第 87 篇](87-club-and-predicate.zh-CN.md)中的任何一种读法。

## 88.1　定义

设 $\lambda$ 封闭。每给 $P\subseteq V_\lambda$、闭无界 $C\subseteq\lambda$ 和 $\theta\ge\lambda+\omega$，有两张初等图

$$
e:V_\theta\to V_\eta,\qquad d:V_\tau\to V_\sigma.
$$

它们有共同临界点 $\kappa\in C$、共同第一像 $\lambda$，并在 $V_{\kappa+1}$ 上相同。以 $F$ 记这个共同限制。要求

$$
\boxed{\quad e[\lambda]\subseteq\tau<d(\lambda)<\sigma<e(\lambda),\qquad
 e(\lambda)>\theta.\quad}
\tag{1}
$$

$e[\lambda]$ 是逐点像，因而 (1) 要求 $e(\xi)<\tau$ 对每个 $\xi<\lambda$ 成立。$\tau$ 与 $\theta$ 没有另外的大小规定。

最后，对于无界多个 $i<\lambda$，分别有初等自图 $j_i:V_\lambda\to V_\lambda$，临界点 $\kappa$，$j_i(\kappa)=i$，且保持 $P$ 以及每一个 $F(X)$，$X\subseteq V_\kappa$。在这里 $F(X)$ 是 $V_\lambda$ 上的谓词。没有要求每张 $j_i$ 固定作为函数的 $F$，也没有要求其固定其他目标 $m$。称整条公理为 $X_2(\lambda)$。

作为标尺，删去 $d$，只留一张 $e$，仍要求 $e(\lambda)>\theta$ 并保持其余低处条件，称为 $X_1(\lambda)$。

## 88.2　不需再写的两个等式

先由 $j_i$ 保持 $F(X)$ 及 $F(X)\cap V_\kappa=X$，得

$$
j_i(X)=F(X)\cap V_i .
\tag{2}
$$

再代入 $X=P\cap V_\kappa$。因为 $j_i$ 也保持 $P$，有 $F(X)\cap V_i=P\cap V_i$。无界多个截段如此，故

$$
F(P\cap V_\kappa)=P.
$$

特别地

$$
X_2(\lambda)\ \Rightarrow\ X_1(\lambda)\
\Rightarrow B_1(\lambda)\ \Rightarrow R(\lambda)+N_0(\lambda).
$$

相关定义见[第 83 篇](83-height-change.zh-CN.md)和[第 84 篇](84-two-scales.zh-CN.md)。

## 88.3　一份回答推出较低的完整单图公理

**定理。** 在 $X_2(\lambda)$ 下，每个实际共同临界点 $\kappa$ 都满足

$$
\boxed{V_\lambda\models X_1(\kappa),\qquad X_1(\kappa).}
$$

取任意 $Q\subseteq V_\kappa$、闭无界 $D\subseteq\kappa$ 和 $\kappa+\omega\le\gamma<\lambda$。通过

$$
e\restriction V_\lambda:V_\lambda\to V_{e(\lambda)}
$$

把该输入搬到 $\lambda$。在目标中，它变成

$$
F(Q),\quad F(D),\quad e(\gamma).
$$

因为 $D$ 闭无界且 $F$ 在 $\kappa$ 以下逐点不动，所以 $\kappa\in F(D)$。

所需外图直接取 $d$ 限制在 $V_{e(\gamma)}$ 上。(1) 给出 $e(\gamma)<\tau$，所以这张图有足够长的源，并把 $\lambda$ 推到 $e(\gamma)$ 以上。同时 $\sigma<e(\lambda)$，所以限制和真值检验都在 $V_{e(\lambda)}$ 内。它在 $V_{\kappa+1}$ 上仍是 $F$。低处自图则继续用原来那些 $j_i$。它们本就保持 $F(Q)$ 及所有 $F(X)$。这些图的秩同样留在 $e(\lambda)$ 内。

于是 $V_{e(\lambda)}$ 对该输入见到整份 $X_1$ 回答。沿 $e$ 拉回即得 $V_\lambda\models X_1(\kappa)$。最后 $\lambda$ extendible，由 [83.3](83-height-change.zh-CN.md) 的同一论证得到外部的 $X_1(\kappa)$。

因为最初的 $C$ 任意，得到

$$
V_\lambda\models\mathrm{ZF}+\text{“有无界多个 }X_1\text{ 高度”。}
$$

其中每个高度再支持[第 84 篇](84-two-scales.zh-CN.md)的多重外移和 totally Reinhardt 下界。$X_2$ 的定义本身只用了两个不同的外图和低处的自图，没有把单图理论的模型写成附加公理。

## 88.4　哪些更强要求已经危险

* 若要求 $j_i$ 也把 $F$ 所带的所有下一阶超滤整体作为参数保持，在 $\lambda$ 本身是向外图临界点的情形要先过[可数参数检验](../main/63-countable-test.zh-CN.md)。现在的 $F$ 只在 $V_{\kappa+1}$ 上定义。
* 本篇的局部条件推出 $j_i(j_m(X))=F(X)\cap V_{j_i(m)}$。只有在 $j_i(m)=m$ 时，才能把这一式当成普通吸收。不得默认此等式。
* 证明 $X_1(\kappa)$ 的那步中，图 $d$ 已经在目标 $V_{e(\lambda)}$ 内用掉。如果想原样证明 $X_2(\kappa)$，还需要在 $d(\lambda)$ 以下找到另一张交叉图。先前的 $e$ 不能担任这个角色。
* 仅仅把 $d$ 改为 $e$ 的限制没有效果。这样的限制仍把 $\lambda$ 送到同一个 $e(\lambda)$，不可能有 (1) 的严格间隔。

最需要继续核查的地方是，在共同 $F$ 已可被无界多个低处自图逐个谓词保持时，是否能利用 (1) 自动恢复本应缺失的高阶测度不动性。
