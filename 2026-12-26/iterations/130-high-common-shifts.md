# 同一个带选择内模型上的高临界点尾移位

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [102](102-high-factor-prefix.md)、[103](103-high-ordinal-equalizer.md)、[121](121-fixed-regular-table.md)、[127](127-cofinality-test.md)。令

$$
    \mu=\beta_\infty,\qquad
       \mu'=I_0(\mu),\qquad D_*=\lim_m q_m,\qquad
     S^P=\{\alpha<\Theta:\operatorname{cf}^P\alpha\le\lambda_*\}.
$$

取 $z\in R_\omega$ 编码一个 $\lambda_*\to Y$ 的双射，可以用 $\mathcal L_0$ 中的低秩平坦枚举。记

$$
                 H=L(Y,z,S),\qquad H'=L(Y,z,S^P).
$$

$S$ 如 127。因为双射编码给底集一个良序，两个模型均满足 ZFC。$H$ 包含在 $\mathcal L_0\cap G$ 中，$H'$ 包含在 $P$ 中。此处字母 $H$ 不是 $L_\Theta(X)$。

**定理。** 有相容的初等映射

$$
 \begin{gathered}
    E_m:H\longrightarrow H,\qquad
       q_m:H\longrightarrow H',\qquad q_{m+1} E_m=q_m,\qquad
                  H'=\bigcup_m q_m[H],\\
         j_\infty:H\longrightarrow H',\qquad
         j_\infty|{\rm Ord}=D_*,\qquad
                  j_\infty(x)=\lim_m q_m(x) \quad(x\in H).
                                                                    \tag{1}
 \end{gathered}
$$

各极限都指逐点最终值。$E_m$ 与 $q_m$ 的临界点为 $\beta_m$，$j_\infty$ 的临界点为 $\mu$。此外

$$
 \begin{gathered}
       E_m(\mu)=\mu,\qquad q_m(\mu)=j_\infty(\mu)=\mu'>\mu,\\
         V_\mu^H=V_\mu^{H'},\qquad
                 V_{\mu+1}^H\subseteq V_{\mu+1}^{H'} .
                                                                    \tag{2}
 \end{gathered}
$$

$\mu$ 在 $H$ 中强不可达，尽管在 $\mathcal L_0$ 中共尾度为 $\omega$，在 $P$ 中共尾度为 $\lambda$。所有这些映射在此作为外部映射使用，不宣称非平凡的自嵌入已经属于相应的源模型。

## 1. 参数与直极限

$Y$ 和 $z$ 被 $q_m$ 保持，$E_m$ 也保持它们。对 $E_m$ 使用 [102 式 (2)](102-high-factor-prefix.md) 及 $q_m,q_{m+1}$ 在 $Y,z$ 上的作用即可。127 给 $E_m(S)=S$；$q_m(S)=S^P$ 是因为 $\mathcal L_m$ 中以 $\lambda_*$ 为阈值得到的正是 $S$。由构造的绝对性，得到 (1) 的前两类初等映射和复合式。$H'$ 中的任意元素可以由所写底集及其成员、有限序数和一个定义给出。$S^P$ 的成员只需用序数。由 102 的直极限公式，有限多个序数同时落在一个 $q_m$ 的值域内，故 $H'$ 中这一元素在 $q_m[H]$ 内。

每个序数的 $q_m$ 像最终常值，由 102。于是对 $H$ 中任一元素，取一个上述定义，全部参数的像最终相同，故对象的像也最终相同。这定义 $j_\infty$，它对每个公式保持真值，因为有限多个参数可以同时达到最终值。$D_*$ 在 $\Theta$ 以上也只按 $q_m$ 的逐点最终值理解，其临界点见 120。

## 2. 共同的不可达层

由 121，$l_m$ 逐点固定 $(\eta_i:i<\omega)$ 的每一项，因而固定其上确界 $\mu$。同一证明给 $E_m(\mu)=\mu$，这里整列属于 $\mathcal A_m$，因为 $U_m$ 逐点固定各项。又 $J_m(\mu)=\mu$，故

$$
                 q_m(\mu)=I_m(\mu)=I_0(\mu)=j_\infty(\mu).
$$

该值严格超过 $\mu$，因 $\mu=\operatorname{crit}D_*$。这些临界点在各限制映射上保持原值，因为所有序数均在各源模型中。

$H$ 中的 $\beta_m$ 不可达。事实上它是一个到同一模型的初等映射的临界点，所以正则。若某个 $\alpha<\beta_m$ 的幂集可以满射到 $\beta_m$，将该满射用 $E_m$ 取像，定义域及其成员全被固定，值域却严格增大，矛盾。$\mu$ 是这些不可达的上确界，且由 $j_\infty$ 的临界点性质在 $H$ 中正则，故也不可达。

若 $\alpha<\mu$，取 $m$ 使 $\alpha<\beta_m$。在 $H$ 中 $V_\alpha$ 的大小严格小于 $\beta_m$。用逐层的短枚举，有 $q_m$ 逐点固定 $V_\alpha^H$ 并把它作为集合送到 $V_\alpha^{H'}$，故两层相等。取并给 (2) 第一个秩段等式。对 $a\in V_{\mu+1}^H$，有

$$
                        a=j_\infty(a)\cap V_\mu^{H'},
$$

得 (2) 的包含。$\mu$ 在 $\mathcal L_0$ 与 $P$ 的共尾度见 [124](124-first-product-disagreement.md)，或直接用 $\mathcal L_0$ 中由 $B$ 送入的 $(\eta_i:i<\omega)$ 和 $P$ 中 $\mu=I_0(\gamma)$。

## 3. 尾部不可分辨性

给定 $a\in H$，从某个 $m_0$ 起所有 $E_m$ 都固定 $a$，因为 $q_m(a)=q_{m+1}(a)=q_{m+1}E_m(a)$。同时

$$
           E_m(\eta_i)=\begin{cases}
                   \eta_i&i<m,\\
                   \eta_{i+1}&i\ge m .
                              \end{cases}
$$

此处用 $U_m$ 固定各项及 $J_m$ 对它们的作用。于是 $(\eta_i:m_0\le i<\omega)$ 是 $H$ 中关于 $a$ 的一列外部序不可分辨元。确实从同一长度的最初一段到任意给定递增子列，只须以有限个依次跳过指定位置的 $E_m$ 复合。任何固定的有限多个参数都可一起使用。

$H$ 并不含这条共尾列，否则 $\mu$ 在其中不能正则。同理 $H$ 也不含 $e|\lambda$。这正是在 [122](122-universal-ordinal-table.md) 的正则表与 127 的共尾度表之间出现的一个区别。
