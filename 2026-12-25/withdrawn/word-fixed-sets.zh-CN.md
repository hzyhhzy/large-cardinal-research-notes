# 单个生成元所产生的初等嵌入，临界点比较等于全域不动点集包含

> [!CAUTION]
> **Withdrawn.** The use of left distributivity is invalid. [Counterexample and affected notes](README.md).

> **已发现错误，停用本稿。** 第 1 节的 (1) 第二式没有得到证明，而且一般是错的。因而第二次消去不能启动，全文分类无效。 令 $R=a\cdot a$、$T=R\cdot a$，左分配只给 $T\cdot T=R\cdot R$。八元 Laver 表取 $a=1$，则 $T\cdot R=3\mathbin{*}2=8$，而 $R\cdot R=2\mathbin{*}2=4$。

记 $\Lambda$ 为一个极限高度，$A:V_\Lambda\to V_\Lambda$ 非平凡初等，$\mathcal A$ 是以 $A$ 为唯一生成元、只用应用 $X\cdot Y$ 得到的有限项族。为避免秩段真值定义的额外讨论，统一假定每个 $\alpha<\Lambda$ 都有 $\alpha+\omega\cdot 2<\Lambda$。本篇所有不动点都指序数，写

$$
\mathsf F(X)=\{\xi<\Lambda:X(\xi)=\xi\}.
$$

**定理。** 对 $X,Y\in\mathcal A$，

$$
\boxed{\quad
\operatorname{crit}(X)\le\operatorname{crit}(Y)
\quad\Longleftrightarrow\quad
\mathsf F(X)\subseteq\mathsf F(Y).
\quad}
$$

尤其是相同临界点就给出整个 $\Lambda$ 上相同的序数不动点集。设 $\gamma_n$ 是本代数的第 $n$ 个临界点，从零起编号。令 $\mathsf F_n$ 为临界点 $\gamma_n$ 的任一项的不动点集。另有

$$
\operatorname{crit}(Y)>\gamma_n\quad\Longrightarrow\quad
Y(\mathsf F_n)=\mathsf F_n.
$$

文中用有限 Laver 表。以 $\{1,\ldots,2^n\}$ 为底集，$2^n$ 表示零。第 2 节用到的两个表计算可对照 [Dougherty 与 Jech，Propositions 8.2 和 8.3](https://arxiv.org/pdf/math/9209202#page=29)。这里单独给出所需的计算。覆盖所有项使用[同文 Theorem 2.13](https://arxiv.org/pdf/math/9209202#page=7) 引用的 Laver–Steel 临界点定理。每一步有限表归纳并不先假定这个无界性结论。

## 1. 记号及一个起始事实

若 $S\subseteq\Lambda$，记

$$
X(S)=\bigcup_{\alpha<\Lambda}X(S\cap\alpha)
$$

为逐段作用。这一约定与对低秩集合的原作用一致。因为每个应用项都是逐段初等且在整个高度上共尾，逐段作用保包含、反映包含与相等，并满足

$$
(X\cdot Y)(X(S))=X(Y(S)),\qquad
X(\mathsf F(Y))=\mathsf F(X\cdot Y).
$$

逐一限制到 $X(\alpha)$ 以下即可验证。也有 $\xi\in S\iff X(\xi)\in X(S)$。特别地，若 $S\subseteq\mathsf F(X)$，则 $S\subseteq X(S)$。若还知道 $X(S)\subseteq\mathsf F(X)$，则 $X(S)=S$。

对任一项 $X$，有

$$
\mathsf F(X)\subseteq\mathsf F(X\cdot X),\qquad
(X\cdot X)(\mathsf F(X))=\mathsf F(X).
\tag{1}
$$

第一式来自 $(X\cdot X)\circ X=X\circ X$。第二式需要用[应用尾项最终不动](../main/85-unselected-tails.zh-CN.md)。令 $R=X\cdot X$，$T=R\cdot X$。左分配给出 $T\cdot R=R\cdot R$，由此 $T\cdot R_i=R_{i+1}$ 对 $R_0=R$、$R_{i+1}=R_i\cdot R_i$ 成立。若 $T$ 固定 $\xi$ 而 $R$ 移动 $\xi$，则

$$
R_{i+1}(\xi)=T(R_i(\xi))>\xi
$$

对每个 $i$ 成立，矛盾。故 $\mathsf F(T)\subseteq\mathsf F(R)$。再用 $T\circ R=R\circ X$ 可得 $\mathsf F(T)\subseteq\mathsf F(X)$，反向由同一等式和第一式直接推出。这就是第二式。

设

$$
W_1=A,\qquad W_{i+1}=W_i\cdot A,\qquad C_n=W_{2^n},\qquad F_n=\mathsf F(C_n).
$$

以下一次归纳同时证明 $F_n$ 的分类和临界点的分层。记 $[T]_n$ 为项 $T$ 在 $2^n$ 元 Laver 表中的值，生成元取 $1$。先把词看成形式表达式。证明完成后自然知道相等的实际嵌入在下面的分类中没有歧义。

归纳目标为

$$
\begin{array}{ll}
[T]_{n+1}=2^n &\Longrightarrow\ \mathsf F(T)=F_n,\\[2mm]
[T]_{n+1}=2^{n+1}&\Longrightarrow\ F_n\subseteq\mathsf F(T),\ T(F_n)=F_n.
\end{array}\tag{2}
$$

并有 $F_n\subsetneq F_{n+1}$，且 $\operatorname{crit}(C_n)<\operatorname{crit}(C_{n+1})$。

## 2. 在有限张表上消去左因子

固定 $n$，令 $q=2^n$，$C=C_n$，$F=F_n$。称 $[T]_n=q$ 的词为高词，其他为低词。有限表有以下熟悉的性质。

* 最后一行是左单位，第 $i<q$ 行的值都严格大于 $i$。对任意 $i$ 有 $i*_n q=q$。
* 当 $q>1$ 且 $i<q$ 时，有 $i*_n(q/2)=q$。确实非末行周期是 $2$ 的幂且严格小于 $q$，每个完整周期结束于 $q$。
* 映射到较低表就是按表长取余。每个 $[W_j]_n$ 都是 $j$ 对 $q$ 的余数，其中零余数写作 $q$。

若 $q>1$，由较早各层的 (2)，每个高词逐点固定 $F_{n-1}$，并把它作为集合保持。特别地 $F_{n-1}\subseteq F$。这个包含严格，因为 $C$ 保持 $F_{n-1}$ 却不可能保持自己的不动点集 $F$。事实上 $C(F)=\mathsf F(C\cdot C)$，而 $C\cdot C$ 的临界点为 $C(\operatorname{crit}C)>\operatorname{crit}C$。也由此知 $\operatorname{crit}C>\operatorname{crit}C_{n-1}$，因为 $C$ 固定前一级临界点以下的所有序数，且由 $C(F_{n-1})=F_{n-1}$ 可知 $C$ 固定其补集的最小元。

### 第一次消去

高词 $P$ 称为合格，如果它逐点固定 $F$。低词 $X$ 称为合格，如果 $F\subseteq X(F_{n-1})$。当 $q=1$ 时没有低词。

用

$$
P\cdot Y\sim Y\quad(P\text{ 是合格高词})
$$

生成等价关系，先不假设它是同余。

1. 等价保持表值 $[\,\cdot\,]_n$ 和合格性。表值由最后一行是左单位得到。高词的条件只看 $F$ 中的点，$P$ 在那里不动。对低词，$(P\cdot Y)(F_{n-1})=P(Y(F_{n-1}))$，因为 $P$ 保持 $F_{n-1}$，同理在 $F$ 中的点上一致。
2. 若 $X$ 合格，$P$ 是合格高词，则 $X\cdot P$ 也是合格高词。确实 $X$ 合格无论是哪一类都有 $F\subseteq X(F)$，故 $F\subseteq X(\mathsf F(P))=\mathsf F(X\cdot P)$。表值由 $i*_n q=q$ 得到。
3. 因而合格的 $X$ 保持右自变量的等价关系，直接使用 $X\cdot(P\cdot Y)=(X\cdot P)\cdot(X\cdot Y)$。左自变量的等价关系也在合格词之间保持。只需看 $P\cdot X$ 与 $X$，因为两者均合格，有

$$
(P\cdot X)\cdot Y
\sim(P\cdot X)\cdot(P\cdot Y)
=P\cdot(X\cdot Y)\sim X\cdot Y .
$$

从 $i=q$ 到 $1$ 递减归纳，同时证 $W_i$ 合格及

$$
W_i\cdot W_j\sim W_{i*_n j}\quad(1\le j\le q).
\tag{3}
$$

第 $q$ 行直接成立，因为 $C=W_q$ 本身合格。设 $i<q$，更大的各行都成立。在尚未知 $W_i$ 合格时，先对 $j$ 作归纳。$j=1$ 由定义。若第 $j$ 项成立，设 $r=i*_n j>i$，则

$$
W_i\cdot W_{j+1}
=(W_i\cdot W_j)\cdot W_{i+1}
\sim W_r\cdot W_{i+1}
\sim W_{r*_n(i+1)}.
$$

第一次消去只涉及 $W_i\cdot W_j$、$W_r$ 和 $W_{i+1}$。它们已经合格，第一项的合格性由第 $j$ 项等价和第 1 点得出。最后下标是 $i*_n(j+1)$，所以 (3) 成立。代入 $j=q/2$，得到 $W_i\cdot C_{n-1}\sim C$，前者为合格高词。于是

$$
F\subseteq\mathsf F(W_i\cdot C_{n-1})=W_i(F_{n-1}).
$$

这才得到 $W_i$ 合格。这个归纳次序避免循环。

全部 $W_i$ 都合格后，按构词归纳用 (3) 得到每个词都合格，且 $X\sim W_{[X]_n}$。特别地得到

$$
\forall X\in\mathcal A\quad F\subseteq X(F),\qquad
\forall X\text{ 高}\quad F\subseteq\mathsf F(X).
\tag{4}
$$

### 第二次消去

令

$$
\mathcal L=\{P:[P]_n=q,\ F\subseteq\mathsf F(P),\ P(F)=F\}.
$$

用 $P\cdot Y\simeq Y$ 对 $P\in\mathcal L$ 生成另一个等价关系。此时每个 $X$ 和 $P\in\mathcal L$ 满足 $X\cdot P\in\mathcal L$。事实上 $Z=X\cdot P$ 是高词，$F\subseteq X(F)\subseteq\mathsf F(Z)$，且 $Z(X(F))=X(F)$。所以 $Z(F)\subseteq X(F)\subseteq\mathsf F(Z)$，由第 1 节得 $Z(F)=F$。按前面第 3 点，这次的等价关系是整个代数的同余。它保持以下三个性质：

$$
F\subseteq\mathsf F(Y),\quad
Y\in\mathcal L,\quad
\mathsf F(Y)=F.
$$

例如第三项因为 $P(\mathsf F(Y))=\mathsf F(P\cdot Y)$，$P(F)=F$，且逐段作用反映相等。

由 (1)，$C\cdot C\in\mathcal L$。还有

$$
X\text{ 低}\quad\Longrightarrow\quad X\cdot C\in\mathcal L.
\tag{5}
$$

确实，由 $X$ 合格，$F\subseteq X(F_{n-1})$，而 $X\cdot C$ 逐点固定并作为集合保持 $X(F_{n-1})$。对 $F$ 用上一段的论证即可。若 $q=1$ 则 (5) 没有待验实例。

现在 $q<i<2q$ 的每个 $W_i$ 都是低词，由 (5) 得

$$
W_i\cdot W_{q+1}
=W_i\cdot(C\cdot A)
=(W_i\cdot C)\cdot(W_i\cdot A)
\simeq W_{i+1}.
$$

又 $W_{q+1}=C\cdot A$，从此起反复利用左分配律，有

$$
C\cdot W_j\simeq W_{q+j}
\quad(1\le j\le q).
$$

故 $W_{2q}\simeq C\cdot C$，从而 $W_{2q}\in\mathcal L$。对表长 $2q$ 再按 (3) 的下降行序和上升列序计算，无须任何合格性条件，因为 $\simeq$ 已是整个代数的同余。最后一行用 $W_{2q}\in\mathcal L$。得到

$$
X\simeq W_{[X]_{n+1}} .
$$

当右侧是 $C$ 时 $\mathsf F(X)=F$。当右侧是 $W_{2q}$ 时 $X\in\mathcal L$。这完成 (2)。

## 3. 从各个有限级到整条临界点序

上面对每个标准有限 $n$ 都给出了 (2)。因此 $\operatorname{crit}(C_n)$ 是严格递增的临界点列。由 Laver–Steel 临界点定理，该代数全部临界点的序型为 $\omega$，故每项的临界点都小于某个 $\operatorname{crit}(C_n)$。此定理用在 $V_{\kappa_\omega}$ 上即可，其中 $\kappa_\omega=\sup_{j<\omega}A^j(\operatorname{crit}A)$。如果 $\kappa_\omega<\Lambda$，它被 $A$ 固定，限制图在该秩段上初等，有限项的相应限制也按相同应用计算。由临界点公式 $\,\operatorname{crit}(X\cdot Y)=X(\operatorname{crit}Y)$ 归纳可知所有项的临界点本来就在 $\kappa_\omega$ 以下。

故不可能某个 $X$ 在每张有限表里都取最后一个值。否则由 (2) 它将固定每个 $\operatorname{crit}(C_n)$ 以及其下的所有序数。取 $n$ 使 $[X]_{n+1}\ne 2^{n+1}$ 且 $n$ 最小，则 $[X]_{n+1}=2^n$，即

$$
\mathsf F(X)=F_n,\qquad \operatorname{crit}(X)=\operatorname{crit}(C_n).
$$

因此 $\gamma_n=\operatorname{crit}(C_n)$ 正是依次列出的全部临界点，且定理成立。有限普通复合也可加入，因为复合的不动点集就是各因子不动点集的交，临界点取最小值，应用对复合又能按通常恒等式展开。

## 4. 一点推论和边界

令 $x$ 为某个被 $A$ 移动的序数。按尾项最终固定，存在有限 $r$ 使

$$
X(x)=x\quad\Longleftrightarrow\quad
\operatorname{crit}(X)>\gamma_r
$$

对所有项 $X$ 成立。若 $A$ 固定 $x$，所有项都固定它。因此 $x$ 在同一生成元下的完整不动点行为，恰和某个低处临界点的行为相同。

这尚不比较由两个不同生成元所生成的项。特别地，即使两张高图在某个秩段上完全相同，也不能仅凭本定理就把其中一张图的任意高处不动点传给另一张。
