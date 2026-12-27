# 用一个小超滤子的序数积逐点读出正则表的分歧

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [112](112-high-regular-index.md)、[113](113-common-high-atoms.md)。写 $\kappa=\kappa_0$，$r_\xi=R(\xi)$，$a_\xi=R^{\mathcal A}(\xi)$，$E U=J$。对每个 $\xi<\lambda$，任选 $\rho<\lambda$ 使 $\xi<J(\rho)$，取

$$
      D_\xi=\{B\subseteq\rho:\xi\in J(B)\},\qquad
      d_\xi=\operatorname{otp}\left(\prod_{i<\rho}r_i/D_\xi\right).
$$

商按几乎处处的小于排序，使用 $M$ 中的函数。$D_\xi\in V_\lambda$，由低图即可算出。$\rho$ 的选取不影响序型，只须在两个域中限制到较小者。$\xi<\kappa_1$ 时统一取 $\rho=\kappa$。

## 1. 保序且共尾的映射

有

$$
   d_\xi\le a_\xi\le r_\xi,\qquad
   \operatorname{cf}^M d_\xi=\operatorname{cf}^M a_\xi>\lambda,
   \qquad d_\xi=r_\xi\iff a_\xi=r_\xi .                           \tag{1}
$$

因为 $U$ 在 $V_\lambda$ 上同 $J$，有严格保序的求值映射

$$
              [g]\longmapsto U(g)(\xi)\quad\text{进入 } a_\xi .
$$

它是 $M$ 中的集合图，因为 $U$ 的有界种子超幂在 $M$ 内可定义。它的像共尾。给 $y<a_\xi$，写 $y=U(f)(b)$，$f$ 的域为 $V_\lambda$。取

$$
     g(i)=\sup\{\alpha+1:\alpha\in\operatorname{ran}f
                                            \cap r_i\}.
$$

$r_i$ 正则且大于 $\lambda$，故每个 $g(i)<r_i$。按 $U$ 作用得到 $U(g)(\xi)>y$。这也避免了为 $a_\xi$ 中的全部点同时选超幂代表。

$a_\xi\le r_\xi$ 由 $E$ 固定 $\xi$。$\operatorname{cf}^M a_\xi>\lambda$ 由 [109 §3](109-external-normal-factor.md) 的 $\lambda$ 覆盖，因 $a_\xi$ 在 $\mathcal A$ 正则。若 $a_\xi=r_\xi$，其在 $M$ 中正则，共尾子序的序型不可能更小，故有 (1)。

## 2. 首个缺口

由 112，

$$
      \theta=\min\{\xi<\kappa_1:d_\xi<r_\xi\},\qquad
         \operatorname{cf}^M d_\theta= r_\zeta,\qquad\zeta<\theta .
                                                                  \tag{2}
$$

且 $d_\theta$ 在 $M$ 中严格小于 $r_\theta$。这里不能仅由 (1) 就说 $d_\theta$ 在 $M$ 中奇异，因可能 $d_\theta=r_\zeta$。另一方面，在小超幂 $T_\xi=\operatorname{Ult}(M,D_\xi)$ 内，$d_\xi$ 是大于 $\lambda$ 的正则基数。它正是序数函数 $i\mapsto r_i$ 代表的序数。

(2) 中全部 $d_\xi$ 在 $P$ 和 $M$ 内算得相同。由 113，$r_i$ 到 $\lambda$ 个指标两边一致，且 $D_\xi$ 在共同的 $V_\lambda$ 中。任意 $M$ 中的函数 $g\in\prod_{i<\rho} r_i$ 由 [极限模型 13 式 (2)](../limit-models/13-trace-extensions.md) 可模 $D_\xi$ 换成 $G$ 中的函数，坏位置填零。该函数是 $\Theta$ 以下的有界序数关系，故属于 $P$。商的序型一致。由 [极限模型 20](../limit-models/20-regularity-recovery.md) 及 (1)，这两边也给每个 $d_\xi$ 相同的共尾度。

## 3. 对代表选择的约束

取 $\rho=\kappa$，$\gamma=\sup_{i<\kappa}r_i$。若 $\zeta<\kappa$，任意 $M$ 中从 $r_\zeta$ 共尾映到 $d_\theta$ 的递增列，都**不能**在一个无界子列上同时选出 $\prod_{i<\kappa}r_i$ 中的代表。

否则在无界子列的每个坐标 $i>\zeta$ 上，取全部代表的取值加一再取上确界，得到小于 $r_i$ 的界。因 $D_\theta$ 含所有尾段，小坐标填零后就得到严格压住整个子列的一个商成员，矛盾。特别 $\theta=\kappa$ 时这个障碍必出现，而且 $D_\kappa$ 只是 $J$ 的普通临界点正规测度。

若 $\zeta\ge\kappa$，则

$$
               \gamma<r_\kappa\le r_\zeta\le d_\theta<r_\theta.
$$

此时若在某个无界子列上有代表选择，就得到从 $r_\zeta$ 到 $\gamma^\kappa$ 的单射。若 $r_\zeta$ 在 $M$ 带有一个非主的 $r_\zeta$ 完备超滤子，这种单射不可能，因为每个坐标的值都小于 $\gamma$，逐坐标决定并取交即得矛盾。此处只是条件推论。不能把 [110](110-filter-extension.md) 的 $\nu$ 完备性直接换成 $r_\zeta$ 完备性。
