# 95　正模型事实上保留了每一个序数的完整内部幂集

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

我们使用[第 90 篇](90-club-without-powerset.zh-CN.md)的条件模型，或其[第 125 篇](../extensions/125-one-uplift.zh-CN.md)的弱前提版本。记

$$
W=V_H,\quad X=V_{\lambda+1},\quad
K=\operatorname{Ord}\cap N.
$$

只用到 $W\models\mathrm{ZF}$，以及能取 $W$ 的初等自嵌入 $t$ 固定 $\lambda$、有限个 $X$ 中的参数与有限多个序数，且 $0<\operatorname{crit}(t)<\lambda$。由于 $W$ 是实际秩段，$t\upharpoonright V_\lambda$ 的图可在 $X$ 中编码。这里 $N$ 是由 $\mathrm{OD}_X$ 覆盖得到的传递集合模型，且 $X$ 在 $N$ 中没有幂集。

**定理。** $N\models\forall\eta\in\mathrm{Ord}\ \exists\mathcal P(\eta)$。这里的幂集收集 $N$ 中的所有子集。并不要求外部 $W$ 的每个序数子集都落在 $N$ 里。

以下短证明得益于 Goldberg 的 [Choiceless cardinals and the continuum problem，第 4 节，尤其引理 4.7 与定理 4.8](https://math.berkeley.edu/~goldberg/Papers/ChoicelessCardinalsContinuum.pdf#page=15)。我们只要对初段建立一张编码表，便可在这个具体模型中直接复原整个像集。

## 一　同时编码较短的初段

在 $W$ 中，对 $\eta<K$ 记

$$
B_\eta=\{a\subseteq\eta:a\text{ 是 }\mathrm{OD}_X\}
       =\mathcal P(\eta)\cap N.
$$

等号来自 $N$ 对其元素的 $\mathrm{OD}_X$ 子集封闭。$B_\eta$ 本身是 $\mathrm{OD}_X$。要使它成为 $N$ 的元素，只需由 $X$ 到 $B_\eta$ 的一张 $\mathrm{OD}_X$ 部分满射。其余传递闭包由 $\eta$ 的覆盖和一个顶点补足。

反设 $\eta$ 是这类覆盖首次失败的序数。它是非零极限，因为后继步只须再添一位。有 $\mathrm{OD}_X$ 部分满射

$$
g:X\rightharpoonup\{(\gamma,a):\gamma<\eta,\ a\in B_\gamma\}.
$$

确实，对于每个 $\gamma<\eta$，取覆盖 $B_\gamma$ 所需的最小序数名字，保留该名字下所有合格的 $X$ 参数。用一项给出 $\gamma$，一项给出名字参数，一项给出输入。第一项由 $\eta<K$ 所保证的已有覆盖取得。三个 $X$ 输入可合并为一个。

## 二　从初段复原一个像集

对任意 $q\in X$ 编码的图 $q:V_\lambda\to V_\lambda$，按有界截段定义

$$
q^+(x)=\bigcup_{\xi<\lambda}q(x\cap V_\xi),\qquad x\in X.
$$

解码失败时可一律令 $q^+(x)=\varnothing$。对 $a\in B_\eta$ 令

$$
F(q,a)=\bigcup\{b:\exists x\in X\ \exists\gamma,\nu<\eta\
 [g(x)=(\gamma,a\cap\gamma)\ \wedge\ g(q^+(x))=(\nu,b)]\}.
$$

未定义的求值不参与并集。该函数是 $\mathrm{OD}_X$，值落在 $B_\eta$。若 $t$ 如开头所述，还固定 $\eta,g$，且 $q=t\upharpoonright V_\lambda$，则

$$
F(q,a)=t(a).
$$

因为 $t[\lambda]$ 在 $\lambda$ 共尾，$q^+(x)=t(x)$。每一段的输出正是 $t(a)\cap t(\gamma)$，而 $a\cap\gamma$ 对所有 $\gamma<\eta$ 均有编码。$t[\eta]$ 在极限 $\eta$ 中共尾，故并集等于 $t(a)$。不需要 $t[\eta]=\eta$。

## 三　只移动一次临界点

在 $W$ 递归取 $\langle A_\xi:\xi<\lambda\rangle$。取 $A_\xi$ 为由最小可用的序数名字和任意 $X$ 参数定义，且在下列集合中的所有 $a$：

$$
B_\eta\ \setminus\ \bigcup_{\beta<\xi} F[X\times A_\beta].
$$

若需要使 $A_\beta$ 本身也计入排除项，可直接用 $q=\operatorname{id}_{V_\lambda}$。排除项有统一的 $\mathrm{OD}_X$ 覆盖。只须按已取的序数名字记录表，给出 $\beta$、相应的 $X$ 参数和 $q$ 即可，且 $\beta<\lambda$ 本身可编码。因此排除项不可能等于 $B_\eta$。各 $A_\xi$ 均非空，整段递归从 $g,\lambda,\eta$ 定义，故也是 $\mathrm{OD}_X$。

取 $t$ 固定 $g,\eta,\lambda$ 与整个序列，只须固定它们的一份定义所用的有限参数。置 $\kappa=\operatorname{crit}(t)$。取 $a\in A_\kappa$。一方面 $t(a)\in A_{t(\kappa)}$，另一方面

$$
t(a)=F(t\upharpoonright V_\lambda,a)\in F[X\times A_\kappa].
$$

这与 $t(\kappa)>\kappa$ 时的排除条件矛盾。

## 四　对反证的限制

结合[第 94 篇](94-ordinal-tests.zh-CN.md)，在相同的条件假设下，$N$ 里一定存在某个序数 $\alpha$ 满足

$$
\forall\gamma\in\mathrm{Ord}\quad
\exists f:\mathcal P(\alpha)\rightharpoonup\gamma\quad f\text{ 满射}.
$$

所有序数幂集都存在，但至少有一个幂集的预良序长度没有共同的序数上界。这与替代和完整收集并不冲突，因为没有给出把所有这些预良序装进同一集合的方式。

本定理增加了条件模型保留的公理。它不证明所需外部假设的一致性。
