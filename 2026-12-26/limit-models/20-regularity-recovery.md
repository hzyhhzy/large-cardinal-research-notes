# 共尾度的精确变化及从正则性重建扩张

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [12](12-limit-cover.md) 至 [14](14-prikry-commutation.md) 与 [18](18-projected-generics.md) 的首次极限。先以原始底模为例，$P=L(X_*)\subset G=P[J_\omega]\subset M=L(X)$，$\theta$ 为三个模型共同的满射界，$q=\widehat J_\omega:G\to G_1$，用 $Q$ 及实际泛型列 $\vec x$。所有无限子列都给同一个共尾度表。

## 1　每个旧正则基数的判据

**定理。** 令 $\rho<\theta$ 为 $G$ 的无限正则基数。对每个无限 $A\subseteq\omega$ 有

$$
   \operatorname{cf}^{M_A}\rho=
        \begin{cases}
           \rho,&q(\rho)=\rho,\\
           \omega,&q(\rho)>\rho.
        \end{cases}                                                 \tag{1}
$$

对任意序数 $\gamma$，其在所有这种 $M_A$ 中的共尾度相同，包括 $A=\omega$。

**证明。** 先设 $q(\rho)>\rho$。$P,G,G_1$ 在 $\theta$ 以下的序数上有相同的函数图和正则性，因为它们的 $\mathcal P(X_*)$ 一致，可把图沿固定的 $X_*$ 满射拉回。故 $q(\rho)$ 在 $G$ 中也正则。而 $q|\rho\in G$，所以

$$
             \zeta=\sup q[\rho]<q(\rho).
$$

取 $G$ 中 $f:Z\to\rho$ 使 $q(f)(a)=\zeta$。对每个 $\xi<\rho$，$q(\xi)<\zeta$，故 $f(x_i)>\xi$ 最终成立。这对每个无限子列都给出共尾列。

再设 $q(\rho)=\rho>\omega$。$G$ 中每个 $f:Z\to\rho$ 在 $Q$ 下几乎处处有界，因 $q(f)(a)<\rho\le\sup q[\rho]$。于是在 $G$ 中对每个有限 $m$，每个 $Z^m\to\rho$ 的函数都在 $Q^m$ 下几乎处处有界。归纳时取内层最小可用界，然后在外层对这个界再取界。这样没有同时选择一族大集。

给定条件 $p$ 强迫 $\dot b:\beta\to\rho$，$\beta<\rho$。对每个有限 $t\in Z^{<\omega}$，在 $G$ 中取

$$
   H(t)=\sup\{\eta+1:\ \exists\xi<\beta\ \exists (t,D)\le p\
                      (t,D)\Vdash\dot b(\xi)=\eta\}.
$$

同 stem 条件相容，故每个 $\xi$ 至多贡献一个值，由正则性 $H(t)<\rho$。对任意加强 $(r,B)\le p$，取一个共同的 $\sigma<\rho$，使每个 $m$ 均有

$$
                         (Q^m t)\quad H(r^\frown t)\le\sigma .
$$

可取各个最小界的可数上确界。用 [14 §3](14-prikry-commutation.md) 的同质化找单个 $D\in Q$ 使所有来自 $D$ 的合法有限续段都满足此不等式。于是 $(r,B\cap D)$ 迫使整个函数的值域有界，因为再往下决定的任一坐标值均小于或等于 $\sigma$。这就排除了共尾度下降。零维和 $\rho=\omega$ 的情形立即成立。

对任一非零极限 $\gamma$，取 $\rho=\operatorname{cf}^G\gamma$。用一个旧的严格递增共尾函数，在所有外层模型中都有 $\operatorname{cf}\gamma=\operatorname{cf}\rho$。当 $\rho<\theta$ 用 (1)，当 $\rho\ge\theta$ 用 [12](12-limit-cover.md) 对 $G\subset M$ 的保持，所有中间模型均保持。其余序数的共尾度绝对。证毕。

保持正则的证明没有把一步固定和直接极限固定混同。一般序数即使被每个有限步固定，直接极限仍可移动它。

## 2　正则表就是缺失的参数

令

$$
 \mathcal R=\{\rho<\theta:\rho\text{ 在 }M\text{ 为无限正则基数}\},
 \qquad E=\{\gamma<\theta:\operatorname{cf}^M\gamma=\omega\}.
$$

则

$$
                        G=L(X_*,\mathcal R)=L(X_*,E).               \tag{2}
$$

两张表已在 $G$，由 (1) 及其对任意 $\gamma$ 的推论可从旧共尾度表与 $q|\theta$ 计算。两个表都可以换成任一无限子列模型的相应表。

为证反向，由 [Goldberg，Theorem 4.16](https://arxiv.org/pdf/2006.01084#page=30)，在 $P$ 里 $\theta$ 为正则基数的极限。因而在 $P$ 可取递增枚举 $F:\theta\to\operatorname{Reg}^P\cap\theta$，只列无限正则基数。此表在 $G,G_1$ 相同，故 $q(F)=F$。对所有 $\alpha<\theta$ 有

$$
 \begin{aligned}
       q(\alpha)=\alpha
      &\iff q(F(\alpha))=F(\alpha)\\
      &\iff F(\alpha)\in\mathcal R .
 \end{aligned}                                                     \tag{3}
$$

除 $F(\alpha)=\omega$ 的平凡位置外，最后一条又等价于 $F(\alpha)\notin E$。故两种附加参数任一个都给出 $q$ 的整个不动点集。

在 $G$ 中，这些不动点共尾于 $\theta$，因为直接反复作用 $q$ 取可数上确界即可。对每个这样的不动点，取其上方 $P$ 的下一个 good level，见 [主稿 01](../main/01-escape-and-stationarity.md)。该层仍被 $J_\omega$ 固定，故可由已在 $P$ 内的低秩码 $a$ 和该层的满足关系计算一步映射在其上的整张图。并起这些层，重建 $J_\omega|\theta$，即得 (2)。这里引入的低秩码 $a\in X_*$ 只是基底中的单个元素，无需把它单独加入模型。

特别地，$G\supsetneq P$ 时，$P$ 不含这两张表中的任一张。若只给表在任意共同末段上的限制，仍可完成重建，因为只需共尾多的不动点。

## 3　不可由单个良序投影给出全部 $M$

在 $G$ 中，$\theta$ 以下被 $q$ 移动的正则基数共尾。确实，在任一 $\beta<\theta$ 上方可取 $\alpha=\beta+\lambda<\theta$，则

$$
                   q(\alpha)=q(\beta)+q(\lambda)>\alpha .
$$

由 (3)，相应的 $F(\alpha)$ 也是移动点。

因此对每个映至良序集合的 $f:Z\to Y$ 属 $G$，[18](18-projected-generics.md) 的投影模型 $R_{f,\omega}$ 都严格小于 $M$，即使它已经改变了 $\lambda_*$ 的基数性也一样。因为可以把 $Y$ 换成 $f[Z]$，它是 $X_*$ 的满射像，大小小于 $\theta$。故投影保持充分大的全部旧正则基数，反之 (1) 给出任意靠上的反例。对每个 $\mu<\theta$ 又有某一良序投影已经改变了 $\mu$ 以上的旧正则性，直接用 (1) 的 $f$。由此可见单个良序投影有界的现象不能用一个共同上界概括。

同一保持结论适用于 $G$ 中给定一列 $f_i:Z\to Y_i$，每个 $Y_i$ 可良序，仅逐位记录 $f_i(x_i)$ 的情形。把各 $Y_i$ 限于实际值域并标记，所需良序可由可数选择同时取到，合并后大小仍小于 $\theta$。树强迫第 $i$ 层用 $(f_i)_*Q$。[18 §1](18-projected-generics.md) 的标秩、对角交和选树证明不变，只要在长为 $i$ 的原前缀上逐位应用 $f_j$，下一步取 $f_i$ 的逆像。整列表作为一个 $G$ 参数落在充分晚的 $\widehat I_m$ 值域中。良序 stem 的保持论证亦相同。
