# 稀疏移位下所有有限与无限交的拉回公式

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [40](40-incomparable-low-bases.md)、[44](44-pointwise-limit.md)、[60](60-finite-powers.md)，$A$ 取无限且余无限。令 $F=J_0^A$，$U=(F|V_\lambda)^+$ 在 $X$ 上作用。下文

$$
        D_m:X\to W_A,\qquad Z_j=U^{\circ j}(X_A),\qquad
        B_j=U^{\circ j}(X_*),
$$

各基底都按 40、44 的一阶解释取像。对任意 $S\subseteq\omega$ 令

$$
               Z[S]=\bigcap_{j\in S}Z_j,\qquad
               B[S]=\bigcap_{j\in S}B_j.
$$

每个 $Z_j\prec X$、$B_j\prec W_A$，$Z_0=X_A$、$B_0=X_*$。

## 1. 拉回公式

有

$$
       D_m^{-1}[B_j]= Z_{\min(m,j)},\qquad
       D_m^{-1}[C]= Z_m,\qquad
       Z_0\cap Z_j=T_j .
                                                                   \tag{1}
$$

$C$ 如 44，$T_j$ 如 60。每个 $D_m$ 在 $X_A$ 上的限制即 60 的 $D_m$。

首先 $D_m^{-1}[X_*]=X_A$。若 $D_m(z)\in X_*$，由 [09 §1](09-first-limit-enlargement.md) 的原像论证，给定输出和低图的码都在 $X_A$ 中，故存在同一原像 $z\in X_A$。反向即阶段映射的定义。对 $m\ge j$，将 $D_{m-j}^{-1}[X_*]=X_A$ 上的一阶解释施 $U^{\circ j}$，并用 $U^{\circ j}(D_{m-j})=D_m$ 即得第一式。对 $m<j$，有 $D_m=D_j\circ U^{\circ(j-m)}$，而 $D_j^{-1}[B_j]=Z_j$，再把 $Z_j$ 的定义沿 $U^{\circ(j-m)}$ 拉回即可。

44 的逐点最终值给第二式，或者直接取 44 式 (4) 的参数列 $\vec t$，用 $D_m(U^{\circ m}(\vec t))=D_0(\vec t)=\vec h$ 即得。于是

$$
     X_A\cap Z_m
       =D_m^{-1}[X_*\cap C]
       =D_m^{-1}[R_A]
       =T_m
$$

用 59 及 60 式 (2)。

## 2. 交只看两个端点

设 $S$ 非空，$r=\min S$。若 $S$ 有最大元 $s$，则

$$
         Z[S]=Z_r\cap Z_s=U^{\circ r}(T_{s-r}),\qquad
         B[S]=B_r\cap B_s=U^{\circ r}(K_{s-r}).
                                                                   \tag{2}
$$

若 $S$ 无限，则

$$
         Z[S]=U^{\circ r}(T_\infty),\qquad
         B[S]=B_r\cap C=U^{\circ r}(R_A),
        \qquad T_\infty=\bigcap_{j<\omega} T_j .
                                                                   \tag{3}
$$

这些交集均使用一阶解释。$T_j$ 可用 $X_A\cap Z_j$ 定义，$K_j$ 可用 $X_*\cap B_j$ 定义，各自的可数交也能统一作。$T_j$ 的低图定义还可在 $M_A$ 中使用，详情见 60。

先设 $r=0$。由 (1) 及 52，两个交分别是 $T_j$、$K_j$ 对 $j\in S$ 的交。两列递减，60 给出 (2) 和 (3)。一般情形只需先把 $S$ 左移 $r$ 后再施 $U^{\circ r}$，因为一切实数固定，且 $U(C)=C$ 由逐点最终值或 $U(\vec h)=\vec h$。

由 57、60，$T_j\prec X_A\prec X$ 且 $K_j\prec X_*\prec W_A$。又 $R_A\prec X_*$。把每个固定公式用同一解释搬运，得所有非空有限 $S$ 的 $Z[S]\prec X$ 及所有非空 $S$ 的 $B[S]\prec W_A$。对无限 $S$ 的 $Z[S]$ 这里没有声称初等。

特别地，对每个 $z\in W_A$，$\{j:z\in B_j\}$ 是自然数中的区间，可以为空、有限或为末段。有限区间 $[r,s]$ 对应的点满足 $z\in B_r\cap B_s$，再排除 $B_{r-1}$（$r>0$）及 $B_{s+1}$。对每个 $x\in X$ 的 $\{j:x\in Z_j\}$ 同理。若 $z=D_m(x)$，则 (1) 给出精确的截断规则

$$
       \{j:z\in B_j\}=\{j:\min(m,j)\in\{l:x\in Z_l\}\}.
$$

每个可能的区间实际都能实现。由 40，$x_{a_s}$ 的区间为 $[0,s]$，而 $T^+(x_{a_{r-1}})$ 的区间为 $[r,\infty)$，$r>0$，这里 $T$ 是 09 的稀疏重编号像。对这两点作平坦配对，所得点的区间是原区间的交，因为每个 $B_j\prec W_A$ 且两向编解码都唯一。这样包括空集和任意有限区间，整个 $\omega$ 取空集这个元素。再由 $W_A=\bigcup_m D_m[X]$，取足够晚的 $m$ 把所取点沿 $D_m$ 拉回，按截断规则，它在 $Z_j$ 中的区间也正是给定区间。
