# 36　最小反复颜色在高处只能由奇异序数承载

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

记号同[第 35 篇](35-stationary-cofinalities.zh-CN.md)第五节。固定一个无限正则 $\rho$，令 $b$ 为最小的 $i<\delta$，使 $R_i^\rho$ 的成员的共尾性无界。记较早诸色的共尾性上界为 $X$，把 $X$ 略增大到 $X^*$，超过 $\rho,\delta$，并保证在每个高于 $X^*$ 的正则基数上闭无界滤子对 $\delta$ 长的交封闭。后一步用 [Goldberg，Theorem 3.3](https://arxiv.org/pdf/2106.05916#page=11)。

## 一　一个固定正则就足以导致冲突

给充分高的 $\beta\in F_b^\rho$，取预测图 $q$，所以 $\operatorname{crit}(q)=b$，并且 $q$ 固定 $\beta,\rho,\delta,f\restriction\beta$。此处使用实际的初等自图且其临界列在 $\delta$ 中共尾，故 $q$ 移动 $[b,\delta)$ 中每个序数。

**断言。** $q$ 不固定 $(X^*,\beta)$ 中的任何正则基数。

若 $r$ 是这样的正则基数，则 $F_i^\rho\cap r$ 对某个 $i<\delta$ 平稳，必有 $i\ge b$。因为 $q(r)=r$，满足 $q[\xi]\subseteq \xi$ 的 $\xi<r$ 构成闭无界集。取这个集中的 $\xi\in F_i^\rho$，由于 $q$ 在共尾性 $\rho$ 处连续，故 $q(\xi)=\xi$。由于 $q$ 固定 $f\restriction\beta$，就有 $q(i)=i$，矛盾。

再令 $\ell=\sup\{r<\beta:r\text{ 正则}\}$，设 $\ell>X^*$。则 $\ell$ 被固定，如果 $\ell<\beta$，它不可能是正则基数。如果 $\ell=\beta$，它同样不是正则基数，因为 $\operatorname{cf}\beta=\rho<\beta$。

如果 $\operatorname{cf}\ell>\omega$，则 $q$ 在 $\ell$ 以下有任意高的不动点。取一处 $\xi>X^*$，那么严格高于 $\xi$ 的第一个正则基数小于 $\ell$，也被 $q$ 固定，矛盾。因此

$$
\operatorname{cf}\ell=\omega,\qquad
q\text{ 在 }(X^*,\ell)\text{ 中没有不动点。}\tag{1}
$$

第二式也是由取下一个正则基数立即得到。特别地，对每个 $\zeta\in(X^*,\ell)$，

$$
\sup_{n<\omega}q^n(\zeta)=\ell.
$$

若 $\rho>\omega$，必有 $\ell<\beta$，所以 $\beta$ 只能落在一个正则基数间隙里，其下端为共尾性 $\omega$ 的极限。

## 二　把候选高度改成全部 almost extendible

在第 31 篇的构造中取 $D$ 为充分高的所有 almost extendible 基数，简称 AE。由[第 30 篇第四节](30-ordinal-stack.zh-CN.md)的绝对性，在任意 $\nu\in D$ 中判定更小的 AE 都是正确的。第 31 篇第三节的构造仍然适用。尤其其计算得到

$$
q=t(s):V_{t(\mu)}\to V_{t(\mu)}
$$

时，$\mu$ 是 $\nu$ 以前一处真实 AE，故 $t(\mu)$ 在 $V_\nu$ 里、也在事实上都是 AE。因此 $q$ 能准确识别域内全部 AE。

对任意高于 $X^*$ 的 AE $h$，若 $\theta\in R_b^\rho$ 且 $\operatorname{cf}\theta\ge h$，那么由第 35 篇第二节，

$$
\forall\gamma<h\quad
\{\xi<\theta:\xi\in R_b^\rho,\ \operatorname{cf}\xi\ge\gamma\}
\text{ 在 }\theta\text{ 中无界。}\tag{2}
$$

若要这些见证同时出现在某个 $\beta<\theta$ 以下，只需能在 $\theta$ 以下给一条共尾于 $h$ 的阈值序列逐项取到见证并仍有界。因此当 $\operatorname{cf}h<\operatorname{cf}\theta$ 时，对最终所有 $\beta<\theta$ 都有 $X_b^\beta\ge h$。此处 $X_i^\beta$ 仍是第 35 篇 (3) 中的局部上确界，取每项第一个见证即可。

## 三　高共尾性环境的必要不等式

**结论。** 只要 $\theta\in R_b^\rho$ 且 $\operatorname{cf}\theta$ 足够高，就有

$$
\boxed{\sup\{\xi<\theta:\xi\text{ 是 AE}\}>\operatorname{cf}\theta.}\tag{3}
$$

从而所有足够高的正则基数均不属于 $R_b^\rho$。

设左侧为 $\lambda$，取 $\operatorname{cf}\theta$ 大到保证 $\lambda$ 超过 $X^*$，且可应用第一节。由 AE 类在极限处封闭，$\lambda$ 本身是 AE。若 $\lambda<\theta$，则对所有充分高的 $\beta\in F_b^\rho\cap\theta$，有 $\lambda<\beta$。此时 $\lambda$ 是 $\beta$ 以下最大的 AE，故 $q$ 固定 $\lambda$。

若 $\lambda\le\operatorname{cf}\theta$，则 $\lambda$ 不可能为正则基数，由第一节。因此 $\operatorname{cf}\lambda<\lambda\le\operatorname{cf}\theta$。由第二节，在充分高的 $\beta\in F_b^\rho\cap\theta$ 处有 $X_b^\beta\ge\lambda$。于是

$$
b=\min\{i<\delta:X_i^\beta\ge\lambda\},
$$

右端被 $q$ 固定，矛盾。

剩余情形为 $\lambda=\theta$。若 $\theta$ 奇异则已得 (3)。若 $\theta$ 正则，就对每个 $\gamma<\theta$，取 $\gamma$ 以上、$\theta$ 以下的 AE，应用 (2) 使某个 $\xi<\theta$ 见证 $X_b^\theta\ge\operatorname{cf}\xi\ge\gamma$。把 $\gamma$ 映到第一个这样的 $\xi$，该映射的闭点在正则 $\theta$ 中包含闭无界集。取其中一个充分高的 $\beta\in F_b^\rho$，则 $X_b^\beta=\beta$，因为 $\beta$ 是极限序数。仍有 $b=\min\{i<\delta:X_i^\beta\ge\beta\}$，矛盾。

## 四　还差什么

对所有足够高的正则 $r$，第一节保证某个 $F_i^\rho$ 在 $r$ 上平稳，第三节排除的是 $i=b$。因此

$$
\min\{i:R_i^\rho\text{ 包含无界多正则基数}\}>b.
$$

不能在第三节换用左侧最小值，因为共尾性向下反射得到的是任意序数，可能全部奇异。真正待排除的是 (3) 的严格不等式情形。
