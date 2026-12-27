# 一个共同共尾度集合及其一次逆像生成完整高扩张

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

保留 [103](103-high-ordinal-equalizer.md)、[120](120-first-high-disagreement.md) 的 $d,\gamma$，以及 $G=P[k]$、$N=M[J]$。置

$$
             S=\{\alpha<\Theta:\operatorname{cf}^M\alpha\le\lambda\}.
$$

在以下计算中，若模型的底层高度为 $\lambda_*$，相应阈值也改成 $\lambda_*$。共尾度不超过这个阈值的断言包括 $0$ 和后继。

**定理。**

$$
 \begin{gathered}
    U_j(S)=S,\quad l_j(S)=S,\quad E_j(S)=S,\quad B(S)=S,\\
    G=L(X_*,S),\qquad
            N=L(X,d^{-1}[S]) .                                    \tag{1}
 \end{gathered}
$$

对于任意 $\alpha<\Theta$，设 $\rho=\operatorname{cf}^M\alpha$，则

$$
       \operatorname{cf}^M(d(\alpha))\le\lambda
          \iff \rho\le\lambda\ \text{或}\ J(\rho)>\rho .          \tag{2}
$$

特别在 $M$ 中大于 $\lambda$ 的正则 $\rho<\Theta$ 上，$J(\rho)=\rho$ 当且仅当 $d(\rho)$ 在 $M$ 仍为正则。若 $J$ 移动 $\rho$，$d(\rho)$ 的共尾度只可能是 $\omega$ 或 $[\kappa,\lambda)$ 中的正则基数。

## 1. 同一个集合

对 $b=U_j,l_j$，用 $\mu=b(\lambda)$ 记目标基底的低层高度，$W=b(M)$ 表示目标内模型。$W$ 中每个长度至多 $\mu$ 的共尾列在 $M$ 中都能用 $\lambda$ 枚举，因 $|\mu|^M=\lambda$。反向，$M$ 中长度至多 $\lambda$ 的序数列均能由 $W$ 中大小至多 $\mu$ 的序数集合覆盖，见 [64 §2](64-intersection-cover.md)、[109 §3](109-external-normal-factor.md)。因此

$$
              \operatorname{cf}^W\alpha\le\mu
                     \iff\operatorname{cf}^M\alpha\le\lambda.
$$

若一列只需在 $\alpha$ 中共尾，对覆盖取与 $\alpha$ 的交即可。因为 $b(\Theta)=\Theta$，得 $b(S)=S$。由 $J_j(S)=S$、$E_j U_j=J_j$ 得 $E_j(S)=S$。这里同一覆盖计算也适用于任意 [57](57-i1-bounded-ultrapower.md) 的 $b_v$，包括 $U_f$，及有限坐标的 $\ell_F$。

## 2. 两个极限的检验

给 $\xi<\Theta$，$\tau=\operatorname{cf}^P\xi$。若 $\tau\le\lambda_*$，则 $\xi\in S$，用 $|\lambda_*|^M=\lambda$。若 $\tau>\lambda_*$，按 [极限模型 20 式 (1)](../limit-models/20-regularity-recovery.md)，

$$
          \operatorname{cf}^M\xi=
             \begin{cases}
                \tau & k(\tau)=\tau,\\
                \omega & k(\tau)>\tau .
             \end{cases}
$$

故

$$
              \xi\in S
               \iff \tau\le\lambda_*\ \text{或}\ k(\tau)>\tau .     \tag{3}
$$

这也给出 $S\in G$。在 $P$ 的大正则基数 $\tau$ 上用 (3)，即可判别 $k$ 是否固定它。按 ad 20 §2，对每个 $\alpha<\Theta$ 用一个严格递增的规范正则枚举 $F$，只列大于 $\lambda_*$ 的正则。$k$ 固定 $\lambda_*$，有 $k(F)=F$，于是

$$
                 \alpha\in\operatorname{Fix}k
                         \iff F(\alpha)\notin S .
$$

这些不动点在 $\Theta$ 共尾，按同文的 good level 论证用低码和不动点恢复 $k|\Theta$。得 $G=L(X_*,S)$。

现在对任意 $\alpha<\Theta$，由 $B d=I_0$ 及 $B(S)=S$，

$$
                d(\alpha)\in S \iff I_0(\alpha)\in S .
$$

把 $\xi=I_0(\alpha)$ 代入 (3)，用 $\tau=I_0(\rho)$ 及 $k I_0=I_0 J$ 即得 (2)。这也是

$$
                   \widehat I_0(d^{-1}[S])=S
$$

的逐点计算，整式直接由 $\widehat I_0(d)=\lim q_m$，$q_m(S)=I_0(S)$ 和 $S$ 的原始定义检验。具体地，对任意 $\xi<\Theta$ 令 $q_m(\xi)$ 稳定，则

$$
    \xi\in S
       \iff (\lim_m q_m)(\xi)\in I_0(S)
       \iff \xi\in\widehat I_0(d^{-1}[S]).
$$

沿 $\widehat I_0:N\to G$ 将 $G=L(X_*,S)$ 反映，得到 $N=L(X,d^{-1}[S])$。也可由 (2) 直接在 $M$ 的大正则基数上回读 $J$ 的固定点。

## 3. 一个精确的正则性判据

令 $\rho>\lambda$ 为 $M$ 中小于 $\Theta$ 的正则。若 $J(\rho)=\rho$，则 $I_0(\rho)$ 被 $k$ 固定，在 $P$ 正则且大于 $\lambda_*$，由 ad 20 仍在 $M$ 正则。因此在内模型 $\mathcal L_0$ 正则。沿 $B$ 反映，得 $d(\rho)$ 在 $M$ 正则。

若 $J(\rho)>\rho$，则 $I_0(\rho)$ 在 $M$ 的共尾度为 $\omega$。设 $\sigma=\operatorname{cf}^M d(\rho)\le\lambda$，由 (2)。它是正则，故不等于 $\lambda$。若 $\sigma<\kappa$，则

$$
               \operatorname{cf}^{\mathcal L_0} I_0(\rho)
                                  =B(\sigma)=\sigma.
$$

因为 $\sigma$ 在 $M$ 仍正则，使用同一条旧共尾列，在 $M$ 中也得到这个共尾度，所以 $\sigma=\omega$。

综上，在正则表上 $d$ 的共尾度变化恰好记录 $J$ 的移动。$S$ 自身在 $M$，且被 $B$ 和 $J$ 分别固定，但 $d^{-1}[S]\notin M$。对每个 $\eta<\Theta$，其与 $\eta$ 的交仍在 $M$。这也给出 [105 式 (4)](105-sparse-equalizer-action.md) 在整段 $\Theta$ 上不可去掉“有界”条件的一个实例。
