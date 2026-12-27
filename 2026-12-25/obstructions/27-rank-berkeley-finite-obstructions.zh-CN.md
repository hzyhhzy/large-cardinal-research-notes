# 27　换成 rank Berkeley 后，有限测试每增加一项都严格提高最小临界点

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇只在 ZF 中工作。引用[单个 proto-Berkeley 反证稿](../proof-drafts/SingleDraft.md)的比较秩、封闭高度和局部定理，不引用其全局不存在结论来证明 rank Berkeley 不存在。后一个结论目前没有得到。

## 一　固定有限个序数

假设 $\delta$ 是 rank Berkeley。即对每个 $\alpha<\delta\le\beta$ 都有 $V_\beta$ 的初等自图，临界点在 $(\alpha,\delta)$。可对照 [Goldberg, Section 2.2](https://arxiv.org/pdf/2106.05916#page=5)。

给定任意有限个序数和任意工作高度，在充分高的秩段上有此类自图固定这些序数。先取一个大于全部给定序数及工作高度的无限初始序数 $\chi$，再用按最大坐标和字典序排列的序数配对将给定的有限序数组编码为一个 $\zeta<\chi$。在 $V_{\beta+1}$ 上取图，这里 $\beta=\chi+\omega\cdot(\zeta+1)$。最大序数 $\beta$ 被固定，其以下最大的无限初始序数是 $\chi$，最大的极限序数是 $\chi+\omega\cdot\zeta$。域能正确判定这两件事，因为 $\beta$ 是极限序数，检验比它严格小的序数是否为初始序数所用的双射表都有有限秩余量。再读出这两者之间的区间序型 $\omega\cdot\zeta$ 即可确定 $\zeta$，并按有限次配对逆算各项。

由此，若 $h$ 充分高且封闭，对任一有限组 $h$ 上的超滤 $D_i$ 满足 $h^h/D_i$ 良序，都可在充分高的秩段上取得一张初等自图 $q$，固定 $\delta,h,D_i$ 并且 $\operatorname{crit}(q)<\delta$。只要同时点名有限多个比较秩 $\rho_h(D_i)$，再用单点稿引理 3 即可。每个 $D_i$ 都含有 $q$ 在 $h$ 以下的不动点集。

注意在上段的引理 3 中，作用图可先限制到一个被点名的封闭高度 $L'>h$ 的 $V_{L'}$，使该稿的所有高度条件均按原样满足。

## 二　仍能取得分叉图

单点稿引理 1 的失败高度序列 $H$ 由 $\delta$ 唯一定义，故不需要任意参数。为避免最小失败高度在域内算错，先在外部对序列中每个位置的每个较低成功测试取最小见证高度，再取共同严格上界。高于这个上界并留有有限秩余量的域中，失败不会变成功，而所有构造所需的成功测试都有真实见证。只须让高图固定 $\delta$，于是固定整列 $H$。

所以仍旧存在

$$
\delta<h<k=d(h)<L=e(h),\qquad
d(\delta)=e(\delta)=\delta,\qquad
d\restriction\delta=e\restriction\delta
$$

及单点稿中的全部秩余量。$h$ 可以任意高，因为 $H$ 的起始下界也可另以一个有限序数参数点名。

## 三　有限测试的确切增量

用单点稿的递归

$$
\beta_0=k,\qquad D_n=\{A\subseteq h:\beta_n\in e(A)\},\qquad
\beta_{n+1}=\rho_k(d(D_n)).
$$

令 $Z_n$ 为 $V_h$ 的初等自图 $t$ 中固定 $\delta$、临界点低于 $\delta$、并对所有 $i<n$ 满足 $\operatorname{Fix}_h(t)\in D_i$ 者。令

$$
c_n=\min\{\operatorname{crit}(t):t\in Z_n\}.
$$

每个 $Z_n$ 非空，使用第一节。于是

$$
\boxed{c_0<c_1<c_2<\dots<\delta .}
$$

事实上 $Z_{n+1}\subseteq Z_n$。若两个最小值相同，取 $t\in Z_{n+1}$ 实现 $c_n$。则 $r=e(t)$ 固定 $\beta_0,\ldots,\beta_n$，故固定 $k$，并由单点稿引理 3 固定 $d(D_0),\ldots,d(D_{n-1})$。因此 $r$ 固定 $d(c_n)$。可是 $d(c_n)=e(c_n)$，而 $r(e(c_n))=e(t(c_n))>e(c_n)$，矛盾。对 $n=0$ 同样适用，无需额外的超滤参数。

还可读出严格的终点。每个 $t\in Z_n$ 若实现 $c_n$，则它一定不通过第 $n$ 项测试，即 $\operatorname{Fix}_h(t)\notin D_n$。$\bigcap_n Z_n$ 为空，理由为单点稿第五节，若非空取最小临界点即可，此步无需 proto-Berkeley。

## 四　不能把有限个序数替换为可数列

对于

$$
u_n=\rho_h(D_n)
$$

没有任何临界点小于 $\delta$ 的充分高初等自图能同时固定 $\delta,h$ 和每一个 $u_n$。否则它逐项固定 $D_n$，从而限制到 $V_h$ 落在全部 $Z_n$ 中。

这个障碍还排除给这条 $\vec u$ 本身找到一个只用有限个序数和单个 $V_\delta$ 中参数的序数定义。若有，取足够高的秩段使它正确识别该定义，并使临界点超过那个低参数的秩即可。严格地说，若定义在全宇宙使用，可先由 ZF 反射在某个指定秩段正确计算它，把这个秩段的高度加入有限序数参数。

不能由 $c_n$ 严增就断言 $\sup_n c_n=\delta$。更不能由每个有限测试都能过而断言有一张图通过所有测试。如果 $\delta$ 是最小 rank Berkeley，则对任意充分高且被要求固定 $\delta$ 的域，低临界点自图的临界列上确界恰为 $\delta$。证明是预先取全部 $\lambda<\delta$ 不是 rank Berkeley 的最小反例的共同高度界。若某张图的临界列极限 $\lambda<\delta$，它固定 $\lambda$ 和这对最小反例序数，限制到反例高度就与反例冲突。于是 $\delta$ 此时本来就有不允许任何这种图逐项固定的可数序数列，例如任一共尾列。上面的 $\vec u$ 是通过分叉图制造的、位于可能远高于 $\delta$ 处的另一种具体障碍。
