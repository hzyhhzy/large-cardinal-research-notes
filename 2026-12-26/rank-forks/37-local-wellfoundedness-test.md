# 37　先完成低处递归，再检验种子处的良基性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

续 [34](34-uniform-seed-prediction.md)。本篇得到一个带任意 $A\subseteq x$ 的局部检验。检验在两种情形给出相反的值。两种情形的上图可以不同，尚无矛盾。

## 1　统一判定界

采用 [Goldberg 第 4 节与定理 4.2](https://arxiv.org/pdf/2106.05916#page=17) 的良基滤子及 Ketonen 序。良基性可只检验序数幂上的模滤子严格序。任意集合上的良基关系有序数值秩函数，逐点使用该秩函数即可归约。本文只用到如下后果。若 $D$ 是 $u$ 上的良基滤子而 $g(v)$ 在 $D$ 几乎处处是 $v$ 上的良基滤子，则不可能有

$$
                 \forall Z\in D\quad
                    \{0<v<u:Z\cap v\in g(v)\}\in D.              \tag{1}
$$

否则 $D<_k D$。可在例外的正序数上补取主滤子。

也可直接证明 (1)。记 $X$ 为使 $g(v)$ 良基的正序数 $v<u$ 组成的 $D$ 大集。递归定义函数 $l$，在 $X$ 外取零，在 $v\in X$ 令

$$
        l(v)=\operatorname{rank}_{<_{{g(v)}}}(l\restriction v)+1 ,
$$

秩在逐点不超过 $l\restriction v$ 的函数集合上计算。模滤子的严格关系在该集合上良基，因为已定义的值域有序数界。对每个逐点不超过 $l$ 的 $f$，令 $f^*(v)$ 为同一关系下 $f\restriction v$ 的秩，在 $X$ 外取零。于是 $f^*\le l$，且 $l^*<_D l$。若 (1) 成立，则 $f<_D h$ 蕴含 $f^*<_D h^*$，对 $Z=\{w:f(w)<h(w)\}$ 应用 (1) 即得。故该保序映射在良基关系中把 $l$ 送到严格更低的位置，矛盾。

在 [27](27-unbounded-upper-fork.md) 定 $p,H$ 前，固定一个大于 $\theta$ 的序数 $J$。对每个 $u\le\theta$ 上的非良基滤子，取其首个非良基的序数幂，要求 $J$ 大于这些指数的共同界，并为关系、见证子集和秩表留足余量。可先取指数共同界，再把所需集合的秩统一取界。把 $J$ 纳入 $p$。下文中小滤子的良基性只检验这一固定界以下的幂。对所有高局部上图 $e$，

$$
                      W_e=\{Z\subseteq x:x\in e(Z)\}
$$

都是良基超滤。对每个需检验的序数 $\zeta$，映射 $f\mapsto e(f)(x)$ 将 $\zeta^x$ 上的模 $W_e$ 严格序保序送入序数。特别，任意非空族的这类超滤之交也是良基的，因为模交的比较蕴含模任一成员的比较。

## 2　低处先行的递归

对每个正 $u$，按 $u$ 的次序求 $D_u$ 及一位真值 $B(u)$。允许给定一个初始族 $S_{u,0}$，由 $u$ 上的良基超滤组成，可为空。它能依赖所有已经算完的 $D_v,B(v)$，$0<v<u$。在 $u$ 处递归

$$
 \begin{aligned}
       D_{u,\xi}&=\bigcap S_{u,\xi}\qquad\text{在后者非空时},\\
       S_{u,\xi+1}&=\{W\in S_{u,\xi}:\forall Z\in D_{u,\xi}\quad
                    \{0<v<u:Z\cap v\in D_v\}\in W\}.
 \end{aligned}
$$

极限时对 $S$ 取交。遇到空族或相邻两项相同即停，因每步严格减少时留下不同的子族，必在相应幂集的 Hartogs 数以前停止。也可在选择 $J$ 时为所有 $u\le\theta$ 把这些界和计算表一同预留。

若停在非空族，取 $D_u$ 为其交。若停在空族，取 $D_u$ 为此前全部 $D_{u,\xi}$ 的并，若一开始便空则置 $D_u=\{u\}$。这始终是正常意义的真滤子，因为此前的非空交单调增加。令 $B(u)$ 表示 $D_u$ 良基，并以 $B\cap u$ 记此前 $B(v)$ 成立的正序数集。只有首次在非零极限阶段变空，才可能 $B(u)$ 失败。

尤其，若 $S_{u,0}$ 中每个超滤都包含 $B\cap u$，则该处必停在空族。否则稳定的非空交 $D_u$ 良基且包含 $B\cap u$，按停止条件和 $g(v)=D_v$ 得 (1)。

## 3　允许任意子集参数

对 $u\le x$ 取 $\mathcal H_u$ 如 [34](34-uniform-seed-prediction.md)，将 $x$ 换成 $u$。令 $\mathcal W_u$ 收集所有来自 [34 §1](34-uniform-seed-prediction.md) 的 $E(u)$ 见证的种子超滤，另查滤子良基并包含全部 $\operatorname{Fix}_u(h)$，$h\in\mathcal H_u$。低处的见证都在 $r(x)$ 下，故给定 $p,x$ 可在稍高于 $G(x)$ 的段里正确算出 $u<x$ 的表。

$\mathcal W=\mathcal W_x$ 为集合。逐个取首次出现高度的共同界，故 $E(x)$ 的任何充分高的高度 $\rho_i$ 上，目标段 $V_{\rho_i}$ 用其所见到的较早见证便正确算出 $\mathcal W$。同时本次的 $W_e$ 也属于 $\mathcal W$，由 [34 (6)](34-uniform-seed-prediction.md) 及第 1 节即得。对 $A\subseteq x$ 记

$$
                  C_A=\{W\in\mathcal W:A\in W\},\qquad
             \mathcal C=\{C_A:A\subseteq x\}.
$$

若 $d$ 是 $e$ 的配对下图，则 $e(A)\cap x$ 在 $\operatorname{Fix}_x(d)$ 上等于 $A$，因而 $C_{e(A)\cap x}=C_A$。

现固定任意 $A\subseteq x$。在每个 $0<u<x$，由本地的 $\mathcal W_u,A\cap u,F(u)$ 选取一位 $\varepsilon_u$，若 $F(u)$ 是在 $C^u_{A\cap u}=\{W\in\mathcal W_u:A\cap u\in W\}$ 处取值为 $0$ 或 $1$ 的函数，就用它在该处的值，其余取零。递归初始族为

$$
 S_{u,0}=
   \begin{cases}
      \mathcal W_u & \varepsilon_u=1,\\
      \{W\in\mathcal W_u:B\cap u\in W\} & \varepsilon_u=0.
   \end{cases}                                                     \tag{2}
$$

记所得低表为 $D^A,B^A$。$F$ 是 [34 (4)](34-uniform-seed-prediction.md) 的预测函数。所有这些定义只使用 $p,x,A$ 和前述有界计算，故可沿 $e$ 搬运。

对任一充分高的 $e$，用撇号表记沿 $e$ 搬运后直到 $x$ 的计算。特别

$$
       D'_x=e(D^A)(x),\qquad
       B'(x)\ \Longleftrightarrow\ B^A\in W_e.
$$

$D'_x$ 是用低表 $D'_v$ 计算的。**不能**直接认为 $D'_v=D_v^A$，因为 $e(A)\cap v$ 与 $A\cap v$ 未必相同。

## 4　上图给出的成员必留下

若 $W_e\in S'_{x,0}$，则 $W_e$ 留到非空的稳定阶段，从而 $B'(x)$ 成立。

先注意 $D'_x$ 包含每个已经定义的 $D'_{x,\xi}$，无论最后是否停在空族。又因 $S'_{x,0}$ 非空，其中所有成员都包含 $T=\operatorname{Fix}_x(d)$，所以 $T\in D'_x$。对任一 $Z\in D'_x$，有 $e(Z)\cap x\in D'_x$。写

$$
                  R=\{0<v<x: Z\cap v\in D^A_v\}.
$$

由目标处的等式 $e(D^A)(x)=D'_x$，有 $R\in W_e$，故 $e(R)\cap x\in W_e$，即

$$
             \{0<v<x:e(Z)\cap v\in D'_v\}\in W_e.               \tag{3}
$$

还要把 (3) 中的 $e(Z)$ 换回 $Z$。由 $S'_{x,0}\ne\varnothing$，源端 $S_{v,0}\ne\varnothing$ 在 $W_e$ 几乎处处成立。对 $v\in T$，$e(v)=v$，故目标端 $S'_{v,0}\ne\varnothing$ 也在 $W_e$ 几乎处处成立。对这样的 $v\in T$，$d$ 固定 $G(v)$，且 $d\restriction V_{G(v)}\in\mathcal H_v$。所以 $T\cap v\in D'_v$，即使该处最终停在空族也是如此。于是 (3) 等价于

$$
                  \{0<v<x:Z\cap v\in D'_v\}\in W_e .
$$

这同时给出 $W_e$ 在每个后继阶段的保留条件，极限阶段取交显然仍保留。故不能停在空族。

## 5　同时读出二值函数

当 $\varepsilon'_x=1$，有 $W_e\in S'_{x,0}$，故 $B^A\in W_e$。当 $\varepsilon'_x=0$，若 $B^A\in W_e$，则 $B'\cap x=e(B^A)\cap x\in W_e$，仍使 $W_e\in S'_{x,0}$。由第 4 节必停在非空族，但此时整个初始族都包含 $B'\cap x$，违反第 2 节。

所以对任意 OD 的 $q:\mathcal C\to 2$，任一充分高的上图若有 $e(F)(x)=q$，便满足

$$
            \boxed{\forall A\subseteq x\qquad
                    B^A\in W_e \ \Longleftrightarrow\ q(C_A)=1.}   \tag{4}
$$

计算正确的高度界不依赖 $A$。由 [34 (4)](34-uniform-seed-prediction.md)，每个这样的 $q$ 都有任意高的实现。特别，$q$ 与 $q'$ 若在任一 $C_A$ 处不同，则两者的所有充分高实现所属的超滤族被单个 $B^A$ 分开。

该结论目前只保证 OD 的标号。允许任意 $q$ 会导致不同问题，不能用 $V$ 中任意子集的个数替代这里可实现的标号个数。
