# 正则表的首个分歧下标由临界点决定

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [112](112-high-regular-index.md)、[114](114-regular-products.md)、[115](115-one-fine-ultrapower.md)。在 $M$ 中定义

$$
   S=\{\xi<\lambda:\ (\forall D)\
        [p_D(\xi)>\xi\ \Longrightarrow\
                     R^{T_D}(\xi)<R(\xi)]\}.                       \tag{1}
$$

$D$ 取遍 $V_\lambda$ 中在某个非空低秩域上的可数完备超滤子，$p_D:M\to T_D$ 为传递超幂。可等价地只取在某个 $\rho<\lambda$ 上的 $D$，因为有界秩域有低秩良序。$p_D(\lambda)=\lambda$ 由 [116](116-external-cofinalities.md) 第 1 节。$S$ 在 $M$ 中从 $\lambda$ 可定义，不用 $J$ 作参数。

**定理。** 对任一原始 proper I0 见证 $J$，记 $\kappa=\operatorname{crit}J$，其余符号同 112。则

$$
          \theta=\min(S\setminus\kappa),\qquad
     p_D(\theta)>\theta\quad\Longrightarrow\quad
                       R^{T_D}(\theta)<\beta .                    \tag{2}
$$

特别同临界点的见证给出同一分歧下标。后一不等式对所有这些见证同时成立。$\beta$ 本身是否只由 $\kappa$ 决定，尚未由此证明。

## 1. 有界域超滤子的序数商一致

对任意 $\rho<\lambda$、$\rho$ 上的可数完备超滤子 $D$ 以及任意非零序数 $\eta$，包含给出序同构

$$
      ({}^\rho\eta/D)^{\mathcal A}
                   \longrightarrow ({}^\rho\eta/D)^M .            \tag{3}
$$

这里 $\mathcal A=L(B(i_0))$，$J=EU$。$D$ 在共同的 $V_\lambda$ 中，且在两边可数完备。

给 $M$ 中的 $f:\rho\to\eta$，按 [109 第 3 节](109-external-normal-factor.md) 的覆盖，在 $\mathcal A$ 中取 $h:\lambda\to\eta$ 使 $f$ 的每个值都在 $h$ 的像中。具体可同时取有界种子代表 $f(i)=U(g_i)(b_i)$，将整列施 $U$ 后在 $U(\rho)$ 的各个坐标和所有 $V_\lambda$ 参数上求值，留下小于 $\eta$ 的序数再枚举。令 $t(i)$ 为给出 $f(i)$ 的最小 $h$ 下标。因 $M$ 中 $\operatorname{cf}\lambda=\omega$，可数完备性使 $t$ 在一个大集上有界于某个 $\delta<\lambda$。改掉其余值，得到 $t'\in V_\lambda$，故 $h\circ t'$ 是 $\mathcal A$ 中的代表。此即 (3)。

因此 $p_D^{\mathcal A}$ 与 $p_D$ 在**所有序数**上的作用相同。对任意属于 $\mathcal A$ 的一列非零序数界 $(b_i:i<\rho)$，同样有

$$
      \operatorname{otp}^{\mathcal A}(\prod_i b_i/D)
                            =\operatorname{otp}^{M}(\prod_i b_i/D) .
$$

只须把代表上越界的坐标置零。尤其 $E$ 在序数上与 $p_D$ 交换，这是由 (3) 和 $E(D)=D$ 得到的。

## 2. 同时比较小超幂

设 $p_D(\theta)>\theta$。取 $\mathcal A$ 中的代表 $b:\rho\to\theta$，使 $[b]_D=\theta$。由 (3) 它在 $M$ 中仍给出同一序数。因为 $p_D(\lambda)=\lambda$，得到

$$
   R^{T_D}(\theta)=\operatorname{otp}^M\left(\prod_i r_{b(i)}/D\right)
       =\operatorname{otp}^{\mathcal A}\left(\prod_i a_{b(i)}/D\right)
       =R^{\operatorname{Ult}(\mathcal A,D)}(\theta).
$$

中间等号用 112 的 $a_\xi=r_\xi$ 对 $\xi<\theta$ 成立。右端在 $E$ 下正好映到左端，因此这个序数被 $E$ 固定。$\mathcal A$ 中的正则在其内部超幂模型中仍正则，故右端至多是 $a_\theta=\beta$。而 $E$ 移动 $\beta$，所以不等式严格。特别 $\theta\in S$。

另一方面，115 中的正规细 $D^\sharp$ 满足 $p_{D^\sharp}(\kappa)>\theta$，且对每个 $\xi<\theta$ 有 $R^{T_{D^\sharp}}(\xi)=r_\xi$。所以 $S\cap[\kappa,\theta)=\varnothing$。得 (2)。

该证明还给出更一般的式子。若 $\xi\le\theta$ 且 $p_D(\xi)\ge\xi$，用 $b$ 代表 $\xi$ 并取值在 $\xi$ 以内，允许取到 $\xi$。在 $p_D(\xi)=\xi<\theta$ 的情形可取常值 $\xi$。则只要 $\xi<\theta$ 或 $p_D(\xi)>\xi$，便有

$$
       E(R^{T_D}(\xi))=R^{T_D}(\xi).
$$

在 $\xi=\theta$ 且 $p_D(\theta)=\theta$ 的情形没有上述论证，因为需要用到 $a_\theta$ 自身。

## 3. 只用普通正规测度的计算

$S$ 被 $J$ 作为集合固定，且 $S^{\mathcal A}=S$，后一式因 $E$ 逐点固定 $\lambda$。由 $J$ 移位，所有 $\theta_m$ 在 $S$ 中，所以 $S$ 共尾。令

$$
      s(\alpha)=\min(S\setminus\alpha)\qquad(\alpha<\lambda).
$$

$J(s)=s$，对 $\alpha<\kappa$ 有 $J(s(\alpha))=s(\alpha)$，从而 $s[\kappa]\subseteq\kappa$。特别 $S\cap\kappa$ 共尾，并且

$$
                 J(s|\kappa)(\kappa)=s(\kappa)=\theta .
$$

按 114 的记号，$D_\kappa$ 是临界点的普通正规测度，$D_\theta$ 取域 $\kappa$。则

$$
       D_\theta=(s|\kappa)_*D_\kappa,\qquad
       d_\theta=\operatorname{otp}\left(
                        \prod_{i<\kappa}r_{s(i)}/D_\kappa\right).
                                                                  \tag{4}
$$

第二式用 $s|\kappa$ 在一个 $D_\kappa$ 大集上单射。否则由正规性，几乎处处可取最小的较早同值下标，因而几乎处处常值，与 $s(i)\ge i$ 矛盾。

这里 $d_\theta<\beta$ 也严格，因为由 114 有 $d_\theta\le\beta$，而 (4) 的积只用首 $\kappa$ 项的界，利用 (3)、$E$ 固定 $D_\kappa,s|\kappa$ 以及 112 得 $E(d_\theta)=d_\theta$。最后

$$
                r_\zeta=\operatorname{cf}^M d_\theta
                         =\operatorname{cf}^M\beta
$$

完全由 $M,\lambda,D_\kappa$ 决定。没有声称 $d_\theta$ 等于正规测度超幂内第 $\theta$ 个正则。那个模型中的相应下标先只能写成 $[s|\kappa]_{D_\kappa}$。
