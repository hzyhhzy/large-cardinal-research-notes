# 111　保图外移保留整条测试秩，却还会产生内部完备而外部可数失交的超滤

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇用[主线第 75 篇](../main/75-shift.zh-CN.md)中的保图情形。设 $\Lambda$ 封闭，$q:V_\Lambda\to V_\Lambda$ 非平凡初等，$p$ 为 $(V_\Lambda,\in,q)$ 的初等自图。记

$$
\nu=\sup_{m<\omega}q^m(\operatorname{crit}(q)),\qquad
h=\operatorname{crit}(p)>\nu,\qquad L=p(h).
$$

把 $q$ 换成充分晚的应用尾项可设 $q(h)=h$。$p$ 保持 $q$ 及其各应用尾项，故它们都固定 $L$。写 $V=V_\Lambda$，$N=N_\omega$，$T$ 为 $N$ 上的移位，$i_m=i_{m\omega}$，$k:N\to N'$ 为下一次迭代到极限的箭头。其余约定见[109](109-fixed-star.zh-CN.md)。

按[超滤层列](../obstructions/25-canonical-regular-ladder.zh-CN.md)记

$$
D_\eta=\{A\subseteq h:\eta\in p(A)\},\quad s_0=h,\quad
s_{n+1}=\rho(D_{s_n}),\qquad K=K_h^V=\sup_n s_n.
$$

各 $s_n$ 都是不可数正则基数。这里 $K_h$ 可统一用 $h$ 完备超滤的 $h$ 值函数商序型的上确界来定义。

## 1　每一个 $s_n$ 都被 $k$ 固定

先取 $Q_m=q^m\cdot q$。对每个 $m,n$，

$$
Q_m[s_n]\subseteq s_n.
$$

对 $s_0=h$ 已知。对 $s_{n+1}$，原理为若 $\alpha<s_{n+1}$，取 $\alpha=p(f)(s_n)$，其中 $f:h\to h$。则

$$
Q_m(\alpha)=p((Q_m\restriction h)\circ f)(s_n)
\in B^p_{s_n}\cap K=s_{n+1}.
$$

这里用了 $p(Q_m\restriction h)=Q_m\restriction L$，以及 $Q_m(K)=K$。这是第 75 篇第一节。

对任意 $m,n$ 还有 $i_m[s_n]\subseteq s_n$。事实上给定 $\alpha<s_n$，$i_m(\alpha)$ 以下的序数由下列集合满射覆盖：

$$
\{(l,\beta):m\le l<\omega,\;\beta<i_{ml}(\alpha)\}.
$$

其中 $i_{ml}$ 是从 $m$ 到 $l$ 的有限复合。这些上界都小于 $s_n$，由正则性有一个统一的界仍低于 $s_n$，故覆盖域的基数小于 $s_n$。

固定 $n$，取 $m$ 足够大，使 $Q_l(s_n)=s_n$ 对所有 $l\ge m$ 成立。于是 $i_m(s_n)$ 以下的每个序数形如 $i_l(\alpha)$，其中 $l\ge m$ 且 $\alpha<s_n$。由上一段 $i_m(s_n)\le s_n$。反向由初等性。因此

$$
\boxed{\quad k(s_n)=s_n\quad(n<\omega),\qquad
K_h^N=k(K)=K.\quad}
$$

末式用 $i_m(K)=\sup_n i_m(s_n)=K$，因为对固定 $m$，$s_n\le i_m(s_n)<s_{n+1}$。

## 2　真实测试的所有有限段都保留，整列却消失

由[108](108-descent-and-image.zh-CN.md)第三节，每个 $D_{s_n}$ 都有

$$
D_{s_n}^\downarrow=D_{s_n}^*,\qquad
\rho_h^N(D_{s_n}^\downarrow)=s_{n+1},\qquad
T(D_{s_n}^\downarrow)=D_{s_n}^\downarrow .
$$

固定任意有限初段，可取同一充分大的 $m$，使这个初段在 $N$ 里由 $i_m(p\restriction V_{h+\omega\cdot3})$ 的测试实现。

但 $(s_n:n<\omega)\notin N$。否则某个 $Q_m$ 固定整列，因而由移动引理固定全部 $D_{s_n}$，违反[第 63 篇](../main/63-countable-test.zh-CN.md)。因此上述迹的整列也不在 $N$，尽管每项单独都在。这里不能把 $i_m$ 作用于整列和分别在每个坐标取最终值混同。

## 3　每个应用尾项给一个外部可数失交见证

固定 $m$。按[第 87 篇](../main/87-separating-subsets.zh-CN.md)取最小的 $n+1$ 使 $Q_m(s_{n+1})>s_{n+1}$。这个 $n$ 存在，否则又违背第 63 篇。置 $D=D_{s_n}$。那么

$$
A=\operatorname{Fix}(Q_m)\cap h\in D,\qquad
A\notin Q_m(D).
$$

前者因 $p(A)=\operatorname{Fix}(Q_m)\cap L$ 且 $s_n$ 固定，后者因 $Q_m(D)\ne D$ 的移动引理。又 $Q_m(A)\in Q_m(D)$，而 $Q_m(A)\cap Q_m[h]=A$，所以

$$
Q_m[h]\notin Q_m(D).
$$

令 $W=i_m(D)$。图 $i_m$ 把 $Q_m\restriction h$ 送至 $T\restriction h$，于是 $T[h]\notin T(W)$。由[110](110-external-extension.zh-CN.md)，

* $W$ 在 $N$ 里是 $h$ 完备超滤，且 $\operatorname{Fix}(T)\cap h\in W$。
* 在外部有可数多个 $W$ 成员组成空交列，故 $W$ 不能作为任何外部 $h$ 完备超滤的迹。
* $N$ 内的比较秩为 $i_m(s_{n+1})$，严格介于 $s_{n+1}$ 和 $s_{n+2}$ 之间。严格下界由 $i_m=i_{m+1}\circ Q_m$ 给出，上界由第一节给出。

随 $m$ 变大，首次移动的位置趋于无穷，故上述内部秩在相同的 $K$ 中共尾。外部可延拓和不可延拓两类超滤的内部秩分别共尾。
