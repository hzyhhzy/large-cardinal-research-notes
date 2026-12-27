# 被全部小超幂固定的正则和高低临界列的共轭

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [120](120-first-high-disagreement.md)。在 $M$ 定义 $e$ 为如下序数的递增枚举

$$
       \{\tau>\lambda:\tau\text{ 正则且 }(\forall D\in V_\lambda)
                  \ [D\text{ 是可数完备超滤子}\Rightarrow p_D\tau=\tau]\}.
$$

只讨论有定义的下标，会证明它至少有前 $\lambda$ 项。$e^{\mathcal A}$ 取 $\mathcal A$ 中以 $\lambda$ 为参数的同一定义，$e^P$ 及 $e^{\mathcal L_m}$ 改用 $\lambda_*$。特别后两者的小超幂是按各自的 $V_{\lambda_*}$ 取。写

$$
       \eta_m=r_{\theta_m}=E_m(\beta_m),\quad \eta=\eta_0,\quad
           \gamma_m=\sup_{\xi<\kappa_m}r_\xi,\quad \gamma=\gamma_0 .
$$

## 1. 全部有界种子映射的共同不动点

给一个初等映射 $b:M\to W$，其目标为传递内模型，$b$ 在 $M$ 内可定义。令 $Z=b(V_\lambda)$。假定 $Z$ 在 $M$ 中大小至多 $\lambda$，且有

$$
       Z=\bigcup_{\sigma<\lambda}b(V_\sigma),\qquad
       W=\{b(f)(z): f:V_\lambda\to M\text{ 属 } M,\ z\in Z\}.
                                                                  \tag{1}
$$

则对 $e$ 的每一项都有

$$
                          b(e_i)=e_i .                            \tag{2}
$$

第一个等式指底集的并，第二个按类理解。证明和 120 第 2 节一样。对 $z\in Z$ 取最小的 $\sigma$ 使 $z\in b(V_\sigma)$，由 $b,z$ 在 $V_\sigma$ 上导出超滤子 $D_z$。由于 $V_\sigma$ 的秩有界，$D_z\in V_\lambda$。它可数完备，因为用 $b$ 作用于可数列的交即可。小超幂因子 $h_z([f])=b(f)(z)$ 正好给

$$
                      b(\alpha)=\bigcup_{z\in Z}h_z[p_{D_z}(\alpha)]
$$

对每个序数成立。对 $\alpha<e_i$ 每项的序型严格小于 $e_i$，它们在 $M$ 中有统一定义，所以并的基数仍严格小于 $e_i$。$b$ 在 $e_i$ 连续，因为代表函数的域大小至多 $\lambda$。得 (2)。

特别 (2) 同时适用于以下映射。

* [57](57-i1-bounded-ultrapower.md) 中的任一 $b_v$，$v$ 为 $X$ 上的 I1 低图。这包括 $U_m$ 和 $U_f$。
* [97](97-finite-coordinate-maps.md) 中的 $\ell_F$，$F$ 有限。这包括 $l_m$ 及 $B=l_0$。此时 $Z=Y=V_{\lambda_*}^P$，低图是 $\tau_F|V_\lambda$，它的序数值共尾于 $\lambda_*$，因为源中有 $\omega$ 长的共尾列。目标由低图和 $Y$ 求值生成。$Y$ 在 $M$ 中大小为 $\lambda$。

(2) 也说明只要 $e_i$ 有定义，

$$
                   b(i)=(e^W)^{-1}(e_i) .                       \tag{3}
$$

$e^W$ 的参数取 $b(\lambda)$。这里 $e_i$ 是原表中的单个实际序数。

## 2. 共轭与首个被移动的项

当 $i<\gamma$ 且 $e_i$ 有定义，$J(i)<\beta$。由 $U(e_i)=e_i$，

$$
                E(e_i)=J(e_i)=e_{J(i)},\qquad
                               e_i=e^{\mathcal A}_{J(i)} .       \tag{4}
$$

后一式用 $U(i)=J(i)$，由 120。这里并不预设枚举长度大于 $\gamma$。

由 120，$\eta$ 的确在此表中。设 $\eta=e_\mu$。$e$ 是 $R$ 的子列，故 $\mu\le\theta<\lambda$。有 $J(\eta)=\eta_1>\eta$，所以 $\mu\ge\kappa$。由 $E$ 的初等性及 $E(\mu)=\mu$，得 $\beta=e_\mu^{\mathcal A}$。于是 $i<\mu$ 时 $e_i^{\mathcal A}<\beta$，被 $E$ 固定，故 $e_i=e_i^{\mathcal A}<\beta$。按 (4)，每个 $i<\mu$ 都必须被 $J$ 固定。因此 $\mu=\kappa$。

这给出

$$
         e_{\kappa_m}=\eta_m,\qquad
             \gamma_m=\sup_{i<\kappa_m}e_i,\qquad
                       \beta_\infty=\sup_{i<\lambda}e_i.          \tag{5}
$$

先对 $m=0$，若 $i<\kappa$ 且 $e_i=r_\xi$，则 $\xi<\theta<\lambda$ 被 $J$ 固定，必小于 $\kappa$。这些下标严格递增，因此在 $\kappa$ 共尾。得中式。用 $J$ 移位得所有 $m$，也知 $e$ 至少存在首 $\lambda$ 项，且这些项在 $R$ 中的下标都严格小于 $\lambda$。

由 [113](113-common-high-atoms.md) 及 $I_n$ 的初等性，还有

$$
                            e^P|\lambda=e|\lambda.               \tag{6}
$$

确实对 $e_i=r_\xi$ 取 $n$ 充分大使 $i,\xi<\kappa_n$。于是 $e_i^P=I_n(e_i)=R^P(\xi)=r_\xi$。这不需要先比较两边的全部小域超滤子。

## 3. 两个高因子的第一步

由 (4)、(5)，作为序数图的 $E$ 从 $\beta$ 起反复取值给出

$$
                    \beta\longmapsto\eta_0
                          \longmapsto\eta_1\longmapsto\cdots .
$$

又 $E(\beta_\infty)=\beta_\infty$，因为 $U(\eta_m)=\eta_m$，故整列 $(\eta_m:m<\omega)$ 在 $\mathcal A$，$E$ 将它送到尾列。序数图 $E$ 的源和目标是不同模型，这里用的是它在全部序数上的重复求值。

$B$ 也逐点固定各 $\eta_m$，所以 $B(\beta_\infty)=\beta_\infty$。由 120 的 $I_0(\gamma)=\beta_\infty$，得到

$$
            d(\gamma)=B^{-1}I_0(\gamma)=\beta_\infty .
$$

对每个 $m$ 同理由 $l_m$ 固定 $\beta_\infty$ 得 $d_m(\gamma_m)=\beta_\infty$。于是 [104](104-common-constructible-actions.md) 中各模型内的临界点在这一步跳到同一个序数。
