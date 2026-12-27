# 137　恰在满射界处出现一个排除所有低临界点的谓词

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[136](136-theta-bounds-all-parameter-families-in-the-hod-model.zh-CN.md) 的 $X,W_0,H,K$。本篇使用 H 中的平稳集，所需平稳性只转移到 W₀。平稳分割的通常证明亦可对照[另一组的同高比较](../rank-forks/09-same-height.md)。

## 一　固定的标记与共尾列

H 满足 ZFC，K 在其中正则，且 $K>d$。在 H 内取 d 个两两不交的平稳集

$$
               (S_\xi:\xi<d),\qquad S_\xi\subseteq
                   \{\alpha<K:\operatorname{cf}^H(\alpha)=\omega\},
$$

并为它们的并中每个 $\alpha$ 取一条严格递增的共尾列 $s_\alpha:\omega\to\alpha$。

给出所需分割的直接证明。在 H 内先为所有这些可数共尾点取列。若每个 n 处具有平稳纤维的取值都少于 K 个，则由正则性，全部这些值有共同界 $\mu<K$。在 $\mu$ 以上的可数共尾点，某一项必超过 $\mu$。因不可数正则基数上的平稳理想对可数并封闭，某个固定 n 处超过 $\mu$ 的点平稳。对该项用压低引理就得到一个超过 $\mu$ 的平稳纤维，矛盾。故某一项已给出 K 个不交的平稳集，取其中 d 个即可。

这些资料可以选为 $V_\Lambda$ 中从 d 及 K 唯一定义的一组，例如按 H 的标准定义码良序取最早一组。由 136，所有 $S_\xi$ 在 W₀ 中仍然平稳。每条已给的共尾列也仍然共尾。

## 二　所有真外图都逃过 W₀ 的最终界

任给 $Q:V_\Lambda\prec V_\Lambda$，$Q(d)=d$，$\operatorname{crit}(Q)=c<d$。因为 K 及第一节的标记从 d 唯一定义，Q 固定 K 和整张标记表。则

$$
          \boxed{\quad Q\restriction K\text{ 没有 W₀ 中的 }
                              K\to K\text{ 函数作最终上界。}\quad}
\tag{1}
$$

否则把所给界逐项加一，设为 g，取起点 $\xi_0$ 使其后 $Q(\xi)<g(\xi)$。W₀ 中高于 $\xi_0$ 且对 g 封闭的极限点构成 club。取其中的 $\alpha\in S_c$。则 $Q[\alpha]\subseteq\alpha$，较小输入用 $Q(\xi_0)$ 控制。由 $\alpha$ 的可数共尾列，$Q(\alpha)=\alpha$。所以

$$
                       \alpha\in S_c\cap S_{Q(c)},
$$

矛盾。这里没有用 Q 在 W₀ 内存在。实际的反例点由 W₀ 内那张 g 给出。

若使用 136 第三节的参数 Z，只要 Q 还固定 Z，证明同样成立。这个结论与[固定方程路线 123](../stronger-ranks/123-a-common-divergent-pair-and-two-missing-full-actions.md) 的同迹分歧证明条件不同。这里指定相对 HOD 模型，换来对每一张固定参数的真外图分别成立的结论。

## 三　W₀ 内索引为 K 的谓词

现在在 W₀ 中再假设 $V_d$ 的非平凡初等自图的临界点在 d 中无界。给定层下标 $\eta\ge K$，对 $A=A_\eta^d$ 用[121](121-exact-product-of-elementary-embedding-spaces.zh-CN.md) 的记号。取一个集合谓词 B，分别用有限标签记录

1. 所有 $C_\alpha^d$，$\alpha<K$；
2. 所有 $(\xi,C_\alpha^d)$，$\alpha\in S_\xi$；
3. 所有 $(C_\alpha^d,n,C_{s_\alpha(n)}^d)$，$\alpha$ 在第一节各集的并内且 $n<\omega$。

这些有限元组均为 A 的元素，所以 B 是 W₀ 中 A 的一个谓词。若 $j=(u,F)$ 是 $(A,\in,B)$ 的初等自图，且 $c=\operatorname{crit}(u)<d$，则第一项使 $F[K]\subseteq K$。这一次 $F\restriction K$ 在 W₀ 内。取其闭点 $\alpha\in S_c$。第二、三项分别给出

$$
     F(\alpha)\in S_{u(c)},\qquad
                       s_{F(\alpha)}(n)=F(s_\alpha(n)).
$$

后式使 $F(\alpha)=\alpha$，又与各块不交矛盾。

因此从下标 K 起，W₀ 中已有一个明确的谓词排除**一切低临界点的单张图**。不需要检验两式，也不依赖把实际部分应用补成哪一种运算。它没有排除只在共同基数的高下标上移动的图。
