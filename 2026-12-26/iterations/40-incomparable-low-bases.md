# 低秩稀疏生成元给出的一列不可比较基底

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿**不假设** [39](39-sparse-hypothetical-lift.md) 中的全域 $u$ 存在。只用 [07](07-elementary-subsequences.md)、[09](09-first-limit-enlargement.md)、[主 32](../main/32-linear-support.md) 等已经在原始 I0 下计算的事实。与 [极限模型 28](../limit-models/28-subbase-antichain.md) 的方向不同，这些基底有成员超出 $X_*$。

固定无限且余无限的 $A=\{a_0<a_1<\cdots\}$，取稀疏生成元 $F=J_0^A$，$a=F|V_\lambda$。令 $U=a^+:X\to X$，此处 $U$ 只表示该初等嵌入。$T$、$W_A$、$Y$ 仍如 09。令

$$
             B_n=U^{\circ n}(X_*),\qquad B_0=X_*,
$$

其中对整个 $X_*$ 取像的准确含义是下面的解释，不要求 $X_*\in X$。

**结论。** 各 $B_n\prec W_A$，都是 $Y$ 的子集族。对 $n\ge1$ 有

$$
 \begin{aligned}
       x_i\in B_n &\iff i<a_0\ \text{或}\ i=a_j,\ j\ge n,\\
       d_i=g_{[0,i)}(x_i)\in B_n &\iff i\notin A.
 \end{aligned}                                                     \tag{1}
$$

另外对 $n\ge0$ 和 $j\ge0$，

$$
           r_j=T^+(x_{a_j})\in B_n \iff j<n.
           \tag{2}
$$

因此 $m<n$ 时 $x_{a_m}\in B_m\setminus B_n$，$r_m\in B_n\setminus B_m$。这些结论本身没有给出 $L(B_n)$ 上的真提升。

## 1. 解释及正向归属

在 $X$ 上用 $\lambda$ 及 $V_\lambda$ 上的关系码解释传递闭包可由 $\lambda$ 枚举的对象。关系的良基性由不存在下降 $\omega$ 列验证，所有这类检验序列都在 $X$ 中。对 $Y$、$I_m|V_\lambda$、$\vec x$、$\vec x_A$、09 的 $d_m$、$T$ 以及 $Y$ 上每个单独的低码都可这样做。为与 (1) 的 $d_i$ 区分，下文用 $D_m|V_\lambda$ 表示 09 的 $d_m$。见证的低图及这些映射也可以当作单个平坦码使用。

取原始的 $I_m|V_\lambda$ 的码列。用各阶段的自然延拓在整个 $X$ 上的值域之并定义 $X_*$。这给出 $X$ 上的一阶解释，从而 $U$ 可把定义与参数一起送到一个新的子集族。由等价公式的初等性，这一过程与选用的码无关。用 $D_m|V_\lambda$ 的码列则解释 $W_A$。在 $M_A$ 中 $F(D_m|V_\lambda)=D_{m+1}|V_\lambda$，这是保留根的移位与尾复合定义。故在 $X$ 上也有同一作用，因两种作用在 $X_A$ 的码上一致。去掉首个阶段不改变递增并，于是

$$
                 U(Y)=Y,\qquad U(W_A)=W_A .
$$

$X_*\prec W_A$ 可逐公式在此解释中陈述，施 $U^{\circ n}$ 就得到 $B_n\prec W_A$。有 $U(x_{a_j})=x_{a_{j+1}}$，且 $U[X_*]\subseteq X_*$，因为每个 $x\in X_*$ 的码可以取在 $X_A$，其上实际按 $F$ 计算。由 [35 式 (4)](35-presentations.md) 在 $Q_A$ 内的版本，$F$ 固定 $D_0^A[X_A]$ 中的每个点。此值域正是所有保留根在 $X_*$ 上的自然延拓的值域之交，见 [主 33 §4](../main/33-prefix-reading.md) 经稀疏搬运。因此 $i<a_0$ 时 $U(x_i)=x_i$，而 $i\notin A$ 时 $U(d_i)=d_i$。后者用 $d_i$ 在每个 $x_j^+$ 的值域中，$j\ne i$，见 [28](28-seed-hulls.md)。得到 (1) 右推左。

记 $h_b=g_{A\cap b}(x_b)$，$b\notin A$。同样 $U(h_b)=h_b$，故 $U(T)=T$，用 09 的逐点极限式。于是

$$
             U^{\circ n}(I_0|V_\lambda)=T\circ(D_n|V_\lambda)
$$

作为单个关系码成立。若 $j<n$，则 $x_{a_j}=D_n(z)$ 对某 $z\in X_A$ 成立。故把上式的自然延拓应用于 $z$，得到 $r_j\in B_n$。

## 2. 每个 $r_j$ 都超出 $X_*$

先固定 $j$，记 $v=x_{a_j}$。对每个 $b\notin A$ 有 $h_b\in \operatorname{ran}v^+$。取其唯一原像 $h_b'$，则

$$
                 h_b\circ v=v\circ h_b'.
$$

各 $h_b'$ 是初等嵌入的低图，因 $v^+$ 的初等性逐公式反射。记 $\rho_b=\operatorname{crit}(h_b)$，$\rho_b'=\operatorname{crit}(h_b')$。则 $v(\rho_b')=\rho_b$。由 23，$\rho_b$ 依 $b$ 严格增大，且当 $l=|A\cap b|\ge2$ 时

$$
     \lambda_{l-1}<\rho_b<\lambda_l,\qquad
     \lambda_{l-2}<\rho_b'<\lambda_{l-1}.
$$

因而原像临界点列也严格递增共尾。令 $T'$ 为按 $b$ 升序的 $h_b'$ 普通复合之逐点极限，即有

$$
                r_j\circ T=T\circ v=v\circ T'.
                \tag{3}
$$

取 $b\notin A$ 足够晚，$b>a_j$，$l\ge2$。$J_b,J_{b+1}$ 固定 $v$，对 $\vec x$ 逐项作用只在下标 $b$ 处不同。因而两幅 $T$ 像在高度 $\lambda_{l-1}$ 以下相同。可是两幅 $T'$ 像在该高度以下不同。确实 $h_b$ 的临界点在两幅像中分别为 $g_{A\cap b}(\kappa_{b+1})$ 和 $g_{A\cap b}(\kappa_b)$，所以 $h_b'$ 的两个像临界点不同且都小于 $\lambda_{l-1}$。取较小者，后续因子在此处均不动，当项一边移动一边不动，之前的公共因子单射。对 (3) 比较，即得 $J_b(r_j)\ne J_{b+1}(r_j)$。这种 $b$ 无界，因此 $r_j\notin X_*$，与 39 §5 相同。最后对这一结论在 $X$ 中的表述应用 $U^{\circ n}$，得 $r_{j+n}\notin B_n$，完成 (2)。

## 3. 把必要条件化成有限项

设 $n\ge1$，$z\in X_*\cap B_n$。由 03 的阶段值域关系在 $X$ 中取像，可知 $z$ 在所有充分晚的 $U^{\circ n}(x_b)^+$ 的值域中，原像在 $B_n$ 内。对 $b\notin A$ 写

$$
       l=|A\cap b|,\qquad S=\{a_j:j<l\},\qquad
       C=\{a_j:n\le j<n+l\}.
$$

则

$$
           g_C(U^{\circ n}(x_b))=U^{\circ n}(h_b)=h_b.
$$

这里所有作用只用低图。为避免两个基底的原像混用，先记 $w=U^{\circ n}(x_b)\in X_*\cap B_n$。若 $z=w^+(y)$，$y\in B_n$，用 $w^+(w)=k|Y$，即得

$$
                           w^+(z)=k(z).
$$

此式在 $B_n$ 内由应用恒等式成立。因为左、右项都只需 $Y$ 上的有界截段计算，故对共同元素 $z$ 在 $X_*$ 中也成立。施 $g_C$ 后得到

$$
                    h_b^+(g_C(z))=k_l(g_C(z)) .
                    \tag{4}
$$

记 $k_0=k,\ k_{l+1}=k_l\cdot k_l$，用到了 $g_C\cdot k=k_l$。不必预设 $w$ 在 $P$ 上有提升。

取 $R$ 大于 $S,C,b,i$ 的全部下标。用主 32 §2 的 $E_j=E_j^R$、$K=J_R$、$B_C=\bigcirc_{j\in C}E_j$，其中本节的 $B_C$ 是有限复合项。令

$$
                H_b=B_S\cdot E_b,\qquad K_l=B_C\cdot K.
$$

作用于 $V_\lambda$ 的低图经 $I_R$ 分别送到 $h_b,k_l|Y$，故 $H_b\cdot H_b=K_l$。若 $z=x_i$，置 $Z_i=E_i$。若 $z=d_i$，置 $Z_i=B_{[0,i)}\cdot E_i$。式 (4) 下移成为纯项等式

$$
            H_b\cdot(B_C\cdot Z_i)=K_l\cdot(B_C\cdot Z_i).
            \tag{5}
$$

普通复合对单个纯项的应用均可展开。

## 4. 线性检验

在主 32 的线性模型里以 $e_j$ 记基向量，$n_i=n_{E_i}$。用主 32 式 (9) 于 $H_b$。由于 $H_b\cdot K_l=K_l\cdot K_l$，将 (5) 与此等式的仿射向量相减得

$$
        \mu(P_{Z_i}-P_K)=0,\qquad \mu=n_{H_b}L_{B_C}.
        \tag{6}
$$

具体地，$L_{H_b}-L_{K_l}=(P_{K_l}-P_{H_b})n_{H_b}$，前面的向量非零，而 $P_{B_C\cdot Z_i}-P_{B_C\cdot K}=L_{B_C}(P_{Z_i}-P_K)$。这里从有限应用项的相等推到线性模型，使用主 32 同一 [Laver 自由性](https://arxiv.org/pdf/math/9204204#page=1)。

按主 32 式 (6)、(10) 展开升序嵌套应用，

$$
      n_{H_b}=\sum_{j<l}2^{-j-1}n_{a_j}+2^{-l}n_b .
$$

这是因为在任意由较大下标泛函作的系数和为一的组合之前再应用 $E_h$，相应泛函变成该组合与 $n_h$ 的平均。把上式依次右乘 $L_{E_{a_j}}$，$n\le j<n+l$。将每一步除以二归一化。主 32 式 (10) 说每步只改动当前下标 $a_j$ 的系数，将其改成先前所有较小下标系数和的负一半。

记 $\mu=2^l\sum c_h n_h$。对任意固定 $i$，选遗漏下标 $b>i$ 足够晚，使 $a_l>i$，$l>n$。则在 $[0,i]$ 内的非零系数恰是保留位 $a_j$ 的系数，且

$$
    c_{a_j}=
         \begin{cases}
                2^{-j-1},& j<n,\\
                -\frac12\sum_{t<j}c_{a_t},& j\ge n .
         \end{cases}
$$

因首段非空，非空初段和均严格正，过了首段每次恰减半。

由主 32 式 (8) 和 [极限模型 28 §3](../limit-models/28-subbase-antichain.md)，若 $Z_i=E_i$ 则

$$
           \mu(P_{Z_i}-P_K)=2^l\left(2c_i+\sum_{h<i} c_h\right).
$$

对 $i=a_j,\ j<n$ 及 $i>a_0,\ i\notin A$ 均严格正。若 $Z_i=B_{[0,i)}\cdot E_i$ 则

$$
                  \mu(P_{Z_i}-P_K)=2^{l+i+1} c_i .
$$

为核对后一式，写 $Q_i=e_i-\sum_{h<i}e_h$。按 ad 28 的计算，

$$
    P_{Z_i}-P_K=2^R Q_i-e_R,\qquad
    P_{E_i}-P_K=2^{R-i}e_i-e_R.
$$

于是 $n_h(Q_i)=2^{i+1-R}$ 当 $h=i$，否则为零。这正给后一式。故 $i\in A$ 时 (6) 同样不可能，完成 (1)。
