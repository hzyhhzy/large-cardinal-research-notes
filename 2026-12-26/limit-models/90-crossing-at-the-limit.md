# 任何正高度分组模型与任意稀疏扩大底集只有旧的共同部分

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [76](76-block-model-order.md) 的分组 $\mathcal A$，记输出为 $\vec p$。令 $S\subseteq\omega$ 无限，$W_S$ 为 [迭代 09](../iterations/09-first-limit-enlargement.md) 从 $S$ 得到的扩大底集，$W=V_{\lambda_*}^P,\ X_*=(V_{\lambda_*+1})^P$。则

$$
 \boxed{\quad
       \delta_{\mathcal A}>0\quad\Longrightarrow\quad
           G[\vec p]\cap W_S=P[\vec p]\cap W_S=X_* .
       \quad}                                                     \tag{1}
$$

特别对 [89](89-approximating-the-limit.md) 的任何一套分组，均有 $B\cap W_A=X_*$。两边均严格大于 $X_*$。证明对任意无限 $S$ 同时有效，允许它避开全部因子位置。

## 1　交错的两个单点检验

写 $\lambda_m=k^{\circ m}(\lambda),\ W_m=V_{\lambda_m}^P$。置

$$
         \mathcal Y=\{z\in M:z\subseteq W,\
                              \forall m<\omega\ (z\cap W_m\in W)\}.
$$

这里 $W_S\subseteq\mathcal Y$。对 $z\in\mathcal Y$ 置

$$
         U(z)=\{h<\omega:\forall m\ge1\
                            z\cap W_m\in x_h[W]\}.
$$

特别，若 $z\in x_h^+[W_S]$，则 $h\in U(z)$，因为 $x_h(W_{m-1})=W_m$。于是 $z\in W_S$ 时 $S\subseteq^* U(z)$，见 [迭代 46 式 (5)](../iterations/46-pullback-bases.md)。

给定 $i\le h<s$，有

$$
         h\in U(z),\quad E_i^s(z)=J_s(z)
                    \quad\Longrightarrow\quad z\in I_s[X].        \tag{2}
$$

先取 $u=z\cap W_m$（$m\ge1$）。两图都保持 $W_m$，因为每个有限项都固定 $X_*,k|H_*$ 并固定 $\lambda$。故 $E_i^s(u)=J_s(u)$。取 $r>s$ 及 $b\in X$ 使 $u=I_r(b)$。有

$$
          E_i^sI_r=I_{r+1}E_i^s,\qquad J_sI_r=I_{r+1}J_s
                                      \quad\text{在 }X\text{ 上}.
$$

这是 [26 式 (3)](26-different-grounds.md)，用 $E_i^s\cdot J_r=J_{r+1}$ 对每个 $r\ge s$ 成立。于是 $E_i^s(b)=J_s(b)$，即 $b\in E_i^s[X]$。同时 $u\in x_h[W]$，故 $b\in E_h^r[X]$，用 [65 式 (2)](65-noncrossing-partitions.md)。由 [64 式 (1)](64-crossing-ranges.md) 含 $i=h$ 时的同下标版本，

$$
                b\in J_s^{\circ(r-s)}[X],\qquad u\in I_s[X].
$$

这个结论对全部 $m$ 成立，所得 $s$ 不变。因 $I_s(\kappa_{s+m})=\lambda_m$，取 $y=\{t\in V_\lambda:I_s(t)\in z\}$。那么 $y\cap V_{\kappa_{s+m}}$ 正是 $z\cap W_m$ 的原像，故 $I_s(y)=z$。此处 $y\in X$ 使用 $I_s|V_\lambda\in M$。这就证明 (2)。当 $s=i+1$ 时也给 [57 式 (2)](57-one-coordinate-test.md) 的另证。

## 2　覆盖全部充分晚的下标

设 $z\in G[\vec p]\cap\mathcal Y$。由 [76 式 (3)、(4)](76-block-model-order.md)，对每个充分晚的未使用位置 $h$，有 $J_h(z)=J_{h+1}(z)$。对每个充分晚的第 $n$ 组及其每个因子位置 $i\in F_n$，有

$$
                       E_i^{s_n}(z)=J_{s_n}(z).
$$

其中 $s_n-1=\max C_n$ 为该组的末位置。因 $\delta_{\mathcal A}>0$，每个充分晚的组都从某个因子位置起始。故对所有充分晚的 $h$，均有某个检验 $E_i^s(z)=J_s(z)$ 覆盖它，意为 $i\le h<s$。未使用位置取 $i=h,s=h+1$，其余位置取本组首因子即可。

由 (2) 得

$$
       z\in G[\vec p]\cap\mathcal Y,\quad z\notin X_*
                   \quad\Longrightarrow\quad |U(z)|<\omega .     \tag{3}
$$

于是得到 (1)，反向只用 $X_*\subseteq W_S\cap P$。相同证明适用于任何一族对给定点成立、且其区间 $[i,s)$ 覆盖一个尾段的检验。

对 89 的情形，$B\supsetneq X_*$ 由 [74 式 (2)](74-intercalated-limit.md)，$W_A\supsetneq X_*$ 由 iterate 09。因此 89 的同目标逐点逼近不能把 $W_A$ 中新增的成员取成某一分组模型里的值，即使允许逐成员改变分组。
