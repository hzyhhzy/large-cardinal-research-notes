# 从保留列内部读出可数完备的全部低种子

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

依 [40](40-incomparable-low-bases.md)、[44](44-pointwise-limit.md)、[50](50-complete-seeds.md) 和 [51](51-all-infinite-subextensions.md)。本稿的 $A=\{a_0<a_1<\cdots\}$ 可为任意无限集。对 $m\le l<\omega$ 记

$$
       p^A_{m,l}=g_{\{a_j:m\le j<l\}},\qquad
                  d_l^A=p^A_{0,l}(x_{a_l}).
$$

取值域只用 $X_*$ 上的自然延拓。定义

$$
 \begin{split}
  K_\infty^A&=\{b\in X_*:(\forall^\infty l)\
                   b\in\operatorname{ran}(d_l^A)^+\},\\
  K_n^A&=\{b\in X_*:(\forall^\infty l)\
           p^A_{n,n+l}(b)\in\operatorname{ran}(d_l^A)^+\},
                                \qquad n<\omega .
 \end{split}                                                       \tag{1}
$$

这些定义只用 $\vec x_A$ 和 $X_*$，故 $K_j^A\in M_A$，且 $K_j^A=\Pi_A(K_j^\omega)$ 对 $j\le\infty$ 成立。这里 $\infty$ 只是额外下标。原始全列用 $\omega$ 作上标。

**定理。** 若 $A$ 余无限，则

$$
        K_\infty^A=X_*\cap C,\qquad K_n^A=X_*\cap B_n.
                                                                  \tag{2}
$$

于是 $K_n^A$ 恰是 $F^{\circ n}$ 在 $X_*$ 上导出、对 $M$ 仍可数完备的种子集，其中 $F=J_0^A$。不要求外部把每个导出超滤子都放进 $M_A$。对任意无限 $A$、任何 $D\subseteq\omega$ 和 $0<j\le\infty$，

$$
                    K_j^A\in M_D\iff A\subseteq^*D .
                                                                  \tag{3}
$$

有限 $D$ 时 $M_D=G$。若 $A$ 余有限，则 (2) 不适用，该情形仍按 (1) 定义。

## 1. 对遗漏位的检验转成对保留位的检验

给 $b\in X_*$，取 $m\ge n$ 足够大，使 $b\in I_{a_m}[X]$。令 $p=p^A_{n,m}$。按 [51 §2](51-all-infinite-subextensions.md)，令 $r=a_m$，在余无限情形有

$$
    b\in B_n\iff(\forall^\infty c\notin A)\
         p(b)\in\operatorname{ran}h_c^+,\qquad
                         h_c=g_{A\cap c}(x_c).
$$

由该稿 §1，对 $y\in I_{a_m}[X]$，$c\ge a_m$，判定 $y\in\operatorname{ran}h_c^+$ 只用 $A\cap a_m$ 和 $l=|A\cap c|$，把 $c$ 换为 $a_l$ 不改结果。又一经成功即在所有更长的长度成功，故

$$
       y\in C\iff y\in K_\infty^A
                      \qquad(y\in I_{a_m}[X]).
$$

这里在 $W_A$ 和 $X_*$ 判相同输入的值域一致，见 [46 §2](46-pullback-bases.md)。让 $m$ 充分大得到 (2) 第一式。

注意 $p(b)\in I_{a_m}[X]$。对 $l\ge m$，

$$
             p^A_{n,n+l}(b)=k_{m-n}^{\circ(n+l-m)}(p(b)).
$$

与 51 §2 一样，右边的 $k_{m-n}$ 迭代不改变在 $(d_l^A)^+$ 值域中的资格。因此对任意无限 $A$，

$$
           b\in K_n^A\iff p^A_{n,m}(b)\in K_\infty^A
                        \qquad (m\ge n,\ b\in I_{a_m}[X]).
                                                                  \tag{4}
$$

余无限时即得 (2) 第二式。特别对固定 $b$，所有充分大的 $n$ 取 $m=n$，所以 $b\in K_n^A$ 最终等价于 $b\in K_\infty^A$。

## 2. 两类低图和模型归属

写 $d_i=d_i^\omega$。由 (2) 及 40 的两种检验，对 $0<n<\omega$ 有

$$
 \begin{aligned}
      d_i\in K_n^A&\iff i\notin A,&\qquad
        x_i\in K_n^A&\iff i<a_0\ \text{或}\ i=a_j,\ j\ge n,\\
      d_i\in K_\infty^A&\iff i\notin A,&
        x_i\in K_\infty^A&\iff i<a_0 .
 \end{aligned}                                                   \tag{5}
$$

先得余无限情形，第二行用逐点最终值。一般情形，取严格递增 $f:\omega\to\omega$ 遗漏无穷多项，固定下标 $0,\ldots,i$ 及 $a_0$。则 $\Pi_f$ 固定所检验的 $d_i,x_i$，将 $K_j^A$ 送到 $K_j^{f[A]}$。定义 (1) 在目标与 $M$ 中相同，故对后者用已知的结论即可。相同论证给出 $K_0^A=X_*$。

由 (1) 对每个 $i$ 有 $J_i(K_j^A)=K_j^{\sigma_i[A]}$，其中 $\sigma_i$ 按递增次序跳过 $i$。若 $i\in A\setminus D$，则 $d_i$ 属于 $J_i(K_j^A)$ 却不属于 $J_{i+1}(K_j^A)$，用 (5)。若这样的 $i$ 无界，由 [11](11-equalizers.md) 得 $K_j^A\notin M_D$。另一方向由 $K_j^A\in M_A$ 和子列包含给出，证明 (3)。

特别地，固定正整数 $n$ 时，全族 $K_n^A$ 构成反链。若 $K_n^A\subseteq K_n^D$，由 $d_i$ 得 $D\subseteq A$。令 $D=\{a_{s_j}:j<\omega\}$。若 $s_{n-1}\ge n$，则 $x_{a_{s_{n-1}}}$ 属于前者不属于后者，矛盾。故前 $n$ 项必须相同，其后的每一个 $a_j$ 也必须在 $D$ 中，否则 $x_{a_j}$ 仍给矛盾。因此 $A=D$。本段只对有限正 $n$ 断言反链。

## 3. 极限集的两个内部描述

一经成功即长久成功还给出

$$
     K_\infty^A=\bigcup_{l<\omega}
                 \big(I_{a_l}[X]\cap\operatorname{ran}(d_l^A)^+\big).
                                                                  \tag{6}
$$

右侧各项递增。确实若 $b\in I_{a_l}[X]$ 且当次成功，则由 51 §1 以后每次都成功。右侧使用原始阶段表示，并非声称这列阶段值域属于 $M_A$。

另一个描述只用 $M_A$ 中的阶段。设 $A$ 余无限，$F=J_0^A$，$D_m^A:X_A\to X_*$ 为其第 $m$ 段首次极限图。令 $T_m$ 为 $a\in X_A$ 中使 $F^{\circ m}$ 在 $X_A$ 上以 $a$ 为种子导出的测度对 $M$ 仍可数完备的全体。则

$$
             K_\infty^A=\bigcup_{m<\omega} D_m^A[T_m],
                  \qquad
             T_m=(D_m^A)^{-1}[K_\infty^A].
                                                                  \tag{7}
$$

确实由 50 §5，检验的充要条件是 $D_m^A(a)\in B_m$。在 $D_m^A[X_A]$ 上此式等价于属于 $C$，见 44 §1 中逐点最终值的阈值。这给出逆像公式；各阶段值域之并为 $X_*$，故并的公式随之成立。因此这一列 $T_m$ 也能在 $M_A$ 中统一获得。
