# 27　同时取所有子族的极限，读出整个有限差商

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

在[第 26 篇](26-full-limit.zh-CN.md)的假设下，给每个 $S\subseteq I$ 只使用 $S$ 中的自图取有向极限。记模型为 $M_S$，有限阶段图为 $g_F^S$，空阶段图为 $g^S$。所有这些对象由原有系统唯一构造。以下取 $I$ 无限，且 $\kappa=\min I>\omega$。

## 27.1　模型之间的关系

若 $S\subseteq T$，则

$$
p_{S,T}:M_S\to M_T,\qquad
p_{S,T}\big(g_F^S(x)\big)=g_F^T(x)
$$

定义良好且初等。因为只需在 $S$ 的任何包含全部所用有限下标的阶段检验等同和公式真值，到了 $T$ 仍有同样结果。显然

$$
p_{S,T}g^S=g^T,\qquad p_{T,U}p_{S,T}=p_{S,U}.
$$

若 $S\ne T$，其临界点是 $\min(T\setminus S)$。所有较小序数在添加下标后最终值不变，该点自己在 $S$ 中不动、在 $T$ 中被移动。若 $S$ 与 $T$ 仅差有限项，两个有向系统可取相同的尾部，准确地说，在两边分别要求指标包含各自的差集，剩余指标都取自交集，各过渡图完全相同。因此传递坍缩得到的两个模型确实相等。特别地，有限 $S$ 给出原整个 $V_\theta$。

若 $T\setminus S$ 无限，取其中最早的 $\omega$ 项作序列。每一项被所有 $S$ 中图固定，所以整条序列在 $g^S$ 下原样不动，属于 $M_S$。而 $M_T$ 不含这条序列。因而

$$
\boxed{M_S=M_T\ \Longleftrightarrow\ S\triangle T\text{ 有限}.}
$$

在两个差集均无限时，模型作为集合互不包含。只有一个差集无限时，此论证还不决定另一个方向。

## 27.2　小参数集上的序数值函数

现使用原吸收行的一个额外性质。对 $i<j$ 属于 $I$，图 $J_i$ 按自然提升保持 $J_j$ 的图。这由[第 44 篇](../main/44-local-products.zh-CN.md)的过渡图等式得到。特别地，对任何 $a<\theta$，

$$
a\in J_j[\theta]\quad\Longleftrightarrow\quad J_i(a)\in J_j[\theta].
$$

在原来的 $V_L$ 中对共同工作秩段的限制图计算即可。

令

$$
D(a)=\{i\in I:a\notin J_i[\theta]\}.
$$

这总是有限集，因为 $D(a)\subseteq\sigma(a)$。对 $S\subseteq I$，写

$$
\phi_S(a)=g^S(a)=J_{S\cap\sigma(a)}(a).
$$

则有准确的判别

$$
a\in\phi_S[\theta]\quad\Longleftrightarrow\quad S\cap D(a)=\varnothing .
$$

首先，若 $a=\phi_S(b)$，则对参与复合的每个 $i$，由交换性有 $a\in J_i[\theta]$。其余 $i\in S$ 固定 $b$，故也固定 $a$。反之，先看有限集 $F=S\cap\sigma(a)$。由小到大逐项取原像。取最早一项 $i$ 的原像后，前述等价保证该原像仍在每个稍晚项的值域中。故 $a=J_F(b)$。每个 $i\in S\setminus F$ 固定 $a$，由交换性和 $J_F$ 的单射性也固定 $b$。所以 $\phi_S(b)=a$。

任给 $A\in V_\kappa$、$x:A\to\theta$，令 $D(x)=\bigcup_{v\in A}D(x(v))$。则

$$
\boxed{x\in M_S\quad\Longleftrightarrow\quad S\cap D(x)\text{ 有限}.}
$$

若 $x=g_F^S(y)$，则 $y$ 的定义域恰为 $A$，该图固定 $A$ 的各个成员。对每个值都有 $x(v)=\phi_{S\setminus F}(y(v))$，所以 $S\cap D(x)\subseteq F$。反之取 $F=S\cap D(x)$，每个 $x(v)$ 在 $\phi_{S\setminus F}$ 下有唯一原像。取这些原像即构成 $y$，没有用到选择。它们有界于 $\theta$，因 $\theta$ 封闭。于是 $x=g_F^S(y)$。

## 27.3　模型交的精确部分

记 $\operatorname{Tr}(M)$ 为 $M$ 所含所有定义域在 $V_\kappa$ 的序数值函数。由第 2 节，

$$
\operatorname{Tr}(M_{S\cup T})
=\operatorname{Tr}(M_S)\cap\operatorname{Tr}(M_T).
$$

并且

$$
\operatorname{Tr}(M_T)\subseteq\operatorname{Tr}(M_S)
\quad\Longleftrightarrow\quad S\setminus T\text{ 有限}.
$$

后一个反向的否定见第 1 节的可数序列。于是模型在这批函数上的迹，按反包含，与 $\mathcal P(I)$ 按有限差取商后的偏序完全相同。

不能不加证明地把有限交推广为可数交。将 $I$ 的最早 $\omega$ 项写成 $\{i_n:n<\omega\}$。每个 $M_{\{i_n\}}$ 都是原 $V_\theta$，但 $M_{\{i_n:n<\omega\}}$ 不含这条序列。即使只讨论迹，可数交也已失败。

这里没有从同一族映射构造后续的保记录塔。新的结构是整个模型族与它们之间的初等图，以及模型对哪些序数列可见的精确判定。
