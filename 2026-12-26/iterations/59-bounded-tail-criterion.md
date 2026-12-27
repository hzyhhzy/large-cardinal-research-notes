# 无限尾判据等于有界种子集中

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿把 [50](50-complete-seeds.md)、[51](51-all-infinite-subextensions.md)、[52](52-internal-seed-sets.md) 和 [58](58-exact-bounded-intersection.md) 合并。关键的小集集中、乘积和 [极限模型 14](../limit-models/14-prikry-commutation.md) 的用法来自 adcompact 的 ad 54。下文给出只用 I1 低图的版本及其应用。

用 $Y=V_{\lambda_*}^P$，$P=L(X_*)$，$X_*=V_{\lambda_*+1}^P$。在 $P,G$ 中 $\lambda$ 是不可达基数，$M$ 中 $\vec\kappa$ 共尾于 $\lambda$。函数码在适当低图下的像都按自然延拓计算。

## 1. 任意低图的尾检验

取 $g\in X_*$ 使 $g^+:X_*\to X_*$ 初等，也可取恒等。对 $b\in X_*$，

$$
 \begin{aligned}
     &(\forall^\infty i)\ b\in\operatorname{ran}(g^+(x_i)^+|X_*)\\
 \iff\ &\exists\delta<\lambda\ \exists f:\delta\to X_*\ (f\in P)\
                     \exists\xi<g(\delta)\quad b=g^+(f)(\xi).
 \end{aligned}                                                    \tag{1}
$$

右侧 $f$ 为关系平坦码。若有 $H_*$ 上的真提升，则右侧就是 $g$ 在 $X_*$ 上以 $b$ 导出的超滤子集中于某个 $P$ 大小严格小于 $\lambda$ 的集合。与 (1) 的等价本身不需要这样的提升。

向上，$f$ 的码在每个充分晚的 $x_i^+$ 值域，因此 $g^+(f)$ 的码在相应 $g^+(x_i)^+$ 值域。又 $\operatorname{crit}(g^+(x_i))=g(\kappa_i)> \xi$ 对充分晚的 $i$ 成立。故代入 $\xi$ 后得左边。

向下，令 $Z_n=V_{\lambda_n+1}^P$，$b_n=b\cap V_{g(\lambda_n)}^P$。在 $G$ 中作

$$
       U_n=\{D\subseteq Z_n:b_n\in g(D)\}.
$$

这些都是可数完备超滤子，整列在 $G$ 中。理由是每个 $Z_n$ 的幂集及相应的可数列在 $Y$ 内，$g$ 在这里有给定的低图作用，全部参数都在 $G$。$g(\lambda_n)$ 在每个 $g^+(x_i)$ 值域内，因为 $\lambda_n$ 在每个 $x_i$ 值域。因此 (1) 左边给出

$$
                 (\forall^\infty i)\quad
                        Z_n\cap\operatorname{ran}x_i^+\in U_n .
$$

这里取像后对应的截集含 $b_n$，因为 $b$ 和截段高度都在同一初等值域内。该计算在 $Y$ 的有界部分即可作出，对秩小于 $\lambda_n+1$ 的输出，原像也在该秩段内。

故在 $G$ 中对 Prikry 测度 $Q$ 几乎所有 $x$，$Z_n\cap\operatorname{ran}x^+\in U_n$，见 [03](03-prikry-presentation.md)。在 $Q$ 的扩张超幂 $q:G\to G_1$ 中，以测度种子 $k|Y$ 检验，得

$$
                    q[Z_n]\in q(U_n)
$$

因为种子的自然延拓值域恰是 $q[X_*]$。由 ad 14，$U_n$ 对 $M$ 可数完备。

在 $M$ 中选满射 $c:\lambda\to Z_n$。由 [极限模型 12](../limit-models/12-limit-cover.md) 取一列 $G$ 函数 $c_j$ 逐点最终等于 $c$。于是

$$
                     Z_n=\bigcup_{j,i<\omega}c_j[\kappa_i].
$$

这些集合逐个在 $G$ 中且大小小于 $\lambda$，补集不可能全在 $U_n$。因而在 $G$ 中可同时选 $E_n\in U_n$，每个大小小于 $\lambda$。这一步只需在 $G$ 中选可数多项，因为整列 $U_n$ 在该处。

在 $G$ 中，全部 $\prod_n E_n$ 有大小 $<\lambda$，因为 $\lambda$ 不可达。每个选取列是 $Y$ 中对象的一列，合为一个 $X_*$ 码；$\vec E$ 也是。对全部这类选取列各自取并，用 $\delta<\lambda$ 枚举所得集合，枚举 $f$ 同样可用一个 $X_*$ 码表示。因而这些参数在 $P$ 中，且 $X_*$ 上的一阶陈述“每个选取列之并都被 $f$ 枚举”成立。施 $g^+$，注意 $b_n\in g(E_n)$，而 $g(\lambda_n)$ 共尾于 $\lambda_*$。所以 $b=\bigcup_n b_n$ 被 $g^+(f)$ 枚举，得 (1)。

特别地，若 $g$ 固定 $\lambda$ 以下每个序数，则 (1) 的右侧就是 $b\in\operatorname{ran}g^+$。取 $g=k|Y$ 即有

$$
  \{b\in X_*:(\forall^\infty i)\ b\in\operatorname{ran}(k(x_i)^+)\}
                           =k[X_*].
$$

## 2. 极限交恰为有界参数生成的初等子结构

对任意无限 $A$，

$$
               K_\infty^A=R_A
                           =\bigcap_{i\in A}[v_i[X_*]]_Y .
                                                                    \tag{2}
$$

其中 $R_A\subseteq K_\infty^A$ 已由 [54](54-hull-and-local-roots.md) 证明，后一等式见 58。反向取 $b\in K_\infty^A$ 和 $i\in A$。取充分大的 $l$ 使 $i<a_l$，$b\in I_{a_l}[X]$，且 $b\in\operatorname{ran}(d_l^A)^+$。记 $g=g_{A\cap a_l}|Y$。由 [51 §1](51-all-infinite-subextensions.md) 的插空，对每个 $c\ge a_l$，

$$
                        b\in\operatorname{ran}(g^+(x_c))^+ .
$$

确实只需对最后一项插空，所有前面参数和 $b$ 不动。故由 (1)，$b\in R_{A\cap a_l}$。由于 $i$ 属于这个有限前缀，58 给出 $b\in [v_i[X_*]]_Y$。令 $i$ 遍历 $A$ 即得 (2)。

注意 $g$ 随 $l$ 改变。不能把 $K_\infty^A$ 直接当作一个固定 $g$ 的检验。另一个后果是，对余无限 $A$，都有 $X_*\cap C=R_A\prec X_*$。这是对 [44](44-pointwise-limit.md) 两个初等子结构之交的结论。
