# 首个高极限层的两条种子列

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [130](130-high-common-shifts.md) 的 $\mu,\mu',H,H',j_\infty$。记

$$
       \zeta_m=l_m(\gamma_m),\qquad
          \eta_* = I_0(\eta_0),\qquad
         \mathcal B=\mathcal P^H(\mu).
$$

有

$$
        \gamma_m<\beta_m<\zeta_m<\eta_m<\gamma_{m+1}<\mu,
      \qquad
      q_m(\zeta_m)=\mu,\quad q_m(\eta_m)=\eta_* \in(\mu,\mu').
                                                                  \tag{1}
$$

确实 $q_ml_m=I_m$，$l_m$ 固定 $\eta_m$，$\gamma_m<\eta_m$，$I_m(\gamma_m)=\mu$。$\beta_m\le\zeta_m$ 见 [106](106-high-critical-sequence.md)，不等严格因为 $\mathcal L_m$ 见前者正则、后者共尾度为 $\lambda$。此外 $I_m(\eta_m)=I_0(\eta_0)$，且 $I_m(\mu)=\mu'$。

## 1. 从最终值读超滤子

给 $\alpha\in[\mu,\mu')$，设 $s_m^\alpha=q_m^{-1}(\alpha)$，按 130 对充分大 $m$ 有定义。于是

$$
      \beta_m\le s_m^\alpha<\mu,\qquad
             E_m(s_m^\alpha)=s_{m+1}^\alpha .
$$

因 $q_m$ 固定 $\beta_m$ 以下各点，且 $q_m(\mu)=\mu'$。定义

$$
        W_\alpha=\{a\in\mathcal B:\alpha\in j_\infty(a)\}.
$$

对 $a\in\mathcal B$ 有

$$
       a\in W_\alpha
        \iff(\forall^\infty m)\ s_m^\alpha\in a
        \iff(\exists^\infty m)\ s_m^\alpha\in a .                \tag{2}
$$

这是 $q_m(a)$ 最终等于 $j_\infty(a)$。同理对任一 $f:\mu\to\mu$ 属 $H$ 及任一 $\alpha,\delta\in[\mu,\mu')$，

$$
   j_\infty(f)(\alpha)=\delta
       \iff (\exists^\infty m)\ f(s_m^\alpha)=s_m^\delta
       \iff (\forall^\infty m)\ f(s_m^\alpha)=s_m^\delta .        \tag{3}
$$

这些是测量 $\mathcal B$ 且对 $H$ 中长度小于 $\mu$ 的列完备、包含每个尾段的超滤子。$W_\mu$ 对 $H$ 正规，即每个在大集上回落的 $H$ 函数模 $W_\mu$ 为常值，因为 $j_\infty(f)(\mu)<\mu$ 被 $j_\infty$ 固定。这里不是说它们在 $M$ 中可数完备，$\mu$ 在 $M$ 共尾度为 $\omega$。

各 $W_\alpha$ 都在 $P$。具体地，$\mathcal B\in G$ 且每个成员都在 $P$，用 [主 22](../main/22-intersection.md) 在首次极限的版本。又 $P$ 中 $\mathcal P^P(\mu)$ 由 $X_*$ 满射，按编码引理。取 $H$ 中的双射 $g:\sigma\to\mathcal B$。有 $\sigma<\Theta$，否则由 $g^{-1}$ 及这个满射会在 $G$ 中给出 $X_*\to\Theta$ 的满射，违背主 22。故 $g\in P$。由 [103](103-high-ordinal-equalizer.md)，$j_\infty|\sigma=D_*|\sigma\in G$，从而也属于 $P$。现在于 $P$ 中用 $g,j_\infty|\sigma,j_\infty(g)$ 和 $\alpha$ 即可计算 $W_\alpha$。

特别 $s_m^\mu=\zeta_m,\ s_m^{\eta_*}=\eta_m$。$W_\mu$ 含 $S\cap\mu$，$W_{\eta_*}$ 含其补集，因为每个 $\zeta_m$ 在 $\mathcal L_m$ 中共尾度为 $\lambda$，而 $\eta_m$ 在 $M$ 中正则且大于 $\lambda$。另有 $W_{\eta_*}\in\mathcal L_0$，因为 $\mathcal B$ 与整条 $\eta_m$ 列都在该模型，使用 (2)。

## 2. 移位在第一条列的偏差

对 $j<m$，有

$$
          E_j(\zeta_m)<\gamma_{m+1}<\beta_{m+1},\qquad
                       E_m(\zeta_m)=\zeta_{m+1}.                  \tag{4}
$$

后式由 (1)，前式如下。$\gamma_m$ 在 $M$ 中共尾度为 $\kappa_m$，故 $\gamma_m\in S$。按 [127 §1](127-cofinality-test.md)，$\mathcal A_j$ 中它的共尾度至多 $\lambda$，小于临界点 $\beta_j$。因此 $E_j$ 在这里连续。由 [121](121-fixed-regular-table.md) 得

$$
           E_j(\gamma_m)=\sup_{i<\kappa_m}e_{J_j(i)}
                          \ \le e_\sigma,\qquad
                  \sigma=\sup J_j[\kappa_m]<\kappa_{m+1}.
$$

最后的不等式用 $\kappa_{m+1}=J_j(\kappa_m)$ 正则与 $J_j|\kappa_m\in V_\lambda$。这一步只须一条外部共尾列来计算连续映射的左侧上确界。由 [102 式 (5)](102-high-factor-prefix.md)，

$$
         E_j(\zeta_m)=l_m E_j(\gamma_m)
                 \le l_m(e_\sigma)=e_\sigma<\gamma_{m+1}.
$$

## 3. 两个种子的不可互定义性

对每个 $f:\mu\to\mu$ 属 $H$，有

$$
               j_\infty(f)(\mu)\ne\eta_*,
                    \qquad j_\infty(f)(\eta_*)\ne\mu .           \tag{5}
$$

取 $j$ 使所有 $n\ge j$ 都有 $E_n(f)=f$。任取 $m>j$。

* 若 $f(\eta_m)=\zeta_m$，则 $E_j$ 和 $E_m$ 把左端都送到 $f(\eta_{m+1})$，但右端的两个像由 (4) 不同。
* 若 $f(\zeta_m)=\eta_m$，则用 $E_j$ 得 $f(E_j(\zeta_m))=\eta_{m+1}$。用 $E_{m+1}$ 时左边完全不动，右边变为 $\eta_{m+2}$，矛盾。

再用 (3) 即得 (5)。第二种论证还排除了用固定的 $H$ 函数从任意有限多个 $\zeta_i$（$j<i\le m$）算出 $\eta_m$。反向的一个加强是，对每个固定 $f:\mu^{<\omega}\to\mu$ 属 $\mathcal L_0$，充分晚的 $\zeta_m$ 都不在 $f$ 对任何有限 $\eta_i$ 元组的取值中，甚至允许任意自然数作附加参数。事实上固定 $j$ 充分大使 $U_j(f)=f$，见 [96](96-sparse-bounded-maps.md)，所有 $\eta_i$ 都被 $U_j$ 固定。但 $U_j$ 移动每个 $m>j$ 的 $\zeta_m$，因为

$$
      J_j(\zeta_m)=l_{m+1}(J_j\gamma_m)=\zeta_{m+1}
                    \ne E_j(\zeta_m),\qquad J_j=E_j U_j .
$$

这里对 $J_j(l_m)$ 用 [103 §3](103-high-ordinal-equalizer.md)。特别 $\mathcal L_0$ 中没有包含无穷多个 $\zeta_m$ 且可由这两类参数用同一函数枚举的集合。

(5) 是关于指定嵌入的两个实际种子及其求值闭包的结论。它没有排除同一超滤子有其他种子，因而不能把 (5) 直接改写为 $W_\mu,W_{\eta_*}$ 在 Rudin–Keisler 序中不可比较。
