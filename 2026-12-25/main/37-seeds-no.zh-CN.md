# 37　不能把同类的所有点都补齐

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

取[第 32 篇](32-range.zh-CN.md)的一份向外图和吸收行。设 $H=e(h)$，对 $\alpha<H$ 记录它对原有 $X\subseteq h$ 的判断

$$
U_\alpha=\{X\subseteq h:\alpha\in e(X)\},\qquad
D_e=\{\alpha<H:U_\alpha=U_h\}.
$$

于是 $h\in D_e$、每个 $b_i=k_i(h)$ 都在 $D_e$。$D_e$ 甚至属于 $e(U_h)$，见[小源取交法](../obstructions/02-small-source.zh-CN.md)，也可直接把 $H$ 依照其对 $e(X)$ 的答案分为少于 $H$ 块。

一个自然想法是让每个 $\alpha\in D_e$、$\alpha>h$ 都能作为某个 $k_i(h)$ 出现。以下证明**哪怕只要求在一个闭无界集上做到，也会矛盾**。

## 最短反证

假设有这样的记录。取所有合格记录中最小的 $h$。令 $C\subseteq H$ 闭无界，$D_e\cap C\setminus(h+1)$ 中所有点都被覆盖。跳跃函数 $b$ 严格递增。再交上它的闭包点所成的闭无界集，于是每个足够大的被要求覆盖的点 $\lambda$ 都满足 $b_\lambda=\lambda$。因为若 $\lambda=b_i$，则 $i\le\lambda$，而 $i<\lambda$ 会违反闭包性。因此 $S=\{i:b_i=i\}$ 属于 $e(U_h)$。

对一个充分大的 $\lambda\in S$，要求 $\lambda$ 同时是 $C$ 的极限点。取 $h+\omega<\gamma<\lambda$ 且 $\gamma+\omega<\lambda$。用

$$
e'=k_\lambda\restriction V_{\gamma+\omega},\qquad
k'_i=k_i\restriction V_{k_\lambda(\gamma)}\ (i<\lambda).
$$

由吸收，仍有逐点固定像和全部基本条件。又对每个 $X\subseteq h$，

$$
e'(X)=e(X)\cap\lambda,\qquad
D_{e'}=D_e\cap\lambda.
$$

所以 $C\cap\lambda$ 上要求覆盖的点全部已由截短后的行覆盖。若定义中还要求端点平稳，对新的记录重复第一段即可，$D_{e'}$ 属于 $k_\lambda(U_h)$。

这样 $V_H$ 看到一份完整的合格记录，其源高度为 $h$。沿 $e$ 拉回得 $V_h$ 看到某个 $d<h$ 有合格记录。所有图和参数本身属于 $V_h$，计算涉及有界的真实秩段、其满足关系和子集，因此它在外部也合格。矛盾。

## 后果

每份基本记录都有平稳多个 $\alpha\in D_e$ 从未作为任何 $k_i(h)$ 出现。这个结论连端点集的平稳性都不用。相应地，若第 34 篇的 $D^\circ$ 成立，则 $D_e$ 中遗漏的点组成一个**平稳而测度为零**的集合。这个差异使得从闭无界覆盖改为单个测度上的覆盖不再是等价改写。
