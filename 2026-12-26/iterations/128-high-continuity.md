# 高共尾度处的精确连续性和不动点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [127](127-cofinality-test.md)。所有共尾度无上标时在 $M$ 算。令 $\alpha<\Theta$，$\rho=\operatorname{cf}\alpha>\lambda$，$d=B^{-1}I_0$。则下列条件等价。

$$
 \begin{array}{ll}
   \mathrm{(i)} & J(\rho)=\rho,\\
   \mathrm{(ii)} & I_0(\rho)=\rho,\\
   \mathrm{(iii)} & d(\rho)=\rho,\\
   \mathrm{(iv)} & \operatorname{cf}d(\alpha)=\rho,\\
   \mathrm{(v)} & d\text{ 在 }\alpha\text{ 连续},\\
   \mathrm{(vi)} & I_0\text{ 在 }\alpha\text{ 连续}.
 \end{array}                                                       \tag{1}
$$

若失败，则 $\operatorname{cf}d(\alpha)$ 为 $\omega$ 或 $[\kappa,\lambda)$ 中的正则，同时 $\operatorname{cf}I_0(\alpha)=\omega$。尤其 $J,d,I_0$ 在大于 $\lambda$ 的正则基数上有完全相同的不动点。这里的连续性只问一张序数图在一个极限序数处是否保持左侧上确界。

## 1. 固定正则基数

先假定 (i)。每个 $J_j$ 都固定 $\rho$，因为 $J_{j+1}J_j=J_jJ_j$。于是 $I_m(\rho)=I_0(\rho)$ 对所有 $m$ 成立。任意 $\xi<I_0(\rho)$ 可写成 $I_m(\sigma)$，其中 $\sigma<\rho$。又

$$
                I_m(\sigma)\le I_m(J^{\circ m}(\sigma))
                               =I_0(\sigma).
$$

因此 $I_0$ 在 $\rho$ 连续。这个小论证适用于任何为 $J$ 固定的极限序数。

另一方面 $I_0(\rho)$ 在 $P$ 中正则，被 $k$ 固定。按 [极限模型 20](../limit-models/20-regularity-recovery.md)，它在 $M$ 中仍正则。因 $I_0|\rho\in M$，连续性给 $\operatorname{cf}^M I_0(\rho)=\rho$，所以 $I_0(\rho)=\rho$。由 $I_0=Bd$ 及严格递增性，得到 $d(\rho)=\rho$。反向若 (i) 失败，127 已证 $d(\rho)$ 不再正则，故 (iii) 不成立。

## 2. 任意大共尾度

若 (i) 成立，将 $I_0$ 作用于一条 $\rho\to\alpha$ 的严格递增共尾列。因为 $I_0[\rho]$ 在 $I_0(\rho)$ 中共尾，得到 (vi)。又 $I_0=Bd$，若 $\sup d[\alpha]<d(\alpha)$，则 $B(\sup d[\alpha])<I_0(\alpha)$ 已经界住 $I_0[\alpha]$，矛盾。因此 (v) 成立。$d|\alpha$ 在 $M$ 中，故 (v) 给 (iv)。

若 (i) 失败，$\operatorname{cf}^P I_0(\alpha)=I_0(\rho)$ 被 $k$ 移动，故 $\operatorname{cf}^M I_0(\alpha)=\omega$。由 127，$\sigma=\operatorname{cf}^M d(\alpha)\le\lambda$。若 $\sigma<\kappa$，则

$$
              \operatorname{cf}^{\mathcal L_0} I_0(\alpha)
                              =B(\sigma)=\sigma,
$$

同一条共尾列在 $M$ 中使用，得 $\sigma=\omega$。否则 $\kappa\le\sigma<\lambda$，因 $\lambda$ 不正则。这就排除了 (iv)，并同时排除 (v)、(vi)，因为两张连续图都会把该共尾度保持为 $\rho$。

还可得到

$$
 \{\xi\in(\lambda,\Theta):d(\xi)\text{ 在 }M\text{ 正则}\}
 =\{\xi\in(\lambda,\Theta):\xi\text{ 在 }M\text{ 正则且 }J(\xi)=\xi\}.
                                                                  \tag{2}
$$

若左侧成立，按 127 和本节已有证明，得到 $\operatorname{cf}d(\xi)=\operatorname{cf}\xi$，因此
$d(\xi)=\operatorname{cf}\xi\le\xi\le d(\xi)$。反向由第 1 节。

## 3. 小共尾度的已知部分

若 $\operatorname{cf}\alpha<\kappa$ 且 $\alpha$ 是极限序数，直接由 $I_0$ 固定该共尾度并逐点固定其下标，得到 $I_0$ 连续，因而 $d$ 连续且 $\operatorname{cf}d(\alpha)=\operatorname{cf}\alpha$。

若 $\kappa\le\rho<\lambda$，则 $I_0(\rho)\in[\lambda,\lambda_*)$ 为 $P$ 的正则，因而被 $k$ 移动，得到 $\operatorname{cf}^M I_0(\alpha)=\omega$。同前可得 $\operatorname{cf}d(\alpha)$ 也是 $\omega$ 或 $[\kappa,\lambda)$ 内的正则。这里不能直接把 (1) 搬到小共尾度。一方面 $d$ 在 $\gamma$ 处跳到 $\beta_\infty$，改变共尾度 $\kappa$ 为 $\omega$。另一方面 $d$ 在 $\kappa$ 本身连续，尽管 $J$ 移动 $\kappa$。
