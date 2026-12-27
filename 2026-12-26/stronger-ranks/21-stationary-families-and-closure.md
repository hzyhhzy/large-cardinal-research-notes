# 21　同一个测度空间里的实现与逼近

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 ZF 中给 [10](10-outer-measure.md) 的上、下方各放一条规则。两者都只比较同一高度上的两类正规测度。下面各箭头都给出低处的传递模型，并非在原高度上简单增加一项要求。

## 一　两类测度

固定封闭高度 $d$。用 $d$ 上所有非主正规 $d$ 完备超滤作空间。对 $Y\subseteq d$ 取基本开集

$$
                               [Y]=\{B:Y\in B\}.
$$

有限交仍为这样的集合。定义其中两个子族。

* $\mathcal R_d$ 由所有满足 [19](19-separating-the-support-from-the-outer-map.md) 第一节 $P(d,D)$ 的 $D$ 组成。给定 $D$ 以后，每个 $A\subseteq V_d$ 都要有一族保持 $A$ 的自图，满足 [07](07-stationary-equations.md) 两条方程且跳点集属于 $D$。
* $\mathcal S_d$ 由下述 $B$ 组成。对无界多个封闭高度 $H>d$，存在 $V_H$ 上共同临界点恰为 $d$ 的一族初等自图，满足 07 两条方程，在 $H$ 中有平稳的跳点集，且它们在 $d$ 处导出的共同测度等于 $B$。不要求各高度的族已被选成一列。

考虑两条规则

$$
 \begin{aligned}
         C(d)&:\quad \overline{\mathcal S_d}\cap\mathcal R_d\ne\varnothing,\\
         E(d)&:\quad \mathcal S_d\cap\mathcal R_d\ne\varnothing .
 \end{aligned}
$$

在 $C(d)$ 中，给定一个合格 $D$，每个 $Y\in D$ 都属于某个 $B\in\mathcal S_d$。在 $E(d)$ 中同一张 $D$ 自己就能由上方的整族实现。这里的 $\mathcal S_d$ 强制高处家族的临界点等于低处高度，$\mathcal R_d$ 则在低处高度以下产生许多不同的临界点。

## 二　10 的最小目标里有逼近，且没有原高度的直接实现

**定理。** 若 $10(d)$ 成立，取最小实现目标 $L$ 及相应的外图 $p$、测度 $D$。则

$$
     V_L\models C(d)\wedge\neg 10(d),\qquad
     V_d\models\mathrm{ZF}+\text{“有无界多个高度满足 }C\wedge\neg 10\text{”}.
$$

先在 $V_L$ 中考察原来的 $D$。$D\in\mathcal R_d$ 的检验只用 $d$ 上方有限秩余量，故仍成立。固定 $Y\in D$，照 [20](20-virtual-support-at-the-first-target.md) 第二节取一次保持 $Y$ 的响应 $K$，记其共同临界点 $a$，跳点集 $T$。在 $p(K)$ 中取 $g(a)=d$。组成

$$
                          F=\{g\cdot h:h\in p(K),\ g<h\}.
$$

它在高处 $V_L$ 上有共同临界点 $d$，跳点为 $p(T)$ 在 $d$ 以上的整段尾巴，仍满足两条方程。每张图保持 $p(Y)$ 作谓词，所以其共同测度 $B$ 含 $Y$。按 07 的计算 $B=g(U_K)$，其中 $U_K$ 是 $K$ 的共同测度。

关键在于虽未要求 $F\in V_L$，它提供的同一张 $B$ 确实在 $V_L$ 中属于 $\mathcal S_d$。记 $T'$ 为 $F$ 的跳点集，则 $T'\in p(D)$。原高度的外图说明每个 $D$ 大集在 $D$ 几乎处处平稳反射。沿 $p$ 搬运这一有界秩结论，得无界多个 $H\in T'$ 满足 $T'\cap H$ 在 $H$ 中平稳。这里不需要 $p(D)$ 自己另有一张外图。各 $H$ 是封闭高度。将 $F$ 中跳点低于 $H$ 的成员限制到 $V_H$。这些限制在 $V_L$ 内，有相同的测度 $B$，仍满足两条方程，跳点集恰为 $T'\cap H$。这是 $B\in\mathcal S_d$ 所需的一切。

因此 $V_L$ 看见 $D\in\overline{\mathcal S_d}\cap\mathcal R_d$。由 $L$ 最小，它看不见在 $d$ 的 10 实现。又 $p\restriction V_d$ 是恒等的初等映射 $V_d\prec V_L$。任给 $\xi<d$，在 $V_L$ 中 $d$ 是在 $\xi$ 以上满足 $C\wedge\neg10$ 的一个见证，沿初等性即可在 $V_d$ 内得到一个见证。

若开始时还取 $d$ 为满足 10 的最小高度，则 $V_d$ 中根本没有满足 10 的高度。每个在其中可见的实现都是外部真实实现，故由最小性得此结论。由 $V_d\prec V_L$，$V_L$ 也没有这样的高度。在这个条件模型中，$\overline{\mathcal S_d}$ 确实比 $\mathcal S_d$ 多出一个能支持全部低处输入的测度。

## 三　直接实现反射出 10

若 $E(d)$，固定 $D\in\mathcal S_d\cap\mathcal R_d$，取两个见证高度 $H_0<H_1$。在 $V_{H_1}$ 中，第一族任一成员的有界限制给出 10 在 $d$ 所需的外图，导出 $D$，而 $D\in\mathcal R_d$ 的全部检验也都在其中。因此 $V_{H_1}\models 10(d)$。

又 $V_d\prec V_{H_1}$。若带 $V_d$ 参数的存在公式在 $V_{H_1}$ 有见证，取第二族中将 $d$ 送到见证秩以上的成员，沿这张图的初等性即得原公式在 $V_d$ 中有见证，使用通常的初等子结构判据即可。于是

$$
                     V_d\models\mathrm{ZF}+\text{“有无界多个高度满足 10”}.
$$

这一步只用两个高度。因此在 $E$ 一行可把 $\mathcal S_d$ 换成只需两个不同目标的相应版本而保持本节下界。

## 四　一次族内返回给出直接实现

假设 [12](12-return-of-the-jump-set.md) 的 $R(\Theta)$。取一次响应 $K$，记共同临界点为 $a$，跳点集为 $T$，共同测度为 $U$。选 $j\in K$ 使 $H=j(a)$ 且 $T\cap H\in j(U)$。12 已证明 $U\in\mathcal R_a$。所有 $i<j$ 在 $V_H$ 上的限制给出一次上方的平稳实现，因为 $T\cap H$ 平稳。

为使这种实现无界，固定一张 $i<j$。对任意 $k>j$，过渡 $i\cdot k$ 有临界点 $i(a)>a$，把该点送到 $k(a)$。它固定 $a,U$，并把 $H$ 送到至少为 $k(a)$ 的高度。把上一段的平稳实现当作 $V_\Theta$ 中的集合用这张图搬运，就在 $V_\Theta$ 内得到无界多次实现，测度始终是 $U$。故

$$
                         V_\Theta\models E(a).
$$

初始输入可标记任给闭无界集，所以这样的 $a$ 在外部平稳。

## 五　模型下界

将本篇与 19、[11](11-normal-measure-on-families.md) 连接，得

$$
                      R\ \Longrightarrow\ E\ \Longrightarrow\ 10\
                       \Longrightarrow\ C\ \Longrightarrow\ N\
                       \Longrightarrow\ 07 .
$$

每个箭头的意思是，从左项在某个封闭高度成立，得到该高度以下的整个秩段是右项有无界多个见证的 ZF 传递模型。尤其不要求各个箭头在固定高度可逆。

若左项的见证向上绝对，可再取左项的最小高度，这时所得低处模型没有任何左项。第二节的 $10$ 具有该性质。对带有无界目标量词的 $E$ 与 $C$，这里未断言向上绝对。以上给的是条件模型推导，并无任何一个新公理的无条件相容性证明。
