# 序数超幂图在高等化子上的共轭

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [105](105-sparse-equalizer-action.md)、[120](120-first-high-disagreement.md)、[124](124-first-product-disagreement.md)、[125](125-small-domain-trace.md)。取 $D\in V_\lambda$ 的可数完备超滤子，$p=p_D^M|\Theta$。令

$$
        d=B^{-1}I_0,\qquad Z=d[\Theta]=\operatorname{Eq}(J,U)\cap\Theta,
                  \qquad \Delta=I_0(D)=B(D).
$$

本稿只比较 $\Theta$ 上的图。小超幂 $p_D^M$ 固定 $\Theta$，因为它固定 $\lambda$，其目标的 $V_{\lambda+1}$ 是 $X$ 的子集，目标内从该底集的部分满射也是 $M$ 内从 $X$ 的部分满射。因此所取限制确实以 $\Theta$ 为界。

**定理。** 有 $p^{-1}[Z]=Z$，令 $p^\flat=d^{-1}p d$。则

$$
   \widehat I_0(p^\flat)=B(p)=p_\Delta^{\mathcal L_0}|\Theta,\qquad
             I_0(p)=p_\Delta^P|\Theta.                            \tag{1}
$$

特别

$$
        d p=p d\iff
                      p_\Delta^{\mathcal L_0}|\Theta=p_\Delta^P|\Theta .
                                                                  \tag{2}
$$

若 $D$ 集中于大小严格小于 $\kappa$ 的集合，则两边成立。若 $p(\kappa)>\sup p[\kappa]$，则

$$
         p^\flat|\gamma=p|\gamma,\qquad
                    p^\flat(\gamma)=\gamma<p(\gamma).             \tag{3}
$$

所以在临界点的普通正规测度处，共轭确实不同于原图。

## 1. 共轭存在

对 $\alpha<\Theta$，有

$$
        J(p(\alpha))=p_{J(D)}^M(J(\alpha)),\qquad
        U(p(\alpha))=p_{J(D)}^M(U(\alpha)).
$$

第二式用 $U(D)=J(D)$ 及 [117](117-regular-break-index.md) 给出的 $\mathcal A,M$ 序数商一致性。右侧外层是同一张严格递增图，故可直接消去，得 $p^{-1}[Z]=Z$。

## 2. 两种取像

记 $b=B(p)$。$J$ 固定 $\Delta$，因为 $\Delta$ 在 $I_0$ 像中。$J$ 将 $\mathcal L_0$ 作为底集定义的类送到 $\mathcal L_1$，因为 $J$ 使低根列取尾列，$R_\omega$ 送到 $R_{[1,\infty)}$，见 [58](58-exact-bounded-intersection.md)。

所以 $J(b)=p_\Delta^{\mathcal L_1}|\Theta=b$，末式正用 124 第 1 节。由 $J_{j+1}J_j=J_j J_j$ 逐步得所有 $J_j$ 固定 $b$。又 $U_jB=B$，所以每个 $E_j$ 也固定 $b$。按 [102 式 (2)](102-high-factor-prefix.md)，

$$
                     q_m(b)=q_0(b)=I_0(p).
$$

取逐点最终值，令 $D_*=\lim_m q_m=\widehat I_0(d)$，得到

$$
                         D_*b=I_0(p)D_* .
$$

这就是 (1)，因为 $\widehat I_0(p^\flat)=D_*^{-1} I_0(p) D_*$。由 $\widehat I_0$ 的单射性给出 (2)。

## 3. 所得分界

若 $D$ 有大小严格小于 $\kappa$ 的大集，则 $\Delta$ 在 $P$ 内有大小严格小于 $\lambda$ 的大集，故由 125 得 (2) 的等式。若 $p(\kappa)>\sup p[\kappa]$，则 $p_\Delta^P$ 在 $\lambda$ 不连续，用 $I_0$ 传递即可。由 124，在 $\Theta$ 以内，(1) 的两张图在 $\beta_\infty=I_0(\gamma)$ 首次不同。沿 $\widehat I_0$ 反映即得 (3)。

可直接再验算 (3)。所有 $e_i$ 都被 $p$ 固定，故 $p(\beta_\infty)=\beta_\infty$，只用 $(e_{\kappa_m})$ 的可数列。由 $d(\gamma)=\beta_\infty$ 得 $p^\flat(\gamma)=\gamma$。因 $e|\kappa$ 在 $\gamma$ 共尾，$p$ 在 $\kappa$ 不连续时 $p(\gamma)>\gamma$。对每个 $\alpha<\gamma$，取 $i<\kappa$ 使 $\alpha<e_i<\gamma$，则 $p(\alpha)<e_i<\gamma$，两次共轭都不改变该值。

同样的 (1) 还说明 $p^\flat\in M$ 当且仅当 $p_\Delta^{\mathcal L_0}|\Theta\in P$，因为扩张首次极限把类 $M$ 送到 $P$。这里不能仅由 $p^\flat\ne p$ 就断言前者不属于 $M$。
