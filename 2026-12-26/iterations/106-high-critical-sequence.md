# 高因子的第二条临界点列

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [102](102-high-factor-prefix.md)、[103](103-high-ordinal-equalizer.md)，置

$$
             \beta_m=\operatorname{crit}q_m,\qquad
                   \delta_m=\operatorname{crit}d_m .
$$

这里 $q_m:\mathcal L_m\to P$，$d_m$ 只在序数上取临界点。两者的临界点均在 $(\nu,\Theta)$ 内。记 $q^k$ 为从 $k$ 开始在 $P$ 上作 55 的高因子，$\beta_*=\operatorname{crit}q^k$，而 $D=(B^k)^{-1}s$ 由 103 给出，$\delta_*=\operatorname{crit}D$。

**定理。** 有

$$
  \begin{gathered}
        \beta_m=\operatorname{crit}E_m,\qquad
        \beta_m<\beta_{m+1},\qquad
                 J_j(\beta_m)=\begin{cases}
                       \beta_{m+1}& j\le m,\\
                       \beta_m& j>m ,
                            \end{cases}\\
        l_{m+1}(\beta_m)=I_{m+1}(\beta_m)=\beta_m,\qquad
                 I_m(\beta_m)=\beta_*,                            \tag{1}\\
            \beta_m\le U_m(\delta_m),\qquad
            \beta_m\le l_m(\delta_m)<I_m(\delta_m)=\delta_* .
  \end{gathered}
$$

于是 $\sup_m\beta_m\le\delta_*<\Theta$。每个 $\beta_m$ 在 $\mathcal A_m$ 和 $\mathcal L_m$ 中正则，在 $M$ 中共尾度大于 $\lambda$。本稿没有从中推出它在 $M$ 中正则。

## 1. 两种高临界点不能脱离

由 102 式 (2) 在序数上，

$$
              q_m=q_{m+1}E_m,\qquad
      \beta_m=\min(\beta_{m+1},\operatorname{crit}E_m).
                                                                    \tag{2}
$$

$\widehat I_m:N_m\to G$ 把 $q_m$ 的序数图送到 $q^k$ 的序数图，把 $d_m$ 送到 $D$。这些图在各自起始模型中只需起始见证即可定义。于是

$$
            I_m(\beta_m)=\beta_*,\qquad I_m(\delta_m)=\delta_* .
$$

由 $I_m=q_m l_m=l_m d_m$，有

$$
                    \beta_m\le l_m(\delta_m)< I_m(\delta_m)
                                          =\delta_* .              \tag{3}
$$

因右端的严格不等式说明 $q_m$ 移动了 $l_m(\delta_m)$。

若某个 $\beta_m=\beta_{m+1}$，则此后全部相等。确实扩张一步 $\widehat J_m:N_m\to N_{m+1}$ 把这对临界点送到下一对，由起始测度的定义及下一步的内部模型计算。也可在 $\widehat I_{m+1}$ 的序数上用 $I_{m+1}J_m=I_m$，得 $J_m(\beta_m)=\beta_{m+1}$，再用后续移位固定这个固定点。

然而 $D=\lim_j q_j$ 在序数上逐点最终常值，故若 $\beta_j$ 最终为同一个 $\beta_m$，则 $\delta_*=\beta_m$。这与 (3) 矛盾。所以 $\beta_m<\beta_{m+1}$，由 (2) 有 $\operatorname{crit} E_m=\beta_m$。同一极限证明 $\sup_m\beta_m\le\delta_*$。

## 2. 在后一段的极限中不动

取 $\eta$ 满足 $\beta_m<\eta<\Theta$，用 102 式 (1) 的

$$
               l_{m+1}(E_m|\eta)=E_m|l_{m+1}(\eta).
$$

左右首个移动点相同，因此 $l_{m+1}(\beta_m)=\beta_m$。$q_{m+1}$ 固定 $\beta_m$ 是严格递增已经给出的结论。于是 $I_{m+1}(\beta_m)=\beta_m$，由 [14 式 (2)](14-shifted-nonreflection.md) 得所有 $j>m$ 的 $J_j$ 固定它。对 $j\le m$，有

$$
            I_{m+1}J_j(\beta_m)=J_j I_m(\beta_m)
                             =J_j(\beta_*)=\beta_* ,
$$

前式用 $J_j\cdot J_m=J_{m+1}$ 及尾部迭代在各扩张模型的一致性，亦见 [极限模型 26 式 (3)](../limit-models/26-different-grounds.md) 的证明。末式因为 $\beta_*=I_0(\beta_0)$。故 $J_j(\beta_m)=\beta_{m+1}$。也可直接使用 [主 26](../main/26-independent-roots.md) 的 $h_j$，它使 $J_m$ 的起始图送到 $J_{m+1}$。最后，103 式 (4) 给 $J_m(\delta_m)>U_m(\delta_m)$，故 $E_m$ 移动 $U_m(\delta_m)$，得到 (1) 剩余的不等式。

对每个 $m$，$\beta_m$ 是两个初等映射的临界点，因此在各自源模型里正则。由 [64 §2](64-intersection-cover.md) 的覆盖，$M$ 中每个长度为 $\lambda$ 的 $\mathcal L_m$ 成员列都由 $\mathcal L_m$ 中一个大小至多 $\lambda_*$ 的集合覆盖。这里从 $J_m$ 出发作同一计算，目标就是 $\mathcal L_m$。因为 $\beta_m>\nu$，这排除了 $M$ 中的 $\lambda$ 长共尾列。

## 3. 两个可能的间隙

还有

$$
   \beta_m<E_m(\beta_m)\le\beta_{m+1},\qquad
   \beta_m\le U_m(\beta_m)\le\beta_{m+1}.                          \tag{4}
$$

它们来自 $E_m U_m(\beta_m)=J_m(\beta_m)=\beta_{m+1}$。并且

$$
     U_m(\beta_m)=\beta_m\iff E_m(\beta_m)=\beta_{m+1}
                 \quad\Longrightarrow\quad\delta_m=\beta_m.
                                                                    \tag{5}
$$

确实第一种情形下每个 $\xi<\beta_m$ 的 $U_m$ 像仍在 $\beta_m$ 以下，而 $U_m(\beta_m)$ 是 $E_m$ 的首个移动点。

如果 $\delta_m>\beta_m$，就必须有 $U_m(\beta_m)=\beta_{m+1}$ 且 $E_m$ 固定 $\beta_{m+1}$，因为 $J_m$ 与 $U_m$ 在 $\beta_m$ 处相同。由 (1) 只知 $E_m$ 和 $q_m$ 的首个移动点相同，并不能立刻推出 (5) 左端。$\delta_m$ 与 $\beta_m$ 的大小关系独立于 $m$，因 $\widehat I_m$ 同时把两者送到 $\delta_*$ 与 $\beta_*$。
