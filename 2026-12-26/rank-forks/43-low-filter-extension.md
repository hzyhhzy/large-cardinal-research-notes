# 43　低秩滤子的扩张与序数上超滤的同时良序

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

延续 [35 §3](35-simultaneous-promotion.md)、[41](41-small-trace-wellorders.md)。这里只用到 $c<\delta$ 及任意 $\xi<\delta$ 均可找到一个足够高的秩段自图 $d$，其临界点为 $c$ 且 $\xi<d(c)<\delta$。可取为原来的下图族 $\mathcal H_x$ 中成员。

以下 $V_c$ 完备指对任一下标集 $Z\in V_c$ 的交封闭。它不要求对整个 $V_c$ 作下标的交封闭。

## 1　低秩上的扩张

令 $Y\in V_\delta$，$E$ 为 $Y$ 上的 $V_c$ 完备真滤子。取 $d(c)$ 高于 $\mathcal P(Y)$ 的秩。则

$$
                 B_E=\bigcap_{A\in E}d(A)\in d(E),
$$

因为 $d(E)$ 是 $V_{d(c)}$ 完备的，而 $E\in V_{d(c)}$。令 $a\in B_E$，有

$$
                   U=\{A\subseteq Y:a\in d(A)\}
$$

为扩张 $E$ 的 $V_c$ 完备超滤。它也是良基的。只处理有界的序数幂时直接由 $f\mapsto d(f)(a)$ 得到。为处理所有序数幂，可按 [37 §1](37-local-wellfoundedness-test.md)，在 [27](27-unbounded-upper-fork.md) 定 $p,H$ 之前为全部 $Y\in V_\delta$ 上的滤子统一添加检验界。

尤其每个已给出的 $V_c$ 完备超滤都在同一个 $d$ 上有种子，无需为每个超滤另取下图。

## 2　全部超滤的良序

若 $Y=\alpha<\delta$ 是序数，则 $d(Y)$ 是序数，可以取 $a_E=\min B_E$。对两个不同超滤而言，两个种子集不交，故

$$
  \boxed{\text{任意 }\alpha<\delta\text{ 上的全部 }V_c
                   \text{ 完备超滤形成一个可良序的集合。}}
$$

良序长度不超过 $d(\alpha)<\delta$。该良序可从 $\alpha,c,d\restriction V_{\alpha+\omega}$ 定义，特别它属于 $V_\delta$。对 $\alpha=c$，这给出所有由临界点为 $c$ 的相关秩段图导出的正规测度族的良序，也包括不来自 [34](34-uniform-seed-prediction.md) 的其他图。若只假定普通 $c$ 完备性，不能在第 1 节将 $E$ 当作许可的下标集。

在 $\alpha=\delta$ 处仍可给出良序。固定一张临界点为 $c$ 的 $d\in\mathcal H_x$，令 $c_n=d^n(c)$，则 $c_n$ 共尾于 $\delta$。每个 $\delta$ 上的 $V_c$ 完备超滤由其在某个 $c_n$ 上的集中部分确定，因为它可数完备。对 $c_n$ 上的超滤使用 $d^{n+1}$ 及第 1 节的算法，依次按最小 $n$ 和对应的最小种子排序。这里 $d^{n+1}$ 是复合幂，不是应用幂。

固定一个到底集 $\delta$ 的单射，同样处理任意 $\alpha<\delta^+$。这些结论在较大的底集上不再给出秩严格小于 $\delta$ 的良序，也未声称存在一张同时处理所有 $\alpha<\delta^+$ 的良序表。

## 3　阻止误用的两个界

设 $Y\in V_\delta$，$\varphi:Y\to\chi$ 在某个序数 $\chi<\delta$ 中共尾。若 $\operatorname{cf}(\chi)$ 严格大于所有 $\Theta(Z)$，$Z\in V_c$，则由 $\{\varphi^{-1}[[\beta,\chi)):\beta<\chi\}$ 生成的滤子为 $V_c$ 完备。对任何 $Z$ 长的滤子成员族，逐项取包含的第一条尾的下标，再用共尾数界即可。此时第 1 节给出一个沿 $\varphi$ 投影共尾的良基超滤。

若 $\chi$ 只在 HOD 中正则，不能据此保证这一假设。即使有这一扩张，它也只对 $V_c$ 中的下标集完备。不能在一般长度大于等于 $c$ 的析取中选出一个超滤大项。第 2 节从最小种子取出的良序依赖 $d$，未给出 OD 的统一选择。
