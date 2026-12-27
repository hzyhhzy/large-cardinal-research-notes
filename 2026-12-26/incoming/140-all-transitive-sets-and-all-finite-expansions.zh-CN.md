# 140　传递集的所有有限关系扩张何时都有低临界点自图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在[138](138-two-exact-thresholds-in-one-transitive-model.zh-CN.md) 的同一个 W₀ 中，令 $X=V_{d+1}$，$K=\Theta(X)$。对传递集 M，要求 $d\in M$。

**定理。** 以下三项等价。

1. M 是 X 的部分满射像。
2. M 的每个有限关系扩张都有临界点严格低于 d 的初等自图。
3. M 的每个有限关系扩张都有一族共同临界点严格低于 d 的初等自图，且首跳在 d 内无界。对任意预先给定的 $Y\in U$，可让共同临界点及全部首跳落在 Y 中，令每张图固定 d 且其在 d 以下的不动点集属于 U。

第三项还可让首跳的每个低于 d 的导数都无界。若外层族在自己的某个首跳处反射为平稳集，则可要求首跳平稳。所有这些图都是 W₀ 内真正的集合图。

## 一　编号得到任意扩张上的图族

给定部分满射 $p:X\rightharpoonup M$。把 p 的域、等值关系、经 p 拉回的成员关系以及各额外关系都用有限标签编码为同一个 $D\subseteq X$。再加入所有满足 $p(x)=\alpha$ 的 $(x,\alpha)$，其中 $\alpha\le d$。因为 M 传递且含 d，这些位置确实都存在。d 自己作为元素属于 X。有限多个 X 元素可由一张带标签的 $V_d$ 子集编码。

由[133](133-a-transitive-model-for-arbitrary-predicates-one-rank-higher.zh-CN.md) 在 W₀ 的版本，取一族低图 u 使 $u^+:(X,\in,D)\prec(X,\in,D)$。令

$$
                          u_M(p(x))=p(u^+(x)).
$$

等值关系使图良定义。将任意公式用 p 的域和相应拉回关系解释，就得到所需扩张上的初等性。最后一项标记确保 $u_M(\alpha)=u(\alpha)$ 对 $\alpha<d$ 成立，且 $u_M(d)=d$。故临界点、首跳和所需支撑条件均保留。取整族的函数像即可，不需要从每个首跳处挑一张图。

## 二　反向只需一个有限关系扩张

若第一项不成立，则[139 第一节](139-one-size-dichotomy-for-all-sets-in-the-model.zh-CN.md) 给出 $p:M\rightharpoonup K$ 满射。取[137 第一节](137-a-stationary-obstruction-exactly-at-theta.zh-CN.md) 的不交平稳集 $S_\xi$ 及共尾列 $s_\alpha$。在 M 上加入如下有限多个关系。

* d 的单点标记，p 的域及其上由 p 拉回的序数比较。
* $\xi<d$ 且 $p(x)\in S_\xi$ 的二元关系。
* $p(x)$ 在这些平稳集的并中，$n<\omega$ 且 $p(y)=s_{p(x)}(n)$ 的三元关系。

任何保持这个扩张的初等图 j 都固定 d。在 d 以下，它按实际序数次序严格递增，且固定自然数。对 p 的商序诱导一张 $F:K\to K$ 严格增图。若 $c=\operatorname{crit}(j)<d$，取 F 的一个闭点 $\alpha\in S_c$。上面两个关系分别给出

$$
            F(\alpha)\in S_{j(c)},\qquad
                    s_{F(\alpha)}(n)=F(s_\alpha(n)).
$$

后一式与闭点条件使 $F(\alpha)=\alpha$，违背各块不交。故第二项不成立。

本篇的 M 只要求传递，没有预设它自己能构造有序对、计算真值或满足任何收集公理。所加的是实际有限元关系，不先把它们当作 M 内的集合。下一篇在秩 $d+2$ 的反例中消去这些额外关系，且不再提高秩。
