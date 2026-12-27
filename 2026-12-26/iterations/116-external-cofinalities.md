# 外宇宙里的同一序数积和一个共尾度限制

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [114](114-regular-products.md)、[115](115-one-fine-ultrapower.md)。仍用 $R$ 表示 $M$ 中的正则基数表。这里的大小、共尾度特意标记计算模型。

## 1. 外部短序列

若 $\alpha<\Theta$，$Z\in M$ 在 $M$ 中大小至多 $\lambda$，则

$$
                      ({}^Z\alpha)^V=({}^Z\alpha)^M.              \tag{1}
$$

取 $M$ 中从 $X$ 到 $\alpha$ 的满射，对任一外部函数在 $V$ 中选择一列原像。由 $Z$ 的枚举，整列只用一个 $X$ 码。故 $M$ 中有原函数。空域或空目标另行平凡处理。特别 $R$ 表中低于 $\Theta$ 的每个数在 $V$ 中也有严格大于 $\lambda$ 的共尾度，但它在 $V$ 中未必是基数。

设 $D\in V_\lambda$ 是小域上的可数完备超滤子，$p:M\to T$ 为内部传递超幂，$p^V:V\to T^V$ 为外部传递超幂。低域及幂集相同，完备性检验也相同。由 (1) 在每个 $\alpha<\Theta$ 上两个序数商完全一致，故

$$
                       p^V|\Theta=p|\Theta .                     \tag{2}
$$

$T$ 与 $T^V$ 的 $\lambda$ 层底集也同一。事实上 $p^V(\lambda)=\lambda$，可取任意充分大的 $\kappa_n$，低于它的函数及值域的有界幂都小于它，故 $p^V(\kappa_n)=\kappa_n$，再用可数连续性。对 $X$ 值函数，任意外部代表仍可用 $X$ 平坦编码，低层整个传递商和关系相同。因此 $T=L(X^T)=(L(V_{\lambda+1}))^{T^V}$。这里 (2) 的证明不需要选一张覆盖所有 $\alpha$ 个商元素的代表表。

## 2. 外部正则基数的积

记 $c_i=\operatorname{cf}^V(r_i)$，$i<\lambda$。整列在 $M$，因为有界于 $R(\lambda)<\Theta$，可用 (1)。不声称 $M$ 能把这列认作外部共尾度表。

对 $\xi<\lambda$ 定义 $\zeta(\xi)$ 使

$$
              \operatorname{cf}^M a_\xi=r_{\zeta(\xi)} ,
                  \qquad\zeta(\xi)\le\xi .
$$

取 114 的 $\rho,D_\xi$。则在外部 ZFC 中

$$
     c_{\zeta(\xi)}
          =\operatorname{cf}^V\left(\prod_{i<\rho} c_i/D_\xi\right).
                                                                  \tag{3}
$$

这里取序数积线序的共尾度。由 114 和 (1)，对 $r_i$ 作积给出相同的 $d_\xi$，它在 $M$ 有一条序型 $r_{\zeta(\xi)}$ 的严格递增共尾列，故在 $V$ 中共尾度为左端。另一方面在 $V$ 中对各个 $r_i$ 同时取严格递增共尾函数 $c_i\to r_i$。这把右侧的积保序共尾地映到 $r_i$ 的积，得 (3)。

特别对 $\xi=\theta$ 取 $\rho=\kappa$，则至少有以下一项。
* 对 $D_\theta$ 几乎处处的 $i$，有 $c_i=c_\zeta$。
* 对 $D_\theta$ 几乎处处的 $i$，有 $c_i<c_\zeta$。

若均不成立，几乎处处 $c_i>c_\zeta$。在 $V$ 中对一条长度 $c_\zeta$ 的共尾列同时选取代表，在这些因子上逐项取严格上界就与 (3) 矛盾。第一种情形下因 $\kappa<c_\zeta$，常值函数已在该积中共尾。第二种情形下各 $c_i$ 仍可在一个大集上被某个严格小于 $c_\zeta$ 的共同基数界压住，因 $\kappa<c_\zeta$ 且 $c_\zeta$ 正则。

若在外宇宙中 $\xi\mapsto c_\xi$ 在 $\kappa$ 上严格递增，则第二种情形必须成立，且 $\zeta\ge\kappa$，故 $\theta>\kappa$。但例如 $2^\lambda=\lambda^+$ 时所有 $c_i$ 都是 $\lambda^+$，上述计算不产生矛盾。关键区别是外部用于 (3) 的共尾列代表表不一定属于 $M$，内外单个代表相同不能消除 114 第 3 节的选择障碍。
