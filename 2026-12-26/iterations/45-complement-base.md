# 一个不同于原坐标子列的补充底集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

令 $A\subseteq B\subseteq\omega$ 均无限，$B=\{b_0<b_1<\cdots\}$，$D=\{j:b_j\in A\}$。沿用 [07](07-elementary-subsequences.md) 和 [11](11-equalizers.md)。以 $F_j$ 表示 $M_B$ 中稀疏系统的第 $j$ 个有限移位 $J_j^B$，令

$$
                 U_j=(F_j|V_\lambda)^+:X\to X
$$

为它在整个底集上的低图延拓。由 07 及低图对每个固定公式的秩内表达，它是初等的。定义

$$
           Z_{A,B}=\{z\in X:(\forall^\infty j\notin D)\
                                        U_j(z)=U_{j+1}(z)\}.
$$

**命题。** 写 $Z=Z_{A,B}$，则

$$
        Z\prec X,\qquad Z\cap X_B=X_A,\qquad
        L(X_B,Z)=M.
        \tag{1}
$$

若有无限多个 $j\notin D$ 满足 $b_{j+1}>b_j+1$，则 $Z$ 不等于任何原始子列底集 $X_C$。例如可取 $B$ 为偶数集、$A$ 为四的倍数集。

## 1. 初等性与交

在 $X_B$ 中用 [11](11-equalizers.md) 的基底公式，所得恰是 $X_A$，因为在 $B$ 列的第 $D$ 子列正是原来第 $A$ 子列。定义只用 $F_0|V_\lambda$ 和 $D$，其中所有有限次低图应用，在 $X_B,X$ 中计算一致。故 $Z\cap X_B=X_A$。由 $X_A\prec X_B$，对每个固定公式，$X_B$ 满足由该谓词定义的子结构有相应初等性。由 $X_B\prec X$ 逐公式搬运得 $Z\prec X$。

## 2. 与 $X_B$ 一起恢复所有遗漏位

对 $c\notin B$ 记

$$
                       h_c=g_{B\cap c}(x_c).
$$

由 [09 §4](09-first-limit-enlargement.md)、[35 式 (4)](35-presentations.md)，每个 $h_c$ 都在 $M_B$ 内的首次极限初始值域内，故被 $F_0$ 固定，也被所有 $F_j$ 固定。$Y=V_{\lambda_*}^P$ 被所有 $F_j$ 作为集合固定。

在 $M_A$ 中取一个双射 $e:\lambda\to Y$，由 09 §1 可行。则

$$
             F_j(e)=F_{j+1}(e)\quad\text{对充分晚的 }j\notin D .
             \tag{2}
$$

这是 11 在 $M_B$ 中对子列模型 $M_A$ 的必要性。用 $e$ 对整列 $\langle h_c:c\notin B\rangle$ 作平坦码 $w\in X$，例如把各个图看成 $Y$ 的子集，按序列下标列出其下标集。由 (2)，$w\in Z$。具体地，可在 $X$ 中用 $\lambda$ 上良基关系的坍缩码同时表示 $Y,e$ 和各个 $h_c$。各个码均可在 $X_B$ 中取。整列的码未必在 $X_B$，但 $U_j$ 对它的每一个分量仍按 $F_j$ 作用，因为序列下标是自然数。故比较 $U_j(w)$ 与 $U_{j+1}(w)$ 时，所用的枚举相同，所编码的各个 $h_c$ 也相同。

$L(X_B,Z)$ 中有 $M_B$、$e$ 和 $w$，故能解出所有 $h_c$。对每个 $c$，用 $M_B$ 中已有的保留根列计算前缀 $g_{B\cap c}$ 在 $X_*$ 上的作用，再取 $h_c$ 的唯一原像即得 $x_c$。所以整个 $\vec x$ 已在这个模型中。按 03，$G\subseteq M_B$，故可恢复 $M=G[\vec x]$。另一方向因为两参数在 $M$ 中成立。

## 3. 排除所有原始子列底集

设 $E=\omega\setminus B$。若 $j\notin D$ 且 $b_j+1<b_{j+1}$，则

$$
       \operatorname{crit}(F_j)=\kappa_{b_j}<\kappa_{b_j+1}
                           <\kappa_{b_{j+1}}=\operatorname{crit}(F_{j+1}).
$$

所以 $\kappa_{b_j+1}$ 被 $F_j$ 移动，被 $F_{j+1}$ 固定。前者因为首次临界列共尾于 $\lambda$。该序数恰是 $\vec\kappa_E$ 的一项。若这样的 $j$ 有无限多个，$\vec\kappa_E$ 的平坦码就不在 $Z$。

若 $Z=X_C$ 对某无限 $C$ 成立，按 [04](04-intermediate-models.md) 和 (1)，有 $M=M_{B\cup C}$，故 $E\subseteq^* C$。于是 $\vec\kappa_E\in X_C$，矛盾。有限 $C$ 的约定 $X_C=X\cap G$ 也不行，因为 $X_A\subseteq Z$ 却含有在 $G$ 中不存在的共尾列。

这是底集层次的补充关系和生成关系。本文不从 $Z\cap X_B=X_A$ 直接推出 $L(Z)\cap M_B=M_A$，也不预设 $L(Z)$ 的 $V_{\lambda+1}$ 恰是 $Z$。
