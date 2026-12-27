# 两个首次极限的直接比较与共同低秩

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [21](21-second-ground.md)、[24](24-finite-factorization.md) 的原始底集及保参数见证 $u$。这里**不预设** $G\subseteq G_u$。所有对带谓词模型的迭代均用适当化与扩展超幂。设

$$
   \rho=\operatorname{crit}(u),\quad u_0=u,\quad
   u_{m+1}=u_m\cdot u_m,\quad N_m^u=M[u_m],\quad
   \widehat e_m:N_m^u\longrightarrow G_u,\quad e_m=\widehat e_m|M.
$$

写 $\widehat e=\widehat e_0,\ e=e_0,\ \delta=e(\lambda),\ B_u=e(X),\ W_u=e(V_\lambda),\ P_u=L(B_u),\ G_u=P_u[k_u]$。原迭代的首次极限仍用 $\widehat I_0:N\to G=P[k]$，$W=V_{\lambda_*}^P$，$X_*=(V_{\lambda_*+1})^P$。令

$$
                             \ell=\widehat I_0(u).
$$

它是 $G$ 中作用于 $H_*$ 的见证，$\operatorname{crit}(\ell)=I_0(\rho)$。

## 1　共同的低秩

**命题。** $W\in G_u$，且 $I_0(c)\in G_u$ 对所有 $c\in X$ 成立。若 $b:\lambda\to V_\lambda$ 是在 $X$ 中平坦编码的双射，则 $b_0=I_0(b)$ 也在 $G_u$。特别地

$$
                        V_{\lambda_*}^{P}\subseteq G_u.
                                                                    \tag{1}
$$

这里 $V_{\lambda_*+1}^P=X_*$ 还未放进 $G_u$。

证。由 24 式 (9)，$u$ 固定 $b_0$，也固定 $W$。若 $u(z)=z$，则由应用恒等式，所有 $u_m$ 都固定 $z$。每个序数被充分晚的 $u_m$ 固定，故 $b_0$ 枚举的每个 $W$ 成员都最终固定。$W$ 传递，故 $W,b_0$ 遗传最终固定。按 [Schlutzenberg 引理 6.4](https://arxiv.org/pdf/2006.01077#page=32) 相应版本得到 (1)。再用 (9) 固定每个 $I_0(c)\subseteq W$ 即可。以同样方法有 $k|\theta\in G_u$，因为这是被固定的序数图。

这里亦有 $\delta\le\lambda_*$ 及 $|\lambda_*|^{G_u}=\delta$。前者由 (5) 的固定序数与 [iterations 14 §3](../iterations/14-shifted-nonreflection.md) 的应用，后者由 [21 §1](21-second-ground.md) 的共同后继基数计算。此处 21 的这两步不需要全基底包含。

## 2　到原首次极限的比较

存在 $N$ 内可定义的初等映射

$$
                F:G_u\longrightarrow P[\ell]\subseteq G,
      \qquad F(B_u)=X_*,\quad F(k_u)=\ell,\qquad
                F\circ\widehat e=\widehat I_0|N_0^u .              \tag{2}
$$

最后一个等式在 $N_0^u$ 上比较逐项作用。其目标是右侧在 $G$ 中由相应参数定义的 $P[\ell]$。

为证此式，用 $U=\widehat u:N\to T\subseteq N$，令 $T_0=N$，$T_m=U^{\circ m}(N)$ 表示由 $X,U^{\circ m}(J)$ 给出的目标类。对类映射作像时使用其内部定义。写

$$
             B_m=U^{\circ m}(\widehat I_0):T_m\to G.
$$

此处 $B_m$ 是一张映射，不要与底集 $B_u$ 混同。$U^{\circ m}(u)=u_m$，故 $N_m^u\subseteq T_m$。对所有 $m$ 有

$$
                 B_m(u_m)=u^{\circ m}(\ell)=\ell .
$$

最后一步用 24 式 (9)。因此 $B_m|N_m^u$ 初等地映到 $P[\ell]$。

由 24 式 (4)、(9)，有 $B_1\circ U=B_0$ 在 $N$ 上成立。把这条等式用 $U^{\circ m}$ 作像，得

$$
              B_{m+1}\circ U^{(m)}=B_m\quad\text{在 }T_m ,
$$

其中 $U^{(m)}$ 是在 $T_m$ 中由 $u_m$ 作的混合超幂。限制在 $N_m^u$ 上，由 [主稿 29 §1](../main/29-support-of-lifts.md) 所用的代表函数比较，它就是 $N_m^u$ 的内部一步迭代。也可在 $T_m$ 中把函数取值限制到 $N_m^u$，用 $X$ 参数和最小序数码直接验证。于是定义

$$
                         F(\widehat e_m(a))=B_m(a)
                                     \qquad(a\in N_m^u).         \tag{3}
$$

兼容性和有限阶段代表给出良定义及初等性，得到 (2)。

在低秩上还有

$$
                      F[B_u]=\bigcup_{m<\omega} B_m[X].
                                                                    \tag{4}
$$

这是逐点像，可能不同于 $F(B_u)$。这些 $B_m[X]$ 按包含递增，因为 (3) 使用可交换的相邻两步。类似的序数范围公式也成立。

## 3　低图在源模型中

**命题。** $F|B_u\in G_u$，且 $F|W_u\in P_u$。实际上 $F|B_u\in P_u$。

先说明 $U$ 把 (3) 的定义送到删去第零项后的同一系统。它把 $u_m$ 送到 $u_{m+1}$，$\widehat e_m$ 送到 $\widehat e_{m+1}$，$B_m$ 送到 $B_{m+1}$。两目标类不变，前者因为 $G_u$ 是尾迭代的共同目标，后者因为 $X_*,\ell$ 固定。有限阶段代表可总取足够晚的阶段，故 $U(F|B_u)=F|B_u$。

上述图在 $M$。确实 $W_u$ 在 $M$ 中可由 $\lambda$ 良序，所以 $B_u$ 在 $M$ 中可单射到 $X$。对 $N$ 中这个定义域上取值于 $M$ 的函数应用 [主稿 22 §4](../main/22-intersection.md)。因此其被 $U$ 固定就是被 $u$ 固定，也被每个 $u_m$ 固定。

对 $c\in B_u$，它自身在 $G_u$，所以最终被 $u_m$ 固定。于是 $F(c)$ 最终固定，它是 $W$ 的子集，由第 1 节已遗传最终固定。图上各对及其传递闭包内元素均满足相同的最终固定条件，故 $F|B_u\in G_u$。最后在 $G_u$ 中 $W$ 可由 $\delta$ 良序，用 $b_0$ 和 $|\lambda_*|=\delta$。将 $W$ 的隶属图在 $\delta$ 上编码，按 $P_u,G_u$ 对 $V_{\delta+2}$ 的一致性可在 $P_u$ 坍缩取回 $W$ 及双射。沿双射将函数图编码成 $\mathcal P(\delta)$ 上的关系，再用同一一致性即得 $F|B_u\in P_u$。这里用 $\delta$ 上的平坦配对处理两个子集。

同样，$F|\theta$ 在 $N$ 中作为序数图可定义，并由 $U$ 固定。但并未由低秩编码断言这整张无界图属于 $M$，故此处不由该观察推断它属于 $G_u$。

## 4　最低临界点的特殊情形

若 $\rho=\kappa_0$，则

$$
                 F|V_\lambda=\operatorname{id},\qquad F(\lambda)=\lambda.
$$

事实上 $B_m|M$ 的临界点是 $u^{\circ m}(\kappa_0)$，此时恰好是 $e_m$ 的临界点。它们共尾于 $\lambda$，故 (3) 给第一式。又 $F(e(\rho))=I_0(\rho)$，即第二式。由此

$$
                        V_{\lambda+1}^{G_u}=V_{\lambda+1}^{G}.
$$

一侧由 (1)，另一侧因 $F$ 对 $V_\lambda$ 的任一源内子集作用恒等，而目标 $P[\ell]\subseteq G$。同一归纳给 $V_{\lambda+n}$ 对每个有限 $n$ 的一致性。更一般地，对 $F$ 固定且低于 $\lambda_*$ 的初段，若其更低秩上已有两边相同及逐点固定，则可向上多取一步。

本文保留两个问题。是否 $X_*\in G_u$，以及比较映射是否能迫使 $G_u=G$。第 3 节只取得低图的逐点像在源内，未将整个目标底集当成逐点像。
