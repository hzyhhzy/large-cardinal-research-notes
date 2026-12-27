# 首个不等点就是 $\gamma$，而 $U$ 固定整个后继基数

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [112](112-high-regular-index.md)、[117](117-regular-break-index.md)、[119](119-high-successor-collapse.md)。记

$$
  J=EU,\qquad \beta=\operatorname{crit}E,\qquad
      \beta=(c^+)^{\mathcal A},\qquad
   \eta=E(\beta)=r_\theta=(c^+)^M,\qquad
      \gamma=\sup_{\xi<\kappa} r_\xi.
$$

$p_D$ 指 $V_\lambda$ 的小域可数完备超滤子导出的传递超幂映射。$r_\xi=R(\xi)$ 枚举大于 $\lambda$ 的正则。保留 [103](103-high-ordinal-equalizer.md) 的 $d=B^{-1}I_0$，$D_*=(B^k)^{-1}s$，后者多加星号以别于小超滤子。

**定理。**

$$
   p_D(\beta)=\beta,\quad p_D(\eta)=\eta,\quad
      U(\eta)=\eta,\quad E(\eta)=J(\eta)=r_{\theta_1},
                 \qquad\theta_1=J(\theta).                      \tag{1}
$$

并且

$$
 \begin{gathered}
      \operatorname{crit}d
         =\min\{\xi:J(\xi)>U(\xi)\}=\gamma,\qquad
               \operatorname{cf}^M\gamma=\kappa,\\
       \gamma<\beta<U(\gamma)<\eta<J(\gamma),\\
          \operatorname{crit}D_*=I_0(\gamma)=\beta_\infty
                                =\sup_{\xi<\lambda}r_\xi .       \tag{2}
 \end{gathered}
$$

## 1. 小域超幂不越过 $\beta$

取 $\alpha<\beta$。在 $\mathcal A$ 中令 $Q=({}^\rho\alpha/D)^{\mathcal A}$，$\rho<\lambda$。先把任一小域用低秩良序编号。由 117 式 (3)，

$$
                         E(Q)=E[Q].
$$

具体地，$E$ 逐点固定 $\alpha$ 以下的序数、$\rho$ 和 $D$。每个 $\mathcal A$ 代表 $f:\rho\to\alpha$ 在 $E$ 下保持为同一函数，故其类的像正是它在 $M$ 中的类。117 证明了**所有** $M$ 类都有一个这样的代表，得到满性。

$Q$ 的良序型必须严格小于 $\beta$。否则用 $\mathcal A$ 中的递增枚举 $g:\operatorname{otp}Q\to Q$，$E(g)$ 在 $\beta$ 处的值不可能在 $E[Q]$ 中。这证明

$$
                    \alpha<\beta\implies p_D(\alpha)<\beta .
$$

因为 $\operatorname{cf}^M\beta>\lambda$，$p_D$ 在 $\beta$ 连续，故 $p_D(\beta)=\beta$。由 117 中 $E p_D=p_D E$ 的序数交换性立得 $p_D(\eta)=\eta$。

## 2. 转到有界种子映射

事实上，在 $M$ 中只要一个正则 $\tau>\lambda$ 被每个 $p_D$ 固定，则

$$
                b_v(\tau)=\tau
          \quad\text{对每张 [57] 意义下的 I1 低图 }v.          \tag{3}
$$

这里 $b_v:M\to L(B(v))$ 是 [57](57-i1-bounded-ultrapower.md) 的有界种子映射。给 $\alpha<\tau$，$b_v(\alpha)$ 内的每个序数都有形式 $b_v(f)(z)$，$z\in V_\lambda$，代表函数的值可取在 $\alpha$ 内。对每个 $z$，把代表域限制到一个 $V_\sigma$，$\sigma<\lambda$ 且 $z\in V_{v(\sigma)}$，由 $v,z$ 在这个域上导出 $D_z$。有因子 $h_z$ 使 $h_z p_{D_z}=b_v$，且

$$
          b_v(\alpha)=\bigcup_{z\in V_\lambda}
                           h_z[p_{D_z}(\alpha)] .
$$

各限制在 $M$ 一致定义，如 119 第 2 节。$p_{D_z}(\alpha)<p_{D_z}(\tau)=\tau$。这 $\lambda$ 个序数有共同的严格上界 $\sigma'<\tau$，故 $b_v(\alpha)$ 可由 $V_\lambda\times\sigma'$ 的子集满射，严格小于基数 $\tau$。最后由有界种子表示，$b_v$ 在 $\tau$ 连续，得 (3)。

把 (3) 用于 $\eta$ 就有 $U(\eta)=\eta$，进而 $E(\eta)=J(\eta)=r_{\theta_1}$。另外 $U(r_\theta)=a_{\theta_1}$，故

$$
                       a_{\theta_1}=r_\theta .
$$

若用 119，亦可直接由 $p_D(c)<\beta$ 和 $\alpha<\eta=c^+$ 得 $|p_D(\alpha)|^M\le c$，从而 $|U(\alpha)|^M\le c$。但 (1) 实际只用 117 及 $\eta$ 正则。

## 3. 首个不等点和下一次极限

112 已给 $\gamma$ 是 $U$ 首次越过 $\beta$ 处，且在此前 $J=U$。由第 2 节，

$$
       \beta<U(\gamma)<U(\eta)=\eta<J(\gamma),
$$

故 [103 式 (4)](103-high-ordinal-equalizer.md) 直接给 $\operatorname{crit}d=\gamma$。其 $M$ 共尾度见 112。由 [106](106-high-critical-sequence.md)，$\operatorname{crit}D_*=I_0(\gamma)$。而 $I_0(\kappa)=\lambda$，由 [113 式 (2)](113-common-high-atoms.md) 首 $\lambda$ 项的两个正则表相同，故

$$
              I_0(\gamma)=\sup_{\xi<\lambda}R^P(\xi)
                         =\sup_{\xi<\lambda}R(\xi)=\beta_\infty.
$$

这里 $D_*$ 属于 $G$，在 $P$ 中 $\beta_\infty$ 的共尾度是 $\lambda$，在 $M$ 中是 $\omega$。重复上述计算可得所有 $\operatorname{crit}d_m=\gamma_m$。

[104](104-common-constructible-actions.md) 的条件若对 $S\subseteq X$ 成立，则同一个 $\gamma$ 是 $L(V_\lambda,S)$ 上初等自映射的临界点。因此这样的模型均不含 $R|\kappa$。这包括对任何 $z\in X$ 所得的 $L(V_\lambda,z)$。在 $M$ 中 $R|\kappa$ 由 $\lambda,\kappa$ 定义，仍不能直接转给上述任一模型。
