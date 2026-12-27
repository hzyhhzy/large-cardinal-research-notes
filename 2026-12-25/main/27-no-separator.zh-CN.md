# 27　哪些东西能跟着极限图走

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

> 后续进展见[最短反证](../obstructions/06-absorption-no.zh-CN.md)和[总表](Early-guide.zh-CN.md)。第二层末图及依赖它的加强均已被排除。本文保留原始推导，独立引理须按其实际前提使用。

本篇用[第 26 篇](26-higher-motion.zh-CN.md)的极限规则。先给出更广的适用范围，再导出两项不可能性。除最后一节关于移动某个序数的判断外，只需 $A_{\rm var}(d)$，无须测度在全部序数上的良基性。

## 1　支持有界的结构

在一次充分高的挑战中，取给定的全重排作用 $J$。称 $x$ 有界支持，若有某个 $b<d$，每个仅改动 $[b,c)$ 内下标的重排均固定 $x$，这里 $c$ 可为任意小于 $d$ 的序数。

令 $f_b$ 在 $b$ 以下恒等，其余处等于 $f$。第 26 篇的闭包点论证适用于每个有界支持的 $x$，所以 $J_{f_b}(x)$ 随 $b$ 最终恒定。如果某集合结构 $\mathcal N$ 由全体 $J_f$ 保持，且其每个元素都有界支持，则

$$
x\longmapsto\overline J_f(x)
$$

给出 $\mathcal N$ 的初等自嵌入。证明只需为公式中的有限个参数同时取稳定点。其复合等式和最终相同的改动给出同一张图也按第 26 篇验证。

下列参数有界支持。

* $V_d$ 的元素，任意高处的序数，及任意指定序数上的可数完备超滤。见[第 25 篇](25-tail-fixed.zh-CN.md)。
* 任意固定有限元组的这类参数。若给定一个被全部原图保持的函数，输入有界支持，则输出也有界支持。
* 例如，任意给定集合 $Y$ 若有满射 $p:\theta\times V_d\to Y$，把 $p,\theta,Y$ 在高处点名后，每个 $y\in Y$ 就都有界支持。这里只需对每个 $y$ 分别用一个原像。

如果 $x\subseteq V_d$ 有界支持，则 $\overline J_f(x)=x$，因为每个 $V_b$ 中的成员关系最终都不变。若 $Y$ 传递且每个元素有界支持，极限图在 $Y$ 上保持成员关系的正反判断，但它不一定在 $Y$ 上为恒等。不能由逐点固定 $x$ 的成员便断言像中没有多出的元素。

## 2　不能统一区分测度

固定一个旧挑战，令 $\mathcal M$ 为[第 24 篇](24-many-measures.zh-CN.md)使用的全部可用测度。任意给定一个定义域为若干个序数、$V_d$ 元素和 $\mathcal M$ 元素的有限元组的函数 $F$，要求其输出都是 $V_d$ 的子集。定义域只须为集合，可以取上述乘积的子集。

把 $F,\mathcal M$ 和旧挑战全部点名。在更高处取得 $U\in\mathcal M$ 及一条作用。对 $f(i)=i+1$，令 $W=\overline J_f(U)$。由第 25 篇，此值存在。由于 $J_{f_b}$ 移动 $U$ 几乎所有点，故 $W\ne U$。它仍在 $\mathcal M$ 中。

对每个 $X\in\operatorname{ran}(F)$，$X$ 都有界支持，因而 $J_{f_b}(X)$ 最终为 $X$。故

$$
X\in U\quad\Longleftrightarrow\quad X\in W
\qquad\text{对所有 }X\in\operatorname{ran}(F)\cap\mathcal P(d).
$$

这是同一对测度在整个值域上同时一致。每个 $X$ 可以用不同的稳定点。

特别地，**不存在**函数 $F$ 给每对不同的 $U,V\in\mathcal M$ 指定一个 $X\in U\mathbin{\triangle}V$。否则上式对 $F(U,W)$ 给出矛盾。这个结论也排除了任何由序数乘以 $V_d$ 编号、可以区分 $\mathcal M$ 全部成员的测试族。

## 3　扩大移动序数的下界

另假设 $A_{\rm var}^{\rm wf}(d)$。对任意能单射进入 $\mathcal P(V_d)$ 的序数 $\zeta$，把一张单射 $a:\zeta\to\mathcal P(V_d)$ 和 $\zeta$ 在第 26 篇的挑战里点名。对于每个 $\xi<\zeta$，

$$
a(\overline J_f(\xi))=\overline J_f(a(\xi))=a(\xi).
$$

故 $\overline J_f$ 在 $\zeta$ 以下逐点恒等。取 $f(i)=i+1$，它又移动小于 $\Lambda_d$ 的某个序数。由 Hartogs 数的定义得到

$$
\boxed{\Lambda_d\ \ge\ \operatorname{Hartogs}(\mathcal P(V_d)).}
$$

因此预先指定再长的一个低处集合的良序列表，都无法穷尽这个区间的全部临界点。这里的量词是对每个给定列表重做一次挑战，未宣布有一张图的临界点不小于这个 Hartogs 数。
