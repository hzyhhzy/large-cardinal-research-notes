# 21　向外的测度能同时通过多少测试

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

> 后续进展见[最短反证](../obstructions/06-absorption-no.zh-CN.md)和[总表](Early-guide.zh-CN.md)。第二层末图及依赖它的加强均已被排除。本文保留原始推导，独立引理须按其实际前提使用。

沿用[两种下降](20-split-measures.zh-CN.md)的 $S(U), E(U), W\lhd U$。下文说明两种下降之间的精确关系，并提取出一种新的、中间层次的公理。

## 1　插入图给出的两条等式

假设 $S(U),E(U)$。预先指定两族测试

$$
X_x\subseteq H,\qquad z^x_\alpha\subseteq\mathcal P(\alpha)
\quad(x\in V_H,\ \alpha<H).
$$

它们可以编码为同一个 $V_H$ 上的谓词。令 $J$ 是保持这个谓词的作用。照第 20 篇第 3 节取 $v_\alpha$ 和 $U'=\Sigma_U v$。已知 $E(U')$，且 $o(U')<o(U)$。以下两式对**全部** $x$ 同时成立。

$$
X_x\in U'\ \longleftrightarrow\ X_x\in U,
\qquad
\Sigma_{U'}z^x=\Sigma_U z^x .
$$

证明时固定一个 $x$。在 $r_\alpha=\alpha$ 且 $\alpha>\operatorname{rank}(x)$ 处，图 $j=J_{\sigma_\alpha}$ 的临界点是 $\alpha$，保持两族测试，并固定 $x$。故

$$
X_x\cap\alpha\in v_\alpha
\ \longleftrightarrow\ \alpha\in j(X_x\cap\alpha)
\ \longleftrightarrow\ \alpha\in X_x.
$$

对任意 $X\subseteq H$，令 $L(X)=\{\beta<H:X\cap\beta\in z^x_\beta\}$。由于 $j(X\cap\alpha)\cap\alpha=X\cap\alpha$，有

$$
L(X)\cap\alpha\in v_\alpha
\ \longleftrightarrow\ \alpha\in j(L(X)\cap\alpha)
\ \longleftrightarrow\ X\cap\alpha\in z^x_\alpha .
$$

两式取 $U$ 判断即得结论。无须对所有 $x$ 取交。各个 $x$ 使用自己的尾段。此处 $j$ 可理解为原来的高处图，求 $v_\alpha$ 只用其低处限制。

因此对于第 20 篇第 2 节产生的 $W=\Sigma_U w$，只要把 $w$ 加入测试，就有

$$
W\lhd U'\lhd U,\qquad S(W),\ E(U'),\ S(U),\ E(U).
$$

第一处 $\lhd$ 的局部测度条件也成立，因为可把 $\{\alpha:w_\alpha\text{ 是测度}\}$ 加入测试。任意 $V_H$ 编号的一批已指定分解都可以一起插入。插入后仍未证明 $S(U')$。

## 2　一个中间原则

定义 $A^{\rm app}(H)$ 为存在 $U$ 满足 $S(U)$，且对每一列 $(X_x:x\in V_H)$ 都有一个满足 $E(U')$ 的测度，在整列上与 $U$ 等值。这里不要求 $U'\lhd U$，也不要求 $E(U)$。这一版本允许针对不同的测试选不同测度。

**模型定理。** 有

$$
A^\uparrow(H)\ \Longrightarrow\
V_H\models\mathrm{ZF}+\text{有无界多个 } A^{\rm app}\text{ 高度}.
$$

取 $E(U)$ 给出的 $e$，令 $B=e(H)$。证明 $V_B\models A^{\rm app}(H)$。首先 $S(U)$ 可以直接限制到 $V_B$。给定 $V_B$ 内一列测试，按第 1 节从 $V$ 取 $J$，保留它在 $V_H$ 的限制。对应的 $U'$ 仍在 $V_B$。第 20 篇第 3 节的同一张 $e(J)$，在每个 $\theta\in(H+\omega,B)$ 处都给出向外图。具体地，把标号 $H$ 送到 $\gamma\in(\theta+\omega,B)$，然后限制图到 $V_{\theta+\omega}$。目标高度严格小于 $B$，限制后的图在 $V_B$ 内。由此 $V_B$ 认为 $E(U')$ 成立。没有要求 $e(J)$ 本身属于 $V_B$。

沿 $V_H\prec V_B$ 拉回即得结论。还可在外部取任意闭无界集 $C\subseteq H$，用 $H\in e(C)$ 拉回到 $C$，得到平稳多个这样的高度。

反过来仅假设 $A^{\rm app}(H)$，取空测试得到任一向外图。原 $S(U)$ 可以限制到它的像高度 $B$，即使向外图导出的测度并非 $U$。照第 19 篇反射得到

$$
A^{\rm app}(H)\ \Longrightarrow\
V_H\models\mathrm{ZF}+\text{有无界多个 }A\text{ 高度}.
$$

这两个箭头都是关于集合模型的，未证明任一候选相容。

## 3　一个必然的大小障碍

若 $U$ 在同一 $H$ 的 $S,E$ 共同见证中秩最小，且用一批 $V_H$ 编号的测试就能让任何通过者满足 $S$，则第 1 节给出更小的共同见证，矛盾。故在最小见证处，任何这样的测试表都漏掉一个不具 $S$ 的向外测度。这个结论严格区分了对每个测试族分别达到和同时达到的差别。
