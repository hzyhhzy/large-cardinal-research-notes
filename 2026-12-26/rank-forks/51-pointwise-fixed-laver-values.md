# 51　要求预测图逐项固定较早的值

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

续 [50](50-two-laver-functions.md)。本篇更改其中“预测”的条件，因此不默认原来任意选取的 $f,g$ 已有新性质。

## 1　附加条件

在 50 的递归第 $a$ 步，要求候选真图 $d$ 还满足

$$
                 \forall v<a\quad
                      d(F(v))=F(v),\quad d(G(v))=G(v).           \tag{1}
$$

可同样加入一张附表 $M$ 的逐项固定。其第 $v$ 项允许由 $v$ 和此前已决定的表段按任一预定的 OD 规则算出，也可使用刚选定的 $F(v),G(v)$。只要求算 $F(a),G(a)$ 时使用 $M|a$。例如可记录早期各项的定义码、与已有图有关的集合族或其序数界。

50 的论证不变。最后真图 $p$ 同时固定整张 $F,G,M$ 且 $\operatorname{crit}p=c$，便自动逐项固定所有 $v<c$ 的对应值。因此仍有同一对函数 $f=F|c,g=G|c$ 预测所有 OD 目标对 $Z,z$，其中 $z\in V_\delta$。称满足 (1)、固定所有规定附表早期项且临界点为 $c$ 的真图为候选图。只在共同的足够高处考虑它们。

## 2　固定对象恰是值域

对任何 OD 集合 $Z$，以下条件等价。

1. $Z\in\operatorname{ran} f$。
2. 所有充分高的候选图都固定 $Z$。
3. 对所有充分高的候选图 $d$，$Z\in\operatorname{ran}d$。

前两次蕴含是 (1) 和固定的定义。若 $Z\in\operatorname{ran}d$，写 $Z=d(Y)$。选 $d$ 使 $d(f)(c)=Z$，由初等性 $Y\in\operatorname{ran}f$。于是 $d(Y)=Y$，即 $Z=Y\in\operatorname{ran}f$。这里 (3) 保证能同时要求取得这种 $d$。反过来，只要 $Z$ 不在值域，所有读出它的 $d$ 都省略 $Z$。

特别地，$\operatorname{ran} f$ 包含每个 OD 的 $V_c$ 元素、每项 $M(v)$、全部指定的序数常元，且包含 $f$ 各个早期初段 $f|v$，$v<c$。它还包含 $g|v$。对初段，直接用 (1) 和 $d$ 逐点固定 $v$。它不含 $c$ 或 $[c,\delta)$ 中任何序数。

上述固定对象闭包还适用于固定集合结构中从固定参数唯一可定义的对象，只要所用结构也逐个被候选图固定。这里不能无条件换成在全宇宙中使用参数的定义，因为候选图的域是秩段。

## 3　各纤维可保持任意低标签

固定 $Z\in\operatorname{ran} f$，令 $S_Z=\{v<c:f(v)=Z\}$。对每个 OD 的 $z\in V_\delta$，都可同时有任意高候选图 $d$ 使

$$
                         S_Z\in U_d,\qquad d(g)(c)=z.            \tag{2}
$$

用 $d(Z)=Z$ 即得。$U_d$ 是正规、非主、$V_c$ 完备超滤，特别每个 $S_Z$ 都在 $c$ 上平稳。并且有 $c$ 个互异的这样的 $Z$，由 $Z=\xi<c$ 即够。故这是一族按 $c$ 编号、两两不交、每一项都承载全部低标签的平稳集。

若 $A\subseteq V_c$ 是任意 OD 子集，在 (2) 取 $z=A$，则

$$
               \{v<c:g(v)=A\cap V_v\}\in U_d
$$

因为 $d(A)\cap V_c=A$。同样取 $z$ 为更一般的一张 OD 表，其在 $c$ 处可由对应早期限制取像恢复，也给出相应的大集。一般的 $z\in V_\delta$ 仅保证 (2) 本身。

同一 $U_d$ 最多给出一对 $Z\in\operatorname{ran}f$ 和 $z\subseteq V_{c+1}$。对于前者用互不相交的 $S_Z$，后者用 50 (3)。据此有从一族正规 $V_c$ 完备超滤到下列乘积的满射

$$
             \operatorname{ran} f
                \ \times\ (\mathcal P(V_{c+1})\cap\mathrm{OD}).
$$

若按 [43](43-low-filter-extension.md) 对这些测度良序，还能按最早出现取得单射，但不保证为 OD。

## 4　一个共同的奇异界

置 $\tau=\sup(\operatorname{ran} f\cap\mathrm{Ord})$。该集合包含 $\delta$，对后继封闭，故 $\tau>\delta$。则

$$
                              \operatorname{cf}\tau=c.           \tag{3}
$$

确实，由表本身 $\operatorname{cf}\tau\le c$。若严格小于 $c$，对一条短共尾列的各项按 $f$ 的最早位置取更高值，得到一条长 $<c$ 的共尾列，所有值都在 $\operatorname{ran}f$ 中。候选图逐点固定它，故固定 $\tau$，违反第 2 节，因为 $\tau$ 是序数且不属于该值域。

对任意候选图 $d$，有

$$
           \sup d[\tau]=\tau,\qquad d(\tau)>\tau.
$$

第一式用共同的共尾固定点。第二式用 (3)，因为 $d$ 不固定 $c$，又 $\tau$ 的共尾性在足够高的域内正确。并且 $d(\tau)$ 无界于全部序数。给定任意序数 $\alpha$，取 $d(f)(c)=\alpha$，由 $\alpha\in d(\operatorname{ran} f\cap\mathrm{Ord})$ 可知 $\alpha<d(\tau)$。可以保持任意指定的 OD 低标签 $z$ 不变。

这种大幅移动在 $\tau$ 处与逐项固定相容。它不要求 $d$ 连续于共尾数为自身临界点的序数。
