# 高临界点在原模型中必奇异，首个越过点也必奇异

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [106](106-high-critical-sequence.md)、[108](108-ordinal-hull-intersection.md)、[111](111-internal-high-measures.md)。令 $R$ 是 $M$ 中大于 $\lambda$ 的正则基数的严格递增枚举，从下标 $0$ 起。以下至少需要它在 $\lambda$ 以内有定义，这由 $\Theta$ 是正则基数的极限及其正则性，见 [Goldberg 定理 4.16](https://arxiv.org/pdf/2006.01084#page=30)。以 $R^{\mathcal A}$ 记 $\mathcal A$ 中同样的枚举。仍写

$$
        \beta=\operatorname{crit}E,\quad E U=J,\qquad
        \theta=\operatorname{otp}\{\tau\in(\lambda,\beta):
                                      \tau\text{ 在 }M\text{ 正则}\}.
$$

**定理。** 有

$$
 \begin{gathered}
     \kappa_0\le\theta<\kappa_1,\qquad
     R^{\mathcal A}|\theta=R|\theta,\qquad
         \beta=R^{\mathcal A}(\theta)<R(\theta)=E(\beta),\\
     \sup_{\xi<\theta}R(\xi)<\beta,\qquad
         \operatorname{cf}^M\beta=R(\zeta)
                            \quad\text{对唯一 }\zeta<\theta,       \tag{1}\\[2mm]
     \gamma=\min\{\xi:J(\xi)>\beta\}
            =\sup_{\xi<\kappa_0}R(\xi),\qquad
     \operatorname{cf}^M\gamma=\kappa_0 .
 \end{gathered}
$$

特别 106 的 $U(\beta)=\beta$ 和 108 的 $U(\gamma)=\beta$ 两种可能都被排除。

## 1. 上下模型中正则表的第一处分歧

$\beta$ 在 $\mathcal A$ 正则，令 $\vartheta$ 为该正则表中它的下标。$E(\beta)=R(E(\vartheta))$。在 $M$ 中，$E(\beta)$ 以下的每个大于 $\lambda$ 的正则 $\tau$ 都给出 $S_{E(\beta)}$ 中的一个非零类，即共尾度恰为 $\tau$ 的点。确实在任一 club 内递归选取长度 $\tau$ 的严格递增序列并取上确界即可。这些类互异，由 111 式 (1)，$E(\vartheta)<\lambda$。这里用到 $E(\beta)\le\beta_1$。故 $\vartheta$ 被 $E$ 固定。

对每个 $\xi<\vartheta$，$R^{\mathcal A}(\xi)$ 严格小于 $\beta$，因此被 $E$ 固定并等于 $R(\xi)$。而 $R(\vartheta)=E(\beta)>\beta$。所以 $\vartheta=\theta$，且 $\beta$ 在 $M$ 不正则。由 106，$\operatorname{cf}^M\beta>\lambda$，故可得到 (1) 的第二行。

## 2. 限定下标

由 106 及 $\theta$ 在 $M$ 中从 $\beta,\lambda$ 的定义，$J_1(\theta)=\theta$。另一方面 $J(\theta)$ 是 $\beta_1$ 以下相应正则序型。$\beta_1$ 在 $M$ 也不正则，由 $J$ 初等。因此 $R(\theta)=E(\beta)<\beta_1$，给 $J(\theta)>\theta$，故 $\theta\ge\kappa_0$。

若 $\theta>\kappa_1$，则

$$
       U(R(\kappa_0))=R^{\mathcal A}(\kappa_1)=R(\kappa_1)<\beta .
$$

对每个 $\tau=R(\xi)$，因 $U$ 在 $\tau$ 处连续，有 $U(\tau)=\sup U[\tau]$，如 111 第 1 节。这里 $\tau=R(\kappa_0)$ 的像小于 $\beta$，故 $J(\tau)=U(\tau)=\sup J[\tau]$。但 $J(\tau)=R(\kappa_1)>\tau$ 正则，且 $J|\tau\in M$，矛盾。等号 $\theta=\kappa_1$ 也不成立，因为 $J_1$ 固定 $\theta$。

## 3. 越过点和其后的首个移位

令 $\Gamma=\sup_{\xi<\kappa_0}R(\xi)$。由 (1) 已证部分，$\Gamma<\beta$，且较小序数的 $U$ 像小于 $\beta$，因为各 $R(\xi)$，$\xi<\kappa_0$，都被 $J$ 从而被 $U$ 固定。而

$$
       U(\Gamma)=\sup_{\xi<\kappa_1}R^{\mathcal A}(\xi)
                              >R^{\mathcal A}(\theta)=\beta .
$$

故 $\Gamma=\gamma$。这是一个长度 $\kappa_0$ 的严格递增列的上确界，$\kappa_0$ 正则，得到 (1) 的末式。于是

$$
        \gamma<\beta<E(\beta)<J(\gamma)<\beta_1,\qquad
              \beta<U(\gamma)\le J(\gamma).
$$

其中 $E(\beta)<J(\gamma)$ 用 $\theta<\kappa_1$，$J(\gamma)<\beta_1$ 用 $\gamma<\beta$。

对任一 $m$ 由移位可得完全相同的结论，只须把 $\kappa_0,\kappa_1,\beta,\theta,\zeta,E,U,J,\gamma$ 换成相应的 $\kappa_m,\kappa_{m+1},\beta_m,\theta_m,\zeta_m,E_m,U_m,J_m,\gamma_m$。具体地，

$$
    \theta_m=J^{\circ m}(\theta),\qquad
       \zeta_m=J^{\circ m}(\zeta),\qquad
     \gamma_m=\sup_{\xi<\kappa_m}R(\xi).
$$

因此

$$
                  \beta_\infty=\sup_{\xi<\lambda}R(\xi).
$$

也可对 $\beta_\infty$ 以下的每个正则 $\eta>\lambda$ 用 111 得它在 $R$ 中的下标小于 $\lambda$，构成另一方向的检查。

这里 $\gamma$ 是 $U$ 第一次越过 $\operatorname{crit}E$ 的位置。它并不自动等于 $J$ 首次与 $U$ 不同的位置 $\delta_0$。
