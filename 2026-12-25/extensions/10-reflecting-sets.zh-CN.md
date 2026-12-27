# 10　把倒计时放到反射集上

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这里沿用[第 9 篇](09-boards.zh-CN.md)的钟。无需把大基数名称写进新游戏。可以直接规定「什么样的一批位置值得保留」。每个回合都要求在仍能保留的所有这些位置集上各自严格下降。

## 10.1　逐次反射平稳性

对封闭高度 $H$、$S\subseteq H$ 和 $\alpha\le H$ 定义 $R_\alpha(H,S)$。

* $R_0(H,S)$ 表示 $S$ 在 $H$ 中无界。
* $R_{\alpha+1}(H,S)$ 表示对平稳多个封闭 $d\in S$，有 $\alpha<d$ 和 $R_\alpha(d,S\cap d)$。
* 极限时要求此前各项都成立。

写 $R_*(H,S)$ 表示 $R_H(H,S)$。整张表只涉及 $H$ 以下的位置及其截段。为固定 $S$ 计算所有 $R_\alpha(d,S\cap d)$，只需一张由序数对组成的真值表，按 $\alpha$ 递归即可。这件事在 $V_{H+\omega}$ 中绝对。记 $R_\alpha[H]=\{S:R_\alpha(H,S)\}$，星号同理。

在 $R_{\alpha+1}$ 棋盘上，取符合后继条件的最小 $d$，就能截取一个 $R_\alpha$ 棋盘上的钟。故

$$
M(L,R_{\alpha+1}[L])\Longrightarrow
V_L\models\exists d>\alpha\ M(d,R_\alpha[d]).
$$

若 $\lambda\le L$ 为非零极限，想处理其中某个 $\alpha<\lambda$，直接使用其 $R_{\alpha+1}$ 条件即可。按截取定理中先统一坏参数的做法得到

$$
M(L,R_*[L])\Longrightarrow
V_L\models\exists d\ \forall\alpha<d\ M(d,R_\alpha[d]).
$$

对固定 $\lambda<L$ 也能将右端改为 $d>\lambda$ 和 $\forall\alpha<\lambda$。这些存在量词都指封闭高度。$R_0$ 的结论已经是上一章给无界长度元组放钟的规则。

## 10.2　反射一整个结构

下一个限制把平稳性的逐次反射换成集合结构的全部一阶真值。对 $\eta<H$ 设

$$
u(H,\eta)=H+\omega\cdot(\eta+1).
$$

这里保留每步 $\omega$ 层余量，只为容纳满足关系及有限元组编码。

称 $E_\eta(H,S)$ 成立，如果对于每个 $A\subseteq V_H$，下列封闭 $d\in S$ 组成 $H$ 中的平稳集。要求 $\eta<d$，并且

$$
\begin{aligned}
&(V_{u(d,\eta)},\in,d,S\cap d,A\cap V_d)\\
&\qquad\equiv_{V_d}
(V_{u(H,\eta)},\in,H,S,A).
\end{aligned}
$$

记号 $\equiv_{V_d}$ 的含义是对任意一阶公式及任意来自 $V_d$ 的有限参数表，两边真值相同。额外列出的 $d,S\cap d,A\cap V_d$ 和 $H,S,A$ 分别是三个对应常元。两边不要求通过包含关系构成初等子模型。仍写 $E_\eta[H]=\{S\subseteq H:E_\eta(H,S)\}$，并写 $E_*[H]=\bigcap_{\eta<H}E_\eta[H]$。

以下两项编码说明会反复用到。

1. 若 $\xi<\eta<H$，则在 $V_{u(H,\eta)}$ 内，$E_\xi(H,S)$ 有统一的正确判定。因为真值表、全部公式代码、有限元组和满足关系的递归条件，连同秩段 $V_{u(H,\xi)}$ 本身，都能放进再向上有限多层。具体而言，$u(H,\xi)$ 是极限，有限项赋值的每个代码都在 $V_{u(H,\xi)}$ 内，整张表是其子集。所有 $A\subseteq V_H$ 和 $H$ 上的全部闭无界集也都在场。秩段和序数运算的递归图只需同样有限余量。
2. 对于 $\xi<\eta$，在 $E_\eta$ 中任取一个合格 $d$。两边都可用首个常元和低参数 $\xi$ 定义较低秩段 $V_{u(-,\xi)}$。把公式量词相对化到这一秩段，便知同一个 $d$ 对同一个 $A$ 也满足 $E_\xi$ 的真值要求。因此 $E_\eta[H]\subseteq E_\xi[H]$。

## 10.3　真值反射给出什么

**第一步。** 若 $E_0(H,S)$ 成立，则 $R_*(H,S)$ 成立。只需取 $A=\varnothing$ 及其平稳多个合格 $d$。由归纳，假设 $R_\alpha(H,S)$ 成立，$\alpha<H$。在 $d>\alpha$ 的每个合格位置，将这一判断传给低处，便有 $R_\alpha(d,S\cap d)$，因此 $R_{\alpha+1}(H,S)$ 成立。起点是无界性，极限是合取。更重要的是，全部 $R_\alpha$ 的合取有一张统一真值表，可以再把 $R_*(H,S)$ 作为一个公式传给每个合格 $d$。取最小这样的 $d$ 并截取 $S\cap d$，得到

$$
M(L,E_0[L])\Longrightarrow V_L\models
\exists d\ M(d,R_*[d]).
$$

**第二步。** 若 $E_{\eta+1}(H,S)$ 成立，已知 $E_\eta(H,S)$ 成立，而后者在前者比较的秩段中正确可判。故取 $A=\varnothing$ 的最小合格位置 $d$ 时，有 $E_\eta(d,S\cap d)$。这给出

$$
M(L,E_{\eta+1}[L])\Longrightarrow V_L\models
\exists d>\eta\ M(d,E_\eta[d]).
$$

**第三步。** 若 $E_*(H,S)$ 成立，则对给定 $\eta<H$ 使用 $E_{\eta+1}$ 即可。截取定理遂给出

$$
M(L,E_*[L])\Longrightarrow V_L\models
\exists d\ \forall\eta<d\ M(d,E_\eta[d]).
$$

以上各条只需左边通过刻度 $L$，右边均有外部平稳多个见证。

**第四步。** 想让较低位置本身就得到 $E_*$，使用一个更高的结构即可。定义 $E_\star(H,S)$，把第 2 节中 $u(H,\eta)$ 和 $u(d,\eta)$ 分别替换成 $u(H,H)$、$u(d,d)$，删掉 $\eta<d$ 一项。对每个 $\eta<H$ 作相对化，以及在首个常元以下对 $\eta$ 作一次统一全称量化，可知

$$
M(L,E_\star[L])\Longrightarrow V_L\models
\exists d\ M(d,E_*[d]).
$$

在这一条中，$u(H,H)$ 是 $H+H+\omega$。低一层公式随比较对象把 $H$ 换成 $d$，所以能对全部 $\eta<d$ 一起判断。

## 10.4　为什么要保留单独的上界问题

棋盘太稀疏时，可能根本没有任何合法回答能留下一个钟。即使集合论中某些平稳集能满足 $E_\star$，也不能自动断言它们与任意颜色的副本表同时存在。下一篇给出一个统一的充分条件，并且只取一张外部图。它依然是待审查的假设。此处的模型箭头均没有预设这个条件相容。
