# 两个极限对小超幂的首个不同输入

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [102](102-high-factor-prefix.md)、[106](106-high-critical-sequence.md)、[121](121-fixed-regular-table.md) 的 $l_m:M\to\mathcal L_m$，$q_m:\mathcal L_m\to P$，$q_m l_m=I_m$，其中 $\mathcal L_0=L(R_\omega)$，$P=L(X_*)$。写 $Y=V_{\lambda_*}^P$，两个模型的 $V_{\lambda_*}$ 及每个 $\mathcal L_m$ 的该层都是 $Y$。对于 $Y$ 中任意可数完备超滤子 $D$，记

$$
      p_D^P,\quad p_D^{\mathcal L_m}
$$

为各自计算的小域超幂在序数上的作用。两侧可数完备性检验一致，因为超滤子及其可数成员列都在 $Y$。不要求 $D$ 在 $M$ 中仍可数完备。

**定理。** $p_D^{\mathcal L_m}$ 与 $m$ 无关，且

$$
    p_D^{\mathcal L_0}|\beta_\infty=p_D^P|\beta_\infty,\qquad
               p_D^{\mathcal L_0}(\beta_\infty)=\beta_\infty .
                                                                  \tag{1}
$$

在 $\beta_\infty$ 处恰有

$$
             p_D^P(\beta_\infty)>\beta_\infty
                    \iff p_D^P(\lambda)>\sup p_D^P[\lambda].      \tag{2}
$$

特别用 $P$ 中临界点 $\lambda$ 的正规测度，首个不同输入正是 $\beta_\infty$。此时的临界点 $\lambda$ 是 $P$ 内超幂的，不能把这个测度当作 $M$ 中的可数完备超滤子。

## 1. 有限次改变底集不改变小超幂的序数作用

在 $\mathcal L_{m+1}$ 中，用低图 $x_m$ 的有界种子映射到 $\mathcal L_m$，见 [56 式 (4)](56-single-deletion-models.md) 和 [57 §4](57-i1-bounded-ultrapower.md)。在这对模型之间照用 [117 §1](117-regular-break-index.md)，其中 $\lambda$ 换为 $\lambda_*$。较大模型有 $\lambda_*$ 选择及 $\operatorname{cf}\lambda_*=\omega$，较小模型提供长度 $\lambda_*$ 的覆盖，两边共享 $Y$。故对所有 $D\in Y$ 及所有序数，商的序型完全相同。归纳得独立于 $m$。

## 2. 和真极限在一段上相同

取 $m$，$\alpha<\beta_m=\operatorname{crit}q_m$。把 $D$ 的域良序编号为 $\rho<\lambda_*$。对 $P$ 中任一 $f:\rho\to\alpha$，按 [64 §2](64-intersection-cover.md) 的覆盖，在 $\mathcal L_m$ 中有一张 $g:\lambda_*\to\alpha$，覆盖 $f$ 的值域。这里 $\alpha>0$，零序数情形平凡。覆盖的具体理由是 $M$ 中 $\rho$ 的大小至多 $\lambda$，可在 $M$ 中同时用 $l_m$ 的有界表示取原函数与种子，再施 $l_m$ 并在所有 $Y$ 种子上求值。

由于 $\lambda_*,\alpha<\beta_m$，有 $q_m(g)=g$，所以**同一张** $g$ 亦在 $P$。现在可以在 $P$ 中取每个 $f(i)$ 的最小 $g$ 下标。因 $\operatorname{cf}^P\lambda_*=\omega$，该下标函数在一个 $D$ 大集上有界于某个 $\delta<\lambda_*$。把余处改为零，它在 $Y$ 内。故 $f$ 模 $D$ 等于 $\mathcal L_m$ 的一个代表。反向较小模型的代表都由 $q_m$ 固定，故属于 $P$。

像 [120 §1](120-first-high-disagreement.md) 一样，整个良序商被 $q_m$ 满映，故其序型严格小于 $\beta_m$。于是

$$
                 p_D^P(\alpha)=p_D^{\mathcal L_m}(\alpha)<\beta_m .
                                                                  \tag{3}
$$

两边还都固定 $\beta_m$。它在 $\mathcal L_m$ 正则，且在 $P$ 中共尾度大于 $\lambda_*$，否则由 $|\lambda_*|^M=\lambda$ 会有 $\operatorname{cf}^M\beta_m\le\lambda$，违反 106。故两张小超幂图在此连续。结合第 1 节对每个 $\alpha<\beta_\infty$ 取适当的 $m$，即得 (1) 首式。

## 3. 共尾度正好提供差异

由 121 第 3 节，$\mathcal L_0$ 含有 $\omega$ 长的 $(\eta_m)$ 列，且它共尾于 $\beta_\infty$。所以 $p_D^{\mathcal L_0}$ 在这里连续，(3) 给出 (1) 末式。

在 $P$ 侧，$R^P|\lambda$ 是共尾于 $\beta_\infty$ 的严格递增序列，且 $\lambda$ 正则。因此 $p_D^P$ 在 $\beta_\infty$ 处连续当且仅当它在 $\lambda$ 处连续。具体地，对 $f=R^P|\lambda$，$p_D^P(f)$ 在 $p_D^P(\lambda)$ 上严格递增并共尾到 $p_D^P(\beta_\infty)$。若 $p_D^P[\lambda]$ 有界，则其像全部被某个额外下标处的值界住。若无界，则这些值本身已共尾。又 (3) 给 $\sup p_D^P[\beta_\infty]=\beta_\infty$，得到 (2)。

$P$ 内 $\lambda$ 上的正规测度可由 $k$ 在 $\lambda$ 导出，使用其低图 $k|Y\in X_*$，测度本身属于 $Y$。它的超幂逐点固定 $\lambda$ 以下的序数且移动 $\lambda$，故满足 (2) 的右侧。

## 4. 同一界处的小共尾度

还有一个不用指定测度的版本。若 $\alpha<\beta_\infty$，则

$$
   \operatorname{cf}^{\mathcal L_0}\alpha\le\lambda_*
       \ \Longleftrightarrow\ \operatorname{cf}^P\alpha\le\lambda_* ,
$$

并且此时两边的共尾度相等。取 $m$ 使 $\alpha<\beta_m$，则 $q_m$ 的初等性直接给出 $\mathcal L_m$ 与 $P$ 的共尾度相同。相邻的 $\mathcal L_j\subseteq\mathcal L_{j+1}$ 间，若较大者有长度至多 $\lambda_*$ 的共尾列，用第 1 节的覆盖在较小者取同样长度界的共尾集。若较小者的共尾度至多 $\lambda_*$，则除平凡情形外它是正则基数，严格小于 $\lambda_*$，因为 $\lambda_*$ 在该模型中奇异。它在 $Y$ 内的正则性保持，故较大者中共尾度相同。反复应用即得断言。

在 $\beta_\infty$ 处两个共尾度分别为 $\omega$ 与 $\lambda$。故该序数也正好是小共尾度首次出现上述差异的地方。没有说全部大共尾度在此以前也相同，$\beta_0$ 就已经给出大共尾度的差异。
