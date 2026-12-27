# I0 下交模型与首次极限的两种低部

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [55](55-bounded-seed-factors.md)、[58](58-exact-bounded-intersection.md)、[60](60-finite-powers.md)、[62](62-i1-intersection.md)。取任意无限 $A=\{a_0<a_1<\cdots\}$，$F=J_0^A$，$F_n=J_n^A$。用 60 的 $T_n,K_n$，令

$$
        P_n=L(T_n),\qquad P_\cap=\bigcap_n P_n,\qquad
        T_\infty=\bigcap_n T_n,\qquad P_0=M_A.
$$

$b_{n,n+1}$ 如 62，其低图为 $F_n|V_\lambda$，$b_{0,n}=b_n$。62 §§1–2 可在 $M_A$ 直接计算，不需要外部全选择迭代。仍有 $P_\cap\models\mathrm{ZF}$，$V_{\lambda+1}^{P_\cap}=T_\infty$，$L(T_\infty)\subseteq P_\cap$。本稿不要求 $A$ 余无限。

## 1. 直极限恰为 $L_A$

有

$$
      \lim_{\longrightarrow}(P_n,b_{n,m})=L_A=L(R_A),\qquad
               b_{0,\omega}=b_A,\qquad
               b_{n,\omega}|T_n=D_n|T_n .
                                                                   \tag{1}
$$

这里 $b_A$ 是 55 的初等映射，$D_n=I_n^A|X_A$。特别

$$
        K_n=V_{\lambda_*+1}^{b_n(P)}
             =X_*\cap P_n,\qquad R_A=X_*\cap P_\cap .
                                                                   \tag{2}
$$

$b_n(P)$ 表示按参数取像的类 $L(K_n)$。

取 60 §2 的 $e_n:P_n\to M_A$，则

$$
            e_{n+1} b_{n,n+1}= F_n e_n .
$$

在 $b_n[M_A]$ 上由 $e_n b_n=F^{\circ n}$ 和 $F_n F^{\circ n}=F^{\circ(n+1)}$ 可知。对 $V_\lambda$ 中的有界参数，$e_n,e_{n+1}$ 逐点不动，而 $b_{n,n+1}$ 和 $F_n$ 的作用一致。故按有界种子表示得整个等式。

于是 $I_n^A e_n:P_n\to P$ 相容，值域之并正是 55 的 $\mathscr R_A$。具体地，

$$
           I_n^A e_n(b_n(f)(c))=I_0^A(f)(I_n^A(c)),
           \qquad c\in V_\lambda ,
$$

而 $\bigcup_n I_n^A[V_\lambda]=Y$。坍缩即得 (1)，在 $T_n$ 上用 $e_n$ 逐点恒等和 $q_A$ 逐点固定 $R_A$。对 (2)，若 $y\in X_*\cap P_n$，它是 $Y$ 的子集。$e_n$ 逐点固定 $Y$ 且送 $Y$ 到 $Y$，故 $e_n(y)=y$。再用 $e_n(K_n)=X_*$ 得 $y\in K_n$。反向由 60，交式随即成立。

另有 $R_A\in P_\cap$。因为每个 $P_n$ 都能由 $F_n|V_\lambda$ 和 $K_n$ 恢复 $K_m=b_{n,m}(K_n)$ 全部尾列，取交即得。相同理由说明每个 $c_n=b_{n,n+1}|P_\cap$ 固定 $R_A$ 这个集合。

## 2. 用同一张码把 $Y$ 放在交的最低一层

有

$$
     Y\in L(T_\infty),\qquad |Y|^{L(T_\infty)}=\lambda,\qquad
                    X_*\cap L(T_\infty)=R_A .
                                                                    \tag{3}
$$

令 $E_m=D_m|V_{\kappa_{a_{2m}}}$。每个 $E_m$ 是 $Y$ 的成员，因为它是 $P$ 中的有界低秩对象。为说明这一点，$D_m$ 在给定的输入秩段上等于 $x_{a_m}\circ\cdots\circ x_{a_{2m-1}}$ 的限制，空复合取恒等。另有

$$
          \operatorname{ran} E_m
             =D_m[V_\lambda]\cap V_{\lambda_m}^P,\qquad
          \bigcup_m\operatorname{ran} E_m=Y ,
$$

第一式用 $D_m(\kappa_{a_{2m}})=\lambda_m$，第二式用阶段值域递增且并为 $Y$。

整列 $\vec E\in P_\cap$。固定 $n$，$P_n$ 含 $Y$，也含 $b_n(\vec x_A)$。后一列恰为删去前 $n$ 项的 $\vec x_A$，由 60 §2 的坍缩码论证及 $F^{\circ n}$ 对根列的移位。故 $P_n$ 中可统一作出 $m\ge n$ 的 $E_m$。有限缺项在 $Y$ 即可。

由 62 §2 的 $\lambda$ 枚举 $V_\lambda$ 及 $\vec E$，在 $P_\cap$ 可得 $Y$ 的 $\lambda$ 枚举。于是用 $\lambda$ 上的良基外延关系可将 $Y$ 及该枚举同时编码于 $T_\infty$，坍缩在 $L(T_\infty)$ 绝对。$R_A$ 中每个成员是 $P_\cap$ 中 $Y$ 的一个子集，可用同一枚举编码到 $T_\infty$，故亦在 $L(T_\infty)$。结合 (2) 得 (3)。这里未声称 $R_A$ 作为整个集合属于 $L(T_\infty)$。

作为推论，有

$$
      G[T_\infty]=M_A,\qquad T_\infty\in M_B\iff A\subseteq^* B .
                                                                    \tag{4}
$$

在 $G[T_\infty]$ 中用 (3) 求交，得到 $R_A$，再用 58 式 (6)。反向包含直接。第二式由第一式及 [04](04-intermediate-models.md) 的子列判据。

## 3. 对同一构造再作一次

在 $L_A$ 内从低图 $k|Y=b_{0,\omega}(F|V_\lambda)$ 出发照 62 取其底集交，记为 $T'_\infty$。于是

$$
       T'_\infty=b_{n,\omega}(T_\infty)
             =\bigcup_{m<\omega}D_m[T_\infty],\qquad
       D_m^{-1}[T'_\infty]=T_\infty\quad\text{在 }T_m\text{ 上}.
                                                                    \tag{5}
$$

第一个等号由该交的定义及 (1)，不论从哪一层起算，极限像均相同。$L_A$ 的每个成员来自某个 $P_m$。对 $T'_\infty$ 的成员在该阶段取原像，由初等性它在 $T_\infty$ 内，按 (1) 得第二个等号及原像公式。用 $D_m^{-1}[R_A]=T_m$ 还可将原像公式的定义域扩为 $X_A$。

因此 $R_A$ 与 $T'_\infty$ 在这里扮演不同角色。前者是交模型同 $X_*$ 的公共低部，后者是该交的最低层 $T_\infty$ 经直极限取像所得。两者严格不同，因为 $k|Y\in R_A\setminus T'_\infty$，由 57 在 $L_A$ 内的版本。
