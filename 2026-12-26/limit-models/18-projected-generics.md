# 逐项投影总给树 Prikry 泛型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

按 [iterations 03](../iterations/03-prikry-presentation.md) 和 [14](14-prikry-commutation.md)，在 $G=P[J_\omega]\subseteq M$ 取 $Z,Q,\prec$ 及实际列 $\vec x$。扩张迭代记为 $\widehat I_m:M[J_m]\to G$。以下不用底集可良序，也不要求一般的超滤子超幂有 Łoś 性质。

任取 $f:Z\to Y$ 属 $G$，记

$$
          u=f_*Q,\qquad y_i=f(x_i).
$$

对 $A\subseteq\omega$ 令 $\vec y_A$ 为递增下标子列，$M_A=G[\vec x_A]$，有限时约定为 $G$。所有下标集都已经在 $G$。

## 1　树强迫

在 $G$ 中取以 $u$ 为后继滤子的树 Prikry 强迫 $\mathbb T(u)$。条件为有限前缀 $t$ 和一棵以 $t$ 为根的树 $T$，即 $t$ 的有限延长组成的非空向下闭树（闭到 $t$ 为止），每一结点的下一项集合属于 $u$。加强允许沿树加长前缀，且新树是原树的子树。同一前缀的条件可取交。无限列经过条件是指有给定前缀且所有更长前缀都在树上。

**命题。** 每个无限 $\vec y_A$ 都是 $G$ 上 $\mathbb T(u)$ 的泛型，有限任意开头后接充分晚的无限子列同样成立。因而

$$
                         R_{f,A}=G[\vec y_A]\subseteq M_A
$$

是一个强迫中间模型。

**证明。** 设 $D\in G$ 为稠密集。若 $t$ 是 $D$ 中某个条件的前缀，且该条件的根恰等于 $t$，则给 $t$ 秩 $0$。之后按序数递归，对仍未标秩的 $t$，一旦有 $u$ 多个后继已在先前阶段标秩，就在当前阶段给它标秩。所有结点都得到秩，否则从未标结点开始、永远只取未标后继的树是一个条件，没有加强落入 $D$。标秩过程的稳定只用对所有成功结点取首次出现的阶段。

对每个正秩结点，取使秩严格下降的下一项集合 $E(t)\in u$，零秩位置取 $Y$。对原序列的任意有限前缀 $v\in Z^{<\omega}$，用

$$
                    f^{-1}[E(f\circ v)]\in Q
$$

作 [14 式 (1)](14-prikry-commutation.md) 的对角交。由准确尾判据，充分靠后的 $y_i$ 对任何由更早项取得的前缀都满足下一步要求。若有额外的固定有限开头，先把它并入 $E$ 的定义。故沿给定无限子列有任意靠后的零秩前缀。

还要使以这种前缀为根的实际树被通过。为此记

$$
                     R_m^*=\operatorname{ran}\widehat I_m .
$$

这些类递增且并为 $G$，$x_i\in R_m^*$ 当 $i<m$。如果 $B\in Q\cap R_m^*$，则

$$
                            x_i\in B\qquad(i\ge m).                \tag{1}
$$

确实，$B$ 是 $X_*$ 的子集，故其原像属于 $M$，可用 [iterations 03 §1](../iterations/03-prikry-presentation.md) 的准确判据。

令 $a_j$ 递增枚举所用原下标。取足够晚的零秩前缀 $t$，其后下一项是 $y_{a_j}$，使 $f,Y,u,D$ 及额外有限开头都在 $R_{a_j}^*$。于是 $t$ 也在该值域。由初等性可在同一值域取 $T$，满足 $(t,T)\in D$。在之后的第 $a_k$ 项处，若已经走在树上，当前前缀 $t'$ 和 $T$ 均在 $R_{a_k}^*$，故

$$
                 f^{-1}[\operatorname{Succ}_T(t')]\in Q\cap R_{a_k}^* .
$$

由 (1) 得 $y_{a_k}\in\operatorname{Succ}_T(t')$。逐步归纳，整列经过 $(t,T)$。这段论证没有同时为各个成功前缀选择树。由经过的条件可恢复序列，反过来序列也给出整个滤子，故命题成立。

## 2　投影对每个下标都敏感

若 $u$ 非主，则 $\vec y$ 最终两两不同，且可取足够晚的尾部使其与之前的所有值不交。对每个有限 $t\in Z^{<\omega}$，由非主性

$$
                     Z\setminus f^{-1}[f[\operatorname{ran}t]]\in Q.
$$

对角交和尾判据说明，每个充分晚的 $x_i$ 都避开所有更早项的 $f$ 值。这里对角交可以同时检验全部更早的有限列。

**定理。** 对所有 $A,B\subseteq\omega$，若 $u$ 非主，则

$$
 \begin{aligned}
           A\subseteq^*B
       &\iff R_{f,A}\subseteq M_B
        \iff \vec y_A\in M_B\\
       &\iff \{y_i:i\in A\}\in M_B .
 \end{aligned}                                                     \tag{2}
$$

正向因有限例外在 $G$ 中而成立。为证最后一条推出第一条，若 $A\setminus B$ 无限，取 $G$ 名 $\tau$ 使

$$
                    \{f(x_i):i\in A\}=\tau(\vec x_B).
$$

用原强迫真值引理，取经过 $\vec x$ 的条件强迫此等式。对充分晚的 $b\in A\setminus B$，分别删除第 $b$ 项和第 $b+1$ 项。两列仍经过这个条件且都是原强迫泛型，所取的 $B$ 子列完全相同。可是等式左边在这两列之间恰好替换了一个不在其余位置出现的值，矛盾。这是 [iterations 04 §2](../iterations/04-intermediate-models.md) 的删除检验。

**推论。** 用 [16 定理 2](16-unchanged-powersets.md) 的三个额外输入，设 $Y\in G$，$|Y|^V\ge\lambda$。则有一列 $y_i\in Y$ 在 $M$ 内同时满足所有 (2)。特别地

$$
       \mathcal P^{M_A}(Y)\subseteq\mathcal P^{M_B}(Y)
                  \quad\Longleftrightarrow\quad A\subseteq^*B.
$$

只比较两个模型的至多可数子集也给同一答案。取 $q(Y)\setminus q[Y]$ 的一个种子代表 $f$ 即可，它的推前超滤子必非主。因此每个外部大小至少为 $\lambda$ 的旧底集都能逐一检测稀疏模型的全部包含关系。小于该界的旧底集由 16 完全不变。

## 3　良序底集的上界

若在 $G$ 内 $Y$ 可良序，大小至多无限基数 $\delta$，则 $R_{f,A}$ 保持 $G$ 的全部大于 $\delta$ 的基数，以及大于 $\delta$ 的共尾度。

给从旧序数 $\beta$ 到序数的函数名和强迫它为函数的条件。在每个坐标 $\xi<\beta$，同一树根不可能容许两种不同的决定值，所以全部可能值可按根集 $Y^{<\omega}$ 编号，大小至多 $\delta$。这张可能值表是 $G$ 中的集合，按强迫关系直接定义。于是值域被一个大小至多 $|\beta|\cdot\delta$ 的旧集合覆盖。对良序集合可计算这个乘积，无需为每个值选择决定条件。这排除了较大基数被压塌，也排除了把原共尾度大于 $\delta$ 的序数改成更小共尾度。
