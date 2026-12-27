# 68　精确移动自动给出相容分支和同时平稳反射

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

仅用[第 66 篇](66-exact-and-lift.zh-CN.md)的第一条。对每个 $P\subseteq V_L$ 有平稳多个封闭高度组成的 $T$，对任意 $\lambda<\nu$ 属于 $T$ 和 $x\in V_\lambda$，有保持 $P$ 的初等自图 $j$ 把 $\lambda$ 送到 $\nu$，满足 $j[\lambda]\subseteq\lambda$，且 $j(x)=x$。最后一点由低处谓词标记单点给出。

## 68.1　标签形成同一分支

任给序列 $A_\xi\subseteq V_\xi$（$\xi<L$），把关系 $x\in A_\xi$ 编入 $P$。对 $\lambda<\nu$ 属于 $T$，逐个固定 $x\in V_\lambda$，就得

$$
A_\lambda=A_\nu\cap V_\lambda .
$$

注意这些 $x$ 可以分别用不同的图。取 $A=\bigcup_{\lambda\in T}A_\lambda$，则

$$
S_A=\{\xi<L:A_\xi=A\cap V_\xi\}
$$

包含 $T$。

而且对任意 $\lambda\in T$，$S_A\cap\lambda$ 平稳。取更高 $\nu\in T$，对应任一张保持 $P$ 的图都满足

$$
j(S_A\cap\lambda)=S_A\cap\nu,
$$

因为左边小集合用 $A_\lambda$ 和给定序列在 $\lambda$ 以下的部分就能定义，且 $j(A_\lambda)=A_\nu$。若有闭无界 $E\subseteq\lambda$ 避开 $S_A$，由 $j[E]$ 在 $\lambda$ 共尾，$\lambda\in j(E)$。但 $\lambda\in S_A\cap\nu$，矛盾。

## 68.2　反射任何一整族高处集合

更一般地，把任意一族 $B_x\subseteq L$（$x\in V_L$）同时编码进高谓词。对所有 $\lambda\in T$ 和 $x\in V_\lambda$，

$$
\lambda\in B_x\ \Longrightarrow\
B_x\cap\lambda\text{ 平稳}.
$$

取固定 $x$ 的图，$j(B_x\cap\lambda)=B_x\cap\nu$，重复上一节即可。因而不能靠这样一族集合覆盖所有合格高度，使每个高度 $\lambda$ 都落在某个不在 $\lambda$ 自身反射的 $B_x$ 中，且 $x\in V_\lambda$。

例如，若有一个按 $V_L$ 编号的集合族，每个成员都是不在自身各点反射的集合，并且每个平稳集都同其中一个成员有平稳交，就已同精确移动冲突。关键是要有**同一张能按低参数读取的表**。只知道每个平稳集各自有一个不反射的平稳子集，不足以作这个推论。

## 68.3　可指定下压见证落点

在原精确移动规则下，给定 $\lambda\in T$、$x\in V_\lambda$，且 $\lambda\in B_x$，则[第 61 篇](61-discontinuity.zh-CN.md)里 $V_L$ 认为 $H(\delta,\lambda)$ 的那条证明，可将低处见证 $\mu$ 进一步限制在 $B_x$ 中。具体地，取 $\nu\in T$ 高于这次输入中的 $\chi$ 和真值编码所需余量。低处谓词同时标记 $x$ 及原有输入。在搬运后的挑战中， $\lambda\in j(B_x\cap\lambda)$，且与每个事先给出的闭无界集的像相交。证毕。

## 68.4　对第二条的必要限制

固定[第 66 篇](66-exact-and-lift.zh-CN.md)中的 $\theta$。称 $D\subseteq\theta$ 为正，若对于任意 $A\subseteq V_\theta$，有某个 $\lambda\in D$ 和某个低处谓词 $R$ 使自由延拓成立，且 $V_\lambda(R\oplus Q)$ 对每个 $Q$ 和每个规定临界点范围都有适用自图。后一个要求防止空真，原来的 $T$ 上已由精确移动保证。

每个正集都平稳。给定闭无界 $E\subseteq\theta$，取 $A=E$。与第 62 篇一样，低处可固定任何单个参数，故 $(V_\lambda,E\cap\lambda)\prec(V_\theta,E)$，从而 $\lambda\in E$。

还可令 $A$ 同时编码 $D$。因为 $j(D\cap\lambda)=D\cap j(\lambda)$ 且 $\lambda\in D$，所以 $D\cap\lambda$ 平稳。这说明 $D$ 中有平稳多个自身反射点，且不在 $D$ 自身反射的点组成的子集不是正集。它不能直接证明 $D$ 在某一点**按本节的正性**反射。

这里最后的区分很重要。若对给定 $T$ 强求 $T$ 的每一个平稳子集都正，取 $D=\{\mu\in T:T\cap\mu\text{ 不平稳}\}$ 即可反证。它平稳的证明如下。若有闭无界 $E$ 避开 $D$，取 $T\cap E$ 的最小元素 $\mu$。若 $\mu$ 不是 $E$ 的极限点，这一步还不能反证。改取 $T\cap\operatorname{acc}(E)$ 的最小元素 $\nu$，并注意 $T\cap\nu$ 平稳，因此遇到 $\operatorname{acc}(E)\cap\nu$，这就矛盾。这里 $T$ 的元素是不可数正则高度，所以 $\operatorname{acc}(E)\cap\nu$ 闭无界。每个 $\mu\in D$ 处的 $D\cap\mu$ 自然也不平稳。
