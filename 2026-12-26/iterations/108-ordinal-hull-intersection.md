# 任意序数种子的求值类与高因子值域的精确交

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [102](102-high-factor-prefix.md)、[106](106-high-critical-sequence.md) 和 [107](107-common-small-projection.md)。写

$$
   J=E U,\qquad U=U_0:M\to\mathcal A,\qquad
   E=E_0:\mathcal A\to M,\qquad
   \mathcal A=L(B(i_0)),\qquad\beta=\operatorname{crit}E.
$$

用 $J$ 在全部 $M$ 上的作用。若 $z\in J(a)$，记

$$
    H_z=\{J(f)(z):f\in M,\ \operatorname{dom}f=a\},\qquad
    \mu_z=\{D\subseteq a:D\in M,\ z\in J(D)\}.
$$

$H_z$ 不依赖满足 $z\in J(a)$ 的域的选取，可在交外随意补值。有限元组种子按积域处理。

## 1. 精确交

若 $a$ 在 $M$ 中可良序、大小小于 $\Theta$，则存在 $c<\lambda$ 使

$$
               H_z\cap E[\mathcal A]=H_c,\qquad
                         H_z\cap X=H_c\cap X .                    \tag{1}
$$

$\mu_z$ 属于 $M$。确实用编码引理 $\mathcal P^M(a)$ 由 $X$ 满射，即可在 $M$ 中得到 $J$ 在这幂集上的限制，如 [极限模型 13 §2](../limit-models/13-trace-extensions.md)。取序数编号使用 107 式 (1)，令 $\sigma:a\to\rho$ 为其投影，$c=J(\sigma)(z)<J(\rho)<\lambda$。于是 $H_c\subseteq H_z$。$E$ 逐点固定 $V_\lambda$，所以 $H_c\subseteq E[\mathcal A]$。由 107，若 $J(f)(z)\in X$，可先把 $f$ 改为 $X$ 值，再按 $\sigma$ 分解，得到第二式。

对第一式另一方向，写 $J(f)(z)=E(y)$。选 $t:V_\lambda\to M$ 与 $b\in V_\lambda$ 使 $y=U(t)(b)$，这是有界种子表示。取 $\xi<\lambda$ 使 $b\in V_{J(\xi)}$。于是

$$
               J(f)(z)=J(t)(b)\in J(t[V_\xi]).
$$

故 $f$ 在某个 $\mu_z$ 大集上的像大小小于 $\lambda$，由 107 式 (2) 得 $J(f)(z)\in H_c$。这说明

$$
     J(f)(z)\in E[\mathcal A]\quad\Longleftrightarrow\quad
           (\exists D\in\mu_z)\ |f[D]|<\lambda .                  \tag{2}
$$

反向由同一分解立即成立。

由此 $H_z$ 落在 $E[\mathcal A]$ 里的部分是初等子结构，因为 $H_c$ 用小域 $\rho$ 上的超滤子求值生成，有对应的选择。全部 $H_z$ 在 $M$ 中初等当且仅当 $z\in E[\mathcal A]$。确实若 $z\notin E[\mathcal A]$，用 $M$ 中从 $X$ 到 $a$ 的满射 $p$，则 $J(p)^{-1}\{z\}$ 非空却与 $H_z$ 不交，由第二式及 $E[\mathcal A]$ 对求值封闭。与 107 一起，这还给出

$$
   H_z\prec M\iff z\in E[\mathcal A]\iff
             \operatorname{Ult}(M,\mu_z)\text{ 满足外延公理}.
$$

因此就算只对一个序数种子作求值，真实映射的初等性也不能直接传给整个求值类。

## 2. 让高临界点成为种子

令

$$
            \gamma=\min\{\xi:J(\xi)>\beta\}
                  =\min\{\xi:U(\xi)\ge\beta\}.
$$

$\beta$ 不属于 $E$ 的值域，两个定义一致。由 $U(\nu)=\nu$ 和 $J(\beta)=\beta_1>\beta$，有 $\nu<\gamma\le\beta$。它是 $M$ 中的基数。否则较小序数满射到 $\gamma$ 的图经 $U$ 送入 $\mathcal A$，与 $\beta$ 在其中是基数矛盾。

在 $\gamma$ 上用 $z=\beta$。则 $\mu_\beta$ 含全部尾段。任意 $\mu_\beta$ 几乎处处回落的 $g$ 都有 $J(g)(\beta)<\beta$，故由 (2) 及 107，模 $\mu_\beta$ 可写成 $h\circ\sigma$。这里同一 $\sigma:\gamma\to\rho$ 适用于所有这些函数，$\rho<\lambda$。特别它们在某大集上各自取至多 $\rho$ 个值。这也适用于所有 $g:\gamma\to\xi$，$\xi<\gamma$。因此 $\mu_\beta$ 对长度小于 $\gamma$ 的任意划分，都集中在至多 $\rho$ 个格子上。

若 $\operatorname{cf}^M\gamma>\rho$，则

$$
      \gamma\text{ 在 }M\text{ 正则},\qquad
                 U(\gamma)=\beta,\qquad \delta_0=\gamma .        \tag{3}
$$

若 $\gamma$ 奇异，取共尾列并把每个序数映到首个超过它的列下标，就违反上一段。故 $\gamma$ 正则，特别共尾度大于 $\lambda$。用有界种子表示，$U(\gamma)$ 的任意成员形如 $U(f)(b)$，$f:V_\lambda\to\gamma$，从而严格小于某个 $U(\xi)$，$\xi<\gamma$。故 $U(\gamma)=\beta$。此时 $J$ 首次不同于 $U$ 恰在 $\gamma$，用 [103 式 (4)](103-high-ordinal-equalizer.md) 即得末式。

反向若 $U(\gamma)=\beta$，$\beta$ 在 $\mathcal A$ 正则，沿 $U$ 反映知 $\gamma$ 正则。故另一种可能恰为

$$
      \operatorname{cf}^M\gamma\le\rho<\lambda,\qquad
              \sup J[\gamma]=\sup U[\gamma]<\beta<U(\gamma).
$$

中间的严格界用 106 的 $\operatorname{cf}^M\beta>\lambda$，并用 $J|\gamma\in M$。此时 $\beta$ 是从一列较小正则基数的 $U$ 像求值而得，未必是某个序数的直接像。
