# 两个低秩底集恢复全部稀疏模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [55](55-bounded-seed-factors.md)、[58](58-exact-bounded-intersection.md)、[79](79-hull-support.md)。对 $A\subseteq\omega$ 无限，令 $e=I_0^A:M_A\to P$，$Y=V_{\lambda_*}^P$，$X_*=V_{\lambda_*+1}^P$，$R_A=[e[X_A]]_Y$。

**定理。**

$$
                        L(X_*,R_A)=M_A .                            \tag{1}
$$

即使不给 $G=P[J_\omega]$ 中的高层见证参数，左侧仍可恢复整个 $M_A$。实际上 $e|\lambda$ 由 $X_*,R_A$ 直接给定。

## 1. 有界种子底集包含的一般比较

在 [57](57-i1-bounded-ultrapower.md) 的一般 I1 环境 $X=V_{\mu+1}$，设 $p,q$ 为两张任意的 I1 低图，临界列共尾，记 $B(p)=[p^+[X]]_{V_\mu}$。则

$$
          B(p)\subseteq B(q)\quad\Longrightarrow\quad
                      (\forall\alpha<\mu)\ p(\alpha)\ge q(\alpha).
                                                                    \tag{2}
$$

这放宽了 [81](81-root-domination.md)、[83](83-product-domination.md) 中对平方的要求。

在 $L(X)$ 中若有反例，对**所有**有序对取最小的违例 $\alpha$，取 $p,q$ 满足 $B(p)\subseteq B(q)$、$p(\alpha)<q(\alpha)$。令

$$
                     u=p\cdot p,\qquad w=p\cdot q .
$$

沿 $p^+$ 传递底集包含，得 $B(u)\subseteq B(w)$，因为对单个元素属于有界种子底集的检验在 $X$ 中是一阶的。并且

$$
           u(p(\alpha))=p(p(\alpha))<p(q(\alpha))=w(p(\alpha)).
$$

重要的是 $u,w\in B(p)\subseteq B(q)$。

如 81 §2，每个固定公式各自沿 $p^+$ 传递，再用 $B(q)\prec X$，可知 $L(B(q))$ 中 $u,w$ 在其底集上仍为 I1 低图。此处使用的是 $L(B(q))$ 对集合 $B(q)$ 的满足关系。由 57 式 (3)，内部计算的两个有界种子底集分别是 $B(u)\cap B(q)$ 和 $B(w)\cap B(q)$。于是包含关系仍成立。上面的严格不等式也在该模型成立，见证位置 $p(\alpha)<q(\alpha)$。由

$$
             b_q:L(X)\longrightarrow L(B(q)),\qquad
             b_q(\alpha)=q(\alpha),\qquad b_q(\mu)=\mu ,
$$

反映回一个小于 $\alpha$ 的违例，矛盾。此证不使用 82 的序列稳定性，也不需要高层真提升。

## 2. 上确界公式

在 $L(X_*,R_A)$ 中定义

$$
 \begin{split}
     \mathcal D&=\{q\in X_*:q\text{ 是 }Y\text{ 上的低图，临界列共尾于 }
             \lambda_*,\ q^+\text{ 在 } X_*\text{ 上初等，且 }
                                    R_A\subseteq B(q)\},\\
     f(\alpha)&=\sup\{q(\alpha):q\in\mathcal D\}
                                  \quad(\alpha<\lambda_*).
 \end{split}
$$

此检验只用给定的两个集合及其成员，在传递模型间绝对。特别，检验 $q^+$ 的初等性用的是 $X_*$ 作为一个给定结构，无需左侧模型自己的 $V_{\lambda_*+1}$ 恰好是它。

有

$$
             f(\alpha)=
           \begin{cases}
                    e(\alpha),&\alpha<\lambda,\\
                    \lambda_*, &\lambda\le\alpha<\lambda_* .
           \end{cases}                                             \tag{3}
$$

令 $F_m$ 为 $A$ 的前 $m$ 项，$p_m=g_{F_m}|Y$，按递增下标把原根作普通复合。对 $m\ge1$，由 58 或 83 式 (4)，

$$
                    B(p_m)=R_{F_m}\supseteq R_A,
                                 \qquad p_m\in\mathcal D .
$$

每个 $p_m$ 个别属于 $X_*$。反向，给任意 $q\in\mathcal D$。$B(q)$ 是 $P$ 中的 $X_*$ 子集。由 79 式 (5)，某个 $m\ge1$ 满足

$$
           B(p_m)=R_{F_m}\subseteq B(q).
$$

所以 (2) 给 $q(\alpha)\le p_m(\alpha)$，对所有 $\alpha<\lambda_*$ 同时成立。可见 $f$ 正是所有 $p_m$ 的逐点上确界。这里用到的整列 $p_m$ 仅在外部用于证明，左侧模型只须取 $\mathcal D$。

对 $\alpha<\lambda$，有 $e(\alpha)=p_m(I_m^A(\alpha))$。当 $m$ 足够大时，$\alpha$ 小于稀疏系统的第 $m$ 个临界点，故 $p_m(\alpha)=e(\alpha)$。此前各值均不超过它。对 $\alpha\ge\lambda$，有 $p_m(\alpha)\ge p_m(\lambda)=\lambda_m$，其上确界为 $\lambda_*$，完成 (3)。特别 $\lambda$ 是 $f$ 达到 $\lambda_*$ 的首处，也可只用上述两个底集识别。

## 3. 从序数图恢复低秩模型

在 $P$ 中取双射 $c:\lambda\to V_\lambda$。这是可能的，因为该模型中 $\lambda$ 不可达。$c$ 的平坦码属于 $X_A$。令 $c'=e(c)$，其平坦码在 $R_A$ 中，所以也在 $P$ 中。于是

$$
          e|V_\lambda=c'\circ(f|\lambda)\circ c^{-1}
                                        \ \in L(X_*,R_A).
$$

在左侧模型中对 $X_*$ 的每个成员沿该图取原像。所得正是 $X_A$。一向因为整个计算都在 $M_A$ 内，另一向由 $e[X_A]\subseteq X_*$。所以 $X_A\in L(X_*,R_A)$，而 $M_A=L(X_A)$，证明 (1)。

两个枚举无需在左侧模型中预先识别为相应的一对。若要求直接定义 $X_A$，亦可把 $c$ 遍历 $P$ 的全部该类双射，$c'$ 遍历平坦码属于 $R_A$ 的 $\lambda_*\to Y$ 双射，收集沿上述合成图的全部逆像。正确的一对保证完整性，所有其他对计算所得仍在 $M_A$ 的 $V_{\lambda+1}$，故不会多收。

## 4. 对两种交的后果

在 [78](78-lifted-intersection.md) 的记号下有

$$
              L(X_*,T_\infty)=L(X_*,R_A)=M_A .
$$

因为 [63](63-two-low-parts.md) 已给 $R_A=L(T_\infty)\cap X_*$。因此虽该稿的 $W_d,U_e$ 互不包含，且两者交失去幂集，对任意 $d,e$（含 $\infty$）这两个模型的最小共同传递 ZF 扩张都是 $M_A$。任一这样的模型含 $X_*,R_A$，反向 $M_A$ 已包含两侧。

特别 $P$ 加入单个 $R_A$ 就能恢复 $G=P[J_\omega]$ 的成员。若 $A$ 有限，则 $R_A\in P$，结论改为 $L(X_*,R_A)=P$，此时不使用本稿的共尾上确界。
