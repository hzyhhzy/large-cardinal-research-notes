# 以左除给出的奇数元投影

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [23](23-iterated-root-support.md) 和 [24](24-ternary-projection.md)。设 $m\ge2$，$r=2m-1$，$\mu=\mu_J$。对 $r$ 个低图按输入顺序取

$$
 \begin{aligned}
     L&=t_0\circ\cdots\circ t_{m-2},\\
     R&=t_m\circ\cdots\circ t_{2m-2},\\
     F_m(\bar t)&=(R^+)^{-1}\big(L^+(t_{m-1})\big).
 \end{aligned}
 \tag{1}
$$

若无合格低图及唯一解，取默认值。$m=2$ 就是 24 的三元公式。

**结论。** $(F_m)_*(\mu^{\otimes r})=\mu$，且几乎处处输出临界点严格超过所有输入的临界点。

## 1. 种子核验

在 $J^{\circ r}$ 上用标准种子组 $t_j=J_{j+1,r}(a_j)$，其中 $a_j=J_j|V_\lambda$。以下计算可以对 $H$ 上的提升作应用，再取低图。记

$$
         T_j^{(s)}=J_{j+1,s}\cdot J_j \quad(0\le j<s).
$$

有

$$
      T_p^{(s)}\circ\cdots\circ T_{s-1}^{(s)}=J_{p,s}.
      \tag{2}
$$

对 $s-p$ 归纳，将 $J_{s-1}$ 从每个较早项的外层提出，末项 $T_{s-1}^{(s)}=J_{s-1}$ 正好把应用还原成普通复合。

在标准种子上，(2) 给出 (1) 中 $R=J_{m,r}|V_\lambda$。在其余各项中，$J_{m,r}$ 都是共同的外层应用，故 (1) 的逆读可直接消去。此外

$$
      T_0^{(m)}\circ\cdots\circ T_{m-2}^{(m)}
          =J_{m-1}\cdot J^{\circ(m-1)} .
$$

所以令

$$
    u=J_{m-1}\cdot J^{\circ(m-1)},\qquad
    h=u\circ J^{\circ(m-1)},
$$

即有 $J^{\circ r}(F_m)(\bar t)=u(a_{m-1})=h(a_0)$。利用 $J_b\circ J^{\circ s}=J^{\circ(s+1)}$ 对 $b\le s$ 成立，得

$$
  h\circ J
    =u\circ J_{m-1}\circ J^{\circ(m-1)}
    =J_{m-1}\circ J^{\circ(2m-2)}
    =J^{\circ r}.
$$

这就证明了推前等式，不需额外的 HOD 假设。

## 2. 首次极限的读法

令 $E<T$ 是满足 $\max E<\min T$ 的两个指标集，$|E|=m$，$|T|=m-1$。按递增顺序对相应 $x_i$ 使用 (1)。由 [20 §2](20-rk-root-correspondence.md) 及有限删项的平移，输出是某个 $w_{E,T}\in O_{E\cup T}$ 的低图，且

$$
       w_{E,T}\cdot w_{E,T}=k,\qquad
       g_T\cdot w_{E,T}=z_E,\qquad
       g_T(\operatorname{crit}(w_{E,T}))=\rho_E .
$$

记 $b=\max T$。有

$$
   g_T(\kappa_b)=\lambda_{m-2}<\rho_E
            <\rho_{T\cup\{b+1\}}=g_T(\kappa_{b+1})
$$

其中严格上界由 23 的字典序得出。故 $\operatorname{crit}(w_{E,T})\in(\kappa_b,\kappa_{b+1})$。对最初 $r$ 项用 $I_r$ 逆读，就得到第 1 节标准种子上的严格临界点比较，由 Łoś 得几乎处处成立。

对 $w_{E,T}\in D_A$ 至少有 $E\subseteq A$，因为 $z_E\in D_{A\cup T}$，再用 23。另对 $T$ 固定而 $E$ 不同，临界点互异。这里没有用不同 $T$ 给出不同图的假设。
