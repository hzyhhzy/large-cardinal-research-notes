# 稀疏生成元的低码若能作用于整个 $H$

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [主 27](../main/27-expanded-sparse.md)、[主 30](../main/30-ordinal-support.md)、[09](09-first-limit-enlargement.md)、[34](34-fixed-seeds.md)、[36](36-stationary-indices.md) 和 [38](38-quotient-homogeneity.md)。

固定无限 $A=\{a_0<a_1<\cdots\}$，$f(n)=a_n$。在 $Q_A$ 中令 $F=J^A_0$ 为 $X_A$ 上方的真见证，$F_m$ 是它的有限自应用移位。$t=\Pi_f|V_\lambda$，$i=J|V_\lambda$，于是

$$
        a=F|V_\lambda=\Pi_f(i)=t^+(i)\in X_A .
$$

由 [07](07-elementary-subsequences.md)，$a^+$ 也是整个 $X$ 的初等自嵌入。它是否有 $H=L_\Theta(X)$ 上的真提升是另外的问题。下面先假设有这样的提升 $u$ 且 $u\in N$，不预设 $u(X_*)=X_*$。各有限移位记为 $u_m$。

## 1. 无需额外假设的支撑

有

$$
    u\in D_A,\qquad u|\Theta\in Q_A,\qquad
    Y_A\subseteq\operatorname{Fix}(u)\cap\Theta .
    \tag{1}
$$

令 $D$ 为 $\omega\setminus A$ 中任意有限集，$e$ 递增枚举 $\omega\setminus D$。按稀疏映射的复合律，

$$
                  a=\Pi_e\bigl(\Pi_{e^{-1}\circ f}(i)\bigr).
$$

$\Pi_e$ 是有限个单项删除 $J_j$ 的普通复合。逐项使用 34 §4 的反向提升，得到 $N$ 中一张原始真见证，其相应有限次混合像为 $u$。故 $u\in D_{\omega\setminus D}$。由 36，$u$ 逐点固定每个 $Y_{\omega\setminus D}$，这些集合之并是 $Y_A$，故再由 36 得 $u\in D_A$。最后用 38 式 (5) 得序数图归属。

$F_m|V_\lambda=u_m|V_\lambda$ 对每个 $m$ 都成立，因为低图应用只在 $V_\lambda$ 上计算。在 $Q_A$ 中 $F_m$ 是从 $A$ 去掉前 $m$ 项后的生成元。因而对 $A_m=A\setminus\{a_j:j<m\}$，(1) 同时给出

$$
      u_m\in D_{A_m},\qquad u_m|\Theta\in Q_{A_m},\qquad
      Y_{A_m}\subseteq\operatorname{Fix}(u_m)\cap\Theta.
      \tag{2}
$$

## 2. 低部给出精确支撑

$Y=V_{\lambda_*}^P$ 在 $M_A$ 中由 $\lambda$ 枚举，见 09 §1。用这个枚举对传递闭包可由 $\lambda$ 枚举的对象编码。特别 $Y$、$k|Y$、每个 $x_i$、$\lambda_*$ 以下的序数都可用 $X_A$ 内的单个码表示。这里用 $\lambda$ 上良基外延关系的坍缩，不要求枚举本身由序数定义。因此 $u_m$ 和 $F_m$ 在这些对象上的作用相同。前者在 $M$ 中对关系码取自然延拓，后者在 $M_A$ 中使用同一个低图，两边的结果由同一个良基关系唯一坍缩。这证明

$$
      u_m(Y)=Y,\quad u_m(k|Y)=k|Y,\qquad
      \operatorname{Fix}(u_m)\cap\lambda_*
                    =Y_{A_m}\cap\lambda_* .
      \tag{3}
$$

对 $j\in A_m$，令 $\rho=g_{[0,j)}(\kappa_j)$。由 [23 式 (1)](23-iterated-root-support.md)，

$$
        \rho\in Y_{\omega\setminus\{j\}}\setminus Y_{A_m},
                   \qquad \rho<\lambda_* .
$$

故 $u_m(\rho)\ne\rho$。由 36 以及 (2)，得出对任意 $B\subseteq\omega$ 的精确判据

$$
                 u_m\in D_B\iff A_m\subseteq B.
                 \tag{4}
$$

特别若 $A$ 余无限，[33](33-preserving-the-base.md) 排除 $u_m(X_*)=X_*$，尽管 (3) 保持了低秩宇宙及极限见证低码，且 $u_m[X_*]\subseteq X_*$。

## 3. 两个不同的首次极限

$u$ 自己的首次极限以 09 的 $W_A$ 为底集，初始映射在 $X$ 上为 $D_0$。事实上每步在 $V_\lambda$ 上的作用等于 $F_m$ 的低图，于是 $V_\lambda$ 的直极限坍缩相同。对每个 $z\in X$，阶段映射在 $z$ 上由其低图的有界截段并确定。所有有限阶段的 $X$ 像的并给出整个新底集。特别 $I^u_0(\lambda)=\lambda_*$，且其实际 Prikry 种子恰为 $\vec x_A$，因为 $D_{m+1}(u_m|V_\lambda)=D_{m+1}^A(F_m|V_\lambda)=x_{a_m}$。

令 $B=u(X_*)$，这是 $\widehat u(J)=u\cdot J$ 的首次极限底集。一般 $B$ 不能由上段直接认作 $W_A$。有

$$
              B\subseteq W_A,\qquad
              B\ne W_A\quad(A\text{ 余无限}).
              \tag{5}
$$

记 $L_i=u\cdot J_i$，$y_i=u(x_i)$。它们分别是从 $u\cdot J$ 开始的移位和相应 Prikry 种子。由 (3) 及 $F$ 对保留列的移位，

$$
                y_i\in X_*,\qquad
                y_{a_n}=x_{a_{n+1}}.
                \tag{6}
$$

取 $z\in B$，则 $z$ 在所有充分晚的 $y_i^+$ 的值域内，原像允许在 $B$ 中。特别 $z$ 在所有充分晚的 $x_{a_n}^+$ 的值域内。有限个连续的这种值域之交等于对应普通复合的值域，因为每个在前的 $x_{a_n}$ 都在随后各个 $x_{a_l}^+$ 的值域中，且在 $B$ 内有同一先后关系。用 [主 36 §1](../main/36-absolute-tail-ranges.md) 的有界截段论证即得 $z\in W_A$。具体取起始项 $m$ 使上述结论对 $n\ge m$ 成立，令 $b=\{c\in V_\lambda:d_m(c)\in z\}$。当 $n$ 大，$d_n$ 逐点固定任意给定 $V_{\eta+1}$，其中 $\eta<\lambda$。于是 $z$ 在有限复合 $x_{a_m}\circ\cdots\circ x_{a_{n-1}}$ 下的原像与 $b$ 在 $V_\eta$ 上相同。用该复合送回，得到 $z,D_m(b)$ 在高度 $d_m(\eta)$ 以下截段相同。遍历 $\eta$ 即得 $z=D_m(b)$。

若 $B=W_A$，则从 $u$ 和 $u\cdot J$ 开始的两套首次极限扩张底相同，可用 [极限模型 20 式 (2)](../limit-models/20-regularity-recovery.md)，因为原始 $M$ 相同。由 $u$ 的 Prikry 表示，去掉首项的 $\vec x_A$ 仍从该底生成 $M$。但是它由 (6) 正是 $\vec y$ 的 $A$ 子列，按 04，$A$ 余无限时不能从同一个底生成 $M$。矛盾。

## 4. 第一个保留根不在 $B$ 中

若 $A$ 余无限，则

$$
                    x_{a_0}\notin B.
                    \tag{7}
$$

采用 [主 35 §3](../main/35-no-sparse-lifts.md) 的末步。令 $E=Y_A\cap\lambda_*$。由 (6)，作为 $\lambda_*$ 下序数值域的交，有

$$
           u(E)=Y_{A_1}\cap\lambda_*,\qquad
           E=u(E)\cap\operatorname{ran}(x_{a_0}|\lambda_*).
           \tag{8}
$$

若 $x_{a_0}\in B$，则所有充分晚的 $L_i$ 都固定它。对 $i\notin A$，$J_i(E)=J_{i+1}(E)$，故 $L_i(u(E))=L_{i+1}(u(E))$。由 (8)，对充分晚的此类 $i$ 有 $L_i(E)=L_{i+1}(E)$。

取这样的 $i$ 并要求 $\kappa_i>\operatorname{crit}(u)$。按升序从零编号，$E$ 的第 $\kappa_i$ 项是 $z_i=g_{A\cap i}(\kappa_i)$，见主 35 §3。由 (3) 它被 $u$ 固定，且 $L_i,L_{i+1}$ 均固定下标 $\kappa_i$，因为它们的临界点分别为 $u(\kappa_i),u(\kappa_{i+1})$。所以两者在 $z_i$ 上相同。但它们的值分别为

$$
        u(g_{A\cap i}(\kappa_{i+1})),\qquad
        u(g_{A\cap i}(\kappa_i)),
$$

矛盾。这里只需单个保留根在新底内便能使用末步，不依赖主 35 的统一阶段上界。

## 5. 一个反向分离点

若 $A$ 余无限，写 $T=D_0(t)$ 如 09，则

$$
               r=T^+(x_{a_0})\in B\setminus X_* .
               \tag{9}
$$

这把 [10](10-first-disagreement.md) 从偶数集扩到任意余无限 $A$，并给出新点在两个首次极限中的位置。

先对 $b\notin A$ 写 $h_b=g_{A\cap b}(x_b)$。如 09 §4，$h_b\in D_0^A[X_A]$，故由 35 式 (4) 在 $M_A$ 中使用，$F(h_b)=h_b$。由相同坍缩码有 $u(h_b)=h_b$。09 式 (4) 因此给出 $u(T)=T$，只用这些低图的逐点最终复合和 $u(Y)=Y$。再由 $I_0|V_\lambda=T\circ d_0$，$u(d_0)=d_1$，有

$$
       u(I_0|V_\lambda)=T\circ d_1 .
$$

这里 $d_m$ 用 09 §1 的记号。其正扩张应用于 $a$，得到 $T^+(D_1(a))=T^+(x_{a_0})$。该正扩张是 $u\cdot J$ 的首次极限初始映射在 $X$ 上的作用，故 $r\in B$。

记

$$
       T_1=\lim_{m\to\omega}\mathop{\bigcirc}_{a_1<b<m,\ b\notin A}
                      g_{A\cap[a_1,b)}(x_b)
$$

按小下标在左复合。用 $p^+(z)\circ p=p\circ z$ 把 $x_{a_0}$ 依次向左移过 $T$ 的因子，得

$$
            r\circ T=T\circ x_{a_0}=g_{[0,a_1)}\circ T_1 .
            \tag{10}
$$

在 $a_0$ 左侧的遗漏因子原来就是 $x_b$，在 $a_0,a_1$ 之间的因子移过 $x_{a_0}$ 后变成 $x_b$，其余因子移过后正好给 $T_1$。各处的普通复合均指 $Y$ 上的作用。

取充分晚的 $b\notin A$，写 $n=|A\cap b|\ge2$。比较 $J_b$ 和 $J_{b+1}$ 对 (10) 取像。它们对原始根列的逐项像仅在下标 $b$ 处不同。$T$ 对应的首个可能变动因子及其后的全部因子，临界点都大于 $\lambda_{n-1}$，因此两个 $T$ 像在该高度以下相同。在 $T_1$ 中首个变动因子的两个临界点却是

$$
          g_{A\cap[a_1,b)}(\kappa_{b+1}),\qquad
          g_{A\cap[a_1,b)}(\kappa_b),
$$

均严格小于 $\lambda_{n-1}$。在这两个点的较小者上，两幅 $T_1$ 像不同，因为后续因子的临界点更大，前方同一个映射是单射。后续因子的临界点严格增加，即使连续缺多个位置也成立，见 23 的同长字典序及异长区间。故 (10) 给出 $J_b(r)\ne J_{b+1}(r)$。这样的 $b$ 无界，按 03 的最终固定性 $r\notin X_*$。

所以在假设的全域提升下，$B$ 和 $X_*$ 是 $W_A$ 的两个互不包含的真子集。二者的秩低部都是 $Y$，并有同一极限见证低码。本稿未证明该假设成立，也未得到矛盾。
