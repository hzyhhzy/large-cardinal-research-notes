# 12　高一层的真实测度在前一层处处稀疏

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[11](11-fixed-profile.zh-CN.md) 用低处非平凡自图的最小临界点排除正集判据的完整复原。本篇只用一张向外的初等图，不需要另一张自图。结论作用于每个含合格测度的基本开集。以下全部在 ZF 中。

## 一　按正集递归作一次对角化

固定封闭高度 b。给每个 $\xi\le b$ 一族 $\mathscr A_\xi$，其成员是 $\xi$ 上的超滤，允许空族。用

$$
 T_\xi=\bigcup\mathscr A_\xi,\qquad C=\langle T_\xi:\xi<b\rangle
$$

表示其正集和低处码。仍把 C 编成 $V_b$ 的一个子集。给定 $Y\subseteq b$，在 $b+1$ 上递归定义 W

$$
 \boxed{\quad
      \xi\in W\quad\Longleftrightarrow\quad
       (Y\cap\xi)\setminus (W\cap\xi)\in T_\xi .
       \quad}                                                        \tag{1}
$$

令 $\mathscr P$ 为所有下述图在 b 处导出的超滤 $D_p$

$$
 p:V_{b+1}\prec V_{d+1},\qquad\operatorname{crit}(p)=b,\qquad
                       p(C)_b=T_b .
$$

即使未给各 d 一个共同上界，$\mathscr P$ 仍是从 $\mathcal P(\mathcal P(b))$ 分离出的集合。图可以再加其他限制。用 $[Y]=\{D:Y\in D\}$ 作超滤空间的基本开集。各 $[Y]$ 都开闭，且

$$
           D\in\overline{\mathscr A_b}
                     \quad\Longleftrightarrow\quad D\subseteq T_b.
$$

**定理。** 若 $[Y]\cap\mathscr P\cap\overline{\mathscr A_b}$ 非空，则 $b\in W$，且

$$
 \mathscr P\subseteq[W\cap b],\qquad
   [Y\setminus W]\cap\mathscr A_b\ne\varnothing,\qquad
   [Y\setminus W]\cap\overline{\mathscr P}=\varnothing.
 \tag{2}
$$

把部分图去掉只要不丢失前提，仍可保留第一式对原来全体图成立。

事实上任一合格 p 把 (1) 的低处递归送到 d。对 b 的截段仍是原来的 $Y,W\cap b$，并且 b 处恰读到 $T_b$。故

$$
          W\cap b\in D_p\quad\Longleftrightarrow\quad b\in W.
 \tag{3}
$$

若 $b\notin W$，前提中的某张 $D_p$ 含 $Y\setminus W$，于是 $Y\setminus W\in T_b$，与 (1) 矛盾。由 (3) 得到第一式，由 (1) 得第二式，再由开闭性得第三式。

因此 $\mathscr P\cap\overline{\mathscr A_b}$ 在 $\overline{\mathscr A_b}$ 中无处稠密。具体地，任一与该交集相遇的基本开集都含有 (2) 给出的相对非空子开集。原本不与该交集相遇的相对开集也不与其相对闭包相遇。若 $\mathscr P\subseteq\overline{\mathscr A_b}$，则有

$$
 \overline{\mathscr A_b\setminus\overline{\mathscr P}}
                         =\overline{\mathscr A_b}.
 \tag{4}
$$

特别不能用“逐个正集能由复原同一判据的测度实现”来补齐 [11 第一节](11-fixed-profile.zh-CN.md) 的前提。即使取消全部低处自图条件，只要判据非空，这个补充本身就不可能。

## 二　每一层都能有意避开下一层

采用 [11 第二节](11-fixed-profile.zh-CN.md) 的 $E_n(\xi)$。这里不要求 h。给定有限 n 和 $b<\Gamma$，令 $\mathscr A_\xi=E_n(\xi)$。由该节 (2)，$E_{n+1}(b)$ 中的每一张图导出的超滤都属于本篇的 $\mathscr P$，且 $E_{n+1}(b)\subseteq E_n(b)$。因此

$$
 \overline{E_{n+1}(b)}
 \text{ 在 }\overline{E_n(b)}\text{ 中无处稠密},\qquad
 \overline{E_n(b)\setminus\overline{E_{n+1}(b)}}
                                  =\overline{E_n(b)}.
 \tag{5}
$$

给定一张 $D$ 属于所有 $E_n(b)$ 及一个 $Y\in D$。令 $W_n$ 为 (1) 相对于第 n 层及 Y 的递归。于是

$$
    Y_*=Y\cap\bigcap_{n<\omega} W_n\in D .
$$

对每个 n，$Y\setminus W_n$ 在第 n 层为正，在下一层为零。还可将这些例子递归作成两两不交的集合。取 $Y_0=Y$，由 $Y_n$ 在 (1) 中得到 $W'_n$，令

$$
              X_n=Y_n\setminus W'_n,\qquad
              Y_{n+1}=Y_n\cap W'_n.
$$

那么 $X_n\in T_n(b)\setminus T_{n+1}(b)$，$Y_n\in D$，且 $\bigcap_nY_n\in D$。全列直接递归，无须在各层选择一张测度。任意给定 $\nu<b$ 长的层列也一样，只要各层到下一层之间具有 (3) 的复原，极限处仍有同一张 D，可用 b 完备性取交。

对于 [11 第二节](11-fixed-profile.zh-CN.md) 中的 $D=D_p$，可取 $Y=F_t$，其中 t 是该节取到的共同低处图。于是每个 n 都有支持这**同一张 t** 的第 n 层测度，且一项基本开集就能把它与所有第 $n+1$ 层的测度隔开。只知道低图本身在各层相同，仍不能把各层的测度视为同一个在整列上复原判据的见证。

## 三　每个邻域内所需的宽度

设 $D=D_p\in\mathscr P\cap\overline{\mathscr A_b}$，额外要求 p 的源和目标至少为 $V_{b+\omega}$ 和 $V_{d+\omega}$。任意 $Y\in D$，有

$$
 \mathscr R=[Y]\cap(\mathscr A_b\setminus\overline{\mathscr P}).
$$

则 $\mathscr R$ 不能由任何 $\eta<b$ 的 $V_\eta$ 的子集满射覆盖。如果 $\mathscr R$ 全由 b 完备超滤组成，它还可以良序，故至少有 b 个成员。

先由 (2) 知 $D\in\overline{\mathscr R}$。假设存在所述低秩覆盖，则 $p(\mathscr R)=p[\mathscr R]$，因为覆盖的定义域逐点固定。对于每个 $B\in\mathscr R$，$D\setminus B$ 非空。故在目标中，$p[D]$ 这个集合同时命中 $p(D)\setminus B'$，其中 $B'$ 遍历 $p(\mathscr R)$。此命中族可由 $V_{b+1}$ 的子集编号，且 $b+1<d$。沿 p 拉回，得到 $F\subseteq D$，它可由某一 $V_\eta$ 的子集编号，$\eta<b$，并对每个 $B\in\mathscr R$ 命中 $D\setminus B$。于是 $p(F)=p[F]$，且 $b\in\bigcap p(F)$，所以 $\bigcap F\in D$。然而 $\mathscr R$ 中没有 B 含 $\bigcap F$，矛盾。低秩命中族的想法见 [旧稿 24 第二节](../../2026-12-25/obstructions/24-first-gap.zh-CN.md)。

最后，若 B 是任意 b 完备超滤，在 d 上按各 $p(X)$ 的归属真值分型，其中 $X\subseteq b$。各非空类型按最小成员良序，类型集合可注入 $\mathcal P(\mathcal P(b))$，故由 d 的封闭性总数小于 d。除与 B 相应的类型外，每个类型都不是 $p(B)$ 大集。由 d 完备性，B 相应的类型非空。取其最小成员就把这些 B 注入一个序数。由此得到最后的基数下界。

本文不排除所有层的交非空。(5) 的无处稠密性与单个 D 穿过全部层并不形式矛盾。
