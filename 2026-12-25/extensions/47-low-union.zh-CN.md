# 47　单点可以分别提前，两个完整副本却不能总能合并

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇走[第 46 篇第五节](46-predecessor-cover.zh-CN.md)禁令的另一侧。仍固定裸覆盖 $\mathcal A$ 的一个成员 $N$，记 $a=d_N$。取所有 $M\in\mathcal A$，要求 $M\subseteq N$ 且 $d_M<a$，称为 $N$ 的前身。允许这些前身在 $N$ 以内没有共同上界。

## 47.1　只有一条局部要求

提出条件

$$
\boxed{N=\bigcup_{M\text{ 是 }N\text{ 的前身}} e_M[V_a].}\tag{P}
$$

这表示每个元素都可放进某个更早的副本，并且在该副本中的原像的秩低于 $a$。任何有限多个元素也行，将其打包即可。若额外要求这些前身在自身内有向，就会由[第 46 篇第五节](46-predecessor-cover.zh-CN.md)立即矛盾。

单独抽出以下条件。令 $a<\delta$ 都为封闭高度，写 $R(a,\delta)$ 表示

$$
V_\delta=\bigcup\{g[V_a]:g:V_\delta\to V_\delta\text{ 初等},\
c=\operatorname{crit}(g)\text{ 封闭},\ g(c)=a\}.
$$

由 (P) 得 $R(a,\delta)$，因为对任意 $x\in V_\delta$，取 $M$ 使 $e_N(x)\in e_M[V_a]$，用 $g=g_{MN}$ 即可。单独的 $R$ 只与两个封闭高度有关，完全不提外层覆盖，也不用把图选成一行。

## 47.2　两个尺度上的内模型下界

若 $R(a,\delta)$，有

$$
V_a\prec V_\delta,\qquad V_\delta\models\mathsf U(a)
$$

其中 $\mathsf U$ 见[第 42 篇](42-high-collapses.zh-CN.md)。

第一式按存在判据。若 $V_\delta$ 中有参数 $p\in V_a$ 及存在见证 $x$，用同一张图 $g$ 使 $(p,x)\in g[V_a]$。由 $g(c)=a$，$p$ 的原像属于 $V_c$，故就是 $p$。于是 $x$ 的原像在 $V_a$ 内且在 $V_\delta$ 中仍为见证。

第二式，任给 $a+\omega<\lambda<\delta$ 和 $p\in V_\lambda$，取一张使 $(\lambda,p)\in g[V_a]$ 的图，则 $\lambda<g(a)$。选 $\lambda$ 与 $\delta$ 间任一极限高度 $\alpha$，把 $g$ 限制为 $V_\alpha\to V_{g(\alpha)}$ 即可。虽然整张图一般不是 $V_\delta$ 的成员，所需限制都是。尤其对每一张给出 $R$ 的 $g$，由其初等性还有 $V_\delta\models\mathsf U(c)$。这些 $c$ 构成 $\delta$ 的初段 $a$ 内的平稳集。若给闭无界 $C\subseteq a$，使 $C\in g[V_a]$，以 $g$ 的原像 $\bar C$ 为 $c$ 中闭无界集。$g$ 固定 $\bar C$ 的每个元素，故 $c\in C$。

再回到 (P)。$V_\rho$ 能看到实际的 $R(a,\delta)$，因为所有 $V_\delta$ 的自图和检验所用集合在 $V_\rho$ 内。由第 43 篇，$V_\delta\prec V_\rho$ 按包含初等，故

$$
\boxed{V_a\prec V_\delta\prec V_\rho,\qquad
V_a\models\mathrm{ZF}+\exists b<\kappa\,R(b,\kappa).}
$$

这是前身覆盖相对于单个 $R$ 的模型下界。在 $V_\delta$ 内，对任意序数 $\xi<a$，还可先在 $V_\rho$ 用 $a,\delta$ 见证“有 $\xi$ 以上的一对 $R$ 高度”，然后传到 $V_a$。所以 $V_a$ 认为这样的高度无界。

此外，$V_\rho\models\mathsf U(\delta)$。这是将 $V_\delta\models\mathsf U(a)$ 沿 $e_N$ 搬运。因此**最初覆盖的每个成员** $M$ 都满足 $V_\delta\models\mathsf U(d_M)$，因为 $e_M(d_M)=\delta$。不需要对每个 $M$ 都假定 (P)。实际也不能这样要求，取 $d_M$ 最小的一个即可看出原因。

## 47.3　加一个关于前身和本身的对称条件

有两种强度不同而各自独立写出的加强办法。

**第一种。** 对每个前身 $M$，存在某个初等自嵌入 $j:V_\rho\to V_\rho$，逐点固定 $M$，同时使

$$
j[N]\subseteq N,\qquad j(d_M)>d_M.
$$

则 $k=e_N^{-1}je_N$ 是 $V_\delta$ 的初等自图。因为 $N\prec V_\rho$ 且 $j[N]\subseteq N$，限制到 $N$ 仍然初等。$k$ 的临界点为 $d_M$，逐点固定 $g_{MN}[V_\delta]$，且 $k(a)=a$。这里使用 $e_N(a)=\delta\in M$ 及 $e_N$ 在 $V_a$ 上恒等。

于是 $V_\delta$ 认为 $a$ 是 club Berkeley。给定传递集 $T\ni a$ 和 $C\subseteq a$ 闭无界，用 (P) 取得 $g_{MN}$ 使 $(T,C)\in g_{MN}[V_a]$，则 $d_M\in C$ 是第 2 节的结论，$k$ 限制到 $T$ 即为所需见证。更一般地，对任意固定的公式 $Q$，若 $V_\delta\models Q(a)$，则 $V_\delta\models Q(d_M)$，直接沿 $g_{MN}$ 拉回即可。这给出与第 43 篇第四节相同的全部自下标结论，也可从 $Q=\mathsf U$ 出发。

**第二种。** 可改为另行要求 $V_\rho\models\mathsf S(\delta)$，即第 41 篇的全体初等子结构稳定子条件。那就沿 $e_N$ 得 $V_\delta\models\mathsf S(a)$，连同第 2 节给

$$
V_\delta\models\mathsf U(a)+\mathsf S(a),\qquad
V_a\models\exists b\,(\mathsf U(b)+\mathsf S(b)).
$$

这里没有从第一种推出第二种，也没有证明这两种加强相容。

## 47.4　对强制使用同一批图的警告

若把 (P) 简化成一列按包含排列的前身覆盖，就已经触发第 46 篇的反证。若某个前身 $M$ 的全部元素都能同时装进某个更大的前身，又想凭此把所有前身视为有向，也少了任意两个前身可以共同扩大的条件。

另一个陷阱是把 $R$ 提到所有高处。固定 $\delta$，若要求某个 $a<\delta$ 对每个足够高的极限 $\Lambda$ 都有 $V_\Lambda$ 上的一批初等自图，固定 $\delta$，以同样的 $g[V_a]$ 覆盖 $V_\delta$，还须说明何为“足够高”。若要求对**每个** $\Lambda>\delta+\omega$ 都行，则以下直接矛盾。

取相对于此固定 $\delta$ 最小的 $a$。对任意高的极限 $\Gamma$，用假设取一张 $V_\Gamma$ 上的合格图，临界点 $c<a$。因为 $V_\Gamma$ 含有一切较低极限 $\Lambda$ 处所用的所有图及真值判断的必要余量，它认为 $a$ 对这些截短考题全部通过。沿该图拉回，$c$ 也通过。严格写时可在公式中要求 $\Lambda+\omega<\Gamma$ 所表示的内部余量，对每个固定 $\Lambda$ 取更高的 $\Gamma$ 即可。由于 $c<a$，有某个 $c$ 在任意高的 $\Gamma$ 上都出现，否则按 $c$ 取首个不可再出现的界，替代给出统一界。于是这个 $c$ 对每个 $\Lambda$ 都通过，违反最小性。此处不适用于只要求一套在 $V_\delta$ 上的图的 $R$。
