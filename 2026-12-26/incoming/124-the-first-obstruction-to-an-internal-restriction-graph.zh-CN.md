# 124　任一非平凡自图的限制图首次在何处离开整个低模型并

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 $\eta>0$，允许 $\eta=\infty$。按[121](121-exact-product-of-elementary-embedding-spaces.zh-CN.md) 写 $j:A_\eta^d\prec A_\eta^d$ 的两个分量为 $(u,f)$。

**定理。** 对每张非平凡 j，存在一个明确的 $B\in A_\eta^d$，使

$$
 \boxed{\quad
     X\in A_\eta^d,\ \operatorname{rank}(X)<B
                       \ \Longrightarrow\ j\restriction X\in A_\eta^d,
     \qquad j\restriction B\notin\mathfrak L_d .
      \quad}
\tag{1}
$$

若 $u\ne\mathrm{id}$，则 $B=d$。若 $u=\mathrm{id}$，令 $\kappa=C_i=\operatorname{crit}(j)$，则 $B=\kappa^*=C_{i+1}$。因此没有一张非平凡自图对其所在结构的所有集合都有内部限制图。这个结论与原来的 $V_d$ 上的情形不同。

## 一　低分量非平凡

对每个 $X\in V_d$，$u\restriction X$ 的秩低于 d，由 d 的封闭性即可。反向考虑

$$
                          F_u=\{\alpha<d:u(\alpha)=\alpha\}.
$$

它与每个实际 club 相交。给定 club E，可递归取 E 的严格递增列 $\alpha_n$，要求 $\alpha_{n+1}>u(\alpha_n)$，每次取最小合格点。其上确界低于 d，属于 E，且由 u 保持可数上确界而为不动点。

另一方面，令 $c=\operatorname{crit}(u)$。它是不可数正则基数。每个 club 的递增连续枚举在 c 处给出共尾度为 c 的点。任何这样的点都不被 u 固定，因为 u 移动 c，而 $V_d$ 对 d 以下的共尾度判断正确。故 $F_u$ 及其补集都平稳。

由[115 第四节](115-the-exact-height-for-every-length-and-a-weaker-hypothesis.zh-CN.md)，$F_u\notin A_1^d$，从而因秩低也不属于 $\mathfrak L_d$。若 $j\restriction d\in\mathfrak L_d$，在含它的一个低模型中取不动点集即得矛盾。甚至这一张图的序数不动点集已经越界。

## 二　只有高分量非平凡

由[122](122-first-nonunique-lift-and-the-whole-order-factor.zh-CN.md)，令 $\lambda=j(\kappa)>\kappa$，则 $\kappa^*$ 严格低于源高度。对 $A_{i+1}^d$ 中每个对象，j 只把表示它的长度 $\kappa$ 换成 $\lambda$，因为一切更低参数均已固定。故

$$
                       j\restriction A_{i+1}^d=P_{\kappa\lambda}
$$

是[123](123-canonical-maps-on-adjacent-intervals-and-their-local-graphs.zh-CN.md) 的规范图。该篇第二节正好给出 (1)。

在这种情况下，$j\restriction\kappa$ 乃至每个严格低于 $\kappa^*$ 的序数上的图都还在 $\mathfrak L_d$ 中。整个 $\kappa^*$ 上的图已共尾到 $\lambda^*$，所以离开每个低模型。两类障碍来自不同的集合，不宜只检验整图是否为类。
