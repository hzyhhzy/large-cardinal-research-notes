# 由任意坐标生成的第二族低秩底集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [89](89-sparse-bounded-bases.md)，仍记 $R_\omega=[I_0[X]]_Y$。对任意 $A\subseteq\omega$ 定义

$$
         \mathcal D_A=L(R_\omega,\vec x_A),\qquad
                   K[A]=X_*\cap\mathcal D_A .
$$

这里 $\mathcal D_A$ 用花体，以区别于在 $M$ 上加入高根的 $D_A$。当 $A$ 无限时 $\mathcal D_A=\mathcal S_A$ 由 89。以下是结论。

$$
 \begin{gathered}
     K[\varnothing]=R_\omega,\qquad K[\omega]=X_*,\qquad
                      K[A]\prec X_*,\\
     K[A]=\bigcup_{F\in[A]^{<\omega}} K[F],\qquad
     K[A]\cap K[E]=K[A\cap E],                                   \tag{1}\\
     x_i\in K[A]\iff i\in A,\qquad
     d_i\in K[A]\iff [0,i]\subseteq A,\quad
                                 d_i=g_{[0,i)}(x_i).
 \end{gathered}
$$

$K[A]\subseteq K[E]$ 和 $\mathcal D_A\subseteq\mathcal D_E$ 各等价于 $A\subseteq E$。当 $A$ 有限，$K[A]$ 是 $\mathcal D_A$ 的实际 $V_{\lambda_*+1}$。当 $A$ 无限，

$$
           K[A]=b_{t_A}(X_*),\qquad
         \mathcal D_A=L(K[A],\vec x_A),\qquad K[A]\in\mathcal D_A ,
                                                                    \tag{2}
$$

而 $\mathcal D_A$ 的 $V_{\lambda_*+1}$ 严格较大。先前 [60](60-finite-powers.md) 对原始见证的 $K_n$ 恰是 $K[[n,\infty)]$。

## 1. 无限列与有限截断

先设 $A$ 无限。按 89 式 (6)，$S_A=(D_0^A)^{-1}[R_\omega]$，其中 $D_l^A=I_l^A|X_A$。有

$$
          K[A]=\bigcup_l D_l^A[S_A]=b_{t_A}(X_*).                \tag{3}
$$

事实上每个 $D_l^A$ 的低图由 $\vec x_A$ 计算。故 $D_l^A[S_A]\subseteq K[A]$。给定 $z\in K[A]$，取 $l$ 使 $z\in D_l^A[X_A]$。在 $\mathcal D_A$ 中按低图反读这个原像，所得属于 $V_{\lambda+1}^{\mathcal D_A}=S_A$，得反向包含。对 $X_*=\bigcup_l I_l[X]$ 取 $b_{t_A}$ 像，按 89 §3 编码低图，恰得 (3) 的第二个等号。因此 $K[A]\in\mathcal D_A$。这些子结构递增，因为 $D_l^A=D_{l+1}^A\circ(J_l^A|X_A)$，且低图 $J_l^A|V_\lambda=t_A^+(i_l)\in S_A$。由 $S_A\prec X_A$ 得 $K[A]\prec X_*$。另外 $\vec x_A$ 的整列可在 $\mathcal D_A$ 编为 $Y$ 的子集，却不属于 $X_*$，否则 $P$ 中有一列临界点共尾于 $\lambda$。

若 $z\in D_l^A[X_A]$，$F$ 是 $A$ 的前 $l$ 项，则

$$
                    z\in K[A]\iff g_F(z)\in R_\omega .           \tag{4}
$$

这由上述的原像论证及 $g_F D_l^A=D_0^A$ 得出。这里 $g_F$ 为 $x_i^+$ 的升序普通复合。

对任意有限 $F$，有

$$
       K[F]=\{z\in X_*:g_F(z)\in R_\omega\},\qquad
           V_{\lambda_*+1}^{\mathcal D_F}=K[F].                  \tag{5}
$$

事实上 $F\subseteq n$ 时，$\mathcal D_F\subseteq L(R_{[n,\infty)})$ 由 [56 式 (5)](56-single-deletion-models.md)，故其 $Y$ 子集都在 $X_*$。给定 $z\in K[F]$，取 $r$ 使 $F\subseteq r$ 且 $z\in I_r[X]$。令 $A=F\cup[r,\infty)$，则 $D_{|F|}^A=I_r|X$，$z\in K[A]$，由 (4) 得 $g_F(z)\in R_\omega$。反向是对单个 $g_F(z)$ 沿低图反读原像，所需参数都在 $\mathcal D_F$。

(4)、(5) 即得 (1) 的并公式。并且 (5) 的计算在 $\mathcal D_A$ 里仅用 $R_\omega$、$Y$ 及有限子列。对 $w\in R_\omega$ 反读唯一候选原像，再检验正扩张的像是否为 $w$ 即可。候选确在 $X_*$，因 $w$ 和有限多个 $x_i$ 可在 $P$ 中作相同计算。故 $K[F]\in\mathcal D_F$。

## 2. 保持 $R_\omega$，重编号全部 $K[E]$

对无限 $A$，令 $f$ 为其递增枚举。则

$$
       b_{t_A}(R_\omega)=R_\omega,\quad
       b_{t_A}(\mathcal D_E)=\mathcal D_{f[E]},\quad
                  b_{t_A}(K[E])=K[f[E]].                         \tag{6}
$$

类取定义的像。首式由 $R_\omega=[I_0[X]]_Y$ 及 89 式 (7)，因 $I_0$ 在 $X$ 上的作用由 $\vec x$ 计算，这列被送到 $\vec x_A$。第二式由参数定义。第三式注意 $b_{t_A}(X_*)=K[A]$，故所得是 $K[A]\cap\mathcal D_{f[E]}$，正好等于 $K[f[E]]$，由 $\mathcal D_{f[E]}\subseteq\mathcal D_A$。

若 $F$ 有限，令 $l=|F|$，取无限 $A$ 以前 $l$ 项为 $F$。[56 式 (5)](56-single-deletion-models.md) 给出

$$
      \mathcal D_{[0,l)}=L(R_{[l,\infty)}),\qquad
                   K[[0,l)]=R_{[l,\infty)} .
$$

该底集初等于 $X_*$。由 (6)，

$$
             \mathcal D_F=L(K[F]),\qquad K[F]\prec K[A]\prec X_* .
$$

此处 $[0,l)$ 指原始自然数列的首段。特别 (1) 对空集及全体的两端由此和 89 得到。

对无限 $A$，将 [56 式 (5)](56-single-deletion-models.md) 的全列等式 $M=L(X_*,\vec x)$ 取 $b_{t_A}$ 像即得 (2) 的生成式。这里也可用 89 的 (7) 直接证明。确实 $D_0^A[S_A]\subseteq K[A]$，且其成员恰是能沿 $D_0^A$ 在 $K[A]$ 内反读的点，按 (3) 的同一个反读论证，便可恢复整个 $R_\omega$。

## 3. 交和单个坐标

先看任意两个余有限集 $A,E$ 和 $z\in X_*$。取 $r$ 足够大，使两个集合包含 $[r,\infty)$ 且 $z\in I_r[X]$。令 $y\in X$ 是其原像。由 (3) 的原像检验，

$$
              z\in K[A]\iff y\in S_A,\qquad
              z\in K[E]\iff y\in S_E .
$$

用 89 的交公式即得 $z\in K[A]\cap K[E]\iff z\in K[A\cap E]$。

现在给两个有限集 $F,G$，同样取 $r$ 覆盖两者且 $z\in I_r[X]$。由 (4)、(5)，

$$
                z\in K[F]\iff z\in K[F\cup[r,\infty)]
$$

对 $G,F\cap G$ 也成立，故由余有限情形给出有限下标的交公式。最后用 (1) 的有限子集并公式就给任意交。实际上每个点有一个最小的有限下标集，只要在某个有限支撑内取所有可用子集的交。因而 (1) 的交公式对任意多个集合也成立。

由 (6) 或 60 的定义，对 $j<\omega$，

$$
             K[\omega\setminus\{j\}]=K_1^{[j,\infty)}
$$

其中右边用 [52](52-internal-seed-sets.md) 的记号，见证为 $J_j$，底模仍是 $M$，低图为 $i_j$。由 52 式 (5)，$x_i$ 属于它当且仅当 $i\ne j$。$d_i$ 属于它当且仅当 $i<j$。取所有 $j\notin A$ 的交，给出 (1) 最后两条。模型及底集包含的刻画随即由 $x_i$ 的归属和定义得到。
