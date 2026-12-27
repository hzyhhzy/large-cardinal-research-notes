# 在一个正规测度上任意贴近首个低图的根

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [111](111-internal-high-measures.md)、[119](119-high-successor-collapse.md)、[121](121-fixed-regular-table.md)。写 $i=i_0$，$a=i_1=i\cdot i$，$\eta=r_\theta=e_\kappa$，$\beta=\operatorname{crit}E$。由 111，$W_E$ 是 $\mathcal A=L(B(i))$ 中的正规测度。置

$$
                              W=E(W_E).
$$

这是 $M$ 中 $\eta$ 上的正规测度，集中于 $\operatorname{cf}^M\xi=r_\zeta$ 的一层。它由 111 的大共尾度 club 商的一个原子给出。

## 1. 一般反映

设 $\varphi(p,\xi,y)$ 是任意固定公式，$y\in\mathcal A$。若

$$
                     M\models\varphi(i,\beta,E(y)),
$$

则

$$
       \{\xi<\eta:M\models\exists p\ \varphi(p,\xi,E(y))\}\in W.
                                                                  \tag{1}
$$

先在 $\mathcal A$ 取 $C=\{\xi<\beta:\exists p\ \varphi(p,\xi,y)\}$。假设使 $\beta\in E(C)$，即 $C\in W_E$。再施 $E$ 即可。这里并没有断言 $\beta\in C$ 或 $i\in\mathcal A$。

## 2. 同方根的情形

令 $Z_\xi$ 为 $M$ 中一切满足下列要求的 $p$。

1. $p$ 是 $X$ 上的 I1 低图，$\operatorname{crit}p=\kappa$，$p\cdot p=a$。
2. 令 $A_p=L(B(p))$。则 $R^{A_p}|\theta=R|\theta$，$R^{A_p}(\theta)=\xi=e_\kappa^{A_p}$。
3. $\xi=(c^+)^{A_p}$，$\xi$ 在 $A_p$ 上有正规测度，在 $M$ 中共尾度为 $r_\zeta$ 且基数为 $c$。
4. $\xi$ 在 $M$ 按 $B(p)$ 内任一元素作单独参数的 HOD 中均为正则。

这些要求按原模型中的定义用固定公式写出，$c=c_\theta$ 见 119。第 3 项的正规测度是 $A_p$ 的元素，未要求对 $M$ 中的额外子集有定义。由 112、118、119 和 121，$i\in Z_\beta$。定义使用的 $a$ 属 $B(i)$，因 $a=i^+(i)$，所以 $E(a)=a$。$c,\kappa,\theta,\zeta,\lambda$ 都被 $E$ 固定。要求中 $r_\zeta$ 也在 $\beta$ 以下。

对每个 $x\in X$，有

$$
 \{\xi<\eta:(\forall \sigma<\lambda)(\exists p\in Z_\xi)\
            [x\in B(p)\text{ 且 }p|V_\sigma=i|V_\sigma]\}\in W.
                                                                  \tag{2}
$$

固定 $\sigma<\lambda$，参数 $t=i|V_\sigma\in V_\lambda$ 被 $E$ 固定。对所有 $x\in B(i)$，在 (1) 的假设中都可加上 $x\in B(i)$ 与 $i|V_\sigma=t$。于是 $\mathcal A$ 认为对任意其底集元素 $x$，要求 $x\in B(p),p|V_\sigma=t$ 的相应集合属于 $W_E$。把这个全称命题沿 $E$ 传递到 $M$，即可允许**任意** $x\in X$。最后在 $M$ 对所有 $\sigma<\lambda$ 取交。这里只有逐段的见证依赖于 $\sigma$，不是同一个 $p$ 同时适用于全部 $\sigma$。

在 $\mathcal A$ 一侧还有相应逼近。给定 $x\in B(i)$，存在无界多 $\xi<\beta$，使每个 $\sigma<\lambda$ 都存在 $p\in B(i)$ 满足

$$
      \mathcal A\models p\in Z_\xi,\qquad
                x\in B(p),\qquad p|V_\sigma=i|V_\sigma .
$$

对每个 $\sigma$，相应的 $\xi$ 集合在 $W_E$ 中。尽管 $i$ 不是 $\mathcal A$ 的参数，由 [109 §3](109-external-normal-factor.md) 的外部 $\lambda$ 长交性质，这些集合交中仍含一个旧大集。再用 $E$ 固定 $x,p,\xi,t$ 得每个此处的 $p$ 在 $M$ 中亦属于 $Z_\xi$。特别从低图初段拓扑看，在 $\beta$ 两边都出现固定同一水平、任意贴近 $i$ 的同方根。

## 3. 同高的两张图不能有单向成员关系

若 $p\in Z_\xi$，则

$$
       q\in B(p),\quad q\text{ 为 I1 低图}
                      \quad\Longrightarrow\quad b_q(\xi)=\xi .
                                                                  \tag{3}
$$

尤其 $q\in Z_{\xi'}\cap B(p)$ 时必有

$$
                             \xi'<\xi .                          \tag{4}
$$

先说明 $\xi$ 被 $M$ 的全部小超幂 $p_D$ 固定。在 $A_p$ 中这由 $\xi=e^{A_p}_\kappa$ 给出。$M$ 中每列长 $\lambda$ 的序数均可由 $A_p$ 中至多 $\lambda$ 个序数覆盖，按 [109 §3](109-external-normal-factor.md) 对 $b_p$ 的有界表示作同一计算。于是 [117 式 (3)](117-regular-break-index.md) 使两边的全部小超幂在序数上一致。

现在给 $\alpha<\xi$。$b_q(\alpha)$ 是一族 $h_z[p_{D_z}(\alpha)]$ 的并，$z\in V_\lambda$，如 121 第 1 节。全部 $p_{D_z}(\alpha)<\xi$，又 $\operatorname{cf}^M\xi=r_\zeta>\lambda$，故有一个共同的严格上界 $\rho<\xi$。取 $B(p)$ 中一个参数 $x$，编码 $q$ 和 $\lambda\to V_\lambda$ 的一个双射。这靠 $A_p$ 内部的低秩枚举及平坦编码即可。则从 $\lambda\times\rho$ 的子集到 $b_q(\alpha)$ 的满射属于 $\operatorname{HOD}_x^M$。确实按双射枚举 $z$，再按 $M$ 中的小超幂和求值计算 $h_z$ 的序数值，整个序数关系由 $x$ 及序数参数在 $M$ 中定义。这里无需在该 HOD 内重新作所有小超幂。

由 $Z_\xi$ 的第 4 项，$\xi$ 在此 HOD 中正则，故有 $b_q(\alpha)<\xi$。最后 $b_q$ 因 $\operatorname{cf}^M\xi>\lambda$ 在 $\xi$ 连续，给出 (3)。对 $q\in Z_{\xi'}$，用 $\gamma<\xi$ 及

$$
               b_q(\gamma)=\sup_{j<\kappa_1}R^{A_q}(j)
                                  >R^{A_q}(\theta)=\xi'
$$

得 (4)。这里 $q(\kappa)=\kappa_1$ 由 $q\cdot q=i_1$ 的临界点给出。此结论也排除了同一 $\xi$ 的不同根之间单向成员关系，强于 [80](80-bounded-mutual-obstruction.md) 的无环性，但附有本节的高层要求。

由 (2) 及 $\lambda$ 长序列的平坦编码，对任意给定的至多 $\lambda$ 个 $x$ 可以要求它们都属于同一个 $B(p)$。例如用 $\mathrm{DC}_\lambda$ 可取任一长度不超过 $\lambda$ 的序列 $(p_j)$，使 $p_j\in Z_{\xi_j}$ 且 $p_i\in B(p_j)$ 对一切 $i<j$，此时 $\xi_j$ 自动严格递增。这并没有得到长度 $\lambda^+$ 的选择。
