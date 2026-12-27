# 删除单个位置等于加入一个低图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [55](55-bounded-seed-factors.md) 的 $L_A=L(R_A)$、$b_A$、$q_A$。尽管 $R_A$ 随 $A$ 增大而缩小，内部模型的包含有更强限制。对无限 $A,B$，

$$
         L_A\subseteq L_B
            \iff B\subseteq A\ \text{且}\ |A\setminus B|<\omega .
                                                                    \tag{1}
$$

其中一个方向立刻来自 55 式 (5)。确实若 $L_A\subseteq L_B$，取 $\lambda_*+1$ 秩段得 $R_A\subseteq R_B$，而 $R_A\in L_B\subseteq M_B$，故有这两个条件。

## 1. 一个位置的低图

设 $A=\{a_0<a_1<\cdots\}$，$i=a_l$，$B=A\setminus\{i\}$。写

$$
        t=d_l^A=g_{A\cap i}(x_i),\qquad U=t^+ .
$$

有

$$
      t\in R_B\setminus R_A,\qquad
              U[R_B]\subseteq R_A,\qquad
                   L_B=L(R_A,t).
                                                                    \tag{2}
$$

记 $F_l=J_l^A$，$e_A=I_0^A,\ e_B=I_0^B$。现在 $M_A=M_B$。由 55 式 (3)，$e_BF_l=e_A$。在低端有

$$
                 e_B(F_l|V_\lambda)=t .
$$

因为删掉第 $l$ 项后，$e_B=g_{A\cap i}\circ I_{l+1}^A$，而 $I_{l+1}^A(F_l|V_\lambda)=x_i$。这给出 $t\in R_B$。由 [53 式 (3)](53-mutual-range-obstruction.md) 用于 $z_{\{a_0,\ldots,a_l\}}$，有 $t\notin K_\infty^A$，所以 $t\notin R_A$。

用 $U$ 在 $X_*$ 上的作用，有

$$
                  U(e_B(z))=e_A(z)\qquad(z\in X_A).
                                                                    \tag{3}
$$

这里也可把 $F_l|V_\lambda$ 在 $X_A$ 上的自然延拓运算经 $e_B$ 搬运。因 $Y$ 中的参数仍送到 $Y$，由 [54 §1](54-hull-and-local-roots.md) 的平坦编码即得 $U[R_B]\subseteq R_A$。此外 $U|R_B$ 在 $R_B$ 上初等，因它由 $b_B$ 搬运同一个低图而得，或用 $R_B\prec X_*$。

## 2. 两个模型的恢复公式

给定 $D\subseteq X_*$，记 $[D]_Y$ 为把 $D$ 中的所有 $Y\to X_*$ 函数码在 $Y$ 的元素上求值后，与 $D\cup Y$ 合并的集合。采用完备的平坦关系编码，坏码可给默认空输出。若 $D\subseteq R_A$，则 $[D]_Y\subseteq R_A$，由 $Y\subseteq R_A\prec X_*$。对 $R_B$ 同理。

由 (3) 和第 1 节，

$$
      R_A=[U[R_B]]_Y,\qquad
      R_B=[\{t^{-1}[d]:d\in R_A\}]_Y .
                                                                    \tag{4}
$$

首式因为 $U[R_B]$ 包含 $e_A[X_A]$，其函数码与有界参数已生成 $R_A$。第二式中

$$
               t^{-1}[d]=\{y\in Y:t(y)\in d\}.
$$

所有这些集合在 $R_B$ 内，因 $t,d\in R_B$。而对 $d=e_A(z)$，逆像正好是 $e_B(z)$，由 (3) 及初等性。故同一生成公式给出第二式。

式 (4) 的运算只须 $Y$、低图 $t$ 和相应输入。正向得到 $R_A\in L_B$，反向得到 $R_B\in L(R_A,t)$。所以 (2) 成立。归纳有限次删除即得 (1)。

## 3. 逐段删除与极限

特别写 $A^{(m)}=\{a_j:j\ge m\}$。则

$$
 \begin{aligned}
       L_{A^{(m+1)}}&=L(R_{A^{(m)}},x_{a_m})\supsetneq L_{A^{(m)}},\\
       \bigcup_m R_{A^{(m)}}&=X_*,\qquad
       L(R_A,\vec x_A)=M_A .
 \end{aligned}                                                     \tag{5}
$$

第一个式子是每次删除首项。第二个式子因为 $I_m^A[X_A]\subseteq R_{A^{(m)}}$，所有阶段值域之并就是 $X_*$。在 $L(R_A,\vec x_A)$ 中可以用 (4) 逐步恢复这一列底集，从而得到 $X_*$。最后从 $\vec x_A$ 计算 $I_0^A|V_\lambda$，对 $X_*$ 中每个集合取逆像即可得到全部 $X_A$，故得第三式。

对 $A=\omega$，每个 $L_{A^{(m)}}$ 均与 $P=L(X_*)$ 互不包含。确实 $x_m$ 不在前者，由 [52](52-internal-seed-sets.md) 的 $K_\infty$ 判据。另一方面其整套底集 $R_{A^{(m)}}$ 不在 $G$ 中，用 55 式 (5) 及 $M_\varnothing=G$。故 (5) 的基底并不表示 $P$ 是这列内模型作为集合或类的并。
