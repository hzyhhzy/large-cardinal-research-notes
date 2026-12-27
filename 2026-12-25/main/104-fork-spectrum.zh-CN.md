# 104　同一高度上的分歧产生一批共尾性下降的序数

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

工作在 ZF 中，设 $\delta$ 为 rank Berkeley。令 $h$ 为[低标签树定理](../programs/low-tag-tree.zh-CN.md)的首个无界外移位置。固定极限序数 $\delta\le\nu<h$。给定任意有限组序数标记，在任意高的极限基数高度都有两张初等自图固定 $\delta,h,\nu$ 和这些标记，临界点低于 $\delta$，在 $V_\nu$ 上相同，且在某个 $k<h$ 上一张固定、另一张上移。以下只用低标签树定理的这一结论和 $h$ 的封闭性。

**结论。** 可由 $\delta,h,\nu$ 定义序数 $\nu<\mu<h$，满足 $\operatorname{cf}(\mu)=\omega$，但对任何由有限个序数和 $V_\nu$ 成员定义的函数 $g:D\to\mu$，只要 $D\subseteq V_\nu$，其像就有界于 $\mu$。

## 1　用一个任意的序数作标记

写 $G(a,x)=h\cdot(2+a)+\omega\cdot(x+1)$，其中 $x<h$。运算是序数运算。它随 $x$ 严格增加。$b<a$ 时 $G(b,x)+\omega\le h\cdot(2+a)$。

对任意序数 $a$，记 $f(a)$ 为下列条件允许的最小 $L$。

* $\nu<k<L<h$。存在初等自图 $d:V_\sigma\to V_\sigma$ 和 $e:V_\tau\to V_\tau$，其中 $\sigma\ge G(a,k),\ \tau\ge G(a,L)$。
* 两图固定 $a,\delta,\nu,h$，临界点低于 $\delta$，且在 $V_\nu$ 上相同。
* $d(k)=k$，$e(k)=L$。

取同一个足够高的高度即可保证存在。以下允许两个高度不同。

## 2　任何较低共同像都给出严格下降

取实现 $L=f(a)$ 的见证。则

$$
 b<a,\quad d(b)=e(b)=b'\quad\Longrightarrow\quad f(b')<L .
 \tag{1}
$$

取 $t:V_{G(b,k)}\to V_{G(b,k)}$，固定 $b,k,h,\delta,\nu$，临界点低于 $\delta$ 且最小，记此最小临界点为 $c$。存在性由固定有限个序数的高图限制得到。两图域中均能正确判断该条件和最小值。只需核对集合结构上的每一有限公式，秩余量充分。

于是 $q=d(t)$ 的域是 $V_{G(b',k)}$，$p=e(t)$ 的域是 $V_{G(b',L)}$。两图在 $V_\nu$ 上相同，因为 $t\restriction V_\nu$ 可以从各有界截段取并得到。$q(k)=k,\ p(L)=L$。若 $p(k)=k$，则 $p$ 固定参数 $b',k,h,\delta,\nu$，能在自己的域中读出 $G(b',k)$ 处相应的最小临界点 $d(c)$。可是 $d(c)=e(c)=\operatorname{crit}(p)$，矛盾。故

$$
 k<p(k)<L.
$$

$q,p$ 见证 $f(b')\le p(k)$。此处高分支只须达到指定高度，无需截至恰好该高度。这样就无需假定 $p$ 固定 $p(k)$。

## 3　枚举所有出现过的上目标

令 $R=\{f(a):a\in\mathrm{Ord}\}\subseteq h$，$\mu=\operatorname{otp}(R)$，令 $r:\mu\to R$ 严格递增，$z(i)$ 是 $r(i)$ 首次出现的位置。替代给出所有 $z(i)$ 的共同严格上界 $B$。

可以使达到 $f(a)$ 的两图固定 $B,f\restriction B,r,z,\mu$ 及任意给定的有限组序数。对每个 $b<B$，在全宇宙取足以见证实际 $f(b)$ 的最小高度界，再用替代取共同界。任何高于此界并有足够秩余量的域都正确计算 $f\restriction B$。正见证已在内，更小值的内部见证也会是外部见证。把 $B$、其他指定序数和一个任意高的序数配对编码成 $a$，方法同[有限标记引理](../obstructions/27-rank-berkeley-finite-obstructions.zh-CN.md)。于是 $a>B$ 且足够高，任何达到 $f(a)$ 的两图都能解码并固定指定参数，由此也固定这些表。

对这样的图，若 $i<\mu$ 且 $d(i)=e(i)$，则 $d(z(i))=z(d(i))=e(z(i))$，由 (1) 得

$$
 r(i)\le r(d(i))=f(d(z(i)))<f(a).
 \tag{2}
$$

所以两图在 $\mu$ 以下有相同像的点必有界。$\mu$ 不可能为后继，因为其最后一个位置会被固定。若 $\operatorname{cf}(\mu)>\omega$，从任意 $\xi<\mu$ 开始反复取 $\xi\mapsto\max(d(\xi),e(\xi))+1$，在第 $\omega$ 步取上确界。它低于 $\mu$，且两图都固定它，违反 (2)。故 $\operatorname{cf}(\mu)=\omega$。又因 $h$ 的共尾性大于 $\omega$，而 $\mu\le h$，故 $\mu<h$。这里若 $h$ 有可数共尾列，沿首个无界外移的共同低迹取像，逐点像仍在 $h$ 以下，却要共尾于大于 $h$ 的目标，矛盾。

若 $g:D\to\mu$ 共尾，$D\subseteq V_\nu$，且 $g$ 由有限个序数和 $V_\nu$ 参数唯一定义，将一个正确识别此定义的反射高度和所用序数同样编入 $a$。两图在全部 $V_\nu$ 参数上相同，故 $d(g)=e(g)$。于是对 $x\in D$ 有

$$
 d(g(x))=d(g)(d(x))=e(g)(e(x))=e(g(x)).
$$

这又违反 (2)。特别地，取恒等函数排除了 $\mu\le\nu$。

## 4　剩下的可能性

有限个序数参数可以在最小化前指定，任意可数序数列却不能直接当作一个序数参数。若另加条件要求两张图保持某个外部给定的共尾列，会改变允许的图族，也可能改变 $\mu$。
