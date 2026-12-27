# 151　全体良序函数商的每个秩层都有低码

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

只假设[150](150-many-lowenheim-skolem-heights-from-one-unbounded-family.zh-CN.md) 的 (P)、(F)。在 $V_L$ 中计算

$$
 \mathscr W=\{B:B\text{ 为 d 上超滤且 }{}^dd/B\text{ 良序}\},
 \qquad \mathscr W_\delta=\{B\in\mathscr W:\rho(B)=\delta\},
$$

其中 $\rho$ 为[原稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 的关系秩。记 $X=V_{d+1}$，$W_0=(\operatorname{HOD}_X)^{V_L}$，$W_*=(\operatorname{HOD}_{X\cup\mathscr W})^{V_L}$。下标均表示允许所列集合中的有限多个元素作定义参数，再取遗传闭包。

**定理。** 对每个非空 $\mathscr W_\delta$ 都有 $\alpha<d$，使

$$
               V_L\models V_\alpha\twoheadrightarrow^*\mathscr W_\delta.
\tag{1}
$$

整层有一张 $V_d$ 的子集作为编码。给定 $\delta$ 和该码，即可读出所有成员的一张低秩部分满射。特别地

$$
           \boxed{\qquad W_*=W_0,\qquad
                     \mathscr W\subseteq W_0,\qquad \mathscr W\in W_0 .\qquad}
\tag{2}
$$

这里不要求 B 是 d 完备的。对 d 完备成员还可同时取出逐个隔离的单一子集，见第三节。

## 一　把 (F) 转成固定整层的作用

对 (F) 的整族使用[144](144-a-short-outer-map-repairs-an-arbitrary-family.zh-CN.md)，共同固定 d 和 $\delta$，得一张有限复合 w，使每个

$$
                           q_t=p(w\cdot t)\qquad(t\in\mathcal F)
$$

都是 $V_L$ 的初等自图，固定 $d,\delta$。故每张 q 都保持 $\mathscr W_\delta$ 这个集合，也逐点固定其中每个 B。后一项由 63 的移动引理给出。

这些图的共同临界点为 $a=w(c)<d$，首跳为 $w(t(c))$，在 d 中无界。由 150 第一节，先取 $b\in S$ 超过 a，再取一个 q 使 $q(a)>b$。150 第二节可用于 $Y=\mathscr W_\delta$，得到 (1)，且可使 $\alpha<a$。这里依赖的是整族经过同一前缀处理。因此可在固定秩以后仍把首跳取到足够高。

## 二　把整层的编号连同全部判别资料压到 X

给定外部一张 $u:I\twoheadrightarrow\mathscr W_\delta$，其中 $I\subseteq V_\alpha,\alpha<d$。对所有 $i,j\in I$ 且 $u(i)\ne u(j)$，用 150 第三节同时命中

$$
                               u(i)\setminus u(j).
$$

这些差集非空。得到 $\nu<d$ 和部分函数 $v:V_\nu\rightharpoonup\mathcal P(d)$，使 v 的值区分同层中任意两张不同超滤。若只有一张，空图即可。

v 的定义域及全部点的成员关系可合成 X 中一个码。另保留

$$
                J=\{(i,z):i\in I,\ z\in\operatorname{dom}(v),\
                                                 v(z)\in u(i)\}.
$$

I 和 J 都在 $V_d$ 内，故可并入同一码。在秩 $\delta$ 的整层里，$u(i)$ 是唯一满足

$$
               \forall z\in\operatorname{dom}(v)\quad
                         \big(v(z)\in u(i)\iff(i,z)\in J\big)
$$

的超滤。这是使用全部判别集的统一复原，没有从某一序数可定义非空集合中选择一个序数可定义成员。

于是每个 B 可由 d、$\delta$ 和有限 X 参数定义，且它的全部成员均在 X。故 $B\in W_0$，并且 $\mathscr W$、$\rho$、各层及上述任意给定的 u 都在 $W_0$。这给出 (2)。在内模型中每个 $\mathscr W_\delta$ 仍可由低域编号。对全部层可以统一指定从 X 的子集满射到该层的图，只须把每张有效码连同输入一起使用。这里没有得到一张统一指定每层最低秩编号的选择函数。

## 三　d 完备时可以真正隔离

对每个 d 完备的 $B\in\mathscr W_\delta$，将 v 的全部值按是否属于 B 取本身或补集，再取交，得 $A_B$。这个交属于 B。理由是 d 中的各点按其对 v 值的成员型分块，所有非空块按首个序数良序，块数严格小于 d。否则低秩集合 $\mathcal P(\operatorname{dom}(v))$ 的子集可满射到 d，与封闭性冲突。由 d 完备性，恰有一个块属于 B，即所写交。

于是 $A_B\in B$ 且 $A_B$ 不属于同层任何不同的 C。不同的 d 完备 B 给出不交的非空块，所以在这层内用 $\min A_B$ 可同时区分全部 d 完备成员。它们可良序，大小小于 d。最后一个界用 (1) 与 d 的封闭性即可。这里 d 完备性的取交只涉及已经给出的低域检验表和由 d 上点型给出的良序块。

## 四　与原秩层论证的关系

本篇采用 [Goldberg 定理 5.14 及引理 5.15](https://arxiv.org/pdf/2006.01084#page=38) 中由固定作用控制大小的思路，第一步只用原稿 63 在局部关系上的移动引理，第二步所需的小子模型由 (F) 与短外图给出。没有调用文献定理中关于相依选择的前提。与[原稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 第一节相比，这里无需 p 直接作用于整张超滤，且列表判别适用于全部 $\mathscr W$。没有断言整个 $\mathscr W$ 或全部 d 完备超滤可同时良序。

## 五　每张 d 完备超滤都属于所处理的全集

不能在任意 ZF 模型里从可数完备直接跳到商良基。此处用 150 的小子结构给出额外证明。取 d 上 d 完备超滤 B。若 $({}^dd/B,<_{B})$ 不良序，就有非空函数族 R，每个 $f\in R$ 都有 $g\in R$ 满足 $g<_B f$。可把没有最小元的商子集的全部代表取作 R。

在 $V_L$ 中取足够高的封闭秩段及 150 式 (1) 给出的小初等子结构 M，把 $R,B,d$ 列入其中。故 $R\cap M$ 非空，且它的每一项在其中都有严格更小者。对于 $f,g\in R\cap M$ 满足 $g<_B f$ 的所有有序对，

$$
                                \{\xi<d:g(\xi)<f(\xi)\}\in B.
$$

这些集合由某个低于 d 的秩段编号，因为 M 有这样的编号。按第三节的点型分块论证，其交仍属于 B。取交内任一 $\xi$，则 $\{f(\xi):f\in R\cap M\}$ 没有最小序数，矛盾。

故全部 d 完备超滤确在 $\mathscr W$。同一证明对任何固定的目标序数 $\tau<L$ 给出 $({}^d\tau/B,<_{B})$ 的良基性。用到的是小初等子结构与 d 完备性，没有选择一条无穷下降列。
